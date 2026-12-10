---
title: Borrowed Public Data Is an Application Example, Not Validation
tags:
  - research/measurement
  - ml/data
status: distilled
publish: true
lang: en
translation: 10-Concepts/빌려-온-공개-데이터는-검증이-아니라-적용-예시다
created: 2026-12-11
sources: []
---

## Summary

A public dataset that someone else collected with different equipment cannot validate your method's accuracy — **claim no more than an application example ("the computation also runs on other input"), and never infer experimental conditions the dataset's documentation does not state from its outcome values.**

## Details

- Context: for an app-concept demo at the end of a talk on a sensor walking experiment, someone proposed "validating" it with public patient gait data (PhysioNet's Parkinson's gait database). That database holds insole force-sensor recordings, while our method counts steps from a waist-worn phone's accelerometer. With different equipment, the data cannot check our step detection.
- Split the claim into front end and back end: the app's computation runs on "step times + music BPM". Only the front end that extracts step times differs by device (acceleration vs force). So public data can show "the same screen runs on another device's recordings" (the input contract), and no condition that the values must resemble ours is attached — patients and healthy adults are allowed to differ.
- Open the documentation first: the database page, its format file and the paper abstract showed that patients with repeated walks in the metronome group (14 by the file list) had trial numbers only. Which trial was the metronome trial, and at what BPM, was stated nowhere. The paper body was paywalled, so only the abstract was read (metronome at 100% and 110% of usual cadence; trial order not given).
- Inferring conditions from results is circular: if you label the files where cadence rose as "metronome trials", the "cadence change by tempo" you compute next merely hands your assumption back to you. Unlike guessing column meanings from statistics, the condition whose effect you want to measure (the independent variable) must never be inferred from the outcome (the dependent variable).
- Use only the zero-assumption range: the recommended option computed cadence only from trial 1, documented as "usual walking", then applied the abstract's rule (100%, 110%) to put target tempos on screen. Showing responses to metronome trials would need the trial order from the paper body, and even then "file number = walking order" stays labeled as an assumption.
- Label and decide in advance: the screen says "application example on public records" and never "validation". What to show goes into the decision log before anyone looks at the values.
- Outcome: the user dropped the validation idea and switched to a concept demo built only from our own measurements. One documentation check was enough to cut 40 seconds of talk that could not have answered "how did you validate it with that data?".

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[A Validation Reference Must Come From a Source Independent of What It Checks]], [[Reverse-Engineer Undocumented Datasets With Statistics]], [[Numbers and Examples in a Concept Demo Follow Evidence Rules]]
