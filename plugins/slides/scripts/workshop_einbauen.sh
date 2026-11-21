#!/usr/bin/env bash
# Baut den Workshop-Modus (templates/workshop-modul.html) in eine Slide-Studio-HTML ein: Notizen, Entscheidungen,
# To-dos und offene Fragen live im Termin mitschreiben. Kurzform für: bash modul_einbauen.sh <datei.html> workshop [<konfiguration.json>]
#
#   bash workshop_einbauen.sh <datei.html> [<konfiguration.json>]
#
# Die Konfiguration (Titel, Speicher-ID, Termine, Personen, Start-Hinweis) ist optional. Ohne Angabe bleibt eine
# vorhandene Konfiguration erhalten, sonst werden Titel und ID aus der Datei abgeleitet. Bereits erfasste Einträge bleiben erhalten.
set -euo pipefail
[ $# -ge 1 ] && [ $# -le 2 ] || { sed -n '2,9p' "$0"; exit 1; }
exec bash "$(cd "$(dirname "$0")" && pwd)/modul_einbauen.sh" "$1" workshop ${2:+"$2"}
