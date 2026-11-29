# 2-3-03 · r/algotradingcrypto u/CamundaJenkins: 4h/1d 멀티 플레이북(sweep-reclaim 등)

- **출처 URL**: https://www.reddit.com/r/algotradingcrypto/comments/1ux3vn3/built_a_crypto_futures_algo_bot_4h1d_htf_only/
- **인기 지표(읽은 날짜 포함)**: 0 points · 댓글 7개 · 2026-07-15 게시 (읽은 날짜 2026-11-29(KST), WebSearch 결과 본문)
- **방법 가족**: 지지·저항 / 시장구조(유동성·BOS·FVG), 기타(ML·마켓메이킹·도구·검증 방법론 등)
- **검증 등급**: B(공개 백테스트·거래 수 제시, 재현 미확인) — 승률 54%/71%
- **백테스트 우선순위**: **4 / 5**

## 핵심 로직 (쉬운 말)
Binance USDT-M 29종. 4h+1d만 사용(15분 전체는 2300일 시험에서 '왕복 약 25bp 비용'에 눌려 음의 기대값이라 폐기). 12개 플레이북을 장세(추세/횡보/고변동/혼조)로 라우팅: 4h는 sweep-reclaim(유동성 훑고 되찾기)·trend-pullback·compression-breakout·impulse-continuation·consecutive-weakness(숏 전용). 하드 SL, 다중 TP 사다리, 동적 켈리.

## 정확한 규칙 / 수식
워크포워드 5구간·2300일: 4h **2,633거래 승률 54%** PnL +$51k, Sharpe 1.87 / 1d **756거래 승률 71%** +$161k, Sharpe 4.50. 표의 최대낙폭: 4h $1,898 / 1d $4,708. 1d 일부 플레이북은 표본 얇음(D_MR 26거래, D_ENG 34거래 — 작성자 본인 인정). 폐기한 것: 4h 거래량 클라이맥스 반전, 1d 레벨 없는 꼬리 거부(wick rejection).

## 시간대 · 어울리는 코인
- 시간대: 4h, 1d
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: 29종(BTC/ETH/BNB는 일부 플레이북에서 제외)

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**보완 — 가장 우리 방향과 가까운 공개 사례**. ① 4h/1d 전용 결론은 우리 4h ATR 설계와 일치, ② 'sweep-reclaim'은 우리 지지가 훑인 뒤 되찾는 패턴(손절 헌팅 후 반등) → 우리 규칙에 없는 진입 트리거 후보, ③ '레벨 없는 꼬리 거부는 비특이적'이라는 결론은 우리 '검증된 지지' 철학을 지지.

## Binance 15m/1h/4h klines로 시험 가능?
예 — 4h/1d klines로 sweep-reclaim(저점 이탈 후 종가가 레벨 위 복귀)을 직접 구현.

## 위험 · 주의
자기 게시·미재현·코드 비공개. 작성자 본인이 'live-vs-backtest gap: 백테스트 러너의 알트 비용 추정이 20~50% 낮았다'고 인정, 댓글(u/correkt_horse)은 펀딩 반영 여부·시도 횟수(다중검정)를 질문(답 미확인). 승률 71%(1d)가 이번 조사에서 확인된 **가장 높은 공개 승률**이지만 80% 미만이며 비용·슬리피지 가정 세부는 미확인. 승률과 손익비 정보(평균 이익/손실)는 발췌에 없음.

---
*작성: 2026-11-28 · 숫자는 출처에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*
