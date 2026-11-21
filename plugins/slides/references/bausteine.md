# Bausteine und wo du sie findest

Bevor du etwas neu erfindest: Schau, ob ein Beispiel in `examples/` den Baustein schon enthält.
Kopiere ihn und passe ihn an. Jedes Beispiel beschreibt in seinem Kopfkommentar
(`SLIDE-STUDIO-BEISPIEL`), was es zeigt.

## Formate

| Format | Startpunkt | Wann |
|---|---|---|
| **Einzelfolie 16:9** | `templates/folie-16x9.html` | eine Kernbotschaft, Pitch-Folie, Visual für PowerPoint |
| **Deck** (viele Folien) | `templates/deck.html` | Workshop, Vortrag, Vertriebspräsentation. Blättern per Tastatur, Übersicht (O), Sprechernotizen (N), Druck/PDF |
| **Onepager** | `examples/beispiel-onepager.html` | Leave-behind, Steckbrief, Lösungsskizze zum Lesen |

## Raster einer Folie (alle Designs)

```
.slide (16:9, container-type:size)
 └ .frame (absolute, flex column, padding ≈ 2.7cqw 3.6cqw)
    ├ .head      Logo/Absender links · Status-Pills rechts
    ├ .hero      Eyebrow · Headline mit Akzent · Lead
    ├ .body-zone 2–3 Beweis-Blöcke (Karten, Pipeline, Grafik, Regler)
    └ .foot      Trust-Punkte links · Schluss-Claim rechts
```

Wird es unten zu eng, gehst du in dieser Reihenfolge vor: zuerst Hero- und Pipeline-Abstände straffen,
dann die Innenabstände der Karten, zuletzt die Schriftgrößen.

## Wiederkehrende Bausteine

| Baustein | Beschreibung | Vorlage |
|---|---|---|
| Header mit Pills | Logo + Bereichslabel, „Für [KUNDE]“-Pill (Highlight), Status-Pill mit grünem Punkt | `templates/folie-16x9.html` |
| Hero mit Akzent | Headline, Teil davon als Verlauf (`.accent`) | `templates/folie-16x9.html` |
| Pipeline | 4 nummerierte Nodes, Verbindungsschiene mit animiertem Flow (`.rail::after` + `@keyframes flow`) | `examples/beispiel-pitch-regler.html` |
| **Stufenloser Regler** | Pointer Events auf Track + Handle. Farb- und Prozentanteile laufen kontinuierlich mit, der Text springt in Stufen. Schmale Labels werden per `opacity` ausgeblendet. Pfeiltasten werden unterstützt. | `examples/beispiel-pitch-regler.html` |
| Splitbalken eigene Seite/Kunde | Eigene Seite in Akzentfarbe, Kundenseite in Kundenfarbe mit Verlauf | `examples/beispiel-pitch-regler.html` |
| Asset-Karte mit Graph | Halbtransparenter SVG-Netzgraph hinter dem Text | `examples/beispiel-pitch-regler.html` |
| Erklär-Animation | Aufwendige SVG/CSS-Animation, die einen Ablauf Schritt für Schritt zeigt | `examples/beispiel-animation-werkstatt.html` |
| Deck mit Kapiteln | Titel-, Kapitel- und Inhaltsfolien, Navigation, Fortschritt | `examples/beispiel-deck-workshop.html` |
| Workshop-Begleiter | Zeitplan mit Jetzt-Markierung, Leitfragen-Felder, Go/No-Go, „Festgehalten“-Folien, Workshop-Modus | `examples/beispiel-workshop-begleiter.html` |
| Design-Showcases | Dieselbe Botschaft in verschiedenen Designs | `examples/showcase-*.html` |
| Excel → Diagramme | Excel mit drei Blättern als Deck: Linie, Balken, Donut, Wasserfall, hochzählende Kennzahlen, Morph, Präsentieren | `examples/beispiel-excel-nachher.html` (Daten `beispiel-excel-vorher.xlsx`) |
| Scrollytelling-Onepager | Leave-behind zum Nachschicken: einblenden, hochzählen, stehende Grafik mit Schritten, Lesefortschritt | `examples/beispiel-scrolly-onepager.html` |
| PowerPoint → HTML | Textlastige PPTX (`beispiel-pptx-vorher.pptx`), übersetzt in ein Deck: Titel als Aussagen, Pipeline, neu gezeichnetes Diagramm | `examples/beispiel-pptx-nachher.html` |

## Bearbeiten-Modus (Editor)

- Modul: `templates/editor-modul.html`. Einbauen mit `scripts/editor_einbauen.sh`, entfernen mit `scripts/finalisieren.sh` (Skill `final`).
  Ohne Python: Ersatzwege in `references/werkzeuge.md`.
- Rechts der Reiter **✎ Bearbeiten** (Taste **E**) öffnet ein Menü mit allen Texten der aktuellen Folie bzw. Seite und mit
  Schriftgröße je Textblock (50–200 %). Ein Klick auf einen Text der Folie springt zum Feld. Ungespeicherte Änderungen bleiben im Browser erhalten.
- **HTML speichern** schreibt eine neue, datierte Datei. Der Inhalt ist der unveränderte Stand plus die Änderungen. Der Editor bleibt
  enthalten, damit man weiter bearbeiten kann.
- `data-var="name"` markiert Werte für alle Folien (z. B. Kundenname). `data-no-edit` sperrt Elemente.
- **Änderungsprotokoll:** Unten im Menü trägt man einmal den eigenen Namen ein. Beim Speichern hält das Modul je geänderten Text fest,
  wer wann was geändert hat (alt → neu, Folie). Es steht im Datenblock `#ss-aenderungen` und unter „Änderungsprotokoll“ im Menü.
  `finalisieren.sh` entfernt es, weil es frühere Formulierungen enthält.
- Voraussetzung: Folien-Scripte stehen hinter dem Modul (macht das Einbau-Skript). Texte, die Scripte zur Laufzeit setzen, sind nicht bearbeitbar.

## Workshop-Modus (Mitschrift im Termin)

- Modul: `templates/workshop-modul.html`. Einbauen mit `scripts/workshop_einbauen.sh`, Daten lesen mit `scripts/workshop_daten.sh` (Skill `protokoll`).
- Panel rechts (Reiter **Workshop**, Taste **W**): Notiz, Entscheidung, To-do mit Wer/Bis, offene Frage je Agendapunkt; Termine mit Start/Ende.
- Folien-Bausteine `data-ws-feld`, `data-ws-liste`, `data-ws-anzahl`, `data-ws-anzeige`, `data-ws-zeitplan`. Wann vorschlagen, Konfiguration und
  Markup: `references/workshop-modus.md`. Beispiel: `examples/beispiel-workshop-begleiter.html`.

## Module (einbauen mit `scripts/modul_einbauen.sh <datei> <modul>`)

Reihenfolge und Erhalt vorhandener Module regelt das Skript (Bearbeiten, Workshop, Präsentieren, Scrollytelling, Diagramme, dann die
übrigen Scripte). Mehrfaches Einbauen bringt ein Modul auf die aktuelle Version und ändert sonst nichts.

| Modul | Wofür | Standard |
|---|---|---|
| `bearbeiten` | ✎ Texte und Schriftgrößen im Browser, Änderungsprotokoll (Taste E) | auf Wunsch, siehe „Bearbeiten-Modus“ |
| `workshop` | Mitschrift im Termin (Taste W), `references/workshop-modus.md` | bei Workshop-Signalen vorschlagen |
| `praesentation` | Referentenansicht (P), Laser (L), Spotlight (S, +/−), Zeichnen (Z, C löscht), Schwarzbild (B), Handout drucken (H), Hilfe (?) | **bei jedem Deck** |
| `scrolly` | einblenden, hochzählen, stehende Grafik mit Schritten, Lesefortschritt | Onepager/Leave-behind; `data-zaehlen` auch in Decks |
| `diagramme` | Diagramme aus Daten, `references/diagramme.md` | sobald ein Diagramm vorkommt |

## Präsentieren

- Referentenansicht in einem zweiten Fenster: aktuelle und nächste Folie, `data-notes`, Uhr, Gesamtzeit, Zeit auf der Folie, Pause.
  Blättern dort steuert die Leinwand, bei aktivem Laser zeigt die Maus über „Jetzt“ auf die Leinwand. Braucht erlaubte Pop-ups.
- Sprechernotizen (`data-notes`) deshalb bei Decks immer füllen: zwei, drei Sätze, was gesagt werden soll. Sie landen auch im Handout (H).
- Zeichnungen gelten je Folie und verschwinden beim Neuladen.

## Morph-Übergänge (Decks aus `templates/deck.html`)

- Dasselbe `data-morph="name"` auf zwei **aufeinanderfolgenden** Folien: Das Element gleitet beim Blättern von Position und Größe A nach B
  (View Transitions des Browsers; ältere Browser blenden normal über).
- Gute Paare: Kachel → große Zahl, Logo/Titel → Kopfzeile, Diagramm klein → Diagramm groß, Teil einer Pipeline → Detailfolie.
- Morph-Elemente ohne `.rv` (sonst kämpfen zwei Animationen). Höchstens zwei, drei Paare je Deck, sonst wirkt es unruhig.

## Scrollytelling (Onepager und lange Seiten)

```html
<div data-lesefortschritt></div>
<nav data-scrolly-nav><a href="#lage">Ausgangslage</a><a href="#wirkung">Wirkung</a></nav>
<section id="lage" data-einblenden>…</section>                      <!-- links | rechts | zoom als Variante -->
<div class="karten" data-einblenden-gruppe>…</div>                  <!-- Kinder nacheinander -->
<span data-zaehlen>8,0 Mio. €</span>                                <!-- zählt hoch, Endwert steht im HTML -->
<section data-scrolly>
  <div class="scrolly-buehne"><div data-zeige="1">Grafik A</div><div data-zeige="2,3">Grafik B</div></div>
  <div class="scrolly-schritte"><div data-schritt="1">Text 1</div><div data-schritt="2">Text 2</div><div data-schritt="3">Text 3</div></div>
</section>
```
- Inhalt steht immer im HTML; ohne Bewegung (Druck, „Bewegung reduzieren“) ist alles sofort sichtbar.
- Sparsam: höchstens ein Scrolly-Block je Seite, Einblenden für Abschnitte, nicht für jeden Absatz.

## Animation

- Entrance: `.rv` + `.d1`…`.d7`. Im Deck startet sie bei jedem Folienwechsel neu (`.slide.is-active .rv`).
- Flows und Schienen: `background` mit Verlauf + `@keyframes` auf `transform` oder `background-position`.
- Respektiere `prefers-reduced-motion`.
- Der Endzustand muss **ohne** Animation lesbar sein. Das gilt auch für Druck und PDF.

## Interaktion – Muster stufenloser Regler (Kern)

```js
const pFromX = x => { const r = track.getBoundingClientRect(); return (x - r.left) / r.width * 100; };
let dragging = false;
handle.addEventListener('pointerdown', e => { dragging = true; handle.setPointerCapture(e.pointerId); e.stopPropagation(); });
track.addEventListener('pointerdown',  e => { dragging = true; setP(pFromX(e.clientX), true); });
addEventListener('pointermove', e => { if (dragging) setP(pFromX(e.clientX), false); });
addEventListener('pointerup',   () => dragging = false);
// setP(p): Anteile kontinuierlich setzen, Beschreibungstext nach Stufe (p<27 | p>73 | sonst) wechseln
```

Im Deck markierst du interaktive Bereiche mit `data-interactive`, damit ein Klick dort nicht blättert.

## Bilder, Logos, Schriften

- Kleine Grafiken als Inline-SVG. Pixelbilder als `data:`-URI. `scripts/inline_assets.py` erledigt das
  für alle lokalen Verweise einer HTML-Datei, auch für `@font-face`.
- Vom Nutzer gelieferte Logos und Bilder liegen in `input/` oder `meine-designs/<name>/assets/`.
