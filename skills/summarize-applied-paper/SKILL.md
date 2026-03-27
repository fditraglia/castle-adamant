---
description: Produce a structured summary of an applied economics paper from its converted markdown file.
---

# Summarize Applied Paper

Produce a structured `SUMMARY.md` for an applied economics paper. The input is a converted `.md` file (with `<!-- p.N -->` page markers) produced by the `convert-paper` or `convert-tex-paper` skill.

The user will specify the path to the `.md` file. If they give a directory, glob for the `.md` file inside it (excluding `SUMMARY.md`).

## How to read the paper

These principles guide how the sub-agents approach the paper:

- Read as a skeptical referee: what would you push back on?
- Focus on the identification strategy and whether it delivers what the authors claim
- Effect sizes and economic magnitudes matter as much as statistical significance
- Note what the authors acknowledge as limitations vs. what they don't address
- Pay attention to sample construction — who is included, who is excluded, and why

## Step 1: Dispatch four sub-agents in parallel

Launch four sub-agents using the Agent tool. Each reads the **full** `.md` file and extracts one specific aspect, with `(p.N)` page references throughout. All four run in parallel.

### Agent 1: Overview

Extract:
- Authors, year, journal, title, full citation
- **Research question**: what specific question does the paper answer?
- **Answer**: what is the punchline? State the main finding in one sentence.
- **Paper type**: causal / descriptive / predictive (forecasting)
- **Data type**: observational / experimental (RCT, field experiment, lab experiment, natural experiment)
- **Data structure**: cross-section / panel / time-series / repeated cross-section
- A 2-3 sentence plain-language description of the contribution — more precise than the abstract
- Authors' conclusions and policy implications (if any) — note whether the evidence supports the policy claims
- Page references to introduction and conclusion

Return a structured report with these fields.

### Agent 2: Research Design

Extract:
- **Data source**: where does the data come from? What is observed?
- **Sample**: size, time period, unit of observation, geographic scope
- **Sample construction**: how does the estimation sample get constructed from the raw data? What is excluded and why?
- **Key variables**: dependent variable, treatment / key regressor, main controls
- **Identification strategy** (if causal): what variation is exploited? What is the instrument / cutoff / discontinuity / treatment assignment mechanism?
- **Key specification**: the main estimating equation, stated clearly. Include fixed effects, clustering, and any sample restrictions.
- **Econometric methods**: primary estimation method (OLS, 2SLS, RDD, DiD, etc.) and any supporting methods (first stage, reduced form, matching, etc.)

If the paper is descriptive or predictive rather than causal, skip the identification strategy and focus on the statistical methods and how they address the research question.

Return `(p.N)` references throughout.

### Agent 3: Results

Extract:
- **Main results**: the central estimates with magnitudes, standard errors, and significance. Interpret the economic magnitude — is the effect large or small in context?
- **Key tables and figures**: which tables/figures contain the main results? What does each show?
- **Heterogeneity analysis**: for whom or where does the effect differ? Which subgroup analyses are most informative?
- **Robustness checks**: what alternative specifications, samples, or methods do the authors try? Do the results hold? Note any specifications where results weaken or change.
- **First stage / balance / pre-trends** (if applicable): report diagnostics relevant to the identification strategy (first-stage F-statistics for IV, balance tables for experiments, pre-trend tests for DiD, McCrary tests for RDD, etc.)

Return `(p.N)` references for every result. Include magnitudes, not just qualitative descriptions.

### Agent 4: Context and Credibility

Extract:
- **Threats to validity**:
  - Internal validity: selection, confounding, measurement error, attrition, SUTVA violations, weak instruments, or other concerns
  - External validity: how generalizable are the results beyond this sample/setting?
  - What do the authors acknowledge? What don't they address?
- **Literature positioning** (skeptical):
  - The **3-5 papers this one truly builds on** — real intellectual precursors, not polite citations
  - What this paper claims is new relative to those
  - Gaps or omissions in the literature discussion
  - Use consistent **Author (Year)** references so downstream agents can cross-reference across summaries
- **Claims worth verifying**: any assertions about novelty, magnitude comparisons to prior work, or policy implications that should be checked against the cited papers

Return `(p.N)` references throughout.

### Sub-agent prompt template

When launching each sub-agent, structure the prompt as:

```
You are extracting [ASPECT] from an applied economics paper.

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

1. **Write an overview paragraph** that captures the gist — what the paper asks, how it answers it, and what it finds. Plain language, lead with the punchline.

2. **Compile the detailed sections** from the agent reports. The research design and results are the core — give them the space they need.

3. **Connect threats to validity with the results** where relevant — e.g., "The main estimate is 0.15 (p.8), but the authors do not address potential confounding from X (noted on p.3), which could bias the estimate upward."

4. **Omit sections that are empty.** If it's a descriptive paper, don't include an identification strategy section. If there's no heterogeneity analysis, don't include one.

5. **Ensure (p.N) references throughout.**

6. **Length scales with content.** A short empirical note: 400-600 words. A major applied paper with extensive robustness: 800-1200 words. Use bullet points for results and specification details, prose for overview and context, tables for key estimates if helpful.

### Output format

Write `SUMMARY.md` as a sibling to the input `.md` file:

```markdown
# [Author(s)] ([Year]): [Short title]

**Full citation**: [Authors, title, journal, volume, pages]
**Type**: [Causal | Descriptive | Predictive]
**Data**: [Observational/Experimental] [cross-section/panel/etc.], N = [sample size], [time period]

## Overview

[A short paragraph. Research question, how it's answered, and the
main finding. Plain language, lead with the punchline.]

## Research Design

[Data source, sample construction, key variables.
Identification strategy (if causal) — what variation is exploited?
Main estimating equation / specification.
Econometric methods.
(p.N) references throughout.]

## Results

[Main estimates with magnitudes and interpretation.
Heterogeneity: for whom/where does the effect differ?
Robustness: do results hold under alternatives?
Diagnostics: first stage, balance, pre-trends as applicable.
(p.N) references for every result.]

## Credibility and Limitations

[Threats to internal and external validity.
What the authors acknowledge vs. what they don't.
Only include if there are substantive concerns or
noteworthy strengths to highlight.]

## Literature Context

[3-5 true precursors with Author (Year) references.
Claimed contribution. Gaps or claims worth verifying.
(p.N) references.]

## Index

[Page-referenced pointers to sections of the full text.
How Claude decides which pages to read when it needs more detail.]
- Introduction and research question (p.1-2)
- Data and sample construction (p.5-7)
- Main results (p.8-10, Tables 1-3)
- Robustness checks (p.11-13)
- ...
```

## Step 3: Report

Tell the user:
- The summary has been written to `SUMMARY.md`
- A brief note on what sections were included/omitted and why
- Any areas where the sub-agents flagged uncertainty (e.g., unclear identification, missing details)
- Invite the user to review and iterate
