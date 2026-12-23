#!/usr/bin/env python3
"""
LEGACY image generator, kept for reference only.

The images in src/images/ are maintained BY HAND. This script only knows 36 of
the 76 files there, it refuses to overwrite any file whose content differs
unless you pass --force, and it predates the current book title — so some of
the text it would emit still carries the old working title.

Outputs into src/images/*.svg:
  - cover.svg                      book cover
  - banner-intro/author/reviewer   front-matter banners
  - banner-01..15.svg              chapter banners (one per combined chapter)
  - fig-*.svg                      explanatory figures (captioned in the pages)

Usage:  python3 source/gen_images.py [--force]
"""
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "images"

# ------------------------------------------------------------------ tokens
SANS = "'Segoe UI','Liberation Sans','Helvetica Neue',Arial,sans-serif"
MONO = "'Cascadia Code','DejaVu Sans Mono','Liberation Mono',monospace"

INK = "#0f172a"
MUTED = "#64748b"
LINE = "#cbd5e1"
BORDER = "#e2e8f0"
ACCENT = "#2563eb"
ACCENT2 = "#7c3aed"
TEAL = "#0d9488"
GREEN = "#16a34a"
ORANGE = "#ea580c"
PINK = "#db2777"
AMBER = "#d97706"
RED = "#dc2626"
CHIP = "#eef2ff"
CHIP2 = "#f1f5f9"


# ------------------------------------------------------------------ canvas
class Svg:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.body = []
        self.defs = []
        self._mid = 0

    def add(self, *parts):
        self.body.extend(parts)

    def marker(self, color):
        self._mid += 1
        mid = "m%d" % self._mid
        self.defs.append(
            '<marker id="%s" markerWidth="9" markerHeight="7" refX="8" refY="3.5" '
            'orient="auto" markerUnits="strokeWidth">'
            '<path d="M0,0 L9,3.5 L0,7 z" fill="%s"/></marker>' % (mid, color)
        )
        return mid

    # -- primitives ------------------------------------------------------
    def rect(self, x, y, w, h, rx=10, fill="#fff", stroke=None, sw=1, op=None, extra=""):
        st = ' stroke="%s" stroke-width="%s"' % (stroke, sw) if stroke else ""
        o = ' opacity="%s"' % op if op is not None else ""
        self.add('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"%s%s%s/>'
                 % (x, y, w, h, rx, fill, st, o, extra))

    def circle(self, cx, cy, r, fill, stroke=None, sw=1, op=None, extra=""):
        st = ' stroke="%s" stroke-width="%s"' % (stroke, sw) if stroke else ""
        o = ' opacity="%s"' % op if op is not None else ""
        self.add('<circle cx="%s" cy="%s" r="%s" fill="%s"%s%s%s/>'
                 % (cx, cy, r, fill, st, o, extra))

    def line(self, x1, y1, x2, y2, stroke=LINE, sw=1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ""
        self.add('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>'
                 % (x1, y1, x2, y2, stroke, sw, d))

    def arrow(self, x1, y1, x2, y2, color=INK, sw=2, dash=None, both=False):
        mid = self.marker(color)
        d = ' stroke-dasharray="%s"' % dash if dash else ""
        ms = ' marker-start="url(#%s)"' % mid if both else ""
        self.add('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s" '
                 'stroke-linecap="round"%s marker-end="url(#%s)"%s/>'
                 % (x1, y1, x2, y2, color, sw, d, mid, ms))

    def path_arrow(self, d, color=INK, sw=2, dash=None):
        mid = self.marker(color)
        da = ' stroke-dasharray="%s"' % dash if dash else ""
        self.add('<path d="%s" fill="none" stroke="%s" stroke-width="%s" '
                 'stroke-linecap="round" marker-end="url(#%s)"%s/>'
                 % (d, color, sw, mid, da))

    def text(self, x, y, s, size=16, fill=INK, w=400, anchor="start", mono=False, op=None):
        fam = MONO if mono else SANS
        o = ' opacity="%s"' % op if op is not None else ""
        self.add('<text x="%s" y="%s" font-family="%s" font-size="%s" font-weight="%s" '
                 'fill="%s" text-anchor="%s"%s>%s</text>'
                 % (x, y, fam, size, w, fill, anchor, o, escape(str(s))))

    def code(self, x, y, tokens, size=14, anchor="start"):
        """tokens: [(text, color), ...] rendered as one mono run."""
        full = "".join(t for t, _ in tokens)
        adv = size * 0.6
        if anchor == "middle":
            x = x - len(full) * adv / 2
        elif anchor == "end":
            x = x - len(full) * adv
        for t, c in tokens:
            if t:
                self.text(x, y, t, size=size, fill=c, mono=True)
            x += len(t) * adv

    def poly(self, pts, fill, stroke=None, sw=1, op=None):
        st = ' stroke="%s" stroke-width="%s"' % (stroke, sw) if stroke else ""
        o = ' opacity="%s"' % op if op is not None else ""
        p = " ".join("%s,%s" % (a, b) for a, b in pts)
        self.add('<polygon points="%s" fill="%s"%s%s/>' % (p, fill, st, o))

    # -- output ----------------------------------------------------------
    def render(self, bg=None):
        bgr = '<rect width="%s" height="%s" fill="%s"/>' % (self.w, self.h, bg) if bg else ""
        return ('<svg xmlns="http://www.w3.org/2000/svg" width="%s" height="%s" '
                'viewBox="0 0 %s %s" xml:space="preserve">'
                '<defs>%s</defs>%s%s</svg>'
                % (self.w, self.h, self.w, self.h, "".join(self.defs), bgr,
                   "".join(self.body)))


# ------------------------------------------------------------------ shared
def wrap_title(text, max_chars=26):
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        cand = wd if not cur else cur + " " + wd
        if len(cand) <= max_chars:
            cur = cand
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    if len(lines) > 2:
        lines = [lines[0], " ".join(lines[1:])]
    return lines


def add_banner_frame(s, accent=ACCENT, accent2=ACCENT2):
    """Light gradient background + dot pattern + accent top bar + soft blobs."""
    s.defs.append(
        '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#ffffff"/>'
        '<stop offset="1" stop-color="#eef4ff"/></linearGradient>')
    s.defs.append(
        '<linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient>' % (accent, accent2))
    s.defs.append(
        '<linearGradient id="badgeg" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient>' % (accent, accent2))
    s.defs.append(
        '<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">'
        '<circle cx="2" cy="2" r="1.4" fill="#94a3b8" opacity="0.3"/></pattern>')
    s.defs.append(
        '<filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">'
        '<feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#0f172a" '
        'flood-opacity="0.12"/></filter>')
    s.add('<rect width="%s" height="%s" fill="url(#bg)"/>' % (s.w, s.h))
    s.add('<rect width="%s" height="%s" fill="url(#dots)"/>' % (s.w, s.h))
    s.add('<circle cx="%s" cy="%s" r="180" fill="%s" opacity="0.06"/>' % (s.w - 60, s.h - 40, accent))
    s.add('<circle cx="60" cy="%s" r="140" fill="%s" opacity="0.05"/>' % (s.h - 20, accent2))
    s.add('<rect width="%s" height="6" fill="url(#bar)"/>' % s.w)


def badge_icon(s, x, y, kind, accent=ACCENT):
    """Small 64x64 rounded badge with a line-icon (book / person / check)."""
    s.rect(x, y, 64, 64, rx=16, fill="url(#badgeg)")
    cx, cy = x + 32, y + 32
    if kind == "book":
        s.rect(cx - 16, cy - 13, 14, 26, rx=2, fill="#fff", op=0.95)
        s.rect(cx + 2, cy - 13, 14, 26, rx=2, fill="#fff", op=0.75)
        s.line(cx, cy - 13, cx, cy + 13, stroke=accent, sw=2)
    elif kind == "person":
        s.circle(cx, cy - 7, 8, "#fff")
        s.add('<path d="M%d,%d a14,14 0 0 1 28,0 z" fill="#fff" opacity="0.95"/>'
              % (cx - 14, cy + 16))
    elif kind == "check":
        s.path_arrow  # noqa
        s.add('<path d="M%d,%d L%d,%d L%d,%d" fill="none" stroke="#fff" stroke-width="6" '
              'stroke-linecap="round" stroke-linejoin="round"/>'
              % (cx - 14, cy, cx - 4, cy + 11, cx + 15, cy - 12))
    else:
        s.text(cx, cy + 11, kind, size=30, fill="#fff", w=700, anchor="middle")


def banner(title, subtitle, illus, badge=None, badge_kind=None,
           accent=ACCENT, accent2=ACCENT2, w=1200, h=400):
    """Chapter / front-matter banner: badge + title + subtitle + illustration card."""
    s = Svg(w, h)
    add_banner_frame(s, accent, accent2)
    lines = wrap_title(title)
    n = len(lines)
    block = (64 + 46 + (n - 1) * 48 + 40) if (badge or badge_kind) else (n * 48 + 50)
    y0 = round((h - block) / 2)

    tx = 72
    if badge:
        s.rect(72, y0, 64, 64, rx=16, fill="url(#badgeg)")
        s.text(104, y0 + 45, badge, size=32, fill="#fff", w=700, anchor="middle")
        ty1 = y0 + 64 + 40
    elif badge_kind:
        badge_icon(s, 72, y0, badge_kind, accent)
        ty1 = y0 + 64 + 40
    else:
        ty1 = y0 + 40

    for i, ln in enumerate(lines):
        s.text(tx, ty1 + i * 48, ln, size=40, fill=INK, w=700)
    s.text(tx, ty1 + (n - 1) * 48 + 42, subtitle, size=19, fill=MUTED)

    # illustration card
    cx, cy, cw, ch = 670, 50, 458, 300
    s.rect(cx, cy, cw, ch, rx=18, fill="#ffffff", stroke=BORDER, sw=1.5,
           extra=' filter="url(#shadow)"')
    s.add('<g transform="translate(%d,%d)">' % (cx + 23, cy + 24))
    illus(s)
    s.add("</g>")
    return s


# ------------------------------------------------- banner illustrations
# Each draws inside a 412 x 252 viewport (the white card on the right).

def ill_terminal(s):
    s.rect(30, 16, 352, 220, rx=12, fill="#ffffff", stroke=BORDER, sw=2)
    s.rect(30, 16, 352, 36, rx=12, fill="#f1f5f9")
    s.rect(30, 40, 352, 12, fill="#f1f5f9")
    s.line(30, 52, 382, 52, stroke=BORDER, sw=1)
    for i, c in enumerate(("#f87171", "#fbbf24", "#34d399")):
        s.circle(52 + i * 20, 34, 5, c)
    s.code(52, 88, [("$", GREEN), (" ", INK), ("g++ hello.cpp -o hello", INK)], size=15)
    s.code(52, 118, [("$", GREEN), (" ", INK), ("./hello", INK)], size=15)
    s.text(52, 156, "Hello World", size=19, fill=GREEN, w=700, mono=True)
    s.code(52, 196, [("$", GREEN)], size=15)
    s.rect(70, 182, 11, 18, rx=2, fill=ACCENT, op=0.85)
    s.text(52, 224, "compile  ->  run", size=13, fill=MUTED, mono=True)


def ill_variables(s):
    cards = [("int x", "5", "4 B"), ("double pi", "3.14", "8 B"), ("char c", "'A'", "1 B")]
    for i, (name, val, sz) in enumerate(cards):
        x = 16 + i * 131
        s.rect(x, 34, 118, 138, rx=12, fill="#ffffff", stroke=BORDER, sw=1.5)
        s.text(x + 59, 66, name, size=13, fill=ACCENT, w=600, anchor="middle", mono=True)
        s.text(x + 59, 116, val, size=26, fill=INK, w=700, anchor="middle", mono=True)
        s.text(x + 59, 152, sz, size=12, fill=MUTED, anchor="middle")
    ops = ["+", "-", "*", "/", "=="]
    total = sum(len(o) * 10 + 26 for o in ops) + (len(ops) - 1) * 8
    x = (412 - total) / 2
    for o in ops:
        w = len(o) * 10 + 26
        s.rect(x, 194, w, 36, rx=9, fill=CHIP)
        s.text(x + w / 2, 218, o, size=15, fill=ACCENT, w=700, anchor="middle", mono=True)
        x += w + 8


def ill_controlflow(s):
    s.rect(156, 8, 100, 34, rx=17, fill=ACCENT)
    s.text(206, 31, "start", size=14, fill="#fff", w=600, anchor="middle")
    s.arrow(206, 42, 206, 74, color=ACCENT, sw=2)
    s.poly([(206, 74), (252, 112), (206, 150), (160, 112)], CHIP, ACCENT, 2)
    s.text(206, 117, "cond", size=14, fill=ACCENT, w=600, anchor="middle", mono=True)
    s.arrow(252, 112, 318, 112, color=GREEN, sw=2)
    s.text(282, 101, "true", size=12, fill=GREEN, w=600, anchor="middle")
    s.rect(320, 94, 78, 36, rx=8, fill="#dcfce7", stroke=GREEN, sw=1.5)
    s.text(359, 117, "body", size=14, fill=GREEN, w=600, anchor="middle", mono=True)
    s.arrow(206, 150, 206, 192, color=RED, sw=2)
    s.text(250, 176, "false", size=12, fill=RED, w=600, anchor="middle")
    s.rect(156, 194, 100, 36, rx=8, fill=CHIP2, stroke=LINE, sw=1.5)
    s.text(206, 217, "next", size=14, fill=INK, anchor="middle", mono=True)


def ill_functions(s):
    for i, lbl in enumerate(("a", "b", "c")):
        y = 34 + i * 70
        s.rect(8, y, 62, 40, rx=9, fill=CHIP, stroke=ACCENT, sw=1.5)
        s.text(39, y + 26, lbl, size=16, fill=ACCENT, w=700, anchor="middle", mono=True)
    s.arrow(72, 54, 148, 106, color=ACCENT, sw=2)
    s.arrow(72, 124, 148, 124, color=ACCENT, sw=2)
    s.arrow(72, 194, 148, 142, color=ACCENT, sw=2)
    s.rect(150, 84, 124, 80, rx=14, fill=ACCENT)
    s.text(212, 122, "f(a, b)", size=17, fill="#fff", w=700, anchor="middle", mono=True)
    s.text(212, 148, "function", size=12, fill="#dbeafe", anchor="middle")
    s.arrow(276, 124, 332, 124, color=GREEN, sw=2)
    s.rect(334, 102, 72, 44, rx=10, fill="#dcfce7", stroke=GREEN, sw=1.5)
    s.text(370, 131, "42", size=18, fill=GREEN, w=700, anchor="middle", mono=True)
    s.text(8, 242, "parameters", size=12, fill=MUTED)
    s.text(404, 242, "return", size=12, fill=MUTED, anchor="end")


def ill_arrays_strings(s):
    s.text(16, 34, "int a[4]", size=14, fill=INK, w=600, mono=True)
    for i, v in enumerate(("10", "20", "30", "40")):
        x = 16 + i * 70
        s.rect(x, 46, 66, 54, rx=8, fill=CHIP, stroke=ACCENT, sw=1.5)
        s.text(x + 33, 80, v, size=18, fill=ACCENT, w=700, anchor="middle", mono=True)
        s.text(x + 33, 120, str(i), size=12, fill=MUTED, anchor="middle", mono=True)
    s.text(16, 164, 'std::string s = "hi"', size=14, fill=INK, w=600, mono=True)
    cells = (("h", TEAL), ("i", TEAL), ("\\0", MUTED))
    for i, (v, c) in enumerate(cells):
        x = 16 + i * 70
        s.rect(x, 176, 66, 54, rx=8, fill="#ecfdf5", stroke=TEAL, sw=1.5)
        s.text(x + 33, 210, v, size=17, fill=c, w=700, anchor="middle", mono=True)


def ill_pointers(s):
    s.rect(20, 54, 140, 84, rx=14, fill=CHIP, stroke=ACCENT, sw=2)
    s.text(90, 88, "int* p", size=15, fill=ACCENT, w=700, anchor="middle", mono=True)
    s.text(90, 118, "0x7ffd44", size=13, fill=MUTED, anchor="middle", mono=True)
    s.rect(252, 54, 140, 84, rx=14, fill="#ffffff", stroke=BORDER, sw=2)
    s.text(322, 88, "int x", size=15, fill=INK, w=600, anchor="middle", mono=True)
    s.text(322, 120, "42", size=24, fill=INK, w=700, anchor="middle", mono=True)
    s.arrow(164, 96, 248, 96, color=ACCENT, sw=2.5)
    s.text(206, 82, "points to", size=12, fill=ACCENT, w=600, anchor="middle")
    s.rect(96, 178, 220, 46, rx=10, fill="#f0fdf4", stroke=TEAL, sw=1.5)
    s.text(206, 207, "int& r = x  (alias)", size=15, fill=TEAL, w=600,
           anchor="middle", mono=True)


def ill_enum_struct_union(s):
    # enum: dot + line rows
    s.rect(10, 34, 124, 176, rx=14, fill="#ffffff", stroke=BORDER, sw=1.5)
    for i, c in enumerate((ACCENT, TEAL, ORANGE)):
        s.circle(44, 74 + i * 34, 6, c)
        s.line(60, 74 + i * 34, 112, 74 + i * 34, stroke=LINE, sw=5)
    s.text(72, 190, "enum", size=15, fill=INK, w=700, anchor="middle", mono=True)
    # struct: stacked cells
    s.rect(144, 34, 124, 176, rx=14, fill="#ffffff", stroke=BORDER, sw=1.5)
    for i, (c, f) in enumerate(((ACCENT, "#dbeafe"), (TEAL, "#ccfbf1"), (ORANGE, "#ffedd5"))):
        s.rect(164, 60 + i * 36, 84, 26, rx=6, fill=f, stroke=c, sw=1.5)
    s.text(206, 190, "struct", size=15, fill=INK, w=700, anchor="middle", mono=True)
    # union: overlapping cells
    s.rect(278, 34, 124, 176, rx=14, fill="#ffffff", stroke=BORDER, sw=1.5)
    s.rect(298, 74, 84, 24, rx=6, fill=ACCENT, op=0.55)
    s.rect(298, 92, 84, 24, rx=6, fill=TEAL, op=0.55)
    s.rect(298, 84, 84, 24, rx=6, fill=ORANGE, op=0.55)
    s.rect(298, 74, 84, 50, rx=6, fill="none", stroke=ACCENT2, sw=1.5)
    s.text(340, 190, "union", size=15, fill=INK, w=700, anchor="middle", mono=True)


def ill_classes(s):
    s.rect(46, 22, 320, 208, rx=14, fill="#ffffff", stroke=ACCENT, sw=2)
    s.rect(46, 22, 320, 46, rx=14, fill=CHIP)
    s.rect(46, 48, 320, 20, fill=CHIP)
    s.line(46, 68, 366, 68, stroke=ACCENT, sw=1.5)
    s.text(66, 52, "class MyClass", size=16, fill=ACCENT, w=700, mono=True)
    rows = [("-", RED, "x: int"), ("-", RED, "y: int"),
            ("+", GREEN, "area(): int"), ("+", GREEN, "draw()")]
    for i, (sign, sc, body) in enumerate(rows):
        y = 100 + i * 34
        s.text(66, y, sign, size=15, fill=sc, w=700, mono=True)
        s.text(84, y, body, size=15, fill=INK, mono=True)
        if i < 3:
            s.line(66, y + 12, 346, y + 12, stroke=BORDER, sw=1)
    s.text(346, 216, "+ public   - private", size=11, fill=MUTED, anchor="end")


def ill_inheritance(s):
    s.rect(136, 14, 140, 46, rx=10, fill=ACCENT)
    s.text(206, 44, "Base", size=17, fill="#fff", w=700, anchor="middle")
    s.line(206, 60, 206, 88, stroke=ACCENT, sw=2)
    s.line(96, 88, 316, 88, stroke=ACCENT, sw=2)
    s.arrow(96, 88, 96, 122, color=ACCENT, sw=2)
    s.arrow(316, 88, 316, 122, color=ACCENT, sw=2)
    s.rect(26, 124, 140, 46, rx=10, fill="#ffffff", stroke=ACCENT, sw=2)
    s.text(96, 154, "Derived A", size=15, fill=INK, w=600, anchor="middle")
    s.rect(246, 124, 140, 46, rx=10, fill="#ffffff", stroke=ACCENT, sw=2)
    s.text(316, 154, "Derived B", size=15, fill=INK, w=600, anchor="middle")
    s.rect(116, 200, 180, 38, rx=19, fill="#f5f3ff", stroke=ACCENT2, sw=1.5)
    s.text(206, 225, "virtual speak()", size=14, fill=ACCENT2, w=600,
           anchor="middle", mono=True)


def ill_static(s):
    s.rect(14, 34, 150, 56, rx=10, fill="#ffffff", stroke=BORDER, sw=1.5)
    s.text(89, 69, "count()", size=15, fill=INK, anchor="middle", mono=True)
    s.rect(14, 158, 150, 56, rx=10, fill="#ffffff", stroke=BORDER, sw=1.5)
    s.text(89, 193, "reset()", size=15, fill=INK, anchor="middle", mono=True)
    s.arrow(166, 62, 244, 104, color=ACCENT, sw=2)
    s.arrow(166, 186, 244, 146, color=ACCENT, sw=2)
    s.rect(246, 84, 150, 84, rx=14, fill=CHIP, stroke=ACCENT, sw=2)
    s.text(321, 118, "static int n", size=15, fill=ACCENT, w=700,
           anchor="middle", mono=True)
    s.text(321, 146, "shared by all", size=12, fill=MUTED, anchor="middle")
    # padlock, sitting on the top edge of the shared-state box
    s.rect(350, 70, 24, 18, rx=4, fill=ACCENT)
    s.add('<path d="M355,70 v-7 a7,7 0 0 1 14,0 v7" fill="none" stroke="%s" '
          'stroke-width="4"/>' % ACCENT)


def ill_namespaces(s):
    s.rect(24, 26, 250, 196, rx=14, fill="#f8fafc", stroke=ACCENT, sw=1.5)
    s.text(42, 54, "namespace app", size=14, fill=ACCENT, w=600, mono=True)
    s.rect(50, 70, 198, 134, rx=10, fill="#ffffff", stroke=TEAL, sw=1.5)
    s.text(66, 98, "namespace util", size=13, fill=TEAL, w=600, mono=True)
    s.code(66, 130, [("int ", INK), ("add(int a,", INK)], size=13)
    s.code(66, 156, [("       int b);", INK)], size=13)
    s.rect(66, 172, 116, 22, rx=6, fill=CHIP2)
    s.text(124, 188, "declaration", size=11, fill=MUTED, anchor="middle")
    s.rect(292, 76, 108, 56, rx=10, fill=CHIP, stroke=ACCENT, sw=1.5)
    s.text(346, 100, "app::util::", size=12, fill=ACCENT, w=600,
           anchor="middle", mono=True)
    s.text(346, 122, "add(2,3)", size=13, fill=INK, anchor="middle", mono=True)
    s.rect(292, 158, 108, 52, rx=10, fill="#f0fdf4", stroke=TEAL, sw=1.5)
    s.text(346, 182, "const x = 42", size=12, fill=TEAL, w=600,
           anchor="middle", mono=True)
    s.text(346, 202, "immutable", size=11, fill=MUTED, anchor="middle")


def ill_conversions(s):
    s.rect(34, 30, 84, 46, rx=10, fill=CHIP, stroke=ACCENT, sw=1.5)
    s.text(76, 60, "int", size=16, fill=ACCENT, w=700, anchor="middle", mono=True)
    s.arrow(122, 53, 244, 53, color=ACCENT, sw=2)
    s.text(183, 40, "static_cast", size=12, fill=ACCENT, w=600,
           anchor="middle", mono=True)
    s.rect(248, 30, 110, 46, rx=10, fill="#ffffff", stroke=BORDER, sw=1.5)
    s.text(303, 60, "double", size=16, fill=INK, w=600, anchor="middle", mono=True)
    s.line(20, 110, 392, 110, stroke=BORDER, sw=1, dash="6 6")
    s.rect(24, 140, 130, 48, rx=10, fill="#fdf4ff", stroke=PINK, sw=1.5)
    s.text(89, 170, "unique_ptr", size=14, fill=PINK, w=700,
           anchor="middle", mono=True)
    s.arrow(158, 164, 238, 164, color=PINK, sw=2)
    s.text(198, 150, "owns", size=11, fill=PINK, w=600, anchor="middle")
    s.rect(242, 138, 128, 52, rx=10, fill="#ffffff", stroke=BORDER, sw=1.5)
    s.text(306, 170, "Object", size=15, fill=INK, w=600, anchor="middle", mono=True)
    s.text(198, 194, "1 owner", size=11, fill=MUTED, w=600, anchor="middle")
    s.text(206, 236, "type conversions  +  smart pointers",
           size=13, fill=MUTED, anchor="middle")


def ill_operator_overload(s):
    s.rect(56, 16, 116, 42, rx=10, fill=CHIP, stroke=ACCENT, sw=1.5)
    s.text(114, 44, "Vec a", size=15, fill=ACCENT, w=600, anchor="middle", mono=True)
    s.rect(240, 16, 116, 42, rx=10, fill=CHIP, stroke=ACCENT, sw=1.5)
    s.text(298, 44, "Vec b", size=15, fill=ACCENT, w=600, anchor="middle", mono=True)
    s.arrow(114, 60, 186, 108, color=ACCENT, sw=2)
    s.arrow(298, 60, 226, 108, color=ACCENT, sw=2)
    s.rect(126, 110, 160, 50, rx=12, fill=ACCENT)
    s.text(206, 142, "operator+", size=17, fill="#fff", w=700,
           anchor="middle", mono=True)
    s.arrow(206, 162, 206, 198, color=ACCENT2, sw=2)
    s.rect(146, 200, 120, 42, rx=10, fill="#f5f3ff", stroke=ACCENT2, sw=1.5)
    s.text(206, 227, "Vec c", size=15, fill=ACCENT2, w=600,
           anchor="middle", mono=True)


def ill_templates_headers(s):
    s.rect(16, 34, 156, 74, rx=12, fill=CHIP, stroke=ACCENT, sw=1.5)
    s.text(94, 66, "template<T>", size=15, fill=ACCENT, w=700,
           anchor="middle", mono=True)
    s.text(94, 92, "generic code", size=12, fill=MUTED, anchor="middle")
    s.arrow(176, 71, 214, 71, color=ACCENT, sw=2)
    s.rect(218, 30, 174, 36, rx=8, fill="#ffffff", stroke=BORDER, sw=1.5)
    s.text(305, 54, "vector<int>", size=14, fill=INK, anchor="middle", mono=True)
    s.rect(218, 76, 174, 36, rx=8, fill="#ffffff", stroke=BORDER, sw=1.5)
    s.text(305, 100, "vector<string>", size=14, fill=INK, anchor="middle", mono=True)
    # header -> source
    s.rect(36, 152, 128, 84, rx=10, fill="#ffffff", stroke=TEAL, sw=1.5)
    s.text(100, 182, "#include", size=13, fill=TEAL, w=700, anchor="middle", mono=True)
    s.text(100, 206, '"calc.h"', size=13, fill=INK, anchor="middle", mono=True)
    s.text(100, 228, "header", size=11, fill=MUTED, anchor="middle")
    s.arrow(168, 194, 226, 194, color=TEAL, sw=2)
    s.rect(230, 158, 164, 72, rx=10, fill="#f0fdf4", stroke=GREEN, sw=1.5)
    s.text(312, 190, "definitions", size=14, fill=GREEN, w=700,
           anchor="middle", mono=True)
    s.text(312, 214, "in .cpp", size=12, fill=MUTED, anchor="middle")


def ill_preproc_exceptions(s):
    s.rect(20, 26, 226, 42, rx=8, fill=CHIP2, stroke=LINE, sw=1.5)
    s.text(133, 53, "#define MAX 100", size=14, fill=INK, anchor="middle", mono=True)
    s.arrow(250, 47, 300, 47, color=ACCENT, sw=2)
    s.text(275, 34, "expands", size=11, fill=ACCENT, w=600, anchor="middle")
    s.rect(304, 26, 90, 42, rx=8, fill=CHIP, stroke=ACCENT, sw=1.5)
    s.text(349, 53, "int m=100", size=12, fill=ACCENT, w=600,
           anchor="middle", mono=True)
    s.rect(20, 118, 164, 110, rx=10, fill="#ffffff", stroke=BORDER, sw=1.5)
    s.code(36, 150, [("try {", ACCENT)], size=14)
    s.code(36, 178, [("  throw e;", RED)], size=14)
    s.code(36, 206, [("}", ACCENT)], size=14)
    s.path_arrow("M188,173 C216,173 216,173 238,173", color=RED, sw=2)
    s.text(213, 158, "unwind", size=11, fill=RED, w=600, anchor="middle")
    s.rect(242, 118, 152, 110, rx=10, fill="#fef2f2", stroke=RED, sw=1.5)
    s.code(256, 150, [("catch (e) {", RED)], size=13)
    s.code(256, 178, [("  handle();", INK)], size=13)
    s.code(256, 206, [("}", RED)], size=13)


def ill_intro(s):
    s.rect(60, 30, 220, 190, rx=14, fill="#ffffff", stroke=ACCENT, sw=2)
    s.rect(60, 30, 220, 40, rx=14, fill=CHIP)
    s.rect(60, 54, 220, 16, fill=CHIP)
    s.text(170, 58, "C++20", size=17, fill=ACCENT, w=700, anchor="middle", mono=True)
    code = [
        [("auto ", MUTED), ("f", INK), (" = ", MUTED), ("[&]", ACCENT2),
         ("(int x) {", MUTED)],
        [("  return x * 2;", INK)],
        [("};", MUTED)],
    ]
    ys = [110, 142, 174]
    for i, ln in enumerate(code):
        s.code(80, ys[i], ln, size=14)
    s.rect(300, 70, 92, 92, rx=18, fill=CHIP, stroke=ACCENT2, sw=2)
    s.text(346, 128, "20", size=36, fill=ACCENT2, w=700, anchor="middle")
    s.text(346, 196, "new features", size=12, fill=MUTED, anchor="middle")


def ill_author(s):
    s.circle(140, 92, 46, CHIP, ACCENT, 2)
    s.circle(140, 76, 16, ACCENT)
    s.add('<path d="M112,124 a28,24 0 0 1 56,0 z" fill="%s"/>' % ACCENT)
    s.rect(232, 54, 156, 76, rx=12, fill="#ffffff", stroke=BORDER, sw=1.5)
    for i in range(3):
        s.line(252, 76 + i * 20, 368 - i * 24, 76 + i * 20, stroke=LINE, sw=5)
    s.rect(232, 150, 156, 60, rx=12, fill=CHIP, stroke=ACCENT, sw=1.5)
    s.text(310, 178, "Quick Syntax", size=14, fill=ACCENT, w=700,
           anchor="middle", mono=True)
    s.text(310, 199, "Reference", size=14, fill=ACCENT, w=700,
           anchor="middle", mono=True)
    s.arrow(190, 140, 228, 170, color=ACCENT, sw=2)


def ill_reviewer(s):
    s.rect(52, 34, 200, 184, rx=14, fill="#ffffff", stroke=BORDER, sw=1.5)
    s.text(76, 70, "code review", size=14, fill=MUTED, w=600, mono=True)
    for i, (ok, c) in enumerate(((True, GREEN), (True, GREEN), (False, RED))):
        y = 104 + i * 40
        s.circle(86, y, 11, "#dcfce7" if ok else "#fee2e2")
        s.add('<path d="M%d,%d l5,6 l9,-11" fill="none" stroke="%s" stroke-width="3" '
              'stroke-linecap="round"/>' % (81, y, c if ok else RED))
        s.line(110, y, 224 - i * 20, y, stroke=LINE, sw=6)
    s.circle(300, 130, 52, CHIP, ACCENT, 3)
    s.line(337, 167, 380, 210, stroke=ACCENT, sw=8)
    s.add('<path d="M278,130 l14,14 l28,-32" fill="none" stroke="%s" stroke-width="6" '
          'stroke-linecap="round" stroke-linejoin="round"/>' % GREEN)


def cover():
    w, h = 1200, 630
    s = Svg(w, h)
    add_banner_frame(s, ACCENT, ACCENT2)
    # left: typography
    s.rect(80, 92, 250, 40, rx=20, fill=CHIP, stroke=ACCENT, sw=1.5)
    s.text(205, 119, "4TH EDITION", size=16, fill=ACCENT, w=700,
           anchor="middle", mono=True)
    s.text(80, 250, "C++20", size=116, fill=ACCENT, w=800)
    s.text(80, 326, "Quick Syntax Reference", size=52, fill=INK, w=700)
    s.text(80, 380, "A Pocket Guide to the Language, APIs, and Library",
           size=22, fill=MUTED)
    s.line(80, 430, 640, 430, stroke=BORDER, sw=2)
    s.text(80, 478, "Mikael Olsson", size=24, fill=INK, w=600)
    s.text(80, 514, "Syntax-first reference for modern C++", size=17, fill=MUTED)
    # right: code emblem card
    s.rect(720, 84, 400, 462, rx=20, fill="#ffffff", stroke=BORDER, sw=1.5,
           extra=' filter="url(#shadow)"')
    s.rect(720, 84, 400, 54, rx=20, fill="#f1f5f9")
    s.rect(720, 118, 400, 20, fill="#f1f5f9")
    s.line(720, 138, 1120, 138, stroke=BORDER, sw=1)
    for i, c in enumerate(("#f87171", "#fbbf24", "#34d399")):
        s.circle(750 + i * 24, 111, 6, c)
    s.text(920, 117, "hello.cpp", size=15, fill=MUTED, anchor="middle", mono=True)
    prog = [
        [("#include ", ACCENT2), ("<iostream>", GREEN)],
        [],
        [("int ", ACCENT), ("main", INK), ("() {", INK)],
        [("  std::cout << ", INK), ('"Hello, C++20"', GREEN), ("\\n", MUTED), (";", INK)],
        [("}", INK)],
        [],
        [("// compile  ->  run", MUTED)],
    ]
    y = 190
    for ln in prog:
        if ln:
            s.code(752, y, ln, size=19)
        y += 44
    # big 20 badge
    s.circle(1064, 508, 64, "url(#badgeg)")
    s.text(1064, 528, "20", size=44, fill="#fff", w=800, anchor="middle")
    return s


# ------------------------------------------------------- chapter banners
def chapter_banners():
    out = {}

    def B(key, num, title, sub, illus, accent=ACCENT, accent2=ACCENT2):
        out[key] = banner(title, sub, illus, badge=num,
                          accent=accent, accent2=accent2)

    B("banner-01", "01", "Getting Started",
      "From source file to a running program", ill_terminal)
    B("banner-02", "02", "Variables and Operators",
      "Storing data and transforming it with operators", ill_variables)
    B("banner-03", "03", "Control Flow",
      "if / else, switch, and loops choose the path", ill_controlflow)
    B("banner-04", "04", "Functions",
      "Packaging logic into reusable, parameterised blocks", ill_functions)
    B("banner-05", "05", "Arrays and Strings",
      "Contiguous data and text handling", ill_arrays_strings)
    B("banner-06", "06", "Pointers and References",
      "Direct memory access and safe aliases", ill_pointers,
      accent=ACCENT2, accent2=ACCENT)
    B("banner-07", "07", "Enums, Structs, and Unions",
      "Grouping data with user-defined types", ill_enum_struct_union,
      accent=TEAL, accent2=ACCENT)
    B("banner-08", "08", "Classes and Constructors",
      "Bundling state and behaviour into objects", ill_classes)
    B("banner-09", "09", "Inheritance and Polymorphism",
      "Sharing and specialising behaviour across types", ill_inheritance,
      accent=ACCENT2, accent2=PINK)
    B("banner-10", "10", "Static",
      "Shared state with lifetime beyond a block", ill_static,
      accent=ORANGE, accent2=ACCENT)
    B("banner-11", "11", "Namespaces and Constants",
      "Organising names and expressing immutability", ill_namespaces,
      accent=TEAL, accent2=GREEN)
    B("banner-12", "12", "Type Conversions and Smart Pointers",
      "Safe casting and automatic memory ownership", ill_conversions,
      accent=PINK, accent2=ACCENT2)
    B("banner-13", "13", "Operator Overloading and Conversions",
      "Giving your own types natural syntax", ill_operator_overload)
    B("banner-14", "14", "Templates and Headers",
      "Generic code and clean project structure", ill_templates_headers,
      accent=ACCENT2, accent2=ACCENT)
    B("banner-15", "15", "Preprocessor and Exception Handling",
      "Text-level transformations and error recovery", ill_preproc_exceptions,
      accent=RED, accent2=ORANGE)

    out["banner-intro"] = banner(
        "Introduction", "Why C++20 matters and how this book is organised",
        ill_intro, badge_kind="book")
    out["banner-author"] = banner(
        "About the Author", "The person behind the Quick Syntax Reference series",
        ill_author, badge_kind="person", accent=ACCENT2, accent2=ACCENT)
    out["banner-reviewer"] = banner(
        "About the Technical Reviewer",
        "The expert who checked this book for technical accuracy",
        ill_reviewer, badge_kind="check", accent=TEAL, accent2=ACCENT)
    return out


# ------------------------------------------------------ figure frames
def figure(w, h, accent=ACCENT, accent2=ACCENT2):
    s = Svg(w, h)
    s.defs.append(
        '<linearGradient id="fbg" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#ffffff"/>'
        '<stop offset="1" stop-color="#f7faff"/></linearGradient>')
    s.defs.append(
        '<filter id="fshadow" x="-20%" y="-20%" width="140%" height="140%">'
        '<feDropShadow dx="0" dy="4" stdDeviation="8" flood-color="#0f172a" '
        'flood-opacity="0.10"/></filter>')
    s.add('<rect width="%s" height="%s" fill="url(#fbg)"/>' % (w, h))
    s.add('<rect width="%s" height="6" fill="%s"/>' % (w, accent))
    s.add('<circle cx="%s" cy="%s" r="150" fill="%s" opacity="0.05"/>' % (w - 40, h - 20, accent2))
    return s


def header_chip(s, x, y, w, label, fill=ACCENT, tcolor="#fff", h=38, size=16):
    s.rect(x, y, w, h, rx=10, fill=fill)
    s.text(x + w / 2, y + h / 2 + 6, label, size=size, fill=tcolor, w=700,
           anchor="middle", mono=True)


def bullet(s, x, y, txt, color=GREEN, size=15, mark="check"):
    if mark == "check":
        s.add('<path d="M%d,%d l5,6 l9,-11" fill="none" stroke="%s" stroke-width="3" '
              'stroke-linecap="round" stroke-linejoin="round"/>' % (x, y - 5, color))
    else:
        s.circle(x + 6, y - 5, 5, color)
    s.text(x + 26, y, txt, size=size, fill=INK)


def code_card(s, x, y, w, h, title, lines, title_color=ACCENT, fill="#ffffff",
              stroke=BORDER, size=15, lh=28):
    s.rect(x, y, w, h, rx=12, fill=fill, stroke=stroke, sw=1.5)
    if title:
        s.rect(x, y, w, 40, rx=12, fill=CHIP)
        s.rect(x, y + 20, w, 20, fill=CHIP)
        s.line(x, y + 40, x + w, y + 40, stroke=stroke, sw=1.5)
        s.text(x + 16, y + 27, title, size=14, fill=title_color, w=700, mono=True)
        y += 40
    cy = y + 26
    for ln in lines:
        s.code(x + 16, cy, ln if isinstance(ln, list) else [(ln, INK)], size=size)
        cy += lh
    return cy


# ------------------------------------------------------ figures
def fig_compile_run():
    s = figure(1040, 360)
    xs = [40, 390, 740]
    # stage 1: source
    code_card(s, xs[0], 70, 260, 220, "main.cpp", [
        [("#include ", ACCENT2), ("<iostream>", GREEN)],
        [],
        [("int ", ACCENT), ("main", INK), ("() {", INK)],
        [("  std::cout << ", INK), ('"Hi"', GREEN), (";", INK)],
        [("}", INK)],
    ], size=15, lh=30)
    # stage 2: binary
    s.rect(xs[1], 70, 260, 220, rx=12, fill="#ffffff", stroke=BORDER, sw=1.5)
    s.rect(xs[1], 70, 260, 40, rx=12, fill=CHIP)
    s.rect(xs[1], 90, 260, 20, fill=CHIP)
    s.line(xs[1], 110, xs[1] + 260, 110, stroke=BORDER, sw=1.5)
    s.text(xs[1] + 16, 97, "MyApp", size=14, fill=ACCENT, w=700, mono=True)
    gcx, gcy = xs[1] + 130, 195
    s.circle(gcx, gcy, 46, "none", ACCENT, 8)
    s.add('<circle cx="%s" cy="%s" r="46" fill="none" stroke="%s" stroke-width="10" '
          'stroke-dasharray="10 8"/>' % (gcx, gcy, ACCENT))
    s.circle(gcx, gcy, 24, ACCENT)
    s.text(gcx, gcy + 6, "01", size=17, fill="#fff", w=800, anchor="middle",
           mono=True)
    s.text(xs[1] + 130, 268, "compiled executable", size=14, fill=MUTED,
           anchor="middle")
    # stage 3: console
    s.rect(xs[2], 70, 260, 220, rx=12, fill="#ffffff", stroke=BORDER, sw=1.5)
    s.rect(xs[2], 70, 260, 36, rx=12, fill="#f1f5f9")
    s.rect(xs[2], 90, 260, 16, fill="#f1f5f9")
    s.line(xs[2], 106, xs[2] + 260, 106, stroke=BORDER, sw=1)
    for i, c in enumerate(("#f87171", "#fbbf24", "#34d399")):
        s.circle(xs[2] + 22 + i * 18, 88, 5, c)
    s.code(xs[2] + 20, 148, [("$ ", GREEN), ("./MyApp", INK)], size=15)
    s.text(xs[2] + 20, 190, "Hi", size=20, fill=GREEN, w=700, mono=True)
    s.text(xs[2] + 20, 240, "stdout", size=13, fill=MUTED, mono=True)
    # arrows
    s.arrow(xs[0] + 264, 180, xs[1] - 8, 180, color=ACCENT, sw=2.5)
    s.text((xs[0] + 264 + xs[1] - 8) / 2, 164, "g++", size=15, fill=ACCENT,
           w=700, anchor="middle", mono=True)
    s.arrow(xs[1] + 264, 180, xs[2] - 8, 180, color=GREEN, sw=2.5)
    s.text((xs[1] + 264 + xs[2] - 8) / 2, 164, "run", size=15, fill=GREEN,
           w=700, anchor="middle")
    s.text(520, 336, "source  ->  compiler  ->  executable  ->  output",
           size=15, fill=MUTED, anchor="middle")
    return s


def fig_operators():
    s = figure(1040, 460)
    cats = [
        ("Arithmetic", "+  -  *  /  %", ACCENT),
        ("Relational", "==  !=  <  >  <=  >=", TEAL),
        ("Logical", "&&  ||  !", ACCENT2),
        ("Assignment", "=  +=  -=  *=  /=", ORANGE),
        ("Bitwise", "&  |  ^  ~  <<  >>", PINK),
        ("Increment / Other", "++  --  ?:  sizeof", GREEN),
    ]
    for i, (name, ops, color) in enumerate(cats):
        col, row = i % 3, i // 3
        x = 40 + col * 330
        y = 30 + row * 210
        s.rect(x, y, 300, 180, rx=14, fill="#ffffff", stroke=BORDER, sw=1.5,
               extra=' filter="url(#fshadow)"')
        s.rect(x, y, 300, 8, rx=4, fill=color)
        s.text(x + 20, y + 48, name, size=18, fill=INK, w=700)
        # chips, wrapping
        cx, cy = x + 20, y + 70
        for op in ops.split("  "):
            w = len(op) * 11 + 24
            if cx + w > x + 280:
                cx = x + 20
                cy += 44
            s.rect(cx, cy, w, 36, rx=8, fill=CHIP)
            s.text(cx + w / 2, cy + 25, op, size=16, fill=color, w=700,
                   anchor="middle", mono=True)
            cx += w + 10
    s.text(520, 448, "operators transform the values of operands",
           size=15, fill=MUTED, anchor="middle")
    return s


def fig_loops():
    s = figure(1040, 440)
    cols = [
        ("while", ACCENT, [
            [("while ", ACCENT), ("(i < 10) {", INK)],
            [("  ++i;", INK)],
            [("}", INK)],
        ], ["check", "run", "repeat"]),
        ("for", TEAL, [
            [("for ", TEAL), ("(int i = 0; i < 10; ++i) {", INK)],
            [("  work(i);", INK)],
            [("}", INK)],
        ], ["init", "check", "body", "step"]),
        ("do-while", ACCENT2, [
            [("do ", ACCENT2), ("{", INK)],
            [("  work();", INK)],
            [("} while ", ACCENT2), ("(ok);", INK)],
        ], ["run", "check", "repeat"]),
    ]
    for i, (name, color, lines, steps) in enumerate(cols):
        x = 40 + i * 330
        header_chip(s, x, 30, 300, name, fill=color)
        code_card(s, x, 84, 300, 140, None, lines, size=15, lh=32)
        # step chain
        n = len(steps)
        total = sum(len(st) * 10 + 24 for st in steps) + (n - 1) * 34
        sx = x + (300 - total) / 2
        y = 278
        for j, st in enumerate(steps):
            w = len(st) * 10 + 24
            s.rect(sx, y, w, 38, rx=19, fill=CHIP, stroke=color, sw=1.5)
            s.text(sx + w / 2, y + 26, st, size=14, fill=color, w=700,
                   anchor="middle", mono=True)
            if j < n - 1:
                s.arrow(sx + w + 4, y + 19, sx + w + 30, y + 19, color=color, sw=2)
            sx += w + 34
        # loop-back hint
        s.path_arrow("M%d,%d C%d,%d %d,%d %d,%d" % (
            x + 264, y + 44, x + 300, y + 90, x + 40, y + 90, x + 36, y + 44),
            color=color, sw=1.6, dash="5 5")
        s.text(x + 150, y + 96, "repeats until the condition fails",
               size=13, fill=MUTED, anchor="middle")
    s.text(520, 420, "every loop: test the condition, run the body, repeat",
           size=15, fill=MUTED, anchor="middle")
    return s


def fig_strings():
    s = figure(1040, 430, accent=TEAL, accent2=ACCENT)
    # string object
    s.rect(60, 50, 330, 170, rx=14, fill="#ffffff", stroke=TEAL, sw=2)
    s.rect(60, 50, 330, 44, rx=14, fill="#ecfdf5")
    s.rect(60, 74, 330, 20, fill="#ecfdf5")
    s.line(60, 94, 390, 94, stroke=TEAL, sw=1.5)
    s.text(80, 79, "std::string  s = \"Hello\"", size=15, fill=TEAL, w=700, mono=True)
    fields = [("data", "char*  ->"), ("size", "5"), ("capacity", "15")]
    for i, (k, v) in enumerate(fields):
        y = 126 + i * 32
        s.text(84, y, k, size=15, fill=MUTED, mono=True)
        s.text(190, y, v, size=15, fill=INK, w=600, mono=True)
    # buffer
    cells = ["H", "e", "l", "l", "o", "\\0"]
    bx, by, cw = 540, 236, 66
    s.text(bx, 216, "underlying char buffer", size=15, fill=INK, w=600)
    for i, ch in enumerate(cells):
        x = bx + i * cw
        last = i == len(cells) - 1
        s.rect(x, by, cw - 4, 64, rx=8, fill="#ecfdf5" if not last else CHIP2,
               stroke=TEAL if not last else LINE, sw=1.5)
        s.text(x + (cw - 4) / 2, by + 40, ch, size=20, fill=TEAL if not last else MUTED,
               w=700, anchor="middle", mono=True)
        s.text(x + (cw - 4) / 2, by + 88, str(i), size=13, fill=MUTED,
               anchor="middle", mono=True)
    # pointer arrow from data field to buffer
    s.path_arrow("M396,130 C470,130 470,250 534,262", color=TEAL, sw=2.5)
    s.text(452, 156, "data()", size=14, fill=TEAL, w=700, mono=True)
    # notes
    s.rect(60, 262, 330, 116, rx=12, fill="#f8fafc", stroke=BORDER, sw=1.5)
    bullet(s, 84, 296, "size() tracks the length", color=TEAL, size=14)
    bullet(s, 84, 330, "grows automatically", color=TEAL, size=14)
    bullet(s, 84, 364, "C strings end with \\0", color=MUTED, size=14, mark="dot")
    s.text(770, 366, "std::string manages memory for you",
           size=15, fill=MUTED, anchor="middle")
    return s


def fig_references():
    s = figure(1040, 400, accent=TEAL, accent2=ACCENT)
    s.text(80, 60, "one object, two names", size=17, fill=INK, w=700)
    # memory cells
    s.rect(120, 90, 260, 84, rx=12, fill="#ffffff", stroke=ACCENT, sw=2)
    s.text(144, 126, "int a = 5", size=19, fill=INK, w=700, mono=True)
    s.text(144, 156, "@0x6ffd44", size=14, fill=MUTED, mono=True)
    s.rect(120, 240, 260, 84, rx=12, fill="#ffffff", stroke=TEAL, sw=2)
    s.text(144, 276, "int& b = a", size=19, fill=TEAL, w=700, mono=True)
    s.text(144, 306, "@0x6ffd44  (same)", size=14, fill=MUTED, mono=True)
    s.path_arrow("M116,282 C60,282 60,132 116,132", color=TEAL, sw=2.5)
    s.text(56, 214, "alias", size=14, fill=TEAL, w=700, anchor="middle")
    # right notes
    s.rect(470, 90, 500, 234, rx=14, fill="#f8fafc", stroke=BORDER, sw=1.5)
    s.text(500, 130, "int& b = a;", size=17, fill=TEAL, w=700, mono=True)
    bullet(s, 500, 176, "no copy is made - one object, two names", size=15)
    bullet(s, 500, 220, "must be initialised when declared", size=15)
    bullet(s, 500, 264, "cannot be reseated to another object", size=15)
    bullet(s, 500, 308, "use const int& for read-only parameters", size=15,
           color=ACCENT)
    return s


def fig_struct_union():
    s = figure(1040, 440)
    # ---- struct panel
    s.rect(40, 40, 460, 360, rx=16, fill="#ffffff", stroke=BORDER, sw=1.5)
    header_chip(s, 64, 64, 130, "struct", fill=ACCENT)
    s.text(64, 140, "members stored sequentially", size=15, fill=MUTED)
    segs = [("int x", ACCENT, "#dbeafe"), ("float y", TEAL, "#ccfbf1"),
            ("char z", ORANGE, "#ffedd5")]
    for i, (lbl, c, f) in enumerate(segs):
        x = 64 + i * 140
        s.rect(x, 166, 140, 64, rx=0 if i else 8, fill=f, stroke=c, sw=1.5)
        s.text(x + 70, 205, lbl, size=15, fill=c, w=700, anchor="middle", mono=True)
        s.arrow(x + 70, 234, x + 70, 268, color=c, sw=2)
        s.text(x + 70, 292, "+%d B" % (i * 4), size=13, fill=MUTED,
               anchor="middle", mono=True)
    s.rect(64, 316, 412, 56, rx=10, fill=CHIP2)
    s.text(270, 350, "each member has its own address", size=15, fill=INK,
           anchor="middle")
    # ---- union panel
    s.rect(540, 40, 460, 360, rx=16, fill="#ffffff", stroke=BORDER, sw=1.5)
    header_chip(s, 564, 64, 130, "union", fill=ACCENT2)
    s.text(564, 140, "all members share one address", size=15, fill=MUTED)
    bars = [("int x", ACCENT, 280), ("float y", TEAL, 280), ("char z", ORANGE, 76)]
    for i, (lbl, c, bw) in enumerate(bars):
        y = 166 + i * 52
        s.rect(564, y, bw, 44, rx=8, fill=c, op=0.45)
        s.rect(564, y, bw, 44, rx=8, fill="none", stroke=c, sw=1.5)
        s.text(576, y + 29, lbl, size=14, fill=c, w=700, mono=True)
    s.arrow(564, 322, 564, 350, color=ACCENT2, sw=2)
    s.text(590, 344, "offset 0 for every member", size=15, fill=ACCENT2, w=600)
    s.rect(564, 360, 412, 24, rx=6, fill=CHIP)
    s.text(770, 378, "writing one member overwrites the others",
           size=14, fill=ACCENT2, anchor="middle")
    return s


def fig_constructors():
    s = figure(1040, 380, accent=ACCENT2, accent2=ACCENT)
    # class
    code_card(s, 50, 50, 300, 250, "class Vec", [
        [("private:", RED)],
        [("  double x, y;", INK)],
        [],
        [("public:", GREEN)],
        [("  Vec(double a,", INK)],
        [("         double b);", INK)],
    ], size=15, lh=30)
    s.text(200, 336, "the declaration", size=15, fill=MUTED, anchor="middle")
    # arrow with gear
    s.arrow(358, 170, 452, 170, color=ACCENT2, sw=2.5)
    s.circle(405, 170, 24, "#ffffff", ACCENT2, 3)
    s.add('<circle cx="405" cy="170" r="24" fill="none" stroke="%s" stroke-width="7" '
          'stroke-dasharray="7 6"/>' % ACCENT2)
    s.text(405, 216, "construct", size=14, fill=ACCENT2, w=700, anchor="middle")
    # object
    code_card(s, 460, 50, 300, 250, "Vec v {1.0, 2.0};", [
        [("x = ", INK), ("1.0", GREEN)],
        [("y = ", INK), ("2.0", GREEN)],
        [],
        [("fully initialised", GREEN)],
    ], title_color=TEAL, size=16, lh=32)
    s.text(610, 336, "the object, ready to use", size=15, fill=MUTED,
           anchor="middle")
    # notes
    s.rect(790, 50, 210, 250, rx=14, fill="#f8fafc", stroke=BORDER, sw=1.5)
    s.text(814, 88, "constructor", size=16, fill=ACCENT2, w=700, mono=True)
    bullet(s, 814, 130, "runs at creation", color=ACCENT2, size=14)
    bullet(s, 814, 174, "sets initial state", color=ACCENT2, size=14)
    bullet(s, 814, 218, "no return type", color=ACCENT2, size=14)
    bullet(s, 814, 262, "may be overloaded", color=ACCENT2, size=14)
    return s


def fig_overriding():
    s = figure(1040, 470, accent=ACCENT2, accent2=ACCENT)
    # base class
    code_card(s, 50, 40, 420, 160, "class Base", [
        [("virtual ", ACCENT2), ("void speak();", INK)],
    ], size=16)
    s.rect(50, 220, 420, 96, rx=12, fill="#f8fafc", stroke=BORDER, sw=1.5,
           extra=' stroke-dasharray="6 4"')
    s.text(74, 252, "vtable", size=14, fill=MUTED, w=700, mono=True)
    s.code(74, 286, [("speak()  ->  ", INK), ("Base::speak", ACCENT2)], size=16)
    s.text(260, 350, "the base version", size=15, fill=MUTED, anchor="middle")
    # derived class
    code_card(s, 570, 40, 420, 160, "class Derived : public Base", [
        [("void ", TEAL), ("speak() ", TEAL), ("override", ORANGE), (";", INK)],
    ], title_color=TEAL, size=16)
    s.rect(570, 220, 420, 96, rx=12, fill="#f0fdf4", stroke=GREEN, sw=1.5)
    s.text(594, 252, "vtable", size=14, fill=GREEN, w=700, mono=True)
    s.code(594, 286, [("speak()  ->  ", INK), ("Derived::speak", GREEN)], size=16)
    s.text(780, 350, "the overridden version", size=15, fill=MUTED,
           anchor="middle")
    # inherits arrow
    s.arrow(474, 120, 566, 120, color=ACCENT, sw=2.5)
    s.text(520, 104, "inherits", size=14, fill=ACCENT, w=700, anchor="middle")
    # dispatch chain
    s.rect(70, 390, 900, 56, rx=12, fill=CHIP)
    chain = [("Base* p = &d;", INK), ("p->speak();", INK),
             ("runs Derived::speak", GREEN)]
    x = 100
    for i, (t, c) in enumerate(chain):
        w = len(t) * 9.6 + 20
        s.rect(x, 401, w, 34, rx=8, fill="#ffffff", stroke=BORDER, sw=1)
        s.text(x + w / 2, 424, t, size=15, fill=c, w=600, anchor="middle", mono=True)
        x += w
        if i < 2:
            s.arrow(x + 6, 418, x + 34, 418, color=ACCENT, sw=2)
            x += 40
    s.text(520, 372, "virtual dispatch: the call is resolved from the object's type",
           size=15, fill=MUTED, anchor="middle")
    return s


def fig_access():
    s = figure(1040, 430)
    # class box with three bands
    s.rect(60, 40, 400, 350, rx=16, fill="#ffffff", stroke=ACCENT, sw=2)
    bands = [
        ("public", GREEN, "#dcfce7", 40, 130, ["name()", "reset()"]),
        ("protected", AMBER, "#fef3c7", 170, 90, ["id_"]),
        ("private", RED, "#fee2e2", 260, 130, ["x_", "y_"]),
    ]
    for lbl, c, f, y, hgt, members in bands:
        s.rect(60, y, 400, hgt, rx=0, fill=f, op=0.6)
        s.text(84, y + 36, lbl, size=17, fill=c, w=700, mono=True)
        # lock
        s.rect(410, y + 22, 26, 20, rx=4, fill=c)
        s.add('<path d="M416,%d v-8 a7,7 0 0 1 14,0 v8" fill="none" stroke="%s" '
              'stroke-width="4"/>' % (y + 22, c))
        for i, m in enumerate(members):
            s.text(96, y + 72 + i * 30, m, size=16, fill=INK, mono=True)
    s.rect(60, 40, 400, 350, rx=16, fill="none", stroke=ACCENT, sw=2)
    s.line(60, 170, 460, 170, stroke=BORDER, sw=2)
    s.line(60, 260, 460, 260, stroke=BORDER, sw=2)
    s.text(260, 418, "who can reach each band?", size=15, fill=MUTED,
           anchor="middle")
    # right: legend table
    rows = [
        ("public", GREEN, "any code outside the class"),
        ("protected", AMBER, "the class itself and its derived classes"),
        ("private", RED, "the class itself only"),
    ]
    s.rect(520, 70, 460, 260, rx=14, fill="#ffffff", stroke=BORDER, sw=1.5,
           extra=' filter="url(#fshadow)"')
    for i, (lbl, c, desc) in enumerate(rows):
        y = 118 + i * 76
        s.rect(548, y - 26, 130, 40, rx=8, fill=c, op=0.15)
        s.text(613, y, lbl, size=16, fill=c, w=700, anchor="middle", mono=True)
        s.text(700, y, desc, size=15, fill=INK)
        if i < 2:
            s.line(548, y + 24, 952, y + 24, stroke=BORDER, sw=1)
    s.text(750, 376, "default: class -> private, struct -> public",
           size=15, fill=MUTED, anchor="middle")
    return s


def fig_constants():
    s = figure(1040, 400, accent=AMBER, accent2=ACCENT2)
    # const card
    s.rect(40, 40, 470, 300, rx=16, fill="#ffffff", stroke=BORDER, sw=1.5,
           extra=' filter="url(#fshadow)"')
    header_chip(s, 64, 64, 130, "const", fill=AMBER)
    s.rect(380, 58, 34, 26, rx=5, fill=AMBER)
    s.add('<path d="M389,58 v-9 a8,8 0 0 1 16,0 v9" fill="none" stroke="%s" '
          'stroke-width="5"/>' % AMBER)
    s.code(64, 146, [("const ", AMBER), ("int x = 5;", INK)], size=19)
    bullet(s, 64, 196, "value fixed after initialisation", color=AMBER, size=15)
    bullet(s, 64, 240, "cannot be assigned later", color=AMBER, size=15)
    bullet(s, 64, 284, "may be computed at run time", color=AMBER, size=15)
    s.text(64, 324, "read-only value", size=14, fill=MUTED)
    # constexpr card
    s.rect(530, 40, 470, 300, rx=16, fill="#ffffff", stroke=BORDER, sw=1.5,
           extra=' filter="url(#fshadow)"')
    header_chip(s, 554, 64, 170, "constexpr", fill=ACCENT2)
    s.circle(962, 74, 16, "none", ACCENT2, 4)
    s.line(962, 74, 962, 64, stroke=ACCENT2, sw=3)
    s.line(962, 74, 970, 78, stroke=ACCENT2, sw=3)
    s.code(554, 146, [("constexpr ", ACCENT2), ("int sq(int n) {", INK)], size=17)
    s.code(554, 176, [("  return n * n;", INK)], size=17)
    s.code(554, 206, [("}", INK)], size=17)
    bullet(s, 554, 250, "evaluated at compile time", color=ACCENT2, size=15)
    bullet(s, 554, 290, "usable where constants are required:", color=ACCENT2,
           size=15)
    s.code(580, 324, [("int a[sq(4)];  // 16 slots", GREEN)], size=16)
    s.text(520, 382, "const expresses immutability; constexpr adds compile-time "
                     "evaluation", size=15, fill=MUTED, anchor="middle")
    return s


def fig_smart_pointers():
    s = figure(1040, 430, accent=PINK, accent2=ACCENT2)
    panels = [
        ("unique_ptr", PINK, "#fdf4ff", 30, "exactly 1 owner"),
        ("shared_ptr", ACCENT, CHIP, 365, "owners are counted"),
        ("weak_ptr", MUTED, CHIP2, 700, "observes, does not own"),
    ]
    for name, c, f, x, note in panels:
        s.rect(x, 40, 310, 340, rx=16, fill="#ffffff", stroke=BORDER, sw=1.5)
        header_chip(s, x + 24, 64, 150, name, fill=c)
        # owner chips
        if name == "unique_ptr":
            s.rect(x + 40, 132, 230, 40, rx=8, fill=f, stroke=c, sw=1.5)
            s.text(x + 155, 158, "unique_ptr<T> p", size=15, fill=c, w=600,
                   anchor="middle", mono=True)
            s.arrow(x + 155, 176, x + 155, 226, color=c, sw=2.5)
            s.text(x + 178, 206, "owns", size=13, fill=c, w=600)
        elif name == "shared_ptr":
            s.rect(x + 40, 118, 100, 38, rx=8, fill=f, stroke=c, sw=1.5)
            s.text(x + 90, 143, "sp1", size=15, fill=c, w=600,
                   anchor="middle", mono=True)
            s.rect(x + 170, 118, 100, 38, rx=8, fill=f, stroke=c, sw=1.5)
            s.text(x + 220, 143, "sp2", size=15, fill=c, w=600,
                   anchor="middle", mono=True)
            s.arrow(x + 90, 160, x + 128, 226, color=c, sw=2.5)
            s.arrow(x + 220, 160, x + 182, 226, color=c, sw=2.5)
        else:
            s.rect(x + 40, 132, 230, 40, rx=8, fill=f, stroke=LINE, sw=1.5)
            s.text(x + 155, 158, "weak_ptr<T> w", size=15, fill=MUTED, w=600,
                   anchor="middle", mono=True)
            s.arrow(x + 155, 176, x + 155, 226, color=MUTED, sw=2.5, dash="6 5")
            s.text(x + 178, 206, "links to", size=13, fill=MUTED, w=600)
        # object
        obj_fill = "#ffffff" if name != "weak_ptr" else "#f8fafc"
        s.rect(x + 90, 230, 130, 76, rx=12, fill=obj_fill, stroke=c, sw=2,
               extra=' stroke-dasharray="6 4"' if name == "weak_ptr" else "")
        s.text(x + 155, 276, "Object", size=17, fill=INK, w=700,
               anchor="middle", mono=True)
        if name == "shared_ptr":
            s.circle(x + 226, 230, 18, c)
            s.text(x + 226, 236, "2", size=16, fill="#fff", w=700,
                   anchor="middle", mono=True)
        if name == "unique_ptr":
            # struck-through copy attempt
            s.rect(x + 40, 304, 230, 34, rx=8, fill=CHIP2)
            s.text(x + 155, 327, "p2 = p;   // error", size=14, fill=MUTED,
                   anchor="middle", mono=True)
            s.line(x + 66, 322, x + 244, 322, stroke=RED, sw=2.5)
            s.text(x + 155, 366, note, size=14, fill=MUTED, anchor="middle")
        else:
            s.text(x + 155, 347, note, size=14, fill=MUTED, anchor="middle")
    s.text(520, 424, "the last owner frees the object - no leaks, no double delete",
           size=15, fill=MUTED, anchor="middle")
    return s


def fig_conversions():
    s = figure(1040, 400, accent=AMBER, accent2=ACCENT)
    # implicit row
    s.rect(40, 40, 960, 150, rx=14, fill="#ffffff", stroke=BORDER, sw=1.5)
    header_chip(s, 64, 62, 230, "implicit conversion", fill=AMBER, size=15)
    s.rect(90, 122, 110, 44, rx=8, fill=CHIP, stroke=ACCENT, sw=1.5)
    s.text(145, 151, "int i", size=16, fill=ACCENT, w=700, anchor="middle", mono=True)
    s.arrow(206, 144, 322, 144, color=AMBER, sw=2.5)
    s.text(264, 130, "automatic", size=13, fill=AMBER, w=600, anchor="middle")
    s.rect(326, 122, 130, 44, rx=8, fill="#ffffff", stroke=BORDER, sw=1.5)
    s.text(391, 151, "double d", size=16, fill=INK, w=600, anchor="middle", mono=True)
    bullet(s, 510, 140, "widening like int -> double is safe", color=GREEN, size=15)
    bullet(s, 510, 176, "narrowing like double -> int may lose data", color=RED,
           size=15)
    # explicit row
    s.rect(40, 220, 960, 150, rx=14, fill="#ffffff", stroke=BORDER, sw=1.5)
    header_chip(s, 64, 242, 230, "explicit cast", fill=ACCENT, size=15)
    s.rect(90, 302, 110, 44, rx=8, fill=CHIP, stroke=ACCENT, sw=1.5)
    s.text(145, 331, "int i", size=16, fill=ACCENT, w=700, anchor="middle", mono=True)
    s.arrow(206, 324, 322, 324, color=ACCENT, sw=2.5)
    s.text(264, 310, "static_cast", size=13, fill=ACCENT, w=600,
           anchor="middle", mono=True)
    s.rect(326, 302, 130, 44, rx=8, fill="#ffffff", stroke=BORDER, sw=1.5)
    s.text(391, 331, "double d", size=16, fill=INK, w=600, anchor="middle", mono=True)
    s.code(510, 322, [("double d = static_cast<double>(i);", INK)], size=17)
    bullet(s, 510, 356, "intent is explicit and checked by the compiler",
           color=GREEN, size=15)
    s.text(520, 394, "prefer static_cast over C-style casts - they are searchable "
                     "and type-safe", size=15, fill=MUTED, anchor="middle")
    return s


def fig_headers():
    s = figure(1040, 430, accent=TEAL, accent2=ACCENT)
    def file_card(x, name, lines, footer, fcolor):
        s.rect(x, 60, 280, 250, rx=12, fill="#ffffff", stroke=BORDER, sw=1.5,
               extra=' filter="url(#fshadow)"')
        # folded corner
        s.add('<path d="M%d,60 h206 l74,74 v166 a12,12 0 0 1 -12,12 H%d a12,12 0 0 1 '
              '-12,-12 V72 a12,12 0 0 1 12,-12 z" fill="#ffffff" stroke="%s" '
              'stroke-width="1.5"/>' % (x + 68, x, BORDER))
        s.add('<path d="M%d,60 l74,74 h-62 a12,12 0 0 1 -12,-12 z" fill="%s" '
              'opacity="0.5"/>' % (x + 274, fcolor))
        s.text(x + 20, 118, name, size=16, fill=fcolor, w=700, mono=True)
        s.line(x + 20, 134, x + 260, 134, stroke=BORDER, sw=1)
        cy = 166
        for ln in lines:
            s.code(x + 20, cy, ln if isinstance(ln, list) else [(ln, INK)], size=14)
            cy += 26
        s.rect(x + 20, 274, 240, 26, rx=6, fill=CHIP2)
        s.text(x + 140, 293, footer, size=13, fill=MUTED, anchor="middle")
    file_card(30, "Calculator.h", [
        [("#pragma once", GREEN)],
        [("int add(int a,", ACCENT)],
        [("       int b);", ACCENT)],
    ], "declarations", TEAL)
    file_card(380, "Calculator.cpp", [
        [('#include "Calculator.h"', ACCENT2)],
        [("int add(int a, int b) {", INK)],
        [("  return a + b;", INK)],
    ], "definitions", ACCENT2)
    file_card(730, "main.cpp", [
        [('#include "Calculator.h"', ACCENT2)],
        [("int main() {", INK)],
        [("  add(2, 3);", INK)],
    ], "uses the API", ACCENT)
    # include elbows: header -> main, cpp -> main
    s.path_arrow("M170,318 V376 H870 V316", color=ACCENT2, sw=2.5)
    s.path_arrow("M520,318 V350 H940 V316", color=ACCENT2, sw=2, dash="7 5")
    s.text(520, 404, '#include "Calculator.h" pastes declarations - the include '
           'guard keeps headers single-included', size=14, fill=ACCENT2,
           anchor="middle")
    # include guard shield on header
    s.add('<path d="M268,20 l26,10 v20 c0,14 -11,24 -26,30 c-15,-6 -26,-16 -26,-30 '
          'V30 z" fill="%s" opacity="0.9"/>' % TEAL)
    s.add('<path d="M256,48 l8,8 l14,-16" fill="none" stroke="#fff" '
          'stroke-width="4" stroke-linecap="round"/>')
    return s


def fig_exceptions():
    s = figure(1040, 440, accent=RED, accent2=ACCENT)
    # try block
    code_card(s, 50, 56, 400, 260, "try", [
        [("load_file(path);", INK)],
        [("parse(data);", INK)],
        [],
        [("throw ", RED),
         ('std::runtime_error', INK), ("(", RED)],
        [('   "bad data");', RED)],
    ], title_color=ACCENT, size=16, lh=32)
    s.text(250, 352, "the risky work happens here", size=15, fill=MUTED,
           anchor="middle")
    # throw arrow
    s.path_arrow("M456,150 C510,150 510,120 560,120", color=RED, sw=3)
    s.text(506, 108, "throw", size=16, fill=RED, w=700, anchor="middle", mono=True)
    # catch cards
    s.rect(570, 56, 420, 120, rx=12, fill="#ffffff", stroke=GREEN, sw=2)
    s.code(594, 92, [("catch ", GREEN), ("(const std::exception& e) {", INK)], size=15)
    s.code(594, 124, [("  log(e.what());", INK)], size=15)
    s.code(594, 156, [("}", GREEN)], size=15)
    s.rect(570, 216, 420, 120, rx=12, fill="#ffffff", stroke=LINE, sw=2)
    s.code(594, 252, [("catch ", MUTED), ("(...) {", INK)], size=15)
    s.code(594, 284, [("  fallback();", INK)], size=15)
    s.code(594, 316, [("}", MUTED)], size=15)
    s.arrow(566, 158, 570, 158, color=GREEN, sw=2)
    s.path_arrow("M566,140 C566,190 560,190 566,260", color=MUTED, sw=2, dash="6 5")
    s.text(494, 210, "first match wins", size=14, fill=RED, w=600, anchor="middle")
    s.text(250, 388, "RAII cleans up along the way", size=15, fill=MUTED,
           anchor="middle")
    s.text(640, 418, "stack unwinds until a handler matches the thrown type",
           size=16, fill=MUTED, anchor="middle")
    return s


def fig_enum_map():
    s = figure(1040, 380, accent=TEAL, accent2=ACCENT)
    code_card(s, 60, 50, 380, 260, "enum class Color", [
        [("{", INK)],
        [("  red,   ", INK), ("// 0", GREEN)],
        [("  green, ", INK), ("// 1", GREEN)],
        [("  blue   ", INK), ("// 2", GREEN)],
        [("};", INK)],
    ], title_color=TEAL, size=18, lh=36)
    # arrows from enumerator lines to value cells
    ys = [176, 212, 248]
    for i, y in enumerate(ys):
        s.path_arrow("M446,%d C520,%d 540,%d 616,%d" % (y, y, 116 + i * 84,
                                                       116 + i * 84),
                     color=TEAL, sw=2)
    # value cells
    for i, (name, c) in enumerate((("Color::red", "#fee2e2"),
                                   ("Color::green", "#dcfce7"),
                                   ("Color::blue", "#dbeafe"))):
        y = 76 + i * 84
        s.rect(624, y, 340, 64, rx=10, fill="#ffffff", stroke=BORDER, sw=1.5)
        s.rect(640, y + 14, 64, 36, rx=8, fill=c)
        s.text(672, y + 40, str(i), size=19, fill=INK, w=700,
               anchor="middle", mono=True)
        s.text(724, y + 40, name, size=18, fill=INK, w=600, mono=True)
    s.rect(624, 328, 340, 36, rx=8, fill=CHIP)
    s.text(794, 352, "underlying type: int", size=15, fill=ACCENT, w=600,
           anchor="middle", mono=True)
    s.text(250, 352, "named constants", size=15, fill=MUTED, anchor="middle")
    return s


def fig_struct_layout():
    s = figure(1040, 340, accent=ACCENT, accent2=TEAL)
    s.code(60, 52, [("struct Pixel { ", INK), ("int", ACCENT), (" x; ",
                    INK), ("float", TEAL), (" y; ", INK), ("char", ORANGE),
                    (" z; };", INK)], size=18)
    segs = [("int x", ACCENT, "#dbeafe", 4), ("float y", TEAL, "#ccfbf1", 4),
            ("char z", ORANGE, "#ffedd5", 1), ("padding", MUTED, "#f1f5f9", 1)]
    cw, x0, y0 = 76, 200, 130
    x = x0
    for lbl, c, f, nb in segs:
        w = cw * nb
        s.rect(x, y0, w, 66, fill=f, stroke=c, sw=1.5)
        s.text(x + w / 2, y0 + 40, lbl, size=14, fill=c, w=700,
               anchor="middle", mono=True)
        # bracket above
        s.line(x, y0 - 14, x + w, y0 - 14, stroke=c, sw=2)
        s.line(x, y0 - 14, x, y0 - 6, stroke=c, sw=2)
        s.line(x + w, y0 - 14, x + w, y0 - 6, stroke=c, sw=2)
        s.text(x + w / 2, y0 - 24, "%d byte%s" % (nb, "" if nb == 1 else "s"),
               size=13, fill=c, w=600, anchor="middle")
        x += w
    # byte offsets
    total = x - x0
    for i in range(int(total / cw)):
        s.text(x0 + i * cw + cw / 2, y0 + 92, str(i), size=14, fill=MUTED,
               anchor="middle", mono=True)
    s.arrow(x0, y0 + 118, x0 + total, y0 + 118, color=ACCENT, sw=2, both=True)
    s.text(x0 + total / 2, y0 + 146, "contiguous memory - addresses increase to "
           "the right", size=15, fill=MUTED, anchor="middle")
    s.rect(60, 130, 120, 66, rx=10, fill=CHIP)
    s.text(120, 170, "offset 0", size=15, fill=ACCENT, w=700,
           anchor="middle", mono=True)
    return s


def fig_union_layout():
    s = figure(1040, 380, accent=ACCENT2, accent2=ACCENT)
    s.code(60, 52, [("union Value { ", INK), ("int", ACCENT), (" i;  ", INK),
                    ("float", TEAL), (" f;  ", INK), ("char", ORANGE),
                    (" c; };", INK)], size=18)
    # info card, bottom-left
    s.rect(56, 120, 200, 116, rx=12, fill="#f8fafc", stroke=BORDER, sw=1.5)
    s.text(156, 156, "one region,", size=16, fill=INK, w=600, anchor="middle")
    s.text(156, 184, "many names", size=16, fill=INK, w=600, anchor="middle")
    s.text(156, 214, "size = largest member", size=13, fill=MUTED,
           anchor="middle")
    # same-address spine
    s.text(292, 100, "same address", size=14, fill=ACCENT2, w=600,
           anchor="middle")
    s.arrow(292, 116, 292, 336, color=ACCENT2, sw=2)
    # overlapping member bars, all starting at offset 0
    cw, x0 = 76, 320
    bars = [("int i", ACCENT, 4), ("float f", TEAL, 4), ("char c", ORANGE, 1)]
    for i, (lbl, c, nb) in enumerate(bars):
        y = 116 + i * 56
        w = cw * nb
        s.line(292, y + 22, x0, y + 22, stroke=c, sw=2)
        s.rect(x0, y, w, 44, rx=8, fill=c, op=0.4)
        s.rect(x0, y, w, 44, rx=8, fill="none", stroke=c, sw=2)
        s.text(x0 + 14, y + 29, lbl, size=15, fill=c, w=700, mono=True)
    # shared storage strip
    s.text(472, 330, "shared storage (4 bytes)", size=14, fill=ACCENT2,
           w=600, anchor="middle")
    for i in range(4):
        s.rect(x0 + i * cw, 340, cw, 32, fill=CHIP, stroke=ACCENT2, sw=1.5)
        s.text(x0 + i * cw + cw / 2, 362, str(i), size=14, fill=MUTED,
               anchor="middle", mono=True)
    s.text(650, 300, "all members start at offset 0 - writing one overwrites "
           "the others", size=15, fill=MUTED, anchor="middle")
    return s


# ------------------------------------------------------------------ main
def main():
    OUT.mkdir(parents=True, exist_ok=True)
    images = {}
    images["cover"] = cover()
    images.update(chapter_banners())
    images["fig-compile-run"] = fig_compile_run()
    images["fig-operators"] = fig_operators()
    images["fig-loops"] = fig_loops()
    images["fig-strings"] = fig_strings()
    images["fig-references"] = fig_references()
    images["fig-struct-union"] = fig_struct_union()
    images["fig-constructors"] = fig_constructors()
    images["fig-overriding"] = fig_overriding()
    images["fig-access"] = fig_access()
    images["fig-constants"] = fig_constants()
    images["fig-smart-pointers"] = fig_smart_pointers()
    images["fig-conversions"] = fig_conversions()
    images["fig-headers"] = fig_headers()
    images["fig-exceptions"] = fig_exceptions()
    images["fig-enum-map"] = fig_enum_map()
    images["fig-struct-layout"] = fig_struct_layout()
    images["fig-union-layout"] = fig_union_layout()

    # Safety: this is the *legacy* generator for the book's original banners and
    # figures. Most SVGs in src/images/ are now maintained by hand, so never
    # overwrite a file whose contents differ -- and never create a file that is
    # not already there -- unless --force is given.
    force = "--force" in sys.argv[1:]
    written = skipped = 0
    for name, svg in images.items():
        path = OUT / (name + ".svg")
        rendered = svg.render()
        if not path.exists():
            if not force:
                print("SKIP %s (not in src/images yet; use --force to create)"
                      % path.name)
                skipped += 1
                continue
        elif path.read_text(encoding="utf-8") != rendered:
            if not force:
                print("SKIP %s (differs from generated output; use --force to overwrite)"
                      % path.name)
                skipped += 1
                continue
        path.write_text(rendered, encoding="utf-8")
        written += 1
        print("wrote %s" % path.name)
    print("%d images generated (%d written, %d skipped)"
          % (len(images), written, skipped))


if __name__ == "__main__":
    main()
