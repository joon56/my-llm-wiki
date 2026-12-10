---
title: 집계 정렬 키에 Sum을 쓰면 중복 행이 순위를 부풀린다
tags:
  - dev/db
  - dev/debugging
status: distilled
publish: true
lang: ko
translation: en/10-Concepts/Sorting-by-a-Sum-Aggregate-Lets-Duplicate-Rows-Inflate-Rankings
created: 2026-10-05
sessions:
  - 73cbd439
sources: []
---

## 한 줄 요약

리더보드 정렬 키를 `Sum(scores__score)` 같은 조인 집계로 만들면, 한 제출의 점수 행이 중복 저장됐을 때 **화면엔 0.58로 보이지만 정렬엔 1.16으로 들어가** 낮은 점수가 1위에 오른다.

## 내용

- 관찰: 공개 리더보드 1위의 점수가 0.58인데, 바로 아래에 0.65 팀들이 줄지어 있었다.
- 진단 순서: 공개 API로 행마다 점수 객체 수를 셌다 → 다른 행은 4개(지표당 1개), 그 행만 8개(같은 값이 id만 다르게 두 번). 플랫폼 소스의 정렬 코드는 `annotate(primary_col=Sum('scores__score', filter=Q(scores__column=primary_col)))`였다.
- 원리: 1:N 관계에서 "제출 하나에 지표값 하나"를 가정하고 Sum·Count를 정렬 키로 쓰면, 채점 재시도 등으로 중복 행이 생기는 순간 값이 배가된다. 표시 로직은 값 하나만 보여 주므로 불일치가 화면에 드러나지 않는다.
- 방어: 정렬 키는 Max나 단일 값 조회로 만들거나, (제출, 지표) unique 제약을 먼저 보장한다. 정렬에 쓰는 값과 화면에 표시하는 값이 같은 소스에서 나오는지 확인한다.
- 대응 습관: 표시 점수와 정렬 순서가 어긋나면 "숨은 다른 점수"를 가정하기 전에 원천 데이터의 행 개수부터 센다.
- 영향 판단: 실제 순위는 그대로이고 표시만 밀린다. 최종 결과가 다른 단계에서 결정되면 무해하다. 제보할 때는 해당 제출 id를 명시한다.

## 출처

- 비공개 Claude Code 세션 로그에서 정제 (세션 73cbd439).
