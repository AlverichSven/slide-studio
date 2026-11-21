---
name: PwC (inspiriert)
kategorie: marke
description: Warmer Prüfer- und Berater-Look auf Weiß mit Schwarz als Textfarbe und PwC-Orange (#D04A02) als Hauptakzent, ergänzt um Tangerine, Gelb, Rose und Rot. Serif-Titel im Charter-Stil, sachliche Grotesk für Text, flache Farbblöcke für Kennzahlen und graue Charts mit einer warmen Reihe.
quelle: pwc.com / pwc.de (Abruf 2026-10-29 mit HTTP 403 verweigert, keine Werte direkt ablesbar) · slidespeak.co/slide-design-prompts/prompts/pwc-style (Sekundärquelle Palette/Folienkonventionen, 2026-10-29) · brandpalettes.com/pwc-colors (Sekundärquelle Logo-Farben, 2026-10-29)
colors:
  bg: "#FFFFFF"
  bg-2: "#F2F2F2"           # zarte Fläche, abgeleitet
  text: "#000000"           # Titel
  text-body: "#2D2D2D"      # Fließtext, unsicher
  text-muted: "#464646"     # Sekundärtext, unsicher
  text-subtle: "#7D7D7D"    # Quellen, Fußnoten, unsicher
  accent: "#D04A02"         # PwC-Orange, Hauptakzent, unsicher (Sekundärquelle)
  accent-2: "#EB8C00"       # Tangerine, unsicher
  highlight: "#FFB600"      # Gelb, unsicher
  rose: "#DB536A"           # Rose, unsicher (andere Quelle: #D93954)
  red: "#E0301E"            # Rot, unsicher
  panel: "#FFF5ED"          # warmer Hinweis-Kasten, abgeleitet
  panel-line: "#DEDEDE"     # Haarlinie, unsicher
typography:
  display: { fontFamily: "ITC Charter (Serif, lizenziert)", ersatz: "Charis SIL", fontWeight: 400-700, letterSpacing: 0 }
  body:    { fontFamily: "Helvetica Neue (lizenziert; in Office: Arial)", ersatz: "Inter", fontWeight: 400-600 }
  mono:    { fontFamily: "– (nicht verwendet)", ersatz: "Inter, tabular-nums" }
  google-fonts: "https://fonts.googleapis.com/css2?family=Charis+SIL:ital,wght@0,400;0,700;1,400&family=Inter:wght@400;500;600;700&display=swap"
rounded: { card: 0, pill: 0 }
---

## Überblick

Seriös und trotzdem warm: weißer Grund, schwarze Serif-Titel und eine Palette aus Orange-, Gelb- und
Rottönen, die Energie gibt, ohne laut zu werden. Typisch sind ruhige Textfolien im Wechsel mit
flächigen Farbblöcken für einzelne Kennzahlen. Passt für Prüfungs-, Regulatorik- und
Transformationsthemen, Management Summaries und Entscheidungsvorlagen mit Zahlen.
Inspiration, keine Kopie: keine Logos, kein Mosaik-Signet, keine lizenzierten Schriften.

> **Hinweis zu den Werten:** pwc.com und pwc.de verweigern den automatischen Abruf (403). Alle
> Farbwerte stammen aus Sekundärquellen und sind **unsicher**; Logo-Aggregatoren nennen abweichende
> Werte (z. B. Orange `#DB4E18`, Rose `#E669A2`). Bei offiziellem Einsatz mit PwC-Unterlagen abgleichen.
> Dass PwC Charter und Helvetica einsetzt, ist ebenfalls nicht primär belegt *(unsicher)*.

## Farben

| Token | Wert | Verwendung |
|---|---|---|
| `--bg` | `#FFFFFF` | Folie |
| `--bg-2` | `#F2F2F2` *(abgeleitet)* | Marginalspalte, ruhige Flächen |
| `--text` | `#000000` | Titel, große Kennzahlen |
| `--text-body` | `#2D2D2D` *(unsicher)* | Fließtext |
| `--text-muted` | `#464646` *(unsicher)* | Lead, Achsenlabels |
| `--text-subtle` | `#7D7D7D` *(unsicher)* | Quelle, Fußnoten, Seitenzahl |
| `--accent` | `#D04A02` *(unsicher)* | PwC-Orange: Kernreihe, Kennzahl-Block, Linie |
| `--accent-2` | `#EB8C00` *(unsicher)* | Tangerine: zweiter Farbblock, zweite Reihe |
| `--highlight` | `#FFB600` *(unsicher)* | Gelb: Kennzahl-Block mit schwarzer Schrift |
| `--rose` | `#DB536A` *(unsicher)* | Rose: nur als Ergänzung, nie neben Rot |
| `--red` | `#E0301E` *(unsicher)* | Rot: Callout-Rahmen, Warnung, Delta |
| `--panel` | `#FFF5ED` *(abgeleitet)* | Fazit-Kasten |
| `--panel-line` | `#DEDEDE` *(unsicher)* | Haarlinien |

## Typografie

- **Original:** ITC Charter (Serif) für Titel, Helvetica Neue für Text, in Office-Vorlagen Georgia/Arial *(unsicher)*. Nie einbinden.
- **Ersatz Titel:** **Charis SIL** (auf Bitstream Charter basierend, also sehr nah am Original), Gewicht 400, Satzschreibung, Tracking 0, Zeilenhöhe 1,15. Betonung durch einen **fetten** Teil (700), nicht durch Farbe.
- **Ersatz Text:** **Inter** 400, Labels 600.
- **Action Title:** 2,4–3,0 cqw, Satz mit Aussage, schwarz.
- **Untertitel/Zitate:** Charis SIL Italic, 1,4–1,6 cqw.
- **Zahlen:** in Farbblöcken sehr groß (5–7 cqw), Charis SIL 700 oder Inter 600, tabellarische Ziffern.

## Atmosphäre

- **Flach und hell.** Kein Grain, kein Glow, keine Schatten, keine Verläufe, keine runden Ecken.
- Wärme entsteht durch **vollflächige Farbblöcke** (Orange, Tangerine, Gelb) mit weißer oder schwarzer Schrift.
- Charts grau mit genau **einer** warmen Reihe, dazu ein dünner roter Callout-Rahmen (1px) um die entscheidende Veränderung.
- Kapitel-Trenner: riesige Ziffer in Orange neben einem Serif-Titel.

## Signatur-Elemente

- **Serif-Titel in Schwarz**, Akzent durch Fettung statt Farbe.
- **Farbblock-Kennzahl:** eine Kachel in Orange (weiße Schrift) oder Gelb (schwarze Schrift) mit großer Zahl.
- **Warme Akzentlinie** (3–4 px Orange) links an Kästen oder über Spalten.
- **Roter Callout-Rahmen** um eine Zahl oder Stelle im Chart.
- **Große Kapitel-Ziffer** in Orange.
- Quellen- und Fußnotenzeile klein und grau unten links.

## Auf Folien übertragen

- **Header:** links kleine graue Rubrik/Datum, rechts das offizielle msg-Logo (positiv) klein; darunter der Action Title in Charis SIL. **Kein** PwC-Schriftzug, kein Mosaik-Signet.
- **Hero:** Titelfolie weiß, großer Serif-Titel (4–4,6 cqw) im unteren linken Drittel, darunter Untertitel kursiv; als Akzent ein abstraktes Feld aus 3–4 warmen Rechtecken in einer Ecke (keine Nachbildung des PwC-Logos).
- **Karten:** 3 gleich große Kacheln (`repeat(3,1fr)`, `height:100%`): entweder alle weiß mit 4px-Orange-Linie oben, oder genau eine als Farbblock (Orange) für die Kernzahl, die übrigen weiß mit Haarlinie. Titel Inter 600, Text Inter 400.
- **Charts:** Balken in `#DEDEDE`/`#7D7D7D`, Kernreihe Orange, Werte direkt beschriftet, keine Gitterlinien; die Botschaftsstelle mit 1px-Rahmen in `--red`.
- **Footer:** Quelle und Fußnoten (0,8 cqw, grau) links über einer Zeile „msg | Seitenzahl“; rechts optional „Vertraulich“ kursiv.

## Do / Don't

**Do**
- Schwarz-Weiß als Basis, Orange als Hauptakzent, maximal zwei warme Töne pro Folie.
- Farbblöcke nur für die eine Kennzahl, die zählt.
- Serif-Titel als ganzer Satz, Betonung fett.
- Quelle unter jedem Chart.

**Don't**
- Keine PwC-Logos, kein Schriftzug „pwc“, kein Mosaik oder Fächer im Stil des Signets, keine Nachahmung echter PwC-Unterlagen.
- Keine Blau- oder Grüntöne, keine Verläufe, Schatten oder runden Ecken.
- Rose und Rot nicht nebeneinander, Gelb nie als Schriftfarbe auf Weiß.
- Keine bunten Regenbogen-Charts mit allen fünf Akzentfarben.
