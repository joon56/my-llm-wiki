---
title: Check Generated Quotes Against the PDF Text Layer, Then Eyeball Only the Misses
tags:
  - llm/pipeline
  - dev/testing
status: distilled
publish: true
lang: en
translation: 10-Concepts/생성-자료의-인용은-PDF-글자층으로-자동-대조하고-MISS만-쪽-이미지로-본다
created: 2026-12-11
sources: []
---

## Summary

For study material an LLM builds from lecture PDFs, **match every quote by machine against the text layer of the page it cites so most pass automatically, and open the page image only for the misses.** A MISS is not a verdict but something to classify: text inside a figure, a wrong source tag, or a gap in the checker.

## Details

- Source-tag rules: a lecture-page tag only after actually opening that page image, a standard or primary-source tag only after finding the sentence in a downloaded copy, and general knowledge and tutor commentary marked separately. Time-sensitive facts (current recommendations or bans) were checked against the original source on the web, with a source list.
- Automated matching: a script looked up the PDF text layer of the page named in each quote's tag and compared the strings; English quotes were matched separately against downloaded standards and RFC texts. Per step, results looked like "40 ok, 1 MISS" or "33 ok, 6 MISS".
- Most misses are text inside images: algorithm boxes, figure labels and formula boxes have no text layer. The 6 misses were 4 algorithm-box phrases, all confirmed on zoomed page images.
- A MISS sometimes catches a real error: one exposed an English sentence from a standards document that had been tagged with a lecture page. Conversely, when a quote and its page tag sat in different table cells, the checker skipped the quote (only 14 ok), so the checker was fixed - compare the pass count with the number of quotes, too.
- Keep confirmed misses as a baseline: with the 22 image-only quotes already confirmed by eye kept as the previous result, the re-check after editing sentences ended with "22, same as the previous list", and only new entries needed opening.
- Prove image-only big numbers with arithmetic: numbers hundreds of digits long were transcribed by grouping glyph shapes, then the relations among them (products, inverses and powers matching the values printed on the page) were checked in code and compared by eye. This surfaced an erratum: the digit count stated on the slide did not match the actual number.
- Check what the source looks like on the image as well: the page had described "handwritten red memos", but the page image showed printed text, so it was corrected - the text layer carries no color or handwriting information.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Let the LLM Pick Evidence IDs and Let Code Fill Quotes and Numbers]], [[Never Trust PDF Table Extraction Without Cross-Checking the Prose]], [[Make the LLM Flag Every Sentence Written Beyond the Source Material]]
