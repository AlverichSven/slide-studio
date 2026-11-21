---
name: m3 management consulting (Corporate)
kategorie: msg
description: Corporate-Design der msg-Tochter m3 management consulting. Hell und dunkel gleichwertig, Petrol #68A2B9 als Signatur, Carnac als Hausschrift, ruhige, datengeführte Folien mit animierter Agenda-Leiste.
dateien:
  tokens: colors_and_type.css   # Carnac @font-face, Palette, Light/Dark-Tokens, Typo-Skala
  animationen: animations.css
  logos: NICHT enthalten (siehe Hinweis)
  schriften: fonts/ (Carnac, aufrecht: Light, Regular, Medium, Bold, ExtraBold, Black)
---


> **Öffentliche Fassung:** Logos, Key Visual und lizenzierte Schriften der msg sind hier nicht enthalten. Wie bei allen Marken-Designs gilt das Profil als Inspiration (Farben, Schriftcharakter, Raster). Verweise auf `logos.html` oder `assets/` gelten nur für die interne Fassung; der Absender kommt aus den Vorgaben des Nutzers (`regeln.md` §4).

> **Hinweis für Slide Studio:** Übernommen aus dem m3-Design-System. Die dort erwähnten Ordner
> `slides/`, `preview/`, `uploads/` sowie `SKILL.md` sind **nicht** Teil dieses Pakets. Gebaut wird mit den
> Vorlagen aus `templates/` und den Tokens aus `colors_and_type.css`.
> **Schrift:** Carnac ist eine lizenzierte Hausschrift. Damit die HTML-Datei eigenständig läuft, bindest du die benötigten
> Schnitte per `scripts/inline_assets.py` als Base64 ein (meist reichen Regular, Bold, Black). Ohne die Schriftdateien nimmst du als Ersatz
> *Outfit* (Google Fonts). **Logo:** Das offizielle m3-Logo ist in diesem Paket **nicht** enthalten (die Quelle enthielt nur Platzhalter). Logos werden nie nachgezeichnet oder als Text imitiert. Liefert der Nutzer das offizielle Logo (z. B. in `meine-designs/m3/assets/`), bindest du es per `inline_assets.py` ein. Andernfalls trägt die Folie nur den Absender als Text („m3 management consulting“) und du weist darauf hin.
> **Maße:** Die Typo-Skala in `colors_and_type.css` ist in `rem`/`vw` angelegt. Auf Folien rechnest du sie nach `references/design-uebersetzung.md` §2 in `cqw` um. Die Hinweise zu `slides/`, `SKILL.md`, PNG-Logos und JSX-Komponenten weiter unten betreffen das Original-Designsystem und gelten hier nicht.

# m3 Design System

A reusable design system for building **m3 management consulting** presentation slides in **HTML** (replacing the PowerPoint workflow). Everything here is geared toward producing on-brand, light- **and** dark-mode slides with the **Carnac** typeface, the m3 brand palette, an animated selectable agenda rail, and a small library of entrance-animation presets.

> Built with Claude. Point Claude at `SKILL.md` to generate new decks; copy the `slides/` files as your starting point.

---

## 1 · Company context

**m3 management consulting GmbH** — Robert-Bürkle-Straße 1, 85737 Ismaning/Munich · `www.m3maco.com` · `info@m3maco.com`

m3 is a consultancy focused on the **network industries** — primarily **energy/utilities** and **telecommunications** — in the DACH region (Germany, Austria, Switzerland). The m3 management consulting GmbH is a consultancy focused on the network industry (utilities and telecommunications) that combines classic management consulting with technological expertise. As part of the msg group, m3 operates in an international network of specialists and strategic partners.

Service fields (as the company states them): Strategy & Innovation; Organizational & Operational Excellence; Transformation & Sourcing; Business Technology & IT Architecture. Their positioning emphasizes holistic, partnership-based, **End2End** transformation work — from strategy through to realization.

**m3 LAB** is a subsidiary brand. m3 LAB organizes and operates a growing, Germany-wide innovation consortium of municipal utilities (Stadtwerke). The logo asset embedded in the reference deck is the **"m3|LAB"** lockup; the parent brand mark is plain **"m3"** (the petrol sphere + grey wordmark).

**Typical audiences:** Stadtwerke / EVU (municipal utility) leadership, telecom operators, energy-sector decision-makers. Decks are often technical-but-executive — they mix hard engineering content (e.g. the LTE450 reference talk) with strategic framing.

### Sources & provided materials
- `uploads/lte450_vortrag_m3.html` — a full reference HTML talk ("Von RSRP zur echten Netzqualität", LTE450) with a working light/dark theme, slide navigation, and the m3|LAB logo. **This is the primary structural reference.**
- `uploads/m3-light.css` — a corporate light-theme overlay that re-skins the talk toward the PowerPoint master (documents the PPT theme colors & type intent). The m3|LAB logo lives inside it as base64 (extracted into `assets/`).
- `uploads/colorpalet.png` — the **canonical brand palette** (six core colors). Source of truth for color.
- `uploads/Carnac-*.otf` — the **Carnac** typeface, full weight range (Thin → Black) + italics. Copied into `fonts/`.
- **Not delivered to the filesystem** (referenced in the brief but absent): `2025_Folienpool_Unternehmensdarstellung_Master.pptx`, `20200609_logo_m3_RGB_kurz 1.ai`, `…kurz 2.eps`. See **Caveats** at the bottom.

---

## 2 · Content fundamentals (voice & copy)

The reference deck and m3's public copy share a consistent voice. Follow it.

- **Language:** German, formal register. Address the audience with **"Sie"** (e.g. *"Was Sie brauchen, hängt davon ab…"*). m3's web copy uses gender-inclusive forms — **"KundInnen", "AnbieterInnen", "ProsumerInnen"** (capital-I internal). Mirror this in body copy.
- **Tone:** confident, precise, lightly provocative. Slide titles often state a **thesis or tension**, not a label: *"RSRP ist zu wenig."*, *"Warum eine Schraube Frequenzen erzeugt."*, *"Eine Information, drei Sichtweisen."*
- **Title rhythm:** short declarative fragments, frequently with a highlighted accent word/phrase (`.accent`) carrying the punch. Triads are common: *"Verstehen. Erfassen. Optimieren."*
- **Kickers / eyebrows:** every content slide opens with a small uppercase kicker that situates the slide — a section number + theme (*"02 — Das Signal verstehen"*, *"09 — Best Practices · Planung"*). This is the m3 equivalent of the PPT section label.
- **Casing:** Title case is NOT used; German sentence/noun capitalization rules apply. Kickers are UPPERCASE with wide tracking.
- **Numbers & units:** technical precision, monospace/tabular figures for data (*−78 dBm*, *204 ms*). Negative sign as a real minus where possible.
- **Emoji:** **none** in deck content. (m3's social posts use the occasional emoji; slides do not.) Don't introduce them.
- **Vibe:** "we explain the hard thing clearly." Expert, calm, no hype, no exclamation-point marketing. Lead with the insight, support with data.

---

## 3 · Visual foundations

### Color
Canonical palette (`colorpalet.png`), constant across themes — see `colors_and_type.css` `--m3-*` tokens:

| Token | Hex | Role |
|---|---|---|
| `--m3-petrol` | `#68A2B9` | **Signature** — matches the logo sphere. Primary accent. |
| `--m3-blue-dark` | `#356191` | Deep brand blue, cover gradient (apply to titles manually if wanted). |
| `--m3-blue-mid` | `#5B8CC3` | Secondary blue, charts. |
| `--m3-yellow` | `#FFB81C` | Signal/positive-highlight, sparingly. |
| `--m3-green` | `#54A61C` | Signal "good"/success. |
| `--m3-magenta` | `#C23685` | Signal "alert"/contrast, very sparing. |

Plus a **cool neutral grey ramp** (`--m3-grey-050 … 900`), anthracite body text (`#2B2B2B`), white, and black. **Rule of thumb:** one slide leans on petrol + neutrals; bring in a second brand color only to carry meaning (good/bad/highlight). Never more than ~2 brand colors competing on one slide.

**Themes.** Both modes are first-class. Toggle `data-theme="light"|"dark"` on `<html>`.
- *Light:* white background, anthracite text, **black (neutral) titles**, petrol `#68A2B9` accent.
- *Dark:* deep blue-slate background (`#0E151D`), off-white text, **white (neutral) titles**, petrol `#68A2B9` accent. Other brand colors lift slightly for contrast.

> **Headings/titles default to the neutral text color** (≈black in light, ≈white in dark). Color is never applied to a whole title automatically — highlight a word manually with `.accent` (petrol) or another brand color.

### Type
**Carnac** everywhere (geometric humanist grotesque, full weight range). See `colors_and_type.css`.
- Display / cover: **900 Black**, tight tracking (`-0.02em`).
- H1: 800 ExtraBold · H2 (slide titles): 700 Bold, neutral (black/white) · H3: 500 Medium.
- Body: 400 Regular, line-height 1.5. Lead paragraphs: 300 Light, larger.
- Kicker: 700 Bold, **UPPERCASE**, `letter-spacing: 0.18em`.
- Data/specs: a mono stack with `tabular-nums` (Carnac itself is used for most text; mono only for dense data columns).

### Layout (mirrors the PowerPoint master)
Fixed slide chrome, content flows top-down:
1. **Logo top-right** (m3 / m3|LAB mark) — matches the m3 deck convention.
2. **Kicker / subtitle** top-left.
3. **Main title** (H2).
4. **Content** region.
5. **Copyright notice** bottom (e.g. `© m3 management consulting GmbH`).
6. Page number / progress, slide-title readout in the bottom corners.

Canvas is **16:9**, authored at 1280×720 (scales up cleanly to 1920×1080). Generous margins (~5vh / 6vw).

### Surfaces, borders, radius, shadow
- **Cards:** subtle. Light mode = white or `--bg-2` fill, 1px `--border` (`#D6DADD`), `--radius-md` (8px), soft shadow `--shadow-md`. No heavy drop-shadows, no glows.
- **Radii:** 4 / 8 / 14 px; pills for tags/legend chips.
- **Shadows:** corporate-soft, blue-tinted in light mode, deep-neutral in dark mode. Never neon.
- **KPI/list accent:** a thin (3px) colored left-border to code categories — an established m3 pattern (used deliberately, not decoratively).
- **Dividers:** hairline `--border`, full opacity (no gradient rules).

### Backgrounds
Predominantly **flat** — white (light) or deep slate (dark). A *very* faint two-point radial wash (petrol + dark-blue, ~3–5% alpha) is acceptable for depth. The **cover/section slide** uses a petrol→dark-blue diagonal gradient with white knockout type and the white logo. No photographic full-bleeds in the reference set; no textures, no patterns.

### Motion
Calm and purposeful (see `animations.css`):
- Easing: `--ease-out` `cubic-bezier(0.16,1,0.3,1)` for entrances; `--ease-inout` for moves.
- Durations: 180 / 340 / 620 ms.
- Entrances: **fade + small rise** (8–24px), gentle clip-reveals, staggered list items. **No bounces, no spins, no parallax.**
- The visible end-state is the base style; animations play *from* hidden and are gated on `[data-deck-active]` + `prefers-reduced-motion: no-preference` so print/PDF/reduced-motion show content.

### Interaction states
- Hover: slight darkening / petrol tint, 180ms; agenda items reveal & shift.
- Press: minimal scale (0.98) or a touch darker — no big squish.
- Focus: petrol outline ring for keyboard users.

### Signature interaction — the animated agenda rail
A persistent, edge-docked **agenda** (section headings) collapsed at the left edge that **expands when the pointer approaches**, letting the viewer click any section to jump — the deliberate HTML upgrade over static PowerPoint agendas. Two refinements:
- **Dwell-to-reveal:** dwelling on the rail for **2 seconds** expands **every** section at once — each section's child slides animate in (staggered slide-up + fade), all individually clickable.
- **Fisheye magnification:** once **more than 5 rows** are visible, the list behaves like the macOS Dock — the row under the pointer grows, immediate neighbours shrink, the next ones shrink further (index-distance taper). Calm, readable, on-brand.

See `slides/DeckShell.jsx` (`AgendaRail`) and the agenda data shape (`{ num, label, slide, children }`) in `slides/index.html`.

---

## 4 · Iconography

m3's decks are **type- and data-led, not icon-heavy.** There is no proprietary icon font in the provided materials.
- **Approach:** prefer clean **line icons** at a consistent stroke. Use sparingly — to label a KPI row or a step, never as decoration.
- **Recommended set (substitution — flagged):** **Lucide** (`https://unpkg.com/lucide@latest`), a 1.5–2px-stroke open-source line set that matches m3's restrained, technical feel. Tint icons with `--accent` (petrol) or `--fg-2`. *This is a substitution: no icon set was supplied by m3 — confirm or replace.*
- **Emoji:** never in slide content.
- **Unicode:** small geometric marks (▪ ● → ·) are used as list bullets and inline separators in the reference deck — keep that, it's part of the look.
- **Logo:** the m3|LAB mark (`assets/m3-lab-logo-color.png` for light, `…-white.png` for dark/cover) is the one fixed brand graphic. Don't recolor or redraw it.

---

## 5 · Index — what's in this folder

| Path | What |
|---|---|
| `README.md` | This file — context, content & visual foundations, iconography, index. |
| `SKILL.md` | Agent-Skill entry point (Claude Code compatible). |
| `colors_and_type.css` | **Foundational tokens:** Carnac `@font-face`, brand palette, light+dark semantic tokens, type scale, spacing, radius, motion vars. |
| `animations.css` | Reusable entrance-animation **presets** (fade-rise, clip-reveal, stagger, etc.) for slide content. |
| `fonts/` | Carnac OTFs (Thin→Black, upright + italic). |
| `assets/` | `m3-lab-logo-color.png`, `m3-lab-logo-white.png` (extracted from the brand CSS). |
| `slides/` | Sample slide kit — `index.html` (full runnable deck w/ light/dark toggle + agenda rail) and per-type JSX components (Title, Agenda, Content, TwoCol, KPI, Quote, Section, Closing). **Start here when building a deck.** |
| `preview/` | Small spec cards rendered in the Design System tab (type, color, spacing, components). |

### How to build a new deck
1. Copy `slides/index.html` + the JSX components + `colors_and_type.css` + `animations.css` + `fonts/` + `assets/` into your deck folder.
2. Replace the slide `<section>`s with your content; keep the chrome (logo top-right, kicker/title top-left, content, copyright).
3. Fill the agenda rail's items to match your section kickers.
4. Toggle `data-theme` to author/check both modes.

---

## Caveats
- **Logo updated (2025 vector).** The active brand mark is now the official **m3 | LAB** 2025 vector logo, wired via the `--logo-color-url` / `--logo-white-url` tokens to `assets/m3-lab-logo-{color,white}.svg` (tightly cropped from the RGB master). High-res PNG fallbacks of the same name sit alongside; the untouched RGB masters are in `assets/source/`.
- **Missing source files.** The PowerPoint master (`…Unternehmensdarstellung_Master.pptx`) and the vector logos (`.ai` / `.eps`) did **not** arrive in the project filesystem. The system is therefore reconstructed from the reference HTML deck, the brand CSS, and the color palette PNG. The logo used is a **raster** PNG extracted from the brand CSS (440×97) — fine for screen, but **please re-upload the vector logo** for crisp scaling, and the PPTX so I can match exact master layouts/section dividers.
- **Logo = "m3|LAB".** The only logo embedded in the materials is the m3|LAB lockup. If decks should carry the **plain m3** mark instead, send that asset.
- **Icon set is a substitution** (Lucide) — confirm or supply m3's preferred icons.
