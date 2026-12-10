---
title: Timing Between On-Screen Markers Is Off by Parallax - Put Markers on the Line of Motion
tags:
  - research/measurement
  - product/sensing
status: distilled
publish: true
lang: en
translation: 10-Concepts/화면-속-표지로-잰-구간-시간은-시차만큼-어긋난다-—-표지는-움직이는-줄-위에-둔다
created: 2026-12-11
sources: []
---

## Summary

When a side camera or a bystander times someone passing between two markers, **a difference in depth between the line of motion and the line of markers makes the apparent segment a different length from the real one** — the error is roughly gap ÷ camera distance, and any metric built on speed squared is off by twice that. Put the markers on the line of motion; if you cannot, measure both distances on site.

## Details

- Setup: two water bottles stood 30 m apart on the outer edge of a track, and a side camera about 15 m away timed the moments the walker's torso lined up with each bottle. The walking line was 0.7–1.2 m closer to the camera than the bottle line.
- Size: if the walking line is d closer to the camera, the on-screen segment is (1 − d ÷ D) of the real one. With D = 15 m and d = 0.9 m that is 0.94 — the passage time comes out about 6% short, speed about 6% high, and the Froude number, which uses speed squared, about 13% high. Depending on where in the lane someone walked (0–1.22 m), speed could shift by up to about 8% and the squared metric by up to about 16%.
- How it surfaced: it explained why the hand-computed field cadence ran about 4% above the sensor. In one baseline trial the on-screen passage time matched the field stopwatch to within 0.1 s (the timer was watching from much the same spot), yet at the sensor's cadence the same number of steps took 1.3 s longer. Steps were counted over the real segment and time over the shrunken on-screen one, so numerator and denominator measured different stretches.
- A ratio counted in one window sidesteps parallax: count steps and time over the same on-screen segment and cadence carries no parallax — video cadence agreed with the sensor within 2% in 27 of 30 trials. Parallax only enters quantities that involve distance (speed, step length, squared metrics).
- When the plan cannot be followed, use a fixed correction plus a range. The plan was to measure the gap in every trial from video, but low contrast between shoes and track, and an outer lane line missing from most foot-camera shots, made that impossible. Every trial got d = 0.9 m (ratio 0.94), and verdicts were also computed for 0.6–1.2 m (0.92–0.96) — none changed. Independent support: step counts over the corrected, widened segment were within one step of the counts taken in the field.
- Design rule: put the markers on the line of motion (on a lane line). Failing that, move the camera farther away to shrink d ÷ D, and record on site the camera-to-marker distance and where people actually walked. Whoever holds the stopwatch suffers the same parallax, so the observer's position is a logged field too.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Check Field Data Per Trial Before Leaving the Site]], [[A Validation Reference Must Come From a Source Independent of What It Checks]], [[Judge an Error Against the Slack the Analysis Already Absorbs]]
