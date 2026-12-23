#!/usr/bin/env python3
"""Link each glossary term at its first occurrence in the book.

Safety rules (this edits prose, so they matter):
  * never touches lines inside ``` code fences
  * never touches headings, existing [links](...), or ![images](...)
  * a term inside inline code is linked only when the *whole* span is the term,
    so `` `static` `` becomes [`static`](glossary.md#static) and never
    `` `in[`ter`](...)nal` `` -- nested markup is invalid
  * already-inserted links are excluded, so a URL like
    glossary.md#abstract-class can never capture the word "class"

Idempotent: any glossary link already present is unwrapped first, then the
whole book is re-linked from scratch, so re-running always converges on the
true first use.

Run from anywhere:  python3 source/link_glossary.py
Verify without writing: python3 source/link_glossary.py --check   (exit 1 on
any stale link, dead anchor, or link placed inside code/heading/image)
"""
from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
GLOSSARY = "glossary.md"
# Anchors are read from the built page rather than guessed: mdBook owns the slug
# rules, so asking book/glossary.html is the only way to be certain.
GLOSSARY_HTML = ROOT / "book" / "glossary.html"

# reading order -- first use is what gets linked
CHAPTERS = sorted(p.name for p in SRC.glob("[01][0-9]-*.md"))
ORDER = ["index.md", "introduction.md", *CHAPTERS, "appendix.md", "projects.md"]

FENCE = re.compile(r"^```")
HEADING = re.compile(r"^#")
CODESPAN = re.compile(r"`[^`]+`")
LINK = re.compile(r"\[[^\]]*\]\([^)]*\)")
IMAGE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
# a link this script itself wrote: [text](glossary.md#anchor)
OWN_LINK = re.compile(r"\[([^\]]*)\]\(" + re.escape(GLOSSARY) + r"#([^)]*)\)")

# Headings carry a qualifier the prose does not ("Undefined behavior (UB)"
# vs. plain "undefined behavior"), so those terms are matched by short form.
ALIAS: dict[str, list[str]] = {
    "Abstract class": ["abstract class", "abstract"],
    "ADL (Argument-Dependent Lookup)": ["ADL", "Koenig"],
    "Alias (type alias)": ["alias"],
    "Compile error": ["compile error", "compilation error"],
    "Copy constructor / copy assignment": ["copy constructor", "copy assignment"],
    "Enum (enumeration)": ["enum", "enumeration"],
    "Header guard / `#pragma once`": ["header guard", "include guard", "pragma once"],
    "Move constructor / move assignment": ["move constructor", "move assignment"],
    "std::shared_ptr": ["shared_ptr"],
    "std::unique_ptr": ["unique_ptr"],
    "std::weak_ptr": ["weak_ptr"],
    "Template instantiation": ["instantiation", "instantiate"],
    "Template specialization": ["specialization", "specialise", "specialize"],
    "Type safety": ["type-safe", "type safe", "type safety"],
    "Undefined behavior (UB)": ["undefined behavior", "undefined behaviour"],
}


def _strip_tags(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s).strip()


def load_terms_and_anchors():
    """term -> anchor, taken from the built page so ids are never guessed."""
    glossary = (SRC / GLOSSARY).read_text(encoding="utf-8")
    terms = re.findall(r"^### (.+)$", glossary, re.M)

    if not GLOSSARY_HTML.exists():
        raise FileNotFoundError(
            f"{GLOSSARY_HTML} not found -- run `mdbook build` first"
        )
    html = GLOSSARY_HTML.read_text(encoding="utf-8")
    rendered = {
        _strip_tags(txt): hid
        for hid, txt in re.findall(
            r'<h3 id="([^"]+)"[^>]*>(.*?)</h3>', html, re.S
        )
    }

    # mdBook strips markdown (backticks) when building the id, so match on a
    # normalised key from both sides.
    norm = {re.sub(r"[`*]", "", k): v for k, v in rendered.items()}
    mapping, missing = {}, []
    for t in terms:
        key = re.sub(r"[`*]", "", t)
        if key in norm:
            mapping[t] = norm[key]
        else:
            missing.append(t)
    return terms, mapping, missing


# Occurrences where the word is plain English rather than the C++ term, so
# linking it there would send the reader to the wrong definition:
#   "Every concept arrives..."   -> not the C++20 `concept`
#   "For instance, the first..." -> idiom, not an object instance
#   "The first exception is..."  -> special case, not a C++ exception
# Keyed by (file, term) -> fragments identifying the offending line.
BAD_CONTEXT: dict[tuple[str, str], list[str]] = {
    ("index.md", "Concept"): ["Every concept arrives"],
    ("introduction.md", "Concept"): ["stored-program"],
    ("index.md", "Reference"): ["reference tables", "reference manual"],
    ("introduction.md", "Reference"): ["reference counting", "reference material"],
    ("03-control-flow.md", "Instance"): ["For instance, the first"],
    ("04-functions.md", "Instance"): ["For instance, the type"],
    ("05-arrays-and-strings.md", "Instance"): ["for instance, to make file paths"],
    ("08-classes-and-constructors.md", "Template instantiation"): ["construct, or instantiate"],
    ("10-static.md", "Exception"): ["two exceptions to the rule"],
    ("11-namespaces-and-constants.md", "Exception"): ["The exception to this"],
    ("02-variables-and-operators.md", "Definition"): ["By definition, `char`"],
}


def spans_of(line: str, *regexes) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for rx in regexes:
        out += [m.span() for m in rx.finditer(line)]
    return out


def inside(span, regions) -> bool:
    return any(span[0] >= a and span[1] <= b for a, b in regions)


def candidates(line: str, terms, linked, anchors, bad=None):
    """(start, end, term) for every unmatched term visible in this line.

    Two exclusion sets, because they answer different questions:

    never  -- images and links (ours or anyone's). Nothing may be written
              inside these, whatever kind of match it is.
    code   -- inline code spans. Prose must never be linked here (that is how
              `using namespace std;` would become `using [namespace](...) std;`),
              but a span that is *exactly* the term is a legitimate target.

    `bad` maps a term to line fragments where the word is used in its ordinary
    English sense; those occurrences are skipped so the term links later, where
    it actually means the C++ thing.
    """
    never = spans_of(line, IMAGE, LINK)
    code = spans_of(line, CODESPAN)
    out = []
    for term in terms:
        if term in linked or term not in anchors:
            continue
        if bad and any(f in line for f in bad.get(term, ())):
            continue
        # the whole inline-code span equals the term -> link the whole span
        cm = re.search("`" + re.escape(term) + "`", line, re.I)
        if cm and not inside(cm.span(), never):
            out.append((cm.start(), cm.end(), term))
            continue
        # otherwise a bare prose occurrence, never inside backticks or links
        for alt in [term, *ALIAS.get(term, [])]:
            pm = re.search(
                r"(?<![`\w])" + re.escape(alt) + r"(?![\w])", line, re.I
            )
            if pm and not inside(pm.span(), never) and not inside(pm.span(), code):
                out.append((pm.start(), pm.end(), term))
                break
    return out


def unwrap_existing(text: str) -> str:
    """Revert [text](glossary.md#anchor) -> text so the run starts clean."""
    return OWN_LINK.sub(r"\1", text)


def process_file(
    name: str, terms, linked, anchors, stats, check: bool = False
) -> bool:
    path = SRC / name
    original = path.read_text(encoding="utf-8")
    text = unwrap_existing(original)
    lines = text.splitlines()
    in_fence = False
    changed = False
    # fragments of this file's English-sense uses, keyed by term
    bad = {
        term: frags
        for (fname, term), frags in BAD_CONTEXT.items()
        if fname == name
    }

    for i, line in enumerate(lines):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence or HEADING.match(line):
            continue

        while True:
            cands = candidates(line, terms, linked, anchors, bad)
            if not cands:
                break
            # earliest wins; on a tie prefer the longer match so
            # "compilation error" beats "Compilation"
            start, end, term = min(cands, key=lambda c: (c[0], -(c[1] - c[0])))
            text_slice = line[start:end]
            line = (
                line[:start]
                + f"[{text_slice}]({GLOSSARY}#{anchors[term]})"
                + line[end:]
            )
            linked.add(term)
            stats.append((name, term))
            changed = True

        lines[i] = line

    new_text = "\n".join(lines) + "\n"
    if new_text != original:
        if not check:
            path.write_text(new_text, encoding="utf-8")
        return True
    return False


def audit(anchors) -> list[str]:
    """Violations in the text as written: unsafe placement or a dead anchor."""
    problems: list[str] = []
    valid_ids = set(anchors.values())
    own = re.compile(r"\[([^\]]*)\]\(" + re.escape(GLOSSARY) + r"#([^)]*)\)")
    code = re.compile(r"`[^`]+`")
    for p in sorted(SRC.glob("*.md")):
        if p.name == GLOSSARY:
            continue
        in_fence = False
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                if own.search(line):
                    problems.append(f"{p.name}:{i} link inside a code fence")
                continue
            if line.lstrip().startswith("#") and own.search(line):
                problems.append(f"{p.name}:{i} link inside a heading")
            prose = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", line)
            if own.search(line) and not own.search(prose):
                problems.append(f"{p.name}:{i} link inside image alt text")
            for cs in code.finditer(line):
                if own.search(cs.group(0)):
                    problems.append(f"{p.name}:{i} link inside inline code")
            for m in own.finditer(line):
                if m.group(2) not in valid_ids:
                    problems.append(f"{p.name}:{i} dead anchor #{m.group(2)}")
    return problems


def main() -> int:
    check = "--check" in sys.argv[1:]

    try:
        terms, anchors, missing = load_terms_and_anchors()
    except FileNotFoundError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if missing:
        print(
            "error: no anchor for "
            + ", ".join(missing)
            + " -- book/ is probably stale; run `mdbook build` and retry",
            file=sys.stderr,
        )
        return 1

    linked: set[str] = set()
    stats: list[tuple[str, str]] = []
    stale: list[str] = []
    for name in ORDER:
        if (SRC / name).exists():
            if process_file(name, terms, linked, anchors, stats, check=check):
                stale.append(name)

    problems = audit(anchors)

    if check:
        bad = stale + problems
        if bad:
            print(f"FAIL: {len(bad)} glossary issue(s):")
            for item in bad:
                print(f"- {item}")
            print("\nfix with: python3 source/link_glossary.py")
            return 1
        print(f"OK: {len(terms)} glossary terms linked at first use, no unsafe links")
        return 0

    print(f"linked {len(linked)} of {len(terms)} terms")
    unlinked = [t for t in terms if t not in linked]
    if unlinked:
        print(f"  never first-used in prose or inline code ({len(unlinked)}):")
        for t in unlinked:
            print(f"    - {t}")
    if problems:
        print("\nWARNING: unsafe links remain:")
        for item in problems:
            print(f"    - {item}")
    print("\nfirst-use locations:")
    for name, term in stats:
        print(f"  {name:34} {term}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
