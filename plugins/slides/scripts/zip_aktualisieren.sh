#!/usr/bin/env bash
# Aktualisiert einen Slide-Studio-Arbeitsordner (ZIP-Variante) auf eine neue Version, ohne Ihre Inhalte anzufassen.
# Ohne Installation: bash, cp, mv – auf macOS und in Git Bash (Windows).
#
#   bash slide-studio/scripts/zip_aktualisieren.sh <neue-Slide-Studio.zip>
#
# Im Arbeitsordner ausführen (dort, wo START-HIER.html liegt).
# Ersetzt: slide-studio/, .claude/skills/slides-*/, START-HIER.html, SO-GEHTS.html, UEBERBLICK.md, INSTALLATION.md, NOTICE.md,
#          THIRD-PARTY-NOTICES.md, ANLEITUNG-FUER-CLAUDE.md; in der CLAUDE.md nur die Zeilen mit Version und Befehlsliste.
# Behält:  Ihre Vorgaben in der CLAUDE.md, input/, output/, meine-designs/, Befehle aus dem Firmenpaket und alles andere von Ihnen. Die alte Kit-Version wird gesichert.
set -euo pipefail
[ $# -eq 1 ] || { sed -n '2,11p' "$0"; exit 1; }
source "$(cd "$(dirname "$0")" && pwd)/_gemeinsam.sh"
zip="$1"
[ -d slide-studio ] || { echo "Abbruch: Bitte im Slide-Studio-Arbeitsordner ausführen (dort, wo slide-studio/ liegt)." >&2; exit 1; }
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
ss_entpacken "$zip" "$tmp"
neu="$(dirname "$(find "$tmp" -maxdepth 3 -type d -name slide-studio | head -n 1)")"
[ -d "$neu/slide-studio" ] || { echo "Abbruch: Die ZIP-Datei enthält keinen Slide-Studio-Ordner." >&2; exit 1; }

sicherung="slide-studio.alt-$(ss_stempel)"
mv slide-studio "$sicherung"
cp -R "$neu/slide-studio" ./slide-studio
for f in START-HIER.html SO-GEHTS.html UEBERBLICK.md INSTALLATION.md NOTICE.md THIRD-PARTY-NOTICES.md ANLEITUNG-FUER-CLAUDE.md; do
  [ -f "$neu/$f" ] && cp "$neu/$f" "./$f"
done
mkdir -p .claude/skills
for d in .claude/skills/slides-*/; do            # Befehle aus einem Firmenpaket (Marke .firmenpaket) bleiben
  [ -d "$d" ] && [ ! -f "$d/.firmenpaket" ] && rm -rf "$d"
done
cp -R "$neu/.claude/skills/"slides-* .claude/skills/
ergaenzt=0
for f in input/LIESMICH.md output/LIESMICH.md meine-designs/LIESMICH.md meine-designs/_eingang/LIESMICH.md; do
  if [ ! -e "$f" ] && [ -f "$neu/$f" ]; then mkdir -p "$(dirname "$f")"; cp "$neu/$f" "$f"; ergaenzt=$((ergaenzt + 1)); fi
done
# CLAUDE.md: nur Versionszeile und Befehlsliste aus der neuen Vorlage übernehmen, Ihre Vorgaben bleiben
if [ -f CLAUDE.md ] && [ -f "$neu/CLAUDE.md" ]; then
  z1="$(grep -m 1 'ZIP-Version' "$neu/CLAUDE.md" || true)"; z2="$(grep -m 1 '^(Skills `/slides-' "$neu/CLAUDE.md" || true)"
  awk -v z1="$z1" -v z2="$z2" '/ZIP-Version/ && z1 != "" { print z1; next } /^\(Skills `\/slides-/ && z2 != "" { print z2; next } { print }' CLAUDE.md > CLAUDE.md.neu && mv CLAUDE.md.neu CLAUDE.md
fi
echo "OK: Slide Studio aktualisiert. Ihre Inhalte (CLAUDE.md, input/, output/, meine-designs/) sind unverändert."
echo "    Alte Kit-Version gesichert in $sicherung/ (kann gelöscht werden). $ergaenzt Hilfedatei(en) ergänzt."
echo "    Tipp: Neue Abschnitte der Vorlage für CLAUDE.md finden Sie in slide-studio/workspace/CLAUDE.md."
