---
name: Mercedes-Benz (inspiriert)
kategorie: marke
description: Zurückhaltender Automobil-Luxus in Schwarz, Weiß und Silber, im Wechsel zwischen tiefschwarzen Kino-Bändern und weißen Magazin-Flächen. Serifen-Headlines in normalem Gewicht über ruhiger Grotesk, keine Fettung, eckige Karten, feine Haarlinien und Silber als einziger edler Akzent.
quelle: mercedes-benz.com und group.mercedes-benz.com (Struktur; CSS nicht abrufbar, Zugriff verweigert, 2026-10-29) · shadcn.io/design/mercedes (DESIGN.md-Analyse von mercedes-benz.com, Sekundärquelle, abgerufen 2026-10-29) · brandpalettes.com/mercedes-benz-colors (Sekundärquelle, 2026-10-29)
colors:
  bg: "#FFFFFF"             # canvas hell
  bg-dark: "#000000"        # Kino-Band / Hero dunkel
  text: "#000000"           # Headline-Tinte auf Hell
  text-muted: "#5C5C5C"     # abgeleitet für Lesbarkeit auf Folien (Website: #262626 / #9F9F9F)
  text-subtle: "#919191"    # body-fine, Fußnoten (Sekundärquelle)
  accent: "#A4AAAE"         # Mercedes-Silber/-Grau – unsicher (Sekundärquelle)
  accent-light: "#D8DCDF"   # helle Silberkante für Verläufe – abgeleitet, unsicher
  highlight: "#0078D6"      # Interaktions-Blau der Website, nur für Fokus/Buttons – unsicher
  panel: "#F4F4F4"          # helle Fläche – abgeleitet
  panel-dark: "#141414"     # erhöhte dunkle Fläche (Sekundärquelle)
  panel-line: "#E8E8E8"     # Haarlinie hell (Sekundärquelle)
  panel-line-dark: "rgba(255,255,255,.14)"
  ok: "#21A330"             # success (Sekundärquelle)
typography:
  display: { fontFamily: "MB Corpo A / MBCorpo Title (Serif)", ersatz: "Source Serif 4", fontWeight: 400, letterSpacing: 0 }
  body:    { fontFamily: "MB Corpo S / MBCorpo Text (Sans)", ersatz: "Inter", fontWeight: 300-500 }
  mono:    { fontFamily: "– (nicht verwendet)", ersatz: "IBM Plex Mono (nur für technische Daten)", fontWeight: 400 }
  google-fonts: "https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,300;0,8..60,400;0,8..60,500;1,8..60,400&family=Inter:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap"
rounded: { card: 0, chip: .15cqw, cta: .3cqw, pill: 0 }
---

## Überblick

Stiller, selbstverständlicher Luxus: tiefes Schwarz, reines Weiß, dazwischen Silber und eine lange
Grauleiter. Die Wirkung entsteht durch den Wechsel von schwarzen „Kino“-Bändern und weißen
Magazin-Flächen, durch Serifen-Headlines in normalem Gewicht und durch großzügige Ruhe. Farbe gibt es
fast keine; Silber ist der einzige Akzent und wirkt als feine Kante, nicht als Fläche. Passt für
Vorstandsfolien, Strategie- und Premium-Positionierungen, die Souveränität und Qualität ausstrahlen sollen.

> **Hinweis zu den Werten:** Die Websites von Mercedes-Benz waren für eine direkte CSS-Analyse nicht
> erreichbar. Schwarz und Weiß sind gesichert, die Grau-, Silber- und Blauwerte stammen aus Sekundärquellen
> oder sind für Folien abgeleitet und daher **unsicher**. Bei Bedarf mit der Original-CI abgleichen.

## Farben

| Token | Wert | Verwendung |
|---|---|---|
| `--bg` | `#FFFFFF` | heller Magazin-Grund |
| `--bg-dark` | `#000000` | Kino-Band, Hero, Bühnen-Variante |
| `--panel` | `#F4F4F4` *(abgeleitet)* | helle Fläche für Karten und Bänder |
| `--panel-dark` | `#141414` | erhöhte Fläche auf Schwarz (Karten, Overlays) |
| `--text` | `#000000` | Headlines und Text auf Hell (auf Dunkel: `#FFFFFF`) |
| `--text-muted` | `#5C5C5C` *(abgeleitet)* | Sekundärtext auf Hell; auf Dunkel `#9F9F9F` |
| `--text-subtle` | `#919191` | Fußnoten, Einheiten, Metadaten |
| `--accent` | `#A4AAAE` *(unsicher)* | Silber: Haarlinie, Kennzahl-Einheit, Eyebrow-Strich |
| `--accent-light` | `#D8DCDF` *(unsicher)* | helle Silberspitze für einen feinen Verlauf (`#D8DCDF → #A4AAAE`) |
| `--highlight` | `#0078D6` *(unsicher)* | Interaktions-Blau, nur für Regler-Handle oder Fokus, **nie Deko** |
| `--panel-line` | `#E8E8E8` | Haarlinie auf Hell (auf Dunkel `rgba(255,255,255,.14)`) |
| `--ok` | `#21A330` | Status „erfüllt“ |

## Typografie

- **Original:** MB Corpo A (Serif, für Titel) und MB Corpo S (Sans, für Text), auf der Website als
  „MBCorpo Title“ und „MBCorpo Text“ ausgeliefert. Beide lizenziert, **nie einbinden**.
  Sie gehen auf die Daimler-Hausschriften Corporate A/S von Kurt Weidemann zurück *(unsicher)*.
- **Ersatz Display:** **Source Serif 4** in Gewicht **400** (Akzente höchstens 500), Tracking `0`,
  Zeilenhöhe 1,05–1,1. Alternative: Libre Caslon Text.
- **Ersatz Body:** **Inter** 300–400 für Fließtext, 500 für Labels. Alternative: IBM Plex Sans.
- **Keine Fettung:** Hierarchie entsteht durch Größe und den Wechsel Serif/Sans, nicht durch Bold.
- **Eyebrows:** Inter 400, klein (0,85–0,95 cqw), in Satzschreibung oder Kleinbuchstaben, Tracking `0`, in `--text-muted`.
  Keine weit gesperrten Versalien.
- **Kennzahlen:** Source Serif 4 in 300–400, sehr groß; Einheit klein in Inter und Silber.

## Atmosphäre

- **Flach, edel, ruhig.** Kein Grain, kein Raster, keine farbigen Glows.
- Tiefe durch **Hell-Dunkel-Rhythmus**: ein schwarzes Band neben weißen Flächen, oder die ganze Folie
  in Schwarz mit `#141414`-Karten.
- Höchstens ein sehr weicher, neutraler Lichtschein (weiß, 4–6 % Deckkraft) oben im Schwarz, wie Studio-Licht.
- **Silber** nur als feine Linie oder als dezenter Metall-Verlauf auf einer Kante, nie als Fläche.
- Bildsprache auf der Website: cineastische Fahrzeug- und Architekturfotos. Auf Folien ersetzt durch große
  Zahlen, viel Schwarz und feine Linien-Grafiken.

## Signatur-Elemente

- **Serif über Sans:** große Serifen-Headline in Normalgewicht, darunter ruhige Grotesk.
- **Kino-Band:** tiefschwarze Fläche mit einer einzigen großen Aussage, im Wechsel mit weißen Inhaltsflächen.
- **Silberne Haarlinie** (1 px, Verlauf `#D8DCDF → #A4AAAE`) als Trenner oder Unterstreichung.
- **Eckige Geometrie:** Karten ohne Radius, Kreise höchstens für Avatare oder Status-Punkte.
- **Leise Eyebrows** in Grau und Satzschreibung statt lauter Versalien-Labels.

## Auf Folien übertragen

- **Header:** msg-Absender mit dem offiziellen msg-Logo (negativ auf Schwarz, positiv auf Weiß, siehe `regeln.md` §4),
  rechts ein schlichter Pill mit silberner Haarlinie und ohne Füllung. **Kein** Stern, kein Mercedes-Schriftzug.
- **Hero:** leise Eyebrow in Grau, Headline in Source Serif 4 400 (4,0–4,8 cqw), Akzentwort kursiv statt farbig;
  Lead in Inter 300 (1,4–1,5 cqw) in `--text-muted`. Auf Schwarz: weiße Headline, silberne Linie darunter.
- **Karten:** eckig (Radius 0), hell `--panel` oder dunkel `--panel-dark` mit Haarlinie; oben kleines Label,
  dann große Serifen-Kennzahl mit silberner Einheit, Titel in Inter 500, Text in Inter 300.
  Gleich groß über `repeat(3,1fr)`.
- **Footer:** silberne Haarlinie über volle Breite, Trust-Punkte als kleine graue Labels, Schluss-Claim rechts
  in Source Serif 4 kursiv.
- **Dunkle Variante (Bühne, Default für Pitches):** Grund `#000000`, Karten `#141414`, Text `#FFFFFF`,
  Sekundärtext `#9F9F9F`, Silber bleibt Linie.

## Do / Don't

**Do**
- Schwarz-Weiß als Basis, Silber als einzige Veredelung.
- Serifen-Headlines in Normalgewicht, viel Ruhe und Luft.
- Eckige Karten und exakte Haarlinien.
- Klare Hell-Dunkel-Wechsel statt Effekte.

**Don't**
- Kein Mercedes-Stern, kein Schriftzug, keine Fahrzeugfotos, keine Nachahmung offizieller Mercedes-Dokumente.
- Keine lizenzierten Corpo-Schriften einbinden; nur die Ersatzschriften.
- Keine fetten Headlines, keine gesperrten Versalien-Eyebrows.
- Keine bunten Akzente, keine farbigen Glows, kein Silber als Vollfläche; Blau nur funktional (Fokus, Regler).
