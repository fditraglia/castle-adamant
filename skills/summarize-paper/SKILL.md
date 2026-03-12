---
description: Summarize an academic paper by classifying its type and dispatching to the appropriate summarize skill.
---

# Summarize Paper

Classify a paper and dispatch to the right summarizer.

The user will specify the path to the `.md` file or its directory. If they give a directory, glob for the `.md` file inside it (excluding `SUMMARY.md`).

## Step 1: Classify

Read the first few pages of the paper (introduction, abstract if present). Classify it as one of:

- **Econometrics / statistics** — develops estimators, tests, or statistical methods; has theorems about consistency, asymptotic distributions, etc.
- **Applied** — uses data to answer an empirical question; has regression results, identification strategy, robustness checks
- **Theory** — builds an economic model (game theory, mechanism design, GE, macro theory, etc.); derives equilibrium properties, characterizations, comparative statics

## Step 2: Confirm

Tell the user your classification and which skill you'll use:

- Econometrics / statistics → `/summarize-econometrics-paper`
- Applied → `/summarize-applied-paper`
- Theory → `/summarize-theory-paper`

Ask: "Does this look right, or should I use a different one?"

If the user confirms (or doesn't object), proceed. If they correct you, use their choice.

## Step 3: Dispatch

Use the Skill tool to invoke the appropriate skill, passing the paper path as the argument.
