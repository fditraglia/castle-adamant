---
description: Get feedback on a paper draft, slide deck, or abstract from two advisor style guides at once, run blind to each other, then merged into agreements, disagreements, and unique points, with every claim verified.
---

# Advisor Panel

Run both advisor style guides over the same artifact, each blind to the other, then merge the two reviews without averaging them. Agreement between two independently derived styles is informative; so is disagreement, and neither survives being blended into a house voice.

This is the pattern Andrews's own guide recommends under "Independent second read," generalized from two model families to two advisors. Read `docs/advisors.md` first if you have not; it describes what each guide covers and where their scopes differ.

For one advisor, use `advisor-feedback`. For a question rather than an artifact, use `advisor-ask`.

## Step 0: Preflight

Both guides must be installed:

- `~/.claude/advisors/research-feedback-ia/` with `SKILL.md`, `procedure.md`, `exemplars.md`
- `~/.claude/advisors/shapiro/jesse.txt`

If either is missing, stop and tell the user to run `bash scripts/fetch-advisors.sh`. A panel with one advisor is `advisor-feedback`, not a panel.

## Step 1: Prepare a verifiable source

As in `advisor-feedback` Step 2. Prefer a converted `.md` file with `<!-- p.N -->` page markers so that anchors verify mechanically; offer to run `convert-paper` or `convert-tex-paper` first if only a PDF exists. If the user declines, say plainly in the final report that anchors are unverified.

Settle the intake questions once, before dispatch, so both reviewers work from the same brief: artifact type, stage, what feedback is wanted, and the audience the work is for. Pass the identical brief to both.

## Step 2: Dispatch two sub-agents in parallel, blind to each other

Launch both with the Agent tool in a single message so they run concurrently. Each receives one advisor's files, the artifact path, and the shared brief. Neither receives the other's prompt, output, or existence as anything more than the fact stated below.

Prompt template, with the advisor-specific parts substituted:

```
You are producing research feedback by executing a published advisor style
guide. Follow that guide exactly; it governs over your own review instincts.

Style guide: [PATH — for Andrews, all three files; for Shapiro, jesse.txt]
Artifact: [PATH]
Brief: [artifact type, stage, what feedback is wanted, intended audience]

Read the style guide in full. Read the artifact in full before writing any
comment. Then follow the guide's own procedure, including any self-audit it
specifies.

A second reviewer is working from a different style guide on the same
artifact. You will not see their feedback and they will not see yours. Do
not speculate about what they might say, do not hedge toward an imagined
consensus, and do not qualify a judgment because someone else might differ.
An independent read is only useful if it is actually independent.

Judge ONLY the artifact in front of you. Do not import context from
CLAUDE.md, the surrounding project, the user's other research, or any
referee debate. Do not connect this artifact to anything outside it. Do not
invent terminology, page numbers, quotations, or citations. If you cannot
verify something, say so rather than asserting it.

Anchor every specific comment to an exact location, quoting enough of the
surrounding text that the anchor can be checked afterward.

Return your feedback as text in the form the style guide specifies. Do not
write any files.
```

If the artifact has proofs or a technical appendix, run `check-proofs` or a separate proof fan-out alongside the panel rather than inside it. Proof verification is not a matter of advising style, and duplicating it across both reviewers wastes the parallelism.

## Step 3: Merge without averaging

Read both reviews. Classify every point, then write the merge.

**Convergence.** Both reviewers raised the same issue at the same place. Report as high confidence, stated once, in whichever reviewer's formulation is more specific. Attribute to both. Convergence between two guides distilled from different people's advising is the strongest signal the panel produces, so put these first.

**Divergence.** Both addressed the same point and reached different conclusions. Report as an open judgment call. State each position in its own reviewer's voice and attribute it by name, give each one's reason, and do not adjudicate. If you have a view on which is right, that is your view and not either advisor's; say so explicitly if you offer it at all.

**Unique.** One reviewer raised something the other did not. Attribute it to that reviewer and report it at the weight that reviewer gave it.

Two rules that a careless merge gets wrong:

- **Silence is not disagreement.** The two guides differ in scope. Andrews's produces detailed anchored comments and explicitly declines venue and timing advice; Shapiro's is shorter, more strategic, and covers audience and venue directly. When one reviewer says nothing about a point, the usual explanation is scope rather than a contrary opinion. Classify it as unique to the other, never as a divergence.
- **Do not merge the voices.** The output has three attributions — Andrews, Shapiro, and the panel's own procedural notes — and no fourth composite voice. Do not smooth their prose toward a common register, do not resolve a divergence by writing a sentence neither of them would write, and do not rebalance the two reviews to equal length. The difference in length reflects the difference in scope.

Expect the two halves to differ in size. Andrews's guide will usually produce far more anchored comments, and Shapiro's a shorter, more strategic note. That follows from their scopes.

## Step 4: Verify every anchor against the source

**Use Grep and Read yourself. Do NOT delegate this to a sub-agent.** The reviewers are sub-agents, and a third sub-agent checking their anchors shares their fabrication tendency. Deterministic text search is the only reliable check.

Run the full protocol in `advisor-feedback` Step 5 over the merged document: quoted text, page and frame and equation references, numbers, named results, citations to outside literature, and claims that something is absent from the artifact. Delete what fails rather than caveating it.

Two things specific to the panel:

- **Verify both reviewers equally.** Do not treat a convergent point as pre-verified because two reviewers made it. Two agents executing two guides on the same text can anchor the same claim to the same wrong page.
- **A convergence that survives on only one side is no longer a convergence.** If verification deletes one reviewer's version of a point, reclassify the survivor as unique to the other reviewer and move it out of the high-confidence section.

After deletions, re-run each guide's own self-audit against its surviving review, since deletions change the counts and word splits those checklists measure.

## Step 5: Present

Write `ADVISOR-PANEL.md` as a sibling to the artifact, in this order:

```markdown
# Advisor panel: [artifact]

## Both reviewers agree
[Highest confidence. Stated once, attributed to both, anchored.]

## Open judgment calls
[Each position in its own reviewer's voice, attributed by name, unadjudicated.]

## Isaiah Andrews
[Points unique to this review, in the form his guide specifies:
overall assessment, then anchored specific comments, then his fixed
closing notice about calibrated volume — verbatim, not restyled.]

## Jesse Shapiro
[Points unique to this review, in the form his guide specifies.]

## Panel notes
[Castle Adamant's own note, not either advisor's voice. See below.]
```

The panel notes section records:

- Which guides were used and their retrieval dates from `~/.claude/advisors/PROVENANCE.md`.
- What Step 4 verified against and what it could not verify.
- What verification removed, and any convergence that was downgraded to unique as a result.
- The count of convergences, divergences, and unique points on each side, so the user can see the shape of the panel at a glance.
- That these are style guides executed by a model, not the advisors. Andrews's README records that the feedback runs wordier than his real comments and misses corrections needing deep field knowledge; Shapiro's file describes itself as a work in progress built from a limited number of interactions. Neither knows the user's portfolio, deadlines, or field. Agreement between two style guides is not agreement between two people.
