---
description: Check the proofs in an econometrics or statistics paper. Dispatches parallel sub-agents to verify individual proofs, then synthesizes a structured report.
---

# Check Proofs

Verify the proofs in an econometrics or statistics paper. This is a sophisticated first-pass check — the kind of careful reading a knowledgeable referee would do. It catches gaps, missing assumptions, algebraic errors, and logical non-sequiturs. It is not formal verification.

## Prerequisites

The user will specify a paper directory (e.g., `references/Teicher1963/`). The directory must contain:

- A full `.md` file (from `convert-paper` or `convert-tex-paper`)
- A `SUMMARY.md` (from `summarize-econometrics-paper`)

If either is missing, tell the user which skill to run first (`/convert-paper` or `/convert-tex-paper`, then `/summarize-econometrics-paper`) and stop.

Optional: full `.md` files of cited papers in sibling `references/` directories (for sketch proof comparison).

## Phase 1: Map proofs and external dependencies (orchestrator)

Read the full `.md` file and `SUMMARY.md`. Produce a proof inventory.

### 1a. Build the proof inventory

For every result that has a proof (theorems, propositions, lemmas — no triage, check them all):

- **Result statement** (from SUMMARY.md, verified against full text)
- **Proof location** (page/section references from the `<!-- p.N -->` markers)
- **Proof type**: full / sketch / "similar to X" / omitted
- **Assumptions invoked**
- **Internal dependencies** (earlier results used in the proof)
- **External dependencies**:
  - Standard results (CLT, DCT, Slutsky, etc.) — no paper needed
  - Specific cited results — check availability

### 1b. Check external paper availability

Glob for `references/**/SUMMARY.md` and full `.md` texts in sibling directories. For each cited external result, record whether the source paper is available.

### 1c. Detect missing online appendix

Many econometrics papers defer all or most proofs to a supplemental online appendix that is published separately. After building the proof inventory, check whether the paper has results whose proofs are missing from the markdown. Signs of a missing appendix:

- Multiple results are listed as **omitted** or reference an "online appendix," "supplemental materials," "web appendix," or similar
- The paper explicitly mentions a companion document containing proofs
- Results have proof types like "see Appendix S" or "proof in supplementary materials"

If this pattern is detected, report it to the user before proceeding:
- List which results have proofs deferred to an appendix
- Note that the appendix was likely not included in the original conversion
- Suggest: locate the appendix PDF/TeX and run `/convert-paper` or `/convert-tex-paper` on it, then re-run `/check-proofs` — or proceed with only the proofs available in the main text

### 1d. Report to user before proceeding

Tell the user:
- Number of proofs to check
- List of results and their proof types
- Any missing online appendix (from 1c above)
- Missing external papers and which proofs they affect
- Ask: proceed with what's available, or wait?

Wait for the user's confirmation before continuing to Phase 2.

## Phase 2: First-round proof verification (parallel sub-agents)

Launch **one sub-agent per proof** in parallel using the Agent tool. Each agent receives a carefully constructed prompt with everything it needs.

### What each sub-agent receives

- **Result statement** being proved
- **Full proof text** extracted from the markdown (include generous context — the full section if needed)
- **Assumptions**: full statements from the paper, taken as given
- **Internal dependencies**: statements only, with the note "Assume this result is true — it is verified separately"
- **External results** (if available): full statements extracted from cited papers' markdown files
- **External results** (if unavailable): flagged as "This result is cited but the source paper is not available"

### Sub-agent instructions

Include these instructions in each sub-agent prompt:

```
Work through every logical step of the proof. For each step:
- Does it follow from the previous step?
- Are assumptions correctly invoked?
- Is the algebra/math correct?
- Are there unstated assumptions being used?

When the proof says "it is easy to show that X" or "by a straightforward calculation" or similar — do NOT try to fill in the gap yourself. Flag it as an **implicit step** with the specific claim that needs verification.

For sketch proofs referencing another paper: if that paper is available, compare the original proof with the current setting. Check whether the argument actually transfers — are the assumptions compatible? Does the same logic apply? Flag any differences. If the paper is not available, flag as "cannot verify without [paper]."

Return a structured verdict:

**Verdict**: one of:
- **Correct**: every explicit step follows
- **Correct with minor issues**: typos, notation slips, but argument is sound
- **Gap**: a step doesn't follow without additional argument
- **Error**: a step appears wrong
- **Cannot fully verify**: relies on unavailable external result or opaque sketch

**Details**: explanation of any issues found, step by step

**Implicit steps flagged**: list of "easy to show" claims, each with:
- The specific claim made
- The page reference
- The surrounding context

Do not write any files — return your report as text.
```

### Sub-agent prompt template

```
You are verifying a proof from an econometrics/statistics paper.

## Result to verify
[RESULT STATEMENT]

## Proof
[FULL PROOF TEXT FROM MARKDOWN]

## Assumptions (take as given)
[FULL ASSUMPTION STATEMENTS]

## Internal dependencies (assume true — verified separately)
[STATEMENTS OF EARLIER RESULTS USED]

## External results
[AVAILABLE: full statements; UNAVAILABLE: flagged]

## Instructions
[INSTRUCTIONS FROM ABOVE]
```

## Phase 3: Second-round verification of implicit steps (parallel sub-agents)

Collect all implicit steps flagged in Phase 2. If there are none, skip to Phase 4.

For each implicit step, launch a targeted sub-agent with:

- The specific claim: "The proof asserts that X follows easily from Y"
- The surrounding context (what came before and after in the proof)
- The relevant assumptions and definitions

### Sub-agent instructions for implicit steps

```
Verify whether this claim is actually true. Return one of:

- **Confirmed**: show why it follows (brief argument)
- **Non-trivial**: it requires substantive argument that the authors omitted — describe what's needed
- **Incorrect**: it doesn't follow — explain why

Do not write any files — return your report as text.
```

## Phase 4: Synthesis (orchestrator)

Collect all verdicts from both rounds. Write `PROOF-CHECK.md` as a sibling to `SUMMARY.md` in the paper's directory.

### Output format

```markdown
# Proof Check: [Author(s)] ([Year])

## Summary
- N proofs checked
- M correct, K with issues
- J implicit steps verified in second round: X confirmed, Y non-trivial, Z incorrect
- External dependencies: A available, B missing

## Per-Result Verdicts

### [Result type] [N]: [Name/description] (p.N)
**Verdict**: [verdict]
**Implicit steps**: [count] flagged, [count] confirmed / non-trivial / incorrect
**Details**: [explanation of any issues, step by step]

[Repeat for each result]

## Implicit Step Details

[Full second-round results for all "easy to show" claims, grouped by proof]

### [Result] — Implicit step 1 (p.N)
**Claim**: "[quoted claim from proof]"
**Verdict**: Confirmed / Non-trivial / Incorrect
**Argument**: [brief explanation]

[Repeat for each implicit step]

## Missing External Papers
- [Author (Year)]: needed for [Result] — consider running /convert-paper or /convert-tex-paper

## Recommendations
- [actionable suggestions for the reader/referee]
```

### Synthesis rules

- Every verdict must cite specific steps and page references
- Group implicit step details by the proof they came from
- Recommendations should be concrete: "Theorem 2, step 3 needs an additional argument showing X" not "some steps could be clearer"
- If all proofs check out, say so clearly — a clean report is useful information

## Step 5: Report

Tell the user:
- The proof check has been written to `PROOF-CHECK.md`
- A brief summary of findings (how many correct, how many issues)
- Highlight any errors or gaps that need attention
- Note any proofs that couldn't be fully verified and why
- Invite the user to review and iterate
