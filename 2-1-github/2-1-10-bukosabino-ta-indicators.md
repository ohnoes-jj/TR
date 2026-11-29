# 2-1-10 · ta(bukosabino): Pandas·NumPy 기술지표 라이브러리(EMA·SMA·RSI)

- **출처 URL**: https://github.com/bukosabino/ta
- **인기 지표(읽은 날짜 포함)**: ★5,266 · Jupyter Notebook · 마지막 push 2026-03-18 · MIT (읽은 날짜 2026-11-30, api.github.com)
- **방법 가족**: RSI, 이동평균, 기타(ML·마켓메이킹·도구·검증 방법론 등)
- **용도**: 계산 도구 (단독 진입 신호 아님)
- **검증 등급**: 도구(성과 주장 없음)
- **백테스트 우선순위**: **3 / 5**

## 핵심 로직 (쉬운 말)
Pandas와 NumPy로 OHLCV 시계열에 기술지표 열을 붙이는 파이썬 라이브러리. README는 43개 지표를 구현했다고 한다. 추세 쪽에 SMA·EMA, 모멘텀 쪽에 RSI·StochRSI가 있다. API가 알려 준 주 언어는 Jupyter Notebook이고, 라이브러리 자체는 Python이다. 전략이 아니라 계산 도구.

## 정확한 규칙 / 수식
해당 없음(도구). README 목록: `SMAIndicator`/`sma_indicator`, `EMAIndicator`/`ema_indicator`, `RSIIndicator`/`rsi`, `StochRSIIndicator`. 사용은 `pip install ta` 후 DataFrame에 지표 열 추가. 기본 기간 값은 문서에 있고, 이 항목에서는 재실행하지 않음.

## 시간대 · 어울리는 코인
- 시간대: 전부(입력 시계열을 따름)
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: 전부(OHLCV만 필요)

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**도구(보완)**. EMA·SMA·RSI 값을 우리 규칙의 타이브레이커나 추세 필터로 붙일 때 계산용. 이 지표만으로 진입하지 않는다. 손절은 지지 아래 4시간 ATR 1배 이상.

## Binance 15m/1h/4h klines로 시험 가능?
예 — klines DataFrame에 바로 붙일 수 있음. 코드는 실행하지 않음.

## 위험 · 주의
성과 통계 없음. C 라이브러리가 필요 없어 ta-lib-python(2-1-06)보다 설치는 쉬운 편이지만, 지표 구현이 TA-Lib 참조 값과 완전히 같은지는 이 조사에서 확인하지 않음(unknown). 마지막 push는 2026-03-18.

---
*작성: 2026-11-30 · 숫자는 출처(api.github.com)에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*
