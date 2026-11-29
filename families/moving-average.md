# 선별: 이동평균

> 선별 기준: **검증된 ~80% 적중** 저자·전략만 코어에 남김. 이번 조사(2026-11-28)에서 이 기준을 통과한 항목은 **0개**. 아래는 '기준 미달이지만 증거가 가장 좋은 것'을 각각 따로(섞지 않고) 남기고, 나머지는 버린 이유와 함께 기록했어요.

## 코어(검증된 ~80%)
**없음 (0개).**

## 남겨 둔 증거 (80% 미달이지만 근거 있음 — 각각 따로)
### Hedonist 시험: EMA 골든크로스
- 증거: 승률 36% · n=6,977 · −0.17%
- 등급: B
- 판단: 80% 미달 [2-3-01]

### Hedonist 시험: 슈퍼트렌드 플립 롱
- 증거: 승률 35% · n=7,529 · −0.21%
- 등급: B
- 판단: 80% 미달 [2-3-01]

## 버린 것 / 코어 제외 (이유)
- Gustav_Rex HMA50+Supertrend(2-2-10), PhenLabs Trend Ribbon(2-2-11): 통계 없음(미검증). 단 2-2-11의 '횡보 잠금(효율비율)'은 BTC 상태 판정 보강 아이디어로만 유지.

## 이 가족의 아이디어 파일
- [2-1-03 quant-trading(je-suis-tm): RSI 패턴·볼린저 W·파라볼릭SAR·MACD 백테스트 모음](../2-1-github/2-1-03-quant-trading-indicator-suite.md) — 우선순위 2
- [2-1-05 백테스트 엔진(vectorbt · backtesting.py · Jesse): 3-x 실험실용 도구](../2-1-github/2-1-05-vectorbt-sweep-engines.md) — 우선순위 3 · vectorbt 예제에 이중 SMA 크로스오버 (추세 필터 참고)
- [2-1-06 ta-lib-python: TA-Lib 파이썬 래퍼(RSI·SMA·EMA 등 200+ 지표)](../2-1-github/2-1-06-talib-python-indicators.md) — 우선순위 3 · 계산 도구
- [2-1-07 freqtrade-strategies: Freqtrade 공식 전략 모음(RSI·이평 진입/청산·하이퍼옵트 템플릿)](../2-1-github/2-1-07-freqtrade-strategies-rsi.md) — 우선순위 2 · 진입 신호 참고만
- [2-1-08 backtrader: 이벤트 기반 백테스트와 SMA 크로스오버 예제](../2-1-github/2-1-08-backtrader-sma-crossover.md) — 우선순위 3 · 계산·시험 도구 / 추세 필터 참고
- [2-1-09 backtesting.py: 가벼운 백테스터와 대표 예제 SmaCross](../2-1-github/2-1-09-backtesting-py-smacross.md) — 우선순위 3 · 계산·시험 도구 / 추세 필터 참고
- [2-1-10 ta(bukosabino): Pandas·NumPy 기술지표 라이브러리(EMA·SMA·RSI)](../2-1-github/2-1-10-bukosabino-ta-indicators.md) — 우선순위 3 · 계산 도구
- [2-1-11 ta4j: 자바 기술분석·백테스트 라이브러리(EMA·SMA·RSI)](../2-1-github/2-1-11-ta4j-java-indicators.md) — 우선순위 3 · 계산 도구
- [2-1-12 technicalindicators: TypeScript/JavaScript 실시간 지표(EMA·SMA·RSI)](../2-1-github/2-1-12-technicalindicators-js.md) — 우선순위 2 · 계산 도구
- [2-1-13 freqtrade: 암호화폐 자동매매 봇 코어(SampleStrategy RSI·TEMA, lookahead-analysis)](../2-1-github/2-1-13-freqtrade-core-sample-rsi.md) — 우선순위 3 · 계산·시험 도구
- [2-1-14 indicator(cinar): 의존성 없는 Go 스트리밍 기술지표(RSI·SMA·EMA)와 백테스트](../2-1-github/2-1-14-cinar-indicator-rsi.md) — 우선순위 2 · 계산 도구
- [2-1-15 stock-indicators: .NET 기술지표 라이브러리(EMA·RSI)와 파이썬 래퍼](../2-1-github/2-1-15-stock-indicators-dotnet.md) — 우선순위 2 · 계산 도구
- [2-1-16 Lean(QuantConnect): 이벤트 기반 알고매매 엔진(Python·C#, RSI·EMA/SMA)](../2-1-github/2-1-16-quantconnect-lean.md) — 우선순위 3 · 계산·시험 도구
- [2-1-17 FinanceToolkit: 파이썬 재무·기술지표 툴킷(RSI 등 150+)](../2-1-github/2-1-17-financetoolkit.md) — 우선순위 3 · 계산 도구
- [2-1-18 Finance(shashankvemuri): 파이썬 지표·백테스트(SMA 20/50, RSI 회귀)](../2-1-github/2-1-18-vemuri-finance-ma-rsi.md) — 우선순위 3 · 계산·시험 도구 / 진입 신호 참고만
- [2-1-19 nautilus_trader: Rust 네이티브 거래 엔진과 EMACross 예제](../2-1-github/2-1-19-nautilus-trader-ema-indicators.md) — 우선순위 3 · 계산·시험 도구 / 추세 필터 참고
- [2-1-20 technical(freqtrade): Freqtrade 공식 보조 지표(EMA·DEMA·TEMA·Laguerre RSI)](../2-1-github/2-1-20-freqtrade-technical-ema-indicators.md) — 우선순위 3 · 계산 도구
- [2-1-21 pandas-ta-classic: pandas-ta 계승 지표 라이브러리(EMA·SMA·RSI 250+)](../2-1-github/2-1-21-pandas-ta-classic-ema-ma-rsi.md) — 우선순위 3 · 계산 도구
- [2-2-14 Elliott Wave Oscillator (EWO): SMA 5와 SMA 35의 차이 오실레이터](../2-2-tradingview/2-2-14-elliott-wave-oscillator-ewo.md) — 우선순위 2 · 모멘텀 필터 참고만
- [2-2-10 Strategy: HMA 50 + Supertrend Sniper (Gustav_Rex)](../2-2-tradingview/2-2-10-hma50-supertrend-sniper.md) — 우선순위 2
- [2-2-11 Multi-Timeframe Trend Ribbon & Pullback Signals (PhenLabs): 효율비율 '횡보 잠금'](../2-2-tradingview/2-2-11-mtf-trend-ribbon-pullback.md) — 우선순위 4
- [2-3-01 Hedonist Reality Check: 인기 전략 30개를 Binance 퍼프 100종에서 정직하게 시험](../2-3-community/2-3-01-hedonist-hall-of-shame-baselines.md) — 우선순위 5

## EMA (이 가족 안의 지수이동평균)
별도 `families/ema.md`는 만들지 않는다. EMA는 이동평균 가족의 한 종류로 여기서 다룬다.
- 계산 도구: 2-1-06(ta-lib-python), 2-1-10(ta), 2-1-11(ta4j), 2-1-12(technicalindicators), 2-1-14(cinar), 2-1-15(stock-indicators), 2-1-17(FinanceToolkit), 2-1-20(freqtrade/technical: ema·dema·tema·zema), 2-1-21(pandas-ta-classic)가 EMA를 제공한다.
- 예제·전략 참고: 2-1-07(freqtrade Strategy001 EMA 교차, hlhb EMA5/EMA10), 2-1-13(SampleStrategy TEMA 9), 2-1-16(Lean 내장 EMA), 2-1-18(EMA 20/50 교차 옵션), 2-1-19(EMACross 10/20), Hedonist EMA 골든크로스 시험(위 증거).
- 우리 규칙: EMA도 SMA와 같이 추세 필터·타이브레이커로만 쓰고 단독 진입 신호로 쓰지 않는다.

## 공통점 (짧게)
이평선 교차는 승률 35% 안팎·손익분기 수준. 추세 필터(방향 판정)로는 의미가 있어도 진입 신호로서의 우위는 공개 근거 없음. SMA 크로스오버 예제(vectorbt·backtrader·backtesting.py SmaCross)도 같은 이유로 단독 신호로 채택하지 않는다.

*등급: A=우리가 직접 채점 / B=공개 백테스트(거래 수 제시, 제3자 재현 없음) / C=미검증.*
