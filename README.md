# Castle Adamant

Tools for writing academic papers and talks in [Claude Code](https://docs.anthropic.com/en/docs/claude-code).

*(Named for Castle Adamant in Gilbert & Sullivan's [Princess Ida](https://en.wikipedia.org/wiki/Princess_Ida).)*

Skills are slash commands that orchestrate multi-step workflows — converting and summarizing papers, checking proofs, and capturing context from meetings and handwritten notes you'll want to refer back to while writing. They run inside Claude Code and use sub-agents for parallelism.

## Skills

### Paper pipeline

These skills form a pipeline. Run them in order on any paper.

| Skill | What it does |
|---|---|
| `/convert-paper` | PDF → markdown (uses [marker-pdf](https://github.com/VikParuchuri/marker) or [MinerU](https://github.com/opendatalab/MinerU) via `--backend`), then an LLM cleanup pass |
| `/convert-tex-paper` | LaTeX or arXiv ID → markdown via Pandoc. Resolves citations from `.bib` or `.bbl` files |
| `/summarize-paper` | Classifies paper type (econometrics, applied, theory) and dispatches to the right summarizer |
| `/summarize-econometrics-paper` | 4 parallel sub-agents extract overview, results, examples, and literature context → `SUMMARY.md` (theory/methods papers) |
| `/summarize-applied-paper` | 4 parallel sub-agents extract overview, research design, results, and context → `SUMMARY.md` (applied papers) |
| `/summarize-theory-paper` | 4 parallel sub-agents extract overview, model, results with intuition, and context → `SUMMARY.md` (economic theory papers) |
| `/check-proofs` | Parallel sub-agents verify each proof step-by-step, a second round checks implicit steps → `PROOF-CHECK.md` |
| `/synthesize-papers` | Synthesize multiple paper summaries into a comparative literature review (optionally focused on a specific question) → `SYNTHESIS.md` |

### Independent perspectives

| Skill | What it does |
|---|---|
| `/second-opinion` | Independent review of Claude's work via [OpenAI Codex](https://github.com/openai/codex), with steelmanning sub-agents to counter creator bias |
| `/fresh-eyes` | Step back from a stuck problem — extract what you've learned, surface hidden assumptions, and get a fresh perspective from clean-context sub-agents |

Use after any skill to verify its output: `/second-opinion check my proof verification of Teicher 1963`

### Advisor feedback

Isaiah Andrews (MIT) and Jesse Shapiro (Harvard) have each published a guide describing how they advise PhD students, written so that a language model can follow it. These skills execute those guides and verify the resulting feedback. The guides are not stored in this repository; `scripts/fetch-advisors.sh` downloads them from the authors' own pages.

| Skill | What it does |
|---|---|
| `/advisor-feedback` | Run one advisor's guide over a draft, deck, abstract, or draft response to referees → `ADVISOR-FEEDBACK.md` |
| `/advisor-panel` | Run both guides in parallel, blind to each other, then sort into agreements, open judgment calls, and points unique to one reviewer → `ADVISOR-PANEL.md` |
| `/advisor-ask` | Ask a research or career question — what to work on next, whether to submit, which audience and venue — and get a short reply |

Installing also makes Andrews's own skill available on its own, as `/research-feedback-ia`, exactly as he distributes it.

Every page reference, quotation, number, and citation in the output is checked against the source with Grep and Read before you see it. Anything that fails the check is deleted. Run `/convert-paper` or `/convert-tex-paper` first so that page anchors can be verified mechanically. See [`docs/advisors.md`](docs/advisors.md) for provenance, what each guide covers, and where these skills fail.

### Meetings & notes

For capturing context — meetings and handwritten notes — to refer back to (or have Claude refer back to) while writing.

| Skill | What it does |
|---|---|
| `/zoom-summary` | Transcribe a Zoom recording with local [whisper.cpp](https://github.com/ggerganov/whisper.cpp), flag off-topic tangents, summarize into meeting notes |
| `/transcribe-notes` | Faithfully transcribe handwritten note PDFs (e.g. GoodNotes) into markdown or Quarto, without embellishing the author's material |

### Interface design

| Skill | What it does |
|---|---|
| `ui-restraint` | Applies Taylor Finley's [LLM UI Smells & How to Avoid Them](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb), a catalog of the design tics LLMs leave in interfaces, whenever Claude builds or restyles one, and runs its checklist as an audit pass before the work is reported finished. Also runs on request as an audit of an existing interface. |

The guide is not stored in this repository. `scripts/fetch-ui-smells.sh` downloads its latest revision into `skills/ui-restraint/upstream/` (gitignored), falling back to [a fork](https://gist.github.com/fditraglia/1f50d7ac58a7e3cf2e6f7e9334508f30) if the original is unavailable.

### In progress

- `improve-slides` — academic-talks corpus (synthesis of advice + author's own views) collected as substrate for a future skill that critiques slide decks. See `skills/improve-slides/`.

### Planned

- Query converted papers for specific information with page references
- Notation consistency checker

(Exposition review and help with a response to referees are both covered by `/advisor-feedback`.)

## Prerequisites

### Required for all skills

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code)

### Paper pipeline

- **Python 3.10+** and [uv](https://docs.astral.sh/uv/)
- **Pandoc** — for LaTeX conversion (`brew install pandoc`)
- **Poppler** — for PDF figure conversion (`brew install poppler`, provides `pdftoppm`)
- **MinerU** (optional) — alternative PDF converter, better on old/scanned papers and equations. Install separately: `uv tool install "mineru[all]"`. Uses GPU on Apple Silicon via MLX.

### Cross-model verification

- **OpenAI Codex CLI** — `codex` must be installed and authenticated. See the [Codex CLI repo](https://github.com/openai/codex) for setup.

### Advisor feedback

- **`curl` and `unzip`**, and network access, to run `scripts/fetch-advisors.sh`. The advisor style guides are hosted on the authors' own faculty pages and are not distributed with this repo. See [`docs/advisors.md`](docs/advisors.md).

### Zoom transcription

- **ffmpeg** — for audio conversion (`brew install ffmpeg`)
- **whisper.cpp** — built from source with the large-v2 model and Silero VAD model. See the [whisper.cpp README](https://github.com/ggerganov/whisper.cpp) for build instructions. The skill expects:
  - `~/whisper.cpp/build/bin/whisper-cli`
  - `~/whisper.cpp/models/ggml-large-v2.bin`
  - `~/whisper.cpp/models/for-tests-silero-v6.2.0-ggml.bin`

  Update the paths in `skills/zoom-summary/SKILL.md` if your setup differs.

## Setup

```bash
# Clone the repo
git clone https://github.com/fditraglia/castle-adamant.git
cd castle-adamant

# Install the Python CLI tools (convert-paper, resolve-bbl-citations)
uv tool install .

# Download the third-party advisor style guides (optional, for the advisor-* skills)
bash scripts/fetch-advisors.sh

# Download the LLM UI Smells guide (for the ui-restraint skill)
bash scripts/fetch-ui-smells.sh

# Install all skills as global Claude Code slash commands
bash scripts/install-skills.sh
```

To update after pulling changes:

```bash
uv tool install --force .
bash scripts/fetch-advisors.sh
bash scripts/fetch-ui-smells.sh
bash scripts/install-skills.sh
```

Re-run `fetch-advisors.sh` periodically. Both advisors describe their guide as a work in progress and expect to revise it.

After running the install script, restart Claude Code (close and reopen the window in VS Code, or restart the CLI) to pick up new skills.

## Usage

Inside any project with Claude Code:

```
/convert-paper ~/Downloads/Smith2024.pdf
/convert-paper ~/Downloads/OldScan1963.pdf --backend mineru
/convert-tex-paper 2301.00001
/summarize-paper references/Smith2024/
/check-proofs references/Smith2024/
/second-opinion check my summary of Smith 2024
/zoom-summary
/advisor-feedback references/my-draft/draft.md
/advisor-panel slides/jmp-talk.pdf
/advisor-ask should I post this to arXiv before the conference deadline?
```

Papers are stored in `references/<name>/` with the converted markdown, summary, and proof check as siblings:

```
references/<name>/
├── <name>.md
├── SUMMARY.md
└── PROOF-CHECK.md
```

## Customization

If you fork this repo:

- **Skill files** (`skills/<name>/SKILL.md`) contain the full prompts and instructions. Edit them to change behavior.
- **`CLAUDE.md`** is project-level context for Claude Code. Update it to reflect your conventions.
- **whisper.cpp paths** in `skills/zoom-summary/SKILL.md` are hardcoded to `~/whisper.cpp/` — update if yours is elsewhere.

## License

MIT
