---
description: Synthesize multiple paper summaries into a comparative literature review. Optionally focused on a specific question.
---

# Synthesize Papers

Combine analyses from multiple papers into a structured literature synthesis. This is the multi-paper "step 3" — it takes individual paper summaries and produces a comparative analysis that surfaces themes, disagreements, methodological patterns, and intellectual genealogy.

## Arguments

`$ARGUMENTS` contains paper paths and an optional focus question. Examples:

- `references/PaperA references/PaperB references/PaperC`
- `references/PaperA references/PaperB -- How do these papers address the problem of weak instruments?`
- `references/*/` (glob for all paper directories)

The focus question, if present, follows a `--` separator. If no `--` is present, treat the entire argument as paper paths (general synthesis mode).

If `$ARGUMENTS` is empty, ask the user which papers to synthesize.

## Step 0: Resolve inputs

1. **Parse arguments**: Split on `--`. Everything before is paper paths; everything after is the focus question.
2. **Find summaries**: For each path, glob for `SUMMARY.md`. If a path is a directory, look for `SUMMARY.md` inside it. If a path is already a `SUMMARY.md`, use it directly.
3. **Check prerequisites**: If any directory lacks a `SUMMARY.md`, tell the user which papers need summarizing first (`/summarize-paper`) and stop.
4. **Detect output location**: Find the common parent directory of all input papers. `SYNTHESIS.md` will be written there.
5. **Report to user**: List the papers found, the focus question (if any), and the output path. Ask to confirm before proceeding.

## Step 1: Read all summaries and build corpus context

Read every `SUMMARY.md`. Build a **corpus manifest** — a compact table:

| # | Authors (Year) | Type | One-line description | Key contribution |
|---|---|---|---|---|

Also note **cross-references within the corpus**: if Paper A's Literature Context section cites Paper B and both are in the corpus, record this. These internal citations are valuable for the genealogy agent.

## Step 2: Dispatch four sub-agents in parallel

Launch four sub-agents using the Agent tool. Each receives:
- The full text of ALL summaries, concatenated with clear `---` separators
- The corpus manifest
- The cross-reference map
- The focus question (if any), or "No specific focus — perform a general comparative synthesis"

All four run in parallel.

### Agent 1: Thematic Synthesis

```
You are synthesizing themes across multiple academic paper summaries.

[CORPUS MANIFEST]

[ALL SUMMARIES]

Focus: [FOCUS QUESTION or "General synthesis — discover emergent themes"]

Cross-references within corpus: [CROSS-REFERENCE MAP]

Your task: Identify the major themes that emerge from reading these papers together.

If a focus question is provided:
- How does each paper address the question?
- What is the collective answer? Where do they agree?
- What aspects of the question do different papers illuminate?

If no focus question:
- What common themes, findings, or arguments appear across papers?
- What shared assumptions or frameworks do the papers use?
- Are there convergent findings from different approaches?

For every claim, cite the specific paper(s) as Author (Year).
Return a structured report. Do not write any files.
```

### Agent 2: Methodological Comparison

```
You are comparing the methodological approaches across multiple academic paper summaries.

[CORPUS MANIFEST]

[ALL SUMMARIES]

Focus: [FOCUS QUESTION or "General methodological comparison"]

Your task: Compare how these papers approach their questions methodologically.

Extract:
- **Methods used**: What estimation strategies, identification approaches, model types, or proof techniques does each paper use?
- **Data and settings**: How do data sources, sample characteristics, and institutional settings compare?
- **Methodological evolution**: If papers span multiple years, how have methods evolved?
- **Complementarities**: Which methodological approaches complement each other? What can we learn from one approach that we can't learn from another?
- **Limitations by method**: What are the inherent limitations of each approach, and do other papers in the corpus address those limitations?

If a focus question is provided, orient the comparison around methodological approaches to that question.

For every claim, cite the specific paper(s) as Author (Year).
Return a structured report. Do not write any files.
```

### Agent 3: Disagreements, Gaps, and Open Questions

```
You are identifying disagreements and gaps across multiple academic paper summaries.

[CORPUS MANIFEST]

[ALL SUMMARIES]

Focus: [FOCUS QUESTION or "General gap analysis"]

Cross-references within corpus: [CROSS-REFERENCE MAP]

Your task: Find where these papers disagree, what's missing, and what questions remain open.

Extract:
- **Contradictions**: Where do papers reach different conclusions? Are these real contradictions (same question, different answers) or apparent ones (different questions, different settings, different definitions)?
- **Unresolved debates**: What issues remain unsettled across the literature?
- **Gaps**: What topics or questions are conspicuously absent? What would a reader expect to find in this literature that isn't there?
- **Undermined claims**: Does evidence in one paper weaken claims made in another? Be specific.
- **Open questions**: What are the most important questions these papers collectively leave unanswered?

If a focus question is provided, orient the analysis around gaps and disagreements relevant to that question.

Be skeptical but fair. A disagreement is only worth flagging if it's substantive.

For every claim, cite the specific paper(s) as Author (Year).
Return a structured report. Do not write any files.
```

### Agent 4: Intellectual Genealogy

```
You are tracing the intellectual lineage across multiple academic paper summaries.

[CORPUS MANIFEST]

[ALL SUMMARIES]

Cross-references within corpus: [CROSS-REFERENCE MAP]

Focus: [FOCUS QUESTION or "General intellectual genealogy"]

Your task: Map how these papers relate to each other intellectually.

Extract:
- **Citation relationships within the corpus**: Which papers cite which? What do they take from each other?
- **Building blocks**: Which papers are foundational (others build on them) vs. incremental (extend a specific result)?
- **Logical progression**: What is the narrative arc? How has understanding of the topic evolved across these papers?
- **Schools of thought**: Are there distinct approaches or traditions? Do some papers cluster together methodologically or theoretically?
- **Influence and impact**: Which ideas from which papers have been most consequential for the others?

If the papers don't have strong internal citation relationships (e.g., they address different aspects of a broad topic), focus on how they collectively map the intellectual landscape.

For every claim, cite the specific paper(s) as Author (Year).
Return a structured report. Do not write any files.
```

## Step 3: Synthesize into SYNTHESIS.md

After all four agents return, read their reports and write `SYNTHESIS.md` in the common parent directory.

### Synthesis rules

1. **Write an overview** (2-3 paragraphs) that captures the big picture — what these papers collectively tell us. If there's a focus question, answer it here. Lead with the punchline.

2. **Compile the detailed sections** from sub-agent reports. Don't just concatenate — integrate. If the thematic agent and the disagreements agent both discuss the same finding, combine their perspectives.

3. **Every claim cites specific papers** as Author (Year). No vague "several papers find..."

4. **Omit sections that are empty.** If all papers agree and there are no real disagreements, drop that section. If the papers don't have enough temporal span for a genealogy narrative, abbreviate it.

5. **Adapt to corpus size:**
   - **2-4 papers**: More detailed per-paper comparisons. Can afford to discuss each paper's contribution individually.
   - **5-10 papers**: Balance per-paper detail with thematic grouping.
   - **10+ papers**: Focus on clusters and patterns. Group papers rather than discussing individually.

6. **Length scales with corpus size and complexity.** 3 simple papers: 600-800 words. 10 papers on a complex topic: 1500-2500 words.

### Output format

```markdown
# Literature Synthesis: [Topic derived from papers, or focus question]

**Papers analyzed**: N
**Focus**: [Focus question, or "General comparative synthesis"]
**Date**: [Current date]

## Overview

[2-3 paragraphs. The big picture — what do these papers collectively
tell us? If focus question, answer it. Lead with the punchline.
Author (Year) citations throughout.]

## Thematic Synthesis

[Major themes, areas of agreement, convergent findings.
If focus question: how each paper/group addresses it.
Author (Year) citations throughout.]

## Methodological Landscape

[How the papers approach their questions. Complementarities
and limitations of different approaches. Evolution over time
if applicable. Author (Year) citations throughout.]

## Disagreements and Gaps

[Where papers contradict, what's missing, open questions.
Omit if no substantive disagreements or gaps.]

## How the Literature Evolved

[Intellectual genealogy, who builds on whom, narrative arc.
Abbreviate if papers don't have strong internal relationships.]

## Paper Index

| Paper | Type | Key Contribution |
|---|---|---|
| Author (Year): Short title | Applied/Theory/Econometrics | One-sentence contribution |
| ... | ... | ... |
```

## Step 4: Report

Tell the user:
- `SYNTHESIS.md` has been written to [path]
- A brief highlight of the most interesting findings (key themes, notable disagreements, important gaps)
- Which sections were included/omitted and why
- Invite the user to review and iterate — especially to refine the focus question if they want a different angle

## Rules

- All summaries must be read in full by every sub-agent. The whole point is cross-paper analysis — skimming defeats the purpose.
- Sub-agents work from summaries, not full paper text. The summaries are the compressed representation. If more detail is needed, the user can ask for a follow-up that reads specific full texts.
- Use Author (Year) consistently across all sections for cross-referencing.
- If the corpus is large (15+ papers), warn the user that synthesis quality may degrade and suggest splitting into thematic groups.
