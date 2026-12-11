#!/usr/bin/env bash
# Rend tous les éléments fond vert + le montage complet dans renders/.
# Usage : ./render-all.sh            (tout)
#         ./render-all.sh 04 07      (seulement les éléments dont le nom commence par 04 ou 07 ; "00" = montage)
set -euo pipefail
cd "$(dirname "$0")"
node build-elements.mjs
HF="npx --yes hyperframes@0.10.33"
want() { [ $# -eq 1 ] && return 0; local n="$1"; shift; for p in "$@"; do [[ "$n" == "$p"* ]] && return 0; done; return 1; }
mkdir -p renders
for f in elements/*.html; do
  n="$(basename "$f" .html)"
  want "$n" "$@" || continue
  echo "── $n"
  $HF render -c "$f" -o "renders/$n.mp4" --fps 30 --quality high --quiet
done
if want "00-habillage-complet" "$@"; then
  echo "── 00-habillage-complet-fond-vert"
  $HF render -o "renders/00-habillage-complet-fond-vert.mp4" --fps 30 --quality high --quiet
fi
