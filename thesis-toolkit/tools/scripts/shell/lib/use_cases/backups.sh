# shellcheck shell=sh
# thesis-toolkit/tools/scripts/shell/lib/use_cases/backups.sh: backups do thesis/main.tex em thesis/.local/backup/<AAAAMMDDHHMM>/ e restore
# Biblioteca carregada (".") pelo dev.sh, não executada. Espelha devtools/use_cases/backups.py.
#
# Toda troca do thesis/main.tex (setup ou restore) guarda antes o arquivo atual numa pasta com ano,
# mês, dia, hora e minuto. O restore também passa pela troca, então o thesis/main.tex de antes dele
# ganha o seu próprio backup e nada se perde.

BACKUP_DIRECTORY=thesis/.local/backup

# Copia o thesis/main.tex atual para uma pasta nova de backup (sem thesis/main.tex, não faz nada).
create_backup() {
    [ -f thesis/main.tex ] || return 0
    backup_id=$(date +%Y%m%d%H%M)
    unique_id=$backup_id
    suffix_number=1
    while [ -e "$BACKUP_DIRECTORY/$unique_id" ]; do # dois backups no mesmo minuto
        suffix_number=$((suffix_number + 1))
        unique_id=$backup_id-$suffix_number
    done
    mkdir -p "$BACKUP_DIRECTORY/$unique_id" || return 1
    cp thesis/main.tex "$BACKUP_DIRECTORY/$unique_id/main.tex" || return 1
    if [ -f thesis/theme.css ]; then
        cp thesis/theme.css "$BACKUP_DIRECTORY/$unique_id/theme.css" || return 1
    fi
    echo "previous thesis/main.tex saved in thesis/.local/backup/$unique_id/"
}

# Ids dos backups, do mais novo para o mais antigo.
list_backup_ids() {
    [ -d "$BACKUP_DIRECTORY" ] || return 0
    for backup_folder in "$BACKUP_DIRECTORY"/*; do
        [ -f "$backup_folder/main.tex" ] || continue
        basename "$backup_folder"
    done | sort -r
}

# Linha do menu: id, data legível e o template daquele thesis/main.tex.
describe_backup() {
    template_of_backup=$(sed -n 's/^\\newcommand{\\templatename}{\([^}]*\)}.*/\1/p' "$BACKUP_DIRECTORY/$1/main.tex" | head -n 1 | tr -d '\r')
    stamp=$(printf '%s' "$1" | cut -c1-12)
    printf '%s  (%s-%s-%s %s:%s)  %s\n' "$1" \
        "$(printf '%s' "$stamp" | cut -c1-4)" "$(printf '%s' "$stamp" | cut -c5-6)" \
        "$(printf '%s' "$stamp" | cut -c7-8)" "$(printf '%s' "$stamp" | cut -c9-10)" \
        "$(printf '%s' "$stamp" | cut -c11-12)" "${template_of_backup:-?}"
}

# Uma linha descritiva por backup (usada no menu e na listagem).
describe_all_backups() {
    for backup_id in $(list_backup_ids); do
        describe_backup "$backup_id"
    done
}

print_restore_usage() {
    echo "usage: make thesis:restore B=<id>   (or: dev restore <id>)"
    echo "Restores thesis/main.tex from a backup (the current one is backed up too)."
    all_backups=$(describe_all_backups)
    if [ -z "$all_backups" ]; then
        echo "No backups yet (they are created when setup replaces thesis/main.tex)."
        return 0
    fi
    echo "backups, newest first:"
    printf '%s\n' "$all_backups" | sed 's/^/  /'
}

command_restore() {
    if [ $# -eq 0 ]; then
        chosen_line=$(choose_from_menu "Which backup to restore?" "$(describe_all_backups)") || {
            print_restore_usage
            return 2
        }
        restore_id=${chosen_line%% *}
    else
        restore_id=$1
    fi
    [ -f "$BACKUP_DIRECTORY/$restore_id/main.tex" ] || fail "backup '$restore_id' does not exist. See the list with: make thesis:restore"
    if [ -f thesis/main.tex ] && cmp -s thesis/main.tex "$BACKUP_DIRECTORY/$restore_id/main.tex"; then
        echo "the current thesis/main.tex is already identical to this backup; nothing to do."
        return 0
    fi
    create_backup || return 1
    cp "$BACKUP_DIRECTORY/$restore_id/main.tex" thesis/main.tex || return 1
    if [ -f "$BACKUP_DIRECTORY/$restore_id/theme.css" ]; then
        cp "$BACKUP_DIRECTORY/$restore_id/theme.css" thesis/theme.css || return 1
    fi
    echo "thesis/main.tex restored from backup $restore_id."
}
