#!/bin/sh
# Usage : documents/pdf.sh fichier.html [sortie.pdf]
set -eu
src=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
out=${2:-${1%.html}.pdf}
chrome=${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}
profil=$(mktemp -d)
trap 'rm -rf "$profil"' EXIT
"$chrome" --headless=new --disable-gpu --user-data-dir="$profil" --virtual-time-budget=8000 --no-pdf-header-footer --print-to-pdf="$out" "file://$src" 2>/dev/null
echo "$out"
