---
title: When a Published Number Disagrees With the Data, Fix the Sentence, Not the Data
tags:
  - research/writing
  - research/measurement
status: distilled
publish: true
lang: en
translation: 10-Concepts/이미-공개한-숫자가-자료와-다르면-자료가-아니라-문장을-고친다
created: 2026-12-11
sources: []
---

## Summary

When a number in an already-distributed talk or document differs from the frozen analysis data, bending the later report to the published number means writing that you made measurements you never made — **reconcile the documents with a sentence that fixes what the number refers to (plan or actual), and if the numbers truly must match, collect the missing data as a supplementary measurement and publish it as a new version next to the original.**

## Details

- Typical situation: a talk states the planned sample size (N sessions per person, or N people), but the analysed sample is smaller (dropouts, scheduling, equipment problems). The slides are already out, and the final report comes later. Matching the report's numbers to the talk would mean claiming measurements that were never taken.
- A number is never alone: the sample size is the n behind the result tables and figures, and it sets the width of confidence intervals and whether a baseline counts as final or provisional. Change only the number in the text and every table, figure and verdict that depends on it silently becomes false. Before changing anything, list the downstream outputs that use the number.
- Fix 1 — correct the referent: a sentence like "planned: N sessions per person; analysed: see Table 2 (with the reason for the gap)" puts plan and actual side by side, so the published number reads as the plan and the documents no longer contradict each other. Put the same sentence in the methods section, the table caption and the appendix.
- Fix 2 — actually fill the gap: if time allows, run the missing measurements, but write down the rules of the supplementary measurement (who, how many sessions, exclusion criteria) before seeing any results. Publish the recomputed results as a new version (v1.1) next to the original (v1.0) without overwriting it, and state the cost up front: every number in the report has to be redone.
- Fix 3 — disclose it as a limitation: explain in the limitations section why plan and execution differ, and add a line on how much the conclusions lean on that gap.
- Prevention: in slides made while data collection is still running, separate planned and current values ("planned N, current M") and mark numbers from before the freeze as provisional. That leaves far less room for a published number and the final data to diverge.
- General rule: when a published sentence and the data disagree, what you can change is the sentence's scope or referent, or the data you newly collect. Bending already-collected data to fit the sentence is not an option.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Verify Version Drift Between Planning Docs and Final Deliverables]], [[Freeze the Analysis With a Tag, Then Compute Results Once]], [[Filling Unrecorded Conditions With Planned Values Fails Silently]], [[After Seeing Results, Change the Framing, Not the Verdicts]]
