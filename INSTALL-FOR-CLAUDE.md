# Install Slide Studio · Instructions for Claude Code

This file is for **Claude Code**. A user sent you a link to this repository (https://github.com/AlverichSven/slide-studio) or a
message like "Install Slide Studio from …" / „Installiere mir Slide Studio von …“. Install it for them as described below.

The user is usually **not a developer**. Do everything yourself, explain in plain words, and **talk in the user's language**
(German or English, whichever they wrote in). Name places the way they appear in Finder/Explorer ("Documents › Slide Studio").

Slide Studio is a private project by Sven Friederichs (not an official msg product), MIT-licensed, no warranty (see `LICENSE`).

## 1. Choose the way (no question needed)

Check whether the Claude Code command line is available: `command -v claude` (Windows Git Bash: same; PowerShell: `Get-Command claude`).

| Result | Way | Why |
|---|---|---|
| `claude` found | **A · Plugin** (preferred) | Commands `/slides:…` work in every folder, updates come straight from GitHub |
| not found (e.g. Desktop app only) | **B · Folder (ZIP)** | Needs nothing but a download; commands `/slides-…` work in the Slide Studio folder |

If the user explicitly asks for one of them, use that one.

## 2A. Plugin

```bash
claude plugin marketplace add AlverichSven/slide-studio
claude plugin install slides@slide-studio
```

Both commands only touch the user's Claude Code settings. If one fails (network, old Claude Code version: `claude update` first), fall back to 2B.

The new `/slides:…` commands load only after a restart, so **do not wait**: locate the installed kit and continue with step 3 in this session.

```bash
KIT="$(find "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/plugins" -path '*slide-studio*' -path '*/skills/einrichten/SKILL.md' 2>/dev/null | sort | tail -n 1)"
KIT="${KIT%/skills/einrichten/SKILL.md}"
echo "$KIT"; ls "$KIT"   # must contain designs/, templates/, skills/, workspace/ …
```

## 2B. Folder (ZIP)

macOS / Linux / Windows Git Bash:

```bash
tmp="$(mktemp -d)" && cd "$tmp"
curl -fL -o Slide-Studio.zip https://github.com/AlverichSven/slide-studio/releases/latest/download/Slide-Studio.zip
(unzip -q Slide-Studio.zip || tar -xf Slide-Studio.zip)
bash "$tmp/Slide Studio/slide-studio/scripts/installieren.sh" "$tmp/Slide-Studio.zip"
```

The script creates **Documents › Slide Studio** (or updates an existing one without touching the user's content) and prints
`ORDNER=…`, `VERSION=…`, `AKTION=neu|update`. Then `KIT="<ORDNER>/slide-studio"`.

Windows without bash (PowerShell), new installation only:
`Invoke-WebRequest -Uri https://github.com/AlverichSven/slide-studio/releases/latest/download/Slide-Studio.zip -OutFile "$env:TEMP\Slide-Studio.zip"`,
then `Expand-Archive -LiteralPath "$env:TEMP\Slide-Studio.zip" -DestinationPath ([Environment]::GetFolderPath('MyDocuments'))`.
For updates, ask the user to install Git for Windows.

## 3. Set up (the important part)

Read `KIT/skills/einrichten/SKILL.md` and follow it **now, in this session**, with `KIT` from step 2
(`${CLAUDE_SKILL_DIR}/../..` in that file means `KIT`). It creates the Slide Studio folder if missing and asks the user, in one message:

1. **Default design (corporate identity):** their company website (you derive colours, fonts, logo and make it the default) or one of
   ~90 library designs.
2. **Where results go:** the Slide Studio folder (`input` → `output`) or **next to the original file**.
3. **Language** of slides and conversation.
4. **Edit mode** in the slides (yes/no).

Their answers go into "Meine Vorgaben" in the folder's `CLAUDE.md`. The default design is the first thing to settle. Without it,
slides fall back to asking each time.

### 3a. Company package (if the message mentions one)

If the user's message also mentions a **company package** ("Firmenpaket", e.g. "… and set up the ACME company package from my
Downloads"), run it right after step 3 as described in `KIT/skills/einrichten/SKILL.md`, section "Firmenpaket":
`bash KIT/scripts/firmenpaket.sh [<zip>]` from the Slide Studio folder, then apply the settings from the printed `FIRMENPAKET.md`.
The company package then replaces question 1 (default design) of the setup.

## 4. Tell the user how to continue (short)

- Way A: "Restart Claude Code once (or type `/reload-plugins`), then just say what you need in any folder, e.g. *Make a slide from
  my PowerPoint on the desktop.* Commands start with `/slides:`."
- Way B: "Open the folder **Documents › Slide Studio** in Claude Code (Desktop app: choose the folder at the top; terminal:
  `cd ~/Documents/"Slide Studio"` then `claude`) and say what you need."
- Show the examples: `START-HERE.html` (English) or `START-HIER.html` (German) in the kit or the Slide Studio folder. They demonstrate
  morph transitions, presenter view, charts from Excel, scrollytelling, edit and workshop mode.
- Updates later: "Update Slide Studio" / „Aktualisiere Slide Studio“.
- Offer to build a first test slide right away.
