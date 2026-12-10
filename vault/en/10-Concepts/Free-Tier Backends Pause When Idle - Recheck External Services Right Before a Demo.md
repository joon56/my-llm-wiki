---
title: Free-Tier Backends Pause When Idle - Recheck External Services Right Before a Demo
tags:
  - infra/cloud
  - dev/debugging
status: distilled
publish: true
lang: en
translation: 10-Concepts/무료-백엔드는-쉬면-멈춘다-—-시연·제출-직전에-외부-서비스를-다시-확인한다
created: 2026-12-11
sources: []
---

## Summary

Even with unchanged code and passing tests, **a free-plan backend pauses itself after a period of disuse**. Check external service state separately from the code right before a demo or submission, and time the restore to when the pause would come back.

## Details

- Discovery: while recording a demo video of a mobile team project on the real app, every photo and file upload failed. A DNS lookup of the Supabase project used for file storage returned "host not found" from the PC as well - not an app bug, but a free project auto-paused after 7 days without use (the user confirmed).
- The symptom looks like an ordinary error: the app only showed a generic "upload failed" message, and all 128 unit tests still passed - the live backend's state was outside their scope. A hostname that did not resolve at all was the signature of the pause.
- Only the account owner can restore it: Restore from the dashboard; if the project is missing from the list, it was deleted and must be recreated. On a team, who owns the account decides whether it can be restored at all.
- Time the restore: a restored project pauses again after another 7 idle days. So the handoff named a window - restore a day or two before the demo or submission, not the moment the problem was found - and the troubleshooting table in the setup guide for graders says the same.
- Verify planned fixes too: the user had decided to restore it, but a fresh DNS lookup at the final handoff showed it was still paused. "We decided to restore it" is not a state.
- Design the demo around the dependency: until the restore, the photo scene used a device-only feature (a profile photo) that needs no server, and the talk avoided claiming that attachments work now.
- Same family: Google sign-in only works on machines whose debug signature (SHA-1) is registered, so it fails on other PCs - the grader's guide routes to email sign-up instead. List the external service state that lives outside the repo (plan pauses, registered signatures, console settings) and check each item before every demo.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[A Successful Push Does Not Prove Auth and Deployment Are Fine]], [[Remembered Environment State Is a Hypothesis - Measure Before Acting]], [[Simulate Dependency Outages for Deliverables That Must Run on Another Machine]]
