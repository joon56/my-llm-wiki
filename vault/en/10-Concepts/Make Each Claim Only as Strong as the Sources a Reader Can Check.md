---
title: Make Each Claim Only as Strong as the Sources a Reader Can Check
tags:
  - research/writing
  - dev/docs
status: distilled
publish: true
lang: en
translation: 10-Concepts/문서의-주장은-독자가-대조할-수-있는-출처만큼만-강하게-쓴다
created: 2026-12-11
sources: []
---

## Summary

Readers check a document's sentences against its attachments, public records, header links and the strict meaning of technical terms — **when sources disagree, use the weaker wording until a primary source confirms the stronger one; add scope to true statements that could be read as bigger; and treat whatever a link leads to as part of the document.**

## Details

- When sources disagree, write the weaker one. Hypothetical example: if the team wiki says a feature is "generally available" but the deployment log says "beta", write "beta" until you have read the release announcement itself. One strong word that turns out false costs the whole document its credibility.
- "No record" does not mean "no". Answers from another agent or tool carry a recording date. Hypothetical example: "none found" from a tool whose sync stopped last month says nothing about what happened since. Note each source's last update next to what it says.
- Scope true statements. Hypothetical examples: say whether "10,000 users" means cumulative sign-ups or monthly active users, and at what input size and against which baseline something is "2x faster". Without scope, readers take the largest reading, and when they later learn the smaller one they remember it as exaggeration.
- Readers take technical terms literally. Hypothetical examples: without a statistical test, give the effect size and numbers instead of "significant"; without a latency measurement, give the measured figure instead of "real-time"; showing a prototype to three colleagues without a protocol is "informal feedback", not a "user study".
- When the text and an attachment disagree, readers believe the attachment. Hypothetical example: the text says "supported since v2" while the attached changelog shows it landed in v3 — after that one line, every other sentence gets rechecked.
- A link pulls its destination into the document. Hypothetical examples: a portfolio site linked in a header still carries an old bio that contradicts the text, or one profile link opens every repository the document never mentions. Fix the destination first, or drop the link until then — readers also search by name.
- Verify removals in the final files. Search the final output (PDF and the like), not the editable source, to confirm that names, links and terms meant to be left out are gone, and check document-wide rules such as consistent American or British spelling the same way.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Write Your Share of Agent-Assisted Work From a Provenance-Labeled Record Ledger]], [[Verify Version Drift Between Planning Docs and Final Deliverables]], [[JS-Rendered Sites Are a Blind Spot for Static Fetch Verification]]
