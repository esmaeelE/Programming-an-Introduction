#!/usr/bin/env python3
"""Basic consistency checks for the mdBook source."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"


def main() -> int:
    errors: list[str] = []
    summary = (SRC / "SUMMARY.md").read_text(encoding="utf-8")

    # SUMMARY targets
    for m in re.finditer(r"\(([^)]+\.md)\)", summary):
        target = m.group(1)
        if not (SRC / target).exists():
            errors.append(f"SUMMARY target missing: {target}")

    # Markdown checks
    for md in sorted(SRC.glob("*.md")):
        text = md.read_text(encoding="utf-8")
        rel = md.relative_to(ROOT)

        # code fences
        if text.count("```") % 2 != 0:
            errors.append(f"{rel}: unbalanced code fences")

        # H1 count (except SUMMARY), ignoring fenced code blocks
        if md.name != "SUMMARY.md":
            no_fences = re.sub(r"```.*?```", "", text, flags=re.S)
            h1s = re.findall(r"^# .+", no_fences, flags=re.M)
            if len(h1s) != 1:
                errors.append(f"{rel}: expected 1 H1, found {len(h1s)}")

        # image refs
        for m in re.finditer(r"!\[[^\]]*\]\(([^)]+)\)", text):
            ref = m.group(1)
            if ref.startswith(("http://", "https://", "data:")):
                continue
            p = (md.parent / ref).resolve()
            if not p.exists():
                errors.append(f"{rel}: missing image ref {ref}")

        # internal cross-links (chapters, answers, glossary, ...)
        for m in re.finditer(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)", text):
            target = m.group(1)
            if target.startswith(("http://", "https://")):
                continue
            if not (md.parent / target).exists():
                errors.append(f"{rel}: broken link {target}")

        # numbered chapter conventions
        if re.match(r"^\d{2}-.*\.md$", md.name):
            if not re.search(r"^!\[.*banner.*\]\(", text, flags=re.M | re.I):
                errors.append(f"{rel}: missing banner image")
            if not re.search(r"^\*[^*\n].+\*$", text, flags=re.M):
                errors.append(f"{rel}: missing italic lead line")

    if errors:
        print(f"Found {len(errors)} issue(s):")
        for e in errors:
            print(f"- {e}")
        return 1

    print("OK: basic book checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
