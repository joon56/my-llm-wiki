---
title: A Sign-Only Verdict Flips on a Single Input Near Zero
tags:
  - research/statistics
  - ml/evaluation
status: distilled
publish: true
lang: en
translation: 10-Concepts/부호만-보는-판정은-0-근처에서-입력-한-칸에-뒤집힌다
created: 2026-12-11
sources: []
---

## Summary

A decision rule that only looks at the sign — "supported if the correlation is positive" — **lets noise decide whenever the statistic sits near zero**. Report the magnitude next to the verdict, close any open input that could flip the sign before freezing, and when an input changes after the results, keep both versions together with the source of the correction.

## Details

- Mechanism: near zero, a sign rule is a coin toss. Once the standard error is larger than the estimate, a single input cell, one rounding step, or one sample decides the sign.
- Hypothetical example: six stores are each judged "effective" if the rank correlation between discount depth and sales is positive. With correlations of +0.62, +0.48, +0.35, −0.02, −0.05, and −0.41, three stores qualify. Fix one mislabeled week in the fourth store and −0.02 becomes +0.03, so the headline turns into "4 of 6". The data say almost exactly the same thing; only the reported number moved.
- Report the magnitude next to the verdict. "4 of 6" on its own is rebutted by anyone who reads the correlations. The sentence that holds up is written in magnitudes and uncertainty — "a clear positive relationship in three stores, near zero in two, negative in one", with per-store values and intervals. Keep the results table on the pre-registered rule, and where the text describes things differently, state the rule's literal verdict in a one-line table note.
- One yardstick for everyone. Fix the criterion for calling a result "no relationship" (say |ρ| ≤ 0.1, or an interval that includes zero) and apply it to every unit and every metric. Relabeling only the one that caught your eye is selective interpretation; if a unit really needs separate treatment, log a reason that applies to that unit alone.
- Close sign-flipping inputs before freezing. If a near-zero unit still depends on an unconfirmed input (a condition label, a file-to-unit mapping, a unit conversion), push the freeze until it is answered. Close the input from its source (original records, confirmation from the person involved), not from the results, and do not compute the alternative's results before the answer arrives — once computed, you know which answer is convenient.
- When an input changes after the results, keep both versions. Set the current results aside → edit the input → rerun → compare before and after, cell by cell → log the changed verdicts and values plus the source of the correction (who reported what and when, verbatim) in the decision record and the facts document. In a public repo, that verbatim record is the only defense against it reading as "changed the input after seeing the results".
- Fix it at design time: pair the sign rule with a magnitude condition (a smallest effect size of interest, SESOI, or "the confidence interval excludes zero") and pre-register three outcomes — positive, undetermined, negative. In the example, with |ρ| ≤ 0.1 as undetermined, both before and after the fix read "3 positive, 2 undetermined, 1 negative", so a single input cell can no longer move the headline.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[After Seeing Results, Change the Framing, Not the Verdicts]], [[Freeze the Analysis With a Tag, Then Compute Results Once]], [[Effects Smaller Than the Leaderboard Resolution Cannot Be Read]]
