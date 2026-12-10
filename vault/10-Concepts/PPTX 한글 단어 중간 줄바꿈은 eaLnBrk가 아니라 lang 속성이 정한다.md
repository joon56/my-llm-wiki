---
title: PPTX 한글 단어 중간 줄바꿈은 eaLnBrk가 아니라 lang 속성이 정한다
tags:
  - dev/docs
  - dev/debugging
status: distilled
publish: true
lang: ko
translation: en/10-Concepts/Korean-Mid-Word-Line-Breaks-in-PPTX-Are-Set-by-the-lang-Attribute,-Not-eaLnBrk
created: 2026-12-11
sessions:
  - bff996c4
sources: []
---

## 한 줄 요약

코드로 만든 PPTX에서 한글이 단어 중간에서 끊기면 줄바꿈 속성(`eaLnBrk`)이 아니라 **글자 run의 언어 태그를 본다** — 라이브러리가 박은 `lang="en-US"`를 `lang="ko-KR"`로 바꾸자 PowerPoint가 어절 단위로 줄을 바꿨다.

## 내용

- 상황: pptxgenjs 3.12로 145장짜리 한국어 보고서 덱을 생성했다. 제목과 구역 표지 설명문에서 한 어절이 두 줄로 갈라졌다.
- 첫 가설 두 개는 틀렸다: (1) pptxgenjs 3.12는 run마다 `<a:pPr>`를 하나씩 써서 문단 속성이 중복되는데, 후처리로 첫 번째만 남겨도 그대로였다. (2) 모든 `<a:pPr>`에 `eaLnBrk="0"`을 넣어도 효과가 없었다.
- 변형 실험으로 확정했다: 같은 문단을 속성만 바꿔 렌더하니 run이 `lang="ko-KR"`이면 어절 단위로, `lang="en-US"`면 단어 중간에서 끊겼다. `eaLnBrk`·`latinLnBrk`는 이 환경(PowerPoint 16)에서 결과를 바꾸지 못했다.
- 수정: 저장 뒤 JSZip으로 슬라이드 XML을 열어 `lang="en-US"`를 `lang="ko-KR" altLang="en-US"`로 일괄 치환했다. 같은 후처리에서 코드 글꼴 run에 붙는 `<a:ea typeface="Consolas">`도 한글 글꼴로 바꿨다 — 그대로 두면 코드 속 한글이 의도하지 않은 글꼴로 대체된다.
- 판정은 실제 렌더러로 한다: PowerPoint COM으로 PDF를 내보내 PyMuPDF로 쪽 PNG와 6장 묶음 시트를 만들어 눈으로 보고, 넘침은 `TextFrame2.BoundHeight`를 상자 높이와 비교해 수치로 잡았다.
- 잰 값은 빌드 경고로 굳힌다: 26pt 제목은 측정 폭 12.11in에서 한 줄, 12.14in에서 줄바꿈됐다. 글꼴 메트릭(맑은 고딕 한글 1.0em, 줄 높이 1.331em, Consolas 0.55em)으로 폭을 렌더 전에 계산해 한도를 넘으면 빌드가 경고하게 했다.
- 일반화: 문서 생성 라이브러리는 언어 태그 기본값을 영어로 박아 두기도 한다. 한국어 문서를 생성하면 먼저 run의 `lang` 값을 확인한다.

## 출처

- 비공개 Claude Code 세션 로그에서 정제 (세션 bff996c4).
- 관련: [[생성한 차트는 이미지로 읽어 시각 검토한다]], [[시각적 오버플로 판단보다 DOM 측정값이 우선한다]]
