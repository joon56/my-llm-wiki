---
title: Recompute Every Transcribed Number From Raw Values - Separate Rounding Drift From Real Errors
tags:
  - dev/data
  - research/writing
  - llm/agents
status: distilled
publish: true
lang: en
translation: 10-Concepts/옮겨-적은-숫자는-원값에서-다시-계산해-전수-대조한다-—-끝자리-차이와-내용-차이를-가른다
created: 2026-12-11
sources: []
---

## Summary

Numbers in a document written by another session or a teammate **mix in values recomputed from rounded display figures and values worked out backwards** — re-derive every one of them from the raw values by script, and report the differences split into last-digit drift (rounding) and content errors (wrong definition or source). The counts in that audit should also come from the tool, not from hand tallies.

## Details

- Case: another AI session that had designed the study sent a build instruction for the final summary (500–700 lines) in three revisions. A script re-derived its numbers from the raw result tables: 88 of 956 differed — 86 in the last digit, 2 in content — and no verdict or conclusion changed.
- The fingerprint of last-digit drift: recompute ratios, differences, or shares from table values printed to one or two decimals, and the last digit parts ways with the raw-value result. So the differences cluster in items with many derived steps (32 in just two items such as the speed decomposition). Write the body from raw values and put a per-item difference table in an appendix.
- Content errors look different: (a) back-derived values — a "frame count" field had been worked backwards from the stage's mean speed, while the repo held no frame counts, only per-trial video timestamps; (b) ranges with mixed conditions — the upper end of "9–17% at ±10 ms" was the value for ±13 ms; (c) loose bounds — "equal within 0.15 pp" was actually up to 0.20 pp.
- Let the tool do the counting. Two hand-tallied figures reported along the way ("86 of 886" and "712 included 21 extra") were both wrong, and the second error came from correcting the first. The reference switched to the count produced by the check tool, which gives the same output on every rerun.
- Recompute along an independent path. Hand calculations solve the formulas directly without going through the package functions, and only after all 307 values with a code counterpart matched was that recomputation trusted as the reference. The 230 unit tests had checked hand calc = code on example inputs; this audit did the same on measured inputs.
- Make the same check a build gate. Every number on the presentation slides was extracted and looked up in the result tables and the check table: of 1,346, five kinds were not found (an intermediate value, a unit conversion, citation numbers), each with a stated reason. The project map's build stopped whenever a fact a sentence relied on disagreed with the result tables.
- Factual claims get audited too — not just the numbers but statements about where they came from. If a handed-over document says, for example, "this value is not in the result tables, so it was computed separately", search the tables; if it says "run with default settings", check the settings recorded in the run log. Where they differ, leave the received document alone, write the summary from the repo's facts, and list the point with evidence under "where we wrote it differently from the instruction".

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Let the LLM Pick Evidence IDs and Let Code Fill Quotes and Numbers]], [[Verify Version Drift Between Planning Docs and Final Deliverables]], [[Never Trust PDF Table Extraction Without Cross-Checking the Prose]]
