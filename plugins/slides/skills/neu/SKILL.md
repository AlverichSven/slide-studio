---
name: neu
description: Baut aus Informationen, Notizen, Dokumenten oder Screenshots eine hochwertige, eigenständige HTML-Präsentation (Einzelfolie 16:9, Deck oder Onepager) in einem wählbaren Design, z. B. „im Design von Apple“, „für die Muster Versicherung“, „Mix aus Porsche und Apple“, „im msg-Hausdesign“, „im Design unserer Firma“. Auch auf Englisch („make me a slide/deck/one-pager“, „in the style of Apple“). Verwenden, wenn der Nutzer eine Folie, ein Slide, eine Präsentation, ein Deck, einen Onepager oder ein Pitch-Visual als HTML haben möchte, auch einen Begleiter für einen Workshop oder Termin (mit Workshop-Modus zum Mitschreiben). Für vorhandene PowerPoint-Dateien stattdessen den Skill `pptx` nutzen.
argument-hint: "[Thema/Auftrag] [im Design von …] [für Kunde …]"
---

# Neue HTML-Präsentation bauen

**KIT** = `${CLAUDE_SKILL_DIR}/../..` (Plugin-Wurzel mit `designs/`, `templates/`, `examples/`, `references/`, `scripts/`).
**Arbeitsordner**: der Slide-Studio-Ordner des Nutzers (`input/`, `output/`, `meine-designs/`, `CLAUDE.md`). Welcher das ist, wie du Dateien des Nutzers einsammelst und wie du Ergebnisse zeigst, steht in `KIT/references/arbeitsordner.md`. Lies das zuerst. Der Nutzer muss keine Ordner oder Pfade kennen.

Auftrag des Nutzers: $ARGUMENTS

**Werkzeuge:** Standard sind die Shell-Skripte (`bash KIT/scripts/…sh`), die ohne Installation auf Mac und Windows laufen. Python ist optional und nur für gründlichere Varianten da (siehe `KIT/references/werkzeuge.md`; den Befehl findest du unter „Python“ in der `CLAUDE.md`).

## Ablauf

### 1. Lesen (immer)
1. `KIT/references/regeln.md`: verbindliche Regeln und Pre-Flight-Checkliste.
   Dazu `KIT/references/gestaltung.md`: allgemeine Gestaltungsgrundsätze (Eckenradien usw.).
   Dazu `KIT/references/default-check.md`: erst das Übliche benennen, dann begründet abweichen.
2. Die `CLAUDE.md` des Arbeitsordners, Abschnitt **„Meine Vorgaben“** und **„Meine Designs“**.
   Diese persönlichen Vorgaben gehen den Standards des Kits vor.
3. Das Material: alles, was der Nutzer nennt (bei `Ablage: neben Original` an seinem Ort), sonst den Inhalt von `input/`. Lies PDFs, Markdown,
   Text und Bilder. Liegt dort eine `.pptx`, wechsle zum Skill `pptx`. **Excel/CSV** liest du mit
   `bash KIT/scripts/xlsx_lesen.sh input/<datei>.xlsx <tmp-ordner>` (Überblick in `tabellen.md`) und baust daraus Diagramme
   nach `KIT/references/diagramme.md`.

### 2. Design bestimmen
Suche in dieser Reihenfolge:
1. **Vom Nutzer genannt** („im Design von X“, „für Kunde Y“, „Mix aus A und B“):
   - zuerst `meine-designs/` im Arbeitsordner,
   - dann `KIT/designs/KATALOG.md` (Kategorien: `msg/`, `kunden/`, `marken/`, `marken-ergaenzt/`).
     Gleiche großzügig ab: „WiWo“ = WirtschaftsWoche, „Porsche“, „Apple“, „Mercedes“ = Mercedes-Benz …
   - **Nicht gefunden?** Dann erfasse das Design zuerst mit dem Vorgehen aus dem Skill `design-erfassen`
     (Website lesen, Profil nach `meine-designs/<id>/DESIGN.md`). Erst danach baust du weiter. Sag dem Nutzer kurz Bescheid.
2. **Nicht genannt:** Nimm das Standard-Design aus der `CLAUDE.md` des Arbeitsordners („Meine Vorgaben“). Ist dort keins festgelegt,
   frag einmal, ob du zuerst das Standard-Design einrichten sollst (Skill `einrichten`, Schritt „Standard-Design“: Firmenwebseite oder
   Auswahl aus der Bibliothek). Will der Nutzer das jetzt nicht, schlag zwei, drei passende Designs vor und nimm das gewählte.
3. **Kunde genannt, aber kein Design** → Standard-Design + Kundenfarbe aus `KIT/designs/kunden/<kunde>/` (falls vorhanden) bzw. „Meine Kunden“ in der `CLAUDE.md`.

Lies das gewählte `DESIGN.md` vollständig. Bei eigenen Designs siehst du dir auch `meine-designs/<id>/beispiele/` an
(samt `LIESMICH.md`). Diese Beispiele zeigen, wie der Nutzer das Design selbst einsetzt, und haben Vorrang vor `KIT/examples/`. Ist es nicht das Hausdesign, lies zusätzlich
`KIT/references/design-uebersetzung.md`. Bei Mischungen legst du fest, welches Design welche Ebene liefert.

### 3. Nur das Nötigste klären
Frag nur, was du aus Auftrag und Material nicht ableiten kannst, und dann höchstens eine knappe Frage:
**Kunde/Adressat? Kernbotschaft? Format (Einzelfolie / Deck / Onepager)? Design?**
Ist etwas klar, frag nicht nach.

**Bearbeiten-Modus (immer klären, in derselben Nachricht):** „Soll ich einen Bearbeiten-Modus einbauen? Dann können Sie
im Browser rechts über **✎ Bearbeiten** alle Texte und Schriftgrößen ändern, ohne zu programmieren, und mit **HTML speichern**
sichern. Danach erzeuge ich mit `/slides:final` die finale Version. (Standard: ja)“
- Steht unter „Meine Vorgaben“ in der `CLAUDE.md` des Arbeitsordners schon eine Antwort (`Bearbeiten-Modus: immer | fragen | nie`), fragst du nicht.
- Bei Decks fragst du zusätzlich, ob es **Werte für alle Folien** geben soll, die man an einer Stelle ändert
  (z. B. Kundenname, Datum, Kennzahl). Diese Stellen markierst du mit `data-var="kunde"` usw. Sie erscheinen im Menü
  oben unter „Für alle Folien“.
- Ohne Antwort baust du den Bearbeiten-Modus ein.

**Workshop-Modus (nur bei passenden Signalen):** Prüfe anhand von `KIT/references/workshop-modus.md` („Wann du ihn vorschlägst“), ob die
Folien in einem Termin benutzt werden, in dem mehrere Beteiligte etwas erarbeiten oder entscheiden (Workshop, Arbeitstage, Kick-off,
Retro, Agenda mit Uhrzeiten, Leitfragen, Go/No-Go …). Dann schlägst du ihn in derselben Nachricht in einem Satz vor: live mitschreiben
(Notizen, Entscheidungen, To-dos, offene Fragen), „Festgehalten“-Folien füllen sich von selbst, hinterher ein Protokoll. Keine Signale, kein Vorschlag.

Fehlende Zahlen markierst du als `[ZAHL]`, statt sie zu erfinden.

### 4. Bauen
**Default-Check (immer):** Bevor du baust, benennst du für Kernbotschaften, Titelfolie und Form der Beweisblöcke jeweils die
übliche Lösung und weichst dort, wo Design und Vorgaben es offen lassen, mit einem Grund aus diesem Fall ab
(`KIT/references/default-check.md`).

**Neuer Look?** Dann erst eine Musterfolie zeigen und das Okay abwarten (`regeln.md` §5a), danach das ganze Deck.

1. Wähle den Startpunkt laut `KIT/references/bausteine.md`:
   - Einzelfolie → `KIT/templates/folie-16x9.html`
   - Deck → `KIT/templates/deck.html`
   - Onepager → `KIT/examples/beispiel-onepager.html` (Struktur übernehmen, Inhalt ersetzen)
2. Sieh dir **ein passendes Beispiel** in `KIT/examples/` an. Den Kopfkommentar `SLIDE-STUDIO-BEISPIEL`
   beachten. Für ein fremdes Design passt `showcase-*.html` mit ähnlichem Look.
   Übernimm bewährte Bausteine (Regler, Pipeline, Animation), statt neu zu erfinden.
3. Setze das Design um: `:root`-Tokens, Google Fonts, Atmosphäre (Hintergrund, Grain/Raster/Glows
   oder bewusst flach), Radien, Karten- und Pill-Stil, Tonalität der Texte. Das Raster bleibt gleich.
4. Schreib in den `<head>` einen Kommentar mit Design und Quelle, z. B.
   `<!-- DESIGN: marken/apple (inspiriert) · Schrift-Ersatz: SF Pro → Inter -->`.
5. Speichere als **neue Datei** am Ablageort: `output/<thema>__YYYY-MM-DD_HHMM.html` bzw. bei `Ablage: neben Original`
   `<name-der-quelle>__slides__YYYY-MM-DD_HHMM.html` neben der Quelldatei (Zeit per `date +%Y-%m-%d_%H%M`, siehe `arbeitsordner.md` §2).
   Nichts überschreiben (siehe `regeln.md` §5). In den folgenden Schritten steht `output/<datei>.html` für diese Datei.
6. Lokale Bilder, Logos oder lizenzierte Schriften (z. B. Carnac bei m3) sollen in die Datei?
   Mit Python: `python3 KIT/scripts/inline_assets.py <datei> <neue-datei>`. Ohne Python: Base64 per Shell (siehe `KIT/references/werkzeuge.md`).
7. **Bearbeiten-Modus** (Standard): `bash KIT/scripts/editor_einbauen.sh output/<datei>.html` als letzten Bauschritt.
   Das Skript setzt das Menü hinter das Folien-Markup und schiebt die Folien-Scripte dahinter.
   - Texte, die ein Script zur Laufzeit erzeugt oder ersetzt (Regler-Beschriftungen, Zähler), sind nicht bearbeitbar. Wichtige
     Aussagen gehören deshalb als statischer Text ins Markup.
   - Elemente, die nicht bearbeitet werden sollen, markierst du mit `data-no-edit`.
8. **Workshop-Modus** (falls gewählt): Termine, Agendapunkte, Leitfragen-Felder und „Festgehalten“-Folien nach
   `KIT/references/workshop-modus.md` bauen, Konfiguration in eine temporäre JSON-Datei schreiben, dann
   `bash KIT/scripts/workshop_einbauen.sh output/<datei>.html <konfiguration.json>` (nach dem Bearbeiten-Modus).
9. **Präsentieren** (bei jedem Deck, ohne Nachfrage): `bash KIT/scripts/modul_einbauen.sh output/<datei>.html praesentation`.
   Jede Folie bekommt Sprechernotizen in `data-notes` (zwei, drei Sätze), sie erscheinen in Referentenansicht und Handout.
   Wo es die Geschichte trägt, ein bis zwei **Morph-Paare** (`data-morph`, siehe `KIT/references/bausteine.md`).
10. **Diagramme** (sobald Zahlen gezeigt werden): Markup und Typwahl nach `KIT/references/diagramme.md`, dann
   `bash KIT/scripts/modul_einbauen.sh output/<datei>.html diagramme`. Große Kennzahlen mit `data-zaehlen` brauchen zusätzlich `scrolly`.
11. **Onepager:** Scrollytelling nach `KIT/references/bausteine.md` (einblenden, hochzählen, Lesefortschritt), dann
   `bash KIT/scripts/modul_einbauen.sh output/<datei>.html scrolly`. Vorlage: `KIT/examples/beispiel-scrolly-onepager.html`.
   Benenne vor dem Bauen den **einen Scroll-Moment** der Seite in einem Satz (eine stehende Grafik mit Schritten oder eine Scroll-Bühne);
   gelingt der Satz nicht, bleibt es beim Einblenden. Der Rest der Seite bleibt ruhig.

### 5. Prüfen (Pre-Flight)
- Hast du ein Browser-Werkzeug:
  1. Stelle den Ordner lokal bereit, denn `file://`-Seiten lassen sich dort oft nicht per Skript prüfen:
     `python3 -m http.server 8765 --directory output` bzw. `npx --yes serve -l 8765 output` (im Hintergrund, danach beenden).
     Ist beides nicht vorhanden, gilt der Hinweis in `KIT/references/werkzeuge.md`.
  2. Öffne `http://localhost:8765/<datei>` in einem **eigenen Tab** und mach einen Screenshot.
     Hintergrund-Tabs pausieren Animationen. Vor dem Screenshot deshalb
     `document.getAnimations().forEach(a => a.finish())` ausführen.
  3. Führe `KIT/scripts/overflow-check.js` im Seitenkontext aus. Prüfe zwei Fenstergrößen (z. B. 1280×720 und 1920×1080).
     Bei Decks prüfst du jede Folie (Pfeil rechts, dann erneut prüfen). Bei Onepagern führst du zusätzlich `KIT/scripts/scrolly-check.js`
     bei 1280×800 und 390×844 aus und siehst dir an den gemeldeten Stationen Screenshots an (`regeln.md` §6).
  4. Behebe jedes gemeldete Problem und prüfe erneut. Danach setzt du die Fenstergröße zurück und schließt den Tab.
- Hast du kein Browser-Werkzeug, prüfe die Checkliste aus `regeln.md` §6 im Code (feste Labels `nowrap`,
  Titel `min-width:0`, Karten `repeat(n,1fr)` + `height:100%`).

### 6. Abgeben
Nenne den Dateipfad und schreib die Abgabe-Notiz (`regeln.md` §7): Botschaft, Design und Mischung,
Schrift-Ersetzungen, Annahmen und offene Platzhalter, dazu die wichtigste Abweichung vom Üblichen und ihren Grund.
Mit Bearbeiten-Modus erklärst du in zwei Zeilen: rechts **✎ Bearbeiten** (oder Taste **E**) öffnet das Menü, **HTML speichern** sichert
die Fassung (am besten am Ablageort), danach in Claude Code **„/slides:final“** für die finale Version ohne Menü.
Bei Decks eine Zeile zum Präsentieren: **P** Referentenansicht, **L** Laser, **S** Spotlight, **Z** Zeichnen, **H** Handout drucken, **?** alle Tasten.
Mit Workshop-Modus folgt die kurze Erklärung aus `workshop-modus.md` (Taste **W**, Typ 1–4, Termin starten, am Ende **HTML speichern**, dann `/slides:protokoll`). Öffne die Datei direkt im Browser und nenne den Ort in Alltagssprache (siehe `arbeitsordner.md` §3).

## Varianten auf Zuruf
Änderungen an einer **schon fertigen** Datei („Headline kürzer“, „noch eine Folie“, „in hell“) laufen über Skill `bearbeiten`.
- **„Noch eine Variante“ / „andere Farbe“** → neue datierte Datei, die alte bleibt liegen.
- **„Als PowerPoint“** → statische `.pptx` mit eigenem, datiertem Namen ableiten (Regler auf festem Stand).
  Das geht mit einem verfügbaren PowerPoint-Skill. Farben und Typografie kommen aus dem Design.
- **„Helle Variante“** → laut Design-Profil (z. B. nexinsure: weißer Grund, Headlines in msg-Rot `#A01441`, positives Logo).
