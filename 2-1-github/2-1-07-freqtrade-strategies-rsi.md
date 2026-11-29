# 2-1-07 · freqtrade-strategies: Freqtrade 공식 전략 모음(RSI·이평 진입/청산·하이퍼옵트 템플릿)

- **출처 URL**: https://github.com/freqtrade/freqtrade-strategies
- **인기 지표(읽은 날짜 포함)**: ★5,689 · Python · 마지막 push 2026-09-08 · GPL-3.0 (읽은 날짜 2026-11-30, api.github.com)
- **방법 가족**: RSI, 이동평균, 기타(ML·마켓메이킹·도구·검증 방법론 등)
- **용도**: 진입 신호(참고만 · 단독 사용 금지), 추세 필터 참고
- **검증 등급**: C(미검증)
- **백테스트 우선순위**: **2 / 5**

## 핵심 로직 (쉬운 말)
Freqtrade 봇용 공개 매수/매도 전략 모음. README는 각 전략이 최소 ROI, 손절, 하이퍼옵트 또는 기존 전략에서 나온 매수·매도 신호, 필요 지표를 포함한다고 안내한다. 파일 이름으로 보면 Strategy003은 RSI·피셔RSI·SMA, hlhb는 4시간봉 RSI(10)과 EMA 교차, mabStra·MultiMa는 이동평균 하이퍼옵트 템플릿이다. 같은 생태계의 대형 전략은 이미 [2-1-02 NostalgiaForInfinity](2-1-02-nfi-multi-condition-dip-buy.md)에 있다.

## 정확한 규칙 / 수식
README에 전략별 수식은 없고, Freqtrade 2022.4 이상에서 동작한다고만 적혀 있다. 파일 텍스트(실행하지 않고 읽음) 기준 예: Strategy003은 5분봉, 매수 조건에 RSI<28·종가<SMA(40)·fisher_rsi<−0.94 등. hlhb는 4시간봉, RSI(10)이 50을 상향 돌파하고 EMA(5)가 EMA(10)을 상향 돌파하면 매수. 정확한 파라미터는 각 .py 파일.

## 시간대 · 어울리는 코인
- 시간대: 전략마다 다름(예: Strategy001/003은 5m, hlhb·mabStra·MultiMa는 4h)
- 우리 코인(BTC·ETH·UNI·TRUMP·PUMP·ZEC·HYPE) 적합성: 암호화폐용. 다만 다수 전략은 분산·5분봉 전제라 우리 7코인·4시간 지지 규칙과는 별도 재검증 필요

## 우리 규칙(지지 우선·≥2터치·ATR 손절·BTC 먼저)과 비교
**충돌 + 부분 참고**. RSI·이평 교차를 단독 진입 신호로 쓰는 구성은 우리 규칙과 충돌한다. RSI·MA·EMA는 지지가 먼저 나온 뒤의 타이브레이커나 추세 필터로만 쓴다. 손절은 지지 아래 4시간 ATR 1배 이상. 4시간봉 템플릿(hlhb·mabStra)의 필터 아이디어만 참고할 만하다.

## Binance 15m/1h/4h klines로 시험 가능?
부분 — Freqtrade+klines로 재현 가능하나, 우리 규칙에 맞게 다시 써야 함. 코드는 실행하지 않음.

## 위험 · 주의
README에 교육용·손실 위험 면책이 있고, 성과 숫자는 README에서 **확인 불가(unknown)**. 하이퍼옵트 결과는 과최적화되기 쉽다. 2-1-02와 같은 Freqtrade 생태계라 중복 시험은 피한다.

---
*작성: 2026-11-30 · 숫자는 출처(api.github.com)에서 읽은 그대로이며, 읽지 못한 값은 'unknown'으로 표기. 코드는 실행하지 않음.*

추가 메모 (2026-11-30): 공식 전략 모음에는 거래량 확인 예가 있다. Strategy004는 `volume.rolling(12).mean()`(파일 주석이 전체 데이터프레임 `.mean()`을 룩어헤드로 경고하고 롤링으로 바꿈), Strategy005는 `volume > volume.rolling(buy_volumeAVG, 기본 70·하이퍼옵트 기본 150).mean() * 4`, TrendRiderStrategy는 `volume_ratio`(volume / EMA(volume, 20), 매수 기본 1.3)와 `OBV > EMA(OBV, 20)`. 검토한 공식 전략 파일에서 롤링 VWAP 구현은 확인하지 못했다.
