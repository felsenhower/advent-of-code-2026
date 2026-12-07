#!/usr/bin/env bash

set -euo pipefail
IFS=$'\n\t'

[ "${SHELLCHECK:-0}" == "1" ] && shellcheck "$0"

outfile="$(mktemp --suffix '.pdf')"

function cleanup() {
    rm -f "$outfile"
}

trap cleanup EXIT

(
    echo 'digraph {'
    echo 'normalize=true'
    awk -F '[-,]' '{
        printf("%s -> {", $1)
        for (i = 2; i <= NR + 1; i++) {
        printf("%s ", $i)
        }
        print("}")
    }' "$1"
    echo '}'
) | neato -Tpdf > "$outfile"

xdg-open "$outfile"

read -r

