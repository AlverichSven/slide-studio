---
name: pptx
description: Wandelt bestehende PowerPoint-Folien (.pptx) in hochwertige, eigenständige HTML-Folien oder ein HTML-Deck um, im Hausdesign, im ursprünglichen Look (veredelt) oder in einem beliebigen Design aus der Bibliothek (z. B. „im Design von Apple“). Verwenden, wenn der Nutzer eine PowerPoint, PPTX, Folie oder Präsentation „in HTML umwandeln“, „aufhübschen“, „modernisieren“ oder „als HTML neu bauen“ möchte.
argument-hint: "[datei.pptx] [Folien 1-5] [im Design von …]"
---

# PowerPoint → HTML

**KIT** = `${CLAUDE_SKILL_DIR}/../..` · **Arbeitsordner**: der Slide-Studio-Ordner des Nutzers (`input/`, `output/`, `meine-designs/`, `CLAUDE.md`). Welcher das ist, wie du Dateien des Nutzers einsammelst und wie du Ergebnisse zeigst, steht in `KIT/references/arbeitsordner.md`. Lies das zuerst. Der Nutzer muss keine Ordner oder Pfade kennen.

Auftrag des Nutzers: $ARGUMENTS

**Werkzeuge:** Standard sind die Shell-Skripte (`bash KIT/scripts/…sh`), die ohne Installation auf Mac und Windows laufen. Python ist optional und nur für gründlichere Varianten da (siehe `KIT/references/werkzeuge.md`; den Befehl findest du unter „Python“ in der `CLAUDE.md`).

## 1. Datei finden und extrahieren
1. PPTX-Datei bestimmen: die vom Nutzer genannte Datei, sonst die neueste `.pptx` in `input/`, im Download-Ordner oder auf dem Schreibtisch (siehe `arbeitsordner.md` §2/2a: bei `Ablage: Arbeitsordner` kopierst du Dateien von außerhalb nach `input/`, bei `neben Original` liest du sie an ihrem Ort). Bei mehreren fragst du kurz nach.
2. Auslesen, Standard ohne Installation:
   ```bash
   bash "KIT/scripts/pptx_lesen.sh" "<pfad-zur-pptx>" "input/<datei>__extrakt"
   ```
   **Ist Python vorhanden**, nimmst du die gründlichere Variante mit Positionen, Formfarben und Vorschaubildern:
   ```bash
   python3 "KIT/scripts/pptx_extract.py" "input/<datei>.pptx" "input/<datei>__extrakt" [--slides 1,3-5] [--render] [--include-hidden]
   ```
   Unter Windows heißt Python meist `py -3` (siehe `CLAUDE.md` → „Python“). Der Extrakt liegt im **Arbeitsordner unter input/**, nie in `output/`.
   `--render` erzeugt Vorschaubilder, wenn LibreOffice oder Quick Look verfügbar ist.
3. Lies `slides.md` vollständig: Texte, Hierarchie, Tabellen, Diagrammdaten, Notizen, Theme-Farben und -Schriften.
   Sieh dir Vorschaubilder (`render/`) und wichtige Bilder (`media/`) an. Hat der Nutzer
   Screenshots/PNG-Exporte der Folien in `input/` gelegt, nutze sie als visuelle Referenz.

## 2. Umfang und Design klären (nur wenn offen)
- **Welche Folien?** Eine Folie → Einzelfolie (`templates/folie-16x9.html`). Mehrere → Deck (`templates/deck.html`).
- **Welches Design?** Ist nichts genannt, gilt das Standard-Design des Arbeitsordners (`CLAUDE.md`). Ist keins festgelegt, wie Skill `neu` Schritt 2.
  Weitere Optionen:
  - **„Original veredelt“:** Theme-Farben und -Schriften aus `slides.md` als Tokens übernehmen
    (Schriften ggf. per Google-Font-Ersatz). Danach mit Premium-Mitteln (Tiefe, Animation, Typo-Hierarchie) aufwerten.
  - **Jedes Design aus der Bibliothek** (Ablauf wie in Skill `neu`, Schritt 2).

- **Bearbeiten-Modus?** Wie in Skill `neu` Schritt 3 (Standard: ja).
- **Diagramme** der PowerPoint (Werte aus `pptx_lesen.sh`) baust du mit dem Diagramm-Modul neu (`KIT/references/diagramme.md`), nicht als Bild.
- **Präsentieren** und Sprechernotizen: wie in Skill `neu` Schritt 4.9; Notizen der PowerPoint übernimmst du nach `data-notes`.
- **Workshop-Modus?** Ist die PowerPoint eine Agenda oder Arbeitsvorlage für einen Termin, schlägst du ihn wie in Skill `neu` Schritt 3 vor
  (`KIT/references/workshop-modus.md`).

## 3. Übersetzen statt abpausen
Eine gute HTML-Folie ist **keine 1:1-Kopie** der PowerPoint-Positionen. Folgende Regeln gelten:
- **Alle Fakten, Zahlen, Namen und Aussagen bleiben erhalten.** Nichts erfinden, nichts weglassen, ohne es zu sagen.
- **Eine Kernbotschaft pro Folie.** Formuliere den Folientitel als Aussage. Ein Themenwort reicht nicht.
  Überladene Folien teilst du auf oder verdichtest sie auf 2–3 Beweis-Blöcke. Was du dabei änderst, nennst du in der Abgabe-Notiz.
- **Struktur erkennen und passend darstellen:**
  - Aufzählung von Schritten → Pipeline mit nummerierten Nodes
  - Vergleich / Vorher-Nachher → zwei gleich große Karten oder ein Splitbalken
  - Kennzahlen → große Zahl, kleine Einheit (`.big`)
  - Tabelle → gestaltete HTML-Tabelle (Kopfzeile in Mono, Haarlinien), bei wenigen Zeilen lieber Karten
  - Diagramm → aus den extrahierten Daten als Inline-SVG oder CSS-Balken neu zeichnen, nie als Pixelbild
  - SmartArt → als Bausteine (Pipeline, Matrix, Zyklus) neu bauen
- **Bilder:** Inhaltsbilder (Screenshots, Fotos, Grafiken) als `data:`-URI einbetten
  (`KIT/scripts/inline_assets.py`). Master-Dekor, alte Logos und Hintergrundbilder des Templates **nicht** übernehmen.
  EMF/WMF-Vektorgrafiken als SVG nachbauen oder den Nutzer um einen PNG-Export bitten.
- **Sprechernotizen** bleiben erhalten. Bei Decks schreibst du sie als `data-notes="…"` an die jeweilige `<section>`,
  sonst als HTML-Kommentar.
- Kunden-Ansprache, Farblogik und Pre-Flight laut `KIT/references/regeln.md`.

## 4. Bauen, prüfen, abgeben
Bei mehreren Folien in einem neuen Look zuerst eine Musterfolie (`regeln.md` §5a). Ab hier gelten die Schritte 4–6 aus dem Skill `neu` (neue Datei am Ablageort, siehe dort Schritt 4.5).
Ergänze die Abgabe-Notiz um eine kurze **Zuordnung**: „PPT-Folie 3 → HTML-Folie 2 (verdichtet), PPT 4+5 → HTML 3 (zusammengeführt) …“.
