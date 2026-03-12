#!/usr/bin/env bash
# Install all Castle Adamant skills as global Claude Code skills.
# Run from the repo root: bash scripts/install-skills.sh

set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
SKILLS_DIR="$REPO_DIR/skills"
CLAUDE_SKILLS="$HOME/.claude/skills"

for skill_dir in "$SKILLS_DIR"/*/; do
    skill_name="$(basename "$skill_dir")"
    skill_file="$skill_dir/SKILL.md"
    if [ -f "$skill_file" ]; then
        mkdir -p "$CLAUDE_SKILLS/$skill_name"
        ln -sf "$skill_file" "$CLAUDE_SKILLS/$skill_name/SKILL.md"
        echo "  Linked $skill_name"
    fi
done

echo "Done. Restart Claude Code to pick up new skills."
