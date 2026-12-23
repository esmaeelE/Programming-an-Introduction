# Introduction to Programming with C++ (mdBook)

This repository contains my beginner-friendly introduction to C++20 programming as an mdBook, aimed at CS students and newcomers to C++.

## Prerequisites

- [mdBook](https://rust-lang.github.io/mdBook/) (this project was built with `mdbook v0.5.4`)
- Python 3 (for utility scripts)

On Linux, you can install mdBook with Cargo:

```sh
cargo install mdbook
```

## Build and Preview

From the repository root:

```sh
mdbook serve
```

Then open the local URL printed by mdBook (usually `http://localhost:3000`).

To generate static HTML:

```sh
mdbook build
```

The generated site is written to `book/` (ignored by `.gitignore`).

## Build a PDF

To produce a single printable PDF of the whole book (`book.pdf`, 283 pages, ~7.5 MB):

```sh
./source/build_pdf.sh
```

This needs `pandoc` and `chromium` (mdBook is not required):

```sh
sudo apt install pandoc chromium
```

The script reads chapter order from `src/SUMMARY.md`, converts everything into one
self-contained HTML page (all SVG figures inlined), then prints it to PDF with
headless Chromium. Pass a path to write elsewhere:

```sh
./source/build_pdf.sh /tmp/my-book.pdf
```

Styling lives in `theme/pdf.css`. Alternatively, build the HTML with `mdbook build`
and use your browser's **Print → Save as PDF** on `book/index.html`; the print
stylesheet in `theme/custom.css` already hides the sidebar and navigation.

## Project Structure

- `book.toml` — mdBook configuration
- `src/` — markdown chapters and front matter
- `src/SUMMARY.md` — table of contents
- `src/index.md` — landing page
- `src/introduction.md` — history and technical background
- `src/01-…15-*.md` — the fifteen chapters
- `src/answers.md` — worked answers for all 75 exercises
- `src/glossary.md` — 75-term glossary, linked from its first use in each chapter
- `src/projects.md` — mini projects
- `src/images/` — 76 SVG cover/banners/figures
- `theme/` — custom CSS/JS
- `theme/pdf.css` — print/PDF styling used by `source/build_pdf.sh`
- `source/check_book.py` — basic content/structure checks
- `source/check_code_blocks.py` — compiles every complete C++ example with `g++ -std=c++20`
- `source/link_glossary.py` — links each glossary term at its first occurrence
- `source/gen_images.py` — legacy generator for the original 36 banners/figures
- `source/build_pdf.sh` — builds a single printable `book.pdf`
- `LICENSE` — CC BY-SA 4.0

## Utility Scripts

> **Note on images:** `src/images/*.svg` are maintained **by hand**, not by script.
> `source/gen_images.py` is the legacy generator that originally produced the book's
> banners and figures. It only knows **36 of the 76** images in `src/images/`, and it
> now refuses to touch anything that is not already an exact match: it will neither
> overwrite a file whose content differs nor create a file that is not there, unless
> you pass `--force`. You should not need it.

Run basic checks (SUMMARY targets, image refs, code fences, chapter structure):

```sh
python3 source/check_book.py
```

Compile every complete C++ example with `g++ -std=c++20`:

```sh
python3 source/check_code_blocks.py
```

A `cpp` fence is compiled when it has both `int main(` and an `#include`, which
means it is meant to stand on its own. Blocks without `#include` are continuation
fragments that rely on an earlier block. To exempt a block deliberately, put an
HTML comment directly above the fence (invisible to readers):

```markdown
<!-- check: skip: reason -->
```

Intentional error demos (a `// ... error` comment) and multi-file examples
(`#include "local.h"`) are skipped automatically.

Re-link the glossary after adding or renaming terms. It reads the anchors from
the built page, so `mdbook build` first, and it is idempotent — running it twice
changes nothing the second time:

```sh
mdbook build
python3 source/link_glossary.py
```

To verify without writing (exit 1 on a stale link, a dead anchor, or a link
placed inside a code fence, heading, image, or inline code):

```sh
python3 source/link_glossary.py --check
```

CI runs this check after building the book.

Build the printable PDF:

```sh
./source/build_pdf.sh
```

CI (`.github/workflows/ci.yml`) runs both content checks, builds the book with
mdBook, and on pushes to `main` deploys `book/` to GitHub Pages. In the repo
settings, set **Pages → Source** to **GitHub Actions** (once).

## Notes

- The `book/` directory is generated output; rebuild it after changing `src/`.
- Chapter 1 includes Linux/VS Code setup examples, but the C++ code in the book is generally portable.

## License

The book is licensed under [CC BY-SA 4.0](LICENSE) — share and adapt it freely,
including commercially, as long as you give credit and distribute derivative
works under the same license.
