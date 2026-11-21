---
name: KPMG (inspiriert)
kategorie: marke
description: Digitaler, klarer Prüfungs- und Beratungs-Look in einer reinen Blauwelt (KPMG-Blau #00338D, Cobalt #1E49E2, Dark Blue #0C233C) mit Lila (#7213EA) und Pink als sparsamen Energie-Akzenten. Kompakte, fette Condensed-Headlines über neutraler Open Sans, rechteckige „Fenster“-Rahmen, runde Pill-Buttons, hell oder tiefblau.
quelle: kpmg.com/xx/en.html (ausgeliefertes CSS, Light-/Dark-Theme-Tokens, abgerufen 2026-10-29) · kpmg.com/content/dam/kpmgsites/ca/other/css/kpmg-colours.css (Farbpalette mit Namen, abgerufen 2026-10-29) · siegelgale.com/kpmg-evolving-an-iconic-brand-for-growth (Marken-Refresh, abgerufen 2026-10-29)
colors:
  bg: "#FFFFFF"
  bg-2: "#F5F6FA"           # helle Fläche (Light-Theme)
  bg-dark: "#0C233C"        # Dark Blue, dunkle Bänder/Bühne
  text: "#333333"           # Headlines + Fließtext (heading-color)
  text-muted: "#666666"     # gray-2
  text-subtle: "#989898"    # gray-3
  brand: "#00338D"          # KPMG-Blau (Markenfarbe, Flächen, Hover)
  accent: "#1E49E2"         # Cobalt (Buttons, Links, aktive Zustände)
  highlight: "#7213EA"      # Purple, sparsamer Akzent
  highlight-2: "#FD349C"    # Pink, nur ein Punkt/Datenpunkt
  light-blue: "#ACEAFF"     # Hover/Akzent auf Dunkel
  pacific: "#00B8F5"        # Pacific Blue, Daten
  panel: "#F5F6FA"
  panel-line: "#E5E5E5"     # gray-5
  ok: "#098E7E"             # green (Infografik-Palette)
typography:
  display: { fontFamily: "KPMG-Hausschrift (Condensed, lizenziert, unsicher) / Web: Open Sans Condensed Bold", ersatz: "Open Sans (wdth 75, 700–800)", fontWeight: 700-800, letterSpacing: 0 }
  body:    { fontFamily: "Open Sans", ersatz: "Open Sans", fontWeight: 400-600 }
  mono:    { fontFamily: "– (nicht verwendet)", ersatz: "Open Sans Condensed (wdth 75), VERSALIEN, tabular-nums" }
  google-fonts: "https://fonts.googleapis.com/css2?family=Open+Sans:ital,wdth,wght@0,75..100,300..800;1,75..100,300..800&display=swap"
rounded: { card: .85cqw, cta: 999px, pill: 999px }
---

## Überblick

Eine konsequente Blauwelt: vom tiefen Dark Blue über das klassische KPMG-Blau bis zum leuchtenden Cobalt,
ergänzt um Lila und Pink als digitale Energie. Headlines sind kompakt, fett und schmal (Condensed), der
Fließtext neutral in Open Sans. Der Marken-Refresh hat die Typografie „bolder“ gemacht und aus dem Logo ein
rechteckiges **Insights-Fenster** abgeleitet, das Informationen rahmt. Passt für Prüfungs-, Risiko-, Daten-
und Transformationsfolien, die Verlässlichkeit mit digitaler Frische verbinden sollen.

> **Hinweis zu den Werten:** Farben und Web-Schriften stammen aus dem ausgelieferten CSS von kpmg.com und der
> öffentlichen Farbtabelle von KPMG Kanada. Die Print-/Office-Hausschrift von KPMG ist nicht öffentlich belegt
> *(unsicher)*; auf der Website wird für Headlines Open Sans Condensed Bold eingesetzt.

## Farben

| Token | Wert | Verwendung |
|---|---|---|
| `--bg` | `#FFFFFF` | heller Grund |
| `--bg-2` | `#F5F6FA` | helle Bänder, Info-Kästen |
| `--bg-dark` | `#0C233C` | Dark Blue: dunkle Bühne, Hero, Footer-Band |
| `--text` | `#333333` | Headlines und Fließtext auf Hell (auf Dunkel `#FFFFFF`) |
| `--text-muted` | `#666666` | Sekundärtext |
| `--text-subtle` | `#989898` | Labels, Metadaten |
| `--brand` | `#00338D` | KPMG-Blau: große Flächen, Kennzahl-Kacheln, Akzentwort |
| `--accent` | `#1E49E2` | Cobalt: Buttons, Links, aktive Zustände, Regler |
| `--highlight` | `#7213EA` | Purple: ein Akzent pro Folie (Marker, Datenpunkt, Fensterrahmen) |
| `--highlight-2` | `#FD349C` | Pink: höchstens ein Punkt, nie neben Purple gleichwertig |
| `--light-blue` | `#ACEAFF` | Hover und Akzent auf Dunkel, Eyebrow auf `#0C233C` |
| `--pacific` | `#00B8F5` | Pacific Blue, Diagramme |
| `--panel-line` | `#E5E5E5` | Haarlinien, Kartenrahmen |
| `--ok` | `#098E7E` | Status „erfüllt“ |

**Diagramm-Reihe** (aus der Infografik-Palette): `#00338D` · `#1E49E2` · `#00B8F5` · `#76D2FF` · `#7213EA` · `#B497FF` · `#098E7E`.

## Typografie

- **Original Web:** Open Sans (Regular, SemiBold, Bold) und Open Sans Condensed Bold für H1 (40 px / 48 px).
  Die klassische KPMG-Hausschrift in Print/Office ist lizenziert und wird **nie eingebunden** *(Name unsicher)*.
- **Ersatz:** **Open Sans** als variable Google-Font, Headlines mit `font-stretch:75%` (Achse `wdth`) in 700–800,
  Fließtext normalbreit in 400, Labels in 600.
- **Headlines:** schmal, fett, Tracking `0`, Zeilenhöhe 1,05–1,1, Satzschreibung. Auf Folien 3,8–4,6 cqw.
- **Lead/Fließtext:** Open Sans 400 (Lead 1,4–1,5 cqw, Zeilenhöhe 1,45).
- **Eyebrows/Labels:** Open Sans Condensed 700, VERSALIEN, Tracking `.06em`, in Cobalt (hell) bzw. `#ACEAFF` (dunkel).
- Zahlen: `font-variant-numeric: tabular-nums lining-nums`.

## Atmosphäre

- **Digital und klar.** Kein Grain, keine Glas-Karten. Höchstens ein großer, weicher Blauverlauf auf dem
  dunklen Grund (`#0C233C → #00338D`), keine bunten Glows.
- Tiefe durch **Blaustufen**: Dark Blue als Bühne, KPMG-Blau als Fläche, Cobalt als aktives Element.
- Rechteckige Rahmen (Insights-Fenster) fassen Kennzahlen oder Bildausschnitte ein.
- Linien 1 px in `#E5E5E5`, auf Dunkel `rgba(255,255,255,.18)`.
- Bildsprache der Website: Menschen in Arbeitssituationen, oft in einem Fenster-Rahmen. Auf Folien ersetzt
  durch gerahmte Kennzahlen und Diagramme.

## Signatur-Elemente

- **Insights-Fenster:** ein rechteckiger Rahmen (2–3 px, Cobalt oder Purple), der eine Kennzahl, ein Zitat oder
  einen Diagrammausschnitt einfasst und leicht über eine Kartenkante hinausragen darf. Immer **ein** Rahmen,
  nie ein Nachbau der vier Logo-Rechtecke.
- **Fette Condensed-Headline** mit einem Akzentwort in Cobalt.
- **Blaustufen-Kacheln:** Kennzahl-Kacheln in `#0C233C`, `#00338D`, `#1E49E2` nebeneinander.
- **Runde Pill-Buttons und -Chips** in Cobalt, im Kontrast zu den eckigen Rahmen.

## Auf Folien übertragen

- **Header:** msg-Absender mit dem offiziellen msg-Logo (siehe `regeln.md` §4), rechts Pills (`999px`) mit
  Cobalt-Rahmen bzw. Cobalt-Füllung und weißem Text. **Kein** KPMG-Logo, keine vier Rechtecke.
- **Hero:** Eyebrow in Condensed-Versalien (Cobalt), Headline Open Sans Condensed 800 (4,0–4,6 cqw), ein Akzentwort
  in Cobalt bzw. auf Dunkel in `#ACEAFF`; Lead in `--text-muted`. Optional rechts ein Insights-Fenster mit der Kernzahl.
- **Karten:** weiß mit Rahmen `#E5E5E5` oder `#F5F6FA`-Fläche, Radius ca. 0,85 cqw; oben Label, große Kennzahl in
  Condensed 800 und KPMG-Blau, Titel 700, Text 400. Gleich groß über `repeat(3,1fr)`. Die Schlüsselkarte erhält
  den Fensterrahmen in Purple.
- **Footer:** Band in `#0C233C` oder Haarlinie, Trust-Punkte als Pills, Schluss-Claim rechts in Condensed 700.
- **Dunkle Variante (Bühne):** Grund `#0C233C` (optional Verlauf zu `#00338D`), Karten `rgba(255,255,255,.06)` mit
  Linie `rgba(255,255,255,.18)`, Text `#FFFFFF`, Akzente `#ACEAFF` und Cobalt, ein Purple-Moment.

## Do / Don't

**Do**
- Blau in Stufen als Basis, Cobalt für alles Aktive.
- Fette, schmale Headlines; neutraler Fließtext.
- Ein Insights-Fenster pro Folie als Blickfang.
- Purple oder Pink höchstens einmal pro Folie.

**Don't**
- Kein KPMG-Logo, keine vier Logo-Rechtecke, keine Nachahmung offizieller KPMG-Berichte oder -Testate.
- Keine lizenzierte KPMG-Hausschrift einbinden.
- Purple und Pink nicht gleichberechtigt neben Cobalt; keine Regenbogen-Flächen.
- Keine Glas-Effekte, kein Grain, keine weichen bunten Glows.
