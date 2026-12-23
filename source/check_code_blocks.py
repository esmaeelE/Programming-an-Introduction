#!/usr/bin/env python3
"""Compile-test the C++ examples in the book.

A ```cpp block is *checked* (compiled with `g++ -std=c++20 -fsyntax-only`) when
all of the following hold:

  * it contains `int main(`  -- i.e. it is a whole program, not a snippet;
  * it contains an `#include` -- the author wrote the includes, so the author
    intends it to stand on its own;
  * it is not an intentional error demo (a comment containing "error");
  * it does not `#include "local.h"` -- multi-file examples need their files;
  * it is not marked `<!-- check: skip ... -->` immediately above the fence.

Blocks with `main` but no `#include` are treated as *continuation* fragments:
they rely on declarations from an earlier block in the same chapter, so they
cannot be compiled alone. Blocks without `main` are declaration snippets.

Run from anywhere:  python3 source/check_code_blocks.py
Exits non-zero if any checked example fails to compile.
"""

from __future__ import annotations

import concurrent.futures
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

CXX = ["g++", "-std=c++20", "-fsyntax-only"]

FENCE_RE = re.compile(r"^```(\w*)")
SKIP_RE = re.compile(r"<!--\s*check:\s*skip", re.I)
ERR_DEMO_RE = re.compile(r"//.*\berror\b", re.I)
LOCAL_INCLUDE_RE = re.compile(r'#\s*include\s*"')
MAIN_RE = re.compile(r"\bint\s+main\s*\(")
INCLUDE_RE = re.compile(r"^\s*#\s*include\s*[<\"]", re.M)

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"


def extract_blocks(path: pathlib.Path):
    """Yield (line_no, code, skipped_reason) for every ```cpp fence."""
    lines = path.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        m = FENCE_RE.match(lines[i])
        if not m or m.group(1) != "cpp":
            i += 1
            continue
        start = i
        body_start = i + 1
        j = body_start
        while j < len(lines) and not lines[j].startswith("```"):
            j += 1
        code = "\n".join(lines[body_start:j])

        marker = SKIP_RE.search(lines[start - 1]) if start > 0 else None
        if marker:
            reason = "marked skip"
        elif ERR_DEMO_RE.search(code):
            reason = "intentional error demo"
        elif LOCAL_INCLUDE_RE.search(code):
            reason = "multi-file example"
        elif not MAIN_RE.search(code):
            reason = "snippet (no main)"
        elif not INCLUDE_RE.search(code):
            reason = "continuation (needs earlier block)"
        else:
            reason = None  # -> checked

        yield start + 1, code, reason
        i = j + 1


def compile_one(path: str):
    try:
        proc = subprocess.run(
            CXX + [path], capture_output=True, text=True, timeout=60
        )
        return proc.returncode, proc.stderr
    finally:
        os.unlink(path)


def main() -> int:
    if shutil.which("g++") is None:
        print("error: g++ not found in PATH", file=sys.stderr)
        return 2

    checked, skipped, snippets = [], {}, 0
    for md in sorted(SRC.glob("*.md")):
        if md.name == "SUMMARY.md":
            continue
        for line_no, code, reason in extract_blocks(md):
            if reason is None:
                checked.append((md.name, line_no, code))
            elif reason == "snippet (no main)":
                snippets += 1
            else:
                skipped[reason] = skipped.get(reason, 0) + 1

    results = []
    with tempfile.TemporaryDirectory() as tmpdir:
        jobs = []
        for idx, (name, line_no, code) in enumerate(checked):
            p = pathlib.Path(tmpdir) / f"ex{idx}.cpp"
            p.write_text(code, encoding="utf-8")
            jobs.append((name, line_no, str(p)))
        with concurrent.futures.ThreadPoolExecutor(
            max_workers=os.cpu_count() or 2
        ) as pool:
            compiled = pool.map(compile_one, [j[2] for j in jobs])
            for (name, line_no, _), (rc, err) in zip(jobs, compiled):
                results.append((name, line_no, rc, err))

    failures = [(n, l, e) for n, l, rc, e in results if rc != 0]

    print("C++ example check")
    print(f"  checked (whole programs)        : {len(checked)}")
    print(f"  continuation fragments skipped   : "
          f"{skipped.get('continuation (needs earlier block)', 0)}")
    print(f"  declaration snippets (no main)   : {snippets}")
    for reason in (
        "intentional error demo",
        "multi-file example",
        "marked skip",
    ):
        if skipped.get(reason):
            print(f"  skipped: {reason:<24}: {skipped[reason]}")

    if failures:
        print(f"\nFAILED: {len(failures)} example(s) do not compile:\n",
              file=sys.stderr)
        for name, line_no, err in failures:
            first = next(
                (l.strip() for l in err.splitlines() if "error:" in l), "?"
            )
            print(f"  src/{name}:{line_no}\n      {first}", file=sys.stderr)
        return 1

    print("\nOK: all checked C++ examples compile")
    return 0


if __name__ == "__main__":
    sys.exit(main())
