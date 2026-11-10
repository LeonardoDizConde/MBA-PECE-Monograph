# shellcheck shell=sh
# thesis-toolkit/tools/scripts/shell/lib/use_cases/build.sh: compilação, otimização de PDF, exemplos e limpeza
# Biblioteca carregada (".") pelo dev.sh, não executada. POSIX sh puro: vale em
# dash, bash, zsh, ksh e busybox, em qualquer terminal que rode "sh".

# --- Compilação ---------------------------------------------------------------

# Trechos de script que rodam DENTRO do container do TeX Live (ou no computador, no
# modo nativo): latexmk e Ghostscript em uma execução só, para não pagar a
# inicialização de um container por passo. O -dCompatibilityLevel=1.4 é obrigatório:
# o Ghostscript 10 padrão descarta o /Info do PDF (título, autor) escrito pelo hypersetup.
latexmk_command() {
    printf 'latexmk -r %s -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=%s' "$LATEXMK_CONFIG" "$1"
}

ghostscript_command() {
    printf "%s -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=pdfwrite -dCompatibilityLevel=1.4 -dPDFSETTINGS=%s -dEmbedAllFonts=true -dSubsetFonts=true -dDetectDuplicateImages=true -sOutputFile='%s' -c '<</NeverEmbed []>> setdistillerparams' -f '%s'" \
        "$GHOSTSCRIPT_EXECUTABLE" "$GHOSTSCRIPT_PRESET" "$1" "$2"
}

choose_ghostscript() {
    GHOSTSCRIPT_EXECUTABLE=gs
    if is_native && ! is_dry_run; then
        GHOSTSCRIPT_EXECUTABLE=$(find_native gs) ||
            fail "the tool 'gs' was not found in PATH. Install Ghostscript or use the Docker runner (--runner docker)."
    fi
}

command_build() {
    prepare_latex_environment || return 1
    slug=$(build_file_name_slug "$V_AUTHOR")
    template_name=$(read_template_name) || return 1
    choose_ghostscript
    start_pull
    render_diagrams
    diagrams_status=$?
    wait_for_pull
    [ "$diagrams_status" -eq 0 ] || return "$diagrams_status"

    echo "==> Compiling LaTeX (template '$template_name') and optimizing the PDF"
    compile_script="$(latexmk_command "$CACHE_DIRECTORY") thesis/main.tex || exit 101
$(ghostscript_command "$CACHE_DIRECTORY/main-optimized.pdf" "$CACHE_DIRECTORY/main.pdf")"
    run_logged "$TOOL_TEXLIVE_IMAGE" sh -c "$compile_script"
    compile_status=$?
    if [ "$compile_status" -eq 101 ]; then
        echo "error: LaTeX compilation failed. The first line starting with '!' in $CACHE_DIRECTORY/main.log (or in the log above) points to the problem." >&2
        return 101
    fi
    [ "$compile_status" -eq 0 ] || return "$compile_status"

    final_pdf="$OUTPUT_DIRECTORY/Monograph_${slug}_$(printf '%s' "$template_name" | tr '/' '-')_$(date +%Y-%m-%d-%H%M%S).pdf"
    if is_dry_run; then
        echo "+ cp $CACHE_DIRECTORY/main-optimized.pdf $final_pdf"
    else
        mkdir -p "$OUTPUT_DIRECTORY"
        cp "$CACHE_DIRECTORY/main-optimized.pdf" "$final_pdf" || return 1
    fi
    remove_build_cache
    echo "==> PDF ready: $final_pdf"
}

# Sem argumento, otimiza no lugar todo PDF de thesis-toolkit/docs/ (exemplos, referências), mas só
# troca o original quando o resultado é menor. O Ghostscript grava em
# thesis/.cache/optimize/ (num container só) e o shell compara os tamanhos.
optimize_documentation_pdfs() {
    choose_ghostscript
    mkdir -p "$CACHE_DIRECTORY/optimize"
    pdf_list=$(find thesis-toolkit/docs -type f -name '*.pdf' | sort)
    [ -n "$pdf_list" ] || return 0
    optimize_script="$CACHE_DIRECTORY/optimize/run.sh"
    : >"$optimize_script"
    pdf_index=0
    printf '%s\n' "$pdf_list" | while IFS= read -r pdf_file; do
        pdf_index=$((pdf_index + 1))
        echo "$(ghostscript_command "$CACHE_DIRECTORY/optimize/$pdf_index.pdf" "$pdf_file") || exit 1" >>"$optimize_script"
    done
    is_dry_run && cat "$optimize_script"
    echo "==> Optimizing the documentation PDFs (Ghostscript)"
    run_logged "$TOOL_TEXLIVE_IMAGE" sh "$optimize_script" || return $?
    if ! is_dry_run; then
        pdf_index=0
        printf '%s\n' "$pdf_list" | while IFS= read -r pdf_file; do
            pdf_index=$((pdf_index + 1))
            size_before=$(wc -c <"$pdf_file")
            size_after=$(wc -c <"$CACHE_DIRECTORY/optimize/$pdf_index.pdf")
            if [ "$size_after" -lt "$size_before" ]; then
                cp "$CACHE_DIRECTORY/optimize/$pdf_index.pdf" "$pdf_file"
                result_text=optimized
            else
                result_text="already smaller, kept"
            fi
            echo "$pdf_file: $((size_before / 1024)) KB -> $((size_after / 1024)) KB ($result_text)"
        done
    fi
    remove_build_cache
}

# Reduz o tamanho de PDFs (o mesmo passo do build). Sem argumento, os de thesis-toolkit/docs/; com
# um arquivo, só ele. Os caminhos são relativos à raiz do repositório (no Docker só
# ela é visível).
command_optimize() {
    [ $# -ge 1 ] || { optimize_documentation_pdfs; return $?; }
    optimize_input=${1#"$ROOT"/}
    [ -f "$optimize_input" ] || fail "file not found: $1 (use a path inside the repository)."
    optimize_output=${2:-${optimize_input%.pdf}-optimized.pdf}
    optimize_output=${optimize_output#"$ROOT"/}
    [ "$optimize_input" != "$optimize_output" ] || fail "the output must be a different file."
    choose_ghostscript
    echo "==> Optimizing $optimize_input (Ghostscript)"
    run_logged "$TOOL_TEXLIVE_IMAGE" sh -c "$(ghostscript_command "$optimize_output" "$optimize_input")" || return $?
    is_dry_run && return 0
    echo "$optimize_output: $(($(wc -c <"$optimize_input") / 1024)) KB -> $(($(wc -c <"$optimize_output") / 1024)) KB"
}

find_example_names() {
    for example_directory in thesis-toolkit/docs/examples/*/; do
        example_name=$(basename "$example_directory")
        case $example_name in _*) continue ;; esac
        [ -f "$example_directory/example.tex" ] && echo "$example_name"
    done
}

# Compila thesis-toolkit/docs/examples/<nome>/example.tex e deixa o PDF ao lado do código-fonte. Um
# container só para todos os exemplos.
command_examples() {
    prepare_latex_environment || return 1
    choose_ghostscript
    start_pull
    render_diagrams
    diagrams_status=$?
    wait_for_pull
    [ "$diagrams_status" -eq 0 ] || return "$diagrams_status"

    examples_script=
    for example_name in $(find_example_names); do
        cache_example="$CACHE_DIRECTORY/examples/$example_name"
        examples_script="$examples_script
echo '==> $example_name'
$(latexmk_command "$cache_example") thesis-toolkit/docs/examples/$example_name/example.tex || exit 1
$(ghostscript_command "thesis-toolkit/docs/examples/$example_name/example.pdf" "$cache_example/example.pdf") || exit 1"
    done
    [ -n "$examples_script" ] || return 0
    echo "==> Compiling the examples in thesis-toolkit/docs/examples/"
    run_logged "$TOOL_TEXLIVE_IMAGE" sh -c "$examples_script" || return $?
    remove_build_cache
}

# Compila o thesis/main.tex e depois os exemplos (para na primeira falha).
command_build_all() {
    command_build || return $?
    command_examples
}

command_clean() {
    run_logged "$TOOL_TEXLIVE_IMAGE" latexmk -r "$LATEXMK_CONFIG" -c "-outdir=$CACHE_DIRECTORY" thesis/main.tex
}

command_cleanall() {
    run_logged "$TOOL_TEXLIVE_IMAGE" latexmk -r "$LATEXMK_CONFIG" -C "-outdir=$CACHE_DIRECTORY" thesis/main.tex
    remove_build_cache
}
