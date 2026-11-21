---
version: 2.0
name: nexinsure Premium Dark
kategorie: msg
standard: false
description: Das Standarddesign für Folien der msg nexinsure, ein dunkles Premium-Layout auf Basis des offiziellen msg-Insurance-Suite-CD. Tiefes Lila-Schwarz mit weichen Glows in msg-Rot, Lila und Blau, Open Sans, offizielles weißes msg-nexinsure-Logo oben rechts, Key Visual „Divided Circle“ und Viertelkreis-Formen.
quelle: msg_InsuranceSuite_brandbook_V6_01.pdf, msg_Imagery_Guidelines_V3.pdf, msg-insurance-suite.com (Stand 2026-10), Auszug in BRAND-EXTRACT.md
colors:
  bg: "#140C20"            # Lila-Schwarz, aus CD-Lila #412C65 abgedunkelt (Bühne für Premium Dark)
  bg-2: "#1E1330"
  stage: "#0B0712"
  panel: "rgba(255,255,255,.045)"
  panel-line: "rgba(255,255,255,.10)"
  msg-red: "#A01441"       # Primärfarbe, nur 100 %, nie als Tönung
  msg-grey: "#6F6F6F"      # Primärfarbe
  purple: "#412C65"        # meistgenutzte Gestaltungsfarbe
  blue: "#769CFF"          # Akzent / Call to Action
  yellow: "#FFBE0F"        # Akzent / Call to Action, sparsam
  grey-light: "#C7C7C7"    # Key Visual
  text: "#FFFFFF"
  text-muted: "#BDB6CB"
  text-subtle: "#8A8399"
  ok: "#6DA000"            # Grün aus dem Office-Theme
typography:
  display: { fontFamily: "Open Sans", original: "Meta Pro", fontWeight: 700-800, letterSpacing: -.015em }
  body:    { fontFamily: "Open Sans", original: "Meta Pro / Aptos (Office)", fontWeight: 400-600 }
  label:   { fontFamily: "Open Sans", fontWeight: 700, letterSpacing: .14em, transform: uppercase }
  google-fonts: "https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;500;600;700;800&display=swap"
rounded: { slide: 18px, card: 1.6cqw, panel: 2.6cqw, pill: 999px }
---


> **Öffentliche Fassung:** Logos, Key Visual und lizenzierte Schriften der msg sind hier nicht enthalten. Wie bei allen Marken-Designs gilt das Profil als Inspiration (Farben, Schriftcharakter, Raster). Verweise auf `logos.html` oder `assets/` gelten nur für die interne Fassung; der Absender kommt aus den Vorgaben des Nutzers (`regeln.md` §4).

## Überblick

**Standarddesign aller Folien**, solange der Nutzer nichts anderes sagt. Es setzt die Wirkung einer dunklen
Premium-Pitchfolie (Tiefe, Glows, Animation) **ausschließlich mit offiziellen CD-Werten** um.
Das Brandbook kennt kein dunkles Folienlayout. Die dunkle Bühne leitet sich deshalb aus dem CD-Lila ab, Navy und Gold kommen nicht vor.
Die Startvorlagen `templates/folie-16x9.html` und `templates/deck.html` setzen dieses Design fertig um.
Die Tokens stehen in `tokens.css`, die vollständigen Brandbook-Fakten mit Seitenangaben in `BRAND-EXTRACT.md`.

## Logos (verbindlich)

- **Ausschließlich die offiziellen Dateien** aus `logos.html` verwenden. Kopiere den Block zwischen
  `<!-- BEGIN:… -->` und `<!-- END:… -->` 1:1. Das Logo nie nachzeichnen, nie als Text setzen, nie umfärben, nie verzerren.
- **Dunkler Grund (Standard):** `LOGO-NEXINSURE-NEGATIV`, komplett weiß. Laut Brandbook gibt es **kein** weißes Logo mit rotem Punkt.
- **Heller Grund:** `LOGO-NEXINSURE-POSITIV` bzw. `LOGO-MSG-POSITIV` (Punkt #A01441, Schrift #6F6F6F).
- **Nur „msg“ ohne nexinsure** (z. B. gruppenweite Inhalte, Absender in fremden Designs): `LOGO-MSG-NEGATIV` / `-POSITIV`.
- **Platzierung:** Auf Inhaltsfolien **oben rechts**. Der Rand beträgt ca. 3,6 cqw, das Logo ist ca. 9 cqw breit (msg allein ca. 7 cqw).
  Auf Titel- und Kapitelfolien darf es oben links stehen.
- **Schreibweise im Text:** Firmen klein (`msg nexinsure ag`, `msg life ag`), Produkte mit Punkt (`msg.Insurance Suite`, `msg.Billing`).

## Farben

| Token | Wert | Verwendung |
|---|---|---|
| `--bg` / `--bg-2` | `#140C20` / `#1E1330` | Dunkle Bühne (abgedunkeltes CD-Lila) |
| `--accent` | `#A01441` | **msg-Rot**: Flächen, Punkte, Zahlen-Kreise, eigene Seite im Splitbalken. Nur 100 %, keine Tönung |
| `--purple` | `#412C65` | Meistgenutzte Gestaltungsfarbe: Panels, Viertelkreis-Formen, Verläufe |
| `--blue` | `#769CFF` | Akzent auf Dunkel: Headline-Akzent, Links, Linien, aktive Zustände |
| `--highlight` | `#FFBE0F` | Gelb für „das Besondere“, z. B. Asset, „Für [KUNDE]“-Pill. **Sparsam einsetzen.** |
| `--grey-light` | `#C7C7C7` | Key Visual, Haarlinien auf Hell |
| `--text` / `--text-muted` / `--text-subtle` | `#FFFFFF` / `#BDB6CB` / `#8A8399` | Text auf Dunkel |
| `--ok` | `#6DA000` | Status „grün / konform“ |

- **Signatur-Verlauf:** Lila → Rot (`linear-gradient(135deg,#412C65,#A01441)`). Erlaubt sind außerdem Rot ↔ Blau und Blau ↔ Lila.
- **Glows:** weiche radiale Verläufe in Rot (oben rechts), Lila (Mitte) und Blau (unten links), dezent dosiert.
  Das Brandbook warnt vor einem „zu bunten“ Gesamteindruck.
- **Text in msg-Rot nur groß und fett.** Auf dunklem Grund ist der Kontrast für Fließtext zu gering. Für Text-Akzente auf Dunkel nimmst du Blau oder Weiß.
- **Diagramme** (Diagramm-Modul, `references/diagramme.md`): wenige Farben. Grundfarbe Blau `#769CFF`, der eine hervorgehobene Wert
  in msg-Rot, Vergleichswerte in ruhigem Grau (`--text-subtle`); Gelb, Grün und weitere Farben nur als Akzent, nie als bunte Reihe.
  Die PowerPoint-Vorlage des Marketings (msg.Insurance Suite, Nov. 2026) nennt Petrol, Rot und Grautöne als Diagrammbasis.
- **Splitbalken eigene Seite/Kunde:** Die msg-Seite steht in `--accent` (oder im Verlauf Lila → Rot), die Kundenseite in der Kundenfarbe aus `designs/kunden/`.

## Typografie

- **Open Sans** ist der offizielle Web-Ersatz für die Hausschrift Meta Pro. In Office gilt Aptos.
- Headlines: Open Sans 700–800, Satzschreibung (kein Versal-Titel), Tracking `-.015em`. H1 ca. 3,6–4 cqw.
- Eyebrow/Labels: Open Sans 700, UPPERCASE, Tracking `.14em`, ca. 0,95 cqw, in `--text-muted` oder `--blue`.
- Fließtext: Open Sans 400, Lead ca. 1,4 cqw, Zeilenhöhe 1,45. Immer linksbündig.
- Eine Monospace-Schrift gehört nicht zum CD. Sie ist höchstens für Code und technische IDs erlaubt.

## Signatur-Elemente

- **Key Visual „Divided Circle“** (`KEYVISUAL-DIVIDED-CIRCLE` in `logos.html`): auf Titel- und Eröffnungsfolien groß,
  angeschnitten oder rechts im Hero. Nicht umfärben.
- **Viertelkreis-Form:** Rechteck mit **einer** großen runden Ecke (z. B. `border-top-right-radius:50%`), meist Lila oder Lila→Rot.
  Als Hintergrund-Panel, Bild-Maske oder Kapitel-Marker.
- **Große Panels** mit großem Radius (`--r-panel`, ca. 2,6 cqw).
- **„Two Dots“:** gefüllter Kreis über einem Kreis mit Kontur, als Marker für Aufzählungen und Schritte.
- **Icons:** Linien-Icons in einem Kreisrahmen, nur weiß (auf Dunkel) oder schwarz (auf Hell), nie farbig.
- **Bildwelt** („Patterns in Nature“, „Vivid Colours“): natürliche Strukturen, Doppelbelichtung Rot/Cyan.
  Keine Stock-Klischees, keine 3D/CGI-Optik. Bilder nur, wenn der Nutzer sie liefert.
- **Key Visual höchstens einmal je Folie**, nur auf Titel-, Kapitel- und Schlussfolien, nie über Text oder Gesichtern.
- Claim der Marke: „The future of insurance“ (nur wenn passend).

## Verhältnis zur PowerPoint-Vorlage des Marketings

Die PowerPoint-Vorlage „msg.Insurance Suite“ (Marketing, Nov. 2026) weicht in einigen Punkten vom Brandbook ab: andere Zusatzfarben
(Petrol `#139EAD`, Violett `#5866E3`, Gelb `#F5B510`), keine Viertelkreis-Form, nur die Wortmarke „msg“, Pflicht-Fußzeile mit ©.
**Für Slide Studio gilt das Brandbook (dieses Profil).** Übernommen sind nur die unstrittigen Regeln: Diagrammfarben, Wording,
Verbote und der Umgang mit dem Key Visual. Baut ein Nutzer ausdrücklich eine Folie „wie die PowerPoint-Vorlage“, nimmst du deren Werte.

## Wording (msg-Manual April 2025, laut PowerPoint-Vorlage des Marketings)

- „msg“ immer klein, auch am Satzanfang. Keine Kürzel wie „msl“ oder „msn“. „msg-Gruppe“ mit Bindestrich, nicht „Töchter“, sondern Gesellschaften.
- Neutral gendern ohne Sonderzeichen (Mitarbeitende, Teilnehmende). Extern „Sie“, intern „du“ (klein). Keine Emojis.
- Keine belasteten Begriffe: statt master/slave Haupt-/Nebensystem, statt blacklist/whitelist Sperr-/Freigabeliste.
- Zahlen und Einheiten mit Leerzeichen: „150 €“, „38 %“.

## Tiefe und Atmosphäre (Premium Dark)

- Radiale Glows: msg-Rot oben rechts (`rgba(160,20,65,.45)`), Lila Mitte (`rgba(65,44,101,.55)`), Blau unten links (`rgba(118,156,255,.12)`).
- Feines SVG-Grain (`opacity:.05`) und ein maskiertes Raster (`opacity:.3`).
- Karten als Glas-Panels: `--panel`, 1px `--panel-line`, `backdrop-filter:blur(6px)`, Radius `--r-card`.
- Entrance: `.rv` mit `.d1`…`.d7`. Bei `prefers-reduced-motion` und im Druck ist alles sofort sichtbar.

## Standard-Bausteine

- **Header:** links Eyebrow bzw. Status-Pills („Für [KUNDE]“ in Gelb, „BaFin-konform · Audit-fest“ mit grünem Punkt),
  **rechts das offizielle Logo**.
- **Hero:** große Headline, ein Teil als Verlauf von Weiß zu Blau (`.accent`), Lead, optional das Key Visual.
- **Pipeline:** nummerierte Kreise in msg-Rot, Verbindungsschiene mit Verlauf Lila → Rot → Blau (animierter Flow).
- **Karten:** Glas-Panels, Key-Label in Blau, große Zahlen in Weiß mit kleiner Einheit.
- **Footer:** Trust-Punkte (Two-Dots-Marker) links, fett gesetzter Schluss-Claim rechts. Die Pointe steht in Blau oder Gelb.

## Helle Variante (auf Nachfrage)

Weißer Grund, Headlines in msg-Rot `#A01441` (Brandbook-Hierarchie: Eyebrow grau fett, Headline rot fett), Fließtext `#333`.
Panels in Lila mit weißer Schrift, positives Logo oben rechts. Das entspricht dem Look von msg-insurance-suite.com.

## Do / Don't

- ✅ Offizielle Logos aus `logos.html`, Open Sans, Lila → Rot als Signatur, viel Luft.
- ✅ msg-Rot als kraftvolle Fläche, nicht als Textfarbe für kleinen Text.
- ❌ Kein Navy, kein Gold, kein #C1002B/#E2123F (gehören nicht zum CD).
- ❌ Kein selbstgebautes „msg“-Logo (Quadrat plus Text o. Ä.), kein weißes Logo mit rotem Punkt.
- ❌ Keine bunten Icons, keine Stock-Klischees, keine Tönungen von msg-Rot.
- ❌ Keine Akzentlinien unter Titeln, keine Zierstreifen, keine Schlagschatten an Inhalten (Tiefe nur über Flächen, Glows und Raster).
- ❌ Bilder: keine Montagen, kein Schwarzweiß, keine Glühbirnen-Motive, keine 3D/CGI-Optik. Lizenzen von Bildern immer klären.
- ❌ Text nie mittig gesetzt (außer große Kennzahlen und Zahlen in Kreisen); Fußnoten nur für echte Quellen.
