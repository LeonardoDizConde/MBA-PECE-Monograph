# shellcheck shell=sh
# thesis-toolkit/tools/scripts/shell/lib/adapters/menu.sh: menu de terminal com setas (stty + dd, POSIX puro)
# Biblioteca carregada (".") pelo dev.sh, não executada. Espelha devtools/adapters/menu.py.

# Lê uma tecla do terminal (modo cru via stty) e imprime: up, down, enter, cancel ou o
# caractere. Seta = ESC [ A/B; ESC sozinho só cancela depois de mais uma tecla (limite do sh).
read_menu_key() {
    first_byte=$(dd bs=1 count=1 2>/dev/null)
    case $first_byte in
        '') echo enter ;;
        q | Q) echo cancel ;;
        k) echo up ;;
        j) echo down ;;
        "$(printf '\033')")
            second_byte=$(dd bs=1 count=1 2>/dev/null)
            third_byte=$(dd bs=1 count=1 2>/dev/null)
            case "$second_byte$third_byte" in
                '[A') echo up ;;
                '[B') echo down ;;
                *) echo cancel ;;
            esac
            ;;
        *) echo "$first_byte" ;;
    esac
}

# Desenha as linhas de $1 (uma opção por linha), com o ponteiro na de número $2.
draw_menu() {
    printf '%s\n' "$1" | {
        menu_index=1
        while IFS= read -r menu_option; do
            if [ "$menu_index" -eq "$2" ]; then pointer='>'; else pointer=' '; fi
            printf '\033[K  %s %s. %s\n' "$pointer" "$menu_index" "$menu_option"
            menu_index=$((menu_index + 1))
        done
    }
}

# choose_from_menu <título> <opções, uma por linha>: imprime a LINHA escolhida. Falha (sem
# imprimir) se não houver terminal interativo, não houver opções ou se cancelarem. Os desenhos
# vão para a saída de erro, para a escolha poder ser capturada com $(...).
choose_from_menu() {
    [ -t 0 ] && [ -t 2 ] || return 1
    [ -n "$2" ] || return 1
    saved_terminal=$(stty -g 2>/dev/null) || return 1
    option_count=$(printf '%s\n' "$2" | wc -l | tr -d ' ')
    selected=1
    printf '%s  (arrows or 1-%s, Enter confirms, q cancels)\n' "$1" "$option_count" >&2
    trap 'stty "$saved_terminal"; exit 130' INT TERM
    stty -icanon -echo min 1 time 0
    draw_menu "$2" "$selected" >&2
    while :; do
        key=$(read_menu_key)
        case $key in
            enter) break ;;
            cancel) stty "$saved_terminal"; trap - INT TERM; return 1 ;;
            up) selected=$((selected - 1)); [ "$selected" -ge 1 ] || selected=$option_count ;;
            down) selected=$((selected + 1)); [ "$selected" -le "$option_count" ] || selected=1 ;;
            [1-9]) [ "$key" -le "$option_count" ] && selected=$key ;;
        esac
        printf '\033[%sA' "$option_count" >&2
        draw_menu "$2" "$selected" >&2
    done
    stty "$saved_terminal"
    trap - INT TERM
    printf '%s\n' "$2" | sed -n "${selected}p"
}
