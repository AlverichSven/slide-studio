#!/usr/bin/env bash
# Baut den ZIP-Rückfallweg: einen fertigen Arbeitsordner, der ohne Plugin-Installation funktioniert.
#
#   tools/build-zip.sh   →   dist/Slide-Studio_<version>.zip   (Version aus plugins/slides/.claude-plugin/plugin.json)
#
# Veröffentlichen: tools/release.sh (interne Fassung) bzw. tools/build-public.py --zip (GitHub)
#
# Aufbau im ZIP:
#   Slide Studio/
#     START-HIER.html, CLAUDE.md, input/, output/, meine-designs/   (Arbeitsordner)
#     .claude/skills/slides-<name>/SKILL.md                          (Projekt-Skills, ohne Installation aktiv)
#     slide-studio/                                                  (Kit: designs, templates, examples, references, scripts)
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PLUGIN="$ROOT/plugins/slides"
VERSION="$(python3 -c "import json;print(json.load(open('$PLUGIN/.claude-plugin/plugin.json'))['version'])")"
STAGE="$(mktemp -d)/Slide Studio"
mkdir -p "$STAGE" "$ROOT/dist"

python3 "$ROOT/tools/build-katalog.py" >/dev/null
python3 "$ROOT/tools/vorschau_einbetten.py" >/dev/null

# Kit
mkdir -p "$STAGE/slide-studio"
for d in designs templates examples references scripts; do
  cp -R "$PLUGIN/$d" "$STAGE/slide-studio/$d"
done
mkdir -p "$STAGE/slide-studio/workspace"
cp -R "$PLUGIN/workspace/." "$STAGE/slide-studio/workspace/"

# Arbeitsordner
cp -R "$PLUGIN/workspace/." "$STAGE/"
cp "$ROOT/START-HIER.html" "$ROOT/UEBERBLICK.md" "$ROOT/INSTALLATION.md" "$ROOT/NOTICE.md" "$ROOT/THIRD-PARTY-NOTICES.md" "$STAGE/"
for f in START-HERE.html OVERVIEW.md INSTALL-FOR-CLAUDE.md LICENSE; do [ -f "$ROOT/$f" ] && cp "$ROOT/$f" "$STAGE/"; done

# Projekt-Skills: Namen mit Präfix, Pfade auf slide-studio/ umbiegen
for dir in "$PLUGIN"/skills/*/; do
  name="$(basename "$dir")"
  mkdir -p "$STAGE/.claude/skills/slides-$name"
  sed -E -e "s#^name: $name\$#name: slides-$name#" \
      -e 's#(Skill[s]? [`„])(neu|pptx|bearbeiten|final|protokoll|leave-behind|aktualisieren|designs|design-erfassen|einrichten)([`“])#\1slides-\2\3#g' \
      -e 's#\${CLAUDE_SKILL_DIR}/\.\./\.\.#${CLAUDE_PROJECT_DIR}/slide-studio#g' \
      "$dir/SKILL.md" > "$STAGE/.claude/skills/slides-$name/SKILL.md"
done

# Befehlsnamen /slides:x → /slides-x und Pfade der Startseite anpassen
find "$STAGE" -type f \( -name '*.md' -o -name '*.html' \) -print0 | while IFS= read -r -d '' f; do
  sed -i.bak -e 's#/slides:\([a-z-]*\)#/slides-\1#g' "$f" && rm -f "$f.bak"
done
for f in START-HIER.html START-HERE.html; do
  [ -f "$STAGE/$f" ] && sed -i.bak -e 's#plugins/slides/#slide-studio/#g' "$STAGE/$f" && rm -f "$STAGE/$f.bak"
done
mkdir -p "$STAGE/assets" && cp "$ROOT/assets/avatar.svg" "$STAGE/assets/"

# Hinweis im CLAUDE.md des Arbeitsordners
python3 - "$STAGE/CLAUDE.md" "$VERSION" <<'EOF'
import sys
p, v = sys.argv[1], sys.argv[2]
s = open(p, encoding="utf-8").read()
s = s.replace(
    "aus dem Slide-Studio-Kit\n",
    f"aus dem Slide-Studio-Kit (ZIP-Version {v}, Kit im Ordner `slide-studio/`)\n", 1)
open(p, "w", encoding="utf-8").write(s)
EOF

# Version und „Was ist neu“ für Installation und Update (aus dem Commit „Version x.y.z: …“)
printf '%s\n' "$VERSION" > "$STAGE/slide-studio/VERSION"
{ echo "# Slide Studio $VERSION"; echo
  git -C "$ROOT" log -1 --format=%B --grep="^Version $VERSION" 2>/dev/null | sed -n '1p;/^- /,$p' | sed '1s/^Version [0-9.]*: */**/; 1s/$/**/'
} > "$STAGE/slide-studio/NEU.md"

find "$STAGE" -name '.DS_Store' -delete
ZIP="$ROOT/dist/Slide-Studio_${VERSION}.zip"
rm -f "$ZIP" "$ROOT/dist/Slide-Studio.zip"
(cd "$(dirname "$STAGE")" && zip -qr -X "$ZIP" "Slide Studio")
echo "OK: $ZIP ($(du -h "$ZIP" | cut -f1), Version $VERSION)"
