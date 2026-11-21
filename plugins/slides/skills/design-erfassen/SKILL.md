---
name: design-erfassen
description: Erfasst eigene Designs als wiederverwendbare Profile in meine-designs/, aus vorhandenen HTML-Folien, PowerPoints, Styleguide-PDFs, Screenshots, CSS oder einer Website-URL. Danach sind sie wie alle anderen Designs nutzbar und bleiben bei Updates erhalten. Verwenden, wenn der Nutzer sagt „analysiere meine Designs“, „ich habe schon Folien in meinem Design“, „merk dir dieses Design“, „nimm unser Corporate Design auf“, „lege ein Design für Kunde X an“, oder wenn ein gewünschtes Design (z. B. „WirtschaftsWoche“) noch fehlt.
argument-hint: "[Name] [URL | Datei in input/]"
---

# Design erfassen

**KIT** = `${CLAUDE_SKILL_DIR}/../..` · **Arbeitsordner**: der Slide-Studio-Ordner des Nutzers (`input/`, `output/`, `meine-designs/`, `CLAUDE.md`). Welcher das ist, wie du Dateien des Nutzers einsammelst und wie du Ergebnisse zeigst, steht in `KIT/references/arbeitsordner.md`. Lies das zuerst. Der Nutzer muss keine Ordner oder Pfade kennen.

Auftrag des Nutzers: $ARGUMENTS

**Werkzeuge:** Standard sind die Shell-Skripte (`bash KIT/scripts/…sh`), die ohne Installation auf Mac und Windows laufen. Python ist optional und nur für gründlichere Varianten da (siehe `KIT/references/werkzeuge.md`; den Befehl findest du unter „Python“ in der `CLAUDE.md`).

## 0. Design-Eingang (der häufigste Fall)
Der Nutzer hat schon eigene HTML-Folien, PowerPoints, PDFs oder Screenshots in seinem Design und legt sie in
**`meine-designs/_eingang/`** ab (oder nennt einen anderen Ordner). Dann gilt:
1. Verschaffe dir einen Überblick: Lies die HTML-/CSS-Dateien (`:root`-Variablen, Farben, Schriften, Radien), PowerPoints per
   `bash KIT/scripts/pptx_lesen.sh` (Theme-Farben und -Schriften). Mit Python geht es schneller mit `python3 KIT/scripts/design_analyse.py meine-designs/_eingang/`. Sieh dir Bilder und PDFs zusätzlich direkt an, ebenso die wichtigsten HTMLs im Browser.
2. **Gruppieren:** Erkenne, ob die Dateien **ein** Design oder **mehrere** zeigen (z. B. Bereichsdesign und Kundendesign).
   Ist das unklar, frag einmal knapp nach Anzahl und Namen.
3. Lege je Design `meine-designs/<id>/` an mit:
   - `DESIGN.md` (Format siehe Schritt 2) und `tokens.css`,
   - `beispiele/`: die gelungensten HTML-Dateien **unverändert** als Referenz, dazu `beispiele/LIESMICH.md` mit 1–2 Sätzen je Datei
     (was sie zeigt, welche Bausteine sich wiederverwenden lassen),
   - `assets/`: offizielle Logos und Bilder, nur wenn sie in den Quellen enthalten und freigegeben sind,
   - `quellen/`: die Originaldateien aus `_eingang/`, **verschoben**, nicht kopiert. Danach ist `_eingang/` wieder leer.
4. Danach weiter mit Schritt 3 (registrieren) und 4 (Musterfolie).

**Update-Sicherheit:** Eigene Designs liegen **ausschließlich im Arbeitsordner** (`meine-designs/`), nie im Kit (`KIT/…`).
Updates des Kits ersetzen nur das Kit. `meine-designs/`, `input/`, `output/` und `CLAUDE.md` des Nutzers bleiben unangetastet.

## 1. Quelle auswerten
| Quelle | Vorgehen |
|---|---|
| **Website-URL** | Seite mit WebFetch lesen. Zusätzlich verlinkte CSS-Dateien laden, wenn möglich. Farben (Hex), Schriftfamilien, Gewichte, Größen, Radien, Schatten und Abstände sammeln. Wirkung und Tonalität beschreiben. Mit Browser-Werkzeug: Screenshot ansehen und Werte per `getComputedStyle` auf Headline, Fließtext, Buttons und Karten auslesen. |
| **Screenshots / Bilder** (in `input/`) | Bild ansehen. Farben am Bild bestimmen (dominante Flächen, Akzente). Schrift-Charakter und Layout beschreiben. |
| **PowerPoint-Vorlage** (.pptx/.potx) | `bash KIT/scripts/pptx_lesen.sh <datei> input/<name>__extrakt` (oder mit Python `pptx_extract.py`) → Theme-Farben (accent1–6, dk/lt) und Theme-Schriften stehen oben in `slides.md`. Masterlayouts beschreiben (Logo-Position, Fußzeile, Titelstil). |
| **Styleguide-PDF / Brand-Book** | PDF lesen. Farbwerte, Schriften, Logo-Regeln und Do's & Don'ts übernehmen. |
| **CSS / Design-Tokens** | Variablen direkt übernehmen. |
| **Fertige HTML-Folien** | `KIT/scripts/design_analyse.py` liefert die Fakten. Wirkung, Raster und Signatur-Elemente beschreibst du nach Ansicht im Browser. Gelungene Dateien kommen nach `beispiele/`. |

Gibt es zu dieser Marke schon ein Profil in `KIT/designs/`, nimm es als Ausgangspunkt und ergänze nur.

## 2. Profil schreiben
Lege `meine-designs/<id>/DESIGN.md` an (`id` in Kleinbuchstaben mit Bindestrichen, z. B. `wirtschaftswoche`).
Ausnahme für den Maintainer: Arbeitest du im Slide-Studio-Repository selbst und soll das Design allen zur Verfügung stehen,
schreibst du nach `plugins/slides/designs/marken-ergaenzt/<id>/` (bzw. `kunden/<id>/`) und führst danach `python3 tools/build-katalog.py` aus.
Halte dich an das Format der Bibliothek (Beispiel: `KIT/designs/msg/nexinsure/DESIGN.md`):

```markdown
---
name: <Anzeigename>
kategorie: eigenes | kunde | marke | editorial
description: <2–3 Sätze in EINER Zeile: Wirkung, Grund (hell/dunkel), Signaturfarbe, Schrift-Charakter>
quelle: <URL / Datei, Datum>
colors:
  bg: "#…"
  text: "#…"
  text-muted: "#…"
  accent: "#…"
  highlight: "#…"
  panel: "…"
  panel-line: "…"
typography:
  display: { fontFamily: "<Original>", ersatz: "<Google Font>", fontWeight: …, letterSpacing: … }
  body:    { fontFamily: "…", ersatz: "…" }
  mono:    { fontFamily: "…", ersatz: "…" }
  google-fonts: "<fertige Google-Fonts-URL mit den Ersatzschriften>"
rounded: { card: …, pill: … }
---
## Überblick           – Wirkung in 3–4 Sätzen, wofür das Design passt
## Farben              – Tabelle Token | Wert | Verwendung
## Typografie          – Rollen, Gewichte, Tracking, Ersatzschriften
## Atmosphäre          – Hintergrund, Tiefe (Glows/Grain ja/nein), Linien, Bildsprache
## Signatur-Elemente   – was das Design sofort erkennbar macht (z. B. Kicker über der Headline, rote Linie)
## Auf Folien übertragen – konkrete Empfehlungen für Header, Hero, Karten, Footer
## Do / Don't
```

Optional legst du `tokens.css` mit `:root`-Variablen an, dazu `assets/` für vom Nutzer gelieferte Logos und Schriften.
**Keine** fremden Logos aus dem Netz laden. Lizenzierte Schriften gehören nur dann hinein, wenn der Nutzer
sie liefert und nutzen darf.

## 3. Registrieren
Trag das Design in der `CLAUDE.md` des Arbeitsordners unter **„Meine Designs“** ein (Zeile: ID | Ordner | wofür).
Frag, ob es das neue **Standard-Design** werden soll. Wenn ja, setzt du es unter „Meine Vorgaben“.

## 4. Zeigen
Baue zur Kontrolle eine kleine **Musterfolie** (und öffne sie direkt) (Skill `neu`, Einzelfolie mit Headline, 3 Karten und Footer)
als `output/design-probe-<id>__YYYY-MM-DD_HHMM.html` und öffne sie. Weise darauf hin: Soll das Design
für alle Kolleginnen und Kollegen verfügbar sein, lässt es sich als **Firmenpaket** verteilen (ZIP mit `FIRMENPAKET.md` und
`meine-designs/<id>/`, Aufbau in `KIT/scripts/firmenpaket.sh`); Kollegen sagen dann „Richte das Firmenpaket ein“.
