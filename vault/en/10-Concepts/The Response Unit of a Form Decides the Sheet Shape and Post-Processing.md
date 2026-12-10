---
title: The Response Unit of a Form Decides the Sheet Shape and Post-Processing
tags:
  - dev/data
  - research/measurement
status: distilled
publish: true
lang: en
translation: 10-Concepts/폼의-응답-단위가-시트-모양과-후처리를-정한다
created: 2026-12-11
sources: []
---

## Summary

Whether a Google Form takes "one response = one item" or "one response = one person" is not a wording choice but a data-model decision — **when the unit that is convenient for respondents differs from the unit the sheet and the website can process easily, design the repeat slots, branching, conversion step and duplicate handling around that unit together.**

## Details

- Two designs: for a form collecting up to N items per person, (a) item-based takes one item per response, and people with several items continue via "submit another response", so the sheet accumulates one row per item (long format); (b) person-based takes all of a person's items in a single response. Respondents find (b) easier, but (b) costs more on the processing side.
- Per-person responses need repeat slots: repeat the item block across N sections, each ending with "Anything else?" — "yes" jumps to the next item section, "no" to the final section (the last slot omits this question). The design doc writes the block once, and the form builds the rest with "duplicate section".
- Cost 1 — the sheet gets wide: every slot repeats the block's columns (k questions × N slots) and one row becomes one person. If the website or the tally wants one row per item, the data must be unpivoted back. Give people with more items than slots a separate route.
- Cost 2 — duplicates and sign-in: with sign-in off, the same person can submit twice, so responses must be found and merged by an identifying question; with sign-in on and a one-response limit, people without a Google account are locked out. Hand the choice to the operators along with its trade-offs.
- Changing the unit changes all the surrounding text: rewrite every "one response = one item" left in the form description, confirmation message, settings and operator notes; turn off the "submit another response" link and add an "edit your response" note; remove options that only made sense under the old unit; and re-estimate the completion time.
- Decide the unit of consent too: ask for privacy consent once at the top; asking for publication consent per item lets each item get its own visibility. To ask only once, move that question out of the slots.
- Decision order: before building the form, write down "what is one row of the sheet?" and "what does the website or the tally want as one row?". If they differ, put a conversion step in the plan and let the owner choose while seeing both the respondent experience (write everything at once) and the post-processing cost (unpivot, merge).

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Blank-Slate Questions Invite Silence - Ask With Options]], [[Check the Promises in Forms and Documents Against Actual Use and Get Them Confirmed]]
