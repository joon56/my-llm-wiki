---
title: Parallel Forks Copy the Parent Context and Model but Share One Quota
tags:
  - llm/agents
  - tool/claude-code
  - dev/workflow
status: distilled
publish: true
lang: en
translation: 10-Concepts/병렬-fork는-부모의-문맥과-모델을-복제하고-한도는-공유한다
created: 2026-12-11
sources: []
---

## Summary

A fork starts with the parent session's entire context and its model, so **running forks in parallel multiplies a large-context cost by the number of forks, and because they all draw on the same account quota, they die together the moment it runs out.** For bulk production, use fresh agents with short briefs (on a cheaper model) or a single thread, and size the cost by measuring one unit instead of estimating.

## Details

- Case: the 13 steps of a long single-file HTML study page were built in parallel, one fork per step. When the user asked why about 60% of the top-tier model quota had gone in a single day, a recount from local logs showed that parallel forks accounted for 74% of that day's API-equivalent cost.
- Why the cost multiplies: a fork copies a context that already holds every document and page image the parent has read, and resends it on every tool call (84-131 calls and 37-50 minutes per fork). The same page images were opened separately by 13 forks and by the parent, and every fork carried a 40 KB brief. A fresh agent with a short brief starts nearly empty, and you can choose its model.
- The model is pinned: forks run on the parent's model. Switching the parent session to a cheaper model with `/model` mid-run did not affect forks already running; they stayed on the original model.
- A shared quota synchronizes failure: about an hour in, 7 forks died almost simultaneously with HTTP 429 and an 8th right after (8 of 13). Parallelism does not spread the risk; it concentrates it at one moment. Most of the dead forks' fragments were on disk, but the final stage - a read-through from the learner's point of view - never ran.
- Do not trust back-of-the-envelope math: an estimate of "150K context x 100 calls x 13 = about 200M tokens" and the harness-reported per-fork figure (123K-331K) differed by 45-120x, and it was unclear which one counts toward the limit. The share of a subscription quota cannot be computed from local logs (limits are not published, and usage from other devices or the web is missing) - read `/usage` before and after one step and multiply by the number of steps.
- The alternative worked: the next set of material was built in one thread with no forks, reusing the existing build-and-check pipeline and downloading sources only once. Top-tier output dropped to 0.83M tokens from 5.91M on the fork day (different amounts of content, so not a strict comparison). Re-checking the 8 dead steps in one thread on a mid-tier model cost about 1/15 of the fork work.
- Decisions that change the cost structure belong to the user: the 13 forks were treated as an implementation detail and reported afterwards. Even after the cost question, the answer defaulted to "I will continue unless you say otherwise", and the quota ran out in the meantime. From then on, each new batch started only after stating an expected cost (1.0-1.3M output tokens, scaled from the previous measurement by page count) and asking.
- Rules: use forks only for short jobs that truly need the parent context. If you need parallelism, run one or two narrowly scoped workers and re-verify their output in the parent - a later round that handed one small set of material to a single fork finished without trouble.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Split Parallel Subagents by File Ownership and Keep Builds in the Main Session]], [[Parallel-Written Sections Pass Alone Yet Contradict Each Other - Collect Cross-Boundary Claims]], [[GPU-Hours Set Cloud GPU Cost - Let the Prepaid Balance Stop Unattended Runs]]
