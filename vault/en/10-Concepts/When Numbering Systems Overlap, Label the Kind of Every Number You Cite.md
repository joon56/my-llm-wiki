---
title: When Numbering Systems Overlap, Label the Kind of Every Number You Cite
tags:
  - work/communication
  - dev/docs
status: distilled
publish: true
lang: en
translation: 10-Concepts/번호-체계가-겹치는-문서는-인용할-때-번호-종류를-붙인다
created: 2026-12-11
sources: []
---

## Summary

In material where page numbers, section numbers, algorithm numbers and example numbers all look like "10.3", a bare number gets read in the wrong system. **Prefix every number you cite with its kind ("slide 10.24", "Algorithm 10.3", "Section 10.2.6"), and when a source carries several numbering systems, declare the pointing convention before work starts.**

## Details

- The case: in the kickoff report for a course assignment, the agent cited the source's algorithm numbers as a bare "10.3" and "10.4". The user read them as sections 10-3 and 10-4 of the same material, which cover other schemes outside the assignment's scope, and asked why those had been pulled in. A whole round-trip at the last checkpoint before implementation went to clearing this up, and the agent had to show with a number-mapping table that it had stayed in scope all along.
- First count how many numbering systems one source has. This one mixed slide page numbers in the lower-left corner (10.24 = PDF page 24), section numbers (10.2.6), algorithm numbers (Algorithm 10.2-10.4), example numbers and figure numbers, all in the same "chapter.number" shape.
- The fixed rule: every number in a report carries its kind. The rule and the assignment scope went into the progress notes, so both survived into the summary after context compaction.
- Having the user declare the convention up front also works. A separate exam-prep Q&A session opened by defining how things would be pointed to: "lecture 7 page 30" is the PDF page; the first number in "Example 10.5" is the textbook chapter, not the lecture-file number; "lecture 6 1-5" is a step or item number in a self-made study page. Source tags in answers were likewise fixed to a form carrying both file and page, such as "[lecture 6 p.7]".
- Documents for a third party get a conversion rule. A question list meant for someone else said: "page numbers in the questions are PDF pages; on the slides as shown on screen, in '8.11' the part after the dot is the same page and the part before it is the textbook chapter" - because the numbers the reader will see on screen differ from the ones in the document.
- Some numbers move. Code line numbers cited in a report change with every edit. Cite against frozen code, and for multi-line targets such as structs, fix what the number points to (for example, the first line of the definition). The 41 line references were checked against the frozen code by an independent review, and after the code changed, the figures and line numbers were brought back in line.
- The same trap is everywhere: Section 3.2 vs. Equation (3.2) vs. Table 3.2 in a paper; clause numbers vs. requirement IDs vs. page numbers in a standard. A bare number is unambiguous only to the person who wrote it.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Separate a Read-Only Question Session From the Working Session]], [[Verify Round-Trip Identity Before Extracting Text for Human Edits]]
