# 2-2-06 · Trendline Breaks with Multi Fibonacci Supertrend (FibonacciFlux)

- **출처 URL**: https://www.tradingview.com/script/aVzNdTMg-Trendline-Breaks-with-Multi-Fibonacci-Supertrend-Strategy/
- **인기 지표(읽은 날짜 포함)**: 부스트 3,318 · 댓글 26 · 전략 · 게시 2025-03-24 (읽은 날짜 2026-11-28)
- **방법 가족**: 추세선/돌파, ATR / 변동성, 피보나치
- **검증 등급**: C(미검증, 자기주장 숫자·기간 불명)
- **백테스트 우선순위**: **1 / 5**

## 핵심 로직 (쉬운 말)
LuxAlgo식 추세선 돌파 + 피보나치 수열 배수(1,2,3,5,8…)를 ATR 곱으로 쓰는 슈퍼트렌드를 겹친 합류 전략.

## 정확한 규칙 / 수식
추세선 돌파 확인 + 다중 피보 배수 슈퍼트렌드 방향 일치 시 진입(정확한 배수·피벗 길이는 코드).

## 시간대 · 어울리는 코인
- 시간대: 미표기
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: 미표기

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**중복/충돌**. 추세선·슈퍼트렌드는 '추세 추종'이라 우리 지지 우선과 다른 계열. 피보 배수를 ATR에 곱하는 부분만 '손절 ATR 배수' 시험 후보.

## Binance 15m/1h/4h klines로 시험 가능?
부분 — 규칙은 있으나 파라미터 일부만 공개.

## 위험 · 주의
설명 속 성과 문구가 **자기주장 + 미완성 템플릿**: 'Profit factor 1.924 · 승률 35% 초과' 옆에 '[Specify Asset/Timeframe/Date Range]'가 그대로 남아 있고, 다른 문장은 'PF 1.376 · MDD 1.16%'로 서로 다른 숫자. → 자산·기간 불명 → **unverified**.

---
*작성: 2026-11-28 · 숫자는 출처에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*
