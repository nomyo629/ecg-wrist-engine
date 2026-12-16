# software

**English** | [한국어](README.ko.md)

PC applications for ECG_Wrist. The analysis code they use lives in [`../algorithm/`](../algorithm/), and the binary file reader in [`../tools/`](../tools/).

## dashboard: interactive ECG dashboard

[`dashboard/ecg_dashboard.py`](dashboard/ecg_dashboard.py) analyses the `ECG_nnnn.BIN` recordings and writes **one self-contained HTML page**. Open it in any browser; no server is needed.

![Dashboard overview (synthetic demo data)](../docs/dashboard/demo_overview.jpg)
![Quality and arrhythmia timeline (synthetic demo data)](../docs/dashboard/demo_timeline.jpg)

*Screenshots use synthetic ECG (`--synthetic`).*

What it shows:
- **Overview:** number of recordings and sessions, recorded time, beats, median heart rate, share of good-quality time.
- **Recordings table and session timeline:** each segment placed on its session's time axis and coloured by signal quality. Click a row or bar to open that recording.
- **Per recording:**
  - **Summary cards:** duration, beat counts (N / S / V), heart rate, RMSSD/SDNN, quality, baseline voltage vs. VREF/2, QRS polarity.
  - **Filtered ECG:** with classified beats and a quality-shaded background; zoom and use the range slider.
  - **Heart rate:** per beat, plus a table of time- and frequency-domain HRV values.
  - **Quality and arrhythmia timeline:** findings in noisy windows are greyed out as low confidence.
  - **Detail tables:** arrhythmia findings, anomaly-detector events, quality windows (with reasons).
  - **Raw ADC signal:** private version only.
- Light and dark theme; the layout works on a phone.

### Usage

```powershell
python software/dashboard/ecg_dashboard.py --open
```

| Command | Output |
|---|---|
| `python software/dashboard/ecg_dashboard.py` | all `log/ECG_*.BIN` → `software/dashboard/dashboard.html` (private, full signal) |
| `python software/dashboard/ecg_dashboard.py "E:/ECG_*.BIN" --open` | read straight from the SD card and open in the browser |
| `python software/dashboard/ecg_dashboard.py --public -o docs/dashboard/index.html` | **shareable results-only version** |
| `python software/dashboard/ecg_dashboard.py --synthetic -o software/dashboard/dashboard_demo.html` | demo from synthetic ECG |

Options: `--mains 50` for 50 Hz mains, `-o` for the output path.

### Private vs. public

| | Private (default) | Public (`--public`) |
|---|---|---|
| Analysis results (beats, HR, HRV, quality, arrhythmia, anomalies) | yes | yes |
| Filtered ECG | the whole recording | one 10 s excerpt per recording (best-quality stretch) |
| Raw ADC signal | yes | no |
| In git | **no**: `software/dashboard/*.html` is git-ignored | `docs/dashboard/index.html` is committed |

The page loads plotly.js from cdn.jsdelivr.net, so it needs an internet connection when opened. Your data stays in the file; nothing is sent anywhere.

Requirements: Python 3 with numpy, scipy (same as `algorithm/`).

> Experimental single-lead analysis. Not a medical device and not a diagnosis.
