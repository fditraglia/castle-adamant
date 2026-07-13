---
description: Convert an academic PDF to clean, annotated markdown, then clean up formatting issues.
---

# Convert Paper

Convert an academic PDF to clean, searchable markdown.

## Step 1: Convert PDF to markdown

Run the `convert-paper` CLI tool (installed via `uv tool install` from castle-adamant). The PDF can be anywhere on the machine — use the full path.

```bash
convert-paper <PDF_PATH> -o <OUTPUT_DIR>
convert-paper <PDF_PATH> -o <OUTPUT_DIR> --backend mineru
```

**Convert ONE PDF at a time — never run conversions concurrently.** Both backends are GPU/compute-heavy and the machine has a single GPU; running two at once will overload it. When given multiple PDFs, convert the first to completion (including cleanup, or at least until the CLI exits), then start the next. Do NOT background conversions to parallelize them.

### Backend choice

Two backends are available. The distinction is pipeline type — a vision-language model (mineru) versus a lightweight OCR/layout pipeline (marker) — NOT "equation-heavy versus not." The guidance below is grounded in the benchmarks in `castle-adamant/benchmarks/README.md` (findings of 2026-03-23 and 2026-07-06); consult that file before changing this section.

- **marker** (default) — a lightweight OCR/layout pipeline (surya models via PyTorch). Good on modern PDFs with embedded text; on hard scans it garbles unusual glyphs and can silently drop content (the 2026-03 benchmark lost a whole equation), which a cleanup agent cannot recover. Runtime scales with page count and the number of detected text regions, so long or proof-dense papers (60+ pages) can take 30+ minutes — this is normal, not a hang. Emits `<!-- p.N -->` page markers (see note below).
- **mineru** — a vision-language-model pipeline (MLX on Apple Silicon); faster than marker in the benchmarks. Near-perfect prose OCR even on hard scans, but NOT a faithful transcript: its language-model prior silently corrects some of the source's typos while preserving others, and it structurally breaks dense displayed equations. Outputs HTML tables and fragments multi-panel figures — recoverable by the cleanup agent. Does not emit page markers. Installed separately: `uv tool install "mineru[all]"`.

Conversions must still be serialized (see the one-at-a-time rule above) regardless of backend.

How to choose:

- **Clean, modern, digitally typeset PDF**: either backend works, equations included; marker gives page markers and markdown tables, mineru gives throughput.
- **Old, scanned, degraded, or typographically hostile PDF**: mineru — but the 2026-07-06 benchmark found no single channel trustworthy on hard scans, so have the cleanup sub-agent verify dense displayed equations and any flagged ambiguities against the page images (Read the PDF pages) rather than trusting the transcript.
- **When exact faithfulness to the source text matters** (historical or typescript material): treat the page images as ground truth for every disputed token, since mineru silently normalizes some author errors.

**Page markers are a minor marker-only side effect, not a reason to choose marker.** Only weight them if the user specifically needs page-level citations back to the source PDF; otherwise ignore them in the decision. (When a paper is converted with mineru, there simply are no `<!-- p.N -->` markers — that's fine, and Step 2a below does not apply.)

### Output

- If the user specifies an output directory, use it.
- If not, default to `references/` in the current project.
- The tool creates a subdirectory named after the PDF (e.g., `references/Smith2024/Smith2024.md`).

Tell the user the conversion is running — it takes a few minutes per paper (longer on first run when models are downloaded).

**If Marker crashes with an MPS/PyTorch error** (e.g., surya layout model hitting an out-of-bounds error on Apple Silicon GPU): this is a sporadic issue, not a problem with the PDF. Wait a moment and retry. Do NOT fall back to reading the PDF directly — a retry almost always succeeds.

## Step 2: Clean up with a sub-agent

After conversion, launch a sub-agent to clean up the markdown. The sub-agent should:
- Read the converted `.md` file in full
- Scan for problems (garbled text, broken math, image artifacts, page-boundary breaks)
- Only consult the **original PDF** (using the Read tool with the `pages` parameter) for pages where something actually looks suspicious

Do NOT read through the PDF page-by-page. Most modern papers with embedded text convert cleanly and need minimal fixes. The PDF is a fallback for verifying specific passages, not a page-by-page comparison tool.

### 2a. Heal page-boundary paragraph breaks

Find cases where a paragraph is split across a `<!-- p.N -->` marker mid-sentence. Signs of a mid-sentence break:
- Text before the marker does NOT end with sentence-ending punctuation (`.`, `:`, `?`, `!`)
- Text after the marker does NOT start with a heading, list item, figure, table, or equation block

Fix by joining the text into one paragraph, moving the `<!-- p.N -->` marker to a natural paragraph boundary nearby.

### 2b. Fix degraded text and math notation

Compare the markdown against the PDF to find and fix:

- **Garbled fraktur/script letters**: OCR frequently mangles these (e.g., `5f` for 𝔉, `3C` for 𝔛, `ae` for 𝔎). Look for nonsensical short strings in mathematical context that don't match the PDF. Use consistent fraktur (`\mathfrak{}`) or script (`\mathcal{}`) notation throughout.
- **Mangled Greek letters and symbols**: e.g., `a` for α, `,uG` for μ_G, `E` for ∈
- **OCR line-break artifacts**: e.g., `dis tributions` for `distributions`, `one-dimen sional` for `one-dimensional`
- **Truncated text**: words or expressions cut off (e.g., `p(0 .` for `p (0 < p < 1)`)
- **Wrong footnote markers**: e.g., apostrophe `'` for superscript, `normal2` for `normal²`
- **Plain-text math that should be LaTeX**: subscripts, superscripts, Greek letters in mathematical context

**When the OCR is too garbled to reconstruct confidently**, even after consulting the PDF, mark the passage with `<!-- [OCR degraded — verify against original, p.N] -->`.

### 2c. Triage images

For each image reference (`![]()`) in the markdown, view the actual image file and classify it:

1. **Delete** — logos, decorations, publisher marks, page artifacts, watermarks. Remove the `![]()` reference from the markdown and delete the image file.

2. **Transcribe & delete** — equations, tables, or text that Marker extracted as an image instead of as markdown/LaTeX. Transcribe the content into the markdown (as LaTeX for equations, markdown table for tables), then delete the image file.

3. **Keep & describe** — substantive figures (plots, diagrams, charts, illustrations). Add descriptive alt text inside the brackets: `![Description of the figure](filename.jpeg)`. Keep the image file.

### 2d. Clean table artifacts

- Remove rows that are entirely stray dots (`· · ·` or `. . .`)
- Fix cells that contain only alignment artifacts
- Do NOT alter the substantive content of any table

### 2e. Rules

- Do NOT change the substance of any text — only fix formatting/encoding issues
- Do NOT add commentary or annotations beyond what Marker produced
- Do NOT remove the `<span id="...">` tags — they are cross-reference anchors
- Keep all `<!-- p.N -->` markers (move them if needed, but don't delete them)
- Be consistent with notation: if a symbol appears correctly on one page, use the same rendering for the garbled version on another page

## Step 3: Report

After cleanup, report:
- How many pages were converted
- A summary of fixes made (by category: text healing, math notation, page breaks, images)
- Image triage results: how many deleted (artifacts), transcribed (to LaTeX/markdown), kept (substantive figures)
- Any sections flagged as `<!-- [OCR degraded] -->` that need manual review
- Any other sections that look suspicious (e.g., complex multi-line equations, large tables)
