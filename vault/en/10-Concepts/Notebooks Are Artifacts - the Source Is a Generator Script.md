---
title: Notebooks Are Artifacts - the Source Is a Generator Script
tags:
  - tool/jupyter
  - dev/workflow
  - ml/training
status: distilled
publish: true
lang: en
translation: 10-Concepts/노트북은-산출물이고-소스는-생성기-스크립트다
created: 2026-08-04
sources: []
---

## Summary

Never hand-edit an .ipynb — treat a generator script as the single source of truth: `make_notebook.py` builds the notebook with nbformat, `jupyter nbconvert --execute` runs it, and nbformat parses the output cells to verify results, so notebook, code, and outputs can never drift apart.

## Details

- An ipynb is a blob of JSON, which makes direct editing risky (cell IDs, execution counts, output metadata) and easily produces a "lying notebook" whose outputs no longer match its code.
- The pipeline: `make_notebook.py` builds the notebook programmatically with nbformat → `jupyter nbconvert --to notebook --execute --inplace` runs it end to end → nbformat parses the output cells to check results (accuracy, loss curves, etc.).
- Every change request (e.g. adjusting the number of epochs) is handled by editing the script, then regenerating and re-executing. The notebook is never patched in place.
- This keeps all three — notebook file, source code, and execution outputs — pointing at the same version at all times; drift becomes structurally impossible.
- Because verification is automated too, "the results changed after running" is caught by the script before a human ever opens the notebook.
- When the adopted approach changes, sync the explanation document in the same unit of work — regenerating only the notebook while neglecting the doc just moves the drift into the documentation.
- Generated documents other than notebooks work the same way: for a single-file HTML study page, the per-step fragments and the build script were kept in the project, and before installing, the page rebuilt from the fragments was confirmed byte-identical to the installed copy. Fixes go only into the fragments, followed by a rebuild, and that rule went into CLAUDE.md as one line.
- Six wording fixes to a generated HTML summary were likewise made at the source (four in builders, two in a verification tool) and rebuilt. The report showed only the changed lines as a diff, and similar spots outside the request were listed rather than fixed.
- A home-made cell runner is only a stand-in: submission rules allowed no .py files in the project, so the cell sources lived in a separate folder and a build script assembled the notebook, saving it only when byte-identical to the verified build. The runner skipped `!` and `%` lines, so the final check ran on a real Jupyter kernel. Where to keep generator sources: [[Keep Re-Runnable Scripts Out of Session Temp Folders]].

## Sources
-
