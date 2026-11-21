---
name: Accenture (inspiriert)
kategorie: marke
description: Selbstbewusster Tech-Beratungs-Look auf Schwarz (#000000) oder Weiß mit Core Purple (#A100FF) als Signal und tiefen Violett-Stufen für Flächen. Große Grotesk-Headlines mit engem Tracking, leichte Serif für Leads, eckige Formen und ein nach vorn weisendes Richtungsmotiv.
quelle: accenture.com/us-en (ausgeliefertes CSS clientlib-rad, Häufigkeiten der Farbwerte, @font-face Graphik und GT Sectra Fine, abgerufen 2026-10-29)
colors:
  bg: "#000000"             # dunkler Grund (häufig im CSS)
  bg-2: "#101010"
  bg-light: "#FFFFFF"       # helle Variante
  bg-light-2: "#F1F1EF"     # warmes Hellgrau
  text: "#FFFFFF"           # auf Dunkel
  text-dark: "#000000"      # auf Hell
  text-muted: "#A2A2A0"     # auf Dunkel
  text-muted-light: "#616160" # auf Hell
  accent: "#A100FF"         # Core Purple (häufigster Farbwert im CSS)
  accent-2: "#7500C0"       # Violett mittel
  accent-deep: "#460073"    # Violett tief, Flächen
  accent-deepest: "#39005E"
  highlight: "#BE82FF"      # helles Violett, Akzente auf Dunkel
  highlight-soft: "#E6DCFF" # zarte Fläche auf Hell
  panel: "#202020"          # Karten auf Dunkel
  panel-2: "#2B2B2B"
  panel-line: "#E3E3DF"     # Linien auf Hell; auf Dunkel rgba(255,255,255,.14)
  signal-pink: "#FF50A0"    # Nebenakzente im CSS, nur in Charts, sehr sparsam
  signal-blue: "#0041F0"
typography:
  display: { fontFamily: "Graphik (Commercial Type, lizenziert)", ersatz: "Hanken Grotesk", fontWeight: 500-600, letterSpacing: -0.03em }
  body:    { fontFamily: "Graphik", ersatz: "Hanken Grotesk", fontWeight: 400-500, letterSpacing: -0.005em }
  serif:   { fontFamily: "GT Sectra Fine Book (Leads, Untertitel, Gewicht 300)", ersatz: "Newsreader", fontWeight: 300 }
  mono:    { fontFamily: "– (nicht verwendet)", ersatz: "Hanken Grotesk, tabular-nums" }
  google-fonts: "https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;1,6..72,300&display=swap"
rounded: { card: 0, pill: 0 }
---

## Überblick

Tech-Beratung mit Haltung: tiefes Schwarz oder klares Weiß, ein leuchtendes Violett als Energie und
große, eng gesetzte Headlines, die nach vorn drängen. Leichte Serif-Untertitel bringen Eleganz in den
sonst kantigen Auftritt. Passt für KI-, Cloud- und Transformations-Pitches, Zukunftsbilder und
Bühnenfolien, die modern und entschieden wirken sollen.
Inspiration, keine Kopie: keine Logos, kein „>“-Signet, keine lizenzierten Schriften.

> **Hinweis zu den Werten:** Alle Farben und Schriftrollen stammen aus dem ausgelieferten CSS von
> accenture.com (Oktober 2026); `#A100FF` ist dort der mit Abstand häufigste Farbwert. Die Zuordnung zu
> Rollen (Flächen, Text, Akzent) ist aus der Verwendung abgeleitet.

## Farben

| Token | Wert | Verwendung |
|---|---|---|
| `--bg` | `#000000` | dunkler Grund (Standard für Pitch und Bühne) |
| `--bg-2` | `#101010` | zweite dunkle Ebene |
| `--bg-light` | `#FFFFFF` | helle Variante (Arbeitsunterlage) |
| `--bg-light-2` | `#F1F1EF` | warmes Hellgrau für Bänder |
| `--text` | `#FFFFFF` | Text auf Dunkel |
| `--text-dark` | `#000000` | Text auf Hell |
| `--text-muted` | `#A2A2A0` | Sekundärtext auf Dunkel |
| `--text-muted-light` | `#616160` | Sekundärtext auf Hell |
| `--accent` | `#A100FF` | Core Purple: Kernzahl, Linie, Kernreihe, aktive Markierung |
| `--accent-2` | `#7500C0` | zweite Violett-Stufe (Charts, Verlaufsende) |
| `--accent-deep` | `#460073` | tiefe Violett-Fläche (Kapitel, Fazit-Kachel) |
| `--accent-deepest` | `#39005E` | dunkelste Stufe |
| `--highlight` | `#BE82FF` | helles Violett auf Dunkel |
| `--highlight-soft` | `#E6DCFF` | zarte Fläche auf Hell |
| `--panel` | `#202020` | Karten auf Dunkel |
| `--panel-2` | `#2B2B2B` | Karten-Hover, Tabellenzeilen |
| `--panel-line` | `#E3E3DF` | Linien auf Hell |
| `--signal-pink` / `--signal-blue` | `#FF50A0` / `#0041F0` | Nebenakzente, nur in Charts mit mehreren Reihen |

## Typografie

- **Original:** Graphik (400/500/600) für Headlines und Text, GT Sectra Fine Book (300) für Untertitel und Leads. Beide lizenziert, nie einbinden.
- **Ersatz Headlines:** **Hanken Grotesk** 500–600, Tracking `-0.03em`, Zeilenhöhe 1,05–1,1. Groß und kompakt.
- **Ersatz Text:** **Hanken Grotesk** 400, Tracking `-0.005em`.
- **Ersatz Leads:** **Newsreader** 300, 1,4–1,7 cqw, Zeilenhöhe 1,25 (wie die Sectra-Subheader im Original).
- **Action Title:** 2,6–3,2 cqw, Hanken Grotesk 500, ein Schlüsselwort in `--accent`.
- **Labels:** Hanken Grotesk 500, 0,85 cqw, Tracking `.02em`, Satzschreibung oder VERSALIEN.

## Atmosphäre

- **Kontrastreich und eckig.** Radien 0, harte Kanten, klare Flächen in Schwarz, Weiß und Violett.
- Tiefe durch Flächenwechsel (Schwarz, `#202020`, tiefes Violett) und gelegentlich einen linearen Verlauf `#A100FF → #460073` auf einer einzigen Fläche.
- Kein Grain, keine weichen Glows, keine Glas-Karten.
- Richtungs-Gefühl: Elemente öffnen sich nach rechts (Pfeile, Treppen, nach vorn versetzte Blöcke).

## Signatur-Elemente

- **Core Purple als einzige Signalfarbe** auf Schwarz oder Weiß.
- **Riesige, eng getrackte Headline**, darunter ein leichter Serif-Lead.
- **Vorwärts-Motiv:** ein schlichter Chevron „›“ oder Pfeil als Aufzählungs- und CTA-Zeichen in Violett, klein und funktional, **nie** als großes, freistehendes „>“-Signet (das ist Teil der geschützten Marke).
- **Violette Kennzahl** mit kurzer Beschreibung.
- **Kantige Farbkacheln** in Violett-Stufen.

## Auf Folien übertragen

- **Header:** links Rubrik/Tracker in kleinen Versalien (`--text-muted`), rechts das offizielle msg-Logo (negativ auf Schwarz) klein; darunter der Action Title. **Kein** Accenture-Schriftzug, kein „>“ als Logo-Ersatz.
- **Hero:** Headline 4,2–5,2 cqw in Hanken Grotesk 600, Tracking `-0.03em`, Schlüsselwort in `#A100FF`; Lead in Newsreader 300 darunter; rechts optional eine große violette Kennzahl.
- **Karten:** 3 gleich große, eckige Kacheln (`repeat(3,1fr)`, `height:100%`) in `#202020` mit 3px-Violett-Linie oben, oder eine Kachel in `#460073` für das Fazit; Titel 500, Text 400 in `--text-muted`; Aufzählungen mit kleinem violettem „›“.
- **Charts:** Balken in `#616160`, Kernreihe `#A100FF`, zweite Reihe `#BE82FF`; Werte direkt, keine Gitterlinien; Exhibit-Label „Abbildung 1“ über dem Chart, Quelle darunter.
- **Footer:** feine Linie (`rgba(255,255,255,.14)`), links Quelle und Fußnoten (0,8 cqw, `#A2A2A0`), rechts Schluss-Claim in Hanken Grotesk 500 mit violettem Pfeil oder „msg | Seitenzahl“.
- **Helle Variante:** Grund `#FFFFFF`/`#F1F1EF`, Text Schwarz, Karten mit Linie `#E3E3DF`, Akzent bleibt `#A100FF`, Flächen in `#E6DCFF`.

## Do / Don't

**Do**
- Schwarz oder Weiß als Basis, Core Purple als Energie, Violett-Stufen für Flächen.
- Große, enge Headlines; leichte Serif für Leads.
- Eckige Formen, klare Kanten, Vorwärts-Richtung.
- Satz-Titel mit Aussage, Quelle unter jedem Chart.

**Don't**
- Kein Accenture-Logo, kein Schriftzug, **kein großes freistehendes „>“-Zeichen** im Stil des Signets, keine Nachahmung echter Accenture-Unterlagen.
- Keine Graphik- oder GT-Sectra-Schriftdateien.
- Keine runden Ecken, keine weichen Glows, keine Glas-Effekte.
- Pink, Orange und Blau nicht als Gestaltungsfarben, nur als Nebenreihen in Charts.
