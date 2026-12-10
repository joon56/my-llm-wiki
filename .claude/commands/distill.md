---
description: Unattended distillation — scan every local Claude Code session, write publishable KR/EN concept notes, deploy
---

# /distill — unattended wiki distillation

Owner decision (2026-12-11): **no review step.** Distill every local Claude Code session, publish every note that is safe (`publish: true` + English twin), and deploy. Privacy is the only gate — when in doubt, leave it out. Do not stop to ask for title or publish approval.

Paths are relative to this repo (`my-llm-wiki/`). When run from the parent workspace, `cd` here for every script. Use the session scratchpad for all temporary files (`<tmp>` below). Run Python as `py -X utf8`; write scripts to files instead of shell heredocs (Git Bash mangles backslashes).

## 0. Preflight
1. `git status` — only `vault/90-Archive/` (ignored) may be dirty. Otherwise commit or stop and report.
2. Hook health: compare the newest `date:` in `vault/90-Archive/claude-sessions/` with the newest transcript in `~/.claude/projects/`. A gap of days means the SessionEnd hook broke — check `~/.claude/settings.json` (quoted forward-slash paths) and report it.
3. `_dropbox/` holds claude.ai exports (`*.zip`/`*.json`) → run the `/ingest` steps first.
4. `_private/privacy-terms.txt` must exist (gitignored, never commit; format in `scripts/distill_tool.py` → `load_terms`). If missing, create it with the owner's private identifiers you know of.

## 1. Collect and classify
1. `py -X utf8 scripts/cc2obsidian.py --out vault/90-Archive/claude-sessions` — archives every session; a session's existing note is reused by id, curated notes are never overwritten.
2. Find the running session: the newest `.jsonl` under `~/.claude/projects/` whose first prompt is this request. Exclude it.
3. `py -X utf8 scripts/distill_tool.py scan --exclude <id8> --json <tmp>/scan.json`
   - `new` / `raw`: never distilled. `grown`: distilled, then resumed — only turns after the recorded count matter. `done`, `skip`: ignore.
4. `py -X utf8 scripts/distill_tool.py dump --scan <tmp>/scan.json --out <tmp>/lean` — lean copies (`<id8>.md`, turn-numbered, tool calls removed) with sizes.
5. Nothing to process → report and stop.

## 2. Extract and write (parallel subagents)
1. Reference files in `<tmp>`: `existing_notes.md` (`KR title | EN title | tags` for every note in `vault/10-Concepts/`), `prior.md` (per `grown` session: notes that already cite it — `distill_tool.citing_notes`), `moc_sections.tsv` (`## ` headings of both MOCs, paired by order).
2. `brief.md` = the **Agent brief** below, verbatim, with today's date filled in.
3. Batches of ≤ ~180k chars of dumps, grouped by project; one general-purpose agent per batch, all launched at once. Each agent reads `brief.md` + references + its dumps, writes the notes directly, and writes `reports/<batch>.md` + `reports/<batch>.placements.tsv`. Call out sensitive sessions in the prompt (applications, health, exams, private research).

## 3. Consolidate (main session)
1. Read every report. Compare all new titles/summaries across batches and with existing notes; merge or delete near-duplicates (delete both files of a pair, fix links). Spot-read a few notes for privacy and quality.
2. One editor agent applies all reinforcement proposals to existing notes: ≤ 3 condensed bullets per note at the end of `## 내용` / `## Details`, mirrored in the EN twin, the session id added to the KR `sessions:` list. Never parallelize edits of existing notes.

## 4. Integrate
1. Concatenate placements → `py -X utf8 scripts/distill_tool.py moc --placements <tmp>/placements.tsv`
2. `py -X utf8 scripts/distill_tool.py mark --scan <tmp>/scan.json --today <YYYY-MM-DD>` — archive status + backlinks, records processed turn counts, drops duplicate raw copies.

## 5. Verify — every item must pass before pushing
1. `py -X utf8 scripts/distill_tool.py check --terms _private/privacy-terms.txt` → `problems=0` (pairs, links, MOC coverage, unescaped `$` math, PII and private terms in every published file).
2. `py -X utf8 scripts/secret_scan.py <dir>` for `vault/10-Concepts`, `vault/en`, `vault/50-MOC` → 0 HIGH.
3. `cd scripts && py -X utf8 -m unittest discover -s tests -t .` → OK.
4. `cd site && npx quartz build -d ../vault -o <tmp>/site` → no errors or warnings. Delete `site/quartz/.quartz-cache/` afterwards.
Fix and re-run until clean. Never push with an open privacy hit.

## 6. Deploy
1. Stage only intended paths (`vault/10-Concepts`, `vault/en`, `vault/50-MOC`, plus any rule/script changes). English commit: `Distill N concept notes (YYYY-MM-DD)`.
2. `GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=never git push`.
3. Poll one new page on `https://joon56.github.io/my-llm-wiki/` (background loop, ≤ 10 min) until HTTP 200.

## 7. Report
Sessions processed (by kind), notes created / reinforced, anything skipped for privacy, check results, live URL. Sessions that stay `raw` or keep growing are picked up next run.

---

## Agent brief (copy to `<tmp>/brief.md`)

You extract lessons from Claude Code session dumps and WRITE published notes for a personal LLM wiki (public website + public GitHub repo). There is no human review: quality and privacy are on you.

**Lesson bar.** Reusable beyond the project (principle, trap, diagnostic, decision rule, workflow pattern) and backed by concrete evidence in the session (numbers, commands, failure → cause → fix, user corrections, surprises). Not lessons: progress logs, project facts, one-off settings, generic advice, course/textbook content, exam answers. Same concept as an existing note → no new note; propose a reinforcement. One note = one concept; 0–4 notes per session is normal; nothing is a valid outcome.

**Privacy — never write:** real names (including the owner's), student IDs, emails, handles, phone numbers, private repo/site/tunnel URLs, IPs/ports, cloud project IDs, keys/tokens, coordinates/places; school, department, course, professor names or codes; TA, teammate, club or employer internals; third parties; applications/admissions/career specifics (schools, labs, programs, recommenders, deadlines, scores, outcomes, salary); health, finance, family, personal life; unpublished research results; competitor names/scores; exam questions/answers; private project names (describe them generically). Public tools/libraries/models/services are fine. If a session's lessons cannot be separated from personal context, write nothing from it.

**KR note** `vault/10-Concepts/<KR title>.md`:
```
---
title: <KR title>
tags:
  - <tag>
status: distilled
publish: true
lang: ko
translation: en/10-Concepts/<EN title, spaces → ->
created: <today>
sessions:
  - <id8>
sources: []
---

## 한 줄 요약

<1–2 문장, 핵심 주장은 **굵게**>

## 내용

- <bullet 5–8개: 구체적, 일반화>

## 출처

- 비공개 Claude Code 세션 로그에서 정제 (세션 <id8>).
- 관련: [[<KR title>]]
```
**EN note** `vault/en/10-Concepts/<EN title>.md`: same tags/status/publish/created, `lang: en`, `translation: 10-Concepts/<KR title, spaces → ->`, `sources: []`, sections `## Summary`, `## Details`, `## Sources` with `- Distilled from private Claude Code session logs (not published).` and `- Related: [[<EN title>]]`.

**Rules.** Never cite archive note names (they are first-prompt text). KR titles: propositions/concepts in Korean; EN: natural Title Case; no quotes, apostrophes, `?`, `#`, `%`, `&`, `:`, `[`, `]`; dash = ` — ` (KR) / ` - ` (EN). Check the title is not taken (existing_notes.md, and the file does not exist yet). 1–3 related links, exact titles, existing notes or your own. 2–3 tags from the existing taxonomy (see existing_notes.md). Write money as `\$40`. Write files with the Write tool only; never edit existing files.

**Outputs.** The notes; `reports/<batch>.md` (per session: summary, notes written, skipped candidates + reason, reinforcement proposals for existing notes with target title + 1–3 Korean bullets + session id, privacy decisions); `reports/<batch>.placements.tsv` (`KR title<TAB>EN title<TAB>KR section<TAB>EN section`, sections from moc_sections.tsv). Final reply = the report.
