---
title: Parallel-Written Sections Pass Alone Yet Contradict Each Other - Collect Cross-Boundary Claims
tags:
  - llm/agents
  - dev/docs
  - dev/workflow
status: distilled
publish: true
lang: en
translation: 10-Concepts/나눠-쓴-조각은-각자-통과해도-서로-어긋난다-—-경계를-넘는-주장은-목록으로-받는다
created: 2026-12-11
sources: []
---

## Summary

When several workers (agents) each write part of one document, **every part can pass its own checks while facts and references between parts disagree.** Have each worker report what it asserted outside its own part, give every shared fact a single owning part, and have the parent reconcile that list and the summary sections at merge time.

## Details

- Case: a 13-step study page was written by per-step forks, each in its own fragment folder (body, scripts, tests, error notes). Every step passed its calculation tests, browser click tests, a naming-rule lint and a quote check, and the assembled page passed all 1,061 click checks.
- What reconciliation still found: the publication year of the same reference book appeared as 1996 in some steps and 1997 in others. Two steps pointed readers to "the full table in STEP 8", but STEP 8 had no full table. A later re-check found the wrap-up step's glossary saying an element "appears in only two methods", while another step explained that a variant of a third method uses it too.
- The device that worked was a cross-boundary claim list: every fork's completion report carried a section "Cross-step facts stated (for you to reconcile)", listing only what it asserted outside its own part - numbers used in another step, one-line summaries of other steps, page ranges. The parent checked the list as soon as the fork owning that step finished.
- Contradictions cluster in summary sections: the overview step held one-line summaries of the other 12 steps and the wrap-up step held definitions and comparison tables, so they carried the most cross-boundary claims, and the contradiction found on re-check sat in the wrap-up glossary. Re-read summary and glossary parts last, against the finished body parts.
- Give every shared fact one owner: a comparison table spanning several steps was assigned to one step, and the others only link to it. But "it is over there" is also a claim, so check at merge time that the owner really contains it (the missing table above). Shared calculations lived in one shared code file, leaving no room for numbers to drift.
- Report problems in other parts instead of fixing them: one fork found a label error in a figure belonging to another step, left its own fragment untouched and filed it in its error note as that step's item. The parent confirmed it on the original page image and applied it to that step.
- Why per-part checks miss this: each part's checks only see that part's spec, while claims between parts are free text. Multi-agent reports and documents written chapter by chapter have the same structure.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Split Parallel Subagents by File Ownership and Keep Builds in the Main Session]], [[Parallel Forks Copy the Parent Context and Model but Share One Quota]], [[Verify Version Drift Between Planning Docs and Final Deliverables]]
