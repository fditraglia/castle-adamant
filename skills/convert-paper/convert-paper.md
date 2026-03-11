---
description: Convert an academic PDF to annotated markdown with page markers, then clean up formatting issues.
---

# Convert Paper

Convert an academic PDF to clean, searchable markdown with page markers.

## Step 1: Convert with Marker

Run the `convert-paper` CLI tool (installed via `uv tool install` from castle-adamant). The PDF can be anywhere on the machine — use the full path.

```bash
convert-paper <PDF_PATH> -o <OUTPUT_DIR>
```

- If the user specifies an output directory, use it.
- If not, default to `references/converted/` in the current project.
- The tool creates a subdirectory named after the PDF (e.g., `references/converted/Smith2024/Smith2024.md`).

Tell the user the conversion is running — it takes a few minutes per paper (longer on first run when Marker's models are downloaded).

## Step 2: Clean up with a sub-agent

After conversion, launch a sub-agent to clean up the markdown. The sub-agent should read the converted `.md` file and fix these specific issues:

### 2a. Heal page-boundary paragraph breaks

Find cases where a paragraph is split across a `<!-- p.N -->` marker mid-sentence. Signs of a mid-sentence break:
- Text before the marker does NOT end with sentence-ending punctuation (`.`, `:`, `?`, `!`)
- Text after the marker does NOT start with a heading, list item, figure, table, or equation block

Fix by joining the text into one paragraph, keeping the `<!-- p.N -->` marker on its own line between them.

### 2b. Fix degraded math notation

Find plain-text mathematical symbols that should be LaTeX. Common patterns:
- Greek letters as unicode or plain text (e.g., `α₀` → `$\alpha_0$`)
- Subscripts/superscripts outside math mode (e.g., `p*` → `$p^*$` when in mathematical context)

**Only fix these when they appear in mathematical context.** Do not convert plain-text references to variables when the author is using them in running prose (e.g., "the parameter β" is fine as `$\beta$` but "beta version" should not be touched).

### 2c. Clean table artifacts

- Remove rows that are entirely stray dots (`· · ·` or `. . .`)
- Fix cells that contain only alignment artifacts
- Do NOT alter the substantive content of any table

### 2d. Rules

- Do NOT change the substance of any text — only fix formatting/encoding issues
- Do NOT add commentary or annotations beyond what Marker produced
- Do NOT remove the `<span id="...">` tags — they are cross-reference anchors
- Keep all `<!-- p.N -->` markers
- Preserve all image references

## Step 3: Report

After cleanup, report:
- How many pages were converted
- How many fixes were made (by category)
- Any sections that look suspicious and may need manual review (e.g., complex multi-line equations, large tables)
