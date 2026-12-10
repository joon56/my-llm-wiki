---
title: 피처는 다 넣으면 진다 — 그룹 ablation과 상보성
tags:
  - ml/features
  - ml/evaluation
status: distilled
publish: true
lang: ko
translation: en/10-Concepts/More-Features-Can-Lose---Group-Ablation-and-Complementarity
created: 2026-08-04
sessions:
  - acd3615e
sources: []
---

## 한 줄 요약

단변량 랭킹 상위 N개를 자르는 대신 도메인 그룹 단위 ablation으로 피처 조합을 고른다 — 전부 넣은 조합(val AUC 0.665)이 골라 넣은 조합(0.706)보다 낮았다. 개별 강도가 아니라 상보성이 이긴다.

## 내용

- 맥락: NHIS 표본코호트(환자 2,532명)로 2012년 입원을 예측하는 과제. 모델 구조는 고정, 데이터·피처만 바꿀 수 있는 조건.
- 방법: baseline(인구통계) 위에 도메인 그룹을 하나씩 추가하는 그룹 ablation으로 각 그룹의 한계 기여를 측정 — 단변량 중요도 순으로 상위 N개를 자르는 방식이 아님.
- 핵심 결과: demo+ALL(전체 피처)이 val AUC 0.665로, demo+util(의료이용 그룹만 추가) 0.706보다 오히려 낮았다. 피처를 더 넣는 것이 성능을 깎을 수 있다.
- 중복 처리: M_/D_ 계열 의료이용 변수는 정보가 겹치므로 대표 변수 하나만 남긴다.
- 상보성 유지: 단변량 랭킹은 낮아도 다른 그룹이 못 담는 정보를 가진 도메인 변수 — 과거 입원 이력, Charlson 동반질환 지수, 산정특례 보장 — 는 유지한다.
- Charlson 지수는 ICD 진단코드에서 파생하는 표준 중증도 피처로, 개별 코드 더미보다 압축된 신호를 준다.
- 교훈: 피처 선택의 단위는 개별 변수가 아니라 그룹이고, 판단 기준은 개별 강도가 아니라 조합의 상보성이다.

## 출처

- 비공개 Claude Code 세션 로그에서 정제 (세션 acd3615e).
- 관련: [[train-val 지표 갭이 과적합의 신호다]]
