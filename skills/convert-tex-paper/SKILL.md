---
description: Convert a LaTeX paper to clean markdown. Accepts a local .tex file/directory or an arXiv ID.
---

# Convert TeX Paper

Convert a LaTeX paper to clean, searchable markdown. Two input modes:

- **Local**: path to a `.tex` file or a directory containing one
- **arXiv**: an arXiv ID (e.g., `2301.00001` or `2301.00001v2`)

Output goes to `references/` in the current project (or a user-specified directory), matching the same structure as `convert-paper`.

## Step 1: Acquire source

### If the user gives a local path

- If it's a `.tex` file, use its parent directory as the project root.
- If it's a directory, find the main `.tex` file — the one containing `\documentclass`. If there are multiple candidates, ask the user which one.

### If the user gives an arXiv ID

Acquire the source with **`arxiv-to-prompt`**, not a raw `curl`. It downloads the e-print and — crucially for multi-file, macro-heavy papers — flattens every `\input`/`\include` fragment into one file, expands custom `\newcommand` macros, and strips comments. This removes the two biggest failure modes of a raw `curl` + Pandoc pass: dropped `\input` fragments and unresolved custom commands. (It does NOT eliminate the Pandoc artifacts in Step 5 — those are inherent to Pandoc's LaTeX reader.)

Run it via `uv` (no manual install needed). This writes a single flattened `.tex` and leaves the extracted source alongside it (for the `.bib`/`.bbl` and any figures):

```bash
uv run --with arxiv-to-prompt python - "<ID>" <<'PY'
import sys
from pathlib import Path
from arxiv_to_prompt import process_latex_source
aid = sys.argv[1]
cache = Path(f"/tmp/arxiv-{aid}"); cache.mkdir(parents=True, exist_ok=True)
latex = process_latex_source(arxiv_id=aid, cache_dir=str(cache),
                             use_cache=False, keep_comments=False, expand_macros_flag=True)
(cache / f"{aid}.flat.tex").write_text(latex, encoding="utf-8")
print("flattened tex:", cache / f"{aid}.flat.tex")
src = next(d for d in cache.iterdir() if d.is_dir() and not d.name.startswith("."))
print("extracted source dir:", src)
PY
```

The flattened `<ID>.flat.tex` is what Pandoc consumes in Step 3 (no need to hunt for the main `.tex` — flattening already resolved it). The extracted source dir holds the original `.bib`/`.bbl` and figure files.

**Fallback** (only if `arxiv-to-prompt` errors on an unusual source layout): `mkdir -p /tmp/arxiv-<ID> && curl -L -o /tmp/arxiv-<ID>/source.tar.gz "https://arxiv.org/e-print/<ID>"`, then `tar xzf source.tar.gz`, and find the main `.tex` (the one with `\documentclass`).

For naming, also fetch metadata:

```bash
curl -s "https://export.arxiv.org/api/query?id_list=<ID>"
```

This returns Atom XML with title, authors, and year.

## Step 2: Inventory the project

Before converting, scan the LaTeX source to understand what we're working with. Read the main `.tex` file (or the flattened `<ID>.flat.tex` for arXiv sources) and report:

- All `\input{}`/`\include{}` targets
- Bibliography file(s) — look for `\bibliography{...}` or `\addbibresource{...}`
- Image references — grep for `\includegraphics` and note the file formats
- Whether there are TikZ/PGFPlots figures (inline code that generates images at compile time)

### Deterministic warning scan

Run this fixed scan over the source so the report flags the same categories every time, rather than relying on the eyeball pass above to catch them. Point it at the flattened `.tex` for arXiv sources, or the main `.tex` for local ones:

```bash
TEX=<flattened-or-main.tex>
grep -qE '\\begin\{tikzpicture\}|\\usepackage.*\{tikz\}' "$TEX" && echo "WARN: TikZ present (renders at compile time; no image file to copy)"
grep -q '\\includegraphics' "$TEX"                            && echo "WARN: \\includegraphics present (figures not inlined — handle in Step 4)"
grep -qE '\\begin\{algorithm\}|\\begin\{algorithmic\}'  "$TEX" && echo "WARN: algorithm environment present (Pandoc often drops these — check Step 5)"
```

Separately, note "no `.bib` or `.bbl` found" if the bibliography search in Step 3 turns up neither. Carry every warning raised here into the Step 7 report; each one corresponds to a downstream step that needs manual attention.

## Step 3: Convert with Pandoc

Build and run the Pandoc command:

```bash
pandoc <main.tex> \
  --from latex \
  --to markdown \
  --wrap=none \
  --markdown-headings=atx \
  [--citeproc --bibliography=<bib-file>] \
  --resource-path=<project-root>:<figure-dirs> \
  -o <output.md>
```

- **Local projects with a `.bib` file**: use `--citeproc` and `--bibliography` to resolve citations.
- **arXiv source (no `.bib`, only `.bbl`)**: do NOT use `--citeproc`. Instead, after Pandoc finishes, resolve citations with:
  ```bash
  resolve-bbl-citations <output.md> <paper.bbl>
  ```
  This parses the `.bbl` to extract key→author-year mappings and replaces raw `\cite`/`\citet`/`\citep` keys in the markdown. Handles both natbib and biblatex `.bbl` formats.
- Set `--resource-path` to include the project root and any subdirectories where images or input files live (e.g., `figures/`, `sections/`, `images/`).
- If there are multiple `.bib` files, pass each with a separate `--bibliography` flag.

## Step 4: Handle images

For each image referenced in the markdown:

- **PNG/JPEG**: copy to the output directory. Update the path in the markdown.
- **PDF figures**: convert to PNG using `pdftoppm -png -r 300 <file>.pdf <output-prefix>`, then reference the PNG. If `pdftoppm` fails, try `sips -s format png <file>.pdf --out <file>.png`.
- **EPS figures**: convert via `epstopdf` then `pdftoppm`, or flag as unresolved.
- **TikZ/PGFPlots** (no image file — code in the `.tex`): leave a note in the markdown: `<!-- TikZ figure: see LaTeX source for code -->`. Tell the user in the report.

## Step 5: Light cleanup

Read through the converted markdown and fix Pandoc conversion artifacts. This is a **quick scan**, not a page-by-page audit — the LaTeX source is authoritative, so there's no need to verify against a PDF.

Common Pandoc artifacts to fix:

- **Fenced div wrappers around theorem environments**: Pandoc wraps every custom `\newtheorem` environment in a `::: {#thm:name .thm}` fenced div block. This happens for every paper that uses `\newtheorem`. Remove the `:::` wrapper lines, keeping the bold label and content inside. Reformat as `**Theorem 1.** ...`, `**Proposition 2.** ...`, etc.
- **Proof environments**: ensure they start with **Proof.** and end clearly. Remove any `:::` div wrappers here too.
- **Cross-reference attribute suffixes**: Pandoc turns `\ref{...}` into verbose markdown links like `[1](#assump:model){reference-type="ref" reference="assump:model"}`. Strip the `{reference-type=... reference=...}` attribute suffix and simplify to just the display text (e.g., `1` or `Assumption 1`). **Caveat:** without a LaTeX compile pass, Pandoc cannot resolve numbers for `\eqref`/`\ref` targeting un-numbered equations or `enumerate` items, so the "display text" is the raw label itself (e.g. `\[eq:valid_iv\]`, `\[item:match_data\]`). Do NOT invent numbers — leave these as bare bracketed labels and note in the report that equation/item numbering was not resolvable.
- **Unresolved custom commands**: Custom LaTeX commands from `.sty` files or the preamble (e.g., `\indep`, `\E`, `\Var`) may pass through as raw LaTeX. Scan the preamble or any `.sty` files for `\newcommand`/`\DeclareMathOperator` definitions and check whether any survived unconverted in the output. Replace with their expansions.
- **Algorithm environments**: `algorithmic`, `algorithm2e` — Pandoc often drops these. If missing from the output, transcribe from the source as a code block or structured pseudocode.
- **Complex tables**: `threeparttable`, `tabular*`, `\multicolumn`-heavy layouts, and tables built from `\input` fragments frequently do NOT convert to clean markdown tables — they leak raw column specs like `@lcc cc c@ & &\`. Pandoc's LaTeX table support is limited. Reconstruct the table by hand from the source `.tex` if it is substantive; otherwise flag it in the report. Do NOT silently leave the mangled fragment as if it were the table.
- **Raw LaTeX blocks**: Pandoc sometimes wraps unconverted content in raw blocks. Check if these need manual conversion.
- **Unresolved citations**: After running Pandoc with `--citeproc`, check for unresolved citation keys — they show up as `(**key?**)` in the output. Report any to the user.

Do NOT:
- Rewrite or rephrase any text
- Add commentary
- Restructure sections

## Step 6: Name and place the output

Create the output directory following the project's naming convention:

- **arXiv papers**: derive from metadata — `<lastnames><year><keyword>` in lowercase, e.g., `haiderstephens2025misclassification`
- **Local papers**: use the source directory name, or ask the user

Output structure:
```
references/<name>/
├── <name>.md        (the converted markdown)
└── *.png / *.jpeg   (any images)
```

## Step 7: Report

Tell the user:
- Conversion complete, where the output is
- The warnings from the Step 2 scan (TikZ, `\includegraphics`, algorithm environments, missing bibliography), and how each was handled
- How citations were handled (resolved via `.bib` or left as-is)
- Any images that were converted (PDF→PNG) or flagged (TikZ)
- Any Pandoc artifacts that were fixed
- Any content that looks incomplete or suspicious (dropped algorithm blocks, unconverted environments)
