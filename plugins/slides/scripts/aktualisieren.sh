#!/usr/bin/env bash
# Sucht eine neuere Slide-Studio-Version und installiert sie. Ohne Installation (macOS, Git Bash unter Windows).
#
#   bash aktualisieren.sh            suchen und, wenn neuer, aktualisieren
#   bash aktualisieren.sh --pruefen  nur anzeigen, was gefunden wurde
#
# Woher, steht in quelle.conf (je nach Fassung: synchronisierter Ordner oder GitHub). Gesucht wird in dieser Reihenfolge:
#   1. direkter Download der neuesten ZIP (SS_DIREKT, z. B. GitHub-Release), falls gesetzt und curl vorhanden
#   2. im synchronisierten Ordner (SS_SYNC_MUSTER, z. B. ein per Cloud-Speicher eingebundener Ordner)
#   3. im Download-Ordner (Slide-Studio*.zip)
# Findet sich nichts Neueres, endet das Skript mit Code 3 und nennt den Link zum Herunterladen.
set -euo pipefail
pruefen=0; [ "${1:-}" = "--pruefen" ] && pruefen=1
HIER="$(cd "$(dirname "$0")" && pwd)"
source "$HIER/_gemeinsam.sh"
SS_LINK=""; SS_SYNC_MUSTER=""; SS_DIREKT=""
[ -f "$HIER/quelle.conf" ] && source "$HIER/quelle.conf"
LINK="$SS_LINK"

# Installierte Version: geöffneter Arbeitsordner, sonst Dokumente › Slide Studio (dorthin installiert installieren.sh)
if [ -d "$PWD/slide-studio" ]; then ordner="$PWD"; else ordner="$(ss_dokumente)/Slide Studio"; fi
v_alt="$(ss_version "$ordner")"
echo "Installiert: ${v_alt:-unbekannt} ($ordner)"

kandidaten=()
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
if [ -n "$SS_DIREKT" ] && command -v curl >/dev/null 2>&1; then
  if curl -fsSL --max-time 120 -o "$tmp/Slide-Studio-direkt.zip" "$SS_DIREKT" 2>/dev/null; then
    kandidaten+=("$tmp/Slide-Studio-direkt.zip")
  else
    echo "Hinweis: Download von $SS_DIREKT nicht möglich (offline?). Suche auf dem Rechner weiter."
  fi
fi
if [ -n "$SS_SYNC_MUSTER" ]; then
  for d in "$HOME"/Library/CloudStorage/*/*"$SS_SYNC_MUSTER" "$HOME"/OneDrive*/*"$SS_SYNC_MUSTER" "$HOME"/*/*"$SS_SYNC_MUSTER" "$HOME"/OneDrive*/*/*"$SS_SYNC_MUSTER"; do
    [ -f "$d/Slide-Studio.zip" ] && kandidaten+=("$d/Slide-Studio.zip")
    for z in "$d"/Slide-Studio\ Versionen/Slide-Studio_*.zip; do [ -f "$z" ] && kandidaten+=("$z"); done
  done
fi
for z in "$HOME"/Downloads/Slide-Studio*.zip; do [ -f "$z" ] && kandidaten+=("$z"); done

beste=""; v_beste=""
for z in ${kandidaten[@]+"${kandidaten[@]}"}; do
  t="$tmp/$(date +%s%N 2>/dev/null || echo $RANDOM)"; mkdir -p "$t"
  ss_entpacken "$z" "$t" >/dev/null 2>&1 || continue
  k="$(find "$t" -maxdepth 3 -type d -name slide-studio | head -n 1)"; [ -n "$k" ] || continue
  v="$(ss_version "$(dirname "$k")")"
  echo "Gefunden: ${v:-unbekannt}  $z"
  if [ -z "$v_beste" ] || ss_neuer "$v" "$v_beste"; then beste="$z"; v_beste="$v"; fi
done

if [ -z "$beste" ] || ! ss_neuer "$v_beste" "$v_alt"; then
  echo "KEINE_NEUERE_VERSION"
  if [ -z "$beste" ]; then echo "Keine Slide-Studio-ZIP gefunden (weder online noch im synchronisierten Ordner noch in Downloads)."; fi
  [ -n "$LINK" ] && echo "Neueste Version zum Herunterladen: $LINK"
  exit 3
fi
echo "NEUER=$v_beste"
echo "QUELLE=$beste"
[ $pruefen -eq 1 ] && exit 0
bash "$HIER/installieren.sh" "$beste"
