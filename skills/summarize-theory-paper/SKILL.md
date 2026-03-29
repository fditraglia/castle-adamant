---
description: Produce a structured summary of an economic theory paper (microtheory, theoretical macro, etc.) from its converted markdown file.
---

# Summarize Theory Paper

Produce a structured `SUMMARY.md` for an economic theory paper — microtheory, mechanism design, contract theory, game theory, theoretical macro, etc. The input is a converted `.md` file (with `<!-- p.N -->` page markers) produced by the `convert-paper` or `convert-tex-paper` skill.

The user will specify the path to the `.md` file. If they give a directory, glob for the `.md` file inside it (excluding `SUMMARY.md`).

## How to read the paper

These principles guide how the sub-agents approach the paper:

- The model is the paper — if the summary doesn't convey the setup clearly, it's useless
- Intuition matters as much as theorem statements: *why* does the result hold? What is the economic mechanism?
- Identify the driving assumptions — which modeling choices generate the main results vs. which are technical convenience?
- Examples and special cases often reveal the core logic better than the general result
- Note what the model can and cannot speak to — what phenomena does it capture, what does it abstract away from?

## Step 1: Dispatch four sub-agents in parallel

Launch four sub-agents using the Agent tool. Each reads the **full** `.md` file and extracts one specific aspect, with `(p.N)` page references throughout. All four run in parallel.

### Agent 1: Overview

Extract:
- Authors, year, journal, title, full citation
- **Research question**: what economic question does the paper address?
- **Answer**: the main insight or finding in plain language — one or two sentences
- **Theory type**: game theory / mechanism design / contract theory / auction theory / matching / general equilibrium / growth / search / dynamic contracting / other
- **Model class**: static / dynamic (finite horizon / infinite horizon), partial equilibrium / general equilibrium, complete / incomplete information
- A 2-3 sentence plain-language description of the contribution — more precise than the abstract
- Page references to introduction and conclusion

Return a structured report with these fields.

### Agent 2: Model

This is the most important agent. Extract the full model setup clearly and precisely:

- **Environment / primitives**: what is the economic setting?
- **Players / agents**: who are they? How many? Heterogeneous or homogeneous?
- **Preferences**: utility functions, objective functions, risk attitudes, discount factors
- **Technology / constraints**: production functions, budget constraints, resource constraints, feasibility
- **Information structure**: who knows what? Common knowledge assumptions, signal structures, belief formation
- **Timing / dynamics**: sequence of moves, when information is revealed, stage game structure. For dynamic models: finite or infinite horizon, state variables, laws of motion, recursive structure
- **Solution concept**: Nash equilibrium, subgame perfect, Bayesian Nash, perfect Bayesian, competitive equilibrium, mechanism design (direct revelation, incentive compatibility), etc.
- **Key modeling choices**: which assumptions are standard/conventional vs. non-standard? Which are driving the results? Note any that the authors highlight as novel or important.

Present the model in a way that a reader could reconstruct the setup without reading the paper. Use the paper's notation but define it clearly.

Return `(p.N)` references throughout.

### Agent 3: Results and Intuition

For each major result (theorems, propositions, characterizations, lemmas that carry economic content):

- **Statement**: what does the result say? Simplify notation where possible without losing precision.
- **Economic intuition**: *why* does this result hold? What is the mechanism? This is not a restatement of the theorem — it's the economic logic. E.g., "High types separate because the signaling cost is lower for them, so they can credibly distinguish themselves."
- **Type of result**: existence / uniqueness / characterization / comparative statics / welfare / efficiency / impossibility
- **Comparative statics**: how do equilibrium outcomes change with parameters? What are the key trade-offs?
- **Examples and special cases**: simple versions (2 players, 2 types, specific functional forms) that illustrate the general result. These often appear in separate sections or remarks — find them.
- **Numerical examples or calibrations**: if the paper includes quantitative illustrations (common in theoretical macro), note what they show about magnitudes and the model's empirical plausibility.

Do NOT just list theorem statements. The intuition is the core of the summary. If the paper's own intuition discussion is thin, note this explicitly.

Return `(p.N)` references for every result.

### Agent 4: Context

Extract:
- **Literature positioning** (skeptical):
  - The **3-5 papers this one truly builds on** — real intellectual precursors, not polite citations
  - What this paper claims is new relative to those — which assumption is relaxed, which case is generalized, which question is newly addressed?
  - What the new assumption or generalization buys: which results are new, which change qualitatively?
  - Gaps or omissions in the literature discussion
  - Use consistent **Author (Year)** references so downstream agents can cross-reference across summaries
- **Limitations and scope**:
  - What does the model abstract away from? What phenomena can't it address?
  - How sensitive are results to the specific modeling choices? (Does the paper discuss this?)
  - Are there extensions or open questions the authors mention?
- **Claims worth verifying**: assertions about novelty, comparisons to prior models, or claims about generality that should be checked against the cited papers

Return `(p.N)` references throughout.

### Sub-agent prompt template

When launching each sub-agent, structure the prompt as:

```
You are extracting [ASPECT] from an economic theory paper.

Read the full paper at: [PATH]

CRITICAL: Summarize ONLY what the paper itself says. Do not reference or
connect to the current project, the user's own research, referee debates,
or any context from CLAUDE.md. Do not add sections beyond those listed in
your instructions. Do not invent terminology the paper does not use. Do not
attribute claims, methods, or concepts to the paper unless they actually
appear in it. If you are unsure whether the paper discusses something,
re-read the relevant section — do not guess.

[SPECIFIC INSTRUCTIONS FROM ABOVE]

Return a structured report with (p.N) page references throughout.
Do not write any files — just return your report as text.
```

## Step 2: Synthesize

After all four agents return, read their reports and write `SUMMARY.md`.

### Synthesis rules

0. **No project contamination.** The summary must reflect only what the paper says. Do not reference the user's project, CLAUDE.md context, referee debates, or any external framing. Do not add sections beyond those in the output format below. Do not invent terminology or attribute claims the paper does not make. If a sub-agent report contains material that connects the paper to the current project or introduces terms/claims not in the paper, discard that material.

1. **Write an overview paragraph** that captures the gist — what economic question is addressed, what the model looks like at a high level, and what the main insight is. Plain language, no math.

2. **The model section is the foundation.** Give it the space it needs. A reader should understand the setup well enough to anticipate what kinds of results are possible.

3. **Pair every result with its intuition.** Never state a theorem without explaining why it holds. If the paper's own intuition is thin, say so — "The paper states this result without extensive discussion of the mechanism."

4. **Connect examples to general results** — e.g., "Proposition 2 characterizes the optimal contract in general. Example 1 (p.12) specializes to CARA utility and shows that the optimal contract is linear in this case."

5. **Omit sections that are empty.** If there are no numerical examples, don't include a section for them. If the model is static, don't discuss dynamics.

6. **Ensure (p.N) references throughout.**

7. **Length scales with content.** A short theory note with one model and one result: 400-600 words. A major theory paper with a complex model, multiple results, and examples: 1000-1500 words. Use prose for intuition and overview, bullet points for model primitives and result statements, math where precision requires it.

### Output format

Write `SUMMARY.md` as a sibling to the input `.md` file:

```markdown
# [Author(s)] ([Year]): [Short title]

**Full citation**: [Authors, title, journal, volume, pages]
**Type**: [Theory type — e.g., mechanism design, search model, etc.]
**Model**: [Static/Dynamic] [partial/general equilibrium], [complete/incomplete information]

## Overview

[A short paragraph. What economic question does this paper address?
What kind of model is it? What is the main insight?
Plain language, no math.]

## Model

[The full setup: environment, players, preferences, technology,
information, timing, solution concept. Clear enough to reconstruct
the setup without reading the paper.
Flag key modeling choices that drive results.
(p.N) references throughout.]

## Results

[For each major result:
- Statement (simplified where possible)
- Economic intuition — WHY does this hold?
- Comparative statics and key trade-offs
Examples and special cases that illuminate the general results.
Numerical illustrations if the paper has them.
(p.N) references for every result.]

## Literature Context

[3-5 true precursors with Author (Year) references.
What's new: which assumption relaxed, which case generalized?
What the generalization buys.
Limitations and scope of the model.
(p.N) references.]

## Index

[Page-referenced pointers to sections of the full text.
How Claude decides which pages to read when it needs more detail.]
- Introduction and motivation (p.1-2)
- Model setup (p.3-5)
- Main results (p.6-9)
- Examples (p.10-11)
- ...
```

## Step 3: Verify attributions against the source

Before reporting to the user, verify every specific attribution in the draft `SUMMARY.md` against the source `.md` file. **Use Grep and Read directly — do NOT delegate this to a sub-agent.** Agents have the same hallucination tendency that created the errors you are checking for. Deterministic text search is the only reliable check.

For each of the following in the draft summary:

1. **Page references `(p.N)`**: Grep the source for `<!-- p.N -->` and Read the surrounding content (~30 lines after the marker). Verify that the claimed material actually appears near that page marker. If the content is on a different page, fix the reference. If it doesn't appear at all, remove the claim.

2. **Specific numbers** (parameters, calibration values, numerical examples): Grep the source for each number. If a grep returns no match, **try Read on the claimed page area before concluding it's fabricated** — grep can miss matches in long lines or due to formatting differences. If the number doesn't appear anywhere in the source and isn't a straightforward derivation from numbers that do appear, remove it.

3. **Named theorems, propositions, lemmas, definitions, or assumptions**: Grep for the name or number. Verify the stated content matches what the paper actually says.

4. **Quoted or closely paraphrased passages**: Grep for distinctive phrases (3+ consecutive words). If no match, Read the claimed page area — grep may miss matches due to line length or whitespace. If the passage can't be found, rewrite based on what the source actually says.

**Strip anything that fails verification.** A shorter, accurate summary is worth more than a longer one with fabricated details. If stripping a claim leaves a gap, note the gap honestly rather than filling it with unverified material.

Update the `SUMMARY.md` file with all corrections before proceeding.

## Step 4: Adversarial verification

Launch a single sub-agent using the Agent tool. This agent's sole purpose is to find errors in the draft `SUMMARY.md` by checking every claim against the source. It is a skeptical reviewer, not a copyeditor.

The agent receives the paths to both files and the following prompt:

```
You are an adversarial fact-checker for an academic paper summary. Your job
is to find claims in the summary that misrepresent what the paper actually
says. You are looking for errors, not confirming the summary is correct.

Summary (post-verification draft): [PATH TO SUMMARY.md]
Source paper: [PATH TO SOURCE .md]

Read both files in full.

PHASE 1 — CLAIM EXTRACTION. Before checking anything, extract every
substantive claim from the summary into a numbered list. A "substantive
claim" is any factual assertion, model description, result characterization,
or statement about what the paper does or does not address. For each claim,
record:
  - Claim number
  - Exact quote from the summary
  - What it asserts (one sentence)
  - Claimed source location, if any (e.g., "(p.5)")

Do not skip claims that "look fine." Extract exhaustively. This list is your
audit trail.

PHASE 2 — VERIFICATION. Work through the numbered list one by one. For each
claim:

1. Grep the source .md for the key terms in the claim.
2. Read the matching passage in context (~30 lines around the match).
3. Judge whether the summary accurately represents the source.

Evaluate each claim using one of these verdicts:
- ACCURATE: the summary faithfully represents the source
- OVERSTATED: the summary makes a stronger claim than the paper supports
  (e.g., "proves" vs. "shows in a special case")
- UNDERSTATED: the summary downplays a finding the paper emphasizes
- MISCHARACTERIZED: the summary describes the model, result, or mechanism
  incorrectly
- HEDGING DROPPED: the paper qualifies or hedges a claim that the summary
  presents as unqualified
- UNSUPPORTED: the claim cannot be found in the source paper

For every non-ACCURATE verdict, you MUST provide:
- The exact quote from the summary
- The exact quote from the source paper (or note that no matching passage
  was found)
- A brief explanation of the discrepancy

Pay special attention to:
- Model setup: are players, preferences, information structure, and timing
  described correctly? Are key modeling choices accurately identified?
- Result statements: does the summary state theorems/propositions correctly?
  Are existence, uniqueness, and characterization results distinguished?
- Economic intuition: does the summary's explanation of *why* a result holds
  match the paper's own discussion? Or does it substitute a plausible-sounding
  but different mechanism?
- Comparative statics: are the directions and conditions reported accurately?
- Scope claims: does the summary accurately represent what the model can and
  cannot speak to?
- Novelty claims: does the summary accurately represent what the paper claims
  is new relative to prior work?

Report ONLY discrepancies. Do not list claims that check out — keep the
report focused and actionable. If everything checks out, say so in one
sentence.

Do not rewrite the summary. Do not write any files. Just return your report.
```

After the agent returns, read its report. For each discrepancy it found:
1. Verify the discrepancy is real by checking the quoted passages yourself with Grep/Read
2. If confirmed, fix the `SUMMARY.md`
3. If the adversarial agent itself appears to be wrong (e.g., it misread the source), disregard that finding

Note in the final report to the user what the adversarial check caught, if anything.

## Step 5: Report

Tell the user:
- The summary has been written to `SUMMARY.md`
- A brief note on what sections were included/omitted and why
- What the adversarial verification found and what was corrected (if anything)
- Any areas where the sub-agents flagged uncertainty (e.g., thin intuition, unclear modeling choices, complex notation)
- Invite the user to review and iterate
