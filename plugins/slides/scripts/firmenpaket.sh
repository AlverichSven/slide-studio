#!/usr/bin/env bash
# Installiert ein Firmenpaket (ZIP mit Firmen-Designs, Logos, Schriften, Beispielen und Vorgaben) in den Slide-Studio-Arbeitsordner.
# Ohne Installation: nur bash und Bordmittel (macOS, Git Bash unter Windows).
#
#   bash firmenpaket.sh [<paket.zip>] [--pruefen]
#
# Ohne Pfad: neueste *Firmenpaket*.zip in Downloads, auf dem Schreibtisch und in per OneDrive/Cloud synchronisierten Ordnern.
# Aufbau des Pakets (ein Ordner auf oberster Ebene):
#   FIRMENPAKET.md        Name, Version und Anweisungen an Claude (Vorgaben, Meine Designs, Meine Kunden)
#   meine-designs/<id>/   Design-Ordner wie bei eigenen Designs (DESIGN.md, tokens.css, assets/, beispiele/ …)
#   skills/<name>/        optional: zusätzliche Befehle (SKILL.md) → .claude/skills/<name>/ im Arbeitsordner, mit Marke .firmenpaket,
#                         damit ein Update des Kits sie nicht entfernt
# Vorhandene Ordner gleichen Namens in meine-designs/ werden nach meine-designs/_alt/<id>-<zeit>/ gesichert und ersetzt,
# alle anderen eigenen Designs bleiben unberührt. Am Ende steht PAKET_ANLEITUNG=<pfad zu FIRMENPAKET.md>.
set -euo pipefail
HIER="$(cd "$(dirname "$0")" && pwd)"
source "$HIER/_gemeinsam.sh"
pruefen=0; zip=""
for a in "$@"; do if [ "$a" = "--pruefen" ]; then pruefen=1; else zip="$a"; fi; done

if [ -z "$zip" ]; then
  kandidaten=()
  for z in "$HOME"/Downloads/*[Ff]irmenpaket*.zip "$HOME"/Desktop/*[Ff]irmenpaket*.zip "$HOME"/Schreibtisch/*[Ff]irmenpaket*.zip \
           "$HOME"/Library/CloudStorage/*/*/*[Ff]irmenpaket*.zip "$HOME"/OneDrive*/*/*[Ff]irmenpaket*.zip; do
    [ -f "$z" ] && kandidaten+=("$z")
  done
  [ ${#kandidaten[@]} -gt 0 ] || { echo "KEIN_PAKET: Keine *Firmenpaket*.zip in Downloads, Schreibtisch oder synchronisierten Ordnern gefunden."; exit 3; }
  zip="$(ls -t "${kandidaten[@]}" | head -n 1)"
fi
[ -f "$zip" ] || { echo "Abbruch: $zip nicht gefunden." >&2; exit 1; }
echo "PAKET=$zip"

# Arbeitsordner: geöffneter Slide-Studio-Ordner, sonst Dokumente › Slide Studio
if [ -d "$PWD/meine-designs" ]; then ordner="$PWD"; else ordner="$(ss_dokumente)/Slide Studio"; fi
[ -d "$ordner" ] || { echo "Abbruch: Kein Slide-Studio-Ordner ($ordner). Erst einrichten." >&2; exit 2; }

tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
ss_entpacken "$zip" "$tmp"
anleitung="$(find "$tmp" -maxdepth 2 -name FIRMENPAKET.md | head -n 1)"
[ -n "$anleitung" ] || { echo "Abbruch: Das ist kein Slide-Studio-Firmenpaket (FIRMENPAKET.md fehlt)." >&2; exit 1; }
paket="$(dirname "$anleitung")"
grep -E '^(name|version):' "$anleitung" | head -n 2

ziel="$ordner/meine-designs"; mkdir -p "$ziel"
stempel="$(ss_stempel)"
for d in "$paket"/meine-designs/*/; do
  [ -d "$d" ] || continue
  id="$(basename "$d")"
  if [ $pruefen -eq 1 ]; then echo "WÜRDE: meine-designs/$id"; continue; fi
  if [ -d "$ziel/$id" ]; then
    mkdir -p "$ziel/_alt"; mv "$ziel/$id" "$ziel/_alt/$id-$stempel"; echo "Gesichert: meine-designs/_alt/$id-$stempel"
  fi
  cp -R "$d" "$ziel/$id"; echo "Übernommen: meine-designs/$id"
done
for d in "$paket"/skills/*/; do
  [ -f "$d/SKILL.md" ] || continue
  id="$(basename "$d")"
  if [ $pruefen -eq 1 ]; then echo "WÜRDE: Befehl /$id"; continue; fi
  mkdir -p "$ordner/.claude/skills"
  rm -rf "$ordner/.claude/skills/$id"
  cp -R "$d" "$ordner/.claude/skills/$id"
  echo "Firmenpaket" > "$ordner/.claude/skills/$id/.firmenpaket"
  echo "Befehl: /$id (nach Neustart von Claude Code verfügbar)"
done
[ $pruefen -eq 1 ] && exit 0

# Anleitung für Claude dauerhaft im Arbeitsordner ablegen (für Updates und zum Nachlesen)
cp "$anleitung" "$ziel/FIRMENPAKET.md"
echo "ORDNER=$ordner"
echo "PAKET_ANLEITUNG=$ziel/FIRMENPAKET.md"
