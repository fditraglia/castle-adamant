# Castle Adamant

Paper-writing tools for Claude Code.

## Project Structure

- `skills/<name>/SKILL.md` — Claude Code skills (must be named `SKILL.md` for slash-command discovery)
- `scripts/` — supporting Python scripts
- `plans/` — design docs and plans

## Skills

- `convert-paper` — PDF to markdown with page markers, then LLM cleanup sub-agent
- `summarize-paper` — dispatcher: classifies paper type and invokes the right summarizer
- `summarize-econometrics-paper` — 4 parallel sub-agents (overview, results, examples, literature) synthesized into `SUMMARY.md` (theory/methods papers)
- `summarize-applied-paper` — 4 parallel sub-agents (overview, research design, results, context) synthesized into `SUMMARY.md` (applied papers)
- `summarize-theory-paper` — 4 parallel sub-agents (overview, model, results/intuition, context) synthesized into `SUMMARY.md` (economic theory papers)
- `check-proofs` — parallel sub-agents verify each proof, second round checks implicit steps, synthesized into `PROOF-CHECK.md`
- `zoom-summary` — transcribe Zoom recording with local whisper.cpp, flag off-topic tangents, summarize into meeting notes
- `synthesize-papers` — 4 parallel sub-agents (themes, methods, disagreements, genealogy) synthesize multiple `SUMMARY.md` files into `SYNTHESIS.md`
- `second-opinion` — independent review of Claude's work via OpenAI Codex, with steelmanning sub-agents to counter creator bias
- `advisor-feedback` — run one published advisor style guide (Andrews or Shapiro) over an artifact, then verify every anchor and citation
- `advisor-panel` — both guides in parallel, blind to each other, merged into agreements / open judgment calls / unique points
- `advisor-ask` — short answers to research and career questions, using Shapiro's guide
- `ui-restraint` — applies Taylor Finley's "LLM UI Smells" gist as written when building or auditing an interface. The gist has no license: `scripts/fetch-ui-smells.sh` downloads it into `skills/ui-restraint/upstream/` (gitignored), falling back to a fork under fditraglia. Do not commit its text or add rules of our own to the wrapper.

## Third-party advisor style guides

The `advisor-*` skills execute style guides published by Isaiah Andrews (MIT) and Jesse Shapiro (Harvard). **That material is not in this repository.** Neither file is distributed under a license, and both authors expect to revise, so `scripts/fetch-advisors.sh` downloads them into `skills/_advisors/` (gitignored) and symlinks `~/.claude/advisors` for a stable path. Do not copy their text into the repository or commit it. Full explanation in `docs/advisors.md`.

Two things to know when editing these skills:

- The wrapper skills deliberately contain **no review rules of their own**. The rules belong to the advisors. A wrapper's job is preparing a greppable source, running the advisors' own optional sub-agent patterns, verifying output, and reporting provenance. Resist the urge to add review advice to a wrapper — put it in a new skill instead.
- Andrews's `SKILL.md` refers to `procedure.md` and `exemplars.md` by relative path, which is why `install-skills.sh` symlinks whole skill directories rather than a single `SKILL.md`.

Shapiro's guide asks for concrete literature pointers and reading lists, which is the single largest fabrication vector in the repo. Citations from these skills must be confirmed against the artifact's own bibliography or a web search, and deleted otherwise — never presented flagged as uncertain.

## Design Principle: Ground Truth Verification

Agents fabricate specific attributions — page references, numbers, quotes, worked examples — even when instructed not to. Prompt-level guardrails ("do not invent") reduce but do not eliminate this. The convert-paper pipeline gives us a superpower: the full text as a greppable `.md` file with `<!-- p.N -->` page markers.

**Every specific attribution must be verified with deterministic tools (Grep/Read), never by another agent.** An agent checking another agent's work has the same hallucination tendency. Only text search is reliable. Note: grep itself can fail on long lines or unusual formatting — if a grep returns no match, use Read on the claimed page area before concluding the claim is fabricated. The verification protocol is grep first, Read to confirm, remove only if both fail.

This applies to all skills that produce output containing specific claims about papers:
- The summarize skills have a mandatory verification step (Step 3) that greps every page reference, number, and named result against the source `.md` before finalizing.
- Any new skill that attributes specific content to a paper must include the same kind of deterministic verification pass.
- When working with papers interactively (outside skills), verify specific attributions with Grep/Read before presenting them to the user.

The name of this repo is Castle Adamant. The point is to make research solid as a rock. An unverified attribution is a crack in the wall.

## Known Limitation: Project Context Leaks into Sub-agents

Sub-agents launched via the Agent tool inherit the calling project's CLAUDE.md. For summarization skills, this means sub-agents see whatever project-specific context is in CLAUDE.md — referee debates, terminology, research goals — and may "helpfully" connect the paper being summarized to that context, fabricating claims or inventing terminology. The summarize skills have prompt-level guardrails against this, but there is currently no way to launch an agent without project context. Be mindful of what goes into CLAUDE.md in projects that use these skills: research-specific details (e.g., "we're arguing X with referee 2") are the primary contamination vector. If contamination reappears, strengthen the guardrails in the sub-agent prompt template and synthesis rules in the affected SKILL.md files.

## PDF Conversion Backends

- **Marker** (default) — installed as a project dependency. Uses surya for OCR (CPU-only on Mac, MPS doesn't help). Good on modern PDFs with embedded text; struggles with old scanned papers and fraktur symbols.
- **MinerU** (alternative) — installed separately via `uv tool install "mineru[all]"`. Uses MLX on Apple Silicon for GPU acceleration. Better on equations, old papers, and OCR-heavy content. Outputs HTML tables (not markdown) and fragments multi-panel figures. See `benchmarks/README.md` for detailed comparison.

## Benchmarks

`benchmarks/` contains a test harness for comparing PDF converters. See `benchmarks/README.md` for setup, usage, and findings.

## Adding a new skill

1. Create `skills/<name>/SKILL.md`
2. Run `bash scripts/install-skills.sh` to symlink it globally
3. Restart Claude Code to pick it up

## Python

Uses `uv` for package management. CLI tools installed via `uv tool install .`.
