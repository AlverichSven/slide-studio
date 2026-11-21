# Werkzeuge: ohne Installation, Python optional

Alle Standard-Werkzeuge sind **Shell-Skripte** (bash, awk, sed). Sie laufen ohne jede Installation überall, wo Claude Code läuft:
auf macOS mit den Bordmitteln und unter Windows in **Git Bash**, das Claude Code dort ohnehin nutzt. Aufruf immer mit `bash <skript>`.
**Python 3** ist **optional**. Ist es vorhanden, gibt es für das Auslesen von PowerPoints und die Design-Analyse eine gründlichere Variante.

| Aufgabe | Standard (ohne Installation) | Gründlicher, nur mit Python |
|---|---|---|
| PowerPoint auslesen | `bash KIT/scripts/pptx_lesen.sh <datei.pptx> <ordner>` liefert Theme, Titel, Texte mit Ebenen, Tabellen, Diagrammwerte, SmartArt-Texte, Bilder und Notizen | `python3 KIT/scripts/pptx_extract.py …` liefert zusätzlich Positionen, Formfarben, Schriftgrößen, vererbte Platzhalter und `--render` |
| Bearbeiten-Modus einbauen | `bash KIT/scripts/editor_einbauen.sh <datei.html>` | – |
| Finale Version | `bash KIT/scripts/finalisieren.sh <datei.html> output` (`--ohne-workshop` entfernt auch den Workshop-Modus) | – |
| Workshop-Modus einbauen | `bash KIT/scripts/workshop_einbauen.sh <datei.html> [<konfiguration.json>]` | – |
| Modul einbauen (bearbeiten, workshop, praesentation, scrolly, diagramme) | `bash KIT/scripts/modul_einbauen.sh <datei.html> <modul>` | – |
| Excel auslesen | `bash KIT/scripts/xlsx_lesen.sh <datei.xlsx> <ordner>` liefert `tabellen.md` und je Blatt eine CSV | mit Python gern `openpyxl`, falls installiert |
| Installieren aus ZIP | `bash <entpackt>/Slide Studio/slide-studio/scripts/installieren.sh <zip>` (siehe `ANLEITUNG-FUER-CLAUDE.md`) | – |
| Aktualisieren | `bash KIT/scripts/aktualisieren.sh` (Quelle aus `quelle.conf`: Download, synchronisierter Ordner; dazu Downloads) | – |
| Workshop-Einträge auslesen | `bash KIT/scripts/workshop_daten.sh <datei.html \| sicherung.json>` | – |
| ZIP-Update | `bash slide-studio/scripts/zip_aktualisieren.sh <neue.zip>` | – |
| Eigene Designs analysieren | Dateien mit Read/Grep lesen: `:root`-Variablen, `font-family`, Google-Fonts-Links, Hex-Farben, `border-radius`, `box-shadow`. Bei PowerPoints liest `pptx_lesen.sh` die Theme-Farben und -Schriften aus | `python3 KIT/scripts/design_analyse.py <ordner>` (Übersicht mit Häufigkeiten) |
| Bilder/Schriften einbetten | Base64 erzeugen (macOS `base64 -i <datei>`, Git Bash `base64 -w0 <datei>`) und `data:<mime>;base64,…` einsetzen. Kleine SVGs setzt du direkt inline ein | `python3 KIT/scripts/inline_assets.py <ein.html> <aus.html>` |
| Browser-Prüfung (lokaler Server) | Mit Browser-Werkzeug: Datei per `file://` öffnen. Lässt sie sich nicht per Skript prüfen, gehst du die Checkliste aus `regeln.md` §6 im Code durch und sagst das in der Abgabe-Notiz | `python3 -m http.server 8765 --directory output` (alternativ `npx --yes serve -l 8765 output`, falls Node vorhanden) |

## Python einmal prüfen und merken

Steht in der `CLAUDE.md` des Arbeitsordners unter „Meine Vorgaben“ schon `Python: …`, nimmst du diesen Wert. Sonst prüfst du einmal:
`python3 --version` (macOS: öffnet sich stattdessen ein Installationsdialog, gilt das als „nicht vorhanden“), danach `py -3 --version` (Windows).
Den ersten Befehl mit Version **3.8 oder neuer** trägst du ein (`- **Python:** python3` | `py -3` | `nicht vorhanden`).
**Fehlt Python, ist das kein Problem und kein Grund für einen Hinweis.** Du nimmst einfach die Standard-Werkzeuge.

## Wenn ein Shell-Skript scheitert

- **„bash nicht gefunden“ (Windows):** Claude Code nutzt Git Bash. Ist es nicht eingerichtet, gibt es die Werkzeuge nicht. Dann
  gehst du die Schritte von Hand mit Read/Edit durch: PPTX per PowerShell `Expand-Archive` entpacken (vorher nach `.zip` kopieren)
  und `ppt/slides/slideN.xml` lesen. Das Editor-Modul kopierst du unverändert vor `</body>` und setzt die Folien-Scripte dahinter.
  Beim Finalisieren entfernst du den Block `SLIDE-STUDIO-EDITOR:BEGIN … END`. Den Workshop-Modus setzt du genauso von Hand ein
  (Block `SLIDE-STUDIO-WORKSHOP:BEGIN … END` hinter dem Bearbeiten-Modus, Konfiguration im Block `ws-config` anpassen); die Einträge
  stehen als JSON im Block `<script type="application/json" id="ws-data">`.
- **`editor_einbauen.sh`: „kein </body> am Zeilenanfang“:** `</body>` und `<script>` müssen in der HTML-Datei jeweils am Zeilenanfang
  stehen. Die Slide-Studio-Vorlagen machen das so. Bei fremden Dateien passt du das vorher per Edit an.
