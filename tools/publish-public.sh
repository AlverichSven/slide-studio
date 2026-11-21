#!/usr/bin/env bash
# Veröffentlicht die öffentliche Fassung auf GitHub (AlverichSven/slide-studio): Repo-Inhalt und Release mit Slide-Studio.zip.
#
#   tools/publish-public.sh            bauen, prüfen, committen, pushen, Release v<version> anlegen
#   tools/publish-public.sh --trocken  nur bauen und prüfen, Diff zeigen, nichts pushen
#
# Arbeitskopie des GitHub-Repos: dist/github (wird bei Bedarf geklont bzw. angelegt). Commits immer mit dem GitHub-Konto
# und dessen noreply-Adresse, nie mit der Firmen-E-Mail.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
REPO="AlverichSven/slide-studio"
AUTOR_NAME="AlverichSven"
AUTOR_MAIL="359200272+AlverichSven@users.noreply.github.com"
TROCKEN=0; [ "${1:-}" = "--trocken" ] && TROCKEN=1
GH="$ROOT/dist/github"

python3 -I "$ROOT/tools/build-public.py" --zip
VERSION="$(python3 -c "import json;print(json.load(open('$ROOT/dist/public/plugins/slides/.claude-plugin/plugin.json'))['version'])")"
TAG="v$VERSION"

if [ ! -d "$GH/.git" ]; then
  if gh repo view "$REPO" >/dev/null 2>&1; then
    git clone "https://github.com/$REPO.git" "$GH"
  else
    mkdir -p "$GH" && git -C "$GH" init -q -b main
  fi
fi
git -C "$GH" config user.name "$AUTOR_NAME"
git -C "$GH" config user.email "$AUTOR_MAIL"

rsync -a --delete --exclude .git "$ROOT/dist/public/" "$GH/"
git -C "$GH" add -A
echo "--- Änderungen gegenüber dem letzten öffentlichen Stand:"
git -C "$GH" status --short | head -50

if [ $TROCKEN -eq 1 ]; then echo "TROCKEN: nichts committet, nichts gepusht."; exit 0; fi

if ! git -C "$GH" diff --cached --quiet; then
  git -C "$GH" commit -q -m "Slide Studio $VERSION"
fi
if ! gh repo view "$REPO" >/dev/null 2>&1; then
  gh repo create "$REPO" --public --description "Slide Studio: HTML slides, decks and one-pagers with Claude Code, in your corporate design" --source "$GH" --push
else
  git -C "$GH" push -q origin main
fi
if gh release view "$TAG" -R "$REPO" >/dev/null 2>&1; then
  gh release upload "$TAG" "$ROOT/dist/public-zip/Slide-Studio.zip" -R "$REPO" --clobber
else
  notes="$(awk -v v="## $VERSION" 'index($0,v)==1{f=1;next} /^## /{f=0} f' "$ROOT/dist/public/RELEASES.md")"
  gh release create "$TAG" "$ROOT/dist/public-zip/Slide-Studio.zip" -R "$REPO" --title "Slide Studio $VERSION" --notes "${notes:-Slide Studio $VERSION}" --target main
fi
echo "OK: https://github.com/$REPO (Release $TAG)"
