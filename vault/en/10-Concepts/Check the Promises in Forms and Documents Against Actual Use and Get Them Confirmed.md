---
title: Check the Promises in Forms and Documents Against Actual Use and Get Them Confirmed
tags:
  - work/communication
  - dev/docs
  - llm/agents
status: distilled
publish: true
lang: en
translation: 10-Concepts/폼과-문서의-약속-문구는-실제-용도와-대조해-확인받는다
created: 2026-12-11
sources: []
---

## Summary

The purpose of collection, a retention period, a non-use promise such as "not used for X", ethics-review and conflict-of-interest statements — these are promises a document makes on its author's behalf. **Flag every promise an agent drafts, check it against the recorded actual use, and send out only what the decision-maker understood and confirmed.**

## Details

- Find the promise sentences first: purpose of collection, retention period, handling of deletion and correction requests, non-use promises ("responses will not be used for X"), visibility, ethics review, conflicts of interest. All of them bind whoever issues the document, and the people who must keep them are usually not the people who drafted them.
- Flag invented values: if an agent filling in a template picked a retention period or a promise such as "edited or deleted on request" by itself, it lists "chosen by me — confirm you can keep this" separately in the confirmation list. A promise its keepers do not know about will not be kept, however clearly it is printed.
- Check the records for contradictions: a form may promise "responses will not be used for X" while an older planning document covering the same data lists X as a use. If that plan is still alive, the form's promise is false. For every promise sentence, find the supporting records (planning documents, decision logs, how things actually run) and compare.
- Let the decision-maker choose what changes: if the use is real, change the wording and say so openly; if it was abandoned, record that in the old document and keep the wording. The agent does not pick a side; it reports a wording draft and a separate "decisions needed" section.
- Publishing is endorsing: posting self-reported information (career history, awards and the like) as-is on an organization's official channel reads as if the organization vouches for it. Post only items verifiable by a link, or label them "self-reported".
- Template declarations work the same way: draft the back matter of a journal-style document (funding, ethics review, conflicts of interest, data availability), but put it on a "please confirm these are true" list. When the confirmer asked what "conflict of interest" meant, it was explained as "a customary statement disclosing any relationship through which the authors gain money or benefits from the results (sponsors, patents, products they sell)", and the text itself was rewritten in plain words — a declaration the confirmer does not understand has not been confirmed.
- Order of work: find the promise sentences → check them against the records → raise contradictions and open points as decisions → keep only what the decision-maker understood in plain words and confirmed.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Make the LLM Flag Every Sentence Written Beyond the Source Material]], [[Example and Optional Items in a Spec Are Not Requirements]], [[The Response Unit of a Form Decides the Sheet Shape and Post-Processing]]
