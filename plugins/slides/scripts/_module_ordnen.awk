# Ordnet das Ende des <body> einer Slide-Studio-HTML neu (von modul_einbauen.sh, editor_einbauen.sh und workshop_einbauen.sh benutzt):
#   Folien-Markup · Module in fester Reihenfolge (EDITOR, WORKSHOP, PRAESENTATION, SCROLLY, DIAGRAMME) · übrige <script>-Blöcke
#   · Datenblöcke (#ws-data, #ss-aenderungen) · </body>
# Bearbeiten- und Workshop-Modus müssen vor allen Scripten stehen, die die Folien zur Laufzeit verändern (Diagramme, Hochzählen).
# Variablen: neu = Modul, das (neu) aus vorlage eingesetzt wird · vorlage = Moduldatei · ws_cfg = JSON-Datei für den Workshop (optional) · thema
# Vorhandene Module bleiben erhalten. Läuft mit BSD-awk (macOS) und gawk (Git Bash). Exit 3, wenn kein </body> gefunden wurde.

function datei_ausgeben(f,  z) { while ((getline z < f) > 0) print z; close(f) }
function json_text(s) { gsub(/\\/, "\\\\", s); gsub(/"/, "\\\"", s); return s }
function ws_ausgeben(  z, imc, cfg) {
  if (ws_cfg != "") { cfg = ""; while ((getline z < ws_cfg) > 0) cfg = cfg z "\n"; close(ws_cfg) }
  else cfg = cfgAlt
  imc = 0
  while ((getline z < vorlage) > 0) {
    if (imc) { if (z ~ /<\/script[[:space:]]*>/) { imc = 0; print z }; continue }
    if (z ~ /id="ws-config"/ && cfg != "") { print z; printf "%s", cfg; imc = 1; continue }
    if (cfg == "") { gsub(/\[Workshop-Titel\]/, json_text(titel), z); gsub(/\[thema-ohne-datum\]/, json_text(thema), z) }
    print z
  }
  close(vorlage)
}
function verarbeite(z,  m) {
  if (!imBody) {
    if (titel == "" && match(z, /<title>[^<]*<\/title>/)) { titel = substr(z, RSTART + 7, RLENGTH - 15); sub(/[[:space:]]+(—|–|\||·|-)[[:space:]].*$/, "", titel) }
    print z; if (tolower(z) ~ /<body([ >]|$)/) imBody = 1; return
  }
  if (inMod != "") {
    block[inMod] = block[inMod] z "\n"
    if (inMod == "WORKSHOP") {
      if (inCfg) { if (z ~ /<\/script[[:space:]]*>/) inCfg = 0; else cfgAlt = cfgAlt z "\n" }
      else if (z ~ /id="ws-config"/ && z !~ /<\/script/) inCfg = 1
    }
    if (index(z, "<!-- SLIDE-STUDIO-" inMod ":END -->")) inMod = ""
    return
  }
  if (match(z, /<!-- SLIDE-STUDIO-[A-Z]+:BEGIN/)) {
    m = substr(z, RSTART + 18, RLENGTH - 24)
    if (m in bekannt) { inMod = m; hat[m] = 1; block[m] = z "\n"; if (index(z, "<!-- SLIDE-STUDIO-" m ":END -->")) inMod = ""; return }
  }
  if (imData) { daten = daten z "\n"; if (z ~ /<\/script[[:space:]]*>/) imData = 0; return }
  if (imScript) { puffer[n] = puffer[n] "\n" z; if (z ~ /<\/script[[:space:]]*>/) { imScript = 0; n++ }; return }
  if (z ~ /^[[:space:]]*<script/ && z ~ /id="(ws-data|ss-aenderungen)"/) { daten = daten z "\n"; if (z !~ /<\/script[[:space:]]*>/) imData = 1; return }
  if (z ~ /^[[:space:]]*<script/ && z !~ /type[[:space:]]*=[[:space:]]*["\x27]?application\/(ld\+)?json/) {
    puffer[n] = z
    if (z ~ /<\/script[[:space:]]*>/) n++; else imScript = 1
    return
  }
  if (tolower(z) ~ /^[[:space:]]*<\/body>/) {
    # (keine Leerzeile, damit wiederholtes Einbauen die Datei nicht verlängert)
    for (k = 1; k <= anzahl; k++) {
      m = reihe[k]
      if (m == neu) { if (m == "WORKSHOP") ws_ausgeben(); else datei_ausgeben(vorlage) }
      else if (hat[m]) printf "%s", block[m]
    }
    for (i = 0; i < n; i++) print puffer[i]
    printf "%s", daten
    print z; imBody = 0; eingebaut = 1; return
  }
  print z
}
BEGIN {
  anzahl = split("EDITOR WORKSHOP PRAESENTATION SCROLLY DIAGRAMME", reihe, " ")
  for (k = 1; k <= anzahl; k++) bekannt[reihe[k]] = 1
  imBody = 0; inMod = ""; inCfg = 0; imScript = 0; imData = 0; n = 0; eingebaut = 0; titel = ""; cfgAlt = ""; daten = ""
}
{
  # Vom Browser gespeicherte Dateien: aneinanderhängende Tags auf eigene Zeilen legen
  s = $0
  while ((p = index(s, "</script><")) > 0) { verarbeite(substr(s, 1, p + 8)); s = substr(s, p + 9) }
  # „</body>“ mitten in der Zeile nur außerhalb von Modulen und Scripten trennen (in JavaScript-Text darf es vorkommen)
  if (inMod == "" && !imScript && !imData && (p = index(tolower(s), "</body>")) > 1 && substr(s, 1, p - 1) !~ /^[[:space:]]*$/) { verarbeite(substr(s, 1, p - 1)); s = substr(s, p) }
  verarbeite(s)
}
END { if (!eingebaut) exit 3; printf("%d", n) > "/dev/stderr" }
