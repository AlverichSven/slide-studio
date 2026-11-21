# Gemeinsame Hilfen für die Slide-Studio-Shell-Skripte (bash). Läuft auf macOS und in Git Bash unter Windows.
# Wird per "source" eingebunden.

# ZIP/PPTX entpacken mit dem, was vorhanden ist: unzip → bsdtar (macOS, Windows tar.exe) → PowerShell.
ss_entpacken() {   # $1 = Archiv, $2 = Zielordner
  mkdir -p "$2"
  if command -v unzip >/dev/null 2>&1; then unzip -qo "$1" -d "$2" && return 0; fi
  if tar --version 2>/dev/null | grep -qi bsdtar; then tar -xf "$1" -C "$2" && return 0; fi
  if [ -x /c/Windows/System32/tar.exe ]; then /c/Windows/System32/tar.exe -xf "$1" -C "$2" && return 0; fi
  if command -v powershell.exe >/dev/null 2>&1; then
    local tmpzip; tmpzip="$(mktemp -u).zip"; cp "$1" "$tmpzip"
    powershell.exe -NoProfile -Command "Expand-Archive -LiteralPath '$(cygpath -w "$tmpzip" 2>/dev/null || echo "$tmpzip")' -DestinationPath '$(cygpath -w "$2" 2>/dev/null || echo "$2")' -Force" && rm -f "$tmpzip" && return 0
  fi
  echo "Fehler: Kein Werkzeug zum Entpacken gefunden (unzip, tar oder PowerShell)." >&2; return 1
}

ss_stempel() { date +%Y-%m-%d_%H%M; }

# Ordner „Dokumente“ des Nutzers. Unter Windows oft nach OneDrive umgeleitet, deshalb dort Windows selbst fragen.
ss_dokumente() {
  if command -v powershell.exe >/dev/null 2>&1; then
    local p; p="$(powershell.exe -NoProfile -Command "[Environment]::GetFolderPath('MyDocuments')" 2>/dev/null | tr -d '\r')"
    if [ -n "$p" ]; then cygpath -u "$p" 2>/dev/null || echo "$p"; return 0; fi
  fi
  echo "$HOME/Documents"
}

# Version eines entpackten Slide-Studio-Ordners (slide-studio/VERSION, sonst aus der CLAUDE.md), leer wenn unbekannt
ss_version() {   # $1 = Ordner mit slide-studio/
  if [ -f "$1/slide-studio/VERSION" ]; then tr -d ' \r\n' < "$1/slide-studio/VERSION"; return 0; fi
  sed -n 's/.*ZIP-Version \([0-9][0-9.]*\).*/\1/p' "$1/CLAUDE.md" 2>/dev/null | head -n 1
}

# Versionen vergleichen: gibt 0 zurück, wenn $1 neuer ist als $2
ss_neuer() {
  [ -n "$1" ] || return 1; [ -n "$2" ] || return 0
  [ "$1" = "$2" ] && return 1
  [ "$(printf '%s\n%s\n' "$1" "$2" | sort -t. -k1,1n -k2,2n -k3,3n | tail -n 1)" = "$1" ]
}

# Öffnet eine Datei oder einen Ordner mit dem Standardprogramm (SS_NICHT_OEFFNEN=1 schaltet das ab, z. B. für Tests)
ss_oeffnen() {
  [ -n "${SS_NICHT_OEFFNEN:-}" ] && return 0
  if command -v open >/dev/null 2>&1 && [ "$(uname)" = Darwin ]; then open "$1" 2>/dev/null || true
  elif command -v cygpath >/dev/null 2>&1; then start "" "$(cygpath -w "$1")" 2>/dev/null || explorer.exe "$(cygpath -w "$1")" 2>/dev/null || true
  elif command -v xdg-open >/dev/null 2>&1; then xdg-open "$1" >/dev/null 2>&1 || true
  fi
}
