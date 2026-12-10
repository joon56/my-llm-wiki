---
title: Log and Revert Every Trace a Demo Leaves in a Shared Live Environment
tags:
  - llm/agents
  - dev/workflow
status: distilled
publish: true
lang: en
translation: 10-Concepts/공유-실환경에서-시연한-흔적은-원장에-적고-되돌린다
created: 2026-12-11
sources: []
---

## Summary

When an agent records a demo on a live service and real devices shared with teammates, **traces are left outside the data too**. Keep a ledger of what was created, what was changed, how long it existed and what cannot be undone; revert, then report with the ledger itself.

## Details

- Setting: a 71-second demo video of a mobile team project, recorded by driving the real app on an emulator connected to the backend the teammates actually use.
- Data traces: a temporary task was created in a shared project and later deleted, but it existed for about 25 minutes, so teammates may have seen it. A project's display mode was changed and reverted, messages sent to a test room were deleted, and the profile photo, alarm and timer were used on-device only and removed. Availability slots were painted but never saved.
- Traces outside the data: Korean text was entered by pasting from the PC clipboard, which wiped what the user had copied (unrecoverable). The emulator clock was moved to one minute before an alarm so it would ring at its real scheduled time, then restored, and a browser first-run screen opened once during a link test. None of this shows up in the database or a git diff.
- Disclose manipulations inside the artifact: the scene shot with the moved clock says so in the video caption, so viewers do not mistake it for real-time behavior.
- Check before touching: before capturing the login screen, only the profile tab was opened to confirm the signed-in account was the demo account, and no password was printed. A card with a create button was captured without being tapped.
- Report format: "what was created or changed / how long it existed / who might have seen it / what was reverted / what cannot be reverted". A one-line "everything restored" erases the exposure window and the unrecoverable items.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Generate Change Reports From the Diff, Not From Memory]], [[Ask Only at Hard-to-Reverse Forks and Proceed on Disclosed Assumptions]]
