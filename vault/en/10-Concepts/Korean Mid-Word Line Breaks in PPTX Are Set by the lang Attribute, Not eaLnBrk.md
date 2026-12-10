---
title: Korean Mid-Word Line Breaks in PPTX Are Set by the lang Attribute, Not eaLnBrk
tags:
  - dev/docs
  - dev/debugging
status: distilled
publish: true
lang: en
translation: 10-Concepts/PPTX-한글-단어-중간-줄바꿈은-eaLnBrk가-아니라-lang-속성이-정한다
created: 2026-12-11
sources: []
---

## Summary

When Korean text in a generated PPTX breaks in the middle of a word, look at **the language tag on the text runs**, not the line-break attribute (`eaLnBrk`). Replacing the library's hard-coded `lang="en-US"` with `lang="ko-KR"` made PowerPoint wrap at word boundaries.

## Details

- Setting: a 145-slide Korean report deck generated with pptxgenjs 3.12. Single words in titles and section-cover descriptions were split across two lines.
- The first two hypotheses were wrong: (1) pptxgenjs 3.12 writes an `<a:pPr>` before every run, duplicating paragraph properties, but keeping only the first one in post-processing changed nothing; (2) adding `eaLnBrk="0"` to every `<a:pPr>` had no effect either.
- A variant experiment settled it: rendering the same paragraph with only the attributes changed gave word-boundary wrapping when the run had `lang="ko-KR"` and mid-word breaks with `lang="en-US"`. `eaLnBrk` and `latinLnBrk` did not change the result in this environment (PowerPoint 16).
- Fix: after saving, open the slide XML with JSZip and replace `lang="en-US"` with `lang="ko-KR" altLang="en-US"` everywhere. The same post-process swaps the `<a:ea typeface="Consolas">` that code-font runs carry for a Korean font - otherwise Korean text inside code falls back to an unintended font.
- Judge with the real renderer: export to PDF through PowerPoint COM, turn the pages into PNGs and 6-up contact sheets with PyMuPDF for visual review, and catch overflow numerically by comparing `TextFrame2.BoundHeight` with the box height.
- Freeze measured limits into build warnings: a 26pt title fit on one line at a measured width of 12.11in and wrapped at 12.14in. Font metrics (Malgun Gothic Hangul 1.0em, line height 1.331em, Consolas 0.55em) predict widths before rendering, and the build warns when a limit is exceeded.
- Generalization: document-generation libraries may hard-code an English language tag. When generating Korean documents, check the runs' `lang` value first.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Visually Review Generated Charts by Reading the Image]], [[DOM Measurements Outrank Visual Overflow Judgments]]
