#!/usr/bin/env python3
"""distill_tool.py — helpers for the unattended /distill routine (stdlib only).

    scan   classify every local Claude Code session against the archive
    dump   write lean reading copies of the sessions that still need distilling
    check  validate published notes: pairs, links, MOC coverage, math, privacy
    moc    add note links to the KR/EN MOCs from a placement TSV
    mark   record a run's results in the archive notes and drop duplicate copies

Typical run (from the repo root):
    py -X utf8 scripts/distill_tool.py scan --exclude <current-session-id8> --json <tmp>/scan.json
    py -X utf8 scripts/distill_tool.py dump --scan <tmp>/scan.json --out <tmp>/lean
    ... write notes ...
    py -X utf8 scripts/distill_tool.py moc --placements <tmp>/placements.tsv
    py -X utf8 scripts/distill_tool.py mark --scan <tmp>/scan.json --today YYYY-MM-DD
    py -X utf8 scripts/distill_tool.py check --terms _private/privacy-terms.txt
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cc2obsidian import is_curated, parse_session, to_date  # noqa: E402

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
VAULT = ROOT / "vault"
ARCHIVE = VAULT / "90-Archive" / "claude-sessions"
KR_DIR = VAULT / "10-Concepts"
EN_DIR = VAULT / "en" / "10-Concepts"
KR_MOC = VAULT / "50-MOC" / "LLM MOC.md"
EN_MOC = VAULT / "en" / "50-MOC" / "LLM MOC (EN).md"
TODO = ("new", "raw", "grown")

# ---------------------------------------------------------------- small helpers


def head(text: str) -> str:
    """Frontmatter block of a note (empty if none)."""
    return text.split("\n---", 1)[0] if text.startswith("---") else ""


def field(front: str, key: str) -> str | None:
    m = re.search(rf"^{key}:[ \t]*(.*?)\s*$", front, re.M)
    return m.group(1).strip("\"'") if m else None


def list_field(front: str, key: str) -> list[str]:
    """Items of a YAML block list (`key:` then `  - item` lines)."""
    m = re.search(rf"^{key}:[ \t]*\r?\n((?:[ \t]+- .*\r?\n?)*)", front, re.M)
    return [ln.split("- ", 1)[1].strip().strip("\"'") for ln in m.group(1).splitlines()] if m else []


def slug(rel: str) -> str:
    return rel.replace(" ", "-")


def links(text: str) -> list[str]:
    return re.findall(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]", text)


ARCHIVE_STEM = re.compile(r"^\d{4}-\d{2}-\d{2} ")


def classify(n_user: int, notes: list[tuple[bool, int]], n_turns: int,
             min_prompts: int = 2) -> tuple[str, int]:
    """(kind, turns already distilled). notes = [(curated, turns), ...] for one session."""
    if n_user < min_prompts:
        return "skip", 0
    curated = [t for c, t in notes if c]
    if curated:
        done = max(curated)
        return ("grown", done) if n_turns > done else ("done", done)
    return ("raw", 0) if notes else ("new", 0)


def archive_notes(sid8: str, archive: Path = ARCHIVE) -> list[Path]:
    return sorted(archive.rglob(f"*({sid8}).md"))


def note_turns(p: Path) -> int:
    t = field(head(p.read_text(encoding="utf-8")), "turns")
    return int(t) if t and t.isdigit() else 0


# ---------------------------------------------------------------- scan


def scan(src: Path, exclude: set[str], archive: Path = ARCHIVE) -> list[dict]:
    rows = []
    for path in sorted(src.glob("*/*.jsonl")):
        sid8 = path.stem[:8]
        if sid8 in exclude:
            continue
        sess = parse_session(path)
        if not sess:
            continue
        notes = archive_notes(sid8, archive)
        kind, done = classify(sess["n_user"], [(is_curated(p), note_turns(p)) for p in notes],
                              sess["n_turns"])
        rows.append({
            "id": sid8, "kind": kind, "done_turns": done, "n_turns": sess["n_turns"],
            "n_user": sess["n_user"], "project": sess["project"], "date": to_date(sess["first_ts"]),
            "jsonl": str(path), "notes": [str(p) for p in notes],
        })
    return rows


# ---------------------------------------------------------------- dump


def lean(turns: list[dict], start: int, user_cap: int = 4000, asst_cap: int = 3000) -> str:
    """Turns from index `start` on: text only (no tool lines), long turns capped."""
    out = []
    for i, turn in enumerate(turns[start:], start + 1):
        body = "\n\n".join(turn["texts"]).strip()
        if not body:
            continue
        user = turn["role"] == "user"
        cap = user_cap if user else asst_cap
        if len(body) > cap:
            body = body[:cap] + f"\n…(cut {len(body) - cap:,} chars)"
        out.append(f"{'## [' + str(i) + '] USER' if user else '### [' + str(i) + '] CLAUDE'}\n{body}\n")
    return "\n".join(out)


def dump(rows: list[dict], out: Path) -> list[tuple[str, str, int]]:
    out.mkdir(parents=True, exist_ok=True)
    manifest = []
    for r in rows:
        if r["kind"] not in TODO:
            continue
        sess = parse_session(Path(r["jsonl"]))
        start = r["done_turns"] if r["kind"] == "grown" else 0
        text = (f"# session {r['id']} | {r['project']} | {r['date']} | {r['kind']} | "
                f"turns {start + 1}-{r['n_turns']}\n\n" + lean(sess["turns"], start))
        (out / f"{r['id']}.md").write_text(text, encoding="utf-8")
        manifest.append((r["id"], r["kind"], len(text)))
    (out / "manifest.tsv").write_text(
        "".join(f"{i}\t{k}\t{n}\n" for i, k, n in manifest), encoding="utf-8")
    return manifest


# ---------------------------------------------------------------- moc


def insert_links(text: str, section: str, titles: list[str]) -> str:
    """Append `- [[title]]` lines to a `## section` block, creating it at the end if absent."""
    new = [t for t in titles if f"[[{t}]]" not in text]
    if not new:
        return text
    head_line = f"## {section}"
    exact = re.compile(rf"^{re.escape(head_line)}[ \t]*$", re.M)
    if not exact.search(text):
        text = text.rstrip("\n") + f"\n\n{head_line}\n"
    i = exact.search(text).start()
    j = text.find("\n## ", i + len(head_line))
    j = len(text) if j == -1 else j + 1
    block = text[i:j].rstrip("\n")
    sep = "\n\n" if block == head_line else "\n"
    rest = text[j:]
    return text[:i] + block + sep + "\n".join(f"- [[{t}]]" for t in new) + "\n" + ("\n" + rest if rest else "")


def moc(placements: Path) -> None:
    rows = [ln.split("\t") for ln in placements.read_text(encoding="utf-8").splitlines() if ln.strip()]
    for moc_path, title_col, sec_col in ((KR_MOC, 0, 2), (EN_MOC, 1, 3)):
        text = moc_path.read_text(encoding="utf-8")
        by_section: dict[str, list[str]] = {}
        for r in rows:
            by_section.setdefault(r[sec_col].strip(), []).append(r[title_col].strip())
        for section, titles in by_section.items():
            text = insert_links(text, section, titles)
        moc_path.write_text(re.sub(r"\n{3,}", "\n\n", text), encoding="utf-8")
        print(f"{moc_path.name}: {len(links(text))} links")


# ---------------------------------------------------------------- mark


def citing_notes(sid8: str) -> list[tuple[str, str]]:
    """(KR title, created) of concept notes that cite a session, via `sessions:` or a source stem."""
    found = []
    for p in sorted(KR_DIR.glob("*.md")):
        front = head(p.read_text(encoding="utf-8"))
        if sid8 in list_field(front, "sessions") or f"({sid8})]]" in front:
            found.append((p.stem, field(front, "created") or ""))
    return found


def add_memo(text: str, key: str, titles: list[str]) -> str:
    m = re.search(rf"^- {key}::[ \t]*(.*)$", text, re.M)
    if not m or not titles:
        return text
    have = m.group(1).strip()
    new = [f"[[{t}]]" for t in titles if f"[[{t}]]" not in have]
    if not new:
        return text
    line = f"- {key}:: " + ", ".join(([have] if have else []) + new)
    return text[:m.start()] + line + text[m.end():]


def mark(rows: list[dict], today: str) -> None:
    for r in rows:
        if r["kind"] not in TODO:
            continue
        notes = [Path(p) for p in r["notes"] if Path(p).exists()] or archive_notes(r["id"])
        if not notes:
            print(f"{r['id']}: no archive note, skipped")
            continue
        curated = [p for p in notes if is_curated(p)]
        keep = max(curated or notes, key=note_turns)
        cited = citing_notes(r["id"])
        lessons = [t for t, c in cited if c == today]
        related = [t for t, c in cited if c != today]
        text = keep.read_text(encoding="utf-8")
        status = "distilled" if cited or curated else "triaged"
        text = re.sub(r"^status: \w+", f"status: {status}", text, count=1, flags=re.M)
        text = re.sub(r"^turns: \d+", f"turns: {r['n_turns']}", text, count=1, flags=re.M)
        text = add_memo(add_memo(text, "핵심 교훈", lessons), "관련 노트", related)
        keep.write_text(text, encoding="utf-8")
        dropped = [p for p in notes if p != keep and not is_curated(p)]
        for p in dropped:
            p.unlink()
        print(f"{r['id']}: {status} lessons={len(lessons)} related={len(related)} "
              f"dropped_duplicates={len(dropped)}")


# ---------------------------------------------------------------- check

PII = {
    "email": re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"),
    "ipv4": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
    "student-id": re.compile(r"\b20\d{8}\b"),
    "kr-phone": re.compile(r"\b01[016789]-?\d{3,4}-?\d{4}\b"),
}


def load_terms(path: Path | None) -> tuple[list[re.Pattern], list[str]]:
    """Private terms file: one per line; `re:` = regex, `allow:` = exempt substring, `#` = comment."""
    terms, allow = [], []
    if path and path.exists():
        for ln in path.read_text(encoding="utf-8").splitlines():
            ln = ln.strip()
            if not ln or ln.startswith("#"):
                continue
            if ln.startswith("allow:"):
                allow.append(ln[6:].strip())
            elif ln.startswith("re:"):
                terms.append(re.compile(ln[3:].strip(), re.I))
            else:
                terms.append(re.compile(re.escape(ln), re.I))
    return terms, allow


def privacy_hits(text: str, terms: list[re.Pattern], allow: list[str]) -> list[str]:
    hits = []
    for name, rx in list(PII.items()) + [(f"term:{t.pattern}", t) for t in terms]:
        for m in rx.finditer(text):
            if not any(m.group(0) in a for a in allow):
                hits.append(f"{name} -> {m.group(0)!r}")
    return hits


def strip_code(text: str) -> str:
    """Drop fenced blocks and inline code (examples there are not citations)."""
    return re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", text, flags=re.S))


CITED_STEM = re.compile(r"\[\[\d{4}-\d{2}-\d{2} [^\]]*\]\]")


def published_files() -> list[Path]:
    files = []
    for p in VAULT.rglob("*.md"):
        rel = p.relative_to(VAULT).as_posix()
        if rel.startswith(("90-Archive/", "_templates/")) or p.name == "CLAUDE.md":
            continue
        if field(head(p.read_text(encoding="utf-8")), "publish") == "true":
            files.append(p)
    return files


def check(terms_file: Path | None) -> int:
    problems: list[str] = []
    kr = {p.stem: p for p in KR_DIR.glob("*.md")}
    en = {p.stem: p for p in EN_DIR.glob("*.md")}
    vault_kr = {p.stem for p in VAULT.rglob("*.md")
                if not p.relative_to(VAULT).as_posix().startswith(("en/", "90-Archive/"))}
    vault_en = {p.stem for p in (VAULT / "en").rglob("*.md")}
    kr_slugs = {slug(f"10-Concepts/{t}") for t in kr}
    en_slugs = {slug(f"en/10-Concepts/{t}") for t in en}
    for side, notes, targets, known in (("kr", kr, en_slugs, vault_kr), ("en", en, kr_slugs, vault_en)):
        for title, p in notes.items():
            text = p.read_text(encoding="utf-8")
            front = head(text)
            if field(front, "title") != title:
                problems.append(f"{side} title != filename: {title}")
            if field(front, "publish") != "true":
                problems.append(f"{side} not published: {title}")
            if field(front, "translation") not in targets:
                problems.append(f"{side} translation broken: {title} -> {field(front, 'translation')}")
            if not list_field(front, "tags"):
                problems.append(f"{side} no tags: {title}")
            for link in links(text):
                if link not in known and not ARCHIVE_STEM.match(link):
                    problems.append(f"{side} broken link in {title}: [[{link}]]")
            if re.search(r"(?<!\\)\$\d", text):
                problems.append(f"{side} unescaped $<digit> (renders as math): {title}")
    for moc_path, notes in ((KR_MOC, kr), (EN_MOC, en)):
        moc_text = moc_path.read_text(encoding="utf-8")
        for title in notes:
            if f"[[{title}]]" not in moc_text:
                problems.append(f"missing from {moc_path.name}: {title}")
    terms, allow = load_terms(terms_file)
    for p in published_files():
        text = p.read_text(encoding="utf-8")
        rel = p.relative_to(VAULT).as_posix()
        for hit in privacy_hits(text, terms, allow):
            problems.append(f"PRIVACY {rel}: {hit}")
        if CITED_STEM.search(strip_code(text)):
            problems.append(f"PRIVACY {rel}: cites an archive note name (raw first-prompt text) — use session ids")
    for line in problems:
        print(line)
    print(f"kr={len(kr)} en={len(en)} problems={len(problems)}")
    return 1 if problems else 0


# ---------------------------------------------------------------- cli


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan")
    s.add_argument("--src", default=str(Path.home() / ".claude" / "projects"))
    s.add_argument("--exclude", default="", help="comma-separated session id8s to skip (e.g. the running one)")
    s.add_argument("--json", help="write the scan result here")
    d = sub.add_parser("dump")
    d.add_argument("--scan", required=True)
    d.add_argument("--out", required=True)
    m = sub.add_parser("moc")
    m.add_argument("--placements", required=True, help="TSV: KR title, EN title, KR section, EN section")
    k = sub.add_parser("mark")
    k.add_argument("--scan", required=True)
    k.add_argument("--today", required=True, help="YYYY-MM-DD; notes created that day count as lessons")
    c = sub.add_parser("check")
    c.add_argument("--terms", help="local private-terms file (never commit it)")
    a = ap.parse_args()

    if a.cmd == "scan":
        rows = scan(Path(a.src).expanduser(), {x.strip() for x in a.exclude.split(",") if x.strip()})
        for r in rows:
            print(f"{r['id']}  {r['kind']:<5} {r['date']}  turns {r['done_turns']:>4}->{r['n_turns']:<5} "
                  f"{r['project']}")
        counts = {k: sum(r["kind"] == k for r in rows) for k in ("new", "raw", "grown", "done", "skip")}
        print(" ".join(f"{k}={v}" for k, v in counts.items()))
        if a.json:
            Path(a.json).write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    elif a.cmd == "dump":
        for sid, kind, n in dump(json.loads(Path(a.scan).read_text(encoding="utf-8")), Path(a.out)):
            print(f"{sid}\t{kind}\t{n:,} chars")
    elif a.cmd == "moc":
        moc(Path(a.placements))
    elif a.cmd == "mark":
        mark(json.loads(Path(a.scan).read_text(encoding="utf-8")), a.today)
    elif a.cmd == "check":
        return check(Path(a.terms) if a.terms else None)
    return 0


if __name__ == "__main__":
    sys.exit(main())
