# Why LaTeX, and when Word is enough

Summary: Word is faster to start. [LaTeX](https://www.latex-project.org/) is cheaper to finish. A thesis takes months and has strict
formatting rules, so the cost of finishing weighs more. Back to the [index](README.md).

## The idea in three sentences

1. In Word you write and format at the same time, with the mouse, and the file stores the visual
   result.
2. In LaTeX you write the content and declare the structure ("this is a chapter", "this is a
   figure"); the format comes from rules written once.
3. Changing a rule (margin, font, spacing) is one line in LaTeX. In Word it means reviewing the
   whole document, and one paragraph always stays different.

## Side by side

| Topic | Word | LaTeX (this repository) |
| --- | --- | --- |
| Starting | Open and write. No installation | Needs [Docker](https://www.docker.com/) and a first build that downloads a few GB |
| Learning curve | Low for plain text | Medium. The commands you use daily fit on a page |
| ABNT format | You apply styles without mistakes | Already done and checked against the norm |
| Consistency | Good only if you use styles; any manual tweak escapes | Total: the format is never hand-edited |
| Table of contents, lists, numbering | Automatic fields, but they break with misapplied styles | Always automatic and correct after each build |
| References and citations | Word source manager, limited ABNT style | [BibTeX](https://ctan.org/pkg/bibtex) with ABNT style; one entry serves many works |
| Equations | Own editor, fair | World reference in quality and control |
| Figures and tables | Drag and drop, fast | Code; slower for the first layout, reusable afterwards |
| Large document | Slow and unstable with many images and fields | Builds in seconds to minutes and does not corrupt |
| Versioning | Binary; comparing versions is hard | Plain text; [Git](https://git-scm.com/) shows every change line by line |
| Collaboration | Excellent comments and tracked changes | Good with Git; comment-based review is less friendly |
| Advisor review | Every advisor opens `.docx` | You deliver a PDF; adjustments become comments or issues |
| Reproducibility | Result changes with Word version and installed fonts | Same code gives the same PDF anywhere (Docker) |
| Automation | Fragile macros | A pipeline builds and validates the PDF on every tag |
| Cost | License | Free |
| Risk of losing work | Corrupted file, "final_v3_reviewed.docx" | Full history in Git |

## Where Word wins

- **First draft and collaborative review.** If your advisor wants to edit the file with tracked
  changes, Word is the natural tool.
- **Short, single documents.** A letter, a two-page report: LaTeX does not pay off.
- **Locked-down computers.** Word is already there. Even then there is a way out: the [GitHub](https://github.com/)
  pipeline builds without installing anything.
- **Free layout.** Posters and leaflets are easier in Word.

That is why the repository also ships [Word models](../../../templates/) with styles and automatic
fields, for those who must deliver in that format.

## Where LaTeX wins

- **ABNT rules are your biggest risk.** 3 cm and 2 cm margins, 1.5 line spacing, size 12, page
  number only from the introduction, chapter titles in capitals, caption above and source below. In
  Word each one is a chance to err; here they come solved and [tested on the PDF](16-tests-and-releases.md).
- **Changing your mind is cheap.** The advisor asks for other spacing, you change course, the norm
  changes: edit one file, not fifty pages.
- **References without rework.** Cite with a key; the final list, order and punctuation come out
  alone. Delete a citation and the reference leaves the list.
- **Nothing breaks on the way.** No image jumping, no numbering misaligned the day before delivery.
- **History.** Every version is saved. If a change broke something, go back with one command.
- **Automation.** A Git tag builds the PDF, runs the conformity tests and publishes the
  compressed release, without anyone opening a program.
- **Skills that stay.** Whoever learns LaTeX and Git for the thesis uses both in the master's, in
  papers and in software engineering.

## The real costs of LaTeX (no hiding)

1. **The first week is slower.** You will miss a `}` and read a strange error message. The
   [tutorial](02-tutorial.md) lists the common stumbles.
2. **Your advisor may not accept LaTeX.** Ask first. If Word is required, use the
   [Word model](../../../templates/).
3. **Complex figures need preparation.** Flow: generate the image (PDF or PNG), include it. [Mermaid](https://mermaid.js.org/)
   and [BPMN](https://www.bpmn.org/) diagrams go in directly.
4. **LaTeX error messages are harsh.** The [`make`](https://www.gnu.org/software/make/) log points at the file and line; the
   [learning resources](13-learning-resources.md) help.

## Deciding in one minute

- The advisor accepts a PDF and you will spend months on the text: **use LaTeX**.
- The advisor demands `.docx` to comment: **write in Word using the model, with styles**.
- Unsure: run `make thesis:build:main` once ([getting started](01-getting-started.md)). If the PDF comes out
  and you can change the title and rebuild, LaTeX works for you.
