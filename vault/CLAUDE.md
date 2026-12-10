# 이 볼트에 대하여

Obsidian 기반 개인 LLM 위키. 모든 파일은 마크다운. Quartz 4로 공개 발행됨.

## 규칙
- 링크는 `[[노트 제목]]` 위키링크만 사용. 마크다운 링크 금지.
- 모든 새 노트는 YAML 프로퍼티 필수: title, tags, status, created
- status 값: raw | triaged | distilled
- **publish: true 인 노트만 웹에 발행됨.** 개념 노트는 정보 유출 위험이 없으면 `publish: true`로 만든다 — 검수 없이 발행·배포 (사용자 결정 2026-12-11).
- 공개 노트의 출처는 세션 ID로 적는다(`sessions:` 프로퍼티 + `## 출처`의 "비공개 Claude Code 세션 로그에서 정제 (세션 …)"). 아카이브 노트 제목은 첫 프롬프트 원문이라 링크하지 않는다.
- 노트 제목은 명제나 개념으로. 날짜/로그 형식 제목 금지.
- 한 노트 = 한 개념. 길어지면 쪼개고 링크로 연결.
- `90-Archive/` 는 자동 생성물. 수정 금지. 읽기만. 발행 절대 금지.
- 태그는 계층형: `llm/rag`, `llm/finetuning`, `tool/claude-code`
- 새 노트는 `_templates/` 형식을 따름.
- **발행(`publish: true`) 노트는 영어판을 함께 유지한다**: `vault/en/` 미러 경로 + frontmatter `lang`/`translation` 짝 연결 (KR/EN 토글용). 비발행 노트는 번역 불필요.

## 자주 쓰는 작업
- 정제(/distill): 로컬의 모든 Claude Code 세션 → 개념 노트(KR+EN) 작성·발행·배포. 검수 없음, 개인정보만 게이트. 절차는 `../.claude/commands/distill.md`.
- MOC 갱신: 50-MOC/*.md 의 링크 목록 최신화
