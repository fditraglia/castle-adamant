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

## Findings (2026-07-06): direct vision transcription as a third contender

Tested on Rotemberg (1983), *Instrumental Variable Estimation of Misspecified Models* (MIT Sloan WP 1508-83) — a 52-page color scan of a single-sided typescript (every other page a blank cream verso; front/back matter is a library binding, MIT stamp, and date-due slip). 19 content pages. This run pits MinerU against **direct transcription by a Claude vision model reading the page images** — an option the March run never measured. Full-paper pass with both.

The headline: the tidy dichotomy "OCR is dumb-but-faithful, the LLM is fluent-but-confabulating" did not survive contact with the evidence. **Neither channel is faithful; both editorialize, in different and partly unpredictable ways.**

### Prose

MinerU transcribed the running prose almost perfectly — every word, across all 19 pages. But it silently *normalized* the author's typos on some lines and preserved them on others, with no visible rule:

- Silently corrected: "inplausible" → implausible, "erdogic" → ergodic, "explictly" → explicitly, "convariance" → covariance, "intrumental" → instrumental, "subdeteriminant" → subdeterminant, and the doubled "is is" collapsed to one "is".
- Left as printed: "arbitariness," "weighing" (for weighting), "homoskedascity," "Hausmann" (vs. "Hausman" elsewhere), "there are willing" (for they're).

So MinerU's neural OCR carries a language-model prior that quietly fixes roughly half the quirks. That is the *opposite* of a faithful channel, and worse than an honest one because you cannot predict which quirks survive. The vision model has the same tendency but was run under an explicit instruction to flag rather than fix, and to reproduce-and-annotate the author's errors — which made its edits visible instead of silent.

### Math

This is where the two separate sharply.

MinerU handled the *simple* displayed equations well — the 2×2 weighting-matrix form (9), the ratio (10), the recursion (11), the covariance expression and (14), and all the numeric equations (15), (16), the $1/0.71\,[\,2,-2.7;-2.7,4\,]$ matrix, $\phi=-1.17$ — numbers and structure correct.

It broke on the *dense* ones, the same way the March run predicted:
- Eq (7), the ratio for $\alpha$: numerator's second determinant dropped, fraction bar misplaced, summand determinants ejected outside the `\frac`. Unreconstructable.
- The $\hat\beta_i$ display: $\alpha$ turned into a superscript on the summation sign; $\beta$ exponent truncated to its first index.
- Eq (5): $\alpha$ mangled into the sum subscript.
- Symbol-level errors: $\hat\beta$ rendered as the digit "3" in (3); $\mu$ read as "u" in (12); on p.35 the second $\beta$ in $(\hat\beta-\beta)(\hat\beta-\beta)'$ acquired a hat, giving the nonsensical $(\hat\beta-\hat\beta)$.
- The symbol $\beta$ appears across the output as four different glyphs — β, B, 𝔅 (fraktur), and "3" — often on the same page.

The vision model kept all these structures intact and rendered $\beta$ consistently. Its cost: it *reconstructed* one genuinely defective source equation (eq (8), line 1, where the typescript itself is missing a $\beta$ and mis-strikes $X$ as $\varepsilon$) rather than reproducing the defect — but it flagged the reconstruction. MinerU reproduced that same defect verbatim and silently, which is more faithful but leaves a wrong-looking equation with no warning.

### Document-level context — the clearest vision win

Two readings turned on context a page-local OCR pass cannot see:
- Abstract: "nondegenerate **price** distributions" (MinerU) vs. "**prior** distributions" (vision). The glyph is a near coin-flip, but p.31 spells "prior distribution over $V_i$" in clean type — which MinerU *also* transcribed as "prior." MinerU thus contradicted itself across pages; the vision model used p.31 to resolve the abstract. "Prior" is correct.
- Eq (13) numerator: MinerU read the ambiguous "$(1-\mu/2)$"; the denominator prints $2(1+\mu/2)$ and the stated result $(\nu-\mu/2)/2\nu$ both force "$(1+\mu/2)$." The vision model corrected it by arithmetic consistency; MinerU took the literal glyph.

### The cross-validation dividend

Running *both* is worth more than the better of the two, because their disagreements localize the genuinely ambiguous spots. The "price/prior" split between the channels is itself the signal that flags that word. And where they *agree*, the source is confirmed: both independently read the "$W_{h,j_k}$" typo in eq (6) and both preserved the $\binom{m}{n}$ (rather than $\binom{m}{k}$) binomial, the Gantmacher 1959-in-body / 1954-in-refs mismatch, and the Fisher/Fischer spelling split — so those are real features of the source, not reading errors.

### Takeaway

For a hard scan: neither tool alone is trustworthy on its own. Best is the hybrid the `convert-paper` skill already implies — MinerU for the prose skeleton and simple math (fast, near-perfect on words), then a vision pass to (a) rebuild the dense displayed equations MinerU structurally breaks, (b) normalize the $\beta$ glyph zoo, and (c) resolve the flagged ambiguities against the images and the rest of the document. Run both channels on genuinely hard papers specifically to harvest their disagreements as an uncertainty map. Reserve MinerU-only for easy/clean/modern papers where the dense-math and context failures don't arise, and where its throughput advantage is decisive.

One caveat worth stating loudly: because MinerU silently corrects some typos and silently preserves others, its output cannot be treated as a faithful diplomatic transcript. If faithfulness to the exact source matters, the source images must remain the ground truth for any disputed token.
