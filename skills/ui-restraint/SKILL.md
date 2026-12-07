---
description: Use when building, restyling, or reviewing any user-facing interface — web pages, Claude artifacts, dashboards, Shiny apps, Quarto HTML documents and websites, slides, React/Vue/Svelte components, or plain HTML/CSS — and when asked to audit an existing interface for LLM design tics ("UI smells", "Claudisms"). Applies Taylor Finley's "LLM UI Smells & How to Avoid Them" guide.
---

# UI Restraint

This skill applies Taylor Finley's guide "LLM UI Smells & How to Avoid Them" (https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) as written. The guide is not stored in this repository. `scripts/fetch-ui-smells.sh` downloads it to `upstream/LLM_UI_SMELLS.md` in this skill's directory, which is installed at `~/.claude/skills/ui-restraint/upstream/LLM_UI_SMELLS.md`.

1. Read `~/.claude/skills/ui-restraint/upstream/LLM_UI_SMELLS.md` in full. If it is missing, tell the user to run `bash scripts/fetch-ui-smells.sh` in the castle-adamant repository, and stop.
2. When building or restyling, follow the guide.
3. Before reporting the work finished, and whenever asked to audit an interface, run the guide's audit: go through every smell in its taxonomy and every row of its checklist against the actual files (and the rendered page, if a browser tool is available). Fix each instance found.
4. The user's explicit instructions take precedence over the guide.
