---
title: Simulate Dependency Outages for Deliverables That Must Run on Another Machine
tags:
  - dev/testing
  - dev/workflow
status: distilled
publish: true
lang: en
translation: 10-Concepts/남의-환경에서-돌아야-하는-제출물은-외부-의존이-끊긴-실행을-모의한다
created: 2026-12-11
sources: []
---

## Summary

In a deliverable that scores zero if it does not run, **every external resource downloaded at runtime is a zero-point risk**. Make each dependency an optional step that is skipped when it fails, add a hash-pinned fallback path, and verify by actually simulating the cut-off runs.

## Details

- Conditions: a course project had to run from notebook files alone on a hosted notebook service (Colab), with zero points if it failed to run or its link was inaccessible. The notebook downloaded the official FHIR JSON Schema and public vendor sample files at runtime for validation.
- Run to the end even when cut off: downloads got timeouts and a circuit breaker, and a failed download marks only that check as SKIP. The 16 checks were wrapped in an isolating runner so one failure moves on to the next, and a static results report is written at the end. With downloads turned off, only 2 checks were skipped.
- Verify fallback paths by hash: the same 9 vendor files sat inside a PyPI distribution with identical hashes (the wheel was opened as a zip, not installed), and an Internet Archive snapshot of the schema matched the original's content hash. If the first path is blocked, the second is used only when its sha256 matches.
- Simulate the failures: separate runs with downloads off, a proxy that refuses connections, a proxy that never answers, and injected failures. The no-answer case is the nastiest - it shows up as a hang rather than an error, so it passes only if timeouts exist.
- Recreate the target environment: runs on both the latest stack (Python 3.13, plotly 7.2, pandas 3.1) and an older one close to the hosted defaults (Python 3.10, plotly 5.24, pandas 2.2) had to produce the same data fingerprint. Every cell was syntax-checked with Python 3.10 - f-strings that nest the same quote type are legal only from 3.12. The home-made cell runner skips `!` and `%` lines, so the final check also ran the notebook through a real Jupyter kernel.
- Turn heavy optional features off by default: the DICOM validator built from the standard's text took 23 minutes for its first download locally, so it became an opt-in flag.
- State the remaining gap: passing in two local environments is not a run on the hosted service, so the user was asked to do one "Run all" there. GPLv3 samples, whose redistribution is restricted, are fetched at run time and never bundled with the deliverable.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Verify Paste Portability With a Clean Project and Encoding Matrix]], [[Free-Tier Backends Pause When Idle - Recheck External Services Right Before a Demo]], [[Passing Synthetic-Input Tests Is Not Real-World Readiness]]
