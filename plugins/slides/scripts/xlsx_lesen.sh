#!/usr/bin/env bash
# Liest eine Excel-Datei (.xlsx/.xlsm) ohne Installation aus: nur bash, awk, tr (macOS, Git Bash).
#
#   bash xlsx_lesen.sh <datei.xlsx> <ausgabeordner>
#
# Ergebnis: <ausgabeordner>/tabellen.md (alle Blätter als Tabellen, je Blatt höchstens 60 Zeilen, für den Überblick),
# <ausgabeordner>/<blatt>.csv (vollständig, Trennzeichen „;“), <ausgabeordner>/xml/ (entpackte Originaldateien).
# Werte: Zahlen mit Punkt als Dezimaltrenner, Formeln mit ihrem zuletzt in Excel berechneten Ergebnis, Datumswerte als
# Excel-Seriennummer (Tage seit 30.12.1899; 45658 = 01.01.2025). Formatierung, Diagramme und ausgeblendete Zeilen werden nicht ausgewertet.
set -euo pipefail
[ $# -eq 2 ] || { sed -n '2,10p' "$0"; exit 1; }
source "$(cd "$(dirname "$0")" && pwd)/_gemeinsam.sh"
xlsx="$1"; aus="$2"; xml="$aus/xml"; md="$aus/tabellen.md"
rm -rf "$xml"; ss_entpacken "$xlsx" "$xml"
[ -f "$xml/xl/workbook.xml" ] || { echo "Abbruch: keine gültige Excel-Datei (.xlsx)." >&2; exit 1; }
mkdir -p "$aus"
export LC_ALL=C   # awk arbeitet bytegenau; Zeichencodes wie &#228; werden unten selbst in UTF-8 übersetzt

zeilen() { tr -d '\r\n' < "$1" | tr '>' '\n'; }
# awk-Funktion: XML-Entities und Zeichencodes (&#228; &#x20AC;) in UTF-8-Text übersetzen
DEK='
function utf8(cp) {
  if (cp < 128) return sprintf("%c", cp)
  if (cp < 2048) return sprintf("%c%c", 192 + int(cp / 64), 128 + cp % 64)
  if (cp < 65536) return sprintf("%c%c%c", 224 + int(cp / 4096), 128 + int(cp / 64) % 64, 128 + cp % 64)
  return sprintf("%c%c%c%c", 240 + int(cp / 262144), 128 + int(cp / 4096) % 64, 128 + int(cp / 64) % 64, 128 + cp % 64)
}
function hexwert(h,  i, n) { n = 0; h = tolower(h); for (i = 1; i <= length(h); i++) n = n * 16 + index("0123456789abcdef", substr(h, i, 1)) - 1; return n }
function dek(s,  out, p, e, ref) {
  out = ""
  while ((p = index(s, "&")) > 0) {
    out = out substr(s, 1, p - 1); s = substr(s, p); e = index(s, ";")
    if (e == 0 || e > 12) { out = out "&"; s = substr(s, 2); continue }
    ref = substr(s, 2, e - 2); s = substr(s, e + 1)
    if (ref ~ /^#[xX][0-9a-fA-F]+$/) out = out utf8(hexwert(substr(ref, 3)))
    else if (ref ~ /^#[0-9]+$/) out = out utf8(substr(ref, 2) + 0)
    else if (ref == "amp") out = out "&"; else if (ref == "lt") out = out "<"; else if (ref == "gt") out = out ">"
    else if (ref == "quot") out = out "\""; else if (ref == "apos") out = out "'\''"
    else out = out "&" ref ";"
  }
  return out s
}'

# Gemeinsame Texte (sharedStrings): eine Zeile je Eintrag, Reihenfolge = Index
ss="$aus/.shared.txt"; : > "$ss"
if [ -f "$xml/xl/sharedStrings.xml" ]; then
  zeilen "$xml/xl/sharedStrings.xml" | awk "$DEK"'
    /^<si( |$)/ { s = ""; imSi = 1; next }
    /^<\/si$/ { gsub(/\t/, " ", s); print dek(s); imSi = 0; next }
    imSi && /^<t( |$|\/)/ { if ($0 !~ /\/$/) imT = 1; next }
    imT { t = $0; sub(/<\/t$/, "", t); s = s t; imT = 0 }
  ' > "$ss"
fi

# Blätter in Arbeitsmappen-Reihenfolge: Name und Datei (über die Beziehungen)
blaetter="$aus/.blaetter.txt"
zeilen "$xml/xl/_rels/workbook.xml.rels" | awk '/^<Relationship /{ id = $0; sub(/.*Id="/, "", id); sub(/".*/, "", id); z = $0; sub(/.*Target="/, "", z); sub(/".*/, "", z); print id "\t" z }' > "$aus/.rels.txt"
zeilen "$xml/xl/workbook.xml" | awk -F'\t' "$DEK"'
  NR == FNR { rel[$1] = $2; next }
  /^<sheet / { n = $0; sub(/.*name="/, "", n); sub(/".*/, "", n); id = $0; sub(/.*r:id="/, "", id); sub(/".*/, "", id); z = rel[id]; sub(/^\/?xl\//, "", z); print dek(n) "\t" z }
' "$aus/.rels.txt" - > "$blaetter"

{ echo "# $(basename "$xlsx")"; echo; printf 'Blätter: '; cut -f1 "$blaetter" | awk 'NR > 1 { printf ", " } { printf "%s", $0 } END { print "" }'; } > "$md"
while IFS=$'\t' read -r name ziel; do
  datei="$xml/xl/$ziel"; [ -f "$datei" ] || continue
  sicher="$(printf '%s' "$name" | sed 's#[/\\:*?"<>|; ]#_#g')"
  csv="$aus/${sicher:-blatt}.csv"; teil="$aus/.md.txt"; : > "$teil"
  zeilen "$datei" | awk -v SS="$ss" -v MD="$teil" "$DEK"'
    function spalte(ref,  s, i, n) { s = ref; gsub(/[0-9]/, "", s); n = 0; for (i = 1; i <= length(s); i++) n = n * 26 + index("ABCDEFGHIJKLMNOPQRSTUVWXYZ", substr(s, i, 1)); return n }
    function csvwert(v) { if (v ~ /[;"]/) { gsub(/"/, "\"\"", v); v = "\"" v "\"" } return v }
    function mdwert(v) { gsub(/\|/, "\\|", v); return v }
    function zeile_aus(  i, s, m) {
      s = ""; m = "|"
      for (i = 1; i <= maxc; i++) { v = (i in w) ? w[i] : ""; s = s (i > 1 ? ";" : "") csvwert(v); m = m " " mdwert(v) " |" }
      print s; zeilen_md++
      if (zeilen_md <= 60) { print m >> MD; if (zeilen_md == 1) { t = "|"; for (i = 1; i <= maxc; i++) t = t "---|"; print t >> MD } }
      delete w; maxc = 0
    }
    BEGIN { n = 0; while ((getline l < SS) > 0) str[n++] = l; close(SS); letzte = 0; zeilen_md = 0 }
    /^<row( |$)/ { r = $0; sub(/.*r="/, "", r); sub(/".*/, "", r); r += 0; while (letzte + 1 < r) { print ""; letzte++ } maxc = 0; next }
    /^<\/row$/ { zeile_aus(); letzte++; next }
    /^<c( |$)/ { ref = $0; sub(/.*r="/, "", ref); sub(/".*/, "", ref); typ = ""; if ($0 ~ / t="/) { typ = $0; sub(/.* t="/, "", typ); sub(/".*/, "", typ) } c = spalte(ref); if (c > maxc) maxc = c; next }
    /^<v( |$)/ { imV = 1; next }
    imV { v = $0; sub(/<\/v$/, "", v); w[c] = (typ == "s") ? str[v + 0] : (typ == "b" ? (v == "1" ? "WAHR" : "FALSCH") : dek(v)); imV = 0; next }
    /^<t( |$)/ && typ == "inlineStr" { imT = 1; next }
    imT { v = $0; sub(/<\/t$/, "", v); w[c] = dek(v); imT = 0; next }
  ' > "$csv"
  { echo; echo "## Blatt: $name"; echo "_Datei: $(basename "$csv"), $(grep -c '' "$csv" | tr -d ' ') Zeilen_"; echo; cat "$teil"; } >> "$md"
done < "$blaetter"
rm -f "$ss" "$aus/.rels.txt" "$blaetter" "$aus/.md.txt"
echo "OK: $(grep -c '^## Blatt' "$md") Blatt/Blätter gelesen → $md"
