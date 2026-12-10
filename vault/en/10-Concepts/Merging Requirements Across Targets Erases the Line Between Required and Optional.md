---
title: Merging Requirements Across Targets Erases the Line Between Required and Optional
tags:
  - llm/agents
  - work/communication
status: distilled
publish: true
lang: en
translation: 10-Concepts/여러-곳의-제출-요건을-합쳐-요약하면-필수와-선택이-지워진다
created: 2026-12-11
sources: []
---

## Summary

Summarizing several targets' submission requirements as "mostly A, B and C" **erases each target's required / optional / harmful / forbidden distinctions and leads the user to wrong decisions** — keep requirements in a per-target table, label every cell with its modality, and settle it from the exact source clause and the actual input form.

## Details

- Why it gets erased: a sentence like "mostly A, B and C" has no slot for modality. Listeners either apply the heaviest requirement to every target or miss a requirement that only one target has. Hypothetical example: reading a detailed budget sheet that only one of several grant calls asks for as required by all of them, and planning the schedule around it.
- Each re-summary blurs it further. Source, then first summary, then a summary of the summary: "conditional" turns into a flat statement and "required" into "recommended". When an agent compiles requirements, do not let it summarize its own summary; have it regenerate from the source table each time.
- The actual form is the final judge. Hypothetical example: a field labelled optional in the guide but marked required on the actual input screen. Before submitting, reconcile the table against the input screen (a screenshot) once more.
- Modality has more than two values. Hypothetical examples: required (a signed consent form), optional (reference material), optional but harmful (an FAQ saying appendices over the page limit are penalized), forbidden (affiliation shown on a submission for blind review), conditional (only companies founded within the last three years). Give every cell one of these labels, a link to the source and the date it was checked.
- Easy-looking fields hide preconditions. Hypothetical example: a single upload field for a partner-institution confirmation that actually presupposes an official letter from that institution, which takes days. Record preconditions in their own column.
- Some fields act on entry. Hypothetical examples: a form that places a pre-authorization the moment a payment method is entered, or a submission system that lists your title publicly as soon as a draft is saved. Mark these in the checklist as "confirm before entering".
- Answer eligibility questions by quoting the clause, not a summary. Quoted verbatim, a clause shows separately whether it restricts a status or an action, which period it applies to, and who the exceptions are open to. A summary blurs all three into one sentence.
- Right before submitting, build an input-value table that uses the form's exact field names (field, value, source quote), and add a check that the title and abstract entered in the form match those in the attached files.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Example and Optional Items in a Spec Are Not Requirements]], [[Passed Deadlines Get Extended - Schedule Facts Need Re-Verification]], [[Make Each Claim Only as Strong as the Sources a Reader Can Check]]
