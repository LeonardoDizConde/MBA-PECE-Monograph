# Layout and typography

Where the visual choices live (`thesis-toolkit/latex/page-template.tex`) and why. Section numbers are from the
USP Guidelines, 5th edition. Back to the [index](README.md).

## Page (2.2)

| Item | Value |
| --- | --- |
| Paper | A4 |
| Text color | black (colors only in illustrations; links are black too) |
| Body text | 12 pt |
| Long quote, footnote, page number, caption, source | 10 to 11 pt |
| Margins (digital) | left and top 3 cm; right and bottom 2 cm |
| Line spacing | 1.5 in the text; single in long quotes, notes, references, captions, sources, cataloging card |
| Page number | top right, from the Introduction; sheets count from the title page (2.2.2) |

abntex2's default margins already match, so nothing is overridden. These rules are checked by tests on
the finished PDF: [tests and releases](16-tests-and-releases.md).

## Font

The guidelines name no font family. The base template uses Helvetica (a free, metric-compatible
stand-in for Arial); `pucsp/computer-science` uses Times. To change it, edit `thesis-toolkit/latex/packages.tex` (load the
font) and `thesis-toolkit/latex/page-template.tex` (`\familydefault`).

## Headings

Primary sections start on a new page and numbering is progressive up to the fifth level; the title
sits at the left, after the number (2.3). Sizes were reduced from abntex2's defaults to the 12 to 14 pt
range.

| Level | Style |
| --- | --- |
| 1 Chapter | about 14 pt, bold, capitals |
| 1.1 Section | bold |
| 1.1.1 Subsection | bold italic |
| 1.1.1.1 | normal |
| 1.1.1.1.1 | italic |

The hierarchy is visible at every level, and the table of contents repeats the same highlighting.
Unnumbered titles (ABSTRACT, CONTENTS, REFERENCES) are centered with the primary-section style.

## Captions (2.6 and 2.7)

Title above the figure or table, with label and number separated from the title by a long dash. The
"Fonte:" (source) and the optional "Legenda:" go below, in reduced size.

## Paragraphs

Base: first-line indent 1.3 cm and no extra space between paragraphs (the indent separates them).
1.3 cm is the canonical abntex2 model value: NBR 14724 and the guidelines fix neither the indent
nor the paragraph spacing. All templates use this default. Override preferences in a template's
`\templatesetup`, not in `page-template.tex`.

## Page number and cover title

The page number sits alone in the header, top right (top left on the verso, in `twoside`).
abntex2's default style also prints the chapter title on continuation pages, which the guidelines
do not ask for and which intrudes on the top margin; the toolkit does not print it. The cover and
title-page title is set in 14 pt bold, as in the Word models.
