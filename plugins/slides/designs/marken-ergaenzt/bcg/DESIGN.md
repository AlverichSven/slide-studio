---
name: BCG (inspiriert)
kategorie: marke
description: Ruhiger Strategieberatungs-Look auf warmem Ivory (#FCFBFA) mit Midnight Green (#0C2B15) als Text- und Dunkelfarbe und Pulse Green (#21BF61) als Akzent, Fresh Green nur in Kombination. Serif-Titel mit Autorität, schlichte Grotesk für Text, grüne Kernreihe in sonst grauen Exhibits.
quelle: brandguide.bcg.com/rebranded/colors und /typography (Core Palette und Schriftnamen laut Suchauszug, abgerufen 2026-10-29; Seiten selbst hinter BCG-Login) · bcg.com (Struktur; CSS nicht abrufbar, Zugriff verweigert) · zecraft.com (Agentur, Hintergrund zu Henderson BCG, 2026-10-29)
colors:
  bg: "#FCFBFA"             # Ivory (Core Palette)
  bg-white: "#FFFFFF"       # alternative Inhaltsfolie
  bg-dark: "#0C2B15"        # Midnight Green (Core Palette), Titel-/Kapitelfolien
  text: "#0C2B15"           # Midnight Green
  text-muted: "#4A5A4F"     # abgeleitet (Midnight Green aufgehellt)
  text-subtle: "#7D8A80"    # Quellen, Fußnoten, abgeleitet
  accent: "#21BF61"         # Pulse Green (Core Palette)
  accent-dark: "#197A56"    # dunkleres Grün für Text-Akzente auf Hell, unsicher (frühere BCG-Palette)
  highlight: "#96F878"      # Fresh Green (Core Palette), nie allein auf Weiß
  data-grey: "#B8BDB9"      # graue Balken, abgeleitet
  panel: "#EEF3EC"          # zarte grüne Fläche, abgeleitet
  panel-line: "rgba(12,43,21,.14)"
typography:
  display: { fontFamily: "Henderson BCG Serif (Hausschrift, proprietär)", ersatz: "Source Serif 4", fontWeight: 400-600, letterSpacing: -0.01em }
  body:    { fontFamily: "Henderson BCG Sans (Hausschrift, proprietär)", ersatz: "Instrument Sans", fontWeight: 400-600 }
  mono:    { fontFamily: "– (nicht verwendet)", ersatz: "Instrument Sans, tabular-nums" }
  google-fonts: "https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,500;0,8..60,600;1,8..60,400&family=Instrument+Sans:wght@400;500;600;700&display=swap"
rounded: { card: 0, pill: 999px }
---

## Überblick

Grün als Erbe, Ruhe als Haltung: ein warmer Ivory-Grund, tiefes Midnight Green statt Schwarz und ein
lebendiges Pulse Green als Signal. Die Serif-Titel wirken wie gesichertes Wissen, die Grotesk bleibt
im Hintergrund. Passt für Strategie-, Transformations- und Nachhaltigkeitsthemen, Zielbilder und
Roadmaps, die souverän statt laut wirken sollen.
Inspiration, keine Kopie: keine Logos, keine Marke, keine Henderson-Schriften.

> **Hinweis zu den Werten:** Ivory, Midnight Green, Pulse Green und Fresh Green stammen aus der
> Core Palette des BCG-Brandguides (laut Suchauszug; die Seiten selbst liegen hinter einem Login).
> `#197A56` stammt aus der früheren BCG-Palette und ist **unsicher**. Grau- und Flächentöne sind abgeleitet.

## Farben

| Token | Wert | Verwendung |
|---|---|---|
| `--bg` | `#FCFBFA` | Ivory: Standard-Grund |
| `--bg-white` | `#FFFFFF` | Alternative für dichte Tabellen |
| `--bg-dark` | `#0C2B15` | Midnight Green: Titel-, Kapitel-, Schlussfolien |
| `--text` | `#0C2B15` | Titel und Text |
| `--text-muted` | `#4A5A4F` *(abgeleitet)* | Lead, Labels |
| `--text-subtle` | `#7D8A80` *(abgeleitet)* | Quelle, Fußnoten |
| `--accent` | `#21BF61` | Pulse Green: Kernreihe, Linie, Punkt, Kennzahl |
| `--accent-dark` | `#197A56` *(unsicher)* | grüner Text-Akzent auf Hell (Kontrast) |
| `--highlight` | `#96F878` | Fresh Green: Markierung auf Midnight Green oder neben Pulse Green, **nie allein auf Weiß** |
| `--data-grey` | `#B8BDB9` *(abgeleitet)* | übrige Balken |
| `--panel` | `#EEF3EC` *(abgeleitet)* | Fazit-Kasten |
| `--panel-line` | `rgba(12,43,21,.14)` | Haarlinien |

## Typografie

- **Original:** Henderson BCG Serif (primär, Titel) und Henderson BCG Sans (sekundär, Text). Proprietär, nie einbinden.
- **Ersatz Titel:** **Source Serif 4** 500 (Titelfolie 600), Satzschreibung, Tracking `-0.01em`, Zeilenhöhe 1,1. Bold nur sparsam für Schlüsselwörter.
- **Ersatz Text:** **Instrument Sans** 400, Labels 600. Keine Thin/Light-Schnitte.
- **Action Title:** 2,4–3,0 cqw, Satz mit Aussage.
- **Labels:** Instrument Sans 600, 0,8–0,9 cqw, VERSALIEN, Tracking `.08em`, in `--accent-dark`.
- **Zahlen:** tabellarische Ziffern; große Kennzahlen in Source Serif 4 500.

## Atmosphäre

- **Warm und flach.** Ivory statt Reinweiß, kein Grain, keine Glows, keine Schatten.
- Tiefe durch Wechsel von Ivory- und Midnight-Green-Flächen.
- Grün als Linie, Punkt oder Datenreihe; Fresh Green leuchtet am besten auf dem dunklen Grün.
- Bildsprache auf der Website: Fotos und große Zahlen. Auf Folien: große Kennzahlen, einfache Diagramme, viel Luft.

## Signatur-Elemente

- **Ivory + Midnight Green** statt Weiß + Schwarz.
- **Grüne Kernreihe** in sonst grauen Charts, direkte Labels.
- **Kurze grüne Linie** (Pulse Green, 3–4 px) über dem Eyebrow oder links an Kästen.
- **Große Kennzahlen** in Serif mit knapper Erklärung darunter.
- Exhibit-Nummer und Quellenzeile wie in der Beratung üblich.

## Auf Folien übertragen

- **Header:** links Tracker in kleinen grünen Versalien (Kapitel/Abschnitt), rechts das offizielle msg-Logo (positiv) klein; darunter der Action Title in Source Serif 4, dann eine Haarlinie. **Kein** BCG-Schriftzug.
- **Hero:** Titelfolie in Midnight Green: Titel 4–4,6 cqw in Ivory, ein Wort oder eine kurze Linie in Fresh Green, Untertitel in `rgba(252,251,250,.7)`.
- **Karten:** 3 gleich große Spalten (`repeat(3,1fr)`, `height:100%`) auf Ivory, oben 3px Pulse-Green-Linie, dann große Kennzahl in Serif, Titel in Instrument Sans 600, Text `--text-muted`. Alternativ eine Karte in Midnight Green für das Fazit.
- **Charts:** Balken `#B8BDB9`, Kernreihe `#21BF61`, Werte direkt, keine Gitterlinien; Exhibit-Label „Abbildung 2“ darüber, Einheit grau.
- **Footer:** Haarlinie, links Quelle und Fußnoten (0,8 cqw), rechts „msg | Seitenzahl“; Trust-Punkte als Pills mit grüner Umrandung möglich.

## Do / Don't

**Do**
- Ivory als Grund, Midnight Green für Text, Pulse Green als einziger Akzent.
- Fresh Green nur auf dunklem Grün oder zusammen mit Pulse Green.
- Satz-Titel, Exhibit-Nummer, Quelle.
- Großzügiger Weißraum, ruhige Serif.

**Don't**
- Keine BCG-Logos, kein Schriftzug, keine Henderson-Schriftdateien, keine Nachahmung echter BCG-Publikationen.
- Kein reines Schwarz, kein Fresh Green als Schrift oder Fläche auf Weiß.
- Keine bunten Paletten neben dem Grün, keine Verläufe, Glows oder Schatten.
- Keine Thin/Light-Schriftschnitte.
