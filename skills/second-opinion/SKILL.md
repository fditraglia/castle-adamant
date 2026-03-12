---
description: Get an independent second opinion from OpenAI Codex on Claude's work, with steelmanning verification to counter creator bias.
---

# Second Opinion

Get an independent review of Claude's work from OpenAI Codex, then verify findings with steelmanning sub-agents to counter creator bias.

This is useful after any skill that produces an artifact — a summary, proof check, converted paper, or code changes. The value is in using a *different* model (GPT-based) that has genuinely different blind spots.

## Arguments

`$ARGUMENTS` is a natural-language description of what to check. Examples:

- `check my proof verification of Teicher 1963`
- `verify the summary of Haider & Stephens 2025 against the paper`
- `review the latest commit for bugs`
- `check the converted markdown of Smith2024 against the PDF`

If `$ARGUMENTS` is empty, ask the user what to review.

## Instructions

### Step 1: Determine scope

Parse the user's description to identify:

- **Work product**: the file(s) Claude produced (e.g., `SUMMARY.md`, `PROOF-CHECK.md`, a commit diff, a converted `.md`)
- **Reference material**: what to check against (e.g., the paper `.md`, a PDF, the codebase, a transcript)
- **Review focus**: what kinds of problems to look for

Use the description and the project structure to find the right files. For papers, look in `references/` for matching directories. For commits, use `git show HEAD`. If ambiguous, ask the user to clarify.

**Common patterns** (use these as guidance, not rigid rules):

| Work product | Likely reference | Review focus |
|---|---|---|
| `SUMMARY.md` | The paper `.md` in the same directory | Inaccuracies, omissions, misleading claims |
| `PROOF-CHECK.md` | The paper `.md` in the same directory | Missed errors, wrong verdicts, unsupported claims |
| Converted `.md` | The original PDF (if available) | OCR errors, missing content, garbled math |
| A commit | The codebase | Bugs, regressions, logic errors |
| Meeting notes | The transcript in the Zoom folder | Missed decisions, inaccurate summaries, lost action items |

### Step 2: Run Codex in the background

Construct a focused prompt and run Codex with read-only access:

```bash
codex exec -s read-only \
    "Review the following work product against the reference material.

Work product: [file paths]
Reference material: [file paths]
Review focus: [what to look for]

Read the files and report any substantive problems you find. For each issue:
- Quote the specific passage in the work product
- Explain what's wrong
- Point to the evidence in the reference material

Focus on accuracy and completeness. Ignore formatting and style."
```

Run this **in the background** (`run_in_background: true`).

If the Codex command fails (not installed, auth issue, etc.), report the error clearly and stop.

### Step 3: Build context while waiting

While Codex is running, read the work product and reference material yourself so you have full context for triage. Do not start triaging yet — wait for Codex to finish.

### Step 4: Present findings

When Codex returns, present the raw findings under a **Codex Review** heading. If Codex found no issues, report that and stop — no need for steelmanning.

### Step 5: Steelmanning verification (parallel sub-agents)

For each finding Codex raised, spawn a sub-agent using the Agent tool. Launch all agents **in parallel** (one per finding). Each agent's prompt must include:

- The exact Codex finding (quoted)
- The relevant file paths
- This instruction:

> Investigate whether this finding is a real problem. Read the actual files involved. **Your job is to steelman the finding** — look for evidence it's correct, not evidence it's wrong. If the finding identifies a genuine inaccuracy, omission, or error, say so clearly. If you believe it's wrong, explain specifically what you checked and why. Report with file paths and specific quotes.

Present each agent's conclusion under a **Verification** sub-heading within the Codex Review section.

### Step 6: Triage

Under a **Triage** heading, categorize each issue using both Codex's finding and the sub-agent's independent verification:

- **Act on** — genuine problem: inaccuracy, omission, error, or misleading claim
- **Disagree** — false positive or not applicable
- **Defer** — valid but out of scope or low priority

**Before marking any item "Disagree", you MUST provide concrete evidence:**

- The sub-agent must also have concluded the finding is not real — if the sub-agent confirmed the finding, do not disagree without explaining why the sub-agent was wrong
- Read the actual files involved — do not rely on assumptions about what the content "should" say
- State specifically what you verified (file, location, content) in your rationale

**If a finding is technically wrong but identifies something genuinely confusing or misleading, that is still actionable.** Content that misleads a competent reviewer will mislead future readers. "Technically correct but confusing" should be "Act on" with a clarity fix, not "Disagree."

For each item, give a one-sentence rationale backed by the evidence above.

### Step 7: Recommendations

If there are any "Act on" items, propose concrete fixes. Be specific — quote what should change and how.

## Rules

- Do not make any edits. This skill is read-only analysis.
- Treat Codex as a useful but fallible reviewer. It may flag things that are intentional choices or that reflect domain conventions it doesn't know. Check before agreeing.
- The sub-agent verification step exists because the code/content author has a natural bias toward dismissing findings about their own work. The sub-agents provide an independent perspective. **Do not skip this step**, even if findings seem obviously wrong.
- Do not write output to a file — report everything in the terminal. This is a one-shot check, not a persistent artifact.

## Dependencies

- **OpenAI Codex CLI** — `codex` must be installed and authenticated. See [Codex CLI docs](https://github.com/openai/codex) for setup.
