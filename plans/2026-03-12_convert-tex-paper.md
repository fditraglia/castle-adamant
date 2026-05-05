# Plan: convert-tex-paper skill

**Date:** 2026-03-12
**Status:** Implemented

## Goal

A skill that converts LaTeX source to clean markdown, producing the same output format as `convert-paper` (the PDF pipeline). Two input modes: local `.tex` files or an arXiv ID.

## Why

- LaTeX source → markdown is dramatically faster and more accurate than PDF → OCR → markdown
- Math passes through as-is (no OCR garbling)
- Text is perfect (no cleanup needed)
- Seconds instead of minutes

## Input modes

### Mode 1: Local LaTeX project
User points to a directory or a `.tex` file on their machine. The skill finds the main file (the one with `\documentclass`) and converts.

### Mode 2: arXiv ID
User provides an arXiv ID (e.g., `2301.00001` or `2301.00001v2`). The skill downloads the source tarball from `https://arxiv.org/e-print/<ID>`, extracts it to a temp directory, and converts.

## Pipeline

### Step 1: Acquire source

**Local path:**
- If user gives a `.tex` file, use its directory as the project root
- If user gives a directory, scan for the main `.tex` file (contains `\documentclass`)
- If multiple candidates, ask the user

**arXiv:**
- Download: `curl -L -o /tmp/arxiv-<ID>.tar.gz https://arxiv.org/e-print/<ID>`
- Extract to temp dir: `tar xzf` (some arXiv sources are single files, not tarballs — handle both)
- Find main `.tex` file in extracted contents

### Step 2: Inventory the project

Before converting, scan the source to understand what we're working with:
- Main `.tex` file and all `\input`/`\include` targets
- `.bib` file(s) — from `\bibliography{...}` or `\addbibresource{...}`
- Image files referenced by `\includegraphics{...}` — note their formats (PNG, JPEG, PDF, EPS, TikZ)
- Custom macros in the preamble (`\newcommand`, `\DeclareMathOperator`, etc.)

### Step 3: Convert with Pandoc

```bash
pandoc main.tex \
  --from latex \
  --to markdown \
  --citeproc \
  --bibliography=refs.bib \
  --resource-path=<project-root>:<figure-dirs> \
  --wrap=none \
  --markdown-headings=atx \
  -o output.md
```

Key decisions:
- `--wrap=none`: don't rewrap lines
- `--markdown-headings=atx`: `#` style headings
- `--citeproc`: resolve citations against .bib files
- If no `.bib` file found, skip `--citeproc` and `--bibliography`

### Step 4: Handle images

For each `\includegraphics` reference:
- **PNG/JPEG**: copy to output directory
- **PDF figures**: convert to PNG via `pdftoppm -png -r 300 fig.pdf fig` (or `sips` as fallback)
- **EPS**: convert via `pdftoppm` after `epstopdf`, or note as unresolved
- **TikZ/PGFPlots** (inline code, no file): flag as `<!-- TikZ figure: see LaTeX source -->`
- Update image paths in the markdown to point to the copies

### Step 5: Light cleanup

This is NOT the heavy PDF cleanup. Claude reads the output directly (no sub-agent) and fixes:
- Pandoc artifacts: unconverted theorem/proof environments, stray `\label{}`/`\ref{}` commands
- Formatting: ensure section headings are clean, math blocks are properly fenced
- Any raw LaTeX that Pandoc didn't convert (usually minor)

No need to verify against a source document — the LaTeX IS the source.

### Step 6: Output

Write to `references/<name>/<name>.md` in the target project, same structure as `convert-paper`.

For arXiv papers: derive the name from the metadata (authors + year + keyword from title).
For local papers: use the directory name or let the user specify.

## What we're NOT doing

- Page markers: LaTeX markdown has section headings, which are better navigation. The summarize skill can use section references.
- Heavy cleanup sub-agents: unnecessary — source is authoritative
- Compiling the LaTeX: we don't need the PDF (unless extracting TikZ figures, which we defer)
- Custom Pandoc filters: keep it simple with stock Pandoc

## Dependencies

- `pandoc` (3.9 installed via Homebrew)
- `pdftoppm` (from poppler, installed via Homebrew)
- `curl` (for arXiv downloads)
- `tar` (for extraction)

## Files to create

- `castle-adamant/skills/convert-tex-paper/SKILL.md`
- Symlink to `~/.claude/skills/convert-tex-paper/SKILL.md`
