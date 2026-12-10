---
title: For Bulk Screenshots, Launch the Browser Once and Capture Over CDP
tags:
  - dev/tooling
  - dev/frontend
status: distilled
publish: true
lang: en
translation: 10-Concepts/대량-화면-캡처는-브라우저를-한-번만-띄우고-CDP로-찍는다
created: 2026-12-11
sources: []
---

## Summary

Launching a fresh headless Chrome process per page to capture dozens or hundreds of HTML pages is slow and eventually hangs — **launch the browser once, repeat navigate, wait and capture over the DevTools Protocol (CDP), and put a timeout on every step.**

## Details

- Failure: to export 109 HTML slides as PNGs, each page ran as a new process: `chrome --headless=new --screenshot=… --virtual-time-budget=6000`. The browser hung on page 3, and the run failed after using up the 180-second subprocess timeout. Per-page timeouts and retries did not help — relaunching the browser for every page was slow and hung again.
- Fix: launch Chrome once with `--remote-debugging-port=0`, read the port from the `DevToolsActivePort` file it writes into the profile folder, and attach over CDP. For each page, pin the viewport with `Emulation.setDeviceMetricsOverride`, then loop `Page.navigate` → wait for load (60-second cap) → `Page.captureScreenshot`. All 109 pages were captured in one background run.
- Why it is better: process start-up and profile initialization happen once, and each step gets its own timeout, so a hang immediately tells you which page and which step (loading, say) stalled. A one-shot `--screenshot` run gives no reason when it hangs.
- The same loop makes video: capture a page that draws the screen for time t frame by frame with `Page.captureScreenshot`, then join the frames with ffmpeg (libx264, 30 fps). Unlike live screen recording, the result is deterministic and independent of machine speed.
- Resolution is a parameter: the high-resolution images for the PPTX were re-captured at 3x by raising only the scale factor in the same script.
- Reviewing the output: instead of opening 109 images one by one, a contact sheet (thumbnails in a grid) was used to scan layouts, and only the formula-heavy derivation pages were opened at full size. Together they turned up two fixes: empty space at the bottom of the table-of-contents page and an awkward line break on a derivation page.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Visually Review Generated Charts by Reading the Image]], [[Numbers and Examples in a Concept Demo Follow Evidence Rules]], [[A Check With No Output Is Not a Pass - Prove the Checker With a Planted Error]]
