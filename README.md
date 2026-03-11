# castle-adamant

Paper-writing tools for Claude Code.

*Named for Castle Adamant in Gilbert & Sullivan's Princess Ida, the fortified women's university where Lady Blanche, Professor of Abstract Science, lectures on "The Is, the Might Be, and the Must."*

## Prerequisites

- [uv](https://docs.astral.sh/uv/) for Python package management
- Python 3.10+

## Installation

Clone the repo, then install the CLI tools:

```bash
uv tool install /path/to/castle-adamant
```

This makes `convert-paper` available globally.

To update after pulling changes:

```bash
uv tool install --force /path/to/castle-adamant
```

## Usage

### convert-paper

Converts an academic PDF to annotated markdown with `<!-- p.N -->` page markers. The PDF can live anywhere on your machine.

```bash
# Convert a PDF, output alongside the original
convert-paper ~/Desktop/Smith2024.pdf

# Convert a PDF into your paper repo's references directory
convert-paper ~/Downloads/Jones2023.pdf -o references/converted/
```

Output is placed in a subdirectory named after the PDF:

```
references/converted/
└── Jones2023/
    ├── Jones2023.md          # Annotated markdown with page markers
    ├── _page_3_Figure_1.jpeg # Extracted figures
    └── ...
```

The markdown includes:
- Full paper text with LaTeX equations preserved
- `<!-- p.N -->` comments marking page boundaries (matching PDF page numbers)
- Extracted images referenced inline
- Cross-reference anchors for citations

### Claude Code skill

For use with Claude Code, copy `skills/convert-paper/convert-paper.md` into your paper repo's `.claude/skills/` directory. The skill orchestrates conversion plus an LLM cleanup pass that heals mid-sentence page breaks, fixes degraded math notation, and cleans table artifacts.

## Status

The PDF conversion pipeline (`convert-paper`) is working. Other tools are in planning.

## Vision

A collection of small, composable skills for Claude Code that help with academic paper writing. Not a monolithic "review my paper" button — focused tools that each do one thing well.

### Available tools

**PDF pipeline:**
- `convert-paper` — Convert academic PDFs to annotated markdown with page markers

### Planned tools

- Query converted papers for specific information with page references
- Notation consistency checker
- Derivation/proof verifier
- Exposition reviewer
- Referee comment response helper

## License

TBD
