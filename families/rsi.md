# 선별: RSI

> 선별 기준: **검증된 ~80% 적중** 저자·전략만 코어에 남김. 이번 조사(2026-11-28)에서 이 기준을 통과한 항목은 **0개**. 아래는 '기준 미달이지만 증거가 가장 좋은 것'을 각각 따로(섞지 않고) 남기고, 나머지는 버린 이유와 함께 기록했어요.

## 코어(검증된 ~80%)
**없음 (0개).**

## 남겨 둔 증거 (80% 미달이지만 근거 있음 — 각각 따로)
### s1rozha_ BTC 일봉 RSI(14)<30 → RSI>50 또는 14일
- 증거: 승률 51.85% · 수익 +12.44% · 최대낙폭 −5.83% · n unknown · 규칙을 결과 전에 고정했다고 명시
- 등급: B(자기보고)
- 판단: 80% 미달이나 규칙이 공개돼 재현 가능한 거의 유일한 RSI 사례 [2-3-04]

### s1rozha_ RSI(2) 눌림(일봉 BTC)
- 증거: 승률 61.11% · 수익 −98.85% · 낙폭 −98.96%
- 등급: B(자기보고)
- 판단: 높은 승률이 파산을 가리는 반례 — 승률만 보면 안 된다는 증거 [2-3-04]

### Hedonist 시험: RSI(14)<30 롱 15m
- 증거: 승률 39% · n=5,648 · −0.12% · 무작위(−0.25%)보다 0.13p 나음 · t=−0.56
- 등급: B
- 판단: 80% 미달, 통계적 유의 아님 [2-3-01]

### Hedonist 시험: RSI 강세 다이버전스
- 증거: 승률 39% · n=3,041 · −0.15% · t=+0.8
- 등급: B
- 판단: 80% 미달 [2-3-01]

## 버린 것 / 코어 제외 (이유)
- je-suis-tm quant-trading의 RSI 패턴(2-1-03): README에 성과 숫자 없음 + '수수료·슬리피지 0' 가정. 다만 RSI 전략(과매수/과매도·RSI 머리어깨)을 포함하므로 이 가족 대표 항목으로 유지.
- freqtrade-strategies의 RSI 진입(2-1-07, 예: Strategy003 RSI<28, hlhb RSI 50 돌파): README에 성과 숫자 없음. 단독 진입 신호는 우리 규칙과 충돌 → 참고만.
- freqtrade SampleStrategy RSI 30/70(2-1-13), cinar RsiStrategy 30/70(2-1-14), Finance rsi_reversion 30/50(2-1-18): 성과 숫자 없음. 단독 진입은 우리 규칙과 충돌 → 참고만.
- sunilp303 RSI Divergence(TV), blitz_algo RSI 반전: 통계 없음(미검증).

## 이 가족의 아이디어 파일
- [2-1-03 quant-trading(je-suis-tm): RSI 패턴·볼린저 W·파라볼릭SAR·MACD 백테스트 모음](../2-1-github/2-1-03-quant-trading-indicator-suite.md) — 우선순위 2 · RSI 전략 포함
- [2-1-06 ta-lib-python: TA-Lib 파이썬 래퍼(RSI·SMA·EMA 등 200+ 지표)](../2-1-github/2-1-06-talib-python-indicators.md) — 우선순위 3 · 계산 도구
- [2-1-07 freqtrade-strategies: Freqtrade 공식 전략 모음(RSI·이평 진입/청산·하이퍼옵트 템플릿)](../2-1-github/2-1-07-freqtrade-strategies-rsi.md) — 우선순위 2 · 진입 신호 참고만
- [2-1-10 ta(bukosabino): Pandas·NumPy 기술지표 라이브러리(EMA·SMA·RSI)](../2-1-github/2-1-10-bukosabino-ta-indicators.md) — 우선순위 3 · 계산 도구
- [2-1-11 ta4j: 자바 기술분석·백테스트 라이브러리(EMA·SMA·RSI)](../2-1-github/2-1-11-ta4j-java-indicators.md) — 우선순위 3 · 계산 도구
- [2-1-12 technicalindicators: TypeScript/JavaScript 실시간 지표(EMA·SMA·RSI)](../2-1-github/2-1-12-technicalindicators-js.md) — 우선순위 2 · 계산 도구
- [2-1-13 freqtrade: 암호화폐 자동매매 봇 코어(SampleStrategy RSI·TEMA, lookahead-analysis)](../2-1-github/2-1-13-freqtrade-core-sample-rsi.md) — 우선순위 3 · 계산·시험 도구
- [2-1-14 indicator(cinar): 의존성 없는 Go 스트리밍 기술지표(RSI·SMA·EMA)와 백테스트](../2-1-github/2-1-14-cinar-indicator-rsi.md) — 우선순위 2 · 계산 도구
- [2-1-15 stock-indicators: .NET 기술지표 라이브러리(EMA·RSI)와 파이썬 래퍼](../2-1-github/2-1-15-stock-indicators-dotnet.md) — 우선순위 2 · 계산 도구
- [2-1-16 Lean(QuantConnect): 이벤트 기반 알고매매 엔진(Python·C#, RSI·EMA/SMA)](../2-1-github/2-1-16-quantconnect-lean.md) — 우선순위 3 · 계산·시험 도구
- [2-1-17 FinanceToolkit: 파이썬 재무·기술지표 툴킷(RSI 등 150+)](../2-1-github/2-1-17-financetoolkit.md) — 우선순위 3 · 계산 도구
- [2-1-18 Finance(shashankvemuri): 파이썬 지표·백테스트(SMA 20/50, RSI 회귀)](../2-1-github/2-1-18-vemuri-finance-ma-rsi.md) — 우선순위 3 · 계산·시험 도구 / 진입 신호 참고만
- [2-1-19 nautilus_trader: Rust 네이티브 거래 엔진과 EMACross 예제](../2-1-github/2-1-19-nautilus-trader-ema-indicators.md) — 우선순위 3 · 계산·시험 도구
- [2-1-20 technical(freqtrade): Freqtrade 공식 보조 지표(EMA·DEMA·TEMA·Laguerre RSI)](../2-1-github/2-1-20-freqtrade-technical-ema-indicators.md) — 우선순위 3 · 계산 도구
- [2-1-21 pandas-ta-classic: pandas-ta 계승 지표 라이브러리(EMA·SMA·RSI 250+)](../2-1-github/2-1-21-pandas-ta-classic-ema-ma-rsi.md) — 우선순위 3 · 계산 도구
- [2-3-01 Hedonist Reality Check: 인기 전략 30개를 Binance 퍼프 100종에서 정직하게 시험](../2-3-community/2-3-01-hedonist-hall-of-shame-baselines.md) — 우선순위 5
- [2-3-04 X @s1rozha_: BTC 일봉 RSI 전략 정직한 백테스트 시리즈](../2-3-community/2-3-04-s1rozha-rsi-btc-daily.md) — 우선순위 2

## 공통점 (짧게)
RSI 단독 과매도 매수는 15분봉에서 비용 후 손실, 일봉 BTC에서는 소폭 이익(51.85%)에 그침. 우리처럼 '지지 위에서의 타이브레이커'로 쓰는 것이 공개 근거와 맞음.

*등급: A=우리가 직접 채점 / B=공개 백테스트(거래 수 제시, 제3자 재현 없음) / C=미검증.*
