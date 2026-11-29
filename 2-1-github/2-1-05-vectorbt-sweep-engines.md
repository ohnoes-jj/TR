# 2-1-05 · 백테스트 엔진(vectorbt · backtesting.py · Jesse): 3-x 실험실용 도구

- **출처 URL**: https://github.com/polakowo/vectorbt
- **인기 지표(읽은 날짜 포함)**: vectorbt ★9,971(push 2026-11-11, NOASSERTION) · backtesting.py ★9,307(push 2026-08-05, AGPL-3.0) · jesse ★8,842(push 2026-11-23, MIT) · backtrader ★23,829(push 2024-08-19, GPL-3.0, 2년 넘게 업데이트 없음) (읽은 날짜 2026-11-28)
- **방법 가족**: 이동평균, 기타(ML·마켓메이킹·도구·검증 방법론 등)
- **검증 등급**: 도구(성과 주장 없음)
- **백테스트 우선순위**: **3 / 5**

## 핵심 로직 (쉬운 말)
전략 아이디어가 아니라 '시험 도구'. vectorbt는 파라미터를 수천 개 한꺼번에 바꿔 보는 스윕에 강하고, backtesting.py는 가볍고 읽기 쉬움, Jesse는 암호화폐 전용 + 라이브 연결. **vectorbt 예제에는 이중 SMA 크로스오버와 대규모 파라미터 스윕이 있어 이동평균 가족에도 해당한다.** SMA 교차 예제 자체는 [2-1-08 backtrader](2-1-08-backtrader-sma-crossover.md), [2-1-09 backtesting.py SmaCross](2-1-09-backtesting-py-smacross.md)를 본다. 우리 규칙에서 이평 교차는 추세 필터·타이브레이커로만 쓰고 단독 진입 신호로 쓰지 않는다.

## 정확한 규칙 / 수식
해당 없음(도구). 선택 기준: 파라미터 스윕 → vectorbt, 단일 전략 확인 → backtesting.py.

## 시간대 · 어울리는 코인
- 시간대: 전부
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: 전부

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**도구**. 우리는 이미 자체 grade.py(15분봉 채점)가 있어 새 엔진이 필수는 아님. 다만 '같은 캔들로 후보 파라미터를 다시 돌려 비교'(C봇 리뷰 제안)에는 스윕 엔진이 유리.

## Binance 15m/1h/4h klines로 시험 가능?
예 — Binance klines를 DataFrame으로 넣으면 됨.

## 위험 · 주의
도구가 좋아도 look-ahead·낙관적 체결 가정은 사용자가 막아야 함. backtrader는 2024-08 이후 갱신 없음.

---
*작성: 2026-11-28 · 숫자는 출처에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*
