# 선별: 일목구름

> 선별 기준: **검증된 ~80% 적중** 저자·전략만 코어에 남김. 이번 조사(2026-11-28)에서 이 기준을 통과한 항목은 **0개**. 아래는 '기준 미달이지만 증거가 가장 좋은 것'을 각각 따로(섞지 않고) 남기고, 나머지는 버린 이유와 함께 기록했어요.

## 코어(검증된 ~80%)
**없음 (0개).**

## 남겨 둔 증거 (80% 미달이지만 근거 있음 — 각각 따로)
### Hedonist 시험: 일목 전환·기준선 교차 롱
- 증거: 승률 36% · n=6,901 · −0.21%
- 등급: B
- 판단: 80% 미달. 5조건 조합(구름·후행 등)의 시험은 아님 [2-3-01]

## 버린 것 / 코어 제외 (이유)
- kevinmck100 SuperIchi(2-2-07), Gabremoku Ichimoku Trend Oscillator, Itto Ryu Ichimoku: 읽을 수 있는 통계 없음(미검증).
- 일목 5조건 전체를 정직하게 시험한 공개 자료는 이번 조사에서 **찾지 못함**.
- 요청한 제목 'Crypto 20/60/120/30 Ichimoku Cloud Strategy'는 해당 제목의 스크립트 페이지를 확인하지 못해 등재하지 않음. 가까운 지표 `IchimokuCloud-20,60,120,30`(jatz)는 설명 거의 없는 2018년 지표라 이번엔 넣지 않음.

## 이 가족의 아이디어 파일
- [2-2-07 SuperIchi Strategy (kevinmck100): 일목균형표 5조건 + 눌림 후 재진입](../2-2-tradingview/2-2-07-superichi-strategy.md) — 우선순위 2
- [2-3-01 Hedonist Reality Check: 인기 전략 30개를 Binance 퍼프 100종에서 정직하게 시험](../2-3-community/2-3-01-hedonist-hall-of-shame-baselines.md) — 우선순위 5
- [2-1-20 technical(freqtrade): Freqtrade 공식 보조 지표(EMA·DEMA·TEMA·Laguerre RSI)](../2-1-github/2-1-20-freqtrade-technical-ema-indicators.md) — 우선순위 3 · 계산 도구. `ichimoku()`의 `chikou_span = dataframe["close"].shift(-displacement + 1)`는 미래 종가(룩어헤드). 전환·기준·구름(과거 데이터만 쓰는 부분)만 쓸 것.
- [2-1-21 pandas-ta-classic: pandas-ta 계승 지표 라이브러리(EMA·SMA·RSI 250+)](../2-1-github/2-1-21-pandas-ta-classic-ema-ma-rsi.md) — 우선순위 3 · 계산 도구. 원저장소 `twopirllc/pandas-ta`는 2026-11-30 기준 GitHub 404. 계승판 `ichimoku`는 `lookahead=False`가 아니면 `chikou_span = close.shift(-kijun)` 룩어헤드.

## 공통점 (짧게)
TK 교차 단독은 우위 없음. 구름 경계는 터치 이력이 없어 우리 지지 점수에는 직접 못 넣음.

*등급: A=우리가 직접 채점 / B=공개 백테스트(거래 수 제시, 제3자 재현 없음) / C=미검증.*
