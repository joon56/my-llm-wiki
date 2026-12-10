---
title: Keep Re-Runnable Scripts Out of Session Temp Folders
tags:
  - dev/workflow
  - tool/claude-code
status: distilled
publish: true
lang: en
translation: 10-Concepts/다시-돌릴-스크립트는-세션-임시-폴더에-두지-않는다
created: 2026-12-11
sources: []
---

## Summary

An agent session's temp folder belongs to that session alone: the next session gets a different path, and a reboot or routine cleanup can empty it. **Any test, generator, build script, or virtual environment you will run again — next round, next round of feedback, next session — should move into the project (or a permanent folder outside the submission) as soon as you know it, with how to rebuild it written in the README and in memory.**

## Details

- The same loss recurred across tasks: the first round's verification scripts for a course assignment ([[Distill First-Round Trial and Error Into a Playbook for Repeated Work]]), the seed-migration test of a periodic refresh, and a notebook assignment's generator sources and virtual environment all sat in a session temp folder that was wiped or damaged. The lost scripts were rewritten from scratch in the next round. Only one task moved its scripts out in time.
- Case 1 — periodic refresh: the migration test that has to run on every seed version bump (author fields updated, user edits preserved) was created in a session temp folder. By the next round that folder was gone and the test had to be written again — the tests you run every round are the first ones you lose.
- Case 2 — a virtual environment: returning to the work a few days later, a temp-folder cleanup had removed only the venv's python.exe while site-packages remained, so a folder that still exists can be hollow inside. Tool paths were measured first, the venv was recreated with the same Python version, and imports were confirmed ([[Remembered Environment State Is a Hypothesis - Measure Before Acting]]).
- Case 3 — a generator kept outside by submission rules: no .py files were allowed in the project, so the notebook's cell sources sat in a temp working folder and a build script assembled the notebook. The only source of truth lived somewhere that could be wiped. Keep generators in a permanent location outside the submission folder, such as a sibling folder the submission zip never includes ([[Notebooks Are Artifacts - the Source Is a Generator Script]]).
- The case that was spared — a report build: the scripts that build a report deck and its PDF were moved from the temp folder into a preserved project folder before any feedback arrived. Temp paths hard-coded in the scripts were rewritten for the new location, and how to rebuild went into the README and memory. Through two rounds of feedback that followed, the deck and PDF were rebuilt right away each time.
- The test is "will this ever run again?" — next round, next feedback, next session. If yes, move it the moment you create it, or at the latest the second time you run it. The temp folder is for one-off checks and disposable output only.
- What to do when moving: replace absolute temp-folder paths inside the scripts with project-relative ones, move the input sets and expected-value files along with them, and put the one-line run command in the README. For a virtual environment, record the Python version and package list so it can be recreated rather than moved.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Distill First-Round Trial and Error Into a Playbook for Repeated Work]], [[Notebooks Are Artifacts - the Source Is a Generator Script]], [[Remembered Environment State Is a Hypothesis - Measure Before Acting]]
