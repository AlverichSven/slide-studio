# Slide Studio – Überblick

> **Privates Projekt von Sven Friederichs. Kein offizielles msg-Produkt.**
> Slide Studio ist mein persönliches Werkzeug, mit dem ich Folien baue. Es wird **nicht** von der msg entwickelt,
> gepflegt oder unterstützt. Ich pflege es allein und in meinem eigenen Tempo, eine Gewährleistung und einen Support-Anspruch gibt es nicht.
> Wer es nützlich findet, darf es gern nutzen. Feedback und Ideen gern über [GitHub Issues](https://github.com/AlverichSven/slide-studio/issues).

*English version: [OVERVIEW.md](OVERVIEW.md)*

**In einem Satz:** Sie legen Material ab und sagen, was entstehen soll. Claude Code baut daraus eine eigenständige,
animierte HTML-Präsentation in Ihrem Standard-Design oder in jedem anderen Design. Die Texte ändern Sie danach selbst im Browser.

---

## Der Ablauf

1. **Material bereitlegen**: PowerPoint, PDF, Excel, Notizen, Bilder. Entweder nach **Dokumente › Slide Studio › input** kopieren,
   ins Eingabefeld ziehen oder einfach liegen lassen, wo sie sind (siehe „Ablage“).
2. **Claude**: Claude Code öffnen und in normalen Sätzen sagen, was entstehen soll.
3. **Ergebnis**: Die fertige Folie öffnet sich von selbst im Browser.

Beim Einrichten (`/slides:einrichten`, läuft beim ersten Start von selbst) legt Claude den Ordner **Dokumente › Slide Studio** an
und fragt nach Standard-Design, Ablage, Sprache und Bearbeiten-Modus. Im Ordner liegt `SO-GEHTS.html` als Spickzettel.

### Ablage: zwei Wege

| Einstellung | Wohin die Folien kommen |
|---|---|
| **Im Ordner Slide Studio** (Standard) | Material nach `input/`, Ergebnis aus `output/`. Alles an einem Ort. |
| **Neben der Originaldatei** | Dateien bleiben, wo sie sind. Aus `Angebot.pptx` wird `Angebot__slides__<Datum>.html` gleich daneben. |

Umschalten jederzeit mit einem Satz: „Leg die Folien ab jetzt neben die Originaldatei.“ bzw. „… wieder in den Ordner Slide Studio.“
Alle Einstellungen (Standard-Design, Ablage, Sprache, Bearbeiten-Modus) ändern Sie mit „Ändere meine Slide-Studio-Einstellungen“.

## Was das System kann

| Fähigkeit | Was das heißt |
|---|---|
| **Neu bauen aus beliebigem Input** | Notizen, PDFs, Word, E-Mails, Screenshots → Einzelfolie 16:9, Deck oder Onepager. Eine Kernbotschaft pro Folie, 2–3 Beweis-Blöcke. |
| **PowerPoint → HTML** | PPTX wird vollständig ausgelesen (Texte, Tabellen, Diagrammdaten, Notizen, Theme) und **neu gebaut**, nicht abgepaust. Titel werden zu Aussagen, Diagramme werden neu gezeichnet. |
| **Ihr Standard-Design** | Ohne Designwunsch gilt Ihr eigenes Standard-Design. Beim Einrichten nennen Sie entweder Ihre Firmenwebseite (Claude leitet daraus Farben, Schriften, Stil und Logo ab) oder wählen ein Design aus der Bibliothek. |
| **Rund 90 Designs + Ihre eigenen** | Rund 85 Marken als Inspiration (Apple, Porsche, SAP …), das msg-Design (nexinsure Premium Dark, m3) und Mischungen („Porsche × Apple“). „Zeig mir alle Designs“ listet sie. |
| **Eigene Designs aufnehmen** | Vorhandene HTMLs, PowerPoints, Styleguides und Screenshots in `meine-designs/_eingang/` legen, dann „Analysiere meine Designs“. Danach sind sie wie alle anderen nutzbar. |
| **Bearbeiten ohne Programmieren** | Rechts das Menü **✎ Bearbeiten** (Taste E): Texte und Schriftgrößen je Folie ändern, Werte wie den Kundennamen für alle Folien. Mit **HTML speichern** sichern, dann `/slides:final`. Ein **Änderungsprotokoll** hält fest, wer wann welchen Text geändert hat (`final` entfernt es). Größere Änderungen an fertigen Folien macht Claude mit `/slides:bearbeiten`. |
| **Workshop-Modus** | Für Termine, in denen gemeinsam erarbeitet und entschieden wird. Rechts das Panel **Workshop** (Taste W): Notizen, Entscheidungen, To-dos mit Wer und Bis sowie offene Fragen live je Agendapunkt mitschreiben, Entscheidungen mit Optionen und Begründung festhalten (offene werden gezählt), jeder Eintrag mit Namen und Änderungsprotokoll, Termine mit Start und Ende, Zeitplan mit Jetzt-Markierung, Leitfragen-Felder auf den Folien. Die Folien „Festgehalten“ füllen sich von selbst, **HTML speichern** sichert alles, danach baut `/slides:protokoll` das Protokoll. Claude schlägt den Modus von selbst vor, wenn der Auftrag nach einem Workshop klingt. |
| **Präsentieren wie Keynote** | Taste **P** öffnet die Referentenansicht (aktuelle und nächste Folie, Notizen, Uhr), **L** Laser, **S** Spotlight, **Z** Zeichnen, **B** Schwarzbild, **H** Handout mit Notizen (A4/PDF), **?** alle Tasten. Morph-Übergänge lassen Elemente von Folie zu Folie gleiten. |
| **Excel → Diagramme** | Excel oder CSV ablegen: Claude liest alle Blätter und baut Linie, Balken, Donut oder Wasserfall in den Farben des Designs, animiert, mit Quelle. Kennzahlen zählen hoch. |
| **Leave-behind mit Scrollytelling** | `/slides:leave-behind` verdichtet ein Deck zu einem Onepager zum Nachschicken: Abschnitte blenden ein, Zahlen zählen hoch, beim Scrollen wechselt die Grafik. |
| **Eingebaute Qualität** | Nichts abgeschnitten (automatische Prüfung), gleich große Karten, Kundenansprache „einmal nennen, dann Sie“, keine erfundenen Zahlen. |
| **Eine Datei, überall lauffähig** | Doppelklick genügt. Skaliert vom Laptop bis zum Beamer. Decks mit Übersicht (O), Notizen (N), Vollbild (F), Druck/PDF. |
| **Versionen statt Überschreiben** | Jede Runde erzeugt eine neue, datierte Datei. Die Historie bleibt erhalten. |

## Die wichtigsten Befehle

Sie können auch einfach in normaler Sprache schreiben. Claude wählt den passenden Befehl selbst.

| Befehl | Wofür | Beispiel |
|---|---|---|
| **`/slides:neu`** | Neue Folie, neues Deck oder neuer Onepager | „Bau mir aus input/ ein Deck für die Bereichsleitung der Muster Versicherung.“ |
| **`/slides:pptx`** | PowerPoint in HTML umwandeln | „Wandle die PowerPoint in input/ um, Folien 3–8.“ |
| **`/slides:bearbeiten`** | Bestehende Folie weiterbearbeiten | „Nimm die Folie von gestern, kürz die Headline und mach eine helle Variante.“ |
| **`/slides:final`** | Bearbeitete Fassung finalisieren | „/slides:final“ (nimmt die zuletzt gespeicherte Fassung) |
| **`/slides:protokoll`** | Protokoll aus dem Workshop-Modus | „Mach mir aus dem gespeicherten Workshop ein Protokoll.“ |
| **`/slides:leave-behind`** | Leave-behind oder Handout zum Nachschicken | „Mach mir aus meinem letzten Deck ein Leave-behind.“ |
| **`/slides:aktualisieren`** | Neue Version holen | „Aktualisiere Slide Studio.“ |
| **`/slides:design-erfassen`** | Eigene Designs aufnehmen | „Analysiere meine Designs im Eingang.“ |
| `/slides:designs` | Designs zeigen, empfehlen, mischen | „Welches Design passt zu einem Thought-Leadership-Vortrag?“ |
| `/slides:einrichten` | Arbeitsordner und Einstellungen anlegen oder ändern | „Ändere meine Slide-Studio-Einstellungen.“ |

## Anleitungen

### 1 · Von null starten
1. Legen Sie Ihr Material bereit: Notizen, PDFs, alte Folien, Screenshots (nach `input/` oder dort, wo es liegt, je nach Ablage).
2. Sagen Sie Claude drei Dinge:
   - **Zielgruppe:** z. B. Management eines Kunden, Fachbereich, Workshop-Runde.
   - **Ziel:** Was soll danach entschieden, verstanden oder gekauft werden?
   - **Look:** Ohne Angabe gilt Ihr Standard-Design. Alternativ „im Design von …“ oder „hell“.
3. Sagen Sie dazu, ob Sie die **Texte danach selbst bearbeiten** möchten (Bearbeiten-Modus, Standard: ja).

> „In input/ liegen meine Notizen zur Schaden-KI. Zielgruppe: Bereichsleitung der Muster Versicherung. Ziel: Freigabe
> eines Piloten. Bitte mit Bearbeiten-Modus.“

Ergebnis: `output/<thema>__<datum>.html` (bzw. neben der Quelldatei). Danach schärfen Sie nach: „Headline kürzer“, „Folie 3 als Vergleich“.
Jede Runde erzeugt eine neue Datei.

### 2 · PowerPoint umwandeln
1. PPTX nach `input/` legen (oder bei Ablage „neben Original“ einfach den Dateinamen nennen).
2. „Wandle die PowerPoint in input/ in ein HTML-Deck um.“ Optional: Folienauswahl, Design, Bearbeiten-Modus.
3. Claude nennt in der Abgabe, welche PPT-Folie zu welcher HTML-Folie wurde und was verdichtet wurde.

### 3 · Eigene Designs einbringen
1. Vorhandene HTML-Folien, PowerPoints/Vorlagen, Styleguide-PDFs, Screenshots und offizielle Logos nach **`meine-designs/_eingang/`** legen.
   Alternativ die Adresse einer Webseite nennen.
2. „Analysiere meine Designs im Eingang.“ Claude erkennt ein oder mehrere Designs und legt je Design
   `meine-designs/<name>/` an (`DESIGN.md`, `tokens.css`, `beispiele/`, `assets/`, `quellen/`).
   Danach trägt Claude es in Ihre `CLAUDE.md` ein und zeigt eine Musterfolie.
3. Ab dann: „Bau mir … im Design ‚mein-bereich‘.“ Auf Wunsch wird es Ihr Standard-Design.

### 4 · Texte selbst ändern und finalisieren
1. Datei öffnen, rechts **✎ Bearbeiten** (oder Taste E).
2. Texte und Schriftgrößen der aktuellen Folie ändern. Ein Klick auf einen Text der Folie springt zum Feld.
   Werte für alle Folien (z. B. Kundenname) stehen oben.
3. **HTML speichern** legt eine neue, datierte Datei an.
4. In Claude Code: **„/slides:final“**. Das Menü wird entfernt, das Layout geprüft und die Datei als `…_final.html` abgelegt.

### 5 · Bestehende Folie weiterbearbeiten
1. Sagen Sie, welche Datei (oder nichts, dann nimmt Claude die neueste) und was sich ändern soll: Texte, Reihenfolge,
   neue oder gestrichene Folien, anderer Kunde, anderes Design, helle Variante.
2. Claude ändert nur das, prüft das Layout und legt eine **neue Version** ab. Die alte bleibt erhalten.
3. **Alte Folie ohne ✎-Menü?** „Mach die Datei im Browser editierbar.“ Claude rüstet den Bearbeiten-Modus nach.

> „/slides:bearbeiten output/schaden-pilot__2026-10-29_1400.html – Folie 3 als Vergleich vorher/nachher, Kunde ist jetzt die Muster Versicherung.“

### 6 · Workshop begleiten und protokollieren
1. Agenda, Ziele und Leitfragen ablegen und sagen, dass es ein Workshop ist. Claude schlägt den **Workshop-Modus** vor und baut
   Zeitplan, Leitfragen-Felder und Folien „Festgehalten“.
2. Im Termin rechts **Workshop** (Taste W), **Termin starten** und mitschreiben: Typ wählen (Tasten 1–4), schreiben, Enter.
3. Am Ende **HTML speichern**. Die neue Datei enthält alle Einträge (für einen zweiten Rechner: Sicherung als JSON).
4. In Claude Code: **„Mach mir aus dem gespeicherten Workshop ein Protokoll.“** (`/slides:protokoll`)

> „Bau mir aus der Agenda in input/ einen Begleiter für unsere Arbeitstage, drei Termine, mit Workshop-Modus.“

### 7 · Präsentieren
1. Deck per Doppelklick öffnen, **F** für Vollbild.
2. **P** öffnet die Referentenansicht in einem zweiten Fenster (Pop-ups erlauben): aktuelle und nächste Folie, Notizen, Uhr und Zeit.
3. **L** Laser, **S** Spotlight, **Z** Zeichnen (C löscht), **B** Schwarzbild, **Esc** alles aus, **?** zeigt alle Tasten.
4. **H** druckt das Handout mit allen Folien und Notizen (im Druckdialog „Als PDF sichern“).
5. Morph-Übergänge lassen gleiche Elemente von Folie zu Folie gleiten.

### 8 · Zahlen und Leave-behind
1. Excel ablegen und die Aussage nennen: „Mach mir aus der Excel drei Folien zur Schadenentwicklung, mit Diagrammen.“
2. Werte ändern geht auf Zuruf: „Setz 2025 auf 152.“
3. Nach dem Termin: „Mach mir aus dem Deck ein Leave-behind“ (Onepager mit Scrollytelling) oder Taste **H** im Deck (Handout).

### 9 · Installation, Einstellungen und Updates
- **Installation:** In Claude Code schreiben: „Installiere mir Slide Studio von https://github.com/AlverichSven/slide-studio“.
  Claude richtet danach den Ordner ein und fragt nach Ihren Einstellungen. Außer Claude Code ist nichts zu installieren, auch kein Python.
- **Einstellungen ändern:** „Ändere meine Slide-Studio-Einstellungen“ oder direkt „Leg die Folien ab jetzt neben die Originaldatei“,
  „Neues Standard-Design: <Webseite>“.
- **Updates:** „Aktualisiere Slide Studio“ sagen (`/slides:aktualisieren`). Ersetzt wird nur das Kit.
- **Nie angetastet:** `CLAUDE.md`, `input/`, `output/`, `meine-designs/`.

## Wo was liegt

```
Dokumente › Slide Studio/              ← Ihr Arbeitsordner, gehört Ihnen, Updates ändern hier nichts
├─ SO-GEHTS.html                       Spickzettel (englisch: QUICKSTART.html)
├─ CLAUDE.md                           Ihre Vorgaben: Standard-Design, Logo, Ablage, Sprache, Bearbeiten-Modus, eigene Designs
├─ input/                              Material für Aufträge
├─ output/                             Ergebnisse, datiert (…_final.html = finale Versionen)
└─ meine-designs/
   ├─ _eingang/                        hier eigene Folien/Vorlagen ablegen → „Analysiere meine Designs“
   └─ <name>/                          DESIGN.md · tokens.css · beispiele/ · assets/ · quellen/

Kit (Plugin)                           ← wird bei Updates ersetzt
├─ skills/       neu · pptx · bearbeiten · final · protokoll · leave-behind · designs · design-erfassen · einrichten · aktualisieren
├─ references/   regeln.md · design-uebersetzung.md · bausteine.md · arbeitsordner.md
├─ designs/      KATALOG.md · msg/nexinsure · msg/m3 · marken/ · marken-ergaenzt/
├─ templates/    folie-16x9.html · deck.html · editor-modul.html
├─ examples/     Showcases (ein Inhalt, viele Designs) · Praxisbeispiele · PowerPoint vorher/nachher
└─ scripts/      pptx_lesen · editor_einbauen · finalisieren · pptx_extract · design_analyse · inline_assets (optional, Python) · overflow-check
```

## Regeln, die immer gelten

1. Eine Datei, ohne Build, per Doppelklick lauffähig (externe Quellen nur Google Fonts).
2. 16:9 mit Container Queries (`cqw`). Nichts wird abgeschnitten.
3. Eine Kernbotschaft pro Folie, höchstens 2–3 Beweis-Blöcke. Karten auf einer Ebene sind gleich groß.
4. Kunde pro Block einmal beim Namen nennen, danach „Sie/Ihr“.
5. Logos nur im Original, nie nachgezeichnet. Fremde Marken nur als Inspiration.
6. Keine erfundenen Zahlen: Fehlendes wird als `[ZAHL]` markiert.
7. Nie überschreiben: Jede Generierung ist eine neue, datierte Datei.
