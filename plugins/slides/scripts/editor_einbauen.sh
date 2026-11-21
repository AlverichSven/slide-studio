#!/usr/bin/env bash
# Baut den Bearbeiten-Modus (templates/editor-modul.html) in eine Slide-Studio-HTML ein.
# Kurzform für: bash modul_einbauen.sh <datei.html> bearbeiten
#
#   bash editor_einbauen.sh <datei.html>
#
# Ändert die Datei direkt. Andere Module und Datenblöcke bleiben erhalten, die Reihenfolge regelt _module_ordnen.awk.
set -euo pipefail
[ $# -eq 1 ] || { sed -n '2,8p' "$0"; exit 1; }
exec bash "$(cd "$(dirname "$0")" && pwd)/modul_einbauen.sh" "$1" bearbeiten
