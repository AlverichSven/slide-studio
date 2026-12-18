#!/usr/bin/env bash
# Baut ein Slide-Studio-Modul in eine HTML-Datei ein oder bringt es auf die aktuelle Version. Ohne Installation:
# nur bash, awk und mv (macOS, Git Bash).
#
#   bash modul_einbauen.sh <datei.html> <modul> [<workshop-konfiguration.json>]
#
#   bearbeiten     Bearbeiten-Modus (✎, Taste E): Texte und Schriftgrößen im Browser ändern, Änderungsprotokoll
#   workshop       Workshop-Modus (Taste W): Mitschrift, Entscheidungen, To-dos; optional mit Konfiguration
#   praesentation  Präsentieren: Referentenansicht (P), Laser (L), Spotlight (S), Zeichnen (Z), Schwarzbild (B), Handout (H)
#   scrolly        Bewegung und Scrollytelling: einblenden, hochzählen, stehende Grafik mit Schritten, Lesefortschritt,
#                  Scroll-Bühnen (Pfad, Band), Wortmarke, sanftes Scrollen
#   diagramme      Diagramme aus Daten (Balken, Linie, Donut, Wasserfall)
#
# Ändert die Datei direkt. Alle Module stehen danach in fester Reihenfolge hinter dem Folien-Markup, die übrigen Scripte
# dahinter; vorhandene Module und Datenblöcke bleiben erhalten.
set -euo pipefail
[ $# -ge 2 ] && [ $# -le 3 ] || { sed -n '2,16p' "$0"; exit 1; }
DIR="$(cd "$(dirname "$0")" && pwd)"
datei="$1"; cfg="${3:-}"
case "$2" in
  bearbeiten|editor) M=EDITOR; V=editor-modul.html; hinweis="rechts „✎ Bearbeiten“ oder Taste E. Finale Version: /slides:final" ;;
  workshop) M=WORKSHOP; V=workshop-modul.html; hinweis="rechts „Workshop“ oder Taste W. Protokoll danach: /slides:protokoll" ;;
  praesentation|präsentation) M=PRAESENTATION; V=praesentation-modul.html; hinweis="P Referentenansicht · L Laser · S Spotlight · Z Zeichnen · B Schwarzbild · H Handout · ? Hilfe" ;;
  scrolly|scrollytelling) M=SCROLLY; V=scrolly-modul.html; hinweis="data-einblenden, data-zaehlen, data-scrolly, data-buehne, data-pfad, data-band, data-passend, <html data-sanft> (siehe references/bausteine.md; Prüfung: scripts/scrolly-check.js)" ;;
  diagramme|diagramm) M=DIAGRAMME; V=diagramm-modul.html; hinweis="figure[data-diagramm] mit JSON-Daten (siehe references/diagramme.md)" ;;
  *) echo "Unbekanntes Modul: $2 (bearbeiten, workshop, praesentation, scrolly, diagramme)" >&2; exit 1 ;;
esac
[ -z "$cfg" ] || [ -f "$cfg" ] || { echo "Abbruch: Konfiguration $cfg nicht gefunden." >&2; exit 1; }
[ -z "$cfg" ] || [ "$M" = WORKSHOP ] || { echo "Abbruch: Eine Konfiguration gibt es nur für den Workshop-Modus." >&2; exit 1; }
basis="$(basename "$datei")"; basis="${basis%.*}"
thema="$(printf '%s' "$basis" | sed -E 's/__[0-9]{4}-[0-9]{2}-[0-9]{2}_[0-9]{4}.*$//; s/( \([0-9]+\))+$//')"
tmp="$(mktemp)"

awk -v neu="$M" -v vorlage="$DIR/../templates/$V" -v ws_cfg="$cfg" -v thema="$thema" -f "$DIR/_module_ordnen.awk" "$datei" > "$tmp" 2> "$tmp.n" \
  || { rc=$?; rm -f "$tmp" "$tmp.n"; [ $rc -eq 3 ] && echo "Abbruch: kein </body> gefunden." >&2; exit 1; }
n="$(cat "$tmp.n")"; rm -f "$tmp.n"
mv "$tmp" "$datei"
echo "OK: Modul „$2“ eingebaut in $(basename "$datei") ($n Script(e) dahinter)."
echo "Im Browser: $hinweis"
