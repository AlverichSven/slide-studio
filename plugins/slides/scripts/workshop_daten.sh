#!/usr/bin/env bash
# Liest die im Workshop-Modus erfassten Einträge aus einer gespeicherten Slide-Studio-HTML (Grundlage für /slides:protokoll).
# Ohne Installation: nur bash und awk (macOS, Git Bash).
#
#   bash workshop_daten.sh <datei.html | sicherung.json>
#
# Gibt die Konfiguration (Titel, Termine), die Einträge samt Entscheidungen und Änderungsprotokoll sowie ein vorhandenes
# Änderungsprotokoll des Bearbeiten-Modus als JSON aus. Bei mehreren Datenblöcken in einer Datei
# werden alle ausgegeben; gleiche Einträge (gleiche id) mit dem jüngsten Stand (mod) zählen.
set -euo pipefail
[ $# -eq 1 ] || { sed -n '2,8p' "$0"; exit 1; }
datei="$1"
case "$datei" in
  *.json) echo "=== EINTRÄGE (JSON-Sicherung) ==="; cat "$datei"; echo; exit 0 ;;
esac
awk '
function block(name, id, s,  p, q, rest, out) {
  out = ""; rest = s
  while ((p = index(rest, "id=\"" id "\"")) > 0) {
    rest = substr(rest, p); q = index(rest, ">"); rest = substr(rest, q + 1)
    p = index(rest, "</script>"); out = out substr(rest, 1, p - 1) "\n"; rest = substr(rest, p)
  }
  if (out != "") printf "=== %s ===\n%s", name, out
  return out != ""
}
{ alles = alles $0 "\n" }
END {
  block("KONFIGURATION", "ws-config", alles)
  block("ÄNDERUNGEN IM BEARBEITEN-MODUS", "ss-aenderungen", alles)
  if (!block("EINTRÄGE", "ws-data", alles)) { print "Keine Workshop-Einträge in der Datei gefunden. Im Browser im Workshop-Modus „HTML speichern“ oder „Sicherung (JSON) exportieren“ nutzen." > "/dev/stderr"; exit 2 }
}' "$datei"
