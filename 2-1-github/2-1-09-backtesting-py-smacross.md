# 2-1-09 · backtesting.py: 가벼운 백테스터와 대표 예제 SmaCross

- **출처 URL**: https://github.com/kernc/backtesting.py
- **인기 지표(읽은 날짜 포함)**: ★9,317 · Python · 마지막 push 2026-08-05 · AGPL-3.0 (읽은 날짜 2026-11-30, api.github.com)
- **방법 가족**: 이동평균, 기타(ML·마켓메이킹·도구·검증 방법론 등)
- **용도**: 계산·시험 도구, SmaCross는 추세 필터 참고(단독 진입 신호 아님)
- **검증 등급**: 도구(성과 주장 없음)
- **백테스트 우선순위**: **3 / 5**

## 핵심 로직 (쉬운 말)
가볍고 읽기 쉬운 파이썬 백테스트 라이브러리. README 대표 예제가 SmaCross로, SMA(10)이 SMA(20)을 상향 돌파하면 매수, 반대면 매도한다. 대화형 차트와 파라미터 최적화가 있다. 엔진으로서의 위치는 이미 [2-1-05](2-1-05-vectorbt-sweep-engines.md)에 있고, 이 항목은 SmaCross 예제에 초점을 둔다.

## 정확한 규칙 / 수식
README 예제: `SMA(price, 10)`와 `SMA(price, 20)`의 `crossover`. `Backtest(..., commission=.002, exclusive_orders=True)`. README는 GOOG 샘플로 통계표(예: Expectancy [%] 6.91)를 보여 주지만, 우리 코인·우리 기간의 결과가 아님.

## 시간대 · 어울리는 코인
- 시간대: 전부(OHLC(V)만 있으면 됨)
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: 전부. README 예제는 주식(GOOG)

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**도구 + 부분 보완**. SmaCross를 단독 진입 규칙으로 채택하지 않는다. 이평 교차는 추세 필터나 타이브레이커로만 쓰고, 진입은 지지가 먼저, 손절은 지지 아래 4시간 ATR 1배 이상. 단일 전략을 빠르게 확인하는 용도로는 2-1-05에서 이미 추천한 도구다.

## Binance 15m/1h/4h klines로 시험 가능?
예 — OHLC DataFrame을 넣으면 됨. 코드는 실행하지 않음.

## 위험 · 주의
라이선스가 AGPL-3.0이라 연결 사용 시 소스 공개 의무가 생길 수 있음. README의 GOOG 통계는 샘플일 뿐 우리 성과가 아님. 이평 교차의 공개 근거는 Hedonist 기준선에서 약함.

---
*작성: 2026-11-30 · 숫자는 출처(api.github.com)에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*
