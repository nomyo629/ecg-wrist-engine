#!/usr/bin/env python3
"""Build an interactive ECG dashboard (one self-contained HTML file) from ECG_Wrist recordings.

Usage:
    python software/dashboard/ecg_dashboard.py                       # all log/ECG_*.BIN -> software/dashboard/dashboard.html
    python software/dashboard/ecg_dashboard.py "E:/ECG_*.BIN" --open # from the SD card, open in the browser
    python software/dashboard/ecg_dashboard.py --synthetic           # demo with synthetic ECG (no personal data)
    python software/dashboard/ecg_dashboard.py --public -o docs/dashboard/index.html   # shareable results-only version

Private (default): the full filtered and raw signals are embedded. Written locally and git-ignored.
Public (--public): analysis results only (beats, heart rate, HRV, quality, arrhythmia, anomalies)
plus one 10 s filtered excerpt per recording; the raw signal is left out.
The page loads plotly.js from a CDN, so the first open needs an internet connection.
"""
from __future__ import annotations

import argparse
import glob
import json
import sys
import webbrowser
from datetime import datetime
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "algorithm"))
sys.path.insert(0, str(ROOT / "tools"))
import ecg_algorithms as ea                      # noqa: E402
from ecg_analyze import DEMOS, analyse, display_sign, noisy    # noqa: E402


def _r(v, nd=2):
    """JSON-safe rounding (NaN/inf -> None)."""
    if v is None:
        return None
    try:
        f = float(v)
    except (TypeError, ValueError):
        return v
    return round(f, nd) if np.isfinite(f) else None


def recording_json(name: str, x: np.ndarray, fs: float, vref: float, meta: dict, mains: float,
                   public: bool = False, excerpt_s: float = 10.0) -> dict:
    n = len(x)
    base = dict(name=name, fs=_r(fs, 2), duration_s=_r(n / fs, 2), samples=n, vref=_r(vref, 3), **meta)
    if n < fs * 5:
        base.update(skipped=True, reason="shorter than 5 s" if n else "empty file")
        return base
    a = analyse(x, fs, vref, mains)
    res, q = a["res"], a["quality"]
    r = np.asarray(res["r_peaks"])
    labels = res["labels"].tolist() if len(res["labels"]) else []
    sign = display_sign(a)                       # inverted Lead I (swapped electrodes) shown upright
    cleaned = res["cleaned"] * sign
    raw_step = max(1, int(fs // 200))                      # raw signal at ~200 Hz is enough to show offset / hum
    hrv_t = {k: _r(v) for k, v in a["hrv_time"].items()}
    hrv_f = {k: _r(v) for k, v in a["hrv_freq"].items() if not isinstance(v, np.ndarray)}
    qc = {k: sum(w.label == k for w in q) for k in ("good", "fair", "bad")}
    if public:
        # one excerpt from the best-quality stretch (most "good" windows, else least "bad")
        score = {"good": 2, "fair": 1, "bad": 0}
        best = max(q, key=lambda w: (score[w.label], -w.t_start)) if q else None
        e0 = int(max(0.0, min(best.t_start if best else 0.0, n / fs - excerpt_s)) * fs)
        e1 = min(n, e0 + int(excerpt_s * fs))
        ecg, ecg_t0, raw = cleaned[e0:e1], e0 / fs, np.array([])
    else:
        ecg, ecg_t0, raw = cleaned, 0.0, x[::raw_step]
    base.update(
        skipped=False,
        public=public,
        mean_v=_r(np.mean(x), 3),
        polarity=int(res["polarity"]),
        flipped=bool(sign < 0),
        ecg_mv=np.round(ecg * 1000, 3).tolist(),
        ecg_t0=_r(ecg_t0, 3),
        raw_v=np.round(raw, 4).tolist(),
        raw_step=raw_step,
        beats=[[_r(i / fs, 3), lab] for i, lab in zip(r.tolist(), labels)],
        hr=[[_r(t, 2), _r(60 / v, 1)] for t, v, ok in zip(a["t_rr"], a["rr"], a["nn"]) if ok],
        hr_all=[[_r(t, 2), _r(60 / v, 1)] for t, v in zip(a["t_rr"], a["rr"])],
        hrv_time=hrv_t,
        hrv_freq=hrv_f,
        quality=[dict(t0=_r(w.t_start), t1=_r(w.t_end), label=w.label, reasons=w.reasons,
                      mains=_r(w.metrics["mains_frac"], 3), kurt=_r(w.metrics["kurtosis"], 1),
                      corr=_r(w.metrics["template_corr"], 2), mean_v=_r(w.metrics["mean_v"], 3)) for w in q],
        quality_counts=qc,
        arrhythmia=[dict(code=e.code, name=e.name, t0=_r(e.t_start), t1=_r(e.t_end), detail=e.detail,
                         low_conf=bool(noisy(e, q))) for e in res["episodes"]],
        anomalies=[dict(kind=e.kind, t0=_r(e.t_start), t1=_r(e.t_end), detail=e.detail) for e in a["anomalies"]],
    )
    return base


def load_bin(path: str):
    from ecg_bin2csv import read_recording
    info, records = read_recording(path)
    rec = np.asarray(records, dtype=np.uint32)
    code = (rec & 0xFFFFFF).astype(np.int64)
    code[code & 0x800000 > 0] -= 1 << 24
    v = code / float(1 << 23) * info["vref"] / info["gain"]
    meta = dict(session=info["session"], segment=info["segment"], t0=_r(info["t0"], 3),
                dropped=info["dropped"], buf_high_water=info["buf_high_water"], buf_capacity=info["buf_capacity"],
                rate_src=info["rate_src"], version=info["version"])
    return v, info["rate"], info["vref"], meta


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*", help=f"ECG_nnnn.BIN files or wildcards (default: {ROOT / 'log' / 'ECG_*.BIN'})")
    ap.add_argument("-o", "--out", default=str(HERE / "dashboard.html"), help="output HTML (default: software/dashboard/dashboard.html)")
    ap.add_argument("--synthetic", action="store_true", help="build a demo from synthetic ECG instead of recordings")
    ap.add_argument("--mains", type=float, default=60.0, help="mains frequency, 50 or 60 Hz")
    ap.add_argument("--public", action="store_true", help="results only + a 10 s filtered excerpt (no raw signal), for sharing")
    ap.add_argument("--open", action="store_true", help="open the dashboard in the default browser")
    args = ap.parse_args()

    recs = []
    if args.synthetic:
        from ecg_synth import synthetic_ecg
        t0 = 0.0
        for k, case in enumerate(("mixed", "af", "brady", "avb1")):
            _, x, _ = synthetic_ecg(fs=1000.0, seed=k + 1, mains_hz=args.mains, **DEMOS[case])
            meta = dict(session=1, segment=k, t0=t0, dropped=0, buf_high_water=0, buf_capacity=0,
                        rate_src="synthetic", version=3)
            print(f"analysing synthetic:{case} ...")
            recs.append(recording_json(f"synthetic:{case}", x, 1000.0, 3.3, meta, args.mains, args.public))
            t0 += len(x) / 1000.0 + 5.0
        title = "Synthetic demo"
    else:
        pats = args.files or [str(ROOT / "log" / "ECG_*.BIN")]
        paths = sorted({p for pat in pats for p in (glob.glob(pat) or [pat])})
        if not paths:
            sys.exit("no recordings found")
        for p in paths:
            print(f"analysing {Path(p).name} ...")
            v, fs, vref, meta = load_bin(p)
            recs.append(recording_json(Path(p).name, v, fs, vref, meta, args.mains, args.public))
        title = "ECG recordings"

    data = dict(title=title, generated=datetime.now().strftime("%Y-%m-%d %H:%M"), mains=args.mains, public=args.public,
                recordings=recs, arrhythmia_names=dict(__import__("ecg_arrhythmia").NAMES))
    payload = json.dumps(data, separators=(",", ":")).replace("</", "<\\/")
    html = (HERE / "template.html").read_text(encoding="utf-8").replace("/*__DATA__*/null", payload)
    out = Path(args.out)
    out.write_text(html, encoding="utf-8")
    print(f"dashboard: {out} ({out.stat().st_size / 1e6:.1f} MB, {sum(not r['skipped'] for r in recs)} recordings analysed)")
    if args.open:
        webbrowser.open(out.resolve().as_uri())


if __name__ == "__main__":
    main()
