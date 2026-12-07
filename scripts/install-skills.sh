#!/usr/bin/env bash
# Install all Castle Adamant skills as global Claude Code skills.
# Run from the repo root: bash scripts/install-skills.sh
#
# Whole skill directories are symlinked, not just SKILL.md, because some skills
# ship supporting files that SKILL.md refers to by relative path.

set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
SKILLS_DIR="$REPO_DIR/skills"
ADVISORS_DIR="$SKILLS_DIR/_advisors"
CLAUDE_SKILLS="$HOME/.claude/skills"

mkdir -p "$CLAUDE_SKILLS"

# Replace whatever sits at $1 with a symlink to $2, refusing to delete anything
# the installer did not put there (a real file inside the target means it is
# someone else's skill, not a previous install of ours).
link_skill() {
    local target="$1" source="$2" name="$3"
    if [ -L "$target" ]; then
        rm -f "$target"
    elif [ -d "$target" ]; then
        if find "$target" -type f -print -quit | grep -q .; then
            echo "  SKIPPED $name: $target contains real files, not a previous install" >&2
            return
        fi
        rm -rf "$target"
    fi
    ln -s "$source" "$target"
    echo "  Linked $name"
}

for skill_dir in "$SKILLS_DIR"/*/; do
    skill_name="$(basename "$skill_dir")"
    # _advisors holds fetched third-party material, handled separately below.
    [ "$skill_name" = "_advisors" ] && continue
    [ -f "$skill_dir/SKILL.md" ] || continue
    link_skill "$CLAUDE_SKILLS/$skill_name" "${skill_dir%/}" "$skill_name"
done

# Third-party advisor style guides, if scripts/fetch-advisors.sh has been run.
# Andrews's material is already a complete skill folder, so it installs directly.
if [ -f "$ADVISORS_DIR/research-feedback-ia/SKILL.md" ]; then
    link_skill "$CLAUDE_SKILLS/research-feedback-ia" \
        "$ADVISORS_DIR/research-feedback-ia" "research-feedback-ia (Isaiah Andrews)"
else
    echo "  NOTE advisor style guides not fetched; the advisor-* skills will not run."
    echo "       Run: bash scripts/fetch-advisors.sh"
fi

echo "Done. Restart Claude Code to pick up new skills."
