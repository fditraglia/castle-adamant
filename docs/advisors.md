# Advisor skills

Three skills — `advisor-feedback`, `advisor-panel`, and `advisor-ask` — give feedback on research in the advising styles of Isaiah Andrews (MIT) and Jesse Shapiro (Harvard), using style guides that each of them published.

This document covers where that material comes from, what is and is not in this repository, what each skill does, and what these skills get wrong.

## What the source material is

In August 2026 both Andrews and Shapiro published files describing how they give research advice, built so that a language model can follow them. The two files are different kinds of object.

Andrews published `research-feedback-ia`, a zip archive containing a complete Claude Code skill: `SKILL.md` with the rules, `procedure.md` with the execution order for one review, and `exemplars.md` with 49 wording patterns quoted or generalized from real feedback. The three files come to about 10,400 words. Its README says it was built at his request, by models restricted not to train on the data. The source was an audited corpus of his own written and spoken feedback: margin comments on drafts and slides, feedback emails, and remarks in advising meetings. Student materials were used with permission and screened so that no student or project is identifiable, and manuscripts he handled as an editor or referee were excluded.

Source: `https://economics.mit.edu/sites/default/files/2026-08/research-feedback-ia.zip`

Its scope is artifact feedback. Given a paper draft, slide deck, abstract, or an author's draft response to referees, it produces an overall assessment and specific comments anchored to exact locations, including a detailed reading of proofs and appendices. It makes no publication recommendations and does not act as an editor or referee. Its README states two limitations: its comments are wordier than Andrews's own, and it misses corrections that require deep field knowledge.

Shapiro published `jesse.txt`, a single plain-text file of about 17KB, with sections on Structure, Style, Judgment calls, Tactics, Substance, Writing, Speaking, and Ideation. Roughly half is artifact feedback of the same sort as Andrews's; the other half is about answering a student's question — whether to submit, how to choose an audience and a venue, what to do when a decision is framed as two exclusive options. The file says it is a work in progress, trained on a limited number of real advising interactions and designed not to reveal student-specific information. It also says it includes a principle only where it is specific enough that a generic model would not produce it unprompted.

Source: `https://shapiro.scholars.harvard.edu/sites/g/files/omnuum7731/files/2026-08/jesse.txt`

## What is in this repository, and what is not

Neither file is distributed under a license, and both authors say their material will change. So Castle Adamant does not include a copy of either one. The repository contains only its own wrapper skills. `scripts/fetch-advisors.sh` downloads the advisors' text from the URLs above into the gitignored `skills/_advisors/`. It records the retrieval date and a content hash in `skills/_advisors/PROVENANCE.md`.

```
bash scripts/fetch-advisors.sh    # download the advisors' files
bash scripts/install-skills.sh    # symlink the skills into ~/.claude/skills
```

The fetch script sends a browser `User-Agent` and an `Accept-Language` header, because Harvard's CDN returns HTTP 403 to a request missing either one. It also creates `~/.claude/advisors` as a symlink to the fetched files, giving the wrapper skills a stable absolute path that works from any project directory. That symlink sits outside `~/.claude/skills` so that Claude Code's skill loader does not try to register it.

The install script symlinks whole skill directories rather than a single `SKILL.md`, because Andrews's `SKILL.md` refers to `procedure.md` and `exemplars.md` by relative path. It will not replace anything at the destination that contains a real file, so it cannot delete a skill it did not install. Re-run the fetch script periodically; both authors invite feedback and expect to revise.

Installing Andrews's folder also makes his skill available on its own, as `research-feedback-ia`, exactly as he distributes it. Invoking it directly runs his guide with none of the verification described below. That is the closest thing available to what he published, and there are reasons to want it, but the wrapper is the safer default.

One consequence to know about: his skill's own description matches requests to review, critique, or mark up a draft, and so does `advisor-feedback`. A general request for feedback on a paper may trigger either one. Name the skill explicitly, as `/advisor-feedback`, when the verification pass matters.

## The three skills

| Skill | Input | Output |
|---|---|---|
| `advisor-feedback` | An artifact, one advisor | `ADVISOR-FEEDBACK.md` |
| `advisor-panel` | An artifact, both advisors blind to each other | `ADVISOR-PANEL.md` |
| `advisor-ask` | A question | A short reply, no file |

`advisor-feedback` runs one advisor's guide over a draft, deck, abstract, or draft response to referees. It supplies no review rules of its own. It prepares a greppable source and follows the advisor's own procedure. It also runs the optional sub-agent patterns that Andrews's guide describes but most environments cannot support, and verifies every anchored claim before showing it.

`advisor-panel` runs both guides on the same artifact, in parallel, each blind to the other, then sorts the results into agreements, open judgment calls, and points unique to one reviewer. It does not blend the two voices, and it treats one reviewer's silence on a point as a difference of scope rather than as disagreement. The two halves of a panel differ in length: Andrews's guide produces detailed anchored comments, Shapiro's a shorter strategic note.

`advisor-ask` answers a research or professional-decision question in a short reply, using Shapiro's guide. Andrews's guide is not used here, because it is scoped to artifacts and explicitly declines exactly these judgments. The main engineering problem is brevity: the guide's default is a handful of lines, and sometimes one or two words, which is not what a model produces unprompted.

## What Castle Adamant adds

Castle Adamant adds two things, both of which follow from the repository's design principle in `CLAUDE.md`.

The first is deterministic verification of every anchor. Advisor feedback is dense in checkable claims, because both guides require comments tied to exact locations. Andrews's guide requires anchoring but has no step that confirms an anchor exists. The wrapper skills grep every quotation, page and frame reference, number, and named result against the source, and Read the claimed location when grep returns no match, before any of it is shown to the user. Anything that fails is deleted rather than hedged. Both guides forbid padding, and Andrews's imposes a word limit. A hedge would also leave the false claim in place. Deletions then change the comment counts and the word split that Andrews's own self-audit measures, so that audit is re-run afterward.

Verification is done with Grep, Read, and web search directly, never by a sub-agent. An agent checking another agent's citations has the same fabrication tendency that produced them.

The second is that these skills run the advisors' own optional patterns. Andrews's `SKILL.md` has a section describing three sub-agent patterns that improve reliability where the environment supports them: a fresh-agent audit of the finished feedback, an independent second read blind to the first, and parallel fan-out over long proofs and appendices. Castle Adamant already implements all three — as `fresh-eyes`, as `second-opinion` through Codex, and as `check-proofs` — so these skills use those three patterns rather than the single-agent fallback.

The pipeline also matters. Running `convert-paper` or `convert-tex-paper` first produces markdown with `<!-- p.N -->` page markers, which is what makes anchor verification mechanical. Given only a PDF, the skills say so and report page references as unverified.

## Where these skills fail

Citations are the largest risk. Shapiro's guide asks for concrete grounding: a specific paper that has modeled something similar, several real examples of a genre so the student has an actual reading list, named data sources. Those instructions are what make the advice concrete, and they also raise the chance that the model invents plausible references. Every citation is checked against the artifact's own bibliography or against a web search before it is shown, and deleted if neither confirms it.

Project context leaks into sub-agents. As recorded in `CLAUDE.md`, sub-agents inherit the calling project's `CLAUDE.md`, so a reviewer sub-agent can see a project's research goals and connect the artifact to them. Every sub-agent prompt in these skills includes an explicit guard against it, but nothing enforces the guard beyond the prompt itself.

What these skills execute is a document about advising. Andrews's README records that the model's comments are wordier than his own and miss corrections that require deep field knowledge. Shapiro's file says it is a work in progress built from a limited number of interactions. Neither knows a user's portfolio, deadlines, coauthors, or field. Agreement between the two guides in a panel is agreement between two documents.

Andrews's guide is also expensive in context: roughly 10,400 words across three files, several times the size of any other skill here. It loads whenever the skill triggers.

## Feedback upstream

Both authors ask for feedback and expect to revise. Anything learned about where these guides work and where they do not is worth sending to them, not just fixing in a wrapper here.
