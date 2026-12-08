# 인덱스 — 전체 아이디어 (백테스트 우선순위 순)

우선순위 5=먼저 시험, 1=사실상 참고만. 검증 등급: A=우리가 직접 채점 / B=공개 백테스트(거래 수 제시, 제3자 재현 없음) / C=미검증(자기주장·통계 없음) / 도구=성과 주장 없음.
**~80% 승률이 검증된 항목: 0개.**

| 순위 | 번호 | 제목 | 출처 | 우선순위 | 등급 | 파일 |
|---|---|---|---|---|---|---|
| 1 | 2-1-01 | smart-money-concepts: 스윙·유동성 풀·BOS/CHoCH 라이브러리 | GitHub | 5 | B | [2-1-01-smc-swing-liquidity-bos.md](2-1-github/2-1-01-smc-swing-liquidity-bos.md) |
| 2 | 2-2-01 | Two-Touch Liquidity Levels (tradewsamet): '두 번 방어된 자리만 풀' | TradingView | 5 | C | [2-2-01-two-touch-liquidity-pools.md](2-2-tradingview/2-2-01-two-touch-liquidity-pools.md) |
| 3 | 2-2-02 | QuantVerge S/R Channels: 0~100점 지지/저항 구간 + 진입·손절·TP | TradingView | 5 | C | [2-2-02-quantverge-sr-channels.md](2-2-tradingview/2-2-02-quantverge-sr-channels.md) |
| 4 | 2-3-01 | Hedonist Reality Check: 인기 전략 30개를 Binance 퍼프 100종에서 정직하게 시험 | X/Reddit/웹 | 5 | B | [2-3-01-hedonist-hall-of-shame-baselines.md](2-3-community/2-3-01-hedonist-hall-of-shame-baselines.md) |
| 5 | 2-2-11 | Multi-Timeframe Trend Ribbon & Pullback Signals (PhenLabs): 효율비율 '횡보 잠금' | TradingView | 4 | C | [2-2-11-mtf-trend-ribbon-pullback.md](2-2-tradingview/2-2-11-mtf-trend-ribbon-pullback.md) |
| 6 | 2-3-03 | r/algotradingcrypto u/CamundaJenkins: 4h/1d 멀티 플레이북(sweep-reclaim 등) | X/Reddit/웹 | 4 | B | [2-3-03-camundajenkins-sweep-reclaim-playbooks.md](2-3-community/2-3-03-camundajenkins-sweep-reclaim-playbooks.md) |
| 7 | 2-1-05 | 백테스트 엔진(vectorbt · backtesting.py · Jesse): 3-x 실험실용 도구 | GitHub | 3 | 도구 | [2-1-05-vectorbt-sweep-engines.md](2-1-github/2-1-05-vectorbt-sweep-engines.md) |
| 8 | 2-1-06 | ta-lib-python: TA-Lib 파이썬 래퍼(RSI·SMA·EMA 등 200+ 지표) | GitHub | 3 | 도구 | [2-1-06-talib-python-indicators.md](2-1-github/2-1-06-talib-python-indicators.md) |
| 9 | 2-1-08 | backtrader: 이벤트 기반 백테스트와 SMA 크로스오버 예제 | GitHub | 3 | 도구 | [2-1-08-backtrader-sma-crossover.md](2-1-github/2-1-08-backtrader-sma-crossover.md) |
| 10 | 2-1-09 | backtesting.py: 가벼운 백테스터와 대표 예제 SmaCross | GitHub | 3 | 도구 | [2-1-09-backtesting-py-smacross.md](2-1-github/2-1-09-backtesting-py-smacross.md) |
| 11 | 2-1-10 | ta(bukosabino): Pandas·NumPy 기술지표 라이브러리(EMA·SMA·RSI) | GitHub | 3 | 도구 | [2-1-10-bukosabino-ta-indicators.md](2-1-github/2-1-10-bukosabino-ta-indicators.md) |
| 12 | 2-1-11 | ta4j: 자바 기술분석·백테스트 라이브러리(EMA·SMA·RSI) | GitHub | 3 | 도구 | [2-1-11-ta4j-java-indicators.md](2-1-github/2-1-11-ta4j-java-indicators.md) |
| 13 | 2-1-13 | freqtrade: 암호화폐 자동매매 봇 코어(SampleStrategy RSI·TEMA, lookahead-analysis) | GitHub | 3 | 도구 | [2-1-13-freqtrade-core-sample-rsi.md](2-1-github/2-1-13-freqtrade-core-sample-rsi.md) |
| 14 | 2-1-16 | Lean(QuantConnect): 이벤트 기반 알고매매 엔진(Python·C#, RSI·EMA/SMA) | GitHub | 3 | 도구 | [2-1-16-quantconnect-lean.md](2-1-github/2-1-16-quantconnect-lean.md) |
| 15 | 2-1-17 | FinanceToolkit: 파이썬 재무·기술지표 툴킷(RSI 등 150+) | GitHub | 3 | 도구 | [2-1-17-financetoolkit.md](2-1-github/2-1-17-financetoolkit.md) |
| 16 | 2-1-18 | Finance(shashankvemuri): 파이썬 지표·백테스트(SMA 20/50, RSI 회귀) | GitHub | 3 | 도구 | [2-1-18-vemuri-finance-ma-rsi.md](2-1-github/2-1-18-vemuri-finance-ma-rsi.md) |
| 17 | 2-1-19 | nautilus_trader: Rust 네이티브 거래 엔진과 EMACross 예제 | GitHub | 3 | 도구 | [2-1-19-nautilus-trader-ema-indicators.md](2-1-github/2-1-19-nautilus-trader-ema-indicators.md) |
| 18 | 2-1-20 | technical(freqtrade): Freqtrade 공식 보조 지표(EMA·DEMA·TEMA·Laguerre RSI) | GitHub | 3 | 도구 | [2-1-20-freqtrade-technical-ema-indicators.md](2-1-github/2-1-20-freqtrade-technical-ema-indicators.md) |
| 19 | 2-1-21 | pandas-ta-classic: pandas-ta 계승 지표 라이브러리(EMA·SMA·RSI 250+) | GitHub | 3 | 도구 | [2-1-21-pandas-ta-classic-ema-ma-rsi.md](2-1-github/2-1-21-pandas-ta-classic-ema-ma-rsi.md) |
| 20 | 2-2-03 | Fibonacci Pullback and Reversal Zones (BullByte): ATR 스윙 + 피보 구간 + 캔들 확인 | TradingView | 3 | C | [2-2-03-fib-pullback-reversal-zones.md](2-2-tradingview/2-2-03-fib-pullback-reversal-zones.md) |
| 21 | 2-2-05 | Price and Volume Breakout Buy Strategy (TradeDots): 가격+거래량 동시 돌파 | TradingView | 3 | C | [2-2-05-price-volume-breakout.md](2-2-tradingview/2-2-05-price-volume-breakout.md) |
| 22 | 2-2-08 | Fair Value Gap Mitigation & Target Zones (PhenLabs): ATR로 거른 FVG + 진입/SL/TP1~3 | TradingView | 3 | C | [2-2-08-fvg-mitigation-target-zones.md](2-2-tradingview/2-2-08-fvg-mitigation-target-zones.md) |
| 23 | 2-2-09 | Value Area Trail (MarkitTick): 거래량 가치영역 경계를 따라가는 추적선 | TradingView | 3 | C | [2-2-09-value-area-trail.md](2-2-tradingview/2-2-09-value-area-trail.md) |
| 24 | 2-2-15 | Volume Profile / Fixed Range: TradingView 내장 고정 구간 거래량 프로파일 | TradingView | 3 | C | [2-2-15-volume-profile-fixed-range.md](2-2-tradingview/2-2-15-volume-profile-fixed-range.md) |
| 25 | 2-2-16 | Fibonacci Retracement: TradingView 내장 피보나치 되돌림 도구 | TradingView | 3 | C | [2-2-16-fibonacci-retracement.md](2-2-tradingview/2-2-16-fibonacci-retracement.md) |
| 26 | 2-2-17 | Trend-Based Fib Extension: TradingView 내장 3점 피보 확장 도구 | TradingView | 3 | C | [2-2-17-trend-based-fib-extension.md](2-2-tradingview/2-2-17-trend-based-fib-extension.md) |
| 27 | 2-1-02 | NostalgiaForInfinity: 5분봉 다조건 눌림 매수(Freqtrade) | GitHub | 2 | C | [2-1-02-nfi-multi-condition-dip-buy.md](2-1-github/2-1-02-nfi-multi-condition-dip-buy.md) |
| 28 | 2-1-03 | quant-trading(je-suis-tm): RSI 패턴·볼린저 W·파라볼릭SAR·MACD 백테스트 모음 | GitHub | 2 | C | [2-1-03-quant-trading-indicator-suite.md](2-1-github/2-1-03-quant-trading-indicator-suite.md) |
| 29 | 2-1-07 | freqtrade-strategies: Freqtrade 공식 전략 모음(RSI·이평 진입/청산·하이퍼옵트 템플릿) | GitHub | 2 | C | [2-1-07-freqtrade-strategies-rsi.md](2-1-github/2-1-07-freqtrade-strategies-rsi.md) |
| 30 | 2-1-12 | technicalindicators: TypeScript/JavaScript 실시간 지표(EMA·SMA·RSI) | GitHub | 2 | 도구 | [2-1-12-technicalindicators-js.md](2-1-github/2-1-12-technicalindicators-js.md) |
| 31 | 2-1-14 | indicator(cinar): 의존성 없는 Go 스트리밍 기술지표(RSI·SMA·EMA)와 백테스트 | GitHub | 2 | 도구 | [2-1-14-cinar-indicator-rsi.md](2-1-github/2-1-14-cinar-indicator-rsi.md) |
| 32 | 2-1-15 | stock-indicators: .NET 기술지표 라이브러리(EMA·RSI)와 파이썬 래퍼 | GitHub | 2 | 도구 | [2-1-15-stock-indicators-dotnet.md](2-1-github/2-1-15-stock-indicators-dotnet.md) |
| 33 | 2-2-07 | SuperIchi Strategy (kevinmck100): 일목균형표 5조건 + 눌림 후 재진입 | TradingView | 2 | C | [2-2-07-superichi-strategy.md](2-2-tradingview/2-2-07-superichi-strategy.md) |
| 34 | 2-2-10 | Strategy: HMA 50 + Supertrend Sniper (Gustav_Rex) | TradingView | 2 | C | [2-2-10-hma50-supertrend-sniper.md](2-2-tradingview/2-2-10-hma50-supertrend-sniper.md) |
| 35 | 2-2-12 | Stochastic Z-Score Oscillator Strategy (TradeDots): Z-점수 + 스토캐스틱 반전 | TradingView | 2 | C | [2-2-12-stochastic-zscore.md](2-2-tradingview/2-2-12-stochastic-zscore.md) |
| 36 | 2-3-02 | r/algotrading u/goshetovan: Binance 선물 추세추종 886거래 백테스트 | X/Reddit/웹 | 2 | B | [2-3-02-goshetovan-trend-following-886.md](2-3-community/2-3-02-goshetovan-trend-following-886.md) |
| 37 | 2-3-04 | X @s1rozha_: BTC 일봉 RSI 전략 정직한 백테스트 시리즈 | X/Reddit/웹 | 2 | B | [2-3-04-s1rozha-rsi-btc-daily.md](2-3-community/2-3-04-s1rozha-rsi-btc-daily.md) |
| 38 | 2-3-05 | X @DaviddDotTech: 'Trendhoo v5' BTC 2시간봉 숏 전략 373거래 | X/Reddit/웹 | 2 | B | [2-3-05-daviddtech-trendhoo-2h-short.md](2-3-community/2-3-05-daviddtech-trendhoo-2h-short.md) |
| 39 | 2-3-06 | X @CryptoPatel: BTC 유동성 훑기(SMC) 로드맵 — 채점 불가 사례 | X/Reddit/웹 | 2 | C | [2-3-06-cryptopatel-smc-roadmap.md](2-3-community/2-3-06-cryptopatel-smc-roadmap.md) |
| 40 | 2-1-22 | ElliottWaveAnalyzer (drstevendev): 완성된 OHLC 차트의 엘리엇 모노웨이브 스캐너 | GitHub | 2 | 도구 | [2-1-22-elliottwaveanalyzer.md](2-1-github/2-1-22-elliottwaveanalyzer.md) |
| 41 | 2-2-13 | Elliott Wave [LuxAlgo]: 자동 엘리엇 5파·ABC와 피보 되돌림 | TradingView | 2 | C | [2-2-13-luxalgo-elliott-wave.md](2-2-tradingview/2-2-13-luxalgo-elliott-wave.md) |
| 42 | 2-2-14 | Elliott Wave Oscillator (EWO): SMA 5와 SMA 35의 차이 오실레이터 | TradingView | 2 | C | [2-2-14-elliott-wave-oscillator-ewo.md](2-2-tradingview/2-2-14-elliott-wave-oscillator-ewo.md) |
| 43 | 2-1-04 | intelligent-trading-bot: 머신러닝 신호 생성 파이프라인 | GitHub | 1 | C | [2-1-04-intelligent-trading-bot-ml.md](2-1-github/2-1-04-intelligent-trading-bot-ml.md) |
| 44 | 2-2-04 | [STRATEGY][RS] ZigZag PA Strategy V4.1 (RicardoSantos): 지그재그 + 피보 범위 전략 | TradingView | 1 | C | [2-2-04-zigzag-pa-fib-strategy.md](2-2-tradingview/2-2-04-zigzag-pa-fib-strategy.md) |
| 45 | 2-2-06 | Trendline Breaks with Multi Fibonacci Supertrend (FibonacciFlux) | TradingView | 1 | C | [2-2-06-trendline-breaks-multi-fib-supertrend.md](2-2-tradingview/2-2-06-trendline-breaks-multi-fib-supertrend.md) |
| 46 | 2-3-07 | '승률 70~95%' 주장 모음 (전부 unverified): nullregistry · tarvis_trade · 0xJamino 계열 | X/Reddit/웹 | 1 | C | [2-3-07-high-winrate-claims-unverified.md](2-3-community/2-3-07-high-winrate-claims-unverified.md) |
| 47 | 2-3-08 | 자기주장 시그널 계정 직접 채점(감사): Winter_wayn · aamon1428 · DavisPips 외 | X/Reddit/웹 | 1 | A | [2-3-08-signal-account-audits.md](2-3-community/2-3-08-signal-account-audits.md) |

## 먼저 백테스트할 TOP 5 (이유)
1. **2-2-01 투터치 유동성 풀 (+ 2-1-01 swing/liquidity)** — 우리 핵심 규칙(≥2터치)의 직접 변형. '같은 눌림 안의 터치는 1회'(최소 이탈거리)로 독립성을 보장하는 방식이 우리 '8시간 간격+서로 다른 날'보다 나은지 비교. 데이터 OHLCV만으로 가능, 가장 싸고 우리 알고리즘에 바로 연결.
2. **2-2-02 QuantVerge 점수화 구간** — 우리 점수(터치·날짜·거리·손절폭·손익비)에 없는 '반등 크기'·'최근성'을 추가하면 지지 유지율이 오르는지 확인. 우리 8h/4h 채점에서 가장 직접 비교 가능한 지표.
3. **2-3-01 Hedonist 방법론(무작위 진입 대조·24h placebo·학습/테스트·비용 반영)** — 아이디어라기보다 **시험 틀**. 우리 3-x 실험 전부에 같은 대조를 붙여야 소표본 과적합(자동튜닝 지적)을 막을 수 있음. 공개된 기준선(승률 33~40%, 비용 −0.14%/거래)도 우리 결과 해석용 잣대.
4. **2-3-03 sweep-reclaim(CamundaJenkins 4h/1d)** — 지지가 꼬리로 털린 뒤 되찾는 패턴. 2026-11-27 ZEC·TRUMP 교훈과 직접 연결되고, '지지 이탈 직후 즉시 손절' vs '되찾음 확인' 규칙을 4h klines로 시험 가능. (공개 통계는 자기보고라 우리 데이터로 재측정 필요.)
5. **2-2-11 효율비율(ER) 횡보 잠금을 BTC 상태에 추가** — 'BTC 먼저' 규칙 보강. BTC 4h ER이 낮은(횡보) 구간에서 알트 지지 유지율이 달라지는지 확인. 계산이 단순(ER=|순변화|/Σ|변화|).

차점: 2-2-03·2-2-16 피보 되돌림 합류(지지와 확정 스윙의 0.618~0.786 등 겹침), 2-2-17 확장은 진입 이후 목표 후보, 2-2-08 FVG 합류, 2-2-09 가치영역 합류 — 모두 **'가점/동점 깨기'(확장은 목표)로만** 시험(단독 진입 규칙으로는 Hedonist 기준선에서 손실).

## 2-4 매억남 (유튜브)

| 번호 | 제목 | 출처 | 우선순위 | 등급 | 파일 |
|---|---|---|---|---|---|
| 2-4-01 | 매억남 규칙집: 일봉 360이평 추세, 피보 0.618+지지+RSI 다이버전스, 50% 익절+본전 손절 | 유튜브 | 4 | C | [2-4-01-maeuknam-rulebook.md](2-4-maeeoknam/2-4-01-maeuknam-rulebook.md) |
| 2-4-02 | 매억남 vs 우리 규칙 비교와 시험 후보 4개 | 유튜브 | 4 | C | [2-4-02-vs-our-rules.md](2-4-maeeoknam/2-4-02-vs-our-rules.md) |
