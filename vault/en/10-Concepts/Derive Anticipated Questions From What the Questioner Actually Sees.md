---
title: Derive Anticipated Questions From What the Questioner Actually Sees
tags:
  - work/communication
  - work/teaching
status: distilled
publish: true
lang: en
translation: 10-Concepts/예상-질문은-질문자가-보는-자료에서-역산한다
created: 2026-12-11
sources: []
---

## Summary

Anticipated questions drawn from everything you know (the full code and design) fill up with **questions the questioner cannot ask**. Work backward from **the material the questioner actually sees (the slides) and the types of questions actually asked**, and tag every question with the spot in that material it comes from.

## Details

- What happened: for a final class presentation, the first question bank was built from the app's full code - 240 questions organized by week. The user pointed out that the evaluators write their questions from the slides alone, and that many questions needed knowledge of the whole codebase. After re-reading the 14 slides, the bank was rebuilt to 222 questions; questions answerable only by opening the code (where a particular operator is used, why no parent class was written, a layout constant) were dropped.
- Calibrate the type on real past questions: the questions actually asked on the first day of other teams' presentations were all concept-level, not code details - a definition, when to use something, the difference between two things, the role of an attribute or function, why it was used. The user also found them sharper than expected. Questions were generated per concept in 8 such types.
- Mine the material for question sources: for each slide, collect the concept words in the title and subtitle, every visible line of code, the numbers and text in screenshots (a progress percentage, "11 of 16 done"), and the technology names on cards, and summarize them as "where questions will come from on this slide". Each question carries its basis in gray (e.g. "slide 9 code `return true`").
- Flaws in the material attract questions: an old screenshot showing a tab that no longer exists, a resource type listed on the wrong folder card, a font edition without Hangul glyphs claimed for Korean text, and code shortened on the slide each became a "caution" question with a prepared answer.
- Make answers sayable: 2-3 sentences to say as-is plus one line on where our app uses it. Answers are folded so the learner answers aloud first and then checks, and 77 "look at first" questions are flagged for when time runs out.
- The learner's time budget is a design input: the user had only a few hours to study, and mixing concepts and code in one card made the concepts look like more than they were. A code-free concept-summary tab (with study order and time allocation) was split out and linked to the code review.
- Check factual claims in the material against the code: the material said a syntax feature was never used, and a search found it in 3 places. The more likely a claim is to be repeated in front of the questioner, the sooner it should be searched.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Time a Talk by the Syllable Count of Its Script and Cut Definitions First]], [[Verify Version Drift Between Planning Docs and Final Deliverables]]
