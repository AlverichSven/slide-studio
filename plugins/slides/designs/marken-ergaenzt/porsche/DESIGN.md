---
name: Porsche (inspiriert)
kategorie: marke
description: Präzise, ruhige Automotive-Eleganz auf Weiß oder fast schwarzem Grund (#010205), fast monochrom mit sparsamem Porsche-Rot (#D5001C) als einzigem Signal. Große Headlines in normalem Gewicht ohne enges Tracking, feine Haarlinien, große Kennzahlen mit kleiner Einheit und technische Labels.
quelle: designsystem.porsche.com/v4 (Farb-Tokens, abgerufen 2026-10-29) · porsche.com (Struktur; CSS nicht abrufbar, Zugriff verweigert) · webdesignhot.com/design.md/porsche (Sekundärquelle, 2026-10-29)
colors:
  bg: "#FFFFFF"             # canvas hell
  bg-dark: "#010205"        # primary / canvas dunkel (Porsche Design System v4)
  text: "#010205"
  text-muted: "#707072"     # contrast-medium (#111113 @ 60 %) auf Weiß, gerundet
  text-subtle: "#919193"    # contrast-low (#242428 @ 50 %) auf Weiß, gerundet
  accent: "#D5001C"         # Porsche-Rot – unsicher (Sekundärquelle), sparsam
  accent-hover: "#BD0017"   # unsicher (Sekundärquelle)
  highlight: "#C9A55C"      # Heritage-Gold – nur in Ausnahmefällen, unsicher
  panel: "#F1F1F4"          # surface hell (hsl 240 10% 95%)
  panel-dark: "#19191A"     # surface dunkel (hsl 240 2% 10%)
  panel-line: "rgba(1,2,5,.12)"
  ok: "#197E10"             # success hell
typography:
  display: { fontFamily: "Porsche Next", ersatz: "Manrope", fontWeight: 400-500, letterSpacing: 0 }
  body:    { fontFamily: "Porsche Next", ersatz: "Manrope", fontWeight: 400-600 }
  mono:    { fontFamily: "SF Mono (nur Spec-Seiten)", ersatz: "JetBrains Mono", fontWeight: 400-500 }
  google-fonts: "https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap"
rounded: { card: 1.1cqw, cta: .85cqw, pill: 999px }
---

## Überblick

Ruhige, technische Eleganz: viel Weiß oder tiefes Fast-Schwarz, präzise Haarlinien, große Kennzahlen
mit kleiner Einheit und kaum Farbe. Porsche-Rot ist ein Signal, keine Fläche. Referenz-Umsetzung: `examples/showcase-porsche-x-apple.html`. Die Headlines wirken
selbstbewusst durch Größe und Ruhe, nicht durch Fettung. Passt für Folien, die Präzision,
Leistung und Qualität ausstrahlen sollen, besonders im Mix mit einem minimalistischen Basis-Design
(z. B. „Porsche × Apple“).

> **Hinweis zu den Werten:** Neutralfarben stammen aus dem öffentlichen Porsche Design System v4
> (HSL-Werte in Hex umgerechnet). Das Rot `#D5001C` und das Heritage-Gold stammen aus einer
> Sekundärquelle und sind **unsicher**; bei Bedarf mit Original-CI abgleichen.

## Farben

| Token | Wert | Verwendung |
|---|---|---|
| `--bg` | `#FFFFFF` | heller Grund (Standard auf porsche.com) |
| `--bg-dark` | `#010205` | tiefes Fast-Schwarz mit Blaustich; dunkle Bänder, Bühnen-Variante, Primärtext auf Hell |
| `--panel` | `#F1F1F4` | helle Fläche für Karten und Bänder |
| `--panel-dark` | `#19191A` | Fläche auf dunklem Grund |
| `--text` | `#010205` | Headlines und Text auf Hell |
| `--text-muted` | `#707072` | Sekundärtext |
| `--text-subtle` | `#919193` | Labels, Einheiten, Linien |
| `--accent` | `#D5001C` *(unsicher)* | Porsche-Rot: ein Punkt, eine Linie, eine Kennzahl, **nie Fläche** |
| `--highlight` | `#C9A55C` *(unsicher)* | Heritage-Gold, nur wenn ausdrücklich gewünscht |
| `--ok` | `#197E10` | Status „erfüllt“ |
| Fokus | `#1A44EA` | nur für interaktive Fokus-Ringe |

## Typografie

- **Original:** Porsche Next (lizenziert, nie einbinden). Breite, technisch-klare Grotesk.
- **Ersatz:** **Manrope** (Display 400–500, Body 400–600). Alternative: Inter Tight.
- **Headlines:** groß, Gewicht **400** (höchstens 500), Tracking `0`, Satzschreibung. Kein Bold, kein enges Tracking.
- **Kennzahlen:** sehr groß in 300–400, die Einheit klein (ca. 35 %) und in `--text-muted` daneben.
- **Labels:** Manrope 600 in klein, VERSALIEN, Tracking `.08em`–`.14em`, oder JetBrains Mono für Spec-Werte.
- Buttons/CTAs in Satzschreibung, nie in Versalien.

## Atmosphäre

- **Flach und präzise.** Kein Grain, keine Glows, keine dekorativen Verläufe.
- Tiefe entsteht durch Wechsel von hellen und fast schwarzen Bändern und durch exakte **Haarlinien** (1px, 10–15 % Deckkraft).
- Bildsprache auf der Website: cineastische Vollflächen-Fotos. Auf Folien ersetzt durch große Zahlen,
  feine Linien-Grafiken (Tacho-/Skalen-Anmutung) und viel Luft.
- Schatten höchstens weich und tief (`0 20px 48px -12px rgba(0,0,0,.18)`), nur für schwebende Elemente.

## Signatur-Elemente

- **Kennzahl + kleine Einheit** („3,5 s“, „1 Ordner“) als Blickfang.
- **Feine Skala / Messlinie** mit Teilstrichen, ein roter Marker.
- **Rot nur als Signal:** höchstens ein bis zwei kleine rote Stellen pro Folie (kurzer Strich vor dem Eyebrow, Nadel/Marker, Punkt).
- Großzügige, ruhige Headline in Normalgewicht.
- Technische Labels in Versalien mit weitem Tracking.

## Auf Folien übertragen

- **Header:** dezenter Absender links („msg · Slide Studio“), rechts ein schlichter Pill mit Haarlinie, keine Füllfarbe. **Kein** Porsche-Wappen oder Schriftzug.
- **Hero:** Eyebrow in Versalien mit kurzem roten Strich davor, Headline 3,8–4,4 cqw in Gewicht 400, Lead in `--text-muted`.
- **Karten:** `--panel` oder weiß mit Haarlinie, Radius ca. 1,1 cqw (≈ 16 px). Oben Spec-Label, darunter große Kennzahl mit Einheit, dann Titel und Text.
- **Footer:** Haarlinie über voller Breite, Trust-Punkte als kleine Versalien-Labels, Claim rechts in normalem Gewicht.
- **Dunkle Variante (Bühne):** Grund `#010205`, Panels `#19191A`, Text `#FAFBFF`, Rot bleibt Signal.

## Do / Don't

**Do**
- Viel Luft, wenige Elemente, exakte Ausrichtung.
- Rot nur als kleines Signal (ein bis zwei Stellen pro Folie).
- Kennzahlen groß, Einheiten klein.
- Headlines in Normalgewicht.

**Don't**
- Keine Verläufe, Glows oder Glas-Effekte.
- Kein Rot als Flächenfarbe, kein roter Fließtext.
- Keine fetten oder eng getrackten Headlines.
- Keine Versalien-CTAs, keine Porsche-Logos, -Wappen oder Fahrzeugfotos.
