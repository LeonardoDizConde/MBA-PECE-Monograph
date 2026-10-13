"""Compilação da monografia e dos exemplos, e limpeza dos arquivos gerados."""

from __future__ import annotations

import datetime
import shutil
import sys
from typing import TYPE_CHECKING

from devtools.common import fail
from devtools.ports.runner import is_dry_run, remove_build_cache, run_tool, run_tool_or_exit
from devtools.settings import (
    BUILD_CACHE_DIRECTORY_NAME,
    EXAMPLES_DIRECTORY_NAME,
    FINAL_PDF_DIRECTORY_NAME,
    GHOSTSCRIPT_PDF_PRESET,
    LATEX_MAIN_FILE_PATH,
    LATEX_MAIN_FILE_STEM,
    LATEXMK_CONFIG_FILE_NAME,
    REPOSITORY_ROOT,
)
from devtools.use_cases.diagrams import render_diagrams
from devtools.use_cases.environment import build_file_name_slug, prepare_latex_environment
from devtools.use_cases.templates import read_template_name, template_file_name_slug


if TYPE_CHECKING:
    from pathlib import Path


def optimize_pdf(input_pdf_path: str, output_pdf_path: str) -> None:
    """Recomprime um PDF com o Ghostscript (dentro do container).

    Reorganiza as fontes embutidas e recomprime os fluxos; para um documento quase
    só de texto o arquivo cai em cerca de um terço do tamanho.

    O ``-dCompatibilityLevel=1.4`` é obrigatório, não cosmético: o Ghostscript 10 usa
    por padrão um nível que grava a referência cruzada como fluxo e, nesse modo,
    descarta o dicionário /Info do PDF original (título, autor e assunto definidos pelo
    hypersetup de thesis/main.tex). O formato clássico em tabela (1.4) preserva esses
    metadados, ao custo de um pouco de compressão.

    O ``NeverEmbed`` vazio faz o Ghostscript embutir também as 14 fontes padrão
    (Helvetica, Times...), que ele nunca embute por padrão: o depósito digital exige
    todas as fontes dentro do arquivo (os diagramas BPMN usam a Helvetica).

    Args:
        input_pdf_path: caminho do PDF de entrada, relativo à raiz do repositório.
        output_pdf_path: caminho do PDF recomprimido, relativo à raiz do repositório.
    """
    run_tool_or_exit(
        [
            "gs",
            "-q",
            "-dNOPAUSE",
            "-dBATCH",
            "-dSAFER",
            "-sDEVICE=pdfwrite",
            "-dCompatibilityLevel=1.4",
            f"-dPDFSETTINGS={GHOSTSCRIPT_PDF_PRESET}",
            "-dEmbedAllFonts=true",
            "-dSubsetFonts=true",
            "-dDetectDuplicateImages=true",
            f"-sOutputFile={output_pdf_path}",
            "-c",
            "<</NeverEmbed []>> setdistillerparams",
            "-f",
            input_pdf_path,
        ],
        log_output=True,
    )


def compile_latex_document(tex_file_path: str, latexmk_output_directory: str) -> int:
    """Compila um .tex com o latexmk (pdflatex + bibtexu até estabilizar) no container.

    Returns:
        O código de saída do latexmk (0 quando compilou sem erro).
    """
    return run_tool(
        [
            "latexmk",
            "-r",
            LATEXMK_CONFIG_FILE_NAME,
            "-pdf",
            "-interaction=nonstopmode",
            "-halt-on-error",
            "-file-line-error",
            f"-outdir={latexmk_output_directory}",
            tex_file_path,
        ],
        log_output=True,
    ).returncode


def command_build() -> int:
    """Compila a monografia e salva o PDF final em thesis/output/ com nome único."""
    environment_values = prepare_latex_environment()
    author_file_name_slug = build_file_name_slug(environment_values["AUTHOR"])
    template_name = read_template_name()
    diagram_exit_code = render_diagrams()
    if diagram_exit_code != 0:
        return diagram_exit_code
    optimized_pdf_name = f"{LATEX_MAIN_FILE_STEM}-optimized.pdf"

    print(f"==> Compiling LaTeX (template '{template_name}')")
    compile_exit_code = compile_latex_document(
        LATEX_MAIN_FILE_PATH,
        BUILD_CACHE_DIRECTORY_NAME,
    )
    if compile_exit_code != 0:
        print(
            f"error: LaTeX compilation failed. The first line starting with '!' in "
            f"{BUILD_CACHE_DIRECTORY_NAME}/{LATEX_MAIN_FILE_STEM}.log (or in the log above) "
            "points to the problem.",
            file=sys.stderr,
        )
        return compile_exit_code

    print("==> Optimizing the PDF (Ghostscript)")
    optimize_pdf(
        f"{BUILD_CACHE_DIRECTORY_NAME}/{LATEX_MAIN_FILE_STEM}.pdf",
        f"{BUILD_CACHE_DIRECTORY_NAME}/{optimized_pdf_name}",
    )

    timestamp = datetime.datetime.now().astimezone().strftime("%Y-%m-%d-%H%M%S")
    template_slug = template_file_name_slug(template_name)
    final_pdf_file = (
        REPOSITORY_ROOT
        / FINAL_PDF_DIRECTORY_NAME
        / f"Monograph_{author_file_name_slug}_{template_slug}_{timestamp}.pdf"
    )
    if not is_dry_run():
        final_pdf_file.parent.mkdir(exist_ok=True)
        shutil.copyfile(
            REPOSITORY_ROOT / BUILD_CACHE_DIRECTORY_NAME / optimized_pdf_name,
            final_pdf_file,
        )
    remove_build_cache()
    print(f"==> PDF ready: {final_pdf_file.relative_to(REPOSITORY_ROOT)}")
    return 0


def find_example_directories() -> list[Path]:
    """Lista as pastas de thesis-toolkit/docs/examples/ com um example.tex (_shared não conta)."""
    examples_directory = REPOSITORY_ROOT / EXAMPLES_DIRECTORY_NAME
    return sorted(
        example_directory
        for example_directory in examples_directory.iterdir()
        if not example_directory.name.startswith("_")
        and (example_directory / "example.tex").is_file()
    )


def command_build_all() -> int:
    """Compila o ``thesis/main.tex`` e depois os exemplos (para na primeira falha)."""
    main_exit_code = command_build()
    if main_exit_code != 0:
        return main_exit_code
    return command_examples()


def command_examples() -> int:
    """Compila cada thesis-toolkit/docs/examples/<nome>/example.tex, com o PDF ao lado do fonte."""
    prepare_latex_environment()
    diagram_exit_code = render_diagrams()
    if diagram_exit_code != 0:
        return diagram_exit_code
    for example_directory in find_example_directories():
        example_name = example_directory.name
        print(f"==> Compiling example '{example_name}'")
        example_relative_directory = f"{EXAMPLES_DIRECTORY_NAME}/{example_name}"
        cache_example_directory = (
            f"{BUILD_CACHE_DIRECTORY_NAME}/{EXAMPLES_DIRECTORY_NAME}/{example_name}"
        )
        compile_exit_code = compile_latex_document(
            f"{example_relative_directory}/example.tex",
            cache_example_directory,
        )
        if compile_exit_code != 0:
            return compile_exit_code
        optimize_pdf(
            f"{cache_example_directory}/example.pdf",
            f"{example_relative_directory}/example.pdf",
        )
    remove_build_cache()
    return 0


def command_clean() -> int:
    """Remove os arquivos auxiliares do LaTeX (.aux, .log, .bbl...) de thesis/.cache/."""
    return run_tool(
        [
            "latexmk",
            "-r",
            LATEXMK_CONFIG_FILE_NAME,
            "-c",
            f"-outdir={BUILD_CACHE_DIRECTORY_NAME}",
            LATEX_MAIN_FILE_PATH,
        ],
    ).returncode


def command_clean_all() -> int:
    """Faz a limpeza completa e apaga também thesis/.cache/ (não mexe em thesis/output/)."""
    run_tool(
        [
            "latexmk",
            "-r",
            LATEXMK_CONFIG_FILE_NAME,
            "-C",
            f"-outdir={BUILD_CACHE_DIRECTORY_NAME}",
            LATEX_MAIN_FILE_PATH,
        ],
    )
    remove_build_cache()
    return 0


def format_size_change(size_before: int, size_after: int) -> str:
    """Texto "antes KB -> depois KB" para as mensagens do ``optimize``."""
    return f"{size_before // 1024} KB -> {size_after // 1024} KB"


def optimize_documentation_pdfs() -> int:
    """Otimiza no lugar todo PDF de ``thesis-toolkit/docs/``, se isso o reduzir.

    O Ghostscript grava num arquivo temporário em ``thesis/.cache/optimize/``; o original só
    é substituído quando o resultado é menor.
    """
    scratch_directory = REPOSITORY_ROOT / BUILD_CACHE_DIRECTORY_NAME / "optimize"
    scratch_directory.mkdir(parents=True, exist_ok=True)
    documentation_directory = REPOSITORY_ROOT / "thesis-toolkit" / "docs"
    for index, pdf_file in enumerate(sorted(documentation_directory.rglob("*.pdf"))):
        relative_path = pdf_file.relative_to(REPOSITORY_ROOT).as_posix()
        scratch_file = scratch_directory / f"{index}.pdf"
        optimize_pdf(
            relative_path,
            f"{BUILD_CACHE_DIRECTORY_NAME}/optimize/{scratch_file.name}",
        )
        size_before = pdf_file.stat().st_size
        size_after = scratch_file.stat().st_size if scratch_file.is_file() else size_before
        kept_text = "optimized" if size_after < size_before else "already smaller, kept"
        if size_after < size_before:
            shutil.copyfile(scratch_file, pdf_file)
        print(f"{relative_path}: {format_size_change(size_before, size_after)} ({kept_text})")
    remove_build_cache()
    return 0


def command_optimize(pdf_path: str | None, output_path: str | None) -> int:
    """Reduz o tamanho de PDFs com o Ghostscript (o mesmo passo do ``build``).

    Sem ``pdf_path``, otimiza todos os PDFs de ``thesis-toolkit/docs/`` no lugar. Com ele, otimiza
    só esse arquivo.

    Args:
        pdf_path: PDF de entrada, dentro do repositório (no Docker só ele é visível).
        output_path: PDF de saída; sem ele, grava ``<nome>-optimized.pdf`` ao lado.
    """
    if pdf_path is None:
        return optimize_documentation_pdfs()
    input_file = (REPOSITORY_ROOT / pdf_path).resolve()
    if not input_file.is_file():
        fail(f"file not found: {pdf_path}")
    output_file = (
        (REPOSITORY_ROOT / output_path).resolve()
        if output_path
        else input_file.with_name(f"{input_file.stem}-optimized.pdf")
    )
    if output_file == input_file:
        fail("the output must be a different file (Ghostscript cannot overwrite its input).")
    try:
        relative_input = input_file.relative_to(REPOSITORY_ROOT).as_posix()
        relative_output = output_file.relative_to(REPOSITORY_ROOT).as_posix()
    except ValueError:
        fail("input and output must be inside the repository.")
    optimize_pdf(relative_input, relative_output)
    size_after = output_file.stat().st_size if output_file.is_file() else input_file.stat().st_size
    print(f"{relative_output}: {format_size_change(input_file.stat().st_size, size_after)}")
    return 0
