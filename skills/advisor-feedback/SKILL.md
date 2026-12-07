---
description: Get advisor-style feedback on a paper draft, slide deck, abstract, or draft response to referees, using a published advisor style guide, with every anchor and citation verified against the source.
---

# Advisor Feedback

Run one advisor's published style guide over a research artifact, then verify every specific claim the feedback makes before showing it to the user.

This skill supplies no review rules of its own. The rules live in the advisors' own files, which are fetched by `scripts/fetch-advisors.sh` and are not part of this repository. What this skill adds is the Castle Adamant layer: preparing a greppable source, running the advisor's own optional sub-agent patterns, and checking every anchored comment against the text before presentation. See `docs/advisors.md` for provenance and what each advisor's guide covers.

For both advisors at once, use `advisor-panel` instead. For a question rather than an artifact, use `advisor-ask`.

Andrews's guide is also installed as a skill in its own right, under `research-feedback-ia`, and its description matches many of the same requests. If the user invoked that one deliberately, run it as he wrote it. If a general request for feedback triggered this skill instead, run this one, and say in the final report that a verification pass was applied on top of his guide.

## Step 0: Preflight

Check that the advisor files are installed:

- Isaiah Andrews: `~/.claude/advisors/research-feedback-ia/` containing `SKILL.md`, `procedure.md`, `exemplars.md`
- Jesse Shapiro: `~/.claude/advisors/shapiro/jesse.txt`

If the directory is missing, stop and tell the user to run `bash scripts/fetch-advisors.sh` from the castle-adamant repo. Do not attempt the review from memory or from a paraphrase of the guides. The whole point is fidelity to their text.

## Step 1: Choose the advisor

If the user named one, use that one. Otherwise choose on scope and say which you chose and why:

- **Andrews** for a full markup of a paper draft, slide deck, abstract, or draft response to referees. His guide produces an overall assessment plus specific comments anchored to exact locations, and it reads proofs and appendices in detail. It gives no publication recommendations and no venue or timing advice.
- **Shapiro** for shorter, more strategic feedback, and for anything where audience and venue choice is the live question. His guide is briefer and covers writing and speaking alongside judgment calls about what to do next.

If the request is framed as refereeing ("referee this", "should this be published"), note once that neither guide produces publication recommendations, then give the feedback anyway.

## Step 2: Prepare a verifiable source

Verification in Step 5 requires greppable text. Locate the artifact and prefer, in order:

1. A converted `.md` file with `<!-- p.N -->` page markers, from `convert-paper` or `convert-tex-paper`. Best case: page anchors verify mechanically.
2. The LaTeX source or any other plain-text original.
3. A PDF or slide deck with no text conversion.

In case 3, tell the user that anchors cannot be verified mechanically and offer to run `convert-paper` first. If they decline, proceed, but say plainly in the final report that Step 5 was limited to what you could read directly and that page and frame references are unverified.

Read the artifact in full before anything else. Both guides require a complete pass before the first comment.

## Step 3: Run the advisor's own procedure

Read the chosen advisor's files in full, then follow them as written.

For Andrews, read all three files. `SKILL.md` holds the rules, `procedure.md` the execution order for one review, `exemplars.md` the wording patterns. Follow `procedure.md` step by step: intake, full read, specific comments drafted first, overall assessment second, then his own mandatory self-audit.

For Shapiro, read `jesse.txt` in full. Its Structure, Style, Writing, and Speaking sections govern artifact feedback; the Judgment calls, Tactics, and Ideation sections apply where the artifact raises a decision.

Three rules about how to follow them:

- **Do not substitute your own review instincts for theirs.** Where their guide and your default disagree, theirs governs. Both guides were built to produce feedback a generic model would not produce unprompted, so the places where you feel resistance are the places they are doing work.
- **Do not quote `exemplars.md` verbatim as your own output.** Andrews's file says this explicitly. The examples show a move's shape.
- **Follow their calibration.** Andrews's guide sets an expected comment density and a word split between the assessment and the margins, and Shapiro's sets a strong default toward short replies. Neither is a target to fill.

## Step 4: Reinforce with sub-agents

Andrews's `SKILL.md` has a section, "Using subagents when available," describing three optional patterns. Castle Adamant supports all three, so run them rather than the single-agent fallback. Apply the same patterns to a Shapiro review.

**Parallel proof and appendix verification.** If the artifact has proofs or a technical appendix, either invoke `check-proofs` on it or fan out one sub-agent per proof, each reporting verified / gap found / not checkable. Fold the gaps found into the specific comments. Under Andrews's guide these comments are additive and do not count against his calibrated volume for the main text.

**Fresh-agent audit.** After drafting the feedback and running the advisor's own self-audit, launch one sub-agent that receives only the advisor's self-audit checklist and the finished feedback — never your reasoning, never the drafts you discarded. Ask it to report violations, not to rewrite. Apply what it catches.

**Independent second read.** Offer this; run it only if the user asks. Either launch a second sub-agent that reviews the artifact blind to your feedback, or use `second-opinion` to get the second read from Codex, which puts a different model family on it. Report agreements as high confidence and disagreements as open judgment calls. If the user wants both advisors rather than a second read of one, that is `advisor-panel`.

Every sub-agent prompt must carry the contamination guard, because sub-agents inherit the calling project's `CLAUDE.md`:

```
Judge ONLY the artifact in front of you against the instructions you were
given. Do not import context from CLAUDE.md, the surrounding project, the
user's other research, or any referee debate. Do not connect this artifact
to anything outside it. Do not invent terminology, page numbers, quotations,
or citations. If you cannot verify something, say so.
```

## Step 5: Verify every anchor against the source

**Use Grep and Read yourself. Do NOT delegate this to a sub-agent.** An agent checking another agent's anchors has the same fabrication tendency that produced the bad anchors. Deterministic text search is the only reliable check. This is the Castle Adamant design principle in `CLAUDE.md`, and neither advisor's guide includes it.

Advisor feedback is dense in checkable claims, because both guides require comments anchored to exact locations. Work through the drafted feedback and check each of the following.

1. **Quoted or closely paraphrased text from the artifact.** Grep for a distinctive phrase of three or more consecutive words. If grep returns nothing, Read the claimed location before concluding it is fabricated — grep misses matches across line breaks and in long lines. If both fail, the quotation is invented; delete the comment.

2. **Page, section, frame, and equation references.** Grep for the `<!-- p.N -->` marker or the section heading and Read the surrounding text. Confirm the material a comment claims is there is actually there. If it sits elsewhere, fix the reference rather than deleting the comment. For slides, Andrews's guide requires declaring an addressing scheme and disambiguating builds; check that the frame numbers you used match the deck's own.

3. **Numbers.** Every coefficient, sample size, page count, word count, or runtime estimate. Grep, then Read the claimed location. Anything that appears nowhere and does not follow arithmetically from something that does gets deleted.

4. **Named results, assumptions, and defined terms.** Grep for the name or number and confirm the artifact states what the comment says it states.

5. **Citations to outside literature.** This is the largest fabrication risk and needs a different check, since the text of another paper is not in front of you.
   - If the cited work appears in the artifact's own bibliography, grep for it there. That confirms the artifact cites it, which is usually all the comment needs.
   - Otherwise use WebSearch or WebFetch to confirm that the paper exists with that author, title, and year.
   - If neither check succeeds, delete the citation. Do not soften it into "a paper by roughly these authors" and do not present it flagged as unverified. A reading list with an invented entry on it is worse than a shorter one.
   - Do not verify by asking a sub-agent whether the paper exists.

6. **Claims about what the artifact does not do.** "You never state the identifying assumption" is checkable and is wrong often enough to be worth grepping for the thing you say is absent, in several plausible wordings, before asserting its absence.

**Delete, do not caveat.** Both guides forbid hedged padding, and Andrews's imposes a word limit. Adding "though I may be misreading" to a comment that failed verification violates his register and leaves the false claim in place. Remove it.

**Re-run the advisor's self-audit after deleting.** Deletions change the comment count, the word split between assessment and margins, and the share of short comments, all of which Andrews's checklist measures. A review that passed his audit before verification may fail it after. Run the checklist again on the final text.

## Step 6: Present

Write the feedback to `ADVISOR-FEEDBACK.md` as a sibling to the artifact, and give the user the assessment inline. Structure the file the way the advisor's guide specifies — for Andrews, the overall assessment first and the specific comments second, ending with his fixed closing notice about calibrated volume, which is boilerplate outside the feedback voice and must not be restyled.

Then, separately from the feedback and clearly marked as Castle Adamant's own note rather than the advisor's voice, tell the user:

- Which advisor's guide was used, and the retrieval date from `~/.claude/advisors/PROVENANCE.md`.
- What Step 5 verified against, and anything it could not verify — in particular whether page or frame anchors were checkable at all.
- What verification removed, if anything, and why. If it removed a citation, say so; that is the failure mode the user most needs to know about.
- What the fresh-agent audit and any proof fan-out caught.
- That this is a style guide executed by a model, not the advisor. Andrews's own README records two measured limitations: the feedback runs wordier than his real comments, and it misses corrections that need deep field knowledge. Shapiro's file describes itself as a work in progress built from a limited number of interactions. Neither knows the user's portfolio, deadlines, or field.
