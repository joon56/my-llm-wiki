---
title: A Check With No Output Is Not a Pass - Prove the Checker With a Planted Error
tags:
  - dev/testing
  - dev/frontend
  - tool/windows
status: distilled
publish: true
lang: en
translation: 10-Concepts/출력이-없는-검사는-통과가-아니다-—-심어-둔-오류로-검사기부터-확인한다
created: 2026-12-11
sources: []
---

## Summary

Generated HTML pages were opened in a headless browser, nothing showed up on the console, and the status report said "no JS errors" — but in this Windows setup that path printed nothing at all. **Before trusting "zero errors", run a probe with a deliberately planted error to prove the checker can see one, and collect JS errors over the DevTools Protocol (CDP).**

## Details

- Setup: 12 offline static HTML pages for exam prep (inline SVG, vanilla JS for a slider and a calculator), written in parallel by the main session and fork subagents. Structural checks passed (tag balance via html.parser, SVG XML well-formedness, duplicate ids, table-of-contents anchors), and after opening the pages in headless Edge the interim report said "All valid, no console errors".
- The trap: in this environment (Windows), neither headless Edge's `--dump-dom` nor its console logging left anything in the calling shell. With no output, "no errors" and "could not see" were indistinguishable — the interim report was retracted as weak.
- Stopgap: check the post-script DOM for elements the scripts are supposed to create, as an indirect signal that the JS ran.
- Fix: launch Edge with `--remote-debugging-port` and attach to CDP using Node 24's built-in WebSocket — a small checker that collects exceptions per page, with no extra packages.
- Positive control: first run a probe page that throws on purpose and confirm the checker catches it; only then trust "0 exceptions" across all 12 pages. Separately confirm the slider and calculator actually work, and rerun the same check after later content edits.
- Screenshots: use `--headless=new --screenshot` with a separate `--user-data-dir`. When screenshots later broke, the cause was browser processes left over from earlier tests — leftovers from a checking tool contaminate the next check.
- State the verification scope in the report: structure and JS checks covered all 12 pages, visual inspection only 3-4 of them, and the user was asked to flag any broken diagram elsewhere.
- Just as mutation testing validates a test suite, a checker only counts as a check once it has been seen failing on a known-bad input.
- Data checks can also run while looking at nothing: a pre-push check for device names took its word list from blank cells of the participant table and was searching for zero words, so every earlier "0 hits" meant nothing had been searched. The words were re-read from the raw data's metadata, and the 158 tracked files, the full history, and the published copy were checked again. Fix: print how many terms were searched next to the hit count ("0 found among N names"), and fail outright when the list is empty.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Coverage Proves Execution, Mutation Proves Checking]], [[DOM Measurements Outrank Visual Overflow Judgments]], [[JS-Rendered Sites Are a Blind Spot for Static Fetch Verification]], [[For Bulk Screenshots, Launch the Browser Once and Capture Over CDP]]
