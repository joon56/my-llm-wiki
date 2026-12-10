---
title: Numbers and Examples in a Concept Demo Follow Evidence Rules
tags:
  - product/mvp
  - research/writing
status: distilled
publish: true
lang: en
translation: 10-Concepts/구상-데모에-넣는-숫자와-사례도-증거-규칙을-따른다
created: 2026-12-11
sources: []
---

## Summary

Even in a concept video of an app that does not work, the audience reads the numbers on screen as results — **take numbers only from frozen results, pick the showcased example by a rule and say so when it differs from the typical value, and keep the "concept" label on every frame.**

## Details

- Context: with one minute to spare in a talk, the team added a concept-demo video of a walking-tempo app. The request was "don't build much — just screens good enough for a demo video, with fixed values". Three conditions came first: under 40 seconds (30 s of video plus two spoken sentences), "concept" stated both on screen and aloud, and only real result values on screen (no invented patient values or the like).
- Read numbers from the frozen output, then recount: every number on the phone screen came from the frozen analysis results. The scene replaying a real walking record had its 281 steps recounted to confirm they matched the results table.
- Pick the showcased example by a rule: the replayed session was fixed by a rule ("the first music session that contains an in-range song"). Its value came out better than the average on the slides, so the caption says "one session" — an audience reads a demo example as the typical case.
- Separate the status of numbers and features: the extension cards show real measured values but say the features themselves are concepts, and the one value taken from outside literature (a tempo ratio for rehab) carries its source in the corner. The line "concept screen - not a working app" stays at the bottom of every frame, not just the opening scene.
- Render deterministically: instead of an app, a page draws the screen for a given time t; each frame is captured from the browser and ffmpeg assembles a silent 30 fps video with metadata stripped. Unlike live screen recording, the same input yields the same video, so re-rendering after fixing the text overlap and unit wrapping found in stills was cheap (33 s, 1920×1080).
- Inspect the encoded file: besides 10 stills, 11 scene-transition frames extracted from the encoded video were checked. The report also said the video had not been played end to end, so the user would watch it once.
- Turn the label into a rule: "never call the demo validation; keep the concept-screen label" went into project memory, and the later report and paper-style document followed the same rule.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Borrowed Public Data Is an Application Example, Not Validation]], [[For Bulk Screenshots, Launch the Browser Once and Capture Over CDP]], [[Freeze the Analysis With a Tag, Then Compute Results Once]]
