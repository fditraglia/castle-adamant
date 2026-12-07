#!/usr/bin/env bash
# Fetch Taylor Finley's "LLM UI Smells & How to Avoid Them" gist, which the
# ui-restraint skill executes as written.
#
# Castle Adamant does not redistribute this text: the gist carries no license.
# The repository stores only the wrapper skill, and this script downloads the
# latest revision of the gist into a gitignored folder. Re-run it to pick up the
# author's revisions.
#
# Source:   https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb
# Fallback: https://gist.github.com/fditraglia/1f50d7ac58a7e3cf2e6f7e9334508f30
#           (a fork, frozen at the 2026-12-07 revision, used only if the
#           original cannot be downloaded)
#
# Run from anywhere: bash scripts/fetch-ui-smells.sh

set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$REPO_DIR/skills/ui-restraint/upstream"
URL="https://gist.githubusercontent.com/birep/bb865b2799d3f86d55fde62d7911afbb/raw/LLM_UI_SMELLS.md"
FALLBACK_URL="https://gist.githubusercontent.com/fditraglia/1f50d7ac58a7e3cf2e6f7e9334508f30/raw/LLM_UI_SMELLS.md"

mkdir -p "$DEST"
tmp="$(mktemp -t llm-ui-smells.XXXXXX)"
trap 'rm -f "$tmp"' EXIT

echo "Fetching LLM UI Smells gist..."
if ! curl -sSL --fail -o "$tmp" "$URL"; then
    echo "  WARNING: original gist unavailable; using the fork (2026-12-07 revision)" >&2
    curl -sSL --fail -o "$tmp" "$FALLBACK_URL" \
        || { echo "ERROR: could not download the gist or its fork" >&2; exit 1; }
fi
head -1 "$tmp" | grep -q '^# LLM UI Smells' \
    || { echo "ERROR: downloaded file does not look like the gist (first line changed)" >&2; exit 1; }

mv "$tmp" "$DEST/LLM_UI_SMELLS.md"
trap - EXIT
echo "  -> $DEST/LLM_UI_SMELLS.md"
