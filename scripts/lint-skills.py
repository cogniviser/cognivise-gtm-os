#!/usr/bin/env python3
"""Check that every skill follows the repository's skill structure.

Usage: python3 scripts/lint-skills.py [path/to/.claude/skills]

Checks per SKILL.md:
  - frontmatter with name (equal to the folder name) and a description of 50-1024 characters
  - the sections every skill needs: Triggers (or Three modes / Two modes), Not for,
    Done when, Works with, Approval
  - a step line under the title (Step 1, 2 or 3, Learn, Before step 1, Across all steps)
  - "Works with" names only skills that exist, and hand-offs are mirrored on both sides
  - links to references/ files that exist
Exit code 1 if any error is found.
"""
import pathlib
import re
import sys

REQUIRED = ["Not for", "Done when", "Works with", "Approval"]


def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".claude/skills")
    skills = sorted(p for p in root.iterdir() if (p / "SKILL.md").exists())
    names = {p.name for p in skills}
    errors = 0
    for d in skills:
        text = (d / "SKILL.md").read_text(encoding="utf-8")
        problems = []
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            problems.append("no frontmatter")
        else:
            fm = m.group(1)
            name = re.search(r"^name:\s*(\S+)", fm, re.M)
            desc = re.search(r"^description:\s*(.+)", fm, re.M)
            if not name or name.group(1) != d.name:
                problems.append("frontmatter name differs from folder name")
            if not desc or not (50 <= len(desc.group(1)) <= 1024):
                problems.append("description missing or not 50-1024 characters")
        if not re.search(r"^\*\*(Step [123] · |Before step 1 · |Learn · |Across all steps · )", text, re.M):
            problems.append("no step line (Step 1/2/3, Learn, Before step 1, Across all steps)")
        heads = set(re.findall(r"^## (.+?)\s*$", text, re.M))
        if not any(h == "Triggers" or "modes" in h for h in heads):
            problems.append("no Triggers section")
        for h in REQUIRED:
            if not any(x == h or x.endswith(h) or h + " " in x for x in heads):
                problems.append(f"no '{h}' section")
        works = re.search(r"^## Works with\n(.*?)(?=^## |\Z)", text, re.M | re.S)
        if works:
            for ref in re.findall(r"`([a-z0-9-]+)`", works.group(1)):
                if ref not in names and not re.fullmatch(r"\d\d", ref):
                    problems.append(f"Works with names unknown skill '{ref}'")
        for link in re.findall(r"\]\((references/[^)#]+)", text):
            if not (d / link).exists():
                problems.append(f"broken link {link}")
        if problems:
            errors += len(problems)
            print(f"{d.name}:")
            for p in problems:
                print("   ", p)
    works_map = {}
    for d in skills:
        t = (d / "SKILL.md").read_text(encoding="utf-8")
        w = re.search(r"^## Works with\n(.*?)(?=^## |\Z)", t, re.M | re.S)
        b = re.search(r"\*\*Builds on:\*\*(.*)", w.group(1)) if w else None
        h = re.search(r"\*\*Hands off to:\*\*(.*)", w.group(1)) if w else None
        works_map[d.name] = (set(re.findall(r"`([a-z0-9-]+)`", b.group(1))) if b else set(),
                             set(re.findall(r"`([a-z0-9-]+)`", h.group(1))) if h else set())
    for n, (b, h) in sorted(works_map.items()):
        for x in sorted(h):
            if x in works_map and n not in works_map[x][0]:
                errors += 1
                print(f"{n}: hands off to {x}, but {x} doesn't list it under Builds on")
        for x in sorted(b):
            if x in works_map and n not in works_map[x][1]:
                errors += 1
                print(f"{n}: builds on {x}, but {x} doesn't list it under Hands off to")
    print(f"\n{len(skills)} skills checked, {errors} problems")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
