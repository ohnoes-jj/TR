# 선별: 지지·저항 / 시장구조(유동성·BOS·FVG)

> 선별 기준: **검증된 ~80% 적중** 저자·전략만 코어에 남김. 이번 조사(2026-11-28)에서 이 기준을 통과한 항목은 **0개**. 아래는 '기준 미달이지만 증거가 가장 좋은 것'을 각각 따로(섞지 않고) 남기고, 나머지는 버린 이유와 함께 기록했어요.

## 코어(검증된 ~80%)
**없음 (0개).**

## 남겨 둔 증거 (80% 미달이지만 근거 있음 — 각각 따로)
### CamundaJenkins 4h/1d 멀티 플레이북(sweep-reclaim 포함)
- 증거: 4h: 2,633거래·승률 54%·Sharpe 1.87 / 1d: 756거래·승률 71%·Sharpe 4.50 · 2300일·29종·워크포워드 5구간 · 자기보고
- 등급: B(자기보고)
- 판단: 이번 조사에서 확인된 **가장 높은 공개 승률(71%)**이지만 80% 미달, 코드·재현 없음, 작성자가 백테스트 비용이 20~50% 낮았다고 인정 [2-3-03]

### Hedonist 시험: 구조 돌파 롱(BoS)
- 증거: 승률 35%·n=7,412·−0.20%
- 등급: B
- 판단: 80% 미달 [2-3-01]

### Hedonist 시험: FVG 되메움
- 증거: 승률 36%·n=8,886·−0.15%
- 등급: B
- 판단: 80% 미달 [2-3-01]

### Hedonist 시험: 오더블록 재테스트(SMC)
- 증거: 승률 34%·n=10,908·−0.14%
- 등급: B
- 판단: 80% 미달 [2-3-01]

## 버린 것 / 코어 제외 (이유)
- CryptoPatel SMC 로드맵(2-3-06): 기한·무효화 가격이 없어 채점 불가.
- ICT/CRT/MMXM 계열 TV 스크립트(ICT Entry V1, Michael_Fx CRT, LunqFX MMXM 등): 읽을 수 있는 통계 없음(미검증). PhenLabs FVG의 내장 'Win Rate'는 자기 신호 자기 집계.
- tradewsamet Two-Touch Liquidity(2-2-01), QuantVerge S/R(2-2-02): 우리 규칙과 로직은 가장 가까우나 **성과 통계 없음** → 코어 아님, 백테스트 우선 후보.

## 이 가족의 아이디어 파일
- [2-1-01 smart-money-concepts: 스윙·유동성 풀·BOS/CHoCH 라이브러리](../2-1-github/2-1-01-smc-swing-liquidity-bos.md) — 우선순위 5
- [2-2-01 Two-Touch Liquidity Levels (tradewsamet): '두 번 방어된 자리만 풀'](../2-2-tradingview/2-2-01-two-touch-liquidity-pools.md) — 우선순위 5
- [2-2-02 QuantVerge S/R Channels: 0~100점 지지/저항 구간 + 진입·손절·TP](../2-2-tradingview/2-2-02-quantverge-sr-channels.md) — 우선순위 5
- [2-2-03 Fibonacci Pullback and Reversal Zones (BullByte): ATR 스윙 + 피보 구간 + 캔들 확인](../2-2-tradingview/2-2-03-fib-pullback-reversal-zones.md) — 우선순위 3
- [2-2-08 Fair Value Gap Mitigation & Target Zones (PhenLabs): ATR로 거른 FVG + 진입/SL/TP1~3](../2-2-tradingview/2-2-08-fvg-mitigation-target-zones.md) — 우선순위 3
- [2-3-01 Hedonist Reality Check: 인기 전략 30개를 Binance 퍼프 100종에서 정직하게 시험](../2-3-community/2-3-01-hedonist-hall-of-shame-baselines.md) — 우선순위 5
- [2-3-03 r/algotradingcrypto u/CamundaJenkins: 4h/1d 멀티 플레이북(sweep-reclaim 등)](../2-3-community/2-3-03-camundajenkins-sweep-reclaim-playbooks.md) — 우선순위 4
- [2-3-06 X @CryptoPatel: BTC 유동성 훑기(SMC) 로드맵 — 채점 불가 사례](../2-3-community/2-3-06-cryptopatel-smc-roadmap.md) — 우선순위 2

## 공통점 (짧게)
'여러 번 방어된 레벨만 쓴다'(2터치 풀·레벨 없는 꼬리 거부 폐기)는 서로 다른 독립 출처가 같은 결론 — 우리 ≥2터치·≥2일 규칙과 방향 일치. 단, 이 결론의 승률 증거는 자기보고뿐.

*등급: A=우리가 직접 채점 / B=공개 백테스트(거래 수 제시, 제3자 재현 없음) / C=미검증.*
