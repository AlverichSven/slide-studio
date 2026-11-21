#!/usr/bin/env bash
# Installiert Slide Studio aus der ZIP nach „Dokumente › Slide Studio“ oder bringt einen vorhandenen Ordner auf die Version der ZIP.
# Ohne Installation: nur bash und Bordmittel (macOS, Git Bash unter Windows).
#
#   bash installieren.sh <Slide-Studio.zip> [--erzwingen]
#
# - Kein Ordner vorhanden: wird neu angelegt.
# - Ordner vorhanden: Kit, Befehle und Hilfeseiten werden ersetzt, CLAUDE.md (bis auf die Versionszeilen), input/, output/ und
#   meine-designs/ bleiben unverändert. Die alte Kit-Version wird gesichert.
# - Gleiche oder ältere Version: nichts zu tun (mit --erzwingen trotzdem).
# Am Ende öffnet sich der Ordner und der Spickzettel SO-GEHTS.html.
set -euo pipefail
erzwingen=0; args=()
for a in "$@"; do if [ "$a" = "--erzwingen" ]; then erzwingen=1; else args+=("$a"); fi; done
[ ${#args[@]} -eq 1 ] || { sed -n '2,12p' "$0"; exit 1; }
source "$(cd "$(dirname "$0")" && pwd)/_gemeinsam.sh"
zip="${args[0]}"
[ -f "$zip" ] || { echo "Abbruch: $zip nicht gefunden." >&2; exit 1; }

tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
ss_entpacken "$zip" "$tmp"
kit="$(find "$tmp" -maxdepth 3 -type d -name slide-studio | head -n 1)"
[ -n "$kit" ] || { echo "Abbruch: Die ZIP-Datei enthält kein Slide Studio." >&2; exit 1; }
neu="$(dirname "$kit")"
v_neu="$(ss_version "$neu")"

dok="$(ss_dokumente)"; ziel="$dok/Slide Studio"
if [ ! -d "$ziel" ]; then
  mkdir -p "$dok"
  cp -R "$neu" "$ziel"
  echo "OK: Slide Studio ${v_neu:-} neu installiert in: $ziel"
  aktion=neu
else
  if [ ! -d "$ziel/slide-studio" ]; then
    echo "Hinweis: $ziel gibt es schon, aber ohne Kit-Ordner slide-studio/ (vermutlich Plugin-Installation)." >&2
    echo "Plugin-Nutzer aktualisieren mit: git -C ~/slide-studio-kit pull && claude plugin marketplace update slide-studio" >&2
    exit 2
  fi
  v_alt="$(ss_version "$ziel")"
  if [ $erzwingen -eq 0 ] && ! ss_neuer "$v_neu" "$v_alt"; then
    echo "OK: Slide Studio ist bereits aktuell (installiert: ${v_alt:-unbekannt}, ZIP: ${v_neu:-unbekannt}). Nichts geändert."
    echo "ORDNER=$ziel"; exit 0
  fi
  (cd "$ziel" && bash "$kit/scripts/zip_aktualisieren.sh" "$zip")
  echo "OK: Slide Studio von ${v_alt:-unbekannt} auf ${v_neu:-unbekannt} aktualisiert: $ziel"
  aktion=update
fi
[ -f "$ziel/slide-studio/NEU.md" ] && { echo; echo "Was ist neu:"; sed -n '1,30p' "$ziel/slide-studio/NEU.md"; }
echo "ORDNER=$ziel"
echo "VERSION=${v_neu:-unbekannt}"
echo "AKTION=$aktion"
ss_oeffnen "$ziel"
[ -f "$ziel/SO-GEHTS.html" ] && ss_oeffnen "$ziel/SO-GEHTS.html"
