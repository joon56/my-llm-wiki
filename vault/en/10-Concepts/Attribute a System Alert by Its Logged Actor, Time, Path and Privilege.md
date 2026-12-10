---
title: Attribute a System Alert by Its Logged Actor, Time, Path and Privilege
tags:
  - dev/debugging
  - tool/windows
  - dev/security
status: distilled
publish: true
lang: en
translation: 10-Concepts/작업-탓인지-묻는-시스템-경고는-로그의-주체·시각·경로·권한으로-가린다
created: 2026-12-11
sources: []
---

## Summary

During a long build-and-test run, an antivirus alert and a forced reboot led the user to ask whether the work had caused it. **Don't answer from the default antivirus's empty log. Find the process that actually acted, read its detection records, and match each event's time, path and required privilege against the work's footprint. Report detections that came from the work even if they were not the cause, and confirm the deliverables by hash.**

## Details

- The trap: Windows Defender's detection history was empty. But Defender was turned off; the antivirus actually running was a third-party product (Kaspersky). An empty log from the default tool can mean "looked in the wrong place", not "nothing detected".
- Start with the actor: the Windows system log showed which process initiated the reboot (`avp.exe`), and that product's report file and detection database gave the verdict names, target paths and times.
- Split the events and attribute each one. There were two detections. The one behind the reboot, around 23:00, was a heuristic verdict that another program's HKLM autorun entry pointed to a file that had already been deleted. Writing under HKLM requires admin rights, the work ran without them, and that program's files were dated more than a year earlier.
- Don't hide the detection that was yours. One detection around 19:00 did come from the work: a shape-only heuristic (`VHO:` prefix) flagged a test executable that mutation testing had built under `%TEMP%`. Rather than stopping at "the reboot was not caused by the work", the answer listed it separately with the reasons for calling it a false positive: built directly from our sources with `cl`, a shape-based verdict, and one hit across hundreds of builds.
- Answer integrity with hashes: the submission zip and PDF hashed the same as before the reboot, the 8 source files matched their freeze hashes, nothing was quarantined, and the zip contained no executables. The 14 input sets were then rerun through the path the user would use (the default debug build) to confirm the antivirus stayed quiet.
- Expect it next time: mutation testing that builds hundreds of unsigned executables in a temp folder can trigger heuristic detections. Ask the user whether to delete the temp build folder, and never ship executables in the deliverable.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Generate Change Reports From the Diff, Not From Memory]], [[Remembered Environment State Is a Hypothesis - Measure Before Acting]], [[Coverage Proves Execution, Mutation Proves Checking]]
