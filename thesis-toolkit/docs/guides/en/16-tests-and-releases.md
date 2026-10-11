# Conformity tests and releases

Two tools to deliver safely: tests that measure the **finished PDF** against the ABNT rules, and a
pipeline that turns a [Git](https://git-scm.com/) tag into a compressed release. Back to the [index](README.md).

## Why test the PDF and not the code

You can write the right `.tex` and still get a wrong PDF: a margin overflows, [Ghostscript](https://www.ghostscript.com/) erases the
metadata, a title loses its bold. The test looks at what goes to the committee, and the same rule runs
at every build.

## When tests block and when they do not

| Where | Tests... | Why |
| --- | --- | --- |
| `make thesis:build:main`, `build:all` | do not run | building must be fast and always work |
| `make thesis:test:pdf` | run and show the report | you decide when to check |
| Thesis: Build PDF ([GitHub](https://github.com/), manual or on a pull request) | run and show the report, **without blocking** | the PDF is already in the artifact; a failed rule becomes a warning |
| Release (tag `v*`) | run and **block** | a published version must conform; if it fails, no release |

## Run the tests

```bash
make thesis:install:test     # once: pytest and PyMuPDF (needs Python)
make thesis:build:main       # builds the PDF in thesis/output/
make thesis:test:pdf         # tests the latest PDF of the template chosen in main.tex and prints the report
make thesis:test:pdf PDF=thesis/output/mine.pdf
make thesis:test:examples    # only rules that apply to any page, on the examples
make thesis:compose:test     # the same inside Docker Compose, nothing to install
```

## The report

The report (Markdown) shows a **summary table per suite**, each test as a **"given, when, then"**
sentence with the norm beside it, and the failure message in a collapsible section. On GitHub it
appears in the run summary and, on pull requests, **as a comment**; in the release, in the text and as
`TEST-REPORT.md`. The result file format is **[CTRF](https://ctrf.io/)** (simple JSON shared by many tools).

## What is checked

| Rule | Section | File |
| --- | --- | --- |
| A4 paper | 2.2 | `test_layout.py` |
| Margins: left and top 3 cm, right and bottom 2 cm | 2.2 | `test_layout.py` |
| Page number at top right | 2.2.2 | `test_layout.py` |
| Fonts embedded; no text under 10 pt; body at 12 pt | 2.2 | `test_layout.py` |
| 1.5 line spacing in the text | 2.2.1 | `test_layout.py` |
| Title and author kept in metadata | Ghostscript pitfall | `test_document.py` |
| Required elements present and in order (a template may omit some, `OMITS`) | 3.1 | `test_document.py` |
| Contents is the last front-matter element; abstracts have keywords | 3.1.2.1 | `test_document.py` |
| Title not all capitals; black text | 3.1.1.1, 2.2 | `test_document.py` |
| Front matter counted but unnumbered; text numbered without gaps | 2.2.2 | `test_document.py` |
| Chapters open a page in bold capitals; progressive numbering | 2.2.1, NBR 6024 | `test_document.py` |
| Every figure, table and box has a source | 2.6, 2.7 | `test_document.py` |

Known exception: the "APÊNDICES" and "ANEXOS" divider pages print no number (deviation from 2.2.2; the
test tolerates them explicitly until fixed). The tests are tested too: `test_checks_self.py` builds PDFs
with deliberately wrong margins and checks that the checks **reject** them.

## The toolkit's own tests (for maintainers)

The repository has a separate suite in `thesis-toolkit/tests/` (`python -m pytest thesis-toolkit/tests`):
template structure, [Python](https://www.python.org/) x shell parity (`setup`, `restore`, `update`, hooks), `.vscode` merging,
**the install scripts** (`setup-root` and `update`, in temporary projects: existing Makefile, own
`.vscode`, a `thesis/` that belongs to something else, no Python, dry-run, backup), `thesis.mk`, and
whether **every relative link in the `.md` files** points to a file that exists. The workflow
`.github/workflows/toolkit-ci.yml` (this repository only) runs [ruff](https://docs.astral.sh/ruff/), [shellcheck](https://www.shellcheck.net/), `check:versions` and
that suite on every push and pull request.

## Releases from a tag

```bash
git tag v1.0.0
git push origin v1.0.0
```

The same PDF workflow, `thesis-build-pdf.yml`, handles the `v*` tag: it runs in order and stops at the first error: **build** (PDF), **validate** (tests,
blocking) and **release**. The release carries `thesis-<tag>.zip` and `.tar.gz` (versioned source,
via `git archive`), the optimized PDF, `TEST-REPORT.md` and `ctrf.json`, and `SHA256SUMS`
(`sha256sum -c SHA256SUMS`). A tag with a hyphen (`v1.0.0-rc1`) becomes a pre-release. Best practices:
run `make thesis:test:pdf` before tagging; use semantic versions; never reuse a tag.
