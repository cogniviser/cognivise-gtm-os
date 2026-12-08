#!/usr/bin/env python3
"""Check a skill output against the mechanical rules in governance.md.

Usage:
    python3 scripts/check-output.py outputs/<skill>/<file>.md [more files]
    python3 scripts/check-output.py --core knowledge-core outputs/<skill>/<file>.md

What it checks (English and German outputs):
  - the four header lines (skill and date, sources, compass, approval level 0-3)
  - open items ([OPEN: ...], [NEEDS SOURCE], [PROOF NEEDED], [CONFIRM WITH BUYER]) and
    whether open questions carry a recommendation
  - "as of" dates older than 90 days, or 30 days in lines about price
  - claims such as "best", "leading", "only", "fastest" on a line without a proof ID
  - vague counts ("most customers") without numbers
  - proof IDs that 04-proof-library.md marks as internal or expired (with --core)
  - words listed under "Don't use" in the glossary of 02-positioning-messaging.md (with --core)

Logs are skipped: files whose name starts with _ (such as _outcomes.md) and skill-sessions.md.
Exit code: 0 = no errors, 1 = errors found. Warnings never fail the check.
The script supports a review. It does not replace the Compass or the approval.
"""
import argparse
import datetime as dt
import pathlib
import re
import sys

HEADER = [
    ("skill line", r"^\s*Skill:\s*\S+.*(Date|Datum):\s*(\d{4}-\d{2}-\d{2})"),
    ("sources line", r"^\s*(Sources|Quellen):\s*\S+"),
    ("compass line", r"^\s*(Compass|Kompass):\s*\S+"),
    ("approval line", r"^\s*(Approval|Freigabe):\s*(Level|Stufe)\s*[0-3]\b"),
]
OPEN_RE = re.compile(r"\[(OPEN|OFFEN)\s*:([^\]]*)\]", re.I)
GAP_RE = re.compile(r"\[(NEEDS SOURCE|PROOF NEEDED|CONFIRM WITH BUYER|QUELLE FEHLT|BELEG FEHLT|MIT KUNDE KLÄREN)[^\]]*\]", re.I)
ASOF_RE = re.compile(r"(as of|accessed|retrieved|Stand|abgerufen( am)?)\s*:?\s*(\d{4}-\d{2}-\d{2})", re.I)
PROOF_RE = re.compile(r"\bP-\d{3,}\b")
SUPERLATIVE_RE = re.compile(
    r"\b(best|leading|market leader|only|fastest|#1|number one|unique|"
    r"beste[nrs]?|führend\w*|marktführer\w*|einzig\w*|schnellste[nrs]?)\b", re.I)
VAGUE_RE = re.compile(r"\b(most|many|several|numerous|die meisten|viele|zahlreiche)\s+(customers|clients|buyers|deals|kunden|käufer)\b", re.I)
PRICE_RE = re.compile(r"\b(price|pricing|discount|preis\w*|rabatt\w*)\b", re.I)


def load_core(core):
    internal, expired, banned = set(), set(), []
    if not core:
        return internal, expired, banned
    core = pathlib.Path(core)
    proof = core / "04-proof-library.md"
    today = dt.date.today()
    if proof.exists():
        for line in proof.read_text(encoding="utf-8", errors="ignore").splitlines():
            m = PROOF_RE.search(line)
            if not m or not line.strip().startswith("|"):
                continue
            pid = m.group(0)
            if re.search(r"\b(internal|intern)\b", line, re.I):
                internal.add(pid)
            for d in re.findall(r"\d{4}-\d{2}-\d{2}", line):
                try:
                    if dt.date.fromisoformat(d) < today and re.search(r"\|\s*" + d + r"\s*\|\s*$", line):
                        expired.add(pid)
                except ValueError:
                    pass
    pos = core / "02-positioning-messaging.md"
    if pos.exists():
        in_gloss = False
        for line in pos.read_text(encoding="utf-8", errors="ignore").splitlines():
            if line.startswith("#"):
                in_gloss = bool(re.search(r"glossar", line, re.I))
                continue
            if in_gloss and line.startswith("|") and not re.match(r"^\|\s*-", line):
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) >= 3 and cells[0].lower() not in ("term", "begriff"):
                    for w in re.split(r"[,;/]", cells[2]):
                        w = w.strip().strip('"„“').strip()
                        if w and w not in ("-", "–") and not w.startswith("["):
                            banned.append(w)
    return internal, expired, banned


def check(path, internal, expired, banned):
    errors, warnings, info = [], [], []
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()
    head = "\n".join(lines[:12])
    out_date = None
    for name, pattern in HEADER:
        m = re.search(pattern, head, re.M | re.I)
        if not m:
            errors.append(f"header: {name} missing or malformed")
        elif name == "skill line":
            try:
                out_date = dt.date.fromisoformat(m.group(2))
            except ValueError:
                errors.append("header: date is not a valid YYYY-MM-DD date")
    ref = out_date or dt.date.today()

    in_code = False
    for n, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or (n <= 12 and re.match(r"^\s*(Skill|Sources|Quellen|Compass|Kompass|Approval|Freigabe):", line)):
            continue
        for m in OPEN_RE.finditer(line):
            body = m.group(2)
            if not re.search(r"recommend|empfehl|assume|annahme|vorschlag", body, re.I):
                warnings.append(f"line {n}: open item without a recommendation: [{m.group(1)}:{body.strip()[:60]}]")
            else:
                info.append(f"line {n}: open item with recommendation")
        for m in GAP_RE.finditer(line):
            info.append(f"line {n}: evidence gap {m.group(0)[:60]}")
        for m in ASOF_RE.finditer(line):
            try:
                d = dt.date.fromisoformat(m.group(3))
            except ValueError:
                continue
            limit = 30 if PRICE_RE.search(line) else 90
            age = (ref - d).days
            if age > limit:
                warnings.append(f"line {n}: dated {d} is {age} days old (limit {limit}); check before use")
        if SUPERLATIVE_RE.search(line) and not PROOF_RE.search(line) and not line.lstrip().startswith(("|", ">")):
            word = SUPERLATIVE_RE.search(line).group(0)
            warnings.append(f"line {n}: '{word}' without a proof ID on the same line")
        if VAGUE_RE.search(line) and not re.search(r"\d", line):
            warnings.append(f"line {n}: vague count '{VAGUE_RE.search(line).group(0)}'; give n of N")
        for pid in PROOF_RE.findall(line):
            if pid in internal:
                warnings.append(f"line {n}: {pid} is internal; never use it in prospect-facing content")
            if pid in expired:
                errors.append(f"line {n}: {pid} has expired in 04-proof-library.md")
        for w in banned:
            if re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", line, re.I):
                warnings.append(f"line {n}: glossary says don't use '{w}'")
    dashes = text.count(" – ") + text.count(" — ") + text.count("—")
    words = max(1, len(re.findall(r"\w+", text)))
    if words > 300 and dashes * 1000 / words > 6:
        warnings.append(f"{dashes} dashes in {words} words; use them sparingly")
    return errors, warnings, info


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--core", help="path to knowledge-core/ for proof and glossary checks")
    ap.add_argument("-v", "--verbose", action="store_true", help="also list open items and evidence gaps")
    a = ap.parse_args()
    internal, expired, banned = load_core(a.core)
    failed = False
    for f in a.files:
        if pathlib.Path(f).name.startswith("_") or pathlib.Path(f).name == "skill-sessions.md":
            print(f"\n{f}: skipped (log file, no output header)")
            continue
        e, w, i = check(f, internal, expired, banned)
        print(f"\n{f}: {len(e)} errors, {len(w)} warnings, {len(i)} notes")
        for x in e:
            print("  ERROR  ", x)
        for x in w:
            print("  WARN   ", x)
        if a.verbose:
            for x in i:
                print("  NOTE   ", x)
        failed = failed or bool(e)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
