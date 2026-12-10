---
title: Prove Non-Regression Between Versions With Fingerprints of the Previous Data Subset
tags:
  - dev/testing
  - dev/data
status: distilled
publish: true
lang: en
translation: 10-Concepts/버전을-올릴-때는-이전-데이터-부분집합의-지문으로-비회귀를-증명한다
created: 2026-12-11
sources: []
---

## Summary

When upgrading a synthetic-data and rule-engine project version by version, prove non-regression by checking that **the hash of the previous version's data subset is unchanged**. That requires deterministic generation, appending new data after the existing generation, and claiming only what the fingerprint actually covers.

## Details

- Setting: a medical-data rule-engine notebook was upgraded version by version in the order plan doc, new notebook, verification. Each version added rules and scenarios, but the patients, studies, lab values, orders and alerts produced by earlier versions had to stay the same.
- Determinism first: fix the seed and the "current time" as constants (never the real `now()`), and derive IDs from a hash of key fields (first 16 characters of `sha1(study_uid#rule_code)`). Threshold comparisons were moved to integer units with rounding pinned by `Decimal(str(x))` plus ROUND_HALF_UP - float subtraction (1.2−0.9 = 0.2999…) misses boundary values.
- A library trap: pydicom's `generate_uid(entropy_srcs=[...])` is deterministic only with the default prefix. Passing `prefix=None` ignores the entropy and returns a random UUID-based UID.
- Three layers of fingerprint: two runs from scratch give the same fingerprint, two runtime environments give the same fingerprint, and the next version reproduces the hashes of the previous version's subset (5 kinds: patients, studies, creatinine lab values, orders, alert keys). For a version that changes no rules, the plan doc stated up front that the full fingerprint must match the previous version.
- Append, don't interleave: new scenario stages run after the existing generation finishes, and new patients get a new ID range. That leaves the random stream behind the old data untouched and lets the old subset be defined as "ID up to a cutoff".
- Refactors get a byte comparison: after merging the resource builders into shared functions, the output files had to be byte-identical except for one version string.
- Claim only what the fingerprint covers: a report said the previous alerts were preserved down to their values and had to be corrected. The fingerprint covered only the alert keys (ID, patient, study, rule, grade, detection time), while the evidence text had gained a new decision trace. List the hashed fields in the report.

## Sources

- Distilled from private Claude Code session logs (not published).
- Related: [[Coverage Proves Execution, Mutation Proves Checking]], [[Freeze the Analysis With a Tag, Then Compute Results Once]], [[Simulate Dependency Outages for Deliverables That Must Run on Another Machine]]
