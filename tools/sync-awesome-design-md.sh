#!/usr/bin/env bash
# Aktualisiert die Marken-Designbibliothek aus github.com/VoltAgent/awesome-design-md (MIT).
#
#   tools/sync-awesome-design-md.sh                  # klont in einen Temp-Ordner
#   tools/sync-awesome-design-md.sh <lokaler-clone>  # nutzt einen vorhandenen Clone (vorher git pull)
#
# Danach: Katalog neu erzeugen (tools/build-katalog.py) und Plugin-Version erhöhen.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ZIEL="$ROOT/plugins/slides/designs/marken"
QUELLE="${1:-}"

if [[ -z "$QUELLE" ]]; then
  QUELLE="$(mktemp -d)/awesome-design-md"
  git clone --depth 1 https://github.com/VoltAgent/awesome-design-md.git "$QUELLE"
else
  git -C "$QUELLE" pull --ff-only || echo "Hinweis: git pull nicht möglich, nutze lokalen Stand."
fi

STAND="$(git -C "$QUELLE" log -1 --format='%h %cd' --date=short)"
rm -rf "$ZIEL"
mkdir -p "$ZIEL"

anzahl=0
for dir in "$QUELLE"/design-md/*/; do
  name="$(basename "$dir")"
  [[ -f "$dir/DESIGN.md" ]] || continue
  # Im Kit selbst ausgearbeitete Profile (designs/marken-ergaenzt/) haben Vorrang, keine Doppelung.
  if [[ -d "$ROOT/plugins/slides/designs/marken-ergaenzt/$name" ]]; then
    echo "übersprungen: $name (eigenes Profil in marken-ergaenzt)"; continue
  fi
  mkdir -p "$ZIEL/$name"
  cp "$dir/DESIGN.md" "$ZIEL/$name/DESIGN.md"
  anzahl=$((anzahl + 1))
done

cp "$QUELLE/LICENSE" "$ZIEL/LICENSE-awesome-design-md.txt"
cat > "$ZIEL/QUELLE.md" <<EOF
# Marken-Designs (inspiriert)

Quelle: https://github.com/VoltAgent/awesome-design-md (MIT-Lizenz, siehe LICENSE-awesome-design-md.txt)
Stand: $STAND · $anzahl Designs

Diese DESIGN.md-Dateien beschreiben die **öffentlich sichtbare Gestaltung** bekannter Websites
(Farben, Typografie, Abstände, Tonalität). Sie dienen als **Inspiration**. Logos, Markenzeichen und
lizenzierte Schriften werden nicht übernommen (siehe references/regeln.md, Abschnitt 4).
EOF

echo "OK: $anzahl Marken-Designs nach $ZIEL kopiert (Stand $STAND)."
