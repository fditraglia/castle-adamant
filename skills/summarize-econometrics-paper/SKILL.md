---
description: Produce a structured summary of an econometrics or statistics paper from its converted markdown file.
---

# Summarize Econometrics Paper

Produce a structured `SUMMARY.md` for an econometrics or statistics paper. The input is a converted `.md` file (with `<!-- p.N -->` page markers) produced by the `convert-paper` skill.

The user will specify the path to the `.md` file. If they give a directory, glob for the `.md` file inside it (excluding `SUMMARY.md`).

## How to read the paper

These principles guide how the sub-agents approach the paper:

- Simulations and applications illuminate the theory — note what the DGP/application reveals about assumptions and when the method works
- Simplify notation where possible without losing precision — state theorems clearly, use simpler notation when it helps, but stay technically accurate
- Separate core assumptions from regularity conditions
- Skeptically evaluate whether asymptotics are validated by finite-sample evidence
- Understand the logical structure: which assumptions drive which results

## Step 1: Dispatch four sub-agents in parallel

Launch four sub-agents using the Agent tool. Each reads the **full** `.md` file and extracts one specific aspect, with `(p.N)` page references throughout. All four run in parallel.

### Agent 1: Overview

Extract:
- Authors, year, journal, title, full citation
- Paper type: pure theory / methods + application / computational / etc.
- A 2-3 sentence plain-language description of the contribution — more precise than the abstract
- Page references to introduction and conclusion

Return a structured report with these fields.

### Agent 2: Key Results

For each major theorem, proposition, or lemma:
- State the result in **simplified notation** (fewer covariates, concrete special cases where helpful)
- Identify **core assumptions** that drive the result vs. regularity conditions
- Give a plain-language interpretation
- Show the logical dependency: which assumptions → which results

If the paper has empirical findings rather than theorems, extract the main specification results.

Return `(p.N)` references for every result. Show the assumption→result dependency structure clearly.

### Agent 3: Examples (Simulations + Applications)

Extract:
- **Simulation study**: DGP, estimators compared, sample sizes, whether finite-sample results match asymptotic predictions, what the simulation reveals about when the method works vs. breaks down
- **Empirical application**: setting, data, specification, what results show about practical value
- Explicitly note **what the DGP/application reveals about the assumptions** — e.g., "The DGP satisfies assumptions 1-3 but varies assumption 4, showing that..."

If the paper has **neither** simulation nor application, report this explicitly — it means asymptotics are untested, which is informative.

Return `(p.N)` references.

### Agent 4: Literature Positioning (Skeptical)

Extract:
- The **3-5 papers this one truly builds on** — real intellectual precursors, not polite citations
- What this paper claims is new relative to those
- Gaps or omissions in the literature discussion
- Claims about novelty or positioning that should be verified against the cited papers
- Use consistent **Author (Year)** references so downstream agents can cross-reference across summaries

Return `(p.N)` references to the introduction and related work sections.

### Sub-agent prompt template

When launching each sub-agent, structure the prompt as:

```
You are extracting [ASPECT] from an econometrics/statistics paper.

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

1. **Write an overview paragraph** that captures the gist — what the paper does and why it matters. Plain language, no math.

2. **Compile the detailed sections** from the agent reports. The technical content (results, assumptions) is the core — give it the space it needs.

3. **Connect simulations/applications to theory** where relevant — e.g., "Theorem 2 requires assumption X; the simulation (p.8) shows this matters most when N < 200."

4. **Omit sections that are empty.** If there's no simulation, don't include an empty "Simulations and Applications" section. If notation is standard, omit the Notation section.

5. **Ensure (p.N) references throughout.**

6. **Length scales with content.** A 5-page theory note: 300-500 words. A 40-page methods paper with simulations and application: 800-1200 words. Use bullet points for results and assumptions, prose for overview and literature context, math where precision requires it.

### Output format

Write `SUMMARY.md` as a sibling to the input `.md` file:

```markdown
# [Author(s)] ([Year]): [Short title]

**Full citation**: [Authors, title, journal, volume, pages]
**Type**: [Pure theory | Methods + application | Computational | etc.]

## Overview

[A short paragraph. What does this paper do, and why does it matter?
Plain language, no math.]

## Results and Assumptions

[For each major result:
- Statement (with math where needed, simplified notation)
- Core assumptions that drive it (not regularity conditions)
- Plain-language interpretation
Where simulations/applications illuminate results, note the connection.
(p.N) references for every result.]

## Simulations and Applications

[Only if the paper has these. DGP details, comparisons,
finite-sample performance, empirical findings.
Omit this entire section for pure theory papers.]

## Literature Context

[3-5 true precursors with Author (Year) references.
Claimed contribution. Gaps or claims worth verifying.
(p.N) references.]

## Notation

[Only if non-standard notation is worth recording. Omit if standard.]

## Index

[Page-referenced pointers to sections of the full text.
How Claude decides which pages to read when it needs more detail.]
- Introduction and motivation (p.1)
- Main assumptions (p.3)
- Theorem 1: consistency (p.4-5)
- ...
```

## Step 3: Verify attributions against the source

Before reporting to the user, verify every specific attribution in the draft `SUMMARY.md` against the source `.md` file. **Use Grep and Read directly — do NOT delegate this to a sub-agent.** Agents have the same hallucination tendency that created the errors you are checking for. Deterministic text search is the only reliable check.

For each of the following in the draft summary:

1. **Page references `(p.N)`**: Grep the source for `<!-- p.N -->` and Read the surrounding content (~30 lines after the marker). Verify that the claimed material actually appears near that page marker. If the content is on a different page, fix the reference. If it doesn't appear at all, remove the claim.

2. **Specific numbers** (coefficients, sample sizes, percentages, test statistics, simulation parameters): Grep the source for each number. If a grep returns no match, **try Read on the claimed page area before concluding it's fabricated** — grep can miss matches in long lines or due to formatting differences. If the number doesn't appear anywhere in the source and isn't a straightforward derivation from numbers that do appear, remove it.

3. **Named theorems, propositions, lemmas, or assumptions**: Grep for the name or number. Verify the stated content matches what the paper actually says.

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
claim" is any factual assertion, theorem statement, characterization of
assumptions, or statement about what the paper does or does not address.
For each claim, record:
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
  (e.g., "establishes" vs. "shows under assumptions 1-3")
- UNDERSTATED: the summary downplays a finding the paper emphasizes
- MISCHARACTERIZED: the summary describes the result or assumption incorrectly
- HEDGING DROPPED: the paper qualifies or hedges a claim that the summary
  presents as unqualified
- UNSUPPORTED: the claim cannot be found in the source paper

For every non-ACCURATE verdict, you MUST provide:
- The exact quote from the summary
- The exact quote from the source paper (or note that no matching passage
  was found)
- A brief explanation of the discrepancy

Pay special attention to:
- Theorem statements: does the summary state the result correctly? Are the
  required assumptions listed accurately?
- Assumption characterizations: does the summary correctly distinguish core
  assumptions from regularity conditions? Does it misattribute which
  assumptions drive which results?
- Simulation claims: are DGP details, sample sizes, and performance
  comparisons reported accurately?
- Novelty claims: does the summary accurately represent what the paper
  claims is new relative to prior work?
- Asymptotic vs. finite-sample: does the summary conflate asymptotic
  results with finite-sample guarantees?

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
- Any areas where the sub-agents flagged uncertainty (e.g., unclear notation, missing citation details)
- Invite the user to review and iterate
