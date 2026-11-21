# Diagramme aus Daten (Excel, CSV, PowerPoint, Notizen)

Diagramme baut das Modul `KIT/templates/diagramm-modul.html` aus Daten, die als JSON in der Folie stehen. Es zeichnet SVG in den Farben
des Designs, passt sich jeder Boxgröße an und animiert, sobald die Folie aktiv bzw. die Stelle im Blickfeld ist. Einbauen:
`bash KIT/scripts/modul_einbauen.sh <datei.html> diagramme` (nach dem Bauen, Reihenfolge regelt das Skript).

## Woher die Zahlen kommen
- **Excel/CSV im input-Ordner:** `bash KIT/scripts/xlsx_lesen.sh input/<datei>.xlsx <tmp-ordner>` → `tabellen.md` (Überblick über alle
  Blätter) und je Blatt eine CSV (Trennzeichen `;`, Dezimalpunkt). Formeln liefern ihr in Excel berechnetes Ergebnis, Datumswerte stehen
  als Seriennummer (45658 = 01.01.2025). CSV-Dateien liest du direkt.
- **PowerPoint:** Diagrammwerte liefert `pptx_lesen.sh` (Abschnitt „Diagramm“ je Folie).
- **Notizen/PDF:** Zahlen nur übernehmen, wenn sie eindeutig dastehen. Fehlende Werte bleiben `[ZAHL]`, nichts schätzen.
- Nenne die Quelle (Datei, Blatt) im Fuß der Folie oder über `"quelle"`.

## Diagrammtyp wählen (eine Aussage je Diagramm)
| Aussage | Typ | Hinweis |
|---|---|---|
| Entwicklung über Zeit | `linie` (`"flaeche": true` für Volumen) | bis ca. 4 Reihen |
| Vergleich weniger Werte, Jahreswerte | `balken` | `"hervorheben"` für den einen Wert, um den es geht |
| Rangfolge, lange Bezeichnungen | `balken-h` | absteigend sortieren |
| Zusammensetzung (Anteile von 100 %) | `donut` | höchstens 5–6 Teile, Rest als „Sonstige“ |
| Von A nach B über Einzeleffekte (Kosten, Ergebnis) | `wasserfall` | erster Wert = Start, dann Veränderungen |
| Teile eines Ganzen über Zeit | `balken` mit `"gestapelt": true` | |
Die Überschrift der Folie ist die Aussage („Durchlaufzeit sinkt um 31 %“), nicht der Diagrammtitel („Durchlaufzeit 2021–2025“).

## Markup
```html
<div class="chart">   <!-- Box mit fester Höhe aus dem Folien-Layout, z. B. flex:1; min-height:0 -->
  <figure class="diagramm" data-diagramm="balken" data-no-edit>
    <script type="application/json">{
      "kategorien": ["2021", "2022", "2023", "2024", "2025"],
      "reihen": [{ "name": "Schadenfälle", "werte": [118, 124, 131, 139, 146] }],
      "einheit": "Tsd.", "nachkomma": 0, "hervorheben": 4
    }</script>
  </figure>
</div>
```
| Feld | Bedeutung |
|---|---|
| `kategorien` | Beschriftungen der x-Achse bzw. der Teile (Donut) bzw. der Schritte (Wasserfall) |
| `reihen` | `[{ "name", "werte": [...] }]`; für eine Reihe genügt `"werte"` direkt. `null` = Lücke |
| `einheit` | wird an Werte gehängt (`"%"`, `"Tsd."`, `"Mio. €"`, `"Tage"`) |
| `nachkomma` | Nachkommastellen der Werte (Achsen zeigen ganze Zahlen ohne) |
| `hervorheben` | Index oder Kategorie, die farbig bleibt (nur eine Reihe) |
| `gestapelt`, `flaeche` | Balken stapeln, Fläche unter der Linie |
| `achseMin`, `achseMax` | Achse festlegen; Balken beginnen immer bei 0 (ehrliche Achse) |
| `werteAnzeigen` | `false` blendet Werte an Balken/Linie aus |
| `mitte`, `mitteText` | Donut: Text in der Mitte (Standard Summe) und Unterzeile |
| `summeLabel` | Wasserfall: Beschriftung des Endbalkens (Standard „Ergebnis“) |
| `vorzeichen` | `true` zeigt „+“ vor positiven Werten |
| `quelle` | Quellenzeile unter dem Diagramm (entfällt, wenn der Folienfuß sie schon nennt) |

## Farben und Größe
- Farben über Variablen am Deck oder an der Folie: `--dg-1` … `--dg-6` (Reihen), `--dg-hervor`, `--dg-plus`, `--dg-minus`. Ohne Angabe
  nimmt das Modul die Tokens des Designs (`--blue`, `--accent`, `--highlight`, `--ok`, …). Bei Kosten-Wasserfällen sind Einsparungen
  gut: `--dg-minus` grün, `--dg-plus` rot setzen.
- Schriftgröße: `font-size` der Box (z. B. `1.15cqw`), Textfarbe: `color` der Box. Die Box braucht eine echte Höhe.
- Diagrammtexte sind im Bearbeiten-Modus nicht änderbar (sie entstehen zur Laufzeit). Werte ändert Claude im JSON (`/slides:bearbeiten`).
- Prüfung: `overflow-check.js` wie bei jeder Folie; Achsenbeschriftungen werden bei Platzmangel gekürzt („…“), dann Box vergrößern.

Beispiel mit allen Typen außer `balken-h`: `KIT/examples/beispiel-excel-nachher.html` (Daten: `beispiel-excel-vorher.xlsx`).
