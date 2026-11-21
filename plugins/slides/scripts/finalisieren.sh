#!/usr/bin/env bash
# Erzeugt aus einer (im Browser bearbeiteten) Slide-Studio-HTML die finale Version ohne Bearbeiten-Modus.
# Ohne Installation: nur bash und sed – auf macOS und in Git Bash (Windows).
#
#   bash finalisieren.sh <entwurf.html> [<ausgabeordner>] [--ohne-workshop]
#
# Schreibt <thema>__YYYY-MM-DD_HHMM_final.html (Standard: Ordner der Eingabe). Überschreibt nichts.
# Das Änderungsprotokoll des Bearbeiten-Modus (#ss-aenderungen, enthält frühere Formulierungen) wird immer entfernt.
# Ein Workshop-Modus bleibt erhalten; mit --ohne-workshop werden er und alle darin erfassten Einträge entfernt.
set -euo pipefail
ohne_ws=0; args=()
for a in "$@"; do if [ "$a" = "--ohne-workshop" ]; then ohne_ws=1; else args+=("$a"); fi; done
[ ${#args[@]} -ge 1 ] && [ ${#args[@]} -le 2 ] || { sed -n '2,10p' "$0"; exit 1; }
source "$(cd "$(dirname "$0")" && pwd)/_gemeinsam.sh"
src="${args[0]}"; ziel_dir="${args[1]:-$(dirname "$src")}"; mkdir -p "$ziel_dir"
basis="$(basename "$src")"; basis="${basis%.*}"
thema="$(printf '%s' "$basis" | sed -E 's/__[0-9]{4}-[0-9]{2}-[0-9]{2}_[0-9]{4}.*$//; s/( \([0-9]+\))+$//')"
stempel="$(ss_stempel)"; ziel="$ziel_dir/${thema}__${stempel}_final.html"; i=2
while [ -e "$ziel" ]; do ziel="$ziel_dir/${thema}__${stempel}_final_v$i.html"; i=$((i + 1)); done

if grep -q 'SLIDE-STUDIO-EDITOR:BEGIN' "$src"; then hinweis="Editor entfernt"; else hinweis="kein Editor-Modul gefunden"; fi
ws_regeln=()
if [ $ohne_ws -eq 1 ]; then
  ws_regeln=(-e '/<!-- SLIDE-STUDIO-WORKSHOP:BEGIN/,/<!-- SLIDE-STUDIO-WORKSHOP:END -->/d'
             -e 's#<script type="application/json" id="ws-data">[^<]*</script>##g' -e 's/ ws-open//g')
  hinweis="$hinweis, Workshop-Modus entfernt"
elif grep -q 'SLIDE-STUDIO-WORKSHOP:BEGIN' "$src"; then
  hinweis="$hinweis, Workshop-Modus bleibt erhalten"
fi
sed -e '/<!-- SLIDE-STUDIO-EDITOR:BEGIN/,/<!-- SLIDE-STUDIO-EDITOR:END -->/d' \
    ${ws_regeln[@]+"${ws_regeln[@]}"} \
    -e 's#<script type="application/json" id="ss-aenderungen">[^<]*</script>##g' \
    -e 's/ ss-open//g; s/ ss-pick//g; s/ ss-hl//g; s/ class=""//g' "$src" > "$ziel"
echo "OK: $ziel ($hinweis)."
