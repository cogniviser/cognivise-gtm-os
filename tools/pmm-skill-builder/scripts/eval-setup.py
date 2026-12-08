#!/usr/bin/env python3
"""Build one small folder per test case, so a runner sees only what the case needs.

Usage:
    python3 tools/pmm-skill-builder/scripts/eval-setup.py <skill> [--out /tmp/evals] [--case 3]

Reads evals/<skill>.md. For each case it creates <out>/<skill>/case<N>/ with:
  .skills/<skill>/                  the skill folder
  .skills/messaging-check/scripts/  the output check
  the files listed on the case's "**Files:**" line, copied from examples/kelvra/
  (knowledge-core/governance.md is added unless the line says "none")
  input.txt                         the user request
and .expected.md inside the case folder: the full case text, to read only after the run
"""
import argparse
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
KELVRA = ROOT / "examples" / "kelvra"


def cases(text):
    parts = re.split(r"(?m)^## Case (\d+)", text)
    for i in range(1, len(parts), 2):
        yield int(parts[i]), "## Case " + parts[i] + parts[i + 1]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("skill")
    ap.add_argument("--out", default="/tmp/evals")
    ap.add_argument("--case", type=int, action="append", help="build only this case (repeatable)")
    a = ap.parse_args()
    src = ROOT / "evals" / f"{a.skill}.md"
    if not src.exists():
        sys.exit(f"no test cases: {src}")
    built = 0
    for n, body in cases(src.read_text(encoding="utf-8")):
        if a.case and n not in a.case:
            continue
        d = pathlib.Path(a.out) / a.skill / f"case{n}"
        if d.exists():
            shutil.rmtree(d)
        shutil.copytree(ROOT / "skills" / a.skill, d / ".skills" / a.skill)
        shutil.copytree(ROOT / "skills" / "messaging-check" / "scripts", d / ".skills" / "messaging-check" / "scripts")
        m = re.search(r"^\*\*Files:\*\*\s*(.+)$", body, re.M)
        files = [] if not m or m.group(1).strip().lower() == "none" else [f.strip() for f in m.group(1).split(",") if f.strip()]
        if files and "knowledge-core/governance.md" not in files:
            files.append("knowledge-core/governance.md")
        for f in files:
            s = KELVRA / f
            if not s.exists():
                sys.exit(f"case {n}: file not found: {s}")
            t = d / f
            t.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(s, t) if s.is_dir() else shutil.copy2(s, t)
        i = re.search(r'^\*\*Input:\*\*\s*"(.+)"\s*$', body, re.M)
        (d / "input.txt").write_text((i.group(1) if i else "") + "\n", encoding="utf-8")
        (d / ".expected.md").write_text(body.strip() + "\n", encoding="utf-8")
        print(f"case {n}: {d} ({len(files)} files)")
        built += 1
    if not built:
        sys.exit("no case built")


if __name__ == "__main__":
    main()
