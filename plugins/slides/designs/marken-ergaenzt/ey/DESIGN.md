---
name: EY (inspiriert)
kategorie: marke
description: Klarer, selbstbewusster Beratungs-Look in Off-Black (#2E2E38) und Weiß mit leuchtendem EY-Gelb (#FFE600) als Signatur. Kräftige, technisch-sachliche Grotesk-Headlines, kühle Grautöne, eckige Formen und eine schräg ansteigende gelbe Lichtkante als Leitmotiv; hell für Arbeitsunterlagen, dunkel (#1A1A24) für die Bühne.
quelle: ey.com/en_gl (ausgeliefertes CSS „ey-unified-site“, Farben und Schriften, abgerufen 2026-10-29) · ey.com/en_pl/newsroom/2024/10/ey-unveils-shape-the-future-with-confidence-brand-expansion (Markenerweiterung 2024, abgerufen 2026-10-29)
colors:
  bg: "#FFFFFF"
  bg-2: "#F6F6FA"           # helle Fläche (Seitenwechsler, Bänder)
  bg-dark: "#1A1A24"        # dunkle Heros und Case-Study-Bänder
  text: "#2E2E38"           # EY Off-Black, Fließtext und Headlines
  text-muted: "#747480"     # Sekundärtext
  text-subtle: "#93939F"    # Labels, Metadaten
  accent: "#FFE600"         # EY-Gelb (brand-color), Fläche/Linie, nie Text auf Weiß
  accent-ink: "#2E2E38"     # Textfarbe auf Gelb
  highlight: "#1A9AFA"      # Info-Blau der Website, sehr sparsam
  panel: "#EAEAF2"          # Fläche hell, Chips
  panel-dark: "#2E2E38"     # Karten auf dunklem Grund
  panel-line: "#C4C4CD"     # Trennlinien (separator)
  ok: "#46D6A6"             # Status grün – nicht aus EY-CSS, aus msg-Tokens
typography:
  display: { fontFamily: "EYInterstate (lizenziert)", ersatz: "Overpass", fontWeight: 700-800, letterSpacing: -.01em }
  body:    { fontFamily: "EYInterstate, Noto Sans", ersatz: "Overpass", fontWeight: 300-400 }
  mono:    { fontFamily: "– (nicht verwendet; Labels in EYInterstate)", ersatz: "Overpass Mono", fontWeight: 400-600 }
  serif:   { fontFamily: "Georgia (Zitate)", ersatz: "Georgia (Systemschrift)" }
  google-fonts: "https://fonts.googleapis.com/css2?family=Overpass:ital,wght@0,300;0,400;0,600;0,700;0,800;1,400&family=Overpass+Mono:wght@400;500;600&display=swap"
rounded: { card: 0, cta: .2cqw, pill: 0 }
---

## Überblick

Sachlich, kontrastreich, zupackend: Off-Black und Weiß tragen die Seite, das leuchtende EY-Gelb setzt
die Energie. Die Typografie ist eine technisch klare Grotesk (Interstate-Familie), Headlines kräftig,
Fließtext leicht. Ordnung entsteht durch eckige Flächen, kühle Grautöne und wenige, starke gelbe Momente.
Passt für Transformations-, Strategie- und Umsetzungsfolien, die Zuversicht und Tempo vermitteln sollen.

> **Hinweis zu den Werten:** Alle Farben außer `--ok` und die Schriftfamilie stammen aus dem ausgelieferten
> CSS von ey.com. 2024 hat EY angekündigt, die gelbe Identität um ein **Farbspektrum und Formmuster** zu
> erweitern; konkrete Werte dafür sind nicht öffentlich belegt *(unsicher)*. Das Profil bleibt deshalb beim
> gelb-grauen Kern.

## Farben

| Token | Wert | Verwendung |
|---|---|---|
| `--bg` | `#FFFFFF` | heller Grund |
| `--bg-2` | `#F6F6FA` | helle Bänder, Info-Kästen |
| `--bg-dark` | `#1A1A24` | dunkle Bühne, Hero, Case-Study-Band |
| `--text` | `#2E2E38` | EY Off-Black: Headlines, Fließtext (auf Dunkel `#FFFFFF`) |
| `--text-muted` | `#747480` | Sekundärtext, Lead-Nebentext |
| `--text-subtle` | `#93939F` | Labels, Metadaten |
| `--accent` | `#FFE600` | EY-Gelb: Lichtkante, Kennzahl-Fläche, CTA-Fläche, Eyebrow auf Dunkel |
| `--accent-ink` | `#2E2E38` | Text **auf** Gelb |
| `--highlight` | `#1A9AFA` | Info-Blau, höchstens für einen Datenpunkt |
| `--panel` | `#EAEAF2` | Chips, helle Karten |
| `--panel-dark` | `#2E2E38` | Karten auf `#1A1A24` |
| `--panel-line` | `#C4C4CD` | Trennlinien, Kartenrahmen |
| `--ok` | `#46D6A6` *(nicht EY)* | Status „konform“ |

## Typografie

- **Original:** EYInterstate (EY-Hausschrift auf Basis der Interstate, lizenziert, **nie einbinden**).
  Fallback auf der Website: Noto Sans; für Zitate Georgia.
- **Ersatz:** **Overpass** (wie Interstate aus der Highway-Gothic-Tradition, daher sehr nah am Charakter).
  Alternative: Barlow.
- **Headlines:** Overpass 700–800, Tracking `-.01em`, Zeilenhöhe 1,05, Satzschreibung. Website-Werte:
  H1 36 px / 700.
- **Lead/Fließtext:** Overpass 300–400 (Lead 1,4–1,55 cqw, Zeilenhöhe 1,4).
- **Eyebrows/Labels:** Overpass 600 oder Overpass Mono 500, VERSALIEN, Tracking `.08em`; auf Dunkel in Gelb,
  auf Hell in `--text-muted` mit kurzem gelbem Balken davor.
- **Zitate:** Georgia Italic (Systemschrift) als bewusster Kontrast.

## Atmosphäre

- **Flach und kontrastreich.** Kein Grain, keine weichen Glows, keine Glas-Karten.
- Tiefe durch **Flächenwechsel**: weiße Inhaltsfläche, dunkles `#1A1A24`-Band, gelbe Akzentfläche.
- Gelb wirkt wie **Licht**: eine schräg ansteigende Kante, ein Lichtstreifen, eine gelb hinterlegte Kennzahl.
- Linien in `#C4C4CD`, 1 px; auf Dunkel 1 px in `rgba(255,255,255,.16)`.
- Bildsprache der Website: Menschen und Architektur, oft mit gelber Kante. Auf Folien ersetzt durch Kennzahlen,
  Schrägen und klare Flächen.

## Signatur-Elemente

- **Schräge Lichtkante (Beam-Anmutung):** ein schmales gelbes Parallelogramm oder eine Linie, die nach rechts
  oben ansteigt. Nur als abstraktes Motiv in eigener Proportion, **nie** als Nachbau des Logo-Beams und nie
  zusammen mit den Buchstaben „EY“.
- **Gelb auf Dunkel:** gelbe Eyebrows, gelbe Kennzahlen, gelber Rahmenstrich auf `#1A1A24`.
- **Gelber Balken** (rechts oder links an einer Karte, 0,25–0,35 cqw) als Hervorhebung der wichtigsten Karte.
- **Kräftige Headline** in Off-Black, eckige Flächen, viel Kontrast.

## Auf Folien übertragen

- **Header:** msg-Absender mit dem offiziellen msg-Logo (siehe `regeln.md` §4), rechts eckige Pills mit
  Haarlinie `#C4C4CD`; ein Pill darf gelb gefüllt sein (Text `#2E2E38`). **Kein** EY-Logo, kein Beam-Nachbau.
- **Hero:** Eyebrow mit kurzem gelbem Balken, Headline Overpass 800 (4,0–4,8 cqw), Akzentteil gelb unterlegt
  (Hintergrund-Streifen hinter dem Wort, Text bleibt `#2E2E38`) oder auf Dunkel gelb gesetzt; Lead in `--text-muted`.
  Optional rechts eine schräge gelbe Lichtkante als Glyph.
- **Karten:** eckig, weiß mit Rahmen `#C4C4CD` oder `#EAEAF2`-Fläche; oben Label, große Kennzahl in Overpass 800,
  Titel 700, Text 400. Die Schlüsselkarte erhält eine gelbe Oberkante (0,3 cqw). Gleich groß über `repeat(3,1fr)`.
- **Footer:** 1 px Linie, Trust-Punkte als kleine Versalien-Labels in `--text-muted`, Schluss-Claim rechts
  in Overpass 700.
- **Dunkle Variante (Bühne):** Grund `#1A1A24`, Karten `#2E2E38`, Text `#FFFFFF`, Sekundärtext `#C4C4CD`,
  Gelb für Eyebrows, Kennzahlen und eine Lichtkante.

## Do / Don't

**Do**
- Gelb als Licht und Energie: Kanten, Balken, Flächen hinter Kennzahlen.
- Off-Black `#2E2E38` statt reinem Schwarz für Text.
- Kräftige Headlines, eckige Formen, klare Kontraste.

**Don't**
- Kein EY-Logo, kein Nachbau des Beams über Buchstaben, kein Claim „Shape the future with confidence“, keine Nachahmung offizieller EY-Dokumente.
- EYInterstate nicht einbinden; nur die Ersatzschrift.
- **Kein gelber Text auf Weiß** (zu wenig Kontrast); Gelb nur als Fläche/Linie auf Hell oder als Text auf Dunkel.
- Nicht mehr als zwei, drei gelbe Momente pro Folie; keine weiteren bunten Akzentfarben.
