# Ein Design auf eine Folie übertragen

Die meisten Profile in `designs/` beschreiben **Websites** (Marken-Designs aus awesome-design-md)
oder Corporate Designs. Eine Folie ist keine Website. Diese Anleitung erklärt, wie du ein Profil
übersetzt, ohne das Raster aus `regeln.md` zu verlieren.

## 1. Was du aus einem DESIGN.md übernimmst

| Aus dem Profil | Auf der Folie |
|---|---|
| `colors` (canvas, ink, primary, surfaces) | `:root`-Tokens: `--bg`, `--bg-2`, `--text`, `--text-muted`, `--accent`, `--highlight`, `--panel`, `--panel-line` |
| `typography` (Display, Body, Mono) | `--font-display`, `--font-body`, `--font-mono` + Gewichte, Tracking, Zeilenhöhe |
| `rounded` | Radien von Folie, Karten, Pills (in `cqw` umrechnen: ca. 1 px ≈ 0,07 cqw bei 1440 px Folienbreite) |
| Elevation & Depth | Schatten, Glows, Grain/Raster ja oder nein |
| Do's & Don'ts, Atmosphäre | Tonalität, Bildsprache, Dichte, Weißraum |
| Komponenten (Buttons, Cards, Chips) | Karten, Pills, Kennzahlen-Kacheln, Labels |

**Gleich bleibt immer:** 16:9 mit Container Queries, eine Kernbotschaft, gleich große Karten, nichts
abgeschnitten, Ablage und Versionierung (`regeln.md`).

## 2. Größen umrechnen

Web-Größen sind in `px` für ~1440 px Viewport angegeben. Auf der Folie gilt **1 px ≈ 0,07 cqw**.
Die Faustregel: Folien brauchen **größere** Schrift als Websites, weil sie aus der Distanz gelesen werden.

| Rolle | Web (typisch) | Folie |
|---|---|---|
| Hero/Display | 56–80 px | 3,6–5,5 cqw |
| Headline H2 | 32–48 px | 2,6–3,6 cqw |
| Lead | 18–21 px | 1,35–1,6 cqw |
| Fließtext | 14–17 px | 1,1–1,3 cqw |
| Labels/Eyebrows | 11–13 px | 0,8–1 cqw |

## 3. Schriften ersetzen (lizenzierte Schriften nie einbinden)

| Original | Google-Fonts-Ersatz |
|---|---|
| SF Pro Display/Text (Apple) | **Inter** (Display 600, Tracking −0,02em) |
| Porsche Next | **Manrope** oder **Inter Tight** |
| Helvetica Neue / Arial-Stil | **Inter** |
| BMW Type / Geometrische Grotesk | **Outfit**, **Urbanist** |
| Editorial-Serif (Zeitungen, Magazine) | **Playfair Display**, **Source Serif 4**, **Fraunces** |
| Condensed-Headlines (Magazine, Sport) | **Barlow Condensed**, **Oswald**, **Anton** |
| Mono | **IBM Plex Mono**, **JetBrains Mono** |
| Carnac (m3) | Original per `scripts/inline_assets.py` einbetten, sonst **Outfit** |

Nenne die Ersetzung in der Abgabe-Notiz.

## 4. Designs mischen („Porsche × Apple“)

Lege vorher fest, **welches Design welche Ebene liefert**, und schreib es als Kommentar in den `<head>`:

```
<!-- DESIGN-MIX: Struktur & Weißraum: Apple · Farbe & Akzent: Porsche · Typografie: Porsche-Charakter (Manrope) -->
```

Bewährte Aufteilung:
1. **Basis-Design** liefert Hintergrund, Weißraum, Raster-Dichte und Tonalität.
2. **Akzent-Design** liefert Akzentfarbe(n), Highlight, Schrift-Charakter der Headlines oder ein Signatur-Element
   (z. B. Porsche: präzise Haarlinien, tiefes Schwarz, ein einziges Signalrot, sehr ruhige Typografie).
3. **Nie** zwei Akzentfarben gleichberechtigt. Höchstens eine Primär- und eine Signalfarbe.

## 5. Hell oder dunkel

Folge dem Profil. Viele Marken-Designs sind hell (Apple, SAP, Notion), viele Premium-Pitches dunkel.
Hat ein Profil beide Modi (Apple: helle und dunkle Kacheln, m3: Light und Dark), wähle nach Anlass:
**dunkel** für Pitch und Bühne, **hell** für Arbeitsunterlagen, Onepager und Druck.

## 6. Atmosphäre-Bausteine je nach Design

- **nexinsure Premium Dark (msg):** Glows in msg-Rot/Lila/Blau, Grain, maskiertes Raster, Glas-Karten, Divided Circle, Viertelkreis-Formen.
- **Flach und minimal (Apple, SAP, Notion):** kein Grain, keine Glows. Wirkung durch Weißraum, große Typografie
  und eine einzige Akzentfarbe. Karten mit Haarlinie oder leichter Flächentönung.
- **Editorial (Magazine, Wirtschaftspresse):** Serif-Headlines, Spaltenraster, Kicker/Dachzeile, Haarlinien,
  Zitat-Blöcke, Zahlen als große Initialen. Kein Glas, keine Glows.
- **Automotive/Luxus (Porsche, BMW, Ferrari):** viel Dunkel oder Hell-Grau, präzise feine Linien, große
  Zahlen mit kleiner Einheit, technische Mono-Labels und sparsam eingesetzte Signalfarbe.

## 7. Kundendesign + Hausdesign

„Folie für Kunde X“ ohne Designwunsch: **Standard-Design** (aus „Meine Vorgaben“) und X als **Kundenfarbe** (Pill, Splitbalken).
„Folie **im Design von** X“ (Kunde oder andere Marke): Das Profil liefert den Look. Der Nutzer bleibt Absender mit seinem
**offiziellen Absender-Logo** (positiv auf hellem, negativ auf dunklem Grund). Es steht klein, oben rechts oder im Footer,
nie größer als ca. 7 cqw. Kundenlogos nur, wenn der Nutzer sie liefert.
