---
name: final
description: Erzeugt aus einer im Browser bearbeiteten Slide-Studio-HTML (Bearbeiten-Modus, „HTML speichern“) die finale Version ohne Bearbeiten-Menü, prüft sie auf abgeschnittenen Text und legt sie datiert in output/ ab. Verwenden, wenn der Nutzer sagt „rendere die finale Version“, „mach das final“, „ich habe die Texte geändert, bitte fertig machen“ oder /slides:final mit einem Dateinamen aufruft.
argument-hint: "[gespeicherte-datei.html]"
---

# Finale Version erzeugen

**KIT** = `${CLAUDE_SKILL_DIR}/../..` · **Arbeitsordner**: der Slide-Studio-Ordner des Nutzers (`input/`, `output/`, `meine-designs/`, `CLAUDE.md`). Welcher das ist, wie du Dateien des Nutzers einsammelst und wie du Ergebnisse zeigst, steht in `KIT/references/arbeitsordner.md`. Lies das zuerst. Der Nutzer muss keine Ordner oder Pfade kennen.

**Ablage:** Gilt unter „Meine Vorgaben“ `Ablage: neben Original`, steht `output/` in diesem Skill für den Ordner der Datei, von der du ausgehst (bzw. für einen im Browser gespeicherten Stand im Download-Ordner: den Ordner der Ursprungsdatei). Dann kopierst du nichts nach `output/` oder `input/`, Zwischenstände ausgenommen (`arbeitsordner.md` §2).

Auftrag des Nutzers: $ARGUMENTS

**Werkzeuge:** Standard sind die Shell-Skripte (`bash KIT/scripts/…sh`), die ohne Installation auf Mac und Windows laufen. Python ist optional und nur für gründlichere Varianten da (siehe `KIT/references/werkzeuge.md`; den Befehl findest du unter „Python“ in der `CLAUDE.md`).

## 1. Datei finden
1. Nennt der Nutzer einen Dateinamen, suchst du ihn in dieser Reihenfolge: als Pfad, in `output/`, in `input/`, im
   Download-Ordner (`~/Downloads`, unter Windows `%USERPROFILE%\Downloads`). Dateien mit Zusatz „ (1)“ usw. zählen mit.
2. Ohne Namen nimmst du die **neueste** HTML-Datei mit Bearbeiten-Modus (`SLIDE-STUDIO-EDITOR:BEGIN`), entweder aus `output/` oder
   aus dem Download-Ordner, sofern sie zu einem Thema in `output/` passt. Nenn dem Nutzer kurz, welche Datei du nimmst.
3. Liegt die Datei im Download-Ordner, **kopierst** du sie nach `output/`, ohne etwas zu überschreiben. Gibt es den Namen schon, hängst du `_v2` an.
   So bleibt die bearbeitete Fassung als Historie erhalten.

## 2. Inhalt prüfen
- Lies die Datei. Die Texte hat der Nutzer bewusst geändert: Formulierungen, Zahlen und Namen übernimmst du **unverändert**.
  Ausnahme sind offensichtliche Tippfehler. Die schlägst du nur vor und änderst sie nicht stillschweigend.
- Prüfe die Kundenansprache (`KIT/references/regeln.md` §2). Weise nur auf Verstöße hin.

## 3. Finalisieren
```bash
bash "KIT/scripts/finalisieren.sh" "output/<datei>.html" "output"
```
Das Skript entfernt das Bearbeiten-Menü samt Änderungsprotokoll (es enthält frühere Formulierungen) und schreibt
`output/<thema>__YYYY-MM-DD_HHMM_final.html`. Die Eingabe bleibt unverändert. Möchte der Nutzer wissen, was geändert wurde, liest du
das Protokoll vorher aus der Eingabe (`bash KIT/scripts/workshop_daten.sh <datei>`, Block „ÄNDERUNGEN IM BEARBEITEN-MODUS“) und fasst es zusammen.
Ein **Workshop-Modus** bleibt mit allen erfassten Einträgen erhalten. Nur wenn der Nutzer ausdrücklich eine Fassung ohne Workshop-Panel
möchte, hängst du `--ohne-workshop` an. Geht es um die Ergebnisse des Termins, ist `/slides:protokoll` der richtige Weg.

## 4. Layout prüfen (wichtig nach Textänderungen)
Längere Texte können jetzt überlaufen. Prüfe die finale Datei wie in Skill `neu` Schritt 5 (lokaler Server, `overflow-check.js`,
zwei Fenstergrößen, bei Decks jede Folie).
- **Probleme gefunden:** Behebe sie nur über das Layout (Abstände, `font-size` der betroffenen Box in kleinen Schritten,
  Umbruch-Regeln). Texte änderst du nicht. Danach prüfst du erneut. Die Änderungen schreibst du direkt in die gerade erzeugte `_final`-Datei.
- Ohne Browser-Werkzeug weist du darauf hin, welche Boxen durch die Textänderungen knapp werden könnten.

## 5. Abgeben
Nenne den Pfad der finalen Datei, die Zahl der geänderten Texte (Vergleich mit der Vorversion, sofern vorhanden) und
was du am Layout angepasst hast. Öffne sie direkt im Browser (siehe `arbeitsordner.md` §3). Weise darauf hin: Sollen später weitere Änderungen nötig sein,
öffnet der Nutzer wieder die **bearbeitbare** Fassung (nicht die `_final`-Datei) oder lässt den Bearbeiten-Modus mit
`bash KIT/scripts/editor_einbauen.sh <datei>` neu einbauen. Für inhaltliche Änderungen durch Claude gibt es `/slides:bearbeiten`.
