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
| Scrollytelling-Onepager | Leave-behind zum Nachschicken: einblenden, hochzählen, stehende Grafik mit Schritten, Lesefortschritt, Scroll-Bühnen (Pfad, Band) | `examples/beispiel-scrolly-onepager.html` |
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
| `scrolly` | einblenden, hochzählen, stehende Grafik mit Schritten, Lesefortschritt, Scroll-Bühnen, Wortmarke, sanftes Scrollen | Onepager/Leave-behind; `data-zaehlen` auch in Decks |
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
- Sparsam: Einblenden für Abschnitte, nicht für jeden Absatz.

**Ein Scroll-Moment je Seite.** Eine Seite hat genau eine Sache, die passiert, weil man scrollt. Benenne sie vor dem Bauen in einem
Satz, etwa „Beim Scrollen zeichnet sich der Weg einer Schadenmeldung vom Kunden bis zur Zahlung.“ Gelingt der Satz nicht, hat die Seite
noch keinen. Alles andere bleibt so ruhig, dass dieser Moment wirkt: Einblenden für die übrigen Abschnitte und höchstens ein zusätzlicher
Typo-Effekt. Der Hauptmoment ist entweder ein `data-scrolly` oder eine Bühne; eine zweite Bühne darf nur als ruhiger Nebenmoment weiter
unten stehen, mit normalen Abschnitten dazwischen. Mehr als einen aufwendigen Effekt je Bildschirmhöhe gibt es nicht.

### Scroll-Bühnen (`data-buehne`)

```html
<section data-buehne="400">                       <!-- Länge in svh, Standard 300 -->
  <div class="buehne-bild">                        <!-- erstes Kind: steht, solange die Bühne durchläuft -->
    <h2 data-fenster="0.05-0.35">…</h2>             <!-- --t läuft von 0 bis 1, während --p von 0,05 bis 0,35 geht -->
    <div data-fenster="0.3-0.7" data-kurve="weich">…</div>
    <p data-ab="0.6">…</p>                          <!-- .ist-da ab --p 0,6 -->
    <div class="buehne-auslauf" style="--auslauf: var(--bg-2)"></div>
  </div>
</section>
```
- Die Sektion bekommt `--p` (0, wenn ihre Oberkante oben ankommt, 1, wenn das stehende Bild weiterläuft). Kurven: `aus` (Standard), `weich`, `linear`.
- Gestaltung schreibst du in CSS und **immer mit Rückfall 1**, damit ohne JavaScript, im Druck und unter „Bewegung reduzieren“ der Endzustand
  steht: `opacity: var(--t, 1); transform: translateY(calc((1 - var(--t, 1)) * 3rem))`. Auf diese Eigenschaften gehört keine `transition`.
- Bei jedem Schwellenwechsel kommt das Ereignis `slidestudio:buehne` mit `{ buehne, p }`.
- **Ohne Naht:** Die letzte Ebene einer Bühne endet in der Hintergrundfarbe des folgenden Abschnitts. `.buehne-auslauf` blendet unten in
  `--auslauf` aus (Standard `var(--bg)`).
- **Stolperfallen:** `position: sticky` versagt, wenn ein Vorfahre `overflow: hidden|auto|scroll` oder ein `transform` hat. Gegen waagrechtes
  Scrollen deshalb `overflow-x: clip` auf `html, body`, nie `hidden` (das Modul setzt es selbst, sobald es eine Bühne gibt). Ein fester Kopf
  liegt über dem stehenden Bild, also oben Platz lassen.

**Pfad, der sich zeichnet** (Prozess, Roadmap, Antragsstrecke, Zeitstrahl), steht in einer Bühne:
```html
<svg data-pfad viewBox="0 0 1200 360" role="img" aria-label="…">
  <path class="pfad-spur" d="…"/>                  <!-- blasse Gesamtlinie, optional -->
  <path data-etappe d="…"/><path data-etappe d="…"/> <!-- Etappen in Reihenfolge, nur d schreiben -->
  <g data-reiter><circle r="6"/></g>              <!-- Markierung am vorderen Ende, optional -->
</svg>
<span data-pfad-zaehler>14,8</span> Tage           <!-- zählt mit der gezeichneten Länge bis zum Endwert -->
<div data-etappen-text="1">…</div><div data-etappen-text="2">…</div>   <!-- aktive Etappe .ist-aktiv -->
<div data-pfad-anzeige></div>                     <!-- kurze Balken je Etappe -->
```
Gezeichnet wird zwischen 6 % und 92 % des Fortschritts, gleichmäßig auf die Etappen verteilt. Ohne Bewegung und im Druck ist der Pfad vollständig.

**Seitliches Band** für drei bis sechs Karten nacheinander, Bühnenlänge etwa 85 svh je Karte:
```html
<section data-buehne="280">
  <div class="buehne-bild band">
    <div class="band-kopf"><h2>…</h2><p data-band-zaehler="balken"></p></div>   <!-- „02 / 03“, mit "balken" auch ein Fortschrittsbalken -->
    <ol data-band><li>…</li><li>…</li><li>…</li></ol>
  </div>
</section>
```
Die Reihe fährt waagrecht durch; die Karte an der Fokuslinie (60 % der Breite) ist `.ist-aktiv`, die übrigen werden blasser und etwas kleiner.
Bilder in einer `<figure>` der Karte wandern leicht mit. Unter 768 px sind die Karten etwa 72 vw breit. Ohne JavaScript und im Druck ist es eine
normale, umbrechende Liste.

**Wortmarke auf genaue Breite:** `<span data-passend>Muster AG</span>` füllt die Innenbreite des Elternelements einzeilig und genau, auch bei
gesperrter Schrift. Gut für eine große Schlusszeile oder den Kundennamen am Ende, ohne dass etwas überläuft.

**Sanftes Scrollen:** `<html data-sanft>` glättet Mausrad und Trackpad, damit Bühnen weich laufen. Bei Touch, in Decks, im Druck und unter
„Bewegung reduzieren“ ist es aus. Ankerlinks laufen dann weich und halten Abstand zu einem festen Kopf. Bereiche, die selbst scrollen, behalten
ihr Scrollen; ein Element mit `data-eigenes-scrollen` nimmt der Glätter nie.

**Prüfen:** `scripts/scrolly-check.js` im Browser-Werkzeug bei 1280×800 und 390×844 ausführen (`regeln.md` §6). Keine Seite darf waagrecht
scrollen, auch nicht bei 768 und 1920 px Breite.

## Animation

- Entrance: `.rv` + `.d1`…`.d7`. Im Deck startet sie bei jedem Folienwechsel neu (`.slide.is-active .rv`).
- Flows und Schienen: `background` mit Verlauf + `@keyframes` auf `transform` oder `background-position`.
- Respektiere `prefers-reduced-motion`.
- Effekte, die nur mit der Maus funktionieren (Kippen beim Überfahren, Lichtkegel), stehen in `@media (hover: hover)` und bleiben auf Touch-Geräten aus.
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
