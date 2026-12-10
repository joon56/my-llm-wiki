---
title: Obsidian LLM Wiki Setup Guide
tags:
  - moc
  - meta/guide
publish: true
lang: en
translation: 99-Meta/Obsidian-LLM-위키-구축-가이드
created: 2026-07-26
---

# Building an LLM wiki with Obsidian + importing your Claude Code sessions

> The short answer first: **yes, you can bring in your existing Claude Code sessions too.** They all remain on your machine as local files.
> However, the default retention period is **30 days**, so older ones may already have been deleted. → [[#0. Do this right now back up]]

---

## 0. Do this right now: back up

Do this before you read anything else. Claude Code cleans up session logs once they are more than 30 days old (the `cleanupPeriodDays` setting, default 30).

```bash
# 1) Back up the whole thing (takes just a few seconds)
cp -r ~/.claude/projects ~/claude-sessions-backup-$(date +%Y%m%d)

# 2) Extend the retention period so nothing gets deleted from now on
#    Add to ~/.claude/settings.json:
#    { "cleanupPeriodDays": 3650 }
```

First, check what is still there:

```bash
ls ~/.claude/projects                      # list of per-project folders
find ~/.claude/projects -name '*.jsonl' | wc -l   # total number of sessions
du -sh ~/.claude/projects                  # total size
rg -i "keyword-to-find" ~/.claude/projects   # search everything (ripgrep)
```

---

## 1. The big picture: a three-layer structure

**The single most important piece of advice**: if you pour your session logs wholesale into the vault and call the wiki "done," you get a graveyard that is searchable but that nobody ever reads. A wiki's value lies not in the *logs* but in the *conclusions extracted from the logs*.

Split it into three layers.

```
[Layer 3] MOC / Index      ← Per-topic entry points. Maintained by hand. 10–30 of them.
            ↑ links
[Layer 2] Distilled notes  ← Concept notes like "RAG Chunking Strategy" or "JWT Expiry Bug Patterns".
            ↑ source links   One note = one concept. This is the real wiki.
[Layer 1] Raw archive      ← Claude Code session logs as-is. Auto-generated. Never edited by hand.
```

Layer 1 is automated, Layer 2 is made by a human (+ an LLM), and Layer 3 emerges naturally as Layer 2 builds up.
**Never pepper Layer 1 notes with wikilinks.** Your graph will turn into spaghetti.

---

## 2. Just enough Obsidian

If you are new to Obsidian, these six are enough to get started. Learn the rest when you need it.

| Concept | Description |
|---|---|
| **Vault** | Just **a single folder**. The `.md` files inside it are all there is. No database, no lock-in. |
| **`[[Link]]`** | Writing `[[Note Name]]` links to that note. If the note doesn't exist, clicking the link creates it. |
| **Backlinks** | The list of notes that link to the current note. Shown automatically at the bottom of the note or in the right-hand panel. **The core feature of a wiki.** |
| **Tags** | `#llm/rag` in the body, or `tags:` in the properties. Hierarchical tags (`#llm/rag/chunking`) are supported. |
| **Properties** | The YAML block at the very top of the file. Structured data such as `date`, `status`, `tags`. |
| **`![[Embed]]`** | Inserts the content of another note into this one. |

### Properties example

```markdown
---
title: RAG Chunking Strategy
tags:
  - llm/rag
status: distilled
confidence: high
sources:
  - "[[2026-07-01 Embedding Pipeline Tuning (9f558c28)]]"
---

# RAG Chunking Strategy

Fixed-size chunking ...
```

### What to turn on first

- **Settings → Core plugins**: turn on `Backlinks`, `Outgoing links`, `Graph view`, `Templates`, `Daily notes`
- **Settings → Files and links → "New link format"** → `Relative path to file` or `Shortest path when possible` (links won't break even if you move folders)
- Turn on **Settings → Editor → "Use Wikilinks"**

### Community plugins (just three)

| Plugin | Why |
|---|---|
| **Dataview** | Generates lists/tables automatically from properties. Lets you pull out things like a list of notes with `status: raw` via a query. |
| **Templater** | Inserts a template automatically when you create a note. Essential for keeping the wiki consistent. |
| **Omnisearch** | Full-text search that is far better than the built-in search. You'll feel the difference once you have hundreds of logs. |

> There are also LLM integration plugins (Copilot, Smart Connections, Text Generator, etc.), but **don't add them at first.**
> If you bolt them on before the vault's structure has settled, they mass-produce junk fast. Running Claude Code directly in the vault is more powerful anyway ([[#6. Running Claude Code inside the vault]]).

---

## 3. Suggested vault folder structure

Numbering the folders keeps their sort order fixed, which is convenient.

```
llm-wiki/
├── 00-Inbox/              # Any notes not yet distilled. Empty it once a week.
├── 10-Concepts/           # ★ The real wiki. One concept = one note.
│   ├── RAG Chunking Strategy.md
│   ├── Context Window Management.md
│   └── Prompt Caching.md
├── 20-Techniques/         # Reusable recipes/patterns
├── 30-Tools/              # Per-tool notes: Claude Code, LangChain, vLLM, etc.
├── 40-Projects/           # Per-project notes (active ones)
├── 50-MOC/                # Topic map notes
│   └── LLM MOC.md
├── 90-Archive/
│   └── claude-sessions/   # ★ Auto-generated session logs. Treat as read-only.
│       ├── myapp/
│       └── blog/
├── _templates/            # Templater templates
└── CLAUDE.md              # ★ Vault rulebook for Claude Code
```

**Links matter more than folders.** If you can't decide where something belongs, toss it into `10-Concepts` and link it.

---

## 4. Where Claude Code sessions live and how to import them

### Storage location (verified)

```
~/.claude/projects/<encoded-project-path>/<session-id>.jsonl
```

- Project folder name = the working directory's absolute path with every non-alphanumeric character replaced by `-`
  (e.g., `/Users/alice/code/myapp` → `-Users-alice-code-myapp`)
- One JSON object per line (JSONL). Your prompts, Claude's responses, and tool calls are recorded in chronological order
- Subagent conversations are stored separately in the `<session-id>/subagents/` subfolder
- If you have changed the `CLAUDE_CONFIG_DIR` environment variable, the location changes too

> ⚠️ **Caution**: The official docs explicitly state that **the internal format of this JSONL may change from version to version**.
> Scripts that parse it directly may break someday, so for important automation use `/export` or the official interfaces below.

---

### Method A — `/export` (safest, one session at a time)

Inside a session:

```
/export
```

A menu appears that lets you choose between copying to the clipboard and saving to a file. Add a filename and it saves right away, without the menu:

```
/export ~/llm-wiki/90-Archive/claude-sessions/2026-07-26-auth-debug.md
```

To pull out a past session, resume it first and then export it:

```bash
claude --resume          # session picker. Press Ctrl+A to view all projects
# after entering the session → /export <file-path>
```

### Method B — bulk-convert everything (`cc2obsidian.py`)

For moving dozens to hundreds of sessions at once. Use the accompanying script.

```bash
# 1) First, preview what will come out (writes no files)
python3 cc2obsidian.py --out ~/llm-wiki/90-Archive/claude-sessions --dry-run

# 2) Actual conversion + generate an index note
python3 cc2obsidian.py \
  --out ~/llm-wiki/90-Archive/claude-sessions \
  --since 2026-01-01 \
  --min-prompts 3 \
  --index
```

Key options:

| Option | Meaning |
|---|---|
| `--dry-run` | Print the list only, without writing anything (always run this first) |
| `--since 2026-01-01` | Only sessions from that date onward |
| `--project myapp` | Filter by partial match on the project name |
| `--min-prompts 3` | Exclude throwaway sessions with fewer than 3 prompts (default 2) |
| `--max-chars 40000` | Maximum length of a single note. 0 means unlimited |
| `--index` | Generate a MOC index note that includes Dataview queries |
| `--src` | Specify the path when it isn't `~/.claude/projects` |

What the script does:
- Excludes subagent logs, raw tool results (they're enormous), and thinking blocks
- Compresses tool calls into one-line summaries like `🔧 Bash — npm test`
- Automatically adds properties (`session_id`, `project`, `date`, `tools`, `status: raw`)
- Silently skips broken lines and unknown fields (so a format change doesn't take down the whole run)

### Method C — auto-archive future sessions (SessionEnd hook)

Every time a session ends, it goes into the vault automatically. `~/.claude/settings.json`:

```json
{
  "cleanupPeriodDays": 3650,
  "hooks": {
    "SessionEnd": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "jq -r '.transcript_path' | xargs -I{} cp {} ~/llm-wiki/90-Archive/claude-sessions/_raw/"
          }
        ]
      }
    ]
  }
}
```

The hook receives a `transcript_path` field as input. The above is a minimal version that only copies the raw JSONL;
change it to call `cc2obsidian.py` and you get Markdown straight away.
(The hook schema may vary by version, so check `/docs` or code.claude.com/docs/en/hooks.)

### Method D — extract summaries only (costs some tokens, but the best quality)

For when you want a **distilled wiki draft** right away instead of the full log. This is the official scripting interface:

```bash
claude -p --resume <session-id> --output-format json \
  "Extract only the reusable lessons learned in this session and write them up in Markdown. \
   Format: ## Problem / ## Cause / ## Solution / ## Generalizable principles. \
   Leave out project-specific details." \
  | jq -r '.result' > ~/llm-wiki/00-Inbox/session-summary.md
```

The session ID is the filename under `~/.claude/projects/*/`, or you can find it in the `claude --resume` list.

**Recommended combination**: bulk-archive past sessions with B → summarize only the useful ones with D → automate future sessions with C.

---

## 5. The actual workflow for turning logs into a wiki

Once the automatic conversion is done, all you have is Layer 1. If you stop here, it's all for nothing.

**A weekly 30-minute routine:**

1. In `90-Archive`, look at the 5 most recent notes with `status: raw` (list them with a Dataview query)
2. Skim each note and check whether it has **"a sentence that will still be useful six months from now"**
   - No → change the property to `status: triaged` and you're done. You never look at it again.
   - Yes → go to step 3
3. Create a note in `10-Concepts` **named after the concept**, or add to an existing one
   - Good title: `Conditions That Lower the Prompt Cache Hit Rate`
   - Bad title: `2026-07-01 Work Log`
4. Add a source link to the concept note: `source:: [[2026-07-01 Embedding Pipeline Tuning (9f558c28)]]`
5. Change the original note to `status: distilled`

This one routine is what separates "a pile of files" from "a wiki."

### Helpful Dataview queries

Distillation queue (paste into `50-MOC/Distillation Queue.md`):

````markdown
```dataview
TABLE date AS Date, project AS Project, turns AS Turns
FROM #claude-code/session
WHERE status = "raw"
SORT date DESC
LIMIT 20
```
````

Find orphan notes (concept notes that nothing links to):

````markdown
```dataview
LIST
FROM "10-Concepts"
WHERE length(file.inlinks) = 0
```
````

---

## 6. Running Claude Code inside the vault

This is the biggest weapon in this setup. Since the vault is just a folder of Markdown files, running Claude Code inside it gives you **an agent that reads and writes your entire wiki**.

```bash
cd ~/llm-wiki
claude
```

Then you can do things like:

- "Read last week's sessions in 90-Archive, find recurring mistake patterns, and turn them into notes in 10-Concepts"
- "Find pairs of notes in 10-Concepts whose topics overlap but that don't link to each other"
- "Update 50-MOC/LLM MOC.md based on the current list of notes"

### Putting a `CLAUDE.md` in the vault

Put a rulebook at the vault root so that Claude Code follows the wiki's rules.

```markdown
# About this vault

A personal LLM wiki built on Obsidian. Every file is Markdown.

## Rules
- Use only `[[Note Title]]` wikilinks for links. No Markdown links.
- YAML properties are required on every new note: title, tags, status, created
- status values: raw | triaged | distilled
- Note titles should be **propositions or concepts**. No date/log-style titles.
- One note = one concept. If it gets long, split it up and connect the pieces with links.
- `90-Archive/` is auto-generated. **Do not modify it.** Read only.
- Tags are hierarchical: `llm/rag`, `llm/finetuning`, `tool/claude-code`

## Common tasks
- Distill: promote 90-Archive logs → 10-Concepts concept notes
- Update MOCs: bring the link lists in 50-MOC/*.md up to date
```

---

## 7. First-week action plan

| Day | Task | Time |
|---|---|---|
| Day 1 | Back up (`cp -r ~/.claude/projects ...`) + set `cleanupPeriodDays: 3650` | 5 min |
| Day 1 | Install Obsidian, create the vault, set up the folder structure, turn on core plugins | 20 min |
| Day 2 | `cc2obsidian.py --dry-run` → actual conversion → skim the results | 20 min |
| Day 3 | Install Dataview + Templater, create the distillation queue note | 20 min |
| Days 4–5 | Pick just 5 sessions and hand-write 5 concept notes (**this is where you get the hang of it**) | 1 hr |
| Day 6 | Write the vault's `CLAUDE.md`, then try having Claude Code distill via `cd ~/llm-wiki && claude` | 30 min |
| Day 7 | Set up the SessionEnd hook, initialize git in the vault | 20 min |

---

## 8. Caveats

- **Secrets**: Session logs may contain API keys, tokens, internal code, and customer data verbatim.
  Always scan before pushing the vault to git or syncing it.
  ```bash
  rg -i "api[_-]?key|secret|password|sk-ant|Bearer " ~/llm-wiki/90-Archive/
  ```
  Adding `90-Archive/` to `.gitignore` is another option.

- **Note explosion**: Don't move all 500 sessions over. Start with a filtered set using `--since` and `--min-prompts`; you can add more later if you need to.

- **Format-change risk**: The internal JSONL format is officially unstable. If the script starts acting strangely one day, check with `--debug`, and if that doesn't work, fall back to `/export`.

- **The automation trap**: If you hand all the summarizing to an LLM, you pile up notes that are "plausible but not really yours."
  At the very least, **choose your concept notes' titles yourself.** The act of choosing a title is itself understanding.

- **Version-controlling the vault**: Run `git init` in the vault folder. Since everything is Markdown, the diffs are clean.
