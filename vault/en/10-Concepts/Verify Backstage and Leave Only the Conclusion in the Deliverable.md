---
title: Verify Backstage and Leave Only the Conclusion in the Deliverable
tags:
  - llm/agents
  - work/communication
  - dev/workflow
status: distilled
publish: true
lang: en
translation: 10-Concepts/검증은-무대-뒤에서-하고-산출물에는-결론만-남긴다
created: 2026-12-11
sources: []
---

## Summary

An agent told that something is top priority ("implement exactly as the source material says", "verify every number") tends to prove its compliance inside the deliverable. As source parentheses, cross-check printouts and experiment tables pile up, readers find it off-putting or take the result for something tailored to specific inputs. **Keep running every check, but keep the evidence in tests and progress notes; leave in the deliverable a one-line conclusion and only the evidence the reader will actually use.**

## Details

- Report: the overview carried five "(slide …)" source parentheses plus algorithm and figure numbers in parentheses, and kept repeating assurances such as "without switching to a calculation method that differs from the source". The user: "There's so much of that it honestly feels off-putting and out of place. Let mentions of following the lecture notes come up naturally - adjust how often and where." The statement that the source was followed stayed in three places only: the opening paragraph of the implementation section, the component mapping table, and the section that checks the worked examples.
- Program output: the first line named the source, followed by 19 lines of per-example cross-check values. When the user ran random text through it, lines saying the output matched the source kept appearing, and it felt "as if it were running on a fixed seed, even though it isn't" - a general implementation looked like a program built only for the examples. The tests were already checking each value, so the screen kept a single line: "calculation check: 17 of 17 example values match". Output shrank from 42 to 25 lines, and mentions of the source in the main file from 36 to 12.
- Answers: in an exam-prep Q&A, asked why one scheme is faster than another, the agent counted the operations of both in code, timed them and attached the speed ratios. The user: "Just summarize it. Don't go as far as running experiments." From then on the saved preference was: no experiment or timing results in answers, but numbers are still verified in code.
- This is not about verifying less. In all three cases verification kept running (55 tests passing, all 85 mutants detected, numbers in the Q&A computed in code). What changed is where the evidence sits: tests, figures and hashes in the progress notes, one mapping table, records produced on request.
- The test is what the reader will do with it. Page tags in the Q&A stayed, because the user used them to look up the page; the report's mapping table, with its source-location column, stayed too. What went were repeated assurances that give the reader nothing to do.
- The same correction arrived twice: right after the report was fixed, the next request raised the same point about code comments and program output. A "fix only what I asked" rule forbids silently changing sibling artifacts, but not finding where the same pattern remains and asking first. In the report after the second correction, a remaining test-screen group title was flagged up front as "left as is; will change if you want".

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Coverage Proves Execution, Mutation Proves Checking]], [[Make the LLM Flag Every Sentence Written Beyond the Source Material]], [[Explain in the Source Notation and Coin No New Names]]
