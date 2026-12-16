# software

[English](README.md) | **한국어**

ECG_Wrist의 PC 프로그램입니다. 분석 코드는 [`../algorithm/`](../algorithm/)에, BIN 파일 읽기는 [`../tools/`](../tools/)에 있습니다.

## dashboard: 심전도 대시보드

[`dashboard/ecg_dashboard.py`](dashboard/ecg_dashboard.py)가 `ECG_nnnn.BIN` 기록을 분석해서 **HTML 파일 하나**를 만듭니다. 브라우저로 열면 되고, 서버는 필요 없습니다.

![대시보드 개요 (합성 데모 데이터)](../docs/dashboard/demo_overview.jpg)
![품질과 부정맥 타임라인 (합성 데모 데이터)](../docs/dashboard/demo_timeline.jpg)

*스크린샷은 합성 심전도(`--synthetic`)로 만든 것입니다.*

보여 주는 것:
- **전체 요약:** 기록·세션 수, 기록 시간, 박동 수, 심박수 중앙값, 품질 좋은 시간 비율
- **기록 표와 세션 타임라인:** 각 구간을 세션 시간축에 놓고 신호 품질로 색칠합니다. 행이나 막대를 누르면 그 기록이 열립니다.
- **기록별 화면:**
  - **요약 카드:** 길이, 박동 수(N/S/V), 심박수, RMSSD/SDNN, 품질, 기준 전압(VREF/2와 비교), QRS 방향
  - **필터 후 심전도:** 분류된 박동과 품질 배경색을 표시하고, 확대와 범위 슬라이더를 쓸 수 있습니다.
  - **심박수:** 박동마다의 값과 HRV 표(시간·주파수 영역)
  - **신호 품질·부정맥 타임라인:** 잡음 구간의 결과는 회색(신뢰 낮음)으로 표시합니다.
  - **표:** 부정맥 판정, 이상 탐지, 품질 구간 상세(이유 포함)
  - **원신호(ADC) 그래프:** 개인용에만 있습니다.
- 밝은/어두운 테마를 바꿀 수 있고, 휴대폰 화면에서도 보입니다.

### 사용법

```powershell
python software/dashboard/ecg_dashboard.py --open
```

| 명령 | 결과 |
|---|---|
| `python software/dashboard/ecg_dashboard.py` | `log/ECG_*.BIN` 전체 → `software/dashboard/dashboard.html` (개인용, 전체 신호) |
| `python software/dashboard/ecg_dashboard.py "E:/ECG_*.BIN" --open` | SD 카드에서 바로 읽고 브라우저로 열기 |
| `python software/dashboard/ecg_dashboard.py --public -o docs/dashboard/index.html` | **공개용 (결과만)** |
| `python software/dashboard/ecg_dashboard.py --synthetic -o software/dashboard/dashboard_demo.html` | 합성 심전도 데모 |

옵션: 전원 주파수가 50 Hz면 `--mains 50`, 출력 경로는 `-o`

### 개인용과 공개용

| | 개인용 (기본) | 공개용 (`--public`) |
|---|---|---|
| 분석 결과 (박동, 심박수, HRV, 품질, 부정맥, 이상 탐지) | 있음 | 있음 |
| 필터 후 심전도 | 전체 기록 | 기록마다 10초 한 구간 (품질이 가장 좋은 곳) |
| 원신호 | 있음 | 없음 |
| Git | **올라가지 않음** (`software/dashboard/*.html`은 git-ignore) | `docs/dashboard/index.html`로 올라감 |

페이지를 열 때 plotly.js를 cdn.jsdelivr.net에서 받으므로 인터넷 연결이 필요합니다. 데이터는 파일 안에만 있고 어디로도 보내지 않습니다.

필요한 것: Python 3, numpy, scipy (`algorithm/`과 같음)

> 실험용 단일 리드 분석입니다. 의료기기가 아니며 진단이 아닙니다.
