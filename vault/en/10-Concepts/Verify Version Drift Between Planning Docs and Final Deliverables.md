---
title: Verify Version Drift Between Planning Docs and Final Deliverables
tags:
  - dev/docs
  - research/writing
status: distilled
publish: true
lang: en
translation: 10-Concepts/계획-문서와-최종-산출물의-버전-드리프트를-검증하라
created: 2026-07-26
sources: []
---

## Summary

Don't quote planning documents like a README or DESIGN.md at face value — plans and final deliverables inevitably drift apart during development, so cross-check anything you cite against the latest output first.

## Details

- Real example: design doc v5 named a metric `ra_score`, but the final report v6 had renamed it to `any_accident` — citing the design doc alone would have referenced a value that no longer existed.
- Why drift happens: a planning document records "intent at the time" and then stops changing, while the deliverable keeps getting revised. Updating the doc to match the deliverable is almost always forgotten.
- Verification procedure: before using a fact (a number, a name, a structure) drawn from a planning document, re-confirm that same fact against the final deliverable (the latest file version, the actual run output). If they disagree, the deliverable is the truth.
- Same root problem as data architectures built around manual synchronization instead of a single source of truth — hand-synchronized copies inevitably diverge.
- A report is a derivative of the code. In the first round, tests were cut from 109 to 60 after the report had gone in, so several PDF pages (test counts, line counts, a group table, four screenshots) no longer matched the code — and with the source Word file on another device, the PDF had to be patched by hand just before the deadline. The second round fixed the order: freeze the code (record a source hash) → have a script pull numbers, line numbers, and figures from the frozen code into the template → convert to PDF (the same principle as [[Freeze the Analysis With a Tag, Then Compute Results Once]]).
- If changes land after the freeze, check the line count first: if only comments changed and the line count is the same, line-number citations and figures stay valid; if the line count changed, regenerate the report and update the freeze hash.
- Run report-vs-code consistency as a separate, independent review: 40 line-number references, the test count, the hash, and the on-screen strings all matched, and it caught one wrong figure (peak memory).
- Documents inside one repository drift from each other too: the spec body still described the old speed criterion (Doppler), while the decision records, code, and results followed the new one (GPS path distance ÷ time), and some output columns and warning flags listed in the spec did not exist in the code. Under a rule that forbids editing the spec, leave it and state in the summary's limitations chapter that the actual analysis followed the decision records. The preventive habit: give each version's plan a results section listing every decision that changed during implementation (sample scope for checks, input units, expected counts).
- Presentation slides are derivatives as well: most phone screenshots in a deck were design mockups that showed features the real app did not have (a missing tab, a different bottom menu), and the script stated facts that contradicted the code (where the resource folder lives, what the screen on/off broadcast was actually used for). Sixteen fresh captures from the real app replaced them. File names drift too — a capture named "home" showed a different screen, so open the image instead of trusting the name.
- An editing copy and a submission source kept side by side soon diverge: exporting the collaborative document to PDF added pages to a submission document and stamped dates and mention chips on it. The typesetting source (Typst, which ships inside Quarto, so no TeX install is needed) was declared canonical and the collaborative copy marked "old version"; every fix was compiled and its page count checked with pypdf. The submitted file stays untouched, and variants go into new files.

## Sources
-
