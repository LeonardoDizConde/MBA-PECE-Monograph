# Use of generative AI in the work

**Section 1.5 of the introduction** ("Uso de Inteligência Artificial (IA) Generativa", use of
generative AI) exists for you to state clearly whether and how you used AI tools. It comes before the
"Structure of the work" section, which becomes 1.6. It is in both formats: [LaTeX](https://www.latex-project.org/)
(`thesis/content/chapters/01-introduction/Introduction.tex`) and the [Word models](../../../templates/).
Back to the [index](README.md).

## Why declare

- **Transparency.** Advisor and committee assess your work; they need to know what was yours and what
  came from a tool.
- **Responsibility.** Text, citations and results remain yours. A tool can be wrong with great
  confidence, including inventing references.
- **Your institution's rule.** Courses set limits. Ask your advisor and read the program regulation;
  this section is where you record what was agreed.

## What to write

If you did **not** use AI, one sentence is enough. If you did, answer briefly:

| Question | Example |
| --- | --- |
| Which tool and version? | "Claude Sonnet 5.5, October 2026" |
| For what? | spelling review, abstract translation, structure suggestions, code generation or review, LaTeX formatting |
| In which parts? | "Abstract; scripts of Chapter 3" |
| What did you review? | "All generated text was reread and rewritten; all code was run and tested" |
| What data was sent? | "No personal or confidential data; only excerpts of my own text" |
| Where are the prompts? | "Appendix B", if the advisor or committee asked |

## Rules of thumb

1. **Do not cite AI as an author.** Authorship belongs to people. Declare the use in this section.
2. **Check every reference at its original source.** A reference suggested by AI may not exist.
3. **Do not send confidential data** (company, patient, client data) to external tools without
   authorization.
4. **Review and understand** what you deliver. If you cannot defend a paragraph or a piece of code in
   front of the committee, do not include it.
5. **Keep the important prompts**, in case they ask. The appendix is a good place.

Assistants that helped with LaTeX or code count as use and go in the declaration. The result must pass
the repository tests (`make thesis:lint`, `make thesis:test:pdf`), which measure the PDF regardless of who wrote the code.
