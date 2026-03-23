# PDF-to-Markdown Benchmark

Compares PDF-to-markdown converters (Marker, MinerU) using arXiv papers and
qualitative evaluation. The LaTeX source serves as a reference for what the
content *should* look like.

## Setup

Marker and MinerU have conflicting Pillow requirements and cannot share a
Python environment. Marker is installed as a project dependency; MinerU is
installed as an isolated CLI tool:

```bash
# MinerU (isolated install — downloads models on first run, ~several GB)
uv tool install "mineru[all]"

# Verify
mineru --version
```

MinerU auto-detects Apple Silicon and uses the MLX engine for GPU acceleration.
No manual configuration needed.

## Running

```bash
# Run both converters on all papers in papers.toml
uv run python benchmarks/run_benchmark.py

# Run on a single paper
uv run python benchmarks/run_benchmark.py --paper 2403.14385

# Run only one converter
uv run python benchmarks/run_benchmark.py --converters marker
uv run python benchmarks/run_benchmark.py --converters mineru
```

Results are saved to `benchmarks/results/` (gitignored). For each paper, you
get `ground-truth.md`, `marker.md`, and `mineru.md` side by side.

## Automated metrics (caveat)

The script computes text similarity and equation fidelity scores, but these
measure closeness to Pandoc's LaTeX-to-markdown output — not to the actual
paper content. Different formatting choices (whitespace, LaTeX notation) get
penalized even when the content is correct. **Use the scores for rough
comparison only; qualitative evaluation of the outputs is more reliable.**

## Findings (2026-03-23)

Tested on Teicher (1963) — a scanned paper with fraktur math — and Fuhr et al.
(2403.14385) — a modern 67-page paper with tables and figures.

### Speed

| Paper | Marker | MinerU |
|---|---|---|
| Fuhr et al. (67 pages) | 345s | 249s |
| Teicher (6 pages) | 93s | ~150s (incl. model load) |

MinerU uses Apple GPU via MLX; Marker runs CPU-only (surya MPS fallback).

### Equations & OCR (Teicher 1963 — hard case)

- **MinerU**: consistent fraktur (`\mathfrak{}`), near-perfect prose OCR.
  Systematic but fixable issues: spaced text in display math (`\text{f o r a l l}`).
- **Marker**: inconsistent fraktur (sometimes correct, sometimes OCR garbage).
  Equation (13) completely lost. Silently dropped `c_i` coefficients in one equation.

### Tables (Fuhr et al.)

- **Marker**: markdown tables. Simple tables correct. Math-in-tables (Table 4)
  badly broken — superscripts fragmented, summation unreadable.
- **MinerU**: HTML tables. Simple tables correct. Math-in-tables imperfect but
  recognizable.

### Figures (Fuhr et al.)

- **Marker**: all 21 figures kept as single images with correct captions.
- **MinerU**: fragments multi-panel figures into separate images. Stray axis
  label text leaks between panels.

### Key takeaway

MinerU's failure modes (spaced text, figure fragmentation) are recoverable by
an LLM cleanup agent. Marker's failure modes (silently missing content, garbled
OCR) are harder to recover from. MinerU gives the cleanup agent better raw
material to work with — especially on old or scanned papers.

## Test corpus

Defined in `papers.toml`. Currently includes 4 arXiv papers covering
math-heavy econometrics, applied empirical, dense theory, and mixed styles.
The Teicher (1963) paper was tested manually (not in papers.toml — it's a
JSTOR scan, not on arXiv).
