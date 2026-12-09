#!/usr/bin/env python3
"""Check the skills: every skill has a name and a description, and every path a skill names exists.

    python3 tools/check_skills.py

Reads every SKILL.md and every text file a skill bundles. A path counts when it is a markdown link, or sits in
backticks and starts with a folder of this repo. Paths a skill creates when it runs (output/, data/, research/,
.oxygen/, local settings) are allowed to be missing. Exits 1 and lists each problem.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
TOP = ("brain/", "founder/", "raw/", "systems/", "skills/", "tables/", "tools/", "map/", "examples/", "tests/",
       "research/", "output/", "data/", ".oxygen/")
# Made when a skill runs, or kept on the owner's machine (see .gitignore).
MADE_AT_RUNTIME = ("output/", "data/", "research/", ".oxygen/", "brain/brand.md", "brain/brand-assets/",
                   "founder/workspace.local.json", "founder/notion.local.json", "founder/notion.json",
                   "founder/youtube-channel-ledger.md", "founder/youtube-packaging-library.md")
# Folders of the kit this library came from. A path that still starts with one was not mapped.
OLD = re.compile(r"(?<![\w/.-])(context/|company/(?!persona\b)|\.agents/skills/|identity/|audience/|strategy/|voice/|inspiration/)")
LINK = re.compile(r"\]\(([^)\s]+)\)")
TICK = re.compile(r"`([^`\n]+)`")
PATH = re.compile(r"^\.?[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.@-]*)+$|^[A-Za-z0-9_-]+\.(?:md|json|py|sh|mjs|csv)$")


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return dict(re.findall(r"^(\w+):\s*(.+)$", m.group(1), re.M)) if m else {}


def exists(base, p):
    p = p.split("#")[0].rstrip("/")
    return not p or (base / p).exists()


def check():
    problems = []
    names = sorted(d.name for d in SKILLS.iterdir() if d.is_dir())
    for name in names:
        d = SKILLS / name
        skill = d / "SKILL.md"
        if not skill.is_file():
            problems.append(f"{name}: no SKILL.md")
            continue
        fm = frontmatter(skill.read_text())
        if fm.get("name") != name:
            problems.append(f"{name}: frontmatter name is {fm.get('name')!r}")
        if not fm.get("description"):
            problems.append(f"{name}: no description")
        for f in sorted(d.rglob("*")):
            if not f.is_file() or f.suffix not in (".md", ".json") or "node_modules" in f.parts:
                continue
            rel = f.relative_to(ROOT)
            text = f.read_text(errors="ignore")
            for t in LINK.findall(text):
                if re.match(r"^[a-z]+:|^#", t) or "<" in t:
                    continue
                target = (f.parent / t.split("#")[0]).resolve()
                inside = target.relative_to(ROOT).as_posix() if target.is_relative_to(ROOT) else ""
                if not exists(f.parent, t) and not inside.startswith(MADE_AT_RUNTIME):
                    problems.append(f"{rel}: broken link {t}")
            for t in TICK.findall(text):
                for tok in t.split():
                    tok = tok.strip("\"',;:()")
                    if not PATH.match(tok) or any(c in tok for c in "<>{}*$") or "YYYY" in tok:
                        continue
                    if tok.startswith(TOP) or tok in ("index.md", "log.md", "CLAUDE.md", "AGENTS.md", "README.md"):
                        if tok.startswith(MADE_AT_RUNTIME):
                            continue
                        if not (exists(ROOT, tok) or exists(d, tok) or exists(f.parent, tok)):
                            problems.append(f"{rel}: missing {tok}")
            plain = re.sub(r"\]\(https?://[^)]*\)", "", text)
            for m in OLD.finditer(plain):
                line = plain[:m.start()].count("\n") + 1
                ctx = plain[max(0, m.start() - 30):m.end() + 30].replace("\n", " ")
                if not re.search(r"[\w.-]/" + re.escape(m.group(1)), ctx):
                    problems.append(f"{rel}:{line}: path of the old kit: ...{ctx}...")
    index = (SKILLS / "README.md").read_text()
    for name in names:
        if f"]({name}/SKILL.md)" not in index:
            problems.append(f"skills/README.md: {name} is not listed")
    return names, problems


if __name__ == "__main__":
    names, problems = check()
    for p in problems:
        print(p)
    print(f"{len(names)} skills, {len(problems)} problems")
    sys.exit(1 if problems else 0)
