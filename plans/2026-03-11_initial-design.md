# Initial Design — castle-adamant

**Date:** 2026-03-11
**Status:** Implemented

## Design Principles

1. **Small, focused tools.** Each skill does one thing well. A notation checker just checks notation. It doesn't also review your identification strategy.
2. **Composable.** You decide the order and combination. No baked-in orchestration.
3. **Portable.** Skills are self-contained — no hidden dependencies on agents or rules in another repo. Symlink into any paper repo's `.claude/skills/`.
4. **Verifiable.** Where possible, outputs include page/line references back to source material so you can check claims.

## First Project: PDF-to-Markdown Pipeline

### Problem

Referees/editors suggest 20 papers to cite. Reading all top-to-bottom is costly. Need a way to triage: convert to a searchable format, then query for specific information.

### Pipeline

1. **Convert:** Use [Marker](https://github.com/VikParuchuri/marker) (Python, runs locally) for PDF-to-markdown. No LLM during conversion — just text extraction and layout detection.
   - `--paginate_output` for page markers
   - JSON output includes polygon coordinates for exact positions
   - Marker is ~10x faster than Nougat, lower hallucination risk

2. **Verify:** Claude Code agents spot-check the conversion against the original PDF.
   - Focus on equations (most likely to be garbled)
   - Focus on tables (structure may break)
   - Don't re-read every page — targeted audit of suspicious content
   - Parallel agents for speed

3. **Annotate:** Produce clean `.md` with `<!-- p.N -->` page markers throughout.
   - Figures: describe, reference page, acknowledge it's a description
   - Tables: best-effort text, reference page, note "see original"
   - Equations: LaTeX, flagged if verification was uncertain

4. **Query:** Separate skill that reads the `.md` and answers questions.
   - "Do they discuss X?" → yes/no + explanation + page reference
   - Verifiable: user can check the cited page in the original PDF

5. **Context:** The `.md` files live in the paper repo (e.g., `references/converted/`) and serve as project context.
   - Enables cross-checking: "did I characterize Smith (2024) correctly?"

### LLM for Marker?

Considered three options for Marker's `--use_llm` flag:
- **Local model (Ollama):** Free, no API dependency, keeps data on machine. May be worse at LaTeX correction but worth testing.
- **Claude API (Haiku 4.5):** Cheap ($1/$5 per million tokens), likely better at math, targeted calls only (equations/tables not full pages). Marker has built-in Claude service.
- **Skip LLM, let Claude Code verify after:** Avoids double-processing but verification pass is heavier.

**Current leaning:** Start without `--use_llm` and test raw Marker output quality. If equations need help, experiment with both Haiku and a local model (e.g., Gemma 12B via Ollama) to compare quality and convenience. The verification pass by Claude Code agents handles remaining issues either way.

### Open Questions

- What's the right granularity for page markers? Every paragraph? Every section boundary? Every page boundary?
- How to handle multi-column layouts? (Common in journals)
- Should the query skill support fuzzy matching ("do they talk about something like X")?
- How to handle supplementary materials / appendices?
- What format for the converted files? Pure markdown? Markdown with YAML frontmatter (title, authors, year)?

## Future Skills (not yet designed)

- **Notation checker:** Scan multi-file LaTeX project, flag inconsistencies
- **Derivation verifier:** Check that math steps follow, flag gaps
- **Exposition reviewer:** Clarity, flow, redundancy, paragraph-level feedback
- **Referee response helper:** Map referee comments to paper sections, help draft responses

## Dependencies

- Python 3.10+
- PyTorch (for Marker)
- `pip install marker-pdf`
- Optionally: Anthropic API key (for Marker's LLM mode) or Ollama (for local models)

## Repo Structure (proposed)

```
castle-adamant/
├── README.md
├── plans/                  # Design docs
├── skills/                 # Claude Code skills (symlink targets)
│   ├── convert-paper/
│   ├── query-paper/
│   ├── notation-check/
│   └── ...
└── scripts/                # Supporting scripts (e.g., Marker wrapper)
```
