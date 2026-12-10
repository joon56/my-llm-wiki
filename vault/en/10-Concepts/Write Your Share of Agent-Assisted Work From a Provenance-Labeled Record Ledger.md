---
title: Write Your Share of Agent-Assisted Work From a Provenance-Labeled Record Ledger
tags:
  - llm/agents
  - research/writing
status: distilled
publish: true
lang: en
translation: 10-Concepts/에이전트와-한-일의-내-몫은-출처-라벨을-단-기록-원장으로-쓴다
created: 2026-12-11
sources: []
---

## Summary

When a report, portfolio or team document describes work you did through a coding agent, set your share from **a ledger pulled from the session records (date, your verbatim message, what changed, provenance label) rather than from memory or polished prose, and match each verb's strength to that label** — one sentence that contradicts a published AI-use statement makes the whole document read as inflated.

## Details

- Ledger format: request it from the agent session that holds the work history, using a paste-ready questionnaire. One row per item: `[date | my verbatim message | what changed as a result | provenance label]`, where the label is one of "my proposal" / "prompted by my question or objection" / "agent proposal I approved" / "agent alone".
- Write the rules into the questionnaire: "answer only from session records, the repo and work logs; write 'no record' when absent; do not inflate; list separately the sources you could not check (sessions on another machine, external service pages)". That last line is what tells a blank row apart: "did not happen" versus "could not see".
- Split the questions by who can answer them: dates, quotes and outcomes live in the records, so ask the agent session; motives and the reasoning at the time are not recorded, so ask the person. The person then answers only their own part.
- A ledger separates "asked" from "changed". Hypothetical example: if a complaint that the login error message was confusing led to new error handling, it can be written as "prompted by my objection"; if a question about whether caching would help was measured and nothing changed, it gets its own "conclusion unchanged" mark.
- Match the verb to the label. "My proposal" supports "designed" or "proposed"; "approved" supports "reviewed and adopted the agent's proposal"; "prompted" supports "pointed out X, which led to Y"; "agent alone" is not your contribution. Hypothetical example: if you adopted a caching layer the agent proposed, the sentence is "reviewed and adopted the agent's caching-layer proposal", not "designed the caching layer".
- Inflation enters when the ledger is polished into prose. Hand the polished sentences, together with the raw ledger, to a separate reviewer agent and have it flag every verb stronger than its label. Hypothetical example: a ledger row "asked for a load test before deployment" turning into "established the performance-verification process".
- Filter the list of outputs the same way: a document or code the agent drafted counts as yours only if the ledger shows your edits, and a tool that left no trace in the final result comes out of the usage statement.
- Readers can cross-check: a report's AI-use statement and the agent instruction files in a public repo (CLAUDE.md, AGENTS.md) are one link away. Align the contribution text with that statement sentence by sentence.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Make Each Claim Only as Strong as the Sources a Reader Can Check]], [[Make the LLM Flag Every Sentence Written Beyond the Source Material]], [[Generate Change Reports From the Diff, Not From Memory]]
