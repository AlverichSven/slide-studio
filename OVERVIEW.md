# Slide Studio – Overview

> **Private project by Sven Friederichs. Not an official msg product.**
> Slide Studio is my personal tool for building slides. It is **not** developed, maintained or supported by msg.
> I maintain it on my own and at my own pace; there is no warranty and no entitlement to support.
> If you find it useful, feel free to use it. Feedback and ideas are welcome via [GitHub Issues](https://github.com/AlverichSven/slide-studio/issues).

*Deutsche Fassung: [UEBERBLICK.md](UEBERBLICK.md)*

**In one sentence:** You provide your material and say what you need. Claude Code turns it into a self-contained,
animated HTML presentation in your default design or any other design. Afterwards, you can edit the texts yourself in the browser.

---

## How it works

1. **Provide your material**: PowerPoint, PDF, Excel, notes, images. Copy it into **Documents › Slide Studio › input**,
   drag it into the input field, or simply leave it where it is (see "Storage").
2. **Claude**: Open Claude Code and say in plain sentences what you need.
3. **Result**: The finished slides open in your browser automatically.

During setup (`/slides:einrichten`, runs automatically on first start), Claude creates the folder **Documents › Slide Studio**
and asks for your default design, storage, language and edit mode. The folder contains `QUICKSTART.html` as a cheat sheet
(German: `SO-GEHTS.html`).

Slide Studio talks to you in your language and builds slides in it. The command names stay German (see below), but you rarely
need them: plain English sentences work just as well.

### Storage: two options

| Setting | Where the slides go |
|---|---|
| **In the Slide Studio folder** (default) | Material into `input/`, results from `output/`. Everything in one place. |
| **Next to the original file** | Your files stay where they are. `Angebot.pptx` becomes `Angebot__slides__<date>.html` right next to it. |

Switch any time with one sentence: "From now on, put the slides next to the original file." or "… back in the Slide Studio folder."
To change any setting (default design, storage, language, edit mode), say "Change my Slide Studio settings".

## What it can do

| Capability | What it means |
|---|---|
| **Build from any input** | Notes, PDFs, Word, emails, screenshots → single 16:9 slide, deck or one-pager. One key message per slide, 2–3 supporting blocks. |
| **PowerPoint → HTML** | The PPTX is read completely (texts, tables, chart data, notes, theme) and **rebuilt**, not traced. Titles become statements, charts are redrawn. |
| **Your default design** | If you don't ask for a design, your own default applies. During setup you either give your company website (Claude derives colors, fonts, style and logo from it) or pick a design from the library. |
| **Around 90 designs + your own** | Around 85 brands as inspiration (Apple, Porsche, SAP …), the msg design (nexinsure Premium Dark, m3) and mixes ("Porsche × Apple"). "Show me all designs" lists them. |
| **Add your own designs** | Put existing HTML files, PowerPoints, style guides and screenshots into `meine-designs/_eingang/` (inbox), then say "Analyze my designs". From then on they work like all the others. |
| **Edit without coding** | The **✎ Bearbeiten** (Edit) menu on the right (key E): change texts and font sizes per slide, and values such as the customer name across all slides. Save with **HTML speichern** (Save HTML), then run `/slides:final`. A **change log** records who changed which text when (`final` removes it). For bigger changes to finished slides, Claude uses `/slides:bearbeiten`. |
| **Workshop mode** | For sessions where people work things out and decide together. The **Workshop** panel on the right (key W): capture notes, decisions, to-dos with owner and due date, and open questions live per agenda item; record decisions with options and rationale (open ones are counted); every entry carries a name and change log; sessions with start and end, a schedule with a "now" marker, guiding-question fields on the slides. The "Captured" slides fill themselves, **HTML speichern** (Save HTML) saves everything, and `/slides:protokoll` then builds the minutes. Claude suggests this mode on its own when your request sounds like a workshop. |
| **Present like Keynote** | Key **P** opens the presenter view (current and next slide, notes, clock), **L** laser, **S** spotlight, **Z** draw, **B** black screen, **H** handout with notes (A4/PDF), **?** all keys. Morph transitions let elements glide from slide to slide. |
| **Excel → charts** | Drop in an Excel or CSV file: Claude reads all sheets and builds line, bar, donut or waterfall charts in the design's colors, animated and with source. Key figures count up. |
| **Leave-behind with scrollytelling** | `/slides:leave-behind` condenses a deck into a one-pager to send afterwards: sections fade in, numbers count up, the graphic changes as you scroll. |
| **Built-in quality** | Nothing cut off (automatic check), equally sized cards, customer named once and then addressed as "you", no made-up numbers. |
| **One file, runs anywhere** | A double-click is enough. Scales from laptop to projector. Decks with overview (O), notes (N), full screen (F), print/PDF. |
| **Versions instead of overwriting** | Every round creates a new, dated file. The history is kept. |

## Key commands

You can also just write in plain language. Claude picks the right command itself.

| Command | Purpose | Example |
|---|---|---|
| **`/slides:neu`** | New slide, deck or one-pager | "Build a deck from input/ for the division heads of Example Insurance." |
| **`/slides:pptx`** | Convert PowerPoint to HTML | "Convert the PowerPoint in input/, slides 3–8." |
| **`/slides:bearbeiten`** | Keep editing existing slides | "Take yesterday's slide, shorten the headline and make a light variant." |
| **`/slides:final`** | Finalize a version edited in the browser | "/slides:final" (uses the most recently saved version) |
| **`/slides:protokoll`** | Minutes from workshop mode | "Create minutes from the saved workshop." |
| **`/slides:leave-behind`** | Leave-behind or handout to send afterwards | "Turn my last deck into a leave-behind." |
| **`/slides:aktualisieren`** | Get the latest version | "Update Slide Studio." |
| **`/slides:design-erfassen`** | Add your own designs | "Analyze my designs in the inbox." |
| `/slides:designs` | Show, recommend and mix designs | "Which design suits a thought-leadership talk?" |
| `/slides:einrichten` | Set up or change the working folder and settings | "Change my Slide Studio settings." |

## Guides

### 1 · Start from scratch
1. Provide your material: notes, PDFs, old slides, screenshots (into `input/` or wherever it is, depending on your storage setting).
2. Tell Claude three things:
   - **Audience:** e.g. a customer's management, a business unit, a workshop group.
   - **Goal:** What should be decided, understood or bought afterwards?
   - **Look:** Without one, your default design applies. Alternatively "in the style of …" or "light".
3. Say whether you want to **edit the texts yourself** afterwards (edit mode, default: yes).

> "input/ contains my notes on claims AI. Audience: division heads of Example Insurance. Goal: approval
> of a pilot. Please include edit mode."

Result: `output/<topic>__<date>.html` (or next to the source file). Then refine: "Shorter headline", "Slide 3 as a comparison".
Every round creates a new file.

### 2 · Convert a PowerPoint
1. Put the PPTX into `input/` (or, with storage "next to the original", just name the file).
2. "Convert the PowerPoint in input/ into an HTML deck." Optional: slide selection, design, edit mode.
3. In its handover, Claude lists which PowerPoint slide became which HTML slide and what was condensed.

### 3 · Bring your own designs
1. Put existing HTML slides, PowerPoints/templates, style guide PDFs, screenshots and official logos into **`meine-designs/_eingang/`**.
   Alternatively, give the address of a website.
2. "Analyze my designs in the inbox." Claude detects one or more designs and creates `meine-designs/<name>/` for each
   (`DESIGN.md`, `tokens.css`, `beispiele/`, `assets/`, `quellen/`).
   It then adds the design to your `CLAUDE.md` and shows a sample slide.
3. From then on: "Build … in the design 'my-unit'." On request it becomes your default design.

### 4 · Edit texts yourself and finalize
1. Open the file, click **✎ Bearbeiten** (Edit) on the right (or press E).
2. Change texts and font sizes of the current slide. Clicking a text on the slide jumps to its field.
   Values for all slides (e.g. customer name) are at the top.
3. **HTML speichern** (Save HTML) creates a new, dated file.
4. In Claude Code: **"/slides:final"**. The menu is removed, the layout checked and the file saved as `…_final.html`.

### 5 · Keep editing existing slides
1. Say which file (or nothing, then Claude takes the latest) and what should change: texts, order,
   new or removed slides, a different customer, a different design, a light variant.
2. Claude changes only that, checks the layout and saves a **new version**. The old one is kept.
3. **Older slides without the ✎ menu?** "Make the file editable in the browser." Claude adds edit mode.

> "/slides:bearbeiten output/schaden-pilot__2026-10-29_1400.html – slide 3 as a before/after comparison, the customer is now Example Insurance."

### 6 · Run and document a workshop
1. Provide the agenda, goals and guiding questions and say it's a workshop. Claude suggests **workshop mode** and builds
   a schedule, guiding-question fields and "Captured" slides.
2. During the session: **Workshop** on the right (key W), **start session** and take notes: choose a type (keys 1–4), type, Enter.
3. At the end, **HTML speichern** (Save HTML). The new file contains all entries (for a second computer: backup as JSON).
4. In Claude Code: **"Create minutes from the saved workshop."** (`/slides:protokoll`)

> "Build a companion for our working days from the agenda in input/, three sessions, with workshop mode."

### 7 · Presenting
1. Double-click the deck, press **F** for full screen.
2. **P** opens the presenter view in a second window (allow pop-ups): current and next slide, notes, clock and timer.
3. **L** laser, **S** spotlight, **Z** draw (C clears), **B** black screen, **Esc** turns everything off, **?** shows all keys.
4. **H** prints the handout with all slides and notes (choose "Save as PDF" in the print dialog).
5. Morph transitions let matching elements glide from slide to slide.

### 8 · Numbers and leave-behind
1. Drop in an Excel file and state your message: "Turn the Excel file into three slides on claims development, with charts."
2. Changing values is just as easy: "Set 2025 to 152."
3. After the meeting: "Turn the deck into a leave-behind" (one-pager with scrollytelling) or press **H** in the deck (handout).

### 9 · Installation, settings and updates
- **Installation:** In Claude Code, write: "Install Slide Studio from https://github.com/AlverichSven/slide-studio".
  Claude then sets up the folder and asks for your settings. Nothing besides Claude Code needs to be installed, not even Python.
- **Change settings:** "Change my Slide Studio settings", or directly "From now on, put the slides next to the original file",
  "New default design: <website>".
- **Updates:** Say "Update Slide Studio" (`/slides:aktualisieren`). Only the kit is replaced.
- **Never touched:** `CLAUDE.md`, `input/`, `output/`, `meine-designs/`.

## What's where

```
Documents › Slide Studio/              ← your working folder; it's yours, updates don't change anything here
├─ QUICKSTART.html                     cheat sheet (German: SO-GEHTS.html)
├─ CLAUDE.md                           your settings: default design, logo, storage, language, edit mode, own designs
├─ input/                              material for requests
├─ output/                             results, dated (…_final.html = final versions)
└─ meine-designs/                      your designs
   ├─ _eingang/                        inbox: put your own slides/templates here → "Analyze my designs"
   └─ <name>/                          DESIGN.md · tokens.css · beispiele/ · assets/ · quellen/

Kit (plugin)                           ← replaced on updates
├─ skills/       neu · pptx · bearbeiten · final · protokoll · leave-behind · designs · design-erfassen · einrichten · aktualisieren
├─ references/   regeln.md · design-uebersetzung.md · bausteine.md · arbeitsordner.md
├─ designs/      KATALOG.md · msg/nexinsure · msg/m3 · marken/ · marken-ergaenzt/
├─ templates/    folie-16x9.html · deck.html · editor-modul.html
├─ examples/     showcases (one content, many designs) · practical examples · PowerPoint before/after
└─ scripts/      pptx_lesen · editor_einbauen · finalisieren · pptx_extract · design_analyse · inline_assets (optional, Python) · overflow-check
```

## Rules that always apply

1. One file, no build step, runs with a double-click (only external source: Google Fonts).
2. 16:9 with container queries (`cqw`). Nothing gets cut off.
3. One key message per slide, at most 2–3 supporting blocks. Cards on the same level are the same size.
4. Name the customer once per block, then address them as "you".
5. Logos only as originals, never redrawn. Other brands only as inspiration.
6. No made-up numbers: missing figures are marked `[ZAHL]`.
7. Never overwrite: every generation is a new, dated file.
