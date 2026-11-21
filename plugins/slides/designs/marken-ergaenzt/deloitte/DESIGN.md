---
name: Deloitte (inspiriert)
kategorie: marke
description: Prägnanter, nüchterner Beratungs-Look in Schwarz und Weiß mit Deloitte-Grün (#86BC25) als einzigem leuchtenden Signal, auf Weiß in dunklerem Grün (#26890D) für Lesbarkeit. Klare Open-Sans-Headlines in Bold, kühle Grautöne, eckige Formen und der grüne Punkt als typografisches Satzzeichen-Motiv.
quelle: deloitte.com/global/en.html (ausgeliefertes CSS „modern“, Theme-Klassen dcom-theme0–5, abgerufen 2026-10-29) · brandpalettes.com/deloitte-colors (Sekundärquelle, 2026-10-29)
colors:
  bg: "#FFFFFF"
  bg-dark: "#000000"        # schwarze Bühne (dcom-theme0: Grün auf Schwarz)
  text: "#000000"
  text-muted: "#53565A"     # Cool Gray 11
  text-subtle: "#75787B"    # Cool Gray 10
  accent: "#86BC25"         # Deloitte-Grün: Signal auf Schwarz, Punkt, Linie
  accent-ink: "#26890D"     # dunkleres Grün für Text/Buttons auf Weiß
  accent-deep: "#046A38"    # tiefes Grün, Flächen mit weißem Text
  highlight: "#0D8390"      # Teal (dcom-theme3), sekundär, sparsam
  highlight-2: "#007CB0"    # Blau (Links in dcom-theme2), sekundär, sparsam
  panel: "#E7E9E8"          # helle graue Fläche
  panel-dark: "#121212"     # Karten auf Schwarz – abgeleitet
  panel-line: "#D0D0CE"     # Cool Gray 2, Linien
  ok: "#43B02A"
typography:
  display: { fontFamily: "Open Sans (Web)", ersatz: "Open Sans", fontWeight: 700-800, letterSpacing: -.01em }
  body:    { fontFamily: "Open Sans, Aptos, Helvetica", ersatz: "Open Sans", fontWeight: 300-400 }
  mono:    { fontFamily: "– (nicht verwendet)", ersatz: "IBM Plex Mono (nur Labels)", fontWeight: 500 }
  serif:   { fontFamily: "STIX Two Text (Zitate, Web)", ersatz: "STIX Two Text" }
  google-fonts: "https://fonts.googleapis.com/css2?family=Open+Sans:ital,wght@0,300;0,400;0,600;0,700;0,800;1,400&family=STIX+Two+Text:ital,wght@0,400;0,600;1,400&family=IBM+Plex+Mono:wght@400;500&display=swap"
rounded: { card: 0, cta: 0, pill: 999px }
---

## Überblick

Klar, direkt und unverwechselbar über eine einzige Farbe: Schwarz und Weiß bilden die Bühne, das leuchtende
Deloitte-Grün setzt den Punkt. Headlines sind kräftig und sachlich in Open Sans, der Fließtext leicht, die
Grauwerte kühl. Auf Schwarz leuchtet das helle Grün, auf Weiß übernimmt ein dunkleres Grün die Lesbarkeit.
Passt für Entscheidungs-, Strategie- und Business-Case-Folien, die Klarheit und Umsetzungsstärke zeigen sollen.

> **Hinweis zu den Werten:** Farben und Schriften stammen aus dem ausgelieferten CSS von deloitte.com.
> Das Grün `#86BC25` ist dort belegt; Sekundärquellen nennen teils `#86BC24`. Die Print-/Office-Hausschrift
> ist nicht öffentlich belegt *(unsicher)*; das Profil folgt der Website (Open Sans). `--panel-dark` ist abgeleitet.

## Farben

| Token | Wert | Verwendung |
|---|---|---|
| `--bg` | `#FFFFFF` | heller Grund |
| `--bg-dark` | `#000000` | schwarze Bühne, Hero, Kennzahl-Band |
| `--text` | `#000000` | Headlines und Text auf Hell (auf Dunkel `#FFFFFF`) |
| `--text-muted` | `#53565A` | Sekundärtext (Cool Gray 11) |
| `--text-subtle` | `#75787B` | Labels, Metadaten (Cool Gray 10) |
| `--accent` | `#86BC25` | Deloitte-Grün: Punkt, Linie, Kennzahl und Eyebrow **auf Schwarz** |
| `--accent-ink` | `#26890D` | Grün für Text, Links und Buttons **auf Weiß** |
| `--accent-deep` | `#046A38` | tiefes Grün als Fläche mit weißem Text |
| `--highlight` | `#0D8390` | Teal, nur in Diagrammen oder als zweite Datenreihe |
| `--highlight-2` | `#007CB0` | Blau, nur in Diagrammen |
| `--panel` | `#E7E9E8` | helle graue Fläche, Info-Kästen |
| `--panel-dark` | `#121212` *(abgeleitet)* | Karten auf Schwarz |
| `--panel-line` | `#D0D0CE` | Linien, Kartenrahmen (Cool Gray 2) |
| `--ok` | `#43B02A` | Status „erfüllt“ |

## Typografie

- **Original Web:** Open Sans (Fallback Aptos, Helvetica), H1 in Bold 700; Zitate teils in STIX Two Text.
  Beides sind freie Google-Fonts und dürfen direkt genutzt werden. Die Logo-Schrift ist **nicht** Teil des Profils.
- **Headlines:** Open Sans 700–800, Tracking `-.01em`, Zeilenhöhe 1,08, Satzschreibung. Auf Folien 3,8–4,6 cqw.
- **Lead/Fließtext:** Open Sans 300–400 (Lead 1,4–1,5 cqw, Zeilenhöhe 1,45).
- **Eyebrows/Labels:** Open Sans 700, VERSALIEN, Tracking `.08em`, in `--accent-ink` (hell) bzw. `--accent` (dunkel).
- **Zitate:** STIX Two Text Italic, mit grüner Linie links.

## Atmosphäre

- **Flach und kontrastreich.** Kein Grain, kein Glas, keine Glows.
- Tiefe durch **Schwarz-Weiß-Wechsel**: schwarze Bühne für die Kernaussage, weiße Flächen für die Belege.
- Grün nur in kleinen, leuchtenden Dosen: ein Punkt, eine Linie, eine Kennzahl.
- Linien 1 px in `#D0D0CE`, auf Schwarz `rgba(255,255,255,.18)`; kräftige grüne Linie (0,25 cqw) als Akzent.
- Bildsprache der Website: Menschen und abstrakte Technik-Motive. Auf Folien ersetzt durch Kennzahlen,
  Diagramme und viel Schwarz-Weiß.

## Signatur-Elemente

- **Grüner Punkt als Satzzeichen:** die Headline endet mit einem Punkt in Deloitte-Grün. Nur hinter eigenen
  Aussagen, **nie** hinter dem Wort „Deloitte“ oder als Logo-Nachbau.
- **Grün auf Schwarz:** schwarze Fläche mit grüner Kennzahl oder grünem Eyebrow.
- **Grüner Akzentstrich** über der Schlüsselkarte oder vor dem Eyebrow.
- **Kräftige, sachliche Headline** und eckige Flächen.

## Auf Folien übertragen

- **Header:** msg-Absender mit dem offiziellen msg-Logo (siehe `regeln.md` §4), rechts schlichte Pills mit Haarlinie;
  ein Status-Pill mit grünem Punkt. **Kein** Deloitte-Logo oder -Schriftzug.
- **Hero:** Eyebrow in Versalien (grün), Headline Open Sans 800 (4,0–4,6 cqw), endet mit grünem Punkt;
  Lead in `--text-muted`. Auf Schwarz: weiße Headline, Akzentwort oder Kennzahl in `#86BC25`.
- **Karten:** eckig (Radius 0), weiß mit Rahmen `#D0D0CE` oder `#E7E9E8`-Fläche; oben grüner Akzentstrich nur
  bei der Schlüsselkarte, große Kennzahl in Open Sans 800, Titel 700, Text 400. Gleich groß über `repeat(3,1fr)`.
- **Footer:** Haarlinie oder schwarzes Band, Trust-Punkte als kleine Versalien-Labels, Schluss-Claim rechts in
  Open Sans 700 mit grünem Punkt.
- **Dunkle Variante (Bühne):** Grund `#000000`, Karten `#121212` mit Linie `rgba(255,255,255,.18)`, Text `#FFFFFF`,
  Sekundärtext `#D0D0CE`, Grün `#86BC25` für Punkt, Kennzahlen und Eyebrows.

## Do / Don't

**Do**
- Schwarz-Weiß als Basis, ein einziges leuchtendes Grün.
- Auf Weiß das dunklere Grün `#26890D` für Text verwenden, `#86BC25` nur als Fläche, Punkt oder Linie.
- Kräftige Headlines, klare Kontraste, eckige Formen.

**Don't**
- Kein Deloitte-Logo, kein Schriftzug mit grünem Punkt, keine Nachahmung offizieller Deloitte-Studien oder -Berichte.
- **Kein hellgrüner Text auf Weiß** (zu wenig Kontrast).
- Teal und Blau nicht als Akzentfarben neben Grün, nur in Diagrammen.
- Keine Verläufe, Glows oder Glas-Karten; nicht mehr als zwei, drei grüne Momente pro Folie.
