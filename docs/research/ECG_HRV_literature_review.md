# 한 줄 심전도가 잡는 것과 놓치는 것

> 이 문서는 개인 프로젝트용 문헌 정리이며 의료기기 판정이나 진단이 아니다. 이 전제는 여기서 한 번만 적는다.

AD8232 2전극 단일 유도(single-lead) 심전도는 **리듬(rhythm), 즉 RR 간격의 타이밍과 규칙성**을 보는 데는 쓸 만하다. 반대로 **P파 형태, 조동파(flutter wave), 각차단(BBB) 모양, 심실빈맥(VT)과 변행전도(aberrancy) 구별, ST 변화처럼 공간 벡터가 필요한 판단**에는 원리적으로 약하다. 상용 단일 유도 기기도 같은 한계를 가진다. Apple Watch ECG 앱은 "분류 가능한" 기록에서 심방세동(AF) 민감도 98.3%, 동리듬 특이도 99.6%를 보였다. 그러나 실제 비교 연구에서는 기록의 **17~26%가 "판정 불가(inconclusive)"**로 나왔고, AF 이외의 부정맥은 의사가 다시 읽어도 성능이 낮았다. HRV는 5분 휴식 기록 기준 건강 성인 평균이 **SDNN 약 50 ms, RMSSD 약 42 ms**다. 하지만 호흡, 심박수, 자세, 이소성 박동(ectopic beat)에 크게 흔들린다. 특히 **분당 8.5회보다 느린 호흡은 호흡성 동성부정맥(RSA)을 LF 대역으로 옮겨 LF/HF를 부풀린다.** 낮은 HRV는 사망·심질환과 일관되게 **연관(association)**되지만, 멘델 무작위화(MR)와 미주신경자극 RCT는 **인과(causation)를 지지하지 않는다.** 스트레스·우울·불안과 HRV의 연관도 집단 수준의 작은~중간 효과(Hedges' g 약 −0.3~−0.5)라서 개인 판정에는 쓸 수 없다. 따라서 이 프로젝트에 맞는 설계는 "진단"이 아니라 신호 품질 게이트를 통과한 기록에서 **명시적 임계값을 넘는 리듬 이상**만 녹색/황색/적색으로 표시하는 것이다. HRV는 같은 조건에서 잰 **개인 기준선 대비 추세**로만 다루는 것이 근거에 가장 충실하다.

### 근거 등급 표기

이 보고서는 숫자마다 출처의 성격을 아래처럼 표시한다. 연구 노트가 원문 PDF 대신 검색 요약이나 벤더 자료로 확인한 수치는 그렇다고 밝힌다.

| 표기 | 의미 |
|---|---|
| **[G]** | 가이드라인 정의·권고. 학회 공식 요약(ACC "Guidelines Made Simple" 등)으로 확인 |
| **[G-2차]** | 가이드라인 내용이지만 벤더 브로슈어, 검색 스니펫, 2차 리뷰를 거쳐 확인 |
| **[MA]** | 메타분석·체계적 문헌고찰 |
| **[OBS]** | 개별 관찰 코호트 연구 |
| **[RCT]** | 무작위 대조 시험 |
| **[MR]** | 멘델 무작위화(유전적 인과 추론) |
| **[REF]** | 교육용 레퍼런스(LITFL 등). 임상 합의를 정리한 자료이며 가이드라인 원문은 아님 |
| **[VEN]** | 제조사·업계 후원 자료 또는 FDA 허가 요약 |
| **[추론]** | 문헌을 근거로 한 설계상 추론. 직접 검증된 수치는 아님 |
| **[미검증]** | 출처 품질이 낮거나 원문 확인 실패 |

## 단일 유도는 RR 타이밍을 보고, P파·조동파·QRS 축은 놓친다

부정맥 감별은 결국 세 가지 질문으로 압축된다. **박동 간격이 규칙적인가, 각 QRS 앞에 정상 P파가 있는가, QRS가 좁은가 넓은가.** 단일 유도는 첫 번째 질문에 강하고, 두 번째와 세 번째에는 신호 방향과 크기에 따라 결과가 달라진다. 단일 유도 심전도는 "한 벡터 방향으로만" 기록하기 때문에 P파 같은 저진폭 활동을 잘못 읽을 수 있다. 이 문제는 특히 AF 이외의 부정맥에서 두드러진다([Southampton eprint](https://eprints.soton.ac.uk/501107), 검색 스니펫 수준). Apple Watch와 CART 반지를 비교한 다기관 연구에서도 두 기기 모두 AF 이외의 부정맥에 대한 성능이 나빴다. 의사가 판독해도 AF와 동리듬에서만 개선되었고 다른 부정맥은 "여전히 제한적"이었다([JMIR Cardio 2025](https://cardio.jmir.org/2025/1/e62719), 스니펫 수준).

**심방세동(AF)**은 단일 유도로 가장 잘 잡히는 부정맥이다. 정의는 불규칙하게 불규칙한(irregularly irregular) RR, P파 소실, 등전위 기저선 부재다. 세동파(f-wave)는 0.5 mm 미만으로 작을 수 있고 주로 V1에서 보인다. f파가 P파처럼 보여 오진되는 경우도 있다([LITFL AF](https://litfl.com/atrial-fibrillation-ecg-library/)) [REF]. 그래서 단일 유도에서는 f파를 찾기보다 RR 불규칙성(RMSSD/CV, 엔트로피, 흩어진 Poincaré 산점도)과 일관된 P파의 부재를 함께 보는 편이 견고하다 [추론]. 임상 AF로 부르려면 **단일 유도 또는 12유도에서 30초 이상** 기록되어야 한다. 이 기준은 ESC 2020 가이드라인에서 Class I로 제시된 것으로 알려져 있지만, 연구 노트는 벤더 브로슈어로만 확인했다([AliveCor ESC 브로슈어](https://alivecor.com/resource-hub/AC_ESC%20Brochure%20FNL.pdf)) [G-2차]. ESC 2024는 "30초라는 정의는 검증이 필요하다"고 스스로 근거 공백으로 명시했다([ESC 2024 Essential Messages](https://escardio.org/static-file/Escardio/Guidelines/Products/Essential%20Messages/2024%20EM/Essential%20Messages_2024%20AFib.pdf)) [G]. 2023 ACC/AHA 가이드라인은 기기로 감지된 AF를 **잡음(artifact)을 배제하는 육안 확인을 거친 뒤에만** 진단하라고 한다([ACC 2023 AF](https://www.acc.org/Guidelines/Guidelines/2023/11/30/12/05/Atrial-Fibrillation-2023-Guideline)) [G-2차]. AF와 혼동되는 경우는 세 가지다. 잦은 PAC/PVC는 "규칙적으로 불규칙한" 패턴을 만들어 Poincaré 그림에서 군집을 이룬다. 호흡을 따라 RR이 서서히 변하는 동성부정맥(sinus arrhythmia)은 P파가 유지된다. 움직임·근전도 잡음은 가짜 R파를 만든다. AF 알고리즘이 쓰는 COSEn은 MIT-BIH AF 데이터베이스에서 AUC 약 92.8%를 보였지만, 이소성 박동이 섞인 동리듬과 심방조동을 오분류했다([PMC7512487](https://pmc.ncbi.nlm.nih.gov/articles/PMC7512487)) [OBS, 검색 요약]. 연구 간에 합의된 단일 RMSSD·엔트로피 컷오프는 없다.

**심방조동(atrial flutter)**은 단일 유도가 가장 놓치기 쉬운 리듬이다. 심방이 분당 약 300회로 규칙적으로 뛰며 톱니 모양 조동파는 II, III, aVF와 V1에서 잘 보인다. 2:1 전도면 심실 박동수가 **약 150 bpm**이 되고 조동파는 "매우 보기 어렵다"([LITFL Flutter](https://litfl.com/atrial-flutter-ecg-library/)) [REF]. 리드 I은 하벽 축과 거의 수직이므로 손목-손목 유도에서는 조동파가 더 작아질 것으로 예상된다 [추론]. 단일 유도 검출기가 현실적으로 할 수 있는 일은 두 가지다. 하나는 호흡이나 활동과 무관하게 약 150 bpm에 고정된 규칙적 빈맥을 표시하는 것이고, 다른 하나는 RR이 조동 주기(약 200 ms)의 정수배로 몰리는 변동 전도 패턴을 표시하는 것이다.

**상심실성 빈맥(SVT: AVNRT, AVRT)**은 QRS 폭 120 ms 미만, **분당 약 140~280회의 규칙적 빈맥**이다. **갑자기 시작하고 갑자기 끝나며**, 역행성 P파는 QRS 속에 숨거나 하벽 유도에서 음성으로 보인다([LITFL SVT](https://litfl.com/supraventricular-tachycardia-svt-ecg-library/)) [REF]. 동성빈맥은 박동마다 조금씩 변하고, AVNRT/AVRT는 보통 170~250 bpm으로 더 빠르다([LITFL Flutter](https://litfl.com/atrial-flutter-ecg-library/)) [REF]. 단일 유도에서 쓸 단서는 1~2박 사이의 급격한 심박수 도약, 빈맥 중 매우 낮은 RR 변동, 그리고 정상 PR을 가진 양성 P파의 유무다. AVNRT, AVRT, 심방빈맥을 서로 구별하려면 다유도 P파/RP 분석이 필요하다.

**PAC와 PVC**는 조기성(prematurity), QRS 모양, 휴지기(pause)로 구별한다. PVC는 **QRS 120 ms 이상의 기괴한 모양에 앞선 P파가 없고**, 보통 앞뒤 RR의 합이 기본 RR의 두 배인 **완전 보상성 휴지기**를 가진다([LITFL PVC](https://litfl.com/premature-ventricular-complex-pvc-ecg-library/)) [REF]. PAC는 모양이 다른 조기 P파 뒤에 좁은 QRS가 오고, 휴지기가 두 배에 못 미친다(비보상성). 조기 PAC는 변행전도로 넓은 QRS를 만들 수 있다. P파 없이 차단된 PAC는 동정지나 2도 방실차단처럼 보일 수 있다([LITFL PAC](https://litfl.com/premature-atrial-complex-pac/)) [REF]. 이단맥(bigeminy)은 한 박 걸러, 삼단맥(trigeminy)은 세 번째 박마다 조기 박동이 나오는 패턴이다. 두 개 연속은 couplet이고, **분당 100회 초과에서 3~30개 연속이면 비지속성 심실빈맥(NSVT)**이다. 100 bpm 미만이면 "심실 리듬"으로 부른다(LITFL PVC) [REF]. 한 유도에서 잰 QRS 폭은 전체 탈분극 시간을 과소평가할 수 있다. 그래서 단일 유도에서는 절대값 120 ms보다 본인의 정상 박동 템플릿과의 형태 불일치(template correlation), 조기성 비율, 휴지기 비율((앞 RR + 뒤 RR) / (2 × 기본 RR)이 1.0에 가까우면 PVC형)을 함께 쓰는 것이 실용적이다 [추론].

**심실빈맥(VT)**은 분당 100회를 넘는 3개 이상의 연속 심실성 박동이다. 30초 안에 저절로 끝나면 비지속성, 30초를 넘거나 처치가 필요하면 지속성이다. QRS가 160 ms를 넘을 만큼 매우 넓으면 VT 쪽이다([LITFL VT](https://litfl.com/ventricular-tachycardia-monomorphic-ecg-library/)) [REF]. 연구 노트는 2017 AHA/ACC/HRS 원문에서 이 정의를 직접 확인하지 못했다. VT 감별 기준 대부분은 흉부 유도가 필요하다(방실해리, 포획·융합 박동, 흉부 유도 일치성(concordance), V1/V6 형태). 그래서 단일 유도에서 할 수 있는 안전한 표현은 "정상 템플릿과 다른 넓은 박동이 100 bpm을 넘는 속도로 3개 이상 이어짐"까지다 [추론]. 변행전도를 동반한 SVT, 기존 각차단, 움직임 잡음이 모두 같은 모양을 만들 수 있으므로 이것을 "VT"라고 부르면 안 된다.

**서맥·빈맥·동정지·방실차단**의 숫자 정의는 2018 ACC/AHA/HRS 서맥 가이드라인이 가장 명확하다. **동서맥은 동리듬에서 50 bpm 미만**(전통적인 60이 아님), **동정지(sinus pause)는 마지막 심방 탈분극 후 3초 넘게 동결절이 탈분극하지 않는 것**이다. 1도 방실차단은 PR 200 ms 초과다. Mobitz I은 PR이 점점 길어지다 한 박이 빠지고, Mobitz II는 PR이 일정한 채로 한 박이 빠진다. 고도 방실차단은 연속 2개 이상의 P파가 전도되지 않는 것이고, 3도는 방실 전도의 증거가 전혀 없는 것이다([ACC Guidelines Made Simple 2018 Bradycardia](https://www.acc.org/-/media/Non-Clinical/Files-PDFs-Excel-MS-Word-etc/Guidelines/2018/Guidelines_Made_Simple_2018_Bradycardia.pdf)) [G]. 이 가이드라인은 정상 심박수를 50~100 bpm으로 설명한다([ACC 보도자료 2018](https://www.acc.org/about-acc/press-releases/2018/11/06/13/31/societies-publish-new-guidance-for-the-treatment-of-slow-irregular-heartbeats)) [G]. 동성빈맥 100 bpm 초과는 관례적 기준이다(LITFL) [REF]. 방실차단의 모든 진단은 P파와 QRS의 관계를 봐야 한다. 손목 리드 I처럼 P파가 작고 잡음이 많으면 RR 열의 간접 신호만 남는다. Mobitz I은 휴지기 직전에 RR이 점점 짧아지는 "군집 박동(group beating)"으로, 탈락 박동은 주변의 약 2배인 RR로 나타난다. 2:1 차단은 P파가 안 보이면 단순 동서맥과 구별되지 않는다 [추론].

| 리듬 | 핵심 심전도 기준 | 단일 유도에서 가능한 것 | 단일 유도의 한계 | 출처 등급 |
|---|---|---|---|---|
| AF | 불규칙한 불규칙 RR, P파 없음, 기저선 없음 | RR 불규칙성 + P파 부재로 선별, ≥30 s 지속 | f파가 작음, 잦은 PAC/PVC·잡음과 혼동 | [G-2차]/[REF] |
| 심방조동 | 약 300/분 톱니파, 2:1이면 약 150 bpm | 150 bpm 고정 규칙 빈맥, RR이 정수배로 군집 | 조동파는 II/III/aVF/V1에서 보임, 리드 I에서는 거의 안 보임 | [REF] |
| SVT | 140~280 bpm 규칙·좁은 QRS, 급시작·급종료 | 급격한 HR 도약 + 낮은 RR 변동 | AVNRT/AVRT/AT 구분 불가 | [REF] |
| PAC vs PVC | 조기 P + 좁은 QRS + 비보상 휴지기 vs 넓은 QRS + P 없음 + 보상 휴지기 | 조기성, 템플릿 불일치, 휴지기 비율 | 변행 PAC, 차단 PAC, 한 유도 QRS 폭 과소평가 | [REF]/[추론] |
| 이단맥/삼단맥 | 1:1 / 2:1 교대 조기 박동 | 패턴 계수 | 원인 박동(심방성/심실성) 판정은 위와 같은 한계 | [REF] |
| NSVT/VT | 넓은 QRS ≥3연속 >100 bpm, <30 s / ≥30 s | "넓은 이형 박동 run" 표시 | 변행 SVT·각차단·잡음과 구별 불가 | [REF] |
| 동정지 | >3 s | RR 공백 검출 | R파 누락·접촉 불량과 혼동 | [G] |
| 방실차단 | PR·P-QRS 관계 | 탈락 박동, 군집 박동 | P파가 안 보이면 아형 판정 불가 | [G]/[추론] |
| 동서맥/동빈맥 | <50 / >100 bpm | 잘 됨 | 수면, 운동선수, 각성 상태 문맥 필요 | [G]/[REF] |

흉부에 붙인 2전극은 손목보다 유리하다. 전극 축을 변형 리드 II나 CM5 방향으로 맞추면 P파가 커져 PAC, 방실차단, 조동 판단이 나아질 것으로 예상된다. 정량화된 문헌은 확인되지 않았다 [추론].

## 상용 기기의 95%대 정확도는 판정 불가 기록을 뺀 숫자다

상용 기기 정확도에서 가장 중요한 사실은 헤드라인 수치의 분모다. Apple ECG 앱의 FDA De Novo 연구(602명, 12유도 대조)에서 AF 민감도 98.3%, 동리듬 특이도 99.6%는 **분류 가능한 기록에만** 해당한다([FDA DEN180044 요약](https://fda.innolitics.com/device/DEN180044)) [VEN]. FDA 검토서에 따르면 심박수가 **120 bpm 초과이거나 50 bpm 미만인 기록은 "분류 불가"로 처리되어 계산에서 빠졌다**([FDA DEN180044 검토서](https://public4.pagefreezer.com:443/content/FDA/01-05-2022T09:22/https://www.accessdata.fda.gov/cdrh_docs/reviews/DEN180044.pdf)) [VEN]. 독립 연구(Abu-Alrub 등)에서는 민감도 87%, 특이도 86%, 분류 불가 9.5%로 떨어졌다([PMC9795256](https://pmc.ncbi.nlm.nih.gov/articles/PMC9795256)) [OBS]. 다섯 기기를 직접 비교한 BASEL Wearable Study의 판정 불가 비율은 Apple Watch 6 18%, Samsung Galaxy Watch 3 17%, Fitbit Sense 21%, Withings ScanWatch 24%, KardiaMobile 26%였다. 그런데 심장내과 의사가 직접 보면 **969건 중 955건(99%)**에서 리듬을 판정할 수 있었다([PubMed 36858690](https://pubmed.ncbi.nlm.nih.gov/36858690/)) [OBS, 초록 요약]. 심부전 환자에서는 Apple 단일 유도 기록 208건 중 약 13%가 판정 불가, 약 21%가 빠른 심박수 때문에 해석 불가였다([PMC11312360](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11312360/)) [OBS]. KardiaMobile은 NICE 검토에서 기록 단위 민감도 92~99%, 특이도 92~98%, 분류 불가 9.6~27.6%였다([NICE MTG64](https://www.nice.org.uk/guidance/MTG64/chapter/3-evidence)) [G-2차]. 자원이 부족한 에티오피아 지역사회 연구에서는 민감도 80.3%, 특이도 82.2%로 낮아졌다([PMC8752409](https://pmc.ncbi.nlm.nih.gov/articles/PMC8752409)) [OBS].

PPG(광혈류) 기반 불규칙 리듬 알림은 성격이 다르다. Apple Heart Study(약 42만 명)에서 알림을 받은 사람은 **0.52%**에 불과했고, 알림의 동시 AF 양성예측도(PPV)는 0.84였다. 하지만 나중에 패치를 붙인 사람 중 AF가 확인된 비율은 34%였다([PMC8112605](https://pmc.ncbi.nlm.nih.gov/articles/PMC8112605)) [OBS, 업계 후원]. Fitbit Heart Study는 **연속 11개의 불규칙 5분 타코그램(30분 이상)**을 요구해 PPV 98.2%를 얻었다. 그 대가로 짧은 발작성 AF는 설계상 놓친다([PMC9640290](https://pmc.ncbi.nlm.nih.gov/articles/9640290)) [OBS, 업계 후원]. 높은 PPV는 높은 민감도를 뜻하지 않으며, 두 연구 모두 놓친 AF를 측정하도록 설계되지 않았다.

공개 벤치마크도 같은 메시지를 준다. AliveCor 단일 유도 데이터로 치른 PhysioNet/CinC 2017 챌린지(학습 8,528건, 300 Hz)의 최고 점수는 **F1 평균 0.83으로 4팀 공동 1위**였다([PhysioNet Challenge 2017](https://physionet.org/content/challenge-2017/1.0.0/)) [OBS]. 3클래스 평균인지 Noisy 포함 4클래스인지는 자료 간에 서술이 엇갈려 연구 노트에서 미확정이다. AF와 정상의 구분은 거의 풀린 문제지만 "기타 리듬"과 잡음을 AF와 떼어 내는 일은 여전히 어렵다는 뜻이다. QRS 검출의 기준점인 Pan-Tompkins(1985)는 MIT-BIH 부정맥 DB에서 **QRS의 99.3%를 검출**했다([Pan & Tompkins 1985](https://people.ece.cornell.edu/land/courses/ece5030/labs/s2014/Pan_Tompkins.pdf)). 재구현 평가에서는 Se 98.87%, PPV 99.14%였다([AIMS MBE 2023](https://aimspress.com/article/doi/10.3934/mbe.2023848)). 이 수치는 깨끗한 홀터 데이터의 상한이다. 건식 전극이나 손목 기록에서 계산한 PVC 부담, 휴지기 같은 박동 단위 지표는 이보다 덜 믿을 만하다 [추론].

가이드라인의 태도는 신중하다. 2023 미국 가이드라인은 고품질 소비자 기기를 **이미 AF가 있는 환자의 재발 모니터링**에는 권하지만 새 AF 발견용으로는 지지하지 않는다([ACC 뉴스 요약](https://www.acc.org/Latest-in-Cardiology/Articles/2023/11/29/18/58/New-ACC-AHA-Guideline-Focuses-on-Diagnosis-Management-of-AFib-gl-af)) [G-2차]. ESC 2024는 웨어러블 근거가 "명확한 지침을 주기에는 아직 너무 희박하다"고 했다([PMC11666470](https://pmc.ncbi.nlm.nih.gov/articles/PMC11666470)) [G-2차]. USPSTF 2022는 50세 이상 무증상 성인의 AF 선별검사에 **"I"(근거 불충분)** 등급을 주었다. 유병률이 낮은 집단에서는 1회 선별이 진양성보다 위양성을 더 많이 만들어 불안과 추가 검사를 유발할 수 있다고 경고했다([USPSTF](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/atrial-fibrillation-screening); [AAFP](https://www.aafp.org/about/news/afib-screening-2022-update)) [G]. 개인 기기에 주는 함의는 두 가지다. **"판정 불가"를 정식 출력으로 두어야 하고, 경고 문구는 위양성 비용을 고려해 확인 검사를 권하는 수준에 머물러야 한다.**

## HRV는 측정 조건이 숫자보다 크게 움직인다

HRV 표준은 1996 Task Force가 정했다. 연구 노트는 원문을 직접 확인하지 못했고 Shaffer & Ginsberg 2017을 통해 인용했다. 단기 기록은 5분, 장기 기록은 24시간이다. 주파수 대역은 VLF 0.0033~0.04 Hz, **LF 0.04~0.15 Hz, HF 0.15~0.40 Hz**이고, 최소 기록 길이는 HF 1분, LF 2분, VLF 5분이다([Shaffer & Ginsberg 2017](https://www.frontiersin.org/articles/10.3389/fpubh.2017.00258/full)). 초단기 측정에서는 RMSSD가 가장 견고하다. Lifelines 코호트 3,387명에서 10초 RMSSD는 5분값과 r ≈ 0.85, 120초는 r = 0.986이었다. SDNN은 10초에서 r ≈ 0.76으로 편향이 컸다([Munoz 2015](https://europepmc.org/article/MED/26414314)) [OBS]. 5분값과 r ≥ 0.90을 얻는 최소 구간은 SDNN·RMSSD 60초, LF 90초, LFnu·HF 180초, VLF 270초다(Shaffer & Ginsberg 2017). Task Force는 샘플링 200 Hz 이상, Laborde는 125 Hz 이상(RSA가 작으면 500 Hz)을 권한다([Laborde 2017](https://www.frontiersin.org/articles/10.3389/fpsyg.2017.00213/full)). 이 프로젝트의 1 kSPS는 충분하다.

건강 성인의 5분 정상치로 가장 많이 인용되는 것은 Nunan 2010 체계적 문헌고찰(44개 연구, 21,438명)이다([Europe PMC 20663071](https://europepmc.org/article/MED/20663071)) [MA]. 대규모 코호트인 ELSA-Brasil은 약물을 쓰지 않는 건강 성인 2,874명으로 성별 기준치를 냈다([Europe PMC 29292837](https://europepmc.org/article/MED/29292837)) [OBS].

| 지표 (5분 휴식) | Nunan 2010 평균 (SD) | 연구 평균 범위 | ELSA-Brasil 남 / 여 |
|---|---|---|---|
| RR 간격 | 926 (90) ms | 785–1160 | HR 64 / 68 bpm |
| SDNN | 50 (16) ms | 32–93 | 43.7 / 40.3 ms |
| RMSSD | 42 (15) ms | 19–75 | – |
| LFnu | 52 (10) | 30–65 | – |
| HFnu | 40 (10) | 16–60 | 39.4 / 50.4 |
| LF/HF | 2.8 (2.6) | 1.1–11.6 | 2.30 / 1.33 |

KORA와 ELSA-Brasil 모두 **거의 모든 HRV 지표가 나이와 함께 감소**했다. 여성은 HFnu가 높고 LF/HF가 낮았으며, 이 성차는 60세 이후 사라졌다([Voss 2015](https://europepmc.org/article/MED/25822720)) [OBS]. 스펙트럼 절대 파워는 개인 간 변동이 최대 260,000%에 달했다(Nunan 2010). 연령대별 RMSSD 표는 연구 노트에서 추출하지 못했으므로, 나이 보정 비교가 필요하면 Dantas 2018 원표를 직접 봐야 한다. 단기 SDNN(약 40~50 ms)과 24시간 SDNN은 다른 양이다. 24시간 SDNN의 "<50 ms 불건강, >100 ms 건강" 구간(Shaffer & Ginsberg 2017)이나 심근경색 후 예후 컷오프를 5분 값에 적용하는 것은 범주 오류다.

단기 기록을 왜곡하는 주된 교란 변수는 호흡, 심박수 자체, 자세, 카페인·알코올·식사·운동, 시간대, 이소성 박동이다. Laborde 2017은 다음 표준화를 권한다. 측정 전 24시간 금주, 2시간 동안 카페인과 식사 금지, 전날 고강도 운동 금지, 같은 시간대에 측정, 앉은 자세로 5분 이상 안정 후 기록, 두 번 이상 측정해 평균. 또한 **자동 잡음 보정에만 의존하지 말고 육안으로 확인하라**고 강조한다. 예시에서는 필터 선택 하나로 미주신경 지표가 11% 달라졌다([Laborde 2017](https://www.frontiersin.org/articles/10.3389/fpsyg.2017.00213/full)). 잘못 잡힌 박동 하나가 초단기 HRV를 왜곡할 수 있다([Shaffer 2020](https://europepmc.org/article/MED/33328866)). Buchheit는 이소성 박동 하나가 흔한 HRV 지표를 **최대 50%까지** 바꿀 수 있다고 썼다([Buchheit 2014](https://www.frontiersin.org/articles/10.3389/fphys.2014.00073/full)). HRV는 RR 간격이 길수록 수학적으로 커지므로 HRV 변화의 일부는 심박수 변화다. 그래서 HRV는 항상 평균 심박수와 함께 보고해야 한다([de Geus 2019](https://europepmc.org/article/MED/30357862)).

**호흡은 이 프로젝트에서 가장 중요한 교란 변수다.** HF 파워가 미주신경 긴장도를 반영하는 것은 **호흡이 분당 9~24회일 때뿐**이다(Laborde 2017). **호흡이 분당 8.5회(주기 7초)보다 느려지면 미주신경성 호흡 진동이 LF 대역으로 넘어간다.** 분당 6회 호흡은 약 0.1 Hz, 분당 7.5회는 약 0.125 Hz에 스펙트럼 피크를 만든다(Shaffer & Ginsberg 2017). 이 경우 LF 파워와 LF/HF는 커지고 HF는 작아지지만, 생리적으로 변한 것은 호흡뿐이다. RMSSD는 HF보다 호흡수의 영향을 덜 받는다(Laborde 2017).

**LF/HF를 "교감-부교감 균형(sympathovagal balance)"으로 읽는 해석은 근거가 약하다.** Billman 2013은 이 해석의 전제 세 가지를 반박했다. LF가 주로 교감신경을 반영한다는 것, HF가 미주신경만 반영한다는 것, 둘이 늘 상반되게 움직인다는 것이다. 직접 측정한 교감신경 활동은 LF 파워와 상관이 없었다([Billman 2013](https://www.frontiersin.org/articles/10.3389/fphys.2013.00026/full)). 휴식 시 LF는 주로 압반사(baroreflex) 기능을 반영한다. 누운 자세의 log LF는 압반사-심장미주 기울기와 r = 0.72로 상관했다. 압반사가 낮은 사람은 심장 교감신경 분포가 정상이든 아니든 LF가 낮았다([Moak 2007](https://europepmc.org/article/MED/17997358)) [OBS]. HRV 논문의 약 65%가 여전히 LF/HF로 결론을 내리지만 Laborde는 이 지표에 의존하지 말라고 권한다. Framingham에서도 **LF/HF만 유일하게 심장 사건을 예측하지 못했다**([Tsuji 1996](https://europepmc.org/article/MED/8941112)) [OBS].

## 낮은 HRV는 질병의 신호이지 원인이 아니다

낮은 HRV와 나쁜 예후의 연관은 강하고 반복 재현되며, 독립적이다. 심근경색 후 808명을 추적한 Kleiger 1987에서 24시간 **SDNN <50 ms 군의 사망 상대위험은 >100 ms 군의 5.3배**였고, 박출률을 보정해도 유지됐다([Europe PMC 3812275](https://europepmc.org/article/MED/3812275)) [OBS]. ATRAMI(1,284명)에서는 SDNN <70 ms의 다변량 HR이 3.2였다. SDNN과 압반사가 모두 낮으면 2년 사망률이 17%, 모두 보존되면 2%였다([Europe PMC 9482439](https://europepmc.org/article/MED/9482439)) [OBS]. 심근경색 후 27개 연구를 묶은 2024 메타분석의 저SDNN-심장사망 RR은 4.19였다([Europe PMC 38489897](https://europepmc.org/article/MED/38489897)) [MA]. 심혈관질환이 없는 일반 인구에서는 효과가 작아진다. Framingham(평균 53세, 2,501명)에서 ln SDNN 1 SD 감소당 심장 사건 HR은 1.47이었다(Tsuji 1996) [OBS]. 37개 표본, 38,008명을 묶은 Jarczok 2022 메타분석에서 **5분 RMSSD 최하위 사분위의 사망 HR은 1.56**이었다([Europe PMC 36243195](https://europepmc.org/article/MED/36243195)) [MA]. 5분 RMSSD를 직접 지지하는 근거는 이 연구가 사실상 유일하다. ARIC 연구자들은 일반 인구에서 이 연관을 "modest"라고 표현했다([Kubota 2017](https://europepmc.org/article/MED/29033120)) [OBS]. 당뇨에서 HRV 저하는 심장 자율신경병증(CAN)의 진단 요소다. CAN은 당뇨인의 약 20%에 있고, 나이와 유병 기간에 따라 약 65%까지 늘며, 사망 위험 지표로 쓰인다([Toronto Consensus](https://europepmc.org/article/MED/21695768)) [G].

인과 근거는 반대 방향을 가리킨다. 유전적으로 예측한 SDNN, RMSSD, HF로 심혈관질환을 검정한 MR 연구에서 유의한 연관은 하나뿐이었다. 그마저 **유전적으로 높은 HF HRV가 심정지 위험 증가(OR 2.02)**와 연결되어 관찰 연구와 방향이 반대였다([Zhao 2024](https://europepmc.org/article/MED/37641564)) [MR]. Rotterdam 연구(12,334명)에서는 관찰상으로도 MR상으로도 **높은 SDNN·RMSSD가 새로 생기는 AF와 연관**됐다(MR OR 1.60, 1.56)([Geurts 2023](https://europepmc.org/article/MED/35962833)) [MR]. HRV를 올리는 개입도 결과를 바꾸지 못했다. 심부전 환자 707명에게 미주신경자극을 시행한 INOVATE-HF에서 사망 또는 심부전 악화는 30.3% 대 25.8%(HR 1.14, p = 0.37)로 이득이 없었다([Gold 2016](https://europepmc.org/article/MED/27058909)) [RCT]. 스트레스 관리와 바이오피드백은 단기 미주신경 HRV를 조금 올렸지만(d+ 약 0.27~0.31) 결과 지표 자료는 없다([Gathright 2024](https://europepmc.org/article/MED/38478157)) [MA]. 종합하면 **낮은 HRV는 구조적 심질환, 압반사 손상, 당뇨, 노화를 반영하는 위험 표지자(risk marker)**다. "HRV를 올리면 건강해진다"는 인과 주장은 현재 근거로 지지되지 않는다. 또 AF나 잦은 이소성 박동이 있으면 HRV가 "높게" 나오는데, 이것은 건강이 아니라 부정맥의 산물이다. HRV를 보고하기 전에 비동성 박동을 반드시 걸러야 하는 이유다.

## 스트레스와 감정은 HRV로 집단 차이만 보이고 개인은 못 가린다

급성 정신적 스트레스(TSST, 암산, Stroop, 발표)에서 가장 일관된 반응은 **미주신경 철회(vagal withdrawal)**다. HF와 RMSSD류가 감소하고 심박수가 오르며, LF/HF는 오른다고 보고된다. Castaldo 2015 메타분석(12편, 758명)은 HF 유의 감소와 LF/HF 유의 증가를 확인했다([Castaldo 2015](https://wrap.warwick.ac.uk/69425/)) [MA]. Kim 2018(37편)도 같은 방향이었다([PMID 29486547](https://pubmed.ncbi.nlm.nih.gov/29486547/)) [MA]. 두 리뷰 모두 접근 가능한 초록에 표준화 효과 크기를 제시하지 않아 "얼마나"는 불분명하다. 한 가지 주의할 점이 있다. TSST는 말하기를 포함하므로 실험실 스트레스에서 보이는 HF 감소의 일부는 스트레스가 아니라 호흡 패턴 변화일 가능성이 크다 [추론]. 직무 스트레스와 번아웃은 연구 10편 중 9편이 횡단 연구여서 인과 방향을 알 수 없고, 우울과 자율신경 변화가 겹친다([Järvelin-Pasanen 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6258751/)) [MA].

정신질환과의 연관은 일관되지만 크지 않다. 약물을 쓰지 않는 주요우울장애(2,250명 대 대조군 1,982명)에서 **RMSSD g = −0.46, HF g = −0.32**였다([Koch 2019](https://pubmed.ncbi.nlm.nih.gov/31239003/)) [MA]. 불안장애(2,086명)는 HF g = −0.29, 시간영역 g = −0.45였고 강박장애에서는 감소가 없었다([Chalmers 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4092363/)) [MA]. PTSD는 연구 간 차이가 크다. Schneider 2020은 작은~중간 효과를 보고했고([PMC7525781](https://pmc.ncbi.nlm.nih.gov/articles/PMC7525781/)), Ge 2020은 RMSSD g = −1.96이라는 매우 큰 효과를 보고했지만 이질성이 컸다([PMC6992856](https://pmc.ncbi.nlm.nih.gov/articles/PMC6992856/)) [MA]. 정규분포와 같은 분산을 가정하면 g = −0.3은 환자군과 대조군 분포가 약 88%, g = −0.46은 약 82% 겹친다는 뜻이다(연구 노트의 계산). **한 사람의 RMSSD로는 우울하거나 불안한지 거의 알 수 없다.** 또한 Kemp 2010에서 삼환계 항우울제는 HRV를 낮췄다. SSRI는 증상이 좋아져도 HRV를 정상화하지 못했으므로 HRV는 기분 회복을 추적하는 지표로도 부적합하다([Kemp 2010](https://pubmed.ncbi.nlm.nih.gov/20138254/)) [MA]. Thayer & Lane의 신경내장 통합 모델(neurovisceral integration)은 전전두엽-편도체 억제 회로로 휴식 시 미주신경 HRV를 "자기조절 능력"의 지표로 해석한다([Thayer & Lane 2009](https://pubmed.ncbi.nlm.nih.gov/18771686/)). 이 모델은 영향력 있는 이론이지만, 개인 수준에서 검증된 측정 도구는 아니다.

머신러닝 감정·스트레스 분류기의 헤드라인 수치는 부풀려져 있다. WESAD(15명, TSST)는 이진 스트레스 분류에서 최대 93%, 3클래스에서 80%를 보고했다([WESAD](https://www.eti.uni-siegen.de/ubicomp/home/datasets/icmi18/)). 이후 분석은 93%가 클래스 불균형 때문에 부풀려졌다고 지적했고, 균형 정확도 최고치는 87.4%였다([arXiv 2203.09669](https://arxiv.org/pdf/2203.09669)). 체계적 문헌고찰([Vos 등, arXiv 2209.15137](https://ar5iv.labs.arxiv.org/html/2209.15137))에 따르면 사실상 모든 연구가 30명 미만이었고, 검정력 분석을 한 ML 연구는 없었으며, 완전히 새로운 데이터셋으로 시험한 연구는 2편뿐이었다. K-fold 분할은 같은 사람을 학습과 시험에 섞어 정보를 누출시킨다. 데이터셋을 넘나드는 평가에서는 수작업 HRV 특징이 딥러닝보다 일반화가 잘 됐다([Prajod & André 2022](https://arxiv.org/abs/2210.06225)). EEG 감정 데이터(DEAP/DREAMER)에서는 참가자 독립 평가로 바꾸자 AUC가 0.69~0.71에서 **우연 수준(0.45~0.49)**으로 떨어졌다. 같은 특징으로 참가자 신원은 89~99.8% 정확도로 맞혔다([Pandilova 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13567904/)). ECG에도 같은 위험이 있다고 보는 것이 합리적이다 [추론]. 정리하면, 통제된 정지 상태에서 "휴식 대 급성 스트레스"를 개인 내 상대 지표로 보는 것은 그럴듯하다. 그러나 ECG 단독으로 감정의 정서가(valence)를 피험자 독립적으로 인식한다는 주장은 근거가 없다.

**Baevsky 스트레스 지수(SI)**는 RR 히스토그램으로 계산한다. SI = AMo / (2·Mo·MxDMn)이고, AMo는 최빈 구간 비율(%), Mo는 최빈 RR(초), MxDMn은 RR 최대-최소 범위(초)다. 러시아 우주의학에서 유래했다. 흔히 인용되는 구간(<50 낮음, 50~150 정상, 150~500 상승, >500 높음)은 **출처 표기가 없는 취미 앱 도움말 페이지**에서 나온 것이다([Uni-Trier HRV 앱](https://chomsky.uni-trier.de/android/apps/myapps/hrv/assets/html/baevsky_si.html)) [미검증]. 2024 Brain & Heart 논문은 Baevsky 기준으로 휴식 시 80~150을 정상, 스트레스 시 1.5~2배를 제시하면서도 정상 범위가 "여전히 정의되지 않았다"고 썼다. Kubios는 원래 값의 제곱근을 보고하는데, 그 가정으로도 값이 예상보다 높았다([Brain & Heart 2024](https://www.accscience.com/journal/BH/2/4/10.36922/bh.3503)). SI는 히스토그램 구간 폭(50 ms 또는 1/128 s), 기록 길이, 잡음 처리에 따라 달라진다. MxDMn이 최대-최소 범위이므로 잡음 박동 하나에 크게 흔들린다. 수학적으로는 "심박수가 높고 변동이 작다"를 다시 표현한 것이어서 심박수와 RMSSD/SDNN 이상의 정보를 거의 더하지 않는다 [추론]. 쓰려면 구간 폭, 원값인지 제곱근인지를 명시하고 본인 기준선 대비로만 해석해야 한다.

### 개인 HRV 기준선은 7일 이동평균과 개인 변동계수로 잡는다

근거가 가장 탄탄한 개인 추적법은 지구력 선수 연구(Plews, Buchheit)에서 나왔다. 기상 직후 같은 자세와 조건에서, 자연 호흡으로 1~5분(Buchheit는 5~10분)을 기록한다. 그리고 **lnRMSSD**를 계산한다. 하루 값의 변동계수(CV)는 **10~20%**이고, 휴식 시 전형적 오차는 약 12%다. 4회를 평균하면 잡음이 절반으로 준다([Buchheit 2014](https://www.frontiersin.org/articles/10.3389/fphys.2014.00073/full)). 하루 값은 수행 능력과 상관이 없었지만(r = −0.02), 4~7일 평균은 상관을 보였다(r = −0.25~−0.28). 그래서 주 3회 이상 유효 측정이 필요하다([Plews 2014](https://pubmed.ncbi.nlm.nih.gov/24334285/)) [OBS]. 의미 있는 최소 변화(SWC)는 개인 CV의 0.5배 정도로 잡는다. 부정적 적응을 판정하는 검증된 임계값은 없다(Buchheit 2014). 선수에서는 HRV 증가와 감소가 모두 과훈련과 연관될 수 있고, RR이 1000 ms를 넘으면 RMSSD가 오히려 낮아지는 "포화(saturation)"가 생긴다([Plews 2013](https://pubmed.ncbi.nlm.nih.gov/23852425/)). 이 근거는 주로 선수와 소규모 사례 연구에서 나왔으며, 일반인의 정신적 스트레스 추적에 대한 검증은 없다.

이 프로젝트에 적용하면 이렇다. 매일 같은 시각(기상 후 화장실 다녀온 뒤), 같은 자세로 1~2분 안정한 뒤 2~5분 기록하고, 말하지 않으며 호흡은 자연스럽게 둔다. RR을 정제할 때는 수정 비율을 기록하고, 수정이 약 5%를 넘는 기록은 버린다. 이 5%는 실용적 선택일 뿐 문헌 기준이 아니다. 기준선은 lnRMSSD 7일 이동평균, 장기 기준은 30~60일 평균 ± SWC로 하고, 휴식 심박수와 7일 CV를 함께 본다 [추론]. 의미 있는 신호는 **7일 평균이 개인 정상 범위를 며칠 이상 벗어나고 휴식 심박수 상승이 동반될 때**다. 이때도 수면, 음주, 질병, 운동, 카페인, 생리 주기 같은 문맥을 먼저 확인해야 한다. 이런 추적으로 개인이 결론 내릴 수 있는 것은 표준화된 조건에서의 본인 미주신경 긴장도 추세와 본인 생활 기록과의 연관까지다. 진단, 하루치 "스트레스 점수", 타인과의 절대값 비교, HRV 하락을 "정신적 스트레스"로 귀속하는 것은 할 수 없다.

## 녹색·황색·적색 경보는 신호 품질 게이트 뒤에 둔다

아래 규칙은 위 문헌에서 도출한 선별용 설계안이다. 모든 규칙의 전제는 **신호 품질 게이트**다. 생리적인 박동 모양, 안정된 기저선, 리드오프(lead-off)가 없는 상태가 확인되어야 한다. 리듬 판정에는 최소 30초 연속의 깨끗한 구간이 필요하다. 게이트를 통과하지 못하면 경보 대신 **"판정 불가 — 다시 측정"**을 출력한다. 상용 기기에서 판정 불가가 17~26%였다는 사실(BASEL)은 이 출력이 예외가 아니라 일상임을 보여 준다. 이 프로젝트의 첫 기록에서 표시된 두 곳이 모두 움직임 잡음이었던 것도 같은 이유다.

| 등급 | 조건 (명시적 임계값) | 근거 | 근거 강도 |
|---|---|---|---|
| **적색** (즉시 진료 / 응급) | 실신, 실신 직전, 흉통, 호흡곤란, 심한 두근거림이 측정된 리듬 이상과 함께 나타남 | 일반적 응급 원칙. 연구 노트에서 가이드라인·IFU 출처는 수집하지 못함. 서맥은 "증상과의 시간적 상관이 핵심"([ACC 2018](https://www.acc.org/-/media/Non-Clinical/Files-PDFs-Excel-MS-Word-etc/Guidelines/2018/Guidelines_Made_Simple_2018_Bradycardia.pdf)) | [G] 원칙 + 출처 미수집 |
| **적색** | 정상 템플릿과 다른 넓은 박동이 >100 bpm으로 **≥30초** 지속 (지속성 넓은 QRS 빈맥 의심) | 지속성 VT 정의 >30 s([LITFL VT](https://litfl.com/ventricular-tachycardia-monomorphic-ecg-library/)) | [REF], 2017 가이드라인 원문 미확인 |
| **적색** | 규칙적이고 느린 이탈 리듬에서 P파가 QRS와 무관하게 지나가는 패턴 (3도·고도 방실차단 의심), 또는 PR 일정한 채 박동 탈락 (Mobitz II 의심) | Mobitz II·고도·3도 방실차단은 증상과 무관하게 영구 박동기 권고([ACC 2018](https://www.acc.org/-/media/Non-Clinical/Files-PDFs-Excel-MS-Word-etc/Guidelines/2018/Guidelines_Made_Simple_2018_Bradycardia.pdf)) | [G]. 단 단일 유도 검출 신뢰도는 [추론] |
| **황색** (가까운 시일 진료, 기록 지참) | AF 의심 패턴(불규칙한 불규칙 RR + 일관된 P파 부재)이 **≥30초**. 반복되면 우선순위 상향 | 30 s 단일 유도 정의([ESC 2020 via AliveCor](https://alivecor.com/resource-hub/AC_ESC%20Brochure%20FNL.pdf)); ESC 2024는 30 s를 검증 필요로 명시 | [G-2차] |
| **황색** | 휴식 시 갑자기 시작하는 규칙적 좁은 QRS 빈맥 **≥150 bpm**, RR 변동 매우 낮음 (SVT 또는 2:1 조동 의심) | SVT 140~280 bpm 급시작, 조동 2:1 약 150 bpm([LITFL SVT](https://litfl.com/supraventricular-tachycardia-svt-ecg-library/); [LITFL Flutter](https://litfl.com/atrial-flutter-ecg-library/)) | [REF]. 150은 설계 임계값 |
| **황색** | 넓은/이형 박동 **≥3개 연속, >100 bpm, <30초** (NSVT 의심) | NSVT 정의([LITFL PVC](https://litfl.com/premature-ventricular-complex-pvc-ecg-library/)) | [REF] |
| **황색** | 깨어 있을 때 RR 공백 **>3초** (동정지 의심), 증상 없음 | 동정지 정의 >3 s([ACC 2018](https://www.acc.org/-/media/Non-Clinical/Files-PDFs-Excel-MS-Word-etc/Guidelines/2018/Guidelines_Made_Simple_2018_Bradycardia.pdf)) | [G] 정의. 박동기 기준이 아님에 유의 |
| **황색** | 이소성 박동 부담(PVC burden) **≥10%**가 여러 날 반복 | ESC 2022: EF가 낮고 PVC ≥10%면 PVC 유발 심근병증 고려([ACC 요약](https://www.acc.org/latest-in-cardiology/ten-points-to-remember/2022/09/02/14/23/2022-esc-guidelines-for-vas-esc-2022)); 관찰 연구 >24%(민감도 79%)([PMC8183869](https://pmc.ncbi.nlm.nih.gov/articles/PMC8183869)) | [G] (EF 저하 맥락) + [OBS] |
| **황색-낮음** (다음 정기 진료 때 상담) | 깨어 있는 휴식 HR이 반복 측정에서 **<50 bpm** 또는 **>100 bpm** 지속, 증상 없음 | 동서맥 <50([ACC 2018](https://www.acc.org/-/media/Non-Clinical/Files-PDFs-Excel-MS-Word-etc/Guidelines/2018/Guidelines_Made_Simple_2018_Bradycardia.pdf)), 빈맥 >100(LITFL 관례) | [G] / [REF] |
| **황색-낮음** | 주변 RR의 약 2배인 탈락 박동이나 군집 박동이 반복 | 방실차단·동방 이탈 차단 정의([ACC 2018](https://www.acc.org/-/media/Non-Clinical/Files-PDFs-Excel-MS-Word-etc/Guidelines/2018/Guidelines_Made_Simple_2018_Bradycardia.pdf)) | [G] 정의 + [추론] 검출 |
| **황색-낮음** | 수면 중 서맥·휴지기가 반복 | 박동기 적응증은 아니지만 수면무호흡 선별 고려(Class I)([ACC 2018](https://www.acc.org/-/media/Non-Clinical/Files-PDFs-Excel-MS-Word-etc/Guidelines/2018/Guidelines_Made_Simple_2018_Bradycardia.pdf)) | [G] |
| **녹색** (기록만) | 드문 단발성 PAC/PVC, 이단맥·삼단맥 짧은 구간, 부담 <10% | 위 PVC 부담 기준 미만 | [G]/[OBS] 기준의 반대 |
| **녹색** | 수면 중이거나 운동선수의 증상 없는 서맥·휴지기 | 미주신경성·수면 관련 서맥에 대한 박동기는 Class III(해로움)([ACC 2018](https://www.acc.org/-/media/Non-Clinical/Files-PDFs-Excel-MS-Word-etc/Guidelines/2018/Guidelines_Made_Simple_2018_Bradycardia.pdf)) | [G] |
| **녹색** | 호흡에 따라 서서히 변하는 RR + P파 유지 (동성부정맥) | AF 감별 기준([LITFL AF](https://litfl.com/atrial-fibrillation-ecg-library/)) | [REF] |
| **경보 아님** | HRV(RMSSD, SDNN, LF/HF, Baevsky SI)가 인구 정상치보다 낮거나 높음 | 개인 분포 겹침 82~88%, 인과 근거 없음, 측정 교란 큼(위 절) | [MA]/[MR]/[RCT] |
| **생활 점검 안내** | lnRMSSD 7일 평균이 개인 SWC 범위 아래로 며칠 이상 + 휴식 HR 상승 | [Buchheit 2014](https://www.frontiersin.org/articles/10.3389/fphys.2014.00073/full); [Plews 2014](https://pubmed.ncbi.nlm.nih.gov/24334285/) | [OBS] 선수 대상, 일반인 미검증 |

설계 원칙도 두 가지 덧붙인다. 첫째, 미국 가이드라인의 기기 감지 AF 구간(<5분, 5분~24시간, ≥24시간)과 ARTESiA(6분~24시간 무증상 AF에서 아픽사반으로 뇌졸중은 줄고 출혈은 늘었다)는 **심방 리드가 있는 이식형 기기**의 자료다([ACC Ten points](https://www.acc.org/latest-in-cardiology/ten-points-to-remember/2023/11/27/19/46/2023-acc-guideline-for-af-gl-af); [ARTESiA](https://openaccess.sgul.ac.uk/id/eprint/115973/1/nejmoa2310234.pdf)). 간헐적으로 측정하는 단일 유도 기기의 AF 부담 계산에 그대로 옮기면 안 된다. 둘째, 연구 노트에서 근거를 찾지 못한 임계값은 쓰지 말아야 한다. 휴지기 >2초나 >6초, 휴식 빈맥의 세부 기준이 그렇다. 2018 가이드라인은 "박동기를 권하는 최소 심박수나 휴지기 길이는 확립되지 않았다"고 명시한다.

**안전상 꼭 기억할 것:** 측정값과 상관없이 실신, 흉통, 숨참, 실신할 것 같은 어지러움이 있으면 기기를 다시 켜 보는 대신 응급 진료를 받아야 한다. 반대로 "정상" 결과가 이런 증상을 배제해 주지도 않는다. 단발성 기록은 발작성 부정맥을 놓친다.

## 이 보고서의 한계

연구 노트 상당수가 원문 대신 검색 스니펫, 벤더 자료, 2차 리뷰에 의존한다. 특히 ESC 2020/2024 AF 가이드라인의 30초 문구, 2023 ACC/AHA 원문, 2017 AHA/ACC/HRS 심실부정맥 가이드라인의 NSVT 정의와 PVC 부담 서술은 원문에서 확인하지 못했다. 1996 Task Force 원문도 Shaffer & Ginsberg를 거친 인용이다. Hillebrand 2013 수치는 연구 노트에서 원문 검증이 안 되어 이 보고서에서 뺐다. 연령·성별 단기 RMSSD 백분위표, 응급 증상의 가이드라인 출처, 휴지기 >2초/>6초 같은 실무 컷오프, 리드 I이나 손목 ECG에서 P파·조동파가 얼마나 보이는지에 대한 정량 자료도 확보하지 못했다. 경보 표의 150 bpm, 5% 편집 상한 같은 일부 수치는 문헌 정의를 바탕으로 한 설계 선택이다. 무엇보다 이 규칙들은 이 장치의 실제 기록에 대해 의사 판독과 비교해 검증된 적이 없다. 실제 성능은 상용 기기 수치보다 낮다고 가정하는 것이 안전하다.

## 결론

이번 조사로 바뀐 관점은, 단일 유도 개인 심전도에서 가장 큰 오류원이 알고리즘보다 **측정 조건**이라는 점이다. 부정맥 쪽에서는 잡음과 R파 누락이, HRV 쪽에서는 호흡과 이소성 박동이 결과를 지배한다. 그래서 이 프로젝트에서 가장 값어치 있는 기능은 더 정교한 분류기가 아니다. 엄격한 품질 게이트, 당당한 "판정 불가" 출력, 그리고 HRV와 함께 기록하는 호흡수다.

또 하나의 함의는 경보 체계를 둘로 나누어야 한다는 것이다. 리듬 경보는 가이드라인 정의(30초 AF, 3초 휴지기, 3박 이상 넓은 QRS run, 50/100 bpm)를 쓴다. HRV는 경보가 아니라 개인 추세 관리용이다. 낮은 HRV는 질병의 결과를 반영하는 표지자일 뿐 원인이 아니고, 집단 차이도 개인을 가를 만큼 크지 않다. 따라서 HRV 수치로 "의사에게 가 보라"고 말할 근거는 현재 문헌에 없다. 반대로 리듬 이상은 신호가 깨끗하다면 짧은 기록에서도 의사에게 보여 줄 가치가 있다.
