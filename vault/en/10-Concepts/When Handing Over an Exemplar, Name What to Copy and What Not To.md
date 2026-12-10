---
title: When Handing Over an Exemplar, Name What to Copy and What Not To
tags:
  - llm/prompting
  - llm/agents
  - dev/workflow
status: distilled
publish: true
lang: en
translation: 10-Concepts/본보기를-줄-때는-베낄-것과-베끼지-말-것을-나눠-적는다
created: 2026-12-11
sources: []
---

## Summary

An exemplar (a previous deliverable) and the examples inside instruction files get updated later than the user's newest rules: the last submission still held 33 lines of a comment style banned since, and an example in the instructions was the banned format itself. **When you hand over an exemplar, list which dimensions to copy and which not to, with reasons; bring the examples in the instructions up to the current rules; and check banned patterns with a command.**

## Details

- How it surfaced: before writing the start prompt for the next round of a recurring course assignment, the user asked to confirm that recently tightened rules had all made it into the instructions. A per-rule "before | now" table found five mismatches: no ban on separator lines - in fact an example that allowed `/* ===== 3. ... ===== */`; a symbol rule that only covered characters not on the keyboard; old directives conflicting with the output-language rule ("don't produce Korean console output", English verdict strings); an instruction to put now-banned items in the report (measurement environment, per-build-configuration sizes, hashes); and "write the date" surviving in two places.
- The exemplar lags the same way. The previous round's submission, designated as the reference for folder layout, tools and length, still contained 33 separator comment lines and parenthetical-gloss comments (left alone because the deadline had passed).
- Split it explicitly. The start prompt said that folder layout, dev tools, project files and report length follow the exemplar, but that its sources still contain separator comments and parenthetical glosses, so its comment style must not be copied - dimensions and reasons together.
- Bring examples in line with the rules. The comment example in the instructions was changed to the new format (`/* TC-A01: input -> expected result, ... */`), and a command that catches separator lines was added to the playbook, along with "follow these from the first draft; don't fix everything in one pass at the end".
- Rules the agent added are up for audit too. When the user allowed `->` in comments, two rules the agent had put into the instructions without being asked (no `=` shorthand; state the basis as full sentences) were removed as well. Inside an instruction file, rules the user set and rules the agent inferred look the same, so check where each came from during the audit.
- Result: in the next round the style check (symbols, separators, parenthetical glosses, sentence endings) came back at zero, and the user's later requests about comments concerned content (why a function exists, what it does, what happens when it is called), not shape.
- The leftover problem resurfaced in another form: the instructions' top-priority phrase ("exactly as the source material") spread into compliance remarks throughout the deliverable - see [[Verify Backstage and Leave Only the Conclusion in the Deliverable]].

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Distill First-Round Trial and Error Into a Playbook for Repeated Work]], [[Example and Optional Items in a Spec Are Not Requirements]], [[Always-Loaded Instruction Files Can Conflict]]
