# Verification Design: Grounding Agent Output Against Source Text

## The Problem

Sub-agents fabricate specific attributions — page references, numbers, quoted passages, worked examples — even when explicitly instructed not to. Prompt-level guardrails ("do not invent terminology," "do not attribute claims unless they appear") reduce but do not eliminate fabrication.

This was discovered in a real incident (2026-03-28): a sub-agent invented a "smoker worked example" with specific numbers and attributed it to Farhi & Gabaix p.4. The operator grepped for it, didn't find it, and removed it as fabricated — but the example turned out to be real. The grep had failed due to line truncation. Both failure modes (agent fabrication AND grep false negatives) are real threats to research integrity.

## Why This Matters Here

Castle Adamant's convert-paper pipeline produces full-text `.md` files with `<!-- p.N -->` page markers. This is a superpower: every claim about a paper can be verified against a greppable, readable source of truth. Not using it would be negligent.

## What the Literature Says

Key findings from the research on LLM hallucination in agentic systems (as of early 2026):

1. **Tool-grounded verification works.** Agents that search source documents to verify their own claims substantially reduce hallucination. The GeneAgent system (Nature Methods, 2025) uses a four-stage pipeline: generate claims, verify each against an authoritative database, correct hallucinations, produce final output. Our source `.md` files serve the same role as their biological databases.

2. **Multi-agent debate catches more than self-check.** A single agent checking its own work has the same hallucination tendency that produced the errors. A second agent with a *different objective* (find errors, not produce good output) catches errors through structured disagreement.

3. **Tool-calling hallucinations increase with tool count** but are minimal when the tool surface is small (just Grep and Read in our case).

4. **Claude Code already uses this pattern** for security scanning: each finding undergoes an adversarial verification pass where Claude attempts to disprove its own findings before presenting them.

### Key references

- GeneAgent: self-verification language agent for gene-set analysis using domain databases (Nature Methods, 2025) — https://www.nature.com/articles/s41592-025-02748-6
- Mitigating LLM Hallucinations Using a Multi-Agent Framework (Information, 2025) — https://www.mdpi.com/2078-2489/16/7/517
- LLM-based Agents Suffer from Hallucinations: A Survey (arXiv, 2025) — https://arxiv.org/html/2509.18970v1
- Claude Code Security: adversarial verification — https://www.anthropic.com/news/claude-code-security

## Current Implementation (as of 2026-03-29)

### Step 3: Deterministic verification

Added to all three summarize skills (applied, econometrics, theory). After synthesis, before reporting:

1. Grep every `(p.N)` reference and Read surrounding content to verify the claimed material appears there
2. Grep every specific number; if grep misses, Read the claimed page area (grep can fail on long lines)
3. Grep named theorems/equations/propositions
4. Grep distinctive phrases from quotes or close paraphrases
5. Strip anything that fails both grep and Read

**What this catches:** Fabricated specifics — wrong numbers, invented page references, nonexistent quotes.

**What this misses:** Mischaracterizations (real passage, wrong interpretation), dropped hedging ("modest evidence" becomes "demonstrates"), omissions framed as findings ("the paper does not address X" when it does).

## Planned: Adversarial Verification Agent

A single sub-agent that receives the draft `SUMMARY.md` and access to the source `.md`. Its sole objective is to find discrepancies. Crucially, it is instructed to **use Grep and Read for every claim it evaluates** — combining deterministic search with interpretive judgment.

For each substantive claim in the summary:
1. Grep the source to find the corresponding passage
2. Read it in context
3. Judge whether the summary accurately represents it
4. Report: verified / overstated / understated / mischaracterized / unsupported

This merges the deterministic and adversarial approaches into a single tool-grounded verification pass.

### Design considerations

- **Objective framing matters.** Ask "what's wrong?" not "does this look right?" — the latter biases toward confirmation.
- **False positives are cheap, false negatives are expensive.** An adversarial agent that flags a correct claim wastes 30 seconds of re-checking. A fabrication that reaches a paper wastes days and damages credibility.
- **Keep the tool surface small.** The adversarial agent needs only Grep and Read. More tools = more hallucination risk.
- **The adversarial agent should not rewrite.** Its job is to find and report problems, not fix them. The synthesizing agent (or the user) decides what to do with the findings.

### Open questions

- Should the adversarial step replace Step 3, or run after it? Running after means the adversarial agent sees a cleaner draft. Running instead means one pass instead of two.
- How to handle the adversarial agent's own potential hallucinations (false discrepancy reports)? Current thinking: require it to quote both the summary claim and the source passage so the user can judge.
- Should the adversarial agent's report be included in SUMMARY.md (e.g., as a verification appendix) or kept separate?

## Principle

An unverified attribution is a crack in the wall. Every skill that attributes specific content to a paper must include deterministic verification. Agents are good for reasoning and synthesis; they cannot be trusted on specific attributions without tool-grounded verification.
