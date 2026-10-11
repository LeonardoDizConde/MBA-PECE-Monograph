# shellcheck shell=sh
# thesis-toolkit/tools/scripts/shell/lib/settings.sh: constantes, imagens e versões (tools.env) e o modo de execução
# Biblioteca carregada (".") pelo dev.sh, não executada. POSIX sh puro: vale em
# dash, bash, zsh, ksh e busybox, em qualquer terminal que rode "sh".

CACHE_DIRECTORY=thesis/.cache
OUTPUT_DIRECTORY=thesis/output
# Saída das ferramentas (LaTeX, Ghostscript, Mermaid): um .log por execução, fora do terminal.
LOG_DIRECTORY=thesis/.local/logs
LOG_TAIL_LINES=25
LOG_FILE=
TOOL_LOG=
THESIS_DIRECTORY=thesis
THESIS_SKELETON_DIRECTORY=thesis-toolkit/starter
DIAGRAMS_DIRECTORY=$CACHE_DIRECTORY/diagrams
LATEXMK_CONFIG=thesis-toolkit/tools/config/latexmkrc
RUFF_CONFIG=thesis-toolkit/tools/scripts/python/pyproject.toml
PYTHON_SOURCES='thesis thesis-toolkit'
# Desenhista de BPMN em Python puro (só biblioteca padrão); o shell só o chama.
BPMN_RENDERER=thesis-toolkit/tools/scripts/python/devtools/adapters/bpmn_render.py
MERMAID_BINARY=/home/mermaidcli/node_modules/.bin/mmdc
MERMAID_PUPPETEER_CONFIG=/puppeteer-config.json
REQUIRED_KEYS="AUTHOR YEAR TITLE UNIVERSITY SCHOOL PROGRAM ADVISOR AREA LOCAL"
OPTIONAL_KEYS="VERSION"
# Avisos do chktex silenciados (motivos em thesis-toolkit/tools/scripts/python/devtools/settings.py).
CHKTEX_MUTED="-n1 -n6 -n8 -n12 -n26 -n27 -n36"
# Predefinição do Ghostscript: /ebook (menor) ou /printer (mais seguro com figuras).
GHOSTSCRIPT_PRESET=/ebook

# Imagens e versões: thesis-toolkit/tools/scripts/tools.env (CHAVE=valor), vira as variáveis TOOL_<CHAVE>.
while IFS='=' read -r tool_key tool_value; do
    case $tool_key in '' | '#'*) continue ;; esac
    case $tool_key in *[!A-Za-z0-9_]*) continue ;; esac
    tool_value=$(printf '%s' "$tool_value" | tr -d '\r')
    eval "TOOL_$tool_key=\$tool_value"
done <"$ROOT/thesis-toolkit/tools/scripts/tools.env"

RUNNER=${DEV_RUNNER:-docker}
EXTRA_ENV=
INTERACTIVE=
