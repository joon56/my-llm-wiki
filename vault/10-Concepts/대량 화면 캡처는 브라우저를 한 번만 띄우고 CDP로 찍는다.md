---
title: 대량 화면 캡처는 브라우저를 한 번만 띄우고 CDP로 찍는다
tags:
  - dev/tooling
  - dev/frontend
status: distilled
publish: true
lang: ko
translation: en/10-Concepts/For-Bulk-Screenshots,-Launch-the-Browser-Once-and-Capture-Over-CDP
created: 2026-12-11
sessions:
  - 04edd1e1
sources: []
---

## 한 줄 요약

HTML 쪽 수십~수백 장을 이미지로 찍을 때 쪽마다 headless 크롬 프로세스를 새로 띄우면 느리고 어디선가 멈춘다 — **브라우저를 한 번만 띄우고 DevTools 프로토콜(CDP)로 이동·대기·캡처를 반복하며, 단계마다 제한 시간을 건다.**

## 내용

- 실패: HTML 슬라이드 109쪽을 PNG로 찍으려고 쪽마다 `chrome --headless=new --screenshot=… --virtual-time-budget=6000`을 새 프로세스로 실행했다. 3쪽에서 브라우저가 멈춰 subprocess 제한 시간 180초를 다 쓰고 실패했다. 쪽마다 시간 제한과 재시도를 넣어도 매번 브라우저를 새로 여는 방식은 느리고 다시 멈췄다.
- 해법: 크롬을 `--remote-debugging-port=0`으로 한 번만 띄우고, 프로필 폴더에 생기는 `DevToolsActivePort` 파일에서 포트를 읽어 CDP로 붙는다. 쪽마다 `Emulation.setDeviceMetricsOverride`로 화면 크기를 고정하고 `Page.navigate` → 로드 완료 대기(60초 상한) → `Page.captureScreenshot`을 반복했다. 109쪽을 백그라운드로 끝까지 찍었다.
- 왜 낫나: 프로세스 시작과 프로필 초기화가 한 번뿐이고, 단계마다 제한 시간을 걸 수 있어 멈추면 어느 쪽의 어느 단계(불러오기 등)에서 멈췄는지 바로 드러난다. `--screenshot` 한 방짜리 실행은 멈춰도 이유를 알려 주지 않는다.
- 같은 틀로 영상도 만든다: 시간 t의 화면을 그리는 페이지를 프레임마다 `Page.captureScreenshot`으로 찍어 ffmpeg(libx264, 30 fps)로 묶으면, 실시간 화면 녹화와 달리 컴퓨터 속도와 무관한 결정론적 영상이 나온다.
- 해상도는 인자로 바꾼다: PPTX에 넣을 고해상도 화면은 같은 스크립트에서 배율 인자만 올려 3배로 다시 찍었다.
- 찍은 뒤 보는 법: 109장을 하나씩 열지 않고 축소판을 격자로 모은 모음 그림(contact sheet)으로 배치를 훑고, 수식·유도가 많은 쪽만 원본 크기로 봤다. 둘을 합쳐 고칠 곳 두 개(목차 쪽 아래 빈 공간, 유도 쪽 한 줄의 어색한 줄바꿈)를 찾았다.

## 출처

- 비공개 Claude Code 세션 로그에서 정제 (세션 04edd1e1).
- 관련: [[생성한 차트는 이미지로 읽어 시각 검토한다]], [[구상 데모에 넣는 숫자와 사례도 증거 규칙을 따른다]], [[출력이 없는 검사는 통과가 아니다 — 심어 둔 오류로 검사기부터 확인한다]]
