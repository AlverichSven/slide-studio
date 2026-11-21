#!/usr/bin/env bash
# Liest eine PowerPoint (.pptx/.potx) ohne Installation aus: nur bash, awk, sed, tr.
# Läuft auf macOS und in Git Bash (Windows). Für die gründlichere Variante mit Positionen, Tabellenstruktur und
# Farben je Form: pptx_extract.py (braucht Python 3).
#
#   bash pptx_lesen.sh <datei.pptx> <ausgabeordner>
#
# Ergebnis: <ausgabeordner>/slides.md (Theme-Farben und -Schriften, je Folie Titel, Texte mit Ebenen, Diagrammwerte,
# Bilder, Notizen), <ausgabeordner>/media/ (Bilder), <ausgabeordner>/xml/ (entpackte Originaldateien).
set -euo pipefail
[ $# -eq 2 ] || { sed -n '2,11p' "$0"; exit 1; }
source "$(cd "$(dirname "$0")" && pwd)/_gemeinsam.sh"
pptx="$1"; aus="$2"; xml="$aus/xml"; md="$aus/slides.md"
rm -rf "$xml"; ss_entpacken "$pptx" "$xml"
[ -f "$xml/ppt/presentation.xml" ] || { echo "Abbruch: keine gültige PowerPoint-Datei." >&2; exit 1; }
mkdir -p "$aus/media"; [ -d "$xml/ppt/media" ] && cp "$xml/ppt/media/"* "$aus/media/" 2>/dev/null || true

# Tags auf eigene Zeilen: aus <a:t>Text</a:t> werden die Zeilen "<a:t" und "Text</a:t"
zeilen() { tr -d '\r\n' < "$1" | tr '>' '\n'; }
entities() { sed -e 's/&lt;/</g; s/&gt;/>/g; s/&quot;/"/g; s/&apos;/'"'"'/g; s/&#x2019;/’/g; s/&amp;/\&/g'; }

# Text einer Folie/Notiz: Absätze, Ebenen, Titel-Platzhalter
text_aus() {
  zeilen "$1" | awk '
    /^<p:sp([ \/]|$)/ { titel = 0 }
    /^<p:ph / && /type="(title|ctrTitle)"/ { titel = 1 }
    /^<p:ph / && /type="subTitle"/ { titel = 2 }
    /^<a:p([ \/]|$)/ { absatz = ""; ebene = 0 }
    /^<a:pPr / { if (match($0, /lvl="[0-9]+"/)) ebene = substr($0, RSTART + 5, RLENGTH - 6) + 0 }
    /^<a:t( |$)/ { imText = 1; next }
    imText { t = $0; sub(/<\/a:t$/, "", t); absatz = absatz t; imText = 0; next }
    /^<a:br/ { absatz = absatz " / " }
    /^<a:tbl$/ { imTab = 1; kopf = 1 }
    /^<\/a:tbl$/ { imTab = 0 }
    imTab && /^<a:tr( |$)/ { zeile = "" }
    imTab && /^<a:tc( |$|\/)/ { zelle = "" }
    imTab && /^<\/a:tc$/ { zeile = zeile " " zelle " |" }
    imTab && /^<\/a:tr$/ { print "|" zeile; if (kopf) { gsub(/[^|]/, "", zeile); s = "|"; for (i = 1; i <= length(zeile); i++) s = s "---|"; print s; kopf = 0 } }
    imTab && /^<\/a:p$/ { if (absatz != "") zelle = (zelle == "" ? absatz : zelle " / " absatz); absatz = ""; next }
    /^<\/a:p$/ {
      if (absatz != "") {
        if (titel == 1) print "**Titel:** " absatz
        else if (titel == 2) print "**Untertitel:** " absatz
        else { e = ""; for (i = 0; i < ebene; i++) e = e "  "; print e "- " absatz }
      }
      absatz = ""
    }'
}

# Folienreihenfolge: presentation.xml (sldIdLst → r:id) + presentation.xml.rels (r:id → Datei)
rels="$xml/ppt/_rels/presentation.xml.rels"
reihenfolge="$(
  zeilen "$xml/ppt/presentation.xml" | awk '/^<p:sldId / { if (match($0, /r:id="[^"]+"/)) print substr($0, RSTART + 6, RLENGTH - 7) }' |
  while read -r rid; do
    zeilen "$rels" | awk -v rid="$rid" '/^<Relationship / && $0 ~ "Id=\"" rid "\"" { if (match($0, /Target="[^"]+"/)) print substr($0, RSTART + 8, RLENGTH - 9) }'
  done | sed 's#^/ppt/##; s#^\.\./##'
)"

{
  echo "# $(basename "$pptx")"
  echo
  echo "_Ausgelesen mit pptx_lesen.sh (ohne Python). Positionen und Formfarben stehen nur in pptx_extract.py._"
  echo
  theme="$(ls "$xml"/ppt/theme/theme*.xml 2>/dev/null | head -n 1 || true)"
  if [ -n "$theme" ]; then
    echo "## Theme"
    zeilen "$theme" | awk '
      /^<a:(dk1|lt1|dk2|lt2|accent[1-6]|hlink)$/ { name = substr($0, 4) }
      name != "" && /^<a:(srgbClr|sysClr) / { if (match($0, /(lastClr|val)="[0-9A-Fa-f]{6}"/)) { v = substr($0, RSTART, RLENGTH); sub(/.*="/, "", v); sub(/"$/, "", v); farben = farben name " #" toupper(v) " · " }; name = "" }
      /^<a:majorFont$/ { art = "Überschrift" } /^<a:minorFont$/ { art = "Text" }
      art != "" && /^<a:latin / { if (match($0, /typeface="[^"]*"/)) schrift = schrift art ": " substr($0, RSTART + 10, RLENGTH - 11) " · "; art = "" }
      END { print "- Farben: " farben; print "- Schriften: " schrift }'
    echo
  fi
  nr=0
  for f in $reihenfolge; do
    nr=$((nr + 1)); datei="$xml/ppt/$f"; [ -f "$datei" ] || continue
    versteckt=""; grep -q 'show="0"' "$datei" && versteckt=" (ausgeblendet)"
    echo "## Folie $nr$versteckt"
    text_aus "$datei" | entities
    srels="$xml/ppt/slides/_rels/$(basename "$f").rels"
    if [ -f "$srels" ]; then
      zeilen "$srels" | awk '/^<Relationship / { if (match($0, /Target="[^"]+"/)) print substr($0, RSTART + 8, RLENGTH - 9) }' | while read -r ziel; do
        case "$ziel" in
          *media/*) echo "- Bild: media/$(basename "$ziel")" ;;
          *charts/chart*)
            c="$xml/ppt/charts/$(basename "$ziel")"
            [ -f "$c" ] && echo "- Diagramm ($(basename "$ziel")): $(zeilen "$c" | awk '/^<c:v$/ { v = 1; next } v { t = $0; sub(/<\/c:v$/, "", t); w = w t " | "; v = 0 } END { print w }' | entities)" ;;
          *diagrams/data*)
            d="$xml/ppt/diagrams/$(basename "$ziel")"
            [ -f "$d" ] && { echo "- SmartArt:"; text_aus "$d" | entities | sed 's/^/  /'; } ;;
          *notesSlides/*)
            n="$xml/ppt/notesSlides/$(basename "$ziel")"
            [ -f "$n" ] && { notiz="$(text_aus "$n" | entities | grep -v '^\*\*Titel' | sed 's/^ *- //' | grep -vE '^[0-9]+$' | tr '\n' ' ')"; [ -n "${notiz// /}" ] && echo "> Notizen: $notiz"; } ;;
        esac
      done
    fi
    echo
  done
} > "$md"
echo "OK: $nr Folien ausgelesen → $md (Bilder in $aus/media/)."
