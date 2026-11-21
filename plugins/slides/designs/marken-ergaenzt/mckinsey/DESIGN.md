---
name: McKinsey (inspiriert)
kategorie: marke
description: Nüchterner Beratungs-Look auf Weiß mit tiefem Navy (#051C2C) für Action Titles und Electric Blue (#2251FF) als einzigem Akzent. Kantige Serif für Titel, klare Grotesk für Text, Exhibits mit grauen Balken, direkten Datenlabels und Quellenzeile.
quelle: mckinsey.com (Stylesheets /redesign/resources/css/, Tokens --mdc-color-palette-deep-blue und -electric-blue sowie Schriften Bower und McKinsey Sans, laut Suchauszug, abgerufen 2026-10-29; direkter CSS-Abruf per Timeout gescheitert) · wolffolins.com/work/mckinsey (Identität) · slidespeak.co/slide-design-prompts/prompts/mckinsey-style (Sekundärquelle für Neutraltöne und Folienkonventionen, 2026-10-29)
colors:
  bg: "#FFFFFF"             # Inhaltsfolien
  bg-dark: "#051C2C"        # McKinsey Deep Blue (Token deep-blue), Titel- und Kapitelfolien
  text: "#051C2C"           # Action Titles und Text
  text-muted: "#4E5B66"     # Fließtext/Labels, unsicher (Sekundärquelle)
  text-subtle: "#7A8794"    # Quellen, Fußnoten, abgeleitet
  accent: "#2251FF"         # McKinsey Electric Blue (Token electric-blue), einmal pro Folie
  highlight: "#00A9F4"      # Cyan für eine zweite Datenreihe, unsicher, sehr sparsam
  data-grey: "#8FA9BD"      # graue Balken in Exhibits, unsicher (Sekundärquelle)
  panel: "#F0F4F8"          # Takeaway-Kasten, Tracker-Band, unsicher (Sekundärquelle)
  panel-line: "#D6DEE6"     # Haarlinie unter Titel und über Footer, unsicher (Sekundärquelle)
typography:
  display: { fontFamily: "Bower (Hausschrift, Serif, Radim Peško)", ersatz: "Playfair Display", fontWeight: 600-700, letterSpacing: -0.01em }
  body:    { fontFamily: "McKinsey Sans (Grotesk, auf Basis Theinhardt)", ersatz: "Inter", fontWeight: 400-600 }
  mono:    { fontFamily: "– (nicht verwendet)", ersatz: "Inter, tabular-nums" }
  google-fonts: "https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&family=Inter:wght@400;500;600;700&display=swap"
rounded: { card: 0, pill: 0 }
---

## Überblick

Der Inbegriff der Vorstandsfolie: weißer Grund, ein tiefes Navy, ein einziges elektrisches Blau und
eine Titelzeile, die bereits die Schlussfolgerung ausspricht. Die Wirkung entsteht durch Strenge,
Weißraum und saubere Exhibits, nicht durch Dekoration. Passt für Entscheidungsvorlagen,
Business Cases, Marktanalysen und jede Folie, die „Was folgt daraus?“ in einem Satz beantworten soll.
Inspiration, keine Kopie: keine Logos, keine Marke, keine lizenzierten Schriften.

> **Hinweis zu den Werten:** `#051C2C` (Deep Blue) und `#2251FF` (Electric Blue) stehen laut
> Suchauszug als CSS-Variablen in den öffentlichen Stylesheets von mckinsey.com. Grau-, Linien- und
> Flächentöne stammen aus einer Sekundärquelle bzw. sind abgeleitet und **unsicher**.

## Farben

| Token | Wert | Verwendung |
|---|---|---|
| `--bg` | `#FFFFFF` | Inhaltsfolien |
| `--bg-dark` | `#051C2C` | Titel-, Kapitel- und Schlussfolien (Weiß auf Navy) |
| `--text` | `#051C2C` | Action Title, Kennzahlen, Text |
| `--text-muted` | `#4E5B66` *(unsicher)* | Fließtext, Achsenlabels |
| `--text-subtle` | `#7A8794` *(abgeleitet)* | Quellenzeile, Fußnoten, Seitenzahl |
| `--accent` | `#2251FF` | Electric Blue: die eine Kernreihe im Chart, Takeaway-Linie, eine Kennzahl |
| `--highlight` | `#00A9F4` *(unsicher)* | Cyan, nur als zweite Datenreihe, wenn unvermeidbar |
| `--data-grey` | `#8FA9BD` *(unsicher)* | alle übrigen Balken und Linien in Exhibits |
| `--panel` | `#F0F4F8` *(unsicher)* | Takeaway-Kasten, Tracker-Band |
| `--panel-line` | `#D6DEE6` *(unsicher)* | Haarlinien (1px) |

## Typografie

- **Original:** Bower (eigens entwickelte Serif, benannt nach Marvin Bower) für Headlines,
  McKinsey Sans für Text; beides lizenziert, nie einbinden. Fallback im Original: Georgia.
- **Ersatz Titel:** **Playfair Display** 600 (Titelfolie bis 700), Satzschreibung, Tracking `-0.01em`, Zeilenhöhe 1,12.
- **Ersatz Text:** **Inter** 400 (Text), 600 (Chart-Header, Labels).
- **Action Title:** 2,4–3,0 cqw, höchstens zwei Zeilen, ganzer Satz mit Verb, nie fett-kursiv.
- **Labels/Tracker:** Inter 600, 0,8–0,9 cqw, VERSALIEN mit Tracking `.08em`.
- **Zahlen:** `font-variant-numeric: tabular-nums lining-nums`, Einheiten in eigener grauer Zeile („in Mio. €“).

## Atmosphäre

- **Flach und weiß.** Kein Grain, kein Glow, keine Schatten, keine Verläufe, keine runden Ecken.
- Ordnung durch **Haarlinien**: eine unter dem Titel, eine über dem Footer.
- Titelfolie: Navy-Vollfläche mit wenigen dünnen, unterschiedlich langen Electric-Blue-Linien (abstrakt, kein Signet).
- Keine dekorativen Fotos. Die Grafik ist der Inhalt.

## Signatur-Elemente

- **Action Title:** die Schlussfolgerung als Satz (≤ 15 Wörter), nie ein Themen-Label wie „Marktüberblick“.
- **Exhibit-Nummer:** „Abbildung 3“ in kleinen Versalien über dem Chart, darunter Chart-Titel fett, Einheit grau.
- **Graue Balken + ein blauer:** nur die Reihe mit der Botschaft ist Electric Blue.
- **Direkte Datenlabels** auf bzw. über den Balken, keine Gitterlinien, keine y-Achse, keine Legende.
- **Quellenzeile** unten links: „Quelle: …; Analyse msg“, nummerierte Fußnoten (¹ ²).
- **Takeaway-Kasten** in `--panel` mit 3px blauer Linie links, beginnt mit „Fazit:“.
- **Wasserfall/Brücke** als typischer Chart für Herleitungen.

## Auf Folien übertragen

- **Header:** links Tracker/Breadcrumb in kleinen Versalien („Ausgangslage · **Business Case** · Umsetzung“, aktiver Teil Navy, Rest grau); rechts klein das offizielle msg-Logo (positiv). Darunter der Action Title, dann 1px-Haarlinie über volle Breite. **Kein** McKinsey-Schriftzug.
- **Hero:** entfällt auf Inhaltsfolien, dort trägt der Action Title. Auf der Titelfolie: Navy-Fläche, Titel in Playfair Display 600, 4–4,6 cqw, weiß; Untertitel und Datum in `#8FA9BD`, „Vertraulich“ in kleinen Versalien.
- **Karten:** als 2–3 gleich breite Spalten (`repeat(3,1fr)`, `height:100%`) ohne Rahmen, getrennt durch Weißraum oder senkrechte Haarlinie; oben Exhibit-Label, dann große Kennzahl in Navy (eine davon in Electric Blue), Titel fett, Text in `--text-muted`.
- **Charts:** Balken flach, Breite ca. 60 % des Slots, Grau `#8FA9BD`, Kernreihe `#2251FF`; Prognose als gestrichelte Umrisse; Werte direkt beschriftet.
- **Footer:** Haarlinie, darüber Fußnoten und Quelle links (0,8 cqw, `--text-subtle`), rechts „msg | Seitenzahl“.

## Do / Don't

**Do**
- Jede Folie mit einem Satz-Titel, der allein die Botschaft trägt.
- Ein Akzent pro Folie: genau eine Stelle in Electric Blue.
- Quelle und Einheit immer angeben, Fußnoten nummerieren.
- Viel Weißraum, linksbündig, strenge Raster.

**Don't**
- Keine McKinsey-Logos, kein Schriftzug, keine Bower- oder McKinsey-Sans-Dateien, keine Nachahmung echter McKinsey-Dokumente („McKinsey & Company“ im Footer o. Ä.).
- Keine Verläufe, Schatten, runden Ecken, Icons-Sammlungen oder Stockfotos.
- Keine zweite gleichberechtigte Akzentfarbe, keine bunten Chart-Paletten.
- Keine Themen-Titel ohne Aussage, keine Legenden, wo direkte Labels gehen.
