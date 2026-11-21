<img src="assets/avatar.svg" width="88" align="right" alt="Slide Studio">

# Slide Studio

**Slides in the style of the big names, no design skills needed.** · [Deutsch](README.de.md)

Drop in a PowerPoint, a PDF, an Excel file or a few notes and name a style: your own corporate design, "like Apple",
"like Mercedes-Benz", "in the style of McKinsey" or "a mix of Porsche and Apple". Claude Code turns it into a self-contained,
animated 16:9 HTML presentation that opens with a double-click. Nothing to install besides Claude Code.

> **Private project by Sven Friederichs. Not an official msg product.** I built Slide Studio for my own slides and maintain it alone,
> at my own pace. Use it if you like it; there is no warranty and no support. Ideas and bug reports: [GitHub Issues](https://github.com/AlverichSven/slide-studio/issues).

## Install: send Claude Code one sentence

Open Claude Code (Desktop app, terminal or VS Code) and write:

> Install Slide Studio from https://github.com/AlverichSven/slide-studio

Claude reads [INSTALL-FOR-CLAUDE.md](INSTALL-FOR-CLAUDE.md), installs Slide Studio (as a plugin, or as a folder
**Documents › Slide Studio** if the plugin route is not available) and then sets it up with you:

1. **Your corporate design first.** Give Claude your company website and it derives colours, fonts, logo and tone and makes that
   your default design. Or pick one of about 90 designs from the library (consultancies, car makers, tech brands, media, msg …).
2. **Where results go.** Either a fixed folder (`input` → `output`) or **right next to the original file**:
   `~/Desktop/Proposal.pptx` becomes `~/Desktop/Proposal__slides__2026-11-21_1430.html`.
3. **Language** (German, English, …) and whether slides get an **edit menu** for changing text in the browser.

You can change everything later: "Change my Slide Studio settings", "From now on put the slides next to the original",
"New default design: https://example.com". Updates: "Update Slide Studio".

## What you get

| | |
|---|---|
| **PowerPoint → HTML** | Existing decks are condensed to their key message and rebuilt, not traced |
| **Any design** | ~90 brand-inspired profiles, mixes ("structure of A, colours of B"), your own designs from a website, PowerPoint template, style guide or screenshots |
| **Presenting** | Presenter view (P), laser (L), spotlight (S), drawing (Z), black screen (B), handout (H), **morph transitions** between slides |
| **Excel → charts** | Line, bar, donut, waterfall, animated and in your design |
| **Leave-behind** | Turns a deck into a scrollytelling one-pager to send after the meeting |
| **Edit without coding** | Optional edit menu (E) for texts and font sizes, with change log; `/slides:final` removes it |
| **Workshop mode** | Panel (W) for notes, decisions, to-dos and open questions per agenda item; `/slides:protokoll` turns them into minutes |

**See it first:** open [START-HERE.html](START-HERE.html) (English) or [START-HIER.html](START-HIER.html) (German) in your browser.
It shows example slides in different designs and lets you try morph transitions, presenter view, charts and workshop mode.
More detail in [OVERVIEW.md](OVERVIEW.md).

## Commands

You don't need them, plain sentences work. With the plugin they start with `/slides:`, in the folder variant with `/slides-`.

| Command | Purpose |
|---|---|
| `/slides:neu` | New slide, deck or one-pager from any input, in any design |
| `/slides:pptx` | Read a PowerPoint and rebuild it as HTML |
| `/slides:bearbeiten` | Keep working on an existing HTML (texts, slides, design, light variant) |
| `/slides:final` | Finalise a version edited in the browser |
| `/slides:protokoll` | Minutes from a workshop-mode session |
| `/slides:leave-behind` | Scrollytelling one-pager or handout from a deck |
| `/slides:designs` | Browse and pick designs |
| `/slides:design-erfassen` | Capture your own design (website, PPTX template, PDF, screenshots) |
| `/slides:einrichten` | Setup and settings |
| `/slides:aktualisieren` | Update |

The command names are German; Claude answers in your language.

## For companies: a company package

Your corporate design, logos, fonts and example slides can be shipped internally as a **company package** (`*Firmenpaket*.zip` with a
`FIRMENPAKET.md` and `meine-designs/<id>/` folders). Colleagues then send Claude one sentence: "Install Slide Studio from
https://github.com/AlverichSven/slide-studio and set up the company package from my Downloads." Everything confidential stays inside
your company; the tool itself comes from here. Structure: see `plugins/slides/scripts/firmenpaket.sh`.

## Manual installation

Plugin (terminal): `claude plugin marketplace add AlverichSven/slide-studio`, then `claude plugin install slides@slide-studio`,
restart Claude Code and type `/slides:einrichten`.
Folder: download [Slide-Studio.zip](https://github.com/AlverichSven/slide-studio/releases/latest/download/Slide-Studio.zip), unzip it into
"Documents" and open the folder **Slide Studio** in Claude Code.

## Notes

- Brand designs describe the publicly visible look of well-known websites and are **inspiration only**. Logos, trademarks and
  licensed fonts are not included (see [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)).
- Slides load fonts from Google Fonts; without internet they fall back to system fonts.
- What changed: [RELEASES.md](RELEASES.md).
