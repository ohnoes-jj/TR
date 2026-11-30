# 선별: 피보나치

> 선별 기준: **검증된 ~80% 적중** 저자·전략만 코어에 남김. 이번 조사(2026-11-28, 2026-11-30 추가)에서 이 기준을 통과한 항목은 **0개**. 아래는 '기준 미달이지만 증거가 가장 좋은 것'을 각각 따로(섞지 않고) 남기고, 나머지는 버린 이유와 함께 기록했어요.

## 코어(검증된 ~80%)
**없음 (0개).**

## 남겨 둔 증거 (80% 미달이지만 근거 있음 — 각각 따로)
### Hedonist 시험: 0.618 골든포켓 롱
- 증거: 승률 33% · n=2,354 · −0.19%/거래 · 무작위 진입(−0.19%)과 동일, 24h placebo −0.21%, 테스트 구간 −0.35%, t=−4.09 · 일부 '근사' 구현
- 등급: B
- 판단: 80% 미달, 단독 사용은 비용 후 손실. 합류(confluence) 보조로만 가치 [2-3-01]

이번 추가 조사에서 확장 피보나치의 공개 백테스트 숫자(거래 수·승률)는 **찾지 못함**.

## 버린 것 / 코어 제외 (이유)
- RicardoSantos ZigZag PA(2-2-04): 작성자가 리페인트·곡선맞춤을 직접 경고 → 승률 무의미.
- BullByte Fib Pullback(2-2-03), NGQ Fibonacci Impulse, MohamedYAbdelaziz Fibonacci+RSI: 읽을 수 있는 통계 없음(미검증).
- FibonacciFlux(2-2-06) 'PF 1.924·승률 35%+' 주장: 자산·기간이 '[Specify…]' 공란 → 검증 불가.
- TradingView 내장 되돌림(2-2-16)·3점 확장(2-2-17): 도움말에 성과 통계 없음(미검증). 코어가 아님.

## 이 가족의 아이디어 파일
- [2-2-03 Fibonacci Pullback and Reversal Zones (BullByte): ATR 스윙 + 피보 구간 + 캔들 확인](../2-2-tradingview/2-2-03-fib-pullback-reversal-zones.md) — 우선순위 3
- [2-2-04 [STRATEGY][RS] ZigZag PA Strategy V4.1 (RicardoSantos): 지그재그 + 피보 범위 전략](../2-2-tradingview/2-2-04-zigzag-pa-fib-strategy.md) — 우선순위 1
- [2-2-06 Trendline Breaks with Multi Fibonacci Supertrend (FibonacciFlux)](../2-2-tradingview/2-2-06-trendline-breaks-multi-fib-supertrend.md) — 우선순위 1
- [2-3-01 Hedonist Reality Check: 인기 전략 30개를 Binance 퍼프 100종에서 정직하게 시험](../2-3-community/2-3-01-hedonist-hall-of-shame-baselines.md) — 우선순위 5
- [2-2-16 Fibonacci Retracement: TradingView 내장 피보나치 되돌림 도구](../2-2-tradingview/2-2-16-fibonacci-retracement.md) — 우선순위 3. 미확정 마지막 스윙·구간 전체 고저는 룩어헤드. 확정 피벗만 사용할 것.
- [2-2-17 Trend-Based Fib Extension: TradingView 내장 3점 피보 확장 도구](../2-2-tradingview/2-2-17-trend-based-fib-extension.md) — 우선순위 3. 진행 중인 3점으로 그린 목표는 다시 그려짐. 확정된 3점만 목표 후보로.
- [2-1-20 technical(freqtrade): Freqtrade 공식 보조 지표(EMA·DEMA·TEMA·Laguerre RSI)](../2-1-github/2-1-20-freqtrade-technical-ema-indicators.md) — 우선순위 3 · 계산 도구. `fibonacci_retracements` 임계값 0.0·0.236·0.382·0.5·0.618·0.786·1.0, 기본 window=120. `window=0`은 전체 구간 룩어헤드. 3점 확장은 이 함수에 없음.

관련: [2-2-13 Elliott Wave [LuxAlgo]](../2-2-tradingview/2-2-13-luxalgo-elliott-wave.md)는 충격파에 피보 되돌림을 그린다(엘리엇 가족 항목).

## 개념 요약 (출처별, 2026-11-30)
되돌림 비율 목록은 출처마다 다르다. TradingView 그리기 도구 서문은 23.6%·38.2%·61.8%·100%(0.5와 0.786은 서문에 없음). Auto Fib Retracement는 23.6%·38.2%·50%·61.8%·100%. freqtrade/technical(2-1-20)은 0.0·0.236·0.382·0.5·0.618·0.786·1.0(주석에 0.786은 √(Fₙ/Fₙ₊₁)). Investopedia 용어 페이지(Cedric Thompson, 2026-09-26 갱신)는 23.6%·38.2%·61.8%를 핵심으로, 많은 플랫폼이 38.2%·50%·61.8%·78.6%를 만든다고 적으며, 가장 많이 보는 구간은 38.2%·50%·61.8%라고 한다. 같은 저자의 전략 글(2026-09-09 갱신)은 되돌림 23.6%·38.2%·50%·61.8%·78.6%를 적고, 50%는 기술적으로 피보나치 수는 아니지만 시장 습관으로 많이 쓴다고 한다. Wikipedia「Fibonacci retracement」의 흔한 레벨은 23.6%·38.2%·50%·61.8%(78.6%는 이 페이지에 없음).

스윙 고점·저점: Investopedia는 먼저 추세(고점·저점이 높아지는 상승, 낮아지는 하락)를 정한 뒤 스윙 고점과 저점을 기준점으로 삼으라고 한다. 가장 큰 한계도 이 점 선택의 주관성이다.

61.8%와 '골든포켓': Investopedia와 Wikipedia는 61.8%(0.618)를 황금비(golden ratio, 1.618의 역수)로 부른다. 읽은 TradingView·Investopedia·Wikipedia 페이지는 'golden pocket'이라는 구간 이름(예: 0.618~0.65)을 쓰지 않는다. 이 도서관의 Hedonist 항목이 0.618 시험을 '골든포켓'으로 부른 것이며, 그 단독 롱은 무작위 진입과 같았다.

여러 날 지지와의 합류: 우리 규칙에서는 여러 날에 ≥2터치로 인정된 지지가 확정 스윙의 되돌림 구간과 겹칠 때만 가점한다. 피보 선 터치 단독은 진입이 아니다.

흔한 실수: 스윙 점을 제각각 고르거나 차트에 억지로 맞추기(Investopedia: 주관성·확인 편향), 단독 사용(Hedonist에서 우위 없음; Wikipedia는 Merrill(1977)을 인용해 표준 되돌림이 확인되지 않았다고 적음), 미확정 피벗·구간 전체 고저로 레벨을 그려 룩어헤드를 넣기, 피보 선에 맞춰 손절을 좁히기(우리 규칙 위반).

3점 확장: TradingView는 움직임의 시작·끝·되돌림 끝이 필요하다고 한다. Auto Fib Extension의 가장 흔한 레벨은 61.8%·100%·161.8%·200%·261.8%, 흔한 이익실현 선은 0.618·1.0·1.618. Investopedia 전략 글의 확장 예는 127.2%·150%·161.8%·261.8%이고, 가장 인기 있는 확장은 161.8%, 더 강한 움직임에는 261.8%와 423.6%도 언급한다.

엘리엇: Investopedia 용어 페이지는 되돌림으로 2파·4파 눌림을 찾고, 확장으로 3파와 C파 목표를 투영한다고 적는다. Wikipedia「Elliott wave principle」는 "Wave three often extends wave one by a ratio of 1.618:1"이며, C파는 보통 최소한 A파만큼이고 종종 A파의 1.618배 이상이라고 한다. 읽은 페이지에서 **5파의 구체적 확장 비율은 확인하지 못함**. 없는 숫자를 쓰지 않는다.

룩어헤드 없이 코딩: 우측 확인이 끝난 확정 피벗만 쓴다. 롤링 창은 해당 봉보다 앞선 봉만. `fibonacci_retracements(window=0)`나 차트 전체 고저, Auto Fib의 진행 중 마지막 다리는 쓰지 않는다. 확장은 확정된 3점으로만 목표 후보를 만든다.

## 공통점 (짧게)
피보 단독 신호는 무작위 진입과 구분되지 않음. 지지·스윙 구조와 겹칠 때만 시험할 가치. 확장은 진입 이후의 목표 후보.

*등급: A=우리가 직접 채점 / B=공개 백테스트(거래 수 제시, 제3자 재현 없음) / C=미검증.*
