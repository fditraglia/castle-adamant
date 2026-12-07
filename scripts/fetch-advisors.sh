#!/usr/bin/env bash
# Fetch the third-party advisor style guides that the advisor-* skills execute.
#
# Castle Adamant does not redistribute this material. Neither source file is
# distributed under a license, and both authors describe their file as a work in
# progress that will be updated, so the repository stores only the wrapper skills
# and downloads the advisors' own text on demand. Everything this script writes
# is gitignored.
#
# Sources:
#   Isaiah Andrews (MIT)     https://economics.mit.edu/sites/default/files/2026-08/research-feedback-ia.zip
#   Jesse Shapiro (Harvard)  https://shapiro.scholars.harvard.edu/sites/g/files/omnuum7731/files/2026-08/jesse.txt
#
# Run from the repo root: bash scripts/fetch-advisors.sh

set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$REPO_DIR/skills/_advisors"

ANDREWS_URL="https://economics.mit.edu/sites/default/files/2026-08/research-feedback-ia.zip"
SHAPIRO_URL="https://shapiro.scholars.harvard.edu/sites/g/files/omnuum7731/files/2026-08/jesse.txt"

# Harvard's CDN returns HTTP 403 to requests that don't look like a browser.
# Tested: it needs BOTH a browser User-Agent and an Accept-Language header;
# either one alone still gets a 403.
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Safari/605.1.15"

mkdir -p "$DEST"

fail() {
    echo "ERROR: $1" >&2
    echo >&2
    echo "The advisor files are hosted on the authors' own faculty pages and the URLs" >&2
    echo "may have moved. Check for a current link at:" >&2
    echo "  https://economics.mit.edu/people/faculty/isaiah-andrews" >&2
    echo "  https://shapiro.scholars.harvard.edu/" >&2
    echo "then update the URLs at the top of this script." >&2
    exit 1
}

echo "Fetching Isaiah Andrews (research-feedback-ia)..."
tmp_zip="$(mktemp -t research-feedback-ia.XXXXXX)"
trap 'rm -f "$tmp_zip"' EXIT
curl -sSL -A "$UA" --fail -o "$tmp_zip" "$ANDREWS_URL" \
    || fail "could not download $ANDREWS_URL"
unzip -tq "$tmp_zip" >/dev/null 2>&1 || fail "downloaded Andrews file is not a valid zip archive"
rm -rf "$DEST/research-feedback-ia"
unzip -qo "$tmp_zip" -d "$DEST"
for f in SKILL.md procedure.md exemplars.md; do
    [ -f "$DEST/research-feedback-ia/$f" ] || fail "Andrews archive is missing $f (upstream layout changed)"
done
echo "  -> $DEST/research-feedback-ia/ (SKILL.md, procedure.md, exemplars.md)"

echo "Fetching Jesse Shapiro (jesse.txt)..."
mkdir -p "$DEST/shapiro"
curl -sS -A "$UA" \
    -H "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8" \
    -H "Accept-Language: en-US,en;q=0.9" \
    -H "Referer: https://shapiro.scholars.harvard.edu/" \
    --fail --compressed -o "$DEST/shapiro/jesse.txt" "$SHAPIRO_URL" \
    || fail "could not download $SHAPIRO_URL"
head -1 "$DEST/shapiro/jesse.txt" | grep -q "Advising as Jesse Shapiro" \
    || fail "downloaded Shapiro file does not look like the style guide (got an error page?)"
echo "  -> $DEST/shapiro/jesse.txt"

# Record what was fetched and when, so a review can state which version it ran.
{
    echo "# Fetched advisor sources"
    echo
    echo "Retrieved by scripts/fetch-advisors.sh. Not redistributed; see docs/advisors.md."
    echo
    echo "| Advisor | Source | Retrieved | SHA-256 |"
    echo "|---|---|---|---|"
    printf "| Isaiah Andrews | %s | %s | %s |\n" "$ANDREWS_URL" "$(date -u +%Y-%m-%d)" \
        "$(shasum -a 256 "$DEST/research-feedback-ia/SKILL.md" | cut -c1-16)"
    printf "| Jesse Shapiro | %s | %s | %s |\n" "$SHAPIRO_URL" "$(date -u +%Y-%m-%d)" \
        "$(shasum -a 256 "$DEST/shapiro/jesse.txt" | cut -c1-16)"
} > "$DEST/PROVENANCE.md"

# The advisor-* skills refer to the fetched files by a stable absolute path, so
# that they work from any project directory. This lives outside ~/.claude/skills
# so Claude Code's skill loader does not try to register it.
ln -sfn "$DEST" "$HOME/.claude/advisors"

echo
echo "Done. Provenance recorded in $DEST/PROVENANCE.md"
echo "Advisor files reachable at ~/.claude/advisors/"
echo "Now run: bash scripts/install-skills.sh"
