#!/bin/sh
# Atualiza o thesis-toolkit/ a partir do repositório oficial do toolkit
# (TOOLKIT_REPOSITORY em tools.env, no formato DONO/REPO; vale para qualquer fork ou nome).
# Em Windows sem Git Bash, o equivalente é update.ps1.
#
# O que faz:
#   1. descobre a versão: a ÚLTIMA RELEASE (tag) do repositório, ou o REF que você passar
#      (branch, tag ou commit; sem release publicada, usa TOOLKIT_DEFAULT_REF, "main");
#   2. baixa essa versão como .tar.gz do GitHub (sem precisar de Git) e mostra o que mudaria;
#   3. PEDE CONFIRMAÇÃO (--yes dispensa) antes de copiar e de executar qualquer coisa baixada;
#   4. guarda uma cópia dos arquivos que vai substituir em
#      thesis/.local/backup/toolkit-<AAAAMMDDHHMM>/ (nada que você editou se perde);
#   5. copia o thesis-toolkit/ novo por cima do seu (arquivos que só existem no seu, como
#      templates que você criou, são mantidos);
#   6. roda o setup-root --skip: mescla .vscode/*.json, acrescenta o -include ao Makefile e cria o
#      que faltar em thesis/. Arquivos da raiz que diferem são mantidos.
# A pasta thesis/ (o seu trabalho) NUNCA é alterada, a não ser para criar o backup e os arquivos
# que faltam.
#
# Segurança: o conteúdo baixado não é verificado por assinatura e o setup-root baixado é
# executado. Atualize só de repositórios em que você confia (--repo aceita qualquer fork).
#
# Uso:  sh thesis-toolkit/tools/scripts/update.sh [REF] [--yes] [--dry-run] [--force] [--repo DONO/REPO]
#   REF        release (tag), branch ou commit; padrão: a última release
#   --yes      não pergunta antes de aplicar (necessário sem terminal, como no CI)
#   --dry-run  só mostra o que mudaria
#   --force    atualiza mesmo com alterações não commitadas em thesis-toolkit/ ou já na versão
#   --repo     outro repositório (um fork), no formato DONO/REPO (ou THESIS_TOOLKIT_REPOSITORY)
# Variável THESIS_TOOLKIT_ARCHIVE_URL: usa esse .tar.gz (ou file://...) em vez do GitHub.

set -u

# O dev.sh exporta MSYS_NO_PATHCONV=1 (para os caminhos do docker run no Git Bash); aqui isso
# impediria o curl, um programa nativo do Windows, de entender caminhos como /tmp/...
unset MSYS_NO_PATHCONV

# O arquivo é substituído durante a atualização; por isso roda a partir de uma cópia temporária.
if [ -z "${THESIS_UPDATE_RELAUNCHED:-}" ]; then
    script_directory=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd) || exit 1
    relaunch_copy=$(mktemp) || exit 1
    cp -- "$0" "$relaunch_copy" || exit 1
    THESIS_UPDATE_RELAUNCHED=1 THESIS_UPDATE_ROOT="$(CDPATH='' cd -- "$script_directory/../../.." && pwd)" \
        exec sh "$relaunch_copy" "$@"
fi

repository_root=$THESIS_UPDATE_ROOT
toolkit_directory="$repository_root/thesis-toolkit"
tools_environment="$toolkit_directory/tools/scripts/tools.env"

read_tool() {
    sed -n "s/^$1=//p" "$tools_environment" 2>/dev/null | head -n 1 | tr -d '\r'
}

# Repositório de origem: --repo, depois THESIS_TOOLKIT_REPOSITORY, depois tools.env. Nada fixo no
# código: um fork (ou o mesmo repositório com outro nome) só precisa acertar a linha do tools.env.
repository=${THESIS_TOOLKIT_REPOSITORY:-}
[ -n "$repository" ] || repository=$(read_tool TOOLKIT_REPOSITORY)
default_reference=$(read_tool TOOLKIT_DEFAULT_REF)
[ -n "$default_reference" ] || default_reference=main
reference=
dry_run=${DEV_DRY_RUN:+1}
force=
assume_yes=

while [ $# -gt 0 ]; do
    case $1 in
        --dry-run) dry_run=1 ;;
        --force) force=1 ;;
        --yes | -y) assume_yes=1 ;;
        --repo)
            [ $# -ge 2 ] || { echo "error: --repo needs OWNER/REPO" >&2; exit 2; }
            repository=$2
            shift
            ;;
        --repo=*) repository=${1#--repo=} ;;
        -h | --help)
            sed -n '2,31p' "$0" | sed 's/^# \{0,1\}//'
            exit 0
            ;;
        -*)
            echo "unknown option: $1 (use --help)" >&2
            exit 2
            ;;
        *) reference=$1 ;;
    esac
    shift
done

# Só aceita nomes de repositório e de ref "normais" (vão para URLs e para o shell).
if [ -z "$repository" ]; then
    echo "error: do not know where to download the toolkit from. Use --repo OWNER/REPO or set TOOLKIT_REPOSITORY in" >&2
    echo "thesis-toolkit/tools/scripts/tools.env." >&2
    exit 2
fi
case $repository in
    *[!A-Za-z0-9._/-]* | /* | */)
        echo "error: invalid repository: $repository" >&2
        exit 2
        ;;
esac
case $reference in
    *[!A-Za-z0-9._/-]* | -*)
        echo "error: invalid ref: $reference" >&2
        exit 2
        ;;
esac

work_directory=$(mktemp -d) || exit 1
trap 'rm -rf "$work_directory" "$0"' EXIT HUP INT TERM

download() {
    if command -v curl >/dev/null 2>&1; then
        curl -fsSL "$1" -o "$2"
    elif command -v wget >/dev/null 2>&1; then
        wget -q -O "$2" "$1"
    else
        echo "error: curl or wget is required to download the toolkit." >&2
        return 1
    fi
}

# Sem REF: a última release; se o repositório não tem release, o branch padrão.
if [ -z "$reference" ]; then
    reference=$default_reference
    if [ -z "${THESIS_TOOLKIT_ARCHIVE_URL:-}" ] && command -v curl >/dev/null 2>&1; then
        if curl -fsSL "https://api.github.com/repos/$repository/releases/latest" -o "$work_directory/release.json" 2>/dev/null; then
            latest_tag=$(sed -n 's/.*"tag_name"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' "$work_directory/release.json" | head -n 1)
            case $latest_tag in
                '' | *[!A-Za-z0-9._/-]*) ;;
                *) reference=$latest_tag ;;
            esac
        fi
    fi
fi

archive_url=${THESIS_TOOLKIT_ARCHIVE_URL:-https://codeload.github.com/$repository/tar.gz/$reference}
echo "==> official toolkit: $repository ($reference)"

# Commit da versão remota, só para informar e evitar atualizar à toa.
remote_version=
if [ -z "${THESIS_TOOLKIT_ARCHIVE_URL:-}" ] && command -v curl >/dev/null 2>&1; then
    if curl -fsSL -H 'Accept: application/vnd.github.sha' \
        "https://api.github.com/repos/$repository/commits/$reference" -o "$work_directory/sha" 2>/dev/null; then
        remote_version=$(tr -d '\r\n ' <"$work_directory/sha" | cut -c1-40)
    fi
fi
installed_file="$toolkit_directory/.toolkit-version"
installed_version=
[ -f "$installed_file" ] && installed_version=$(awk '{print $3}' "$installed_file" | head -n 1)

if [ -n "$remote_version" ] && [ "$remote_version" = "$installed_version" ] && [ -z "$force" ]; then
    echo "already on the latest version ($(printf '%s' "$remote_version" | cut -c1-12)). Use --force to reapply."
    exit 0
fi

# Alterações locais não commitadas em thesis-toolkit/ (só se for um repositório Git). O arquivo
# .toolkit-version é escrito por este próprio comando e fica de fora.
if [ -z "$force" ] && command -v git >/dev/null 2>&1 &&
    git -C "$repository_root" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    local_changes=$(git -C "$repository_root" status --porcelain -- thesis-toolkit ':!thesis-toolkit/.toolkit-version' 2>/dev/null)
    if [ -n "$local_changes" ]; then
        echo "error: there are uncommitted changes in thesis-toolkit/:" >&2
        printf '%s\n' "$local_changes" | head -n 10 >&2
        echo "Commit (or stash) before updating, or use --force." >&2
        exit 1
    fi
fi

echo "==> downloading $archive_url"
download "$archive_url" "$work_directory/toolkit.tar.gz" || {
    echo "error: could not download the toolkit (check the network and the release/branch name)." >&2
    exit 1
}
mkdir -p "$work_directory/extracted"
tar -xzf "$work_directory/toolkit.tar.gz" -C "$work_directory/extracted" || {
    echo "error: the downloaded file is not a valid .tar.gz." >&2
    exit 1
}
new_toolkit=
for candidate in "$work_directory"/extracted/*/thesis-toolkit; do
    [ -d "$candidate" ] && new_toolkit=$candidate && break
done
[ -n "$new_toolkit" ] || {
    echo "error: the downloaded repository has no thesis-toolkit/ folder." >&2
    exit 1
}

# Versão do toolkit (um arquivo só: .thesis-toolkit.version, que viaja com o thesis-toolkit/).
# O workflow de release grava esse arquivo na main DEPOIS da tag; por isso, ao baixar uma tag
# vX.Y.Z, a versão vem do nome da tag e o arquivo baixado é acertado antes de comparar.
version_of() { [ -f "$1" ] && tr -d '
 ' <"$1" || printf 'unknown'; }
case $reference in
    v[0-9]*.[0-9]*.[0-9]*) printf '%s
' "${reference#v}" >"$new_toolkit/.thesis-toolkit.version" ;;
esac
echo "==> toolkit version: $(version_of "$toolkit_directory/.thesis-toolkit.version") -> $(version_of "$new_toolkit/.thesis-toolkit.version")"

# O que muda.
changed_list="$work_directory/changed"
replaced_list="$work_directory/replaced"
: >"$changed_list"
: >"$replaced_list"
new_count=0
changed_count=0
(cd "$new_toolkit" && find . -type f | sed 's#^\./##' | sort) >"$work_directory/files"
while IFS= read -r relative_path; do
    if [ ! -e "$toolkit_directory/$relative_path" ]; then
        printf '  [new]        %s\n' "$relative_path" >>"$changed_list"
        new_count=$((new_count + 1))
    elif ! cmp -s "$new_toolkit/$relative_path" "$toolkit_directory/$relative_path"; then
        printf '  [updated]    %s\n' "$relative_path" >>"$changed_list"
        printf '%s\n' "$relative_path" >>"$replaced_list"
        changed_count=$((changed_count + 1))
    fi
done <"$work_directory/files"

total=$((new_count + changed_count))
if [ "$total" -eq 0 ]; then
    echo "nothing to update: thesis-toolkit/ is already identical to $reference."
    exit 0
fi
head -n 60 "$changed_list"
[ "$total" -le 60 ] || echo "  ... and $((total - 60)) more file(s)"
echo "$new_count new, $changed_count updated."

if [ -n "$dry_run" ]; then
    echo "(dry run: nothing was written)"
    exit 0
fi

# Confirmação antes de copiar e de executar o que foi baixado.
if [ -z "$assume_yes" ]; then
    answer=
    asked=
    # THESIS_NO_TTY=1 (CI, testes) nunca tenta ler do terminal: exige --yes.
    if [ -z "${THESIS_NO_TTY:-}" ] && { [ -t 0 ] || [ -r /dev/tty ]; }; then
        printf 'Apply the update? The %s replaced file(s) go to a backup. [y/N]: ' "$changed_count" >&2
        # O redirecionamento de /dev/tty pode falhar (sem terminal): o grupo silencia o erro do sh.
        if { read -r answer </dev/tty; } 2>/dev/null; then
            asked=1
        else
            printf '
' >&2
        fi
    fi
    if [ -z "$asked" ]; then
        echo "error: no terminal to confirm; use --yes to apply without asking." >&2
        exit 1
    fi
    case $answer in
        y | Y | yes | s | S | sim) ;;
        *)
            echo "cancelled."
            exit 1
            ;;
    esac
fi

# Backup dos arquivos que serão substituídos.
backup_directory=
if [ "$changed_count" -gt 0 ]; then
    backup_directory="$repository_root/thesis/.local/backup/toolkit-$(date +%Y%m%d%H%M)"
    while IFS= read -r relative_path; do
        mkdir -p "$backup_directory/$(dirname -- "$relative_path")" &&
            cp -- "$toolkit_directory/$relative_path" "$backup_directory/$relative_path" || {
            echo "error: could not write the backup to $backup_directory" >&2
            exit 1
        }
    done <"$replaced_list"
    echo "==> backup of the replaced files in ${backup_directory#"$repository_root"/}/"
fi

cp -R "$new_toolkit/." "$toolkit_directory/" || exit 1
printf '%s %s %s\n' "$repository" "$reference" "${remote_version:-unknown}" >"$installed_file"
echo "==> thesis-toolkit/ updated to $reference."

# Raiz e thesis/: só mescla e cria o que falta (nunca sobrescreve o que é seu).
setup_root="$toolkit_directory/tools/scripts/setup-root.sh"
if [ -f "$setup_root" ]; then
    echo "==> setup-root --skip (merges the root; thesis/ only gains what is missing)"
    sh "$setup_root" --skip
fi
echo "done. Review the changes with: git status"
