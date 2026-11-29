# 선별: 기타(ML·마켓메이킹·도구·검증 방법론 등)

> 선별 기준: **검증된 ~80% 적중** 저자·전략만 코어에 남김. 이번 조사(2026-11-28)에서 이 기준을 통과한 항목은 **0개**. 아래는 '기준 미달이지만 증거가 가장 좋은 것'을 각각 따로(섞지 않고) 남기고, 나머지는 버린 이유와 함께 기록했어요.

## 코어(검증된 ~80%)
**없음 (0개).**

## 남겨 둔 증거 (80% 미달이지만 근거 있음 — 각각 따로)
### DaviddDotTech 'Trendhoo v5' BTC 2h 숏
- 증거: 373거래 · 승률 45.58% · PF 1.563 · +3,647%(2021-01~) · 규칙 비공개
- 등급: B(자기보고)
- 판단: 80% 미달·재현 불가 [2-3-05]

### nullregistry 'BTC 80% 승률 봇 재구성'
- 증거: 329거래 중 263 수익(79.9%) · +174% vs 단순 보유 +429% · 규칙·기간 미공개
- 등급: B(자기보고, 증빙 없음)
- 판단: **유일하게 80%에 닿은 공개 숫자지만 보유에 짐 + 규칙 없음** → 코어 아님 [2-3-07]

### 우리 직접 채점: aamon1428 / Winter_wayn / DavisPips
- 증거: aamon1428 n=51 승률 39.2% · Winter_wayn n=38 21.1% · DavisPips n=35 42.9%
- 등급: A
- 판단: 측정 완료, 80% 근처 0명 [2-3-08, audits/README.md]

## 버린 것 / 코어 제외 (이유)
- tarvis_trade 'Marlin 승률 95.4%·1,508거래': 가설적 워크포워드, 계정 팔로워 74, 증빙 없음.
- 0xJamino 'my Grok Bot' 24시간 승률 72~83% 홍보 5건: 거래 내역·규칙 없음, 같은 틀 반복.
- NostalgiaForInfinity(2-1-02), intelligent-trading-bot(2-1-04): README에 성과 숫자 없음.
- CryptoCapo_·EmperorBTC·AltcoinSherpa·CryptoBullet1: 채점 가능 글 0건.

## 이 가족의 아이디어 파일
- [2-1-02 NostalgiaForInfinity: 5분봉 다조건 눌림 매수(Freqtrade)](../2-1-github/2-1-02-nfi-multi-condition-dip-buy.md) — 우선순위 2
- [2-1-03 quant-trading(je-suis-tm): RSI 패턴·볼린저 W·파라볼릭SAR·MACD 백테스트 모음](../2-1-github/2-1-03-quant-trading-indicator-suite.md) — 우선순위 2
- [2-1-04 intelligent-trading-bot: 머신러닝 신호 생성 파이프라인](../2-1-github/2-1-04-intelligent-trading-bot-ml.md) — 우선순위 1
- [2-1-05 백테스트 엔진(vectorbt · backtesting.py · Jesse): 3-x 실험실용 도구](../2-1-github/2-1-05-vectorbt-sweep-engines.md) — 우선순위 3 · vectorbt 예제에 이중 SMA 크로스오버
- [2-1-06 ta-lib-python: TA-Lib 파이썬 래퍼(RSI·SMA·EMA 등 200+ 지표)](../2-1-github/2-1-06-talib-python-indicators.md) — 우선순위 3 · 계산 도구
- [2-1-07 freqtrade-strategies: Freqtrade 공식 전략 모음(RSI·이평 진입/청산·하이퍼옵트 템플릿)](../2-1-github/2-1-07-freqtrade-strategies-rsi.md) — 우선순위 2
- [2-1-08 backtrader: 이벤트 기반 백테스트와 SMA 크로스오버 예제](../2-1-github/2-1-08-backtrader-sma-crossover.md) — 우선순위 3 · 계산·시험 도구
- [2-1-09 backtesting.py: 가벼운 백테스터와 대표 예제 SmaCross](../2-1-github/2-1-09-backtesting-py-smacross.md) — 우선순위 3 · 계산·시험 도구
- [2-1-10 ta(bukosabino): Pandas·NumPy 기술지표 라이브러리(EMA·SMA·RSI)](../2-1-github/2-1-10-bukosabino-ta-indicators.md) — 우선순위 3 · 계산 도구
- [2-1-11 ta4j: 자바 기술분석·백테스트 라이브러리(EMA·SMA·RSI)](../2-1-github/2-1-11-ta4j-java-indicators.md) — 우선순위 3 · 계산 도구
- [2-1-12 technicalindicators: TypeScript/JavaScript 실시간 지표(EMA·SMA·RSI)](../2-1-github/2-1-12-technicalindicators-js.md) — 우선순위 2 · 계산 도구
- [2-1-13 freqtrade: 암호화폐 자동매매 봇 코어(SampleStrategy RSI·TEMA, lookahead-analysis)](../2-1-github/2-1-13-freqtrade-core-sample-rsi.md) — 우선순위 3 · 계산·시험 도구
- [2-1-14 indicator(cinar): 의존성 없는 Go 스트리밍 기술지표(RSI·SMA·EMA)와 백테스트](../2-1-github/2-1-14-cinar-indicator-rsi.md) — 우선순위 2 · 계산 도구
- [2-1-15 stock-indicators: .NET 기술지표 라이브러리(EMA·RSI)와 파이썬 래퍼](../2-1-github/2-1-15-stock-indicators-dotnet.md) — 우선순위 2 · 계산 도구
- [2-1-16 Lean(QuantConnect): 이벤트 기반 알고매매 엔진(Python·C#, RSI·EMA/SMA)](../2-1-github/2-1-16-quantconnect-lean.md) — 우선순위 3 · 계산·시험 도구
- [2-1-17 FinanceToolkit: 파이썬 재무·기술지표 툴킷(RSI 등 150+)](../2-1-github/2-1-17-financetoolkit.md) — 우선순위 3 · 계산 도구
- [2-1-18 Finance(shashankvemuri): 파이썬 지표·백테스트(SMA 20/50, RSI 회귀)](../2-1-github/2-1-18-vemuri-finance-ma-rsi.md) — 우선순위 3 · 계산·시험 도구
- [2-1-19 nautilus_trader: Rust 네이티브 거래 엔진과 EMACross 예제](../2-1-github/2-1-19-nautilus-trader-ema-indicators.md) — 우선순위 3 · 계산·시험 도구
- [2-1-20 technical(freqtrade): Freqtrade 공식 보조 지표(EMA·DEMA·TEMA·Laguerre RSI)](../2-1-github/2-1-20-freqtrade-technical-ema-indicators.md) — 우선순위 3 · 계산 도구
- [2-1-21 pandas-ta-classic: pandas-ta 계승 지표 라이브러리(EMA·SMA·RSI 250+)](../2-1-github/2-1-21-pandas-ta-classic-ema-ma-rsi.md) — 우선순위 3 · 계산 도구
- [2-1-22 ElliottWaveAnalyzer (drstevendev): 완성된 OHLC 차트의 엘리엇 모노웨이브 스캐너](../2-1-github/2-1-22-elliottwaveanalyzer.md) — 우선순위 2 · 계산 도구
- [2-3-02 r/algotrading u/goshetovan: Binance 선물 추세추종 886거래 백테스트](../2-3-community/2-3-02-goshetovan-trend-following-886.md) — 우선순위 2
- [2-3-03 r/algotradingcrypto u/CamundaJenkins: 4h/1d 멀티 플레이북(sweep-reclaim 등)](../2-3-community/2-3-03-camundajenkins-sweep-reclaim-playbooks.md) — 우선순위 4
- [2-3-05 X @DaviddDotTech: 'Trendhoo v5' BTC 2시간봉 숏 전략 373거래](../2-3-community/2-3-05-daviddtech-trendhoo-2h-short.md) — 우선순위 2
- [2-3-07 '승률 70~95%' 주장 모음 (전부 unverified): nullregistry · tarvis_trade · 0xJamino 계열](../2-3-community/2-3-07-high-winrate-claims-unverified.md) — 우선순위 1
- [2-3-08 자기주장 시그널 계정 직접 채점(감사): Winter_wayn · aamon1428 · DavisPips 외](../2-3-community/2-3-08-signal-account-audits.md) — 우선순위 1

## 공통점 (짧게)
승률이 높다고 주장하는 쪽일수록 손익비·거래 증빙이 비어 있고, 증빙이 있는 쪽은 승률이 20~50%대(손익비로 수익). '승률 80% 검증'은 이번 표본에서 존재하지 않음.

*등급: A=우리가 직접 채점 / B=공개 백테스트(거래 수 제시, 제3자 재현 없음) / C=미검증.*
