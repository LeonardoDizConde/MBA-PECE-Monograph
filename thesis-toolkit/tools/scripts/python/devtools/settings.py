"""Constantes das ferramentas: nomes de pastas, imagens Docker e parâmetros."""

from __future__ import annotations

import re
from pathlib import Path


# thesis-toolkit/tools/scripts/python/devtools/settings.py -> raiz do repositório (4 níveis acima).
REPOSITORY_ROOT = Path(__file__).resolve().parents[5]

# Imagens e versões vêm de thesis-toolkit/tools/scripts/tools.env, o mesmo arquivo lido pelas
# versões
# em shell.
TOOLS_ENVIRONMENT_FILE = REPOSITORY_ROOT / "thesis-toolkit" / "tools" / "scripts" / "tools.env"


def read_tools_environment() -> dict[str, str]:
    """Lê o tools.env (``CHAVE=valor``, uma por linha, ``#`` comenta)."""
    tools_values: dict[str, str] = {}
    for raw_line in TOOLS_ENVIRONMENT_FILE.read_text(encoding="utf-8").splitlines():
        stripped_line = raw_line.strip()
        if stripped_line and not stripped_line.startswith("#") and "=" in stripped_line:
            key, _, value = stripped_line.partition("=")
            tools_values[key.strip()] = value.strip()
    return tools_values


TOOLS_ENVIRONMENT = read_tools_environment()
TEXLIVE_DOCKER_IMAGE = TOOLS_ENVIRONMENT["TEXLIVE_IMAGE"]
MARKDOWN_LINT_DOCKER_IMAGE = TOOLS_ENVIRONMENT["MARKDOWNLINT_IMAGE"]
SHELL_LINT_DOCKER_IMAGE = TOOLS_ENVIRONMENT["SHELLCHECK_IMAGE"]
PYTHON_LINT_DOCKER_IMAGE = TOOLS_ENVIRONMENT["RUFF_IMAGE"]
MERMAID_DOCKER_IMAGE = TOOLS_ENVIRONMENT["MERMAID_IMAGE"]

# Modos de execução das ferramentas (veja devtools/ports/runner.py).
DOCKER_RUNNER_NAME = "docker"
NATIVE_RUNNER_NAME = "native"
RUNNER_NAMES = (DOCKER_RUNNER_NAME, NATIVE_RUNNER_NAME)
DEFAULT_RUNNER_NAME = DOCKER_RUNNER_NAME
RUNNER_ENVIRONMENT_VARIABLE_NAME = "DEV_RUNNER"
# Nomes alternativos de executáveis no modo nativo (o Ghostscript no Windows).
NATIVE_EXECUTABLE_ALTERNATIVE_NAMES = {"gs": ("gs", "gswin64c", "gswin32c")}
# Ferramentas que o modo nativo precisa encontrar no PATH.
NATIVE_REQUIRED_EXECUTABLES = ("latexmk", "bibtexu", "gs", "chktex", "biber", "latexindent")
NATIVE_OPTIONAL_EXECUTABLES = ("markdownlint-cli2", "ruff", "mmdc", "shellcheck")

# Pasta do repositório montada dentro dos containers, e diretório de trabalho deles.
CONTAINER_WORKING_DIRECTORY = "/work"

LATEX_MAIN_FILE_STEM = "main"
# O .tex da monografia, relativo à raiz do repositório (a compilação roda da raiz).
LATEX_MAIN_FILE_PATH = "thesis/main.tex"
BUILD_CACHE_DIRECTORY_NAME = "thesis/.cache"
FINAL_PDF_DIRECTORY_NAME = "thesis/output"
# Saída das ferramentas (LaTeX, Ghostscript, Mermaid): um .log por execução, fora do terminal.
LOG_DIRECTORY_NAME = "thesis/.local/logs"
# Quantas linhas do final do log aparecem no terminal quando um passo falha.
LOG_TAIL_LINES = 25
EXAMPLES_DIRECTORY_NAME = "thesis-toolkit/docs/examples"
ENVIRONMENT_FILE_NAME = "thesis/.env"
ENVIRONMENT_EXAMPLE_FILE_NAME = "thesis/.env.example"
GENERATED_LATEX_ENVIRONMENT_FILE_NAME = "env.tex"
# O ruff confere todo o Python dentro de thesis/ e de thesis-toolkit/ (e só dentro deles).
PYTHON_SOURCE_DIRECTORY_NAMES = ("thesis", "thesis-toolkit")
PYTHON_LINT_CONFIG_FILE_NAME = "thesis-toolkit/tools/scripts/python/pyproject.toml"
LATEXMK_CONFIG_FILE_NAME = "thesis-toolkit/tools/config/latexmkrc"
GIT_HOOKS_DIRECTORY_NAME = "thesis-toolkit/tools/scripts/hooks"

# Diagramas: fontes .mmd (Mermaid) e .bpmn (BPMN 2.0) nestas pastas viram PDFs em
# thesis/.cache/diagrams/.
MERMAID_SOURCE_GLOBS = ("thesis/assets/diagrams/**/*.mmd", "thesis-toolkit/docs/examples/*/*.mmd")
BPMN_SOURCE_GLOBS = ("thesis/assets/diagrams/**/*.bpmn", "thesis-toolkit/docs/examples/*/*.bpmn")
DIAGRAMS_OUTPUT_DIRECTORY_NAME = "diagrams"
# Caminhos de executáveis dentro de imagens Docker em que eles não estão no PATH.
DOCKER_IMAGE_EXECUTABLE_PATHS = {
    (PYTHON_LINT_DOCKER_IMAGE, "ruff"): "/ruff",
    (MERMAID_DOCKER_IMAGE, "mmdc"): "/home/mermaidcli/node_modules/.bin/mmdc",
}
# Variável de ambiente que faz as ferramentas só mostrarem os comandos (para testes).
DRY_RUN_VARIABLE_NAME = "DEV_DRY_RUN"
# Configuração do Chromium já existente na imagem do mermaid-cli (sem sandbox).
MERMAID_DOCKER_PUPPETEER_CONFIG = "/puppeteer-config.json"
# No modo nativo, o arquivo de configuração do puppeteer (ex.: --no-sandbox numa pipeline).
MERMAID_NATIVE_PUPPETEER_CONFIG_VARIABLE_NAME = "MERMAID_NATIVE_PUPPETEER_CONFIG"

# O template é definido SÓ no thesis/main.tex (\newcommand{\templatename}{...}).
# Cada instituição é uma pasta: thesis-toolkit/templates/<nome>/{template.tex, template.meta,
# main.tex,
# starter.env}.
INSTITUTIONS_DIRECTORY = REPOSITORY_ROOT / "thesis-toolkit" / "templates"
# A pasta do trabalho é criada (sem sobrescrever nada) a partir do esqueleto do toolkit.
THESIS_DIRECTORY = REPOSITORY_ROOT / "thesis"
THESIS_SKELETON_DIRECTORY = REPOSITORY_ROOT / "thesis-toolkit" / "starter"
MAIN_TEX_FILE = REPOSITORY_ROOT / "thesis" / "main.tex"
# Tema (cores) dos Markdown -> PDF: cópia do css/theme.css do template escolhido.
THEME_CSS_FILE = REPOSITORY_ROOT / "thesis" / "theme.css"
# Cada troca de thesis/main.tex guarda o anterior em
# thesis/.local/backup/<AAAAMMDDHHMM>/ (restore volta).
BACKUP_DIRECTORY = REPOSITORY_ROOT / "thesis" / ".local" / "backup"
BACKUP_TIMESTAMP_FORMAT = "%Y%m%d%H%M"

# Predefinição do Ghostscript usada para recomprimir PDFs:
#   /ebook   menor, adequado a documento quase só de texto (padrão);
#   /printer mais seguro quando houver figuras ou digitalizações de alta qualidade.
GHOSTSCRIPT_PDF_PRESET = "/ebook"

MINIMUM_PYTHON_VERSION = (3, 9)

# Chaves obrigatórias do .env, na ordem em que viram macros \envXxx.
REQUIRED_ENVIRONMENT_KEYS = (
    "AUTHOR",
    "YEAR",
    "TITLE",
    "UNIVERSITY",
    "SCHOOL",
    "PROGRAM",
    "ADVISOR",
    "AREA",
    "LOCAL",
)
# Chaves opcionais e o valor usado quando elas não são informadas.
OPTIONAL_ENVIRONMENT_KEY_DEFAULTS = {
    "VERSION": "Original",
}
# O GitHub Actions (e a maioria das pipelines) define CI=true.
CONTINUOUS_INTEGRATION_VARIABLE_NAME = "CI"

# Avisos do chktex silenciados (motivo de cada um:
# thesis-toolkit/docs/guides/pt/15-architecture-and-extending.md).
CHKTEX_MUTED_WARNING_NUMBERS = (1, 6, 8, 12, 26, 27, 36)
# Regras extras do chktex: limite de 80 caracteres por linha (aviso 44).
CHKTEX_CONFIG_PATH = "thesis-toolkit/tools/config/chktexrc"
# Mensagens do chktex ignoradas: macros que ele não expande (\input{#3} e a do arquivo de template).
CHKTEX_IGNORED_ERROR_PATTERN = re.compile(
    r"Unable to open the TeX file .(#3|.*templatefile.*).",
)
CHKTEX_FINDING_PATTERN = re.compile(r"^(Warning|Error) \d+ in ", re.MULTILINE)

# Escapes de LaTeX para caracteres especiais que podem aparecer em nome ou título.
LATEX_SPECIAL_CHARACTER_REPLACEMENTS = {
    "\\": r"\textbackslash{}",
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "{": r"\{",
    "}": r"\}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
}
LATEX_SPECIAL_CHARACTER_PATTERN = re.compile(r"[\\&%$#_{}~^]")

ENVIRONMENT_LINE_PATTERN = re.compile(r"^(?P<key>[A-Z][A-Z0-9_]*)=(?P<value>.*)$")
ENVIRONMENT_ESCAPED_CHARACTER_PATTERN = re.compile(r'\\([\\"$`])')
