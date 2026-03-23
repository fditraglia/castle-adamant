---
description: Step back from a stuck problem. Extract what you've learned, surface hidden assumptions, and get a fresh perspective from clean-context sub-agents.
---

# Fresh Eyes

When you're stuck — going in circles, doubling down on a failing approach, or buried in details — this skill forces a structured reset. It extracts the valuable information from the current conversation and sends it to sub-agents with clean context, who can see the problem without anchoring bias.

This is NOT a quality check on finished work (use `second-opinion` for that). This is a strategic intervention to change direction mid-task.

## When to use

The user invokes `/fresh-eyes` when they notice Claude is:

- Repeating the same failing approach with minor variations
- Deep in debugging minutiae without questioning the overall strategy
- Working around problems that might indicate wrong assumptions
- Accumulating complexity that suggests the approach itself is wrong

## Arguments

`$ARGUMENTS` is an optional description of what feels stuck or wrong. Examples:

- `we keep hitting MPS errors trying to run this model`
- `the data parsing keeps breaking on edge cases`
- `this test configuration has been failing for 30 minutes`

If empty, proceed directly to self-interrogation — the conversation history is the input.

## Instructions

### Step 1: Self-interrogation

Before spawning any sub-agents, answer ALL of the following questions in writing. Be honest and specific — the quality of the reset depends on this extraction. Write the answers under a **Situation Assessment** heading.

1. **Goal**: What are we actually trying to accomplish? (Not "fix this error" — the real end goal.)
2. **Approach**: What strategy/approach have we been pursuing?
3. **Attempts**: What specific things have been tried? (Brief list, not detailed logs.)
4. **Surprises**: What did we encounter that we didn't expect? What surprised us?
5. **Learned facts**: What concrete facts do we now know that we didn't know at the start? (e.g., "this package doesn't support feature X", "the data files have inconsistent delimiters", "the server returns 403 for this endpoint")
6. **Assumptions**: What are we assuming? List everything, including things that seem obvious. For each, note whether we have direct evidence or are just assuming. Consider:
   - Assumptions about the tools/packages we're using
   - Assumptions about the data/environment/system
   - Assumptions about what the error means
   - Assumptions about what approach will work
   - Assumptions about what we can't change
7. **Dismissed options**: What alternatives have we considered and rejected? Why did we reject them? Were those reasons based on evidence or assumption?
8. **Emotional anchors**: What are we most reluctant to give up or reconsider? (A package choice, an architectural decision, a diagnosis of the problem.) This is often where the real blocker hides.

### Step 2: Fresh-eyes sub-agent

Spawn a single sub-agent using the Agent tool. Its prompt must include ONLY the following — do NOT paste conversation history, error logs, or stack traces:

> You are providing a fresh perspective on a problem that someone has been stuck on. You have no prior context — only the structured summary below. Your job is to think about this problem as if encountering it for the first time.
>
> **Goal:** [from step 1.1]
>
> **Current approach:** [from step 1.2]
>
> **What's been tried:** [from step 1.3]
>
> **Surprising findings:** [from step 1.4]
>
> **Known facts:** [from step 1.5]
>
> **Assumptions being made:** [from step 1.6]
>
> **Dismissed alternatives:** [from step 1.7]
>
> **What they're most reluctant to reconsider:** [from step 1.8]
>
> ---
>
> Now analyze this situation:
>
> 1. **Assumption audit**: Which assumptions lack direct evidence? Which might be wrong? Pay special attention to the ones marked as "obvious" — those are the most dangerous.
>
> 2. **Approach critique**: Is the overall approach sound given the known facts? Or do the surprises and failures suggest a fundamentally different approach? Would a senior engineer, hearing this summary for the first time, pursue the same strategy?
>
> 3. **Dismissed alternatives revisited**: Were any alternatives rejected for reasons that the learned facts now undermine? Sometimes an option was dismissed based on an assumption that has since been falsified.
>
> 4. **What hasn't been tried**: What's the simplest possible thing that could shed light on the real problem? Not the most sophisticated — the simplest. Think: "What's the smallest experiment that would confirm or rule out the most uncertain assumption?"
>
> 5. **Reframe**: If you had to explain this problem to a colleague in two sentences and suggest a starting point, what would you say? Do not reference the failed attempts — just the goal and what's now known.
>
> 6. **Recommended next step**: One concrete, specific action to take next. Not a plan — a single step.

### Step 3: Assumption-checking sub-agents (parallel)

From the self-interrogation (step 1.6) and the fresh-eyes analysis (step 2), identify the 2-4 most questionable assumptions — the ones most likely to be wrong and most consequential if wrong.

For each, spawn a sub-agent in parallel. Each agent's prompt:

> Investigate whether the following assumption is actually true:
>
> **Assumption:** [the assumption]
>
> **Context:** [one sentence of context about what we're trying to do]
>
> Search the codebase, read documentation, check package versions, read error messages — whatever is relevant. Report:
>
> - **Verdict**: Confirmed / Refuted / Uncertain
> - **Evidence**: What specifically did you check? What did you find?
> - **Implication**: If this assumption is wrong, what changes?

### Step 4: Synthesis

Under a **Fresh Perspective** heading, synthesize the findings:

1. **What the fresh-eyes agent recommended** — their reframe and suggested next step
2. **Assumption check results** — which assumptions held, which didn't, what that means
3. **Recommended path forward** — a concrete, actionable plan of 1-3 steps, informed by all of the above

Do NOT default to "continue what we were doing but with a tweak." The whole point of this skill is to enable genuine course correction. If the evidence supports a completely different approach, say so clearly.

### Step 5: Ask the user

Present the synthesis and ask the user whether they want to:

- **Adopt** the new approach
- **Adapt** — take specific insights but modify the recommendation
- **Continue** the current approach with specific adjustments

Do not proceed until the user decides.

## Rules

- Do NOT skip the self-interrogation. It is tempting to jump straight to a sub-agent, but the structured extraction is where hidden assumptions surface.
- Do NOT send raw conversation context to sub-agents. The whole point is clean context. Send only the distilled summary.
- Do NOT treat this as a formality. If the self-interrogation reveals the approach is fine and you just need to keep debugging, say so — but be genuinely open to the possibility that it doesn't.
- The fresh-eyes sub-agent should have `subagent_type: "research"` or similar read-only posture — it should think, not act.
- This skill produces no file artifacts. It's a conversation intervention.
