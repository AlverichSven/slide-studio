#!/usr/bin/env bash
# Erzeugt die Vorschaubilder der Beispiele neu (für START-HIER.html) und bettet sie ein.
# Braucht Google Chrome (macOS) und Python 3 mit Pillow. Vorher den Vorschau-Server starten:
#   npx serve -p 7656 .        (im Repo-Wurzelordner)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CH="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
URL="${URL:-http://localhost:7656/plugins/slides/examples}"
TMP="$(mktemp -d)"
for f in "$ROOT"/plugins/slides/examples/*.html; do
  n="$(basename "$f" .html)"
  "$CH" --headless=new --disable-gpu --hide-scrollbars --no-first-run --user-data-dir="$(mktemp -d)" \
    --force-device-scale-factor=1 --virtual-time-budget=9000 --window-size=1600,900 \
    --screenshot="$TMP/$n.png" "$URL/$n.html" >/dev/null 2>&1 &
done
wait
python3 - "$TMP" "$ROOT/plugins/slides/examples/vorschau" <<'PY'
import sys, glob, os
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
for p in glob.glob(src + "/*.png"):
    Image.open(p).convert("RGB").resize((800, 450), Image.LANCZOS).save(
        os.path.join(dst, os.path.basename(p)[:-4] + ".jpg"), quality=78, optimize=True, progressive=True)
print("Vorschauen aktualisiert:", len(glob.glob(src + "/*.png")))
PY
python3 "$ROOT/tools/vorschau_einbetten.py"
