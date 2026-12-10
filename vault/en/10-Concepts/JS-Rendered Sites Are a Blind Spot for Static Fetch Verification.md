---
title: JS-Rendered Sites Are a Blind Spot for Static Fetch Verification
tags:
  - tool/web
  - dev/debugging
status: distilled
publish: true
lang: en
translation: 10-Concepts/JS-렌더링-사이트는-정적-fetch-검증의-사각지대다
created: 2026-08-14
sources: []
---

## Summary

Verifying an official site with a static fetch (grab HTML, extract text) **cannot distinguish "no information" from "information present but unreadable" on JS-rendered sites** — concluding "schedule not announced" from an empty result is how you get it wrong.

## Details

- Real case: an official contest site fetched on two separate days returned only a title line, so it was recorded as "no schedule posted." In reality the application window, prelims, finals, and even an extension notice were all there — as strings **inside the JS bundle**.
- When a static fetch comes back thin, run this checklist:
  1. Record it as "**could not read**," not "not announced" (unverified ≠ unannounced).
  2. **Fetch the JS bundle directly** — SPA notice strings and countdown targets (ISO dates like `2026-08-18T18:00:00+09:00`) are often hardcoded in the bundle.
  3. Look for secondary sources that repost the same announcement — university notice boards, job/contest boards, and press releases frequently carry the official text verbatim.
  4. Guess at API endpoints — ticketing/registration systems often expose closing info via a separate REST API (fields like `orderable_ends_at`).
- The same trap applies to automated link checkers: HTTP 200 with an empty body is both "site alive" and "site unreadable." URLError/403 from a urllib-grade checker is usually bot-blocking, not a dead link — re-check with a browser-grade fetch before declaring links dead.
- The real cost of reading absence as "not announced": when web search could not find one contest's call, it was logged as "ten days later than usual — anomaly" and the tracker's tentative deadline was pushed back. In fact the official SPA's application-period API had been returning an empty 200 (meaning applications were open) all through September, and that kept being misread as "not announced" until the submission window was missed. When an absence looks later than usual, suspect your means of observation before assuming the event slipped, and confirm what an API's empty response actually means.
- Judge status from the platform's raw signals rather than on-screen wording: a Google Form redirects to a closedform page once closed, a recruiting platform's posting data carries a due-date field (`dueDate`), and a contest page switched to private returns 403 — told apart from bot-blocking 403s by a browser-grade recheck (in one round, the only truly dead page among the new warnings was an event that had ended; the rest loaded fine with a browser user agent). Signals that proved reliable were saved to memory for the next round.
- A 200 is not proof of the same content either: an old official domain had passed to a spam site, an event page's URL had been reused for a different event, and a saved link pointed to a different contest. A link check that looks only at status codes passed all three; a verification agent that read the content caught them — so link checks should also confirm that the title and dates still match.

## Sources

- Related: [[Passed Deadlines Get Extended - Schedule Facts Need Re-Verification]], [[Split Web Research Into Verifier and Discovery Agents]], [[Offline HTML Copies May Lack Required Meta Tags]]
