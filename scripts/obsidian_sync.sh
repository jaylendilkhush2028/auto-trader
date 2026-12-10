#!/usr/bin/env bash
# Refresh an Obsidian vault on this computer from the zip the pipeline publishes after every run.
# Usage: scripts/obsidian_sync.sh ["/path/to/vault folder"]     (default: ~/Desktop/The thing)
# Only the generated folders are replaced. Your .obsidian settings and anything you write in "My notes"
# (or any folder you make yourself) are kept. Needs only curl and unzip, which every Mac has.
set -euo pipefail
VAULT="${1:-$HOME/Desktop/The thing}"
URL="https://github.com/jaylendilkhush2028/auto-trader/releases/download/obsidian-brain/auto-trader-brain.zip"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
curl -fsSL "$URL" -o "$TMP/brain.zip"
unzip -q "$TMP/brain.zip" -d "$TMP/x"
SRC="$TMP/x/Auto Trader Brain"
mkdir -p "$VAULT"
for g in "Home.md" "Strategies" "Rules" "Categories" "Sprints" "All tested"; do
  rm -rf "$VAULT/$g"
  [ -e "$SRC/$g" ] && cp -R "$SRC/$g" "$VAULT/$g"
done
[ -d "$VAULT/.obsidian" ] || cp -R "$SRC/.obsidian" "$VAULT/.obsidian"
[ -d "$VAULT/My notes" ] || cp -R "$SRC/My notes" "$VAULT/My notes"
echo "Vault refreshed: $VAULT ($(find "$VAULT/Strategies" -name '*.md' | wc -l | tr -d ' ') strategy notes)"
