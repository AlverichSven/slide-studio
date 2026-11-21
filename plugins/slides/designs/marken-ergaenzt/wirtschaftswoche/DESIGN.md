---
name: WirtschaftsWoche (inspiriert)
kategorie: editorial
description: Editorialer Wirtschaftsmagazin-Look auf weißem Papiergrund mit schwarzem Text und WiWo-Rot (#E30613) als einziger Signalfarbe. Kicker in Versalien über der Headline, Serif für Display-Akzente und Lead, sachliche Grotesk für Headlines und Labels, Spaltenraster mit Haarlinien und kräftigen schwarzen Linien.
quelle: wiwo.de (Theme-Tokens „wiwo-light“ im ausgelieferten CSS, abgerufen 2026-10-29)
colors:
  bg: "#FFFFFF"
  bg-2: "#F5F5F5"           # neutral-100, Flächen/Kästen
  text: "#000000"           # neutral-1000
  text-muted: "#555555"     # neutral-600
  text-subtle: "#767676"    # neutral-500
  accent: "#E30613"         # WiWo-Rot (brand-primary, Signet, WiWo-Plus)
  accent-dark: "#BD000D"    # Hover / gedrückt
  highlight: "#F28F95"      # brand-light, sehr sparsam
  panel: "#FDF0F1"          # surface-accent-red, für Zitat- oder Info-Kästen
  panel-line: "#EAEAEA"     # border-neutral-light (Haarlinie)
  rule-heavy: "#000000"     # border-neutral-heavy (kräftige Linie)
typography:
  display: { fontFamily: "Oceanic (Accent-Display, Serif)", ersatz: "Newsreader", fontWeight: 500, letterSpacing: 0 }
  headline: { fontFamily: "Reader Pro (Grotesk)", ersatz: "Schibsted Grotesk", fontWeight: 700 }
  body:    { fontFamily: "Blanco (Serif, Lead/Teaser)", ersatz: "Source Serif 4", fontWeight: 400 }
  mono:    { fontFamily: "– (nicht verwendet; Kicker in Reader Pro)", ersatz: "Schibsted Grotesk, tabular-nums" }
  google-fonts: "https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400;1,6..72,500&family=Schibsted+Grotesk:wght@400;500;600;700;800&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap"
rounded: { card: 0, pill: 0 }
---

## Überblick

Der Look eines deutschen Wirtschaftsmagazins: weißes Papier, schwarzer Text, ein kräftiges Rot als
Marke. Die Seite wirkt sachlich, dicht und vertrauenswürdig. Ordnung entsteht durch Spaltenraster,
Haarlinien und Kicker, nicht durch Flächen oder Effekte. Referenz-Umsetzung: `examples/showcase-wirtschaftswoche.html`. Passt für Argumentationsfolien, Marktanalysen
und Entscheidungsvorlagen, die wie ein gut recherchierter Artikel wirken sollen.

## Farben

| Token | Wert | Verwendung |
|---|---|---|
| `--bg` | `#FFFFFF` | Papiergrund |
| `--bg-2` | `#F5F5F5` | Info-Kästen, Marginalspalte |
| `--text` | `#000000` | Headlines, Fließtext |
| `--text-muted` | `#555555` | Lead-Nebentext, Bildunterschriften |
| `--text-subtle` | `#767676` | Metadaten (Autor, Datum, Rubrik) |
| `--accent` | `#E30613` | WiWo-Rot: Kicker, Signet-Quadrat, Plus-Badge, Zahlen-Akzent |
| `--accent-dark` | `#BD000D` | dunklere Stufe, z. B. Text-Akzent auf Weiß |
| `--panel` | `#FDF0F1` | zarter roter Kasten (Zitat, Fazit) |
| `--panel-line` | `#EAEAEA` | Haarlinien zwischen Spalten und Teasern |
| `--rule-heavy` | `#000000` | kräftige Linie über Rubriken und Spalten |

## Typografie

Die Website nutzt drei Hausschriften (alle lizenziert, nie einbinden):
- **Reader Pro** (Grotesk): Headlines der Teaser, Kicker, Labels, UI.
- **Blanco** (Serif): Lead- und Teasertext, Fließtext im Artikel.
- **Oceanic** (Serif, Accent): große Display-Headlines (48–80 px, Gewicht 500).

Ersatz auf Folien:
- **Display/Hero:** **Newsreader** 500, Tracking 0 bis −0,01em, Zeilenhöhe 1,05. Akzentteil in *Italic*.
- **Headlines in Karten:** **Schibsted Grotesk** 700, kompakt.
- **Lead/Fließtext:** **Source Serif 4** 400 (Lead 1,4–1,6 cqw, Zeilenhöhe 1,45).
- **Kicker:** Schibsted Grotesk 600–700, VERSALIEN, Tracking ca. `.08em` (Original: 12 px, 1 px Tracking), in Rot.
- Zahlen: `font-variant-numeric: tabular-nums lining-nums`.

## Atmosphäre

- **Flach wie Papier.** Kein Grain, kein Glow, keine Schatten, keine runden Ecken.
- Struktur durch **Spaltenraster** mit senkrechten Haarlinien und **kräftige schwarze Linien** (2–3 px) über Rubriken.
- Rot nur in kleinen Dosen: Kicker, Signet-Quadrat, eine Initial-Zahl.
- Optional ein zarter Papierton (`#FBFAF7`) als Bühne, die Folie selbst bleibt weiß.

## Signatur-Elemente

- **Kicker (Dachzeile)** in roten Versalien direkt über der Headline.
- **Masthead-Leiste**: Rubrik links, Ausgabe/Datum rechts, darunter eine kräftige schwarze Linie.
- **Große Initial-Zahlen** („01“, „02“, „03“) in Serif über jeder Spalte.
- **Spaltenraster mit Haarlinien** statt Karten mit Rahmen.
- **Pull-Quote** in Serif-Italic mit roter Linie.
- **Rotes Quadrat** als Signet-Andeutung (kein Logo, kein Schriftzug der Marke).

## Auf Folien übertragen

- **Header:** Masthead-Leiste: links „msg · Slide Studio“ mit kleinem rotem Quadrat, Mitte/rechts Rubrik und Datum in Versalien, darunter 2–3 px schwarze Linie.
- **Hero:** roter Kicker, Display-Headline in Newsreader 500 (3,8–4,4 cqw), Akzentteil kursiv; Lead in Source Serif 4, daneben optional eine Pull-Quote oder Marginalie.
- **Karten:** als **Spalten** umsetzen: oben kräftige Linie, Initial-Zahl, Kicker, Grotesk-Titel, Serif-Text; senkrechte Haarlinien trennen die Spalten. Gleich breit über `repeat(3,1fr)`.
- **Footer:** Haarlinie, Trust-Punkte als Metadaten-Zeile (grau, Versalien klein), Schluss-Claim als Serif-Italic.

## Do / Don't

**Do**
- Viel Text-Ordnung: Kicker, Headline, Lead, Spalten.
- Schwarz-Weiß als Basis, Rot als einziges Signal.
- Exakte Linien: Haarlinie (1 px `#EAEAEA` oder 15 % Schwarz) und kräftige Linie (2–3 px Schwarz).

**Don't**
- Keine runden Ecken, keine Schatten, keine Verläufe, keine Glas-Karten.
- Kein WiWo-Logo, kein Schriftzug „WirtschaftsWoche“ als Masthead, keine Nachahmung einer echten Ausgabe.
- Kein Orange (das ist das Handelsblatt-Theme im selben Designsystem).
- Rot nicht für Fließtext oder große Flächen.
