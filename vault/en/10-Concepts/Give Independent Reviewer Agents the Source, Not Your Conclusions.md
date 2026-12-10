---
title: Give Independent Reviewer Agents the Source, Not Your Conclusions
tags:
  - llm/agents
  - tool/claude-code
  - dev/debugging
status: distilled
publish: true
lang: en
translation: 10-Concepts/독립-검토-에이전트에게는-결론이-아니라-원문을-준다
created: 2026-11-21
sources: []
---

## Summary

Tests, coverage and mutants all encode the author's assumptions — **give a separate agent with a narrowed scope only the source material and the code, not your conclusions**, and it will find real defects even after every self-check passes. Then verify each finding against the source before applying it.

## Details

- Case 1: after a large rewrite, a review commissioned "so my own judgment doesn't anchor it" found that a read error on the input was treated as end-of-file — so a truncated file could still report "decrypted == original: YES". The author had wrongly assumed the comparison step would catch it. An earlier review had already surfaced global mutable state that contradicted the design write-up, and tests that could never fail.
- Case 2: reviews ran in parallel with split scopes — (textbook conformance + arbitrary-input defects) / (test quality) / (report vs. code). They produced one more textbook misprint, 12 test gaps and one wrong number in the report.
- Confirm structural feedback by measuring: told that the generalized MixColumns did not match the pseudocode's shape, rewriting it as the textbook's four equations raised encryption from 21.5 to 63.8 MB/s and decryption from 6.4 to 38.0 MB/s.
- De-biased briefs: to verify a table transcription, the reviewer was asked to "transcribe it again" without being given the expected values, and the two readings were diffed mechanically (two S-boxes, 512 cells, all identical). Hand over your conclusion and all you get back is confirmation.
- Give reviewers their own isolated build tooling so they never touch the working tree; while reviews run, the main session does non-overlapping work such as report tooling.
- Re-check findings against the source and the code: of six findings, only one real defect plus some wording and comment fixes were applied; two were rejected with reasons. A claimed textbook error was accepted only after opening the original slide.
- State truthfully who reviewed: a report draft saying "handed to another reviewer" was corrected to "reviewed by a sub-agent of an AI coding tool" — it must not read as if a person did the review.
- Give reviewer agents a time cap too: a test-quality review still running after an hour and a half was asked to "wrap up the report with what you have found so far", and the five test gaps in that report went into both the tests and the mutant list. A report-versus-code review confirmed that all 41 line numbers and figures matched, yet still found nine sentences that were wrong or loose — the numbers can be right while the sentences are separately wrong.
- Reviewers do not know facts that exist only in the conversation: a reviewer flagged several facts the user had confirmed only in chat as "unsupported". They were kept because the evidence was in the conversation, and from the next review on, facts received in conversation were written into a fact file and handed over with the material.
- Parallel writers are independent readers too: per-chapter forks read the source differently from a summary page the main session had written on its own, in two places, and checking the original slides showed the summary was wrong both times. Settle disagreements against the source, not by majority. Related: [[Parallel-Written Sections Pass Alone Yet Contradict Each Other - Collect Cross-Boundary Claims]].

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Split Web Research Into Verifier and Discovery Agents]], [[Coverage Proves Execution, Mutation Proves Checking]], [[A Validation Reference Must Come From a Source Independent of What It Checks]], [[Parallel-Written Sections Pass Alone Yet Contradict Each Other - Collect Cross-Boundary Claims]]
