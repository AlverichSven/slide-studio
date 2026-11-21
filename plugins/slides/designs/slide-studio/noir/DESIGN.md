---
version: 1.0
name: Slide Studio Noir
kategorie: slide-studio
description: Das Hausdesign von Slide Studio. Apple-nahes Schwarz mit Graphit- und Stahlflächen, Akzentwörter als metallischer Silberverlauf, Inter mit engem Tracking, ruhige Flächen ohne Körnung. Neutral, edel, für jedes Thema ohne Firmenbezug geeignet.
quelle: eigenes Design von Slide Studio (2026-11), Typografie inspiriert von apple.com (SF Pro → Inter)
colors:
  bg: "#0C0C0D"            # Apple-nahes Schwarz
  bg-2: "#121213"
  stage: "#070707"
  panel: "rgba(255,255,255,.045)"
  panel-line: "rgba(255,255,255,.10)"
  accent: "#48536C"        # Graphit-Stahl: Nummern-Kreise, Balken, Flächen
  steel: "#414550"         # zweite Flächenfarbe
  silver: "#C8CBD0"        # Akzent auf Dunkel (Text, Linien)
  silver-bright: "#DFE0E2" # Highlight, sparsam
  text: "#FFFFFF"
  text-muted: "#BEBFC3"
  text-subtle: "#8B8D91"
  ok: "#6DA000"
  grad-silber: "linear-gradient(100deg,#FFFFFF 0%,#C4C9D1 26%,#F2F3F5 48%,#8F96A1 74%,#DADDE2 100%)"
typography:
  display: { fontFamily: "Inter", original: "SF Pro Display (Apple-Anmutung)", fontWeight: 700, letterSpacing: -.022em }
  body:    { fontFamily: "Inter", fontWeight: 400-600 }
  label:   { fontFamily: "Inter", fontWeight: 600, textTransform: uppercase, letterSpacing: .12em }
  google-fonts: "https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap"
rounded: { card: 1.6cqw, panel: 2.6cqw, pill: 999px }
---

## Überblick

Ruhig und hochwertig wie eine Produktseite von Apple, aber ohne Markenbezug. Schwarze Bühne, Flächen in Graphit und kühlem Stahl,
ein einziger Effekt: **Akzentwörter in Überschriften als Silberverlauf**. Keine bunten Glows, keine Körnung, keine Logos. Absender
ist das Absender-Logo aus den Vorgaben des Nutzers; fehlt es, steht nichts oder der Firmenname als Text.

## Farben und Flächen

- Hintergrund `#0C0C0D` mit sehr weichem, fast neutralem Verlauf zur Mitte; Karten `rgba(255,255,255,.045)` mit Haarlinie `.10`.
- **Graphit-Stahl `#48536C`** für Nummern-Kreise, Fortschrittsbalken, Diagrammflächen. Zweite Fläche `#414550`.
- **Silber `#C8CBD0`** für Linien, Icons, Kennzahl-Einheiten; `#DFE0E2` als seltenes Highlight.
- Grün `#6DA000` nur für Status „ok“.

## Typografie

- Inter 700 für Headlines, Tracking −0,022 em, große Größen (Titel 4,4–5,6 cqw), kurze Zeilen.
- Fließtext Inter 400/500 in `--text-muted`; Labels Inter 600 in Versalien mit weitem Tracking.
- Akzentwort in der Headline: `<span class="accent">…</span>` mit `background: var(--grad-silber)` und `background-clip:text`.

## Formen

- Radien wie bei Apple großzügig (Karten 1,6 cqw, Panels 2,6 cqw, Pills rund).
- Deko höchstens eine ruhige Form (gestrichelter Ring mit Punkt), nie mehrere Glows.

## Do's & Don'ts

- Do: viel Schwarz, wenige starke Aussagen, Zahlen groß mit kleiner Einheit.
- Don't: Farbverläufe in Lila/Rot/Blau, Körnung, mehrere Akzentfarben, Logos fremder Marken.

Referenz-Umsetzung: `examples/showcase-noir.html` (öffentliche Fassung) bzw. die umgefärbten Beispiele der öffentlichen Fassung.
