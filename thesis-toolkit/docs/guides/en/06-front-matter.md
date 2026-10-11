# Front matter

Everything before the introduction (USP Guidelines, section 3.1.2.1). Each element lives in
`thesis/content/front-matter/` or is generated from the `.env` metadata ([metadata](05-metadata-env.md)).
Back to the [index](README.md).

## Cover and title page

[abnTeX2](https://www.abntex.net.br/) generates both from `.env`. The default title page was replaced in `thesis-toolkit/latex/components/front-matter/front-page.tex`
because two required items were missing: the version and the concentration area. The block with the
nature of the work (type, objective, institution, area, advisor) starts mid-page and runs to the
right margin. The cover shows author, title, city and year. A template may bring its own cover and
title page (PUC-SP does).

### "Original version"

The title page must say whether the copy is the **original** (deposited for the defense) or the
**corrected** version (final copy after the committee's corrections; it replaces the optional
Errata, do not use both). Set `VERSION="Original"` (default) or `"Corrigida"` in `.env`.

## Back of the title page

`CatalogCard.tex`. In print layout it sits on the back of the title page; in digital, right after it.
The cataloging card must come from your faculty library: the file is a placeholder. Include the
reproduction authorization text (or a Creative Commons notice). Some templates dispense with it.

## Approval sheet

`ApprovalSheet.tex`, with the labels of the guidelines model: "Nome", "Título", nature of the work,
"Aprovado em" (approved on) and "Banca Examinadora" (examining committee) with name, institution and
verdict per member. Leave date, names and institutions blank until the defense. Some templates
dispense with it (`\tplapprovalfalse`).

## Dedication and epigraph

Optional, each on its own page and **without** the titles. The epigraph is a direct quote: its source
goes in the references.

## Acknowledgements

Optional. If CAPES or FAPESP funded the work, the exact text of section 3.1.2.1.6 is **required**;
the commented snippet in `Acknowledgements.tex` already has it.

## Abstract (Resumo and Abstract)

Required, in Portuguese and in English: a single paragraph of 150 to 500 words (objectives, methods,
results, conclusions); preceded by the document reference (templates may turn this off);
`Palavras-chave:` / `Keywords:` followed by terms (`\palavraschave{a, b, c}`).

## Lists and table of contents

Lists are optional and recommended from 5 items of the same kind: figures, tables, boxes, acronyms,
symbols. They are commented in `thesis/main.tex`; switch on those you need. The table of contents is
required, repeats the numbering and highlighting of headings and is the last front-matter element.
