# Castle Adamant

Paper-writing tools for Claude Code.

## Project Structure

- `skills/<name>/SKILL.md` — Claude Code skills (must be named `SKILL.md` for slash-command discovery)
- `scripts/` — supporting Python scripts
- `plans/` — design docs and plans

## Skills

- `convert-paper` — PDF to markdown with page markers, then LLM cleanup sub-agent
- `summarize-econometrics-paper` — 4 parallel sub-agents (overview, results, examples, literature) synthesized into `SUMMARY.md`
- `check-proofs` — parallel sub-agents verify each proof, second round checks implicit steps, synthesized into `PROOF-CHECK.md`
- `zoom-summary` — transcribe Zoom recording with local whisper.cpp, flag off-topic tangents, summarize into meeting notes

## Global Installation

Skills are symlinked into `~/.claude/skills/` so they're available in any project:

```
~/.claude/skills/convert-paper/SKILL.md → castle-adamant/skills/convert-paper/SKILL.md
~/.claude/skills/summarize-econometrics-paper/SKILL.md → castle-adamant/skills/summarize-econometrics-paper/SKILL.md
~/.claude/skills/check-proofs/SKILL.md → castle-adamant/skills/check-proofs/SKILL.md
~/.claude/skills/zoom-summary/SKILL.md → castle-adamant/skills/zoom-summary/SKILL.md
```

When adding a new skill, create it in `skills/<name>/SKILL.md` and symlink it:

```bash
mkdir -p ~/.claude/skills/<name>
ln -s /Users/francisditraglia/castle-adamant/skills/<name>/SKILL.md ~/.claude/skills/<name>/SKILL.md
```

## Python

Uses `uv` for package management. Installed as a CLI tool via `uv tool install`.
