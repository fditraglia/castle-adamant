---
title: "Francis J. DiTraglia — Views on Academic Talks"
author: "Francis J. DiTraglia (inferred from his own teaching materials and research talks)"
date_fetched: 2026-04-22
type: inferred-views
sources: |
  Evidence base:
  - `Econ722/bad-example-talk/bad-example.pdf` (teaching: the anti-example)
  - `Econ722/good-example-talk/good-example.{tex,pdf}` (teaching: the template)
  - `binary-regressor/talks/2018-11-30/talk-2018-11-30.tex` (seminar, U Penn; Mis-Classified Binary Endogenous Regressors)
  - `network-iv/talks/2022-06-01/talk-2022-06-01.tex` (Oxford; Spillovers & Noncompliance)
  - `endo-stratification/documents/slides/2026-03-02-EUI/2026-03-02-EUI.tex` (EUI; Bayesian DML, most recent)
  - Earlier: 2011 Cambridge job market talk on FMSC (shared in conversation)
note: |
  These views are inferred from Francis's own teaching and research materials, not
  from an explicit interview. Items flagged "needs confirmation" should be verified
  before acting on them. The skill this file informs should treat Francis's views
  as authoritative *for his own talks and those he critiques*; for other users the
  consensus from SYNTHESIS.md should govern.
---

# Francis J. DiTraglia — Views on Academic Talks

This file captures views inferred from Francis's teaching materials (a deliberately-bad deck and a clean template) and four real research talks spanning 2011–2026.

Items are tagged:
- **[evidence]** — directly shown/stated in a source
- **[pattern]** — consistent across multiple of his own talks
- **[anti-pattern]** — explicitly mocked in the `bad-example` deck
- **[evolution]** — changed over time
- **[needs confirmation]** — inferred, worth asking

---

## 1. Beamer template

**[evidence]** Minimalist default beamer. White background, blue title text, black body text. No sidebar. No section navigation at top. Navigation symbols hidden.

**[anti-pattern]** The default dark-blue-bar beamer template with a sidebar listing section titles. Francis's `bad-example` weaponizes this: the sidebar shows junk section titles like "This is a really long section title," "Is this even necessary?"

**[evidence] Standard preamble elements** (from `slides.sty` + talk preambles):
```latex
\documentclass[aspectratio=169]{beamer}  % widescreen since ~2022 (not in slides.sty)
\usepackage{setspace}
\linespread{1.3}
\usepackage{lmodern}                     % Latin Modern — same typeface family as beamer default (Computer Modern), but scalable/T1-encoded
\usepackage{appendixnumberbeamer}        % appendix doesn't count toward total
\setbeamertemplate{navigation symbols}{} % hide nav symbols
\setbeamertemplate{footline}{...}        % custom; exact content varies by project
```

**[evidence]** Note toggling built in: `\setbeameroption{show notes}` / `show only notes` / `hide notes` — commented/uncommented per build.

**[confirmed by Francis]** 2011 JM talk used the Singapore theme (with top navigation bar showing sections). Dropping the top nav bar by 2018+ was a **deliberate shift**, not a passive theme change — he actively moved away from sidebar/topbar navigation because it adds noise without helping the audience.

---

## 2. Title slide

**[evidence]** Minimal: title, authors with institute footnotes, institute block, date. No subtitle unless needed. Authors include `\inst{N}` markers; institute block lists all affiliations.

**[evidence]** In the good-example teaching deck: **no date** on the title slide.

**[anti-pattern]** Title with boilerplate signals of nothing-burger scope ("Improving on 97th-order Edgeworth Expansions for the Mean of a Normal Population") — mocked in bad-example.

**[evidence]** Uses `[short title]` in `\title[...]{...}` for the LaTeX metadata, but his template doesn't *display* it anywhere visible (no sidebar, no header).

**[seen in 2022 Oxford talk only]** The title slide includes an affiliation disclaimer ("The views expressed... do not necessarily reflect the position of the Federal Reserve Bank of Chicago") as small text below the main title block. Fed-affiliated co-author context; not verified as a general pattern.

---

## 3. Opening sequence (first 3-5 slides)

**[pattern]** Across all four talks, the opening sequence is roughly:

1. **Title slide** (with notes: thank the host, name co-authors, preview framing)
2. **Concrete motivation** — a specific example or puzzle, NOT a general motivation slide
3. **"This Paper" / "Contributions" slide** — an explicit `alertblock` listing 3-5 contributions
4. **Sometimes a second empirical-example slide** before diving in

Examples:
- 2018 Binary Regressor: title → `What is the effect of T*?` (model + definitions) → `Using a discrete IV to learn about β(x)` with **Contributions of This Paper** alertblock (4 numbered contributions) → `Example: Smoking and Birthweight (SNAP Trial)`.
- 2022 Spillovers: title → `Empirical Example with Potential for Indirect Treatment Effects: Crepon et al. (2013; QJE)` → `Studying Spillovers with Cluster Data` (partial interference + randomized saturation concept) → `This Paper: Non-compliance in Randomized Saturation Experiments` with three blocks (Identification / Estimation / Application).
- 2026 EUI: title → `My Research Interests` (bio slide — *context-specific*, see below) → `The Problem / Model` (equation + bias-variance tradeoff alertblock) → `Example: Abortion and Crime` → `This Paper` (6-bullet contribution list).
- 2011 JM: title → `Motivation: Instrumental Variables` with a teasing alertblock "Can an invalid instrument *reduce* MSE? Yes — simple Monte Carlo Experiment." → `Normal, Linear IV Setup` → big Monte Carlo table showing the punchline.

**[pattern]** The **"Contributions" `alertblock`** is his stable framing device. He uses it like Shapiro's "Preview of Findings" — explicit enumeration of what the paper delivers, placed *before* diving into machinery.

**[evidence]** **No outline slide** in any of the four talks. This is distinctive — Bellemare/Ruhl insist on one. Goes straight from "This Paper" into content.

**[evidence]** **No separate literature-review slide** in any talk. Literature appears via:
- `\framesubtitle{Author (Year; Journal)}` under example-slide titles
- Parenthetical citations in alertblocks when naming prior results

**[confirmed]** The 2026 EUI talk opens with a `My Research Interests` slide (bio + QR code). This is **context-specific**, not a pattern: Francis was visiting EUI for a stint and wanted to introduce himself to the department more broadly. He does *not* do this in most talks.

---

## 4. Slide titles — mixed by function

**[evidence]** Francis uses **both topic titles and assertion titles**, varying by slide function:

**Topic titles** for scaffolding slides:
- "Notation"
- "Baseline Assumptions II — Measurement Error"
- "Overview of Assumptions"
- "Theoretical Results"
- "Simulation Experiment"

**Assertion titles** for payoff / result slides:
- "Only Existing Result for Endogenous T* is Incorrect"
- "Adding a 'First-stage' Doesn't Help"
- "No Evidence Against IOR in Our Example"
- "Why 'Double' Helps: doesn't assume away selection bias!"
- "Our asymptotic framework ensures bounded R-squared."
- "Naïve IV Does Not Identify the Spillover Effect"

**[resolution of Alley ambiguity]** Francis does NOT follow Alley strictly. His rule appears to be: **assertion title when the slide has a payoff to deliver; topic title when the slide is setup or a reference point (notation, assumption list, results placeholder).** The teaching deck good-example has topic titles because the *topic is the point* ("This slide is about blocks").

**[anti-pattern]** Overly-long meandering titles ("Isn't it fun to write titles that are overly-long, convey no information, and distract the audience?") — mocked in bad-example.

---

## 5. Slide body design

**[evidence]** Heavy, structured use of `\begin{block}{...}` and `\begin{alertblock}{...}` for every concept. Blocks give the slide visual architecture.

**[evidence]** Math lives prominently on slides — equations, mixture representations, derivations. Francis does NOT minimize math (contra Cochrane / Meager / Bellemare's suggestion that math is for papers). For an econometrics talk, the math IS the content.

**[evidence]** **Color-coded math for emphasis:**
- `\alert{...}` for red highlight on key terms
- `\textcolor{blue}{...}` and `\textcolor{red}{...}` for "good stuff / bad stuff" pairing (e.g., EUI: "On this slide: 'bad stuff' in red and 'good stuff' in blue")
- Custom colors for co-author work (2022 talk: `camilo-green`, `camilo-purple`, `camilo-orange`)

**[evidence]** Columns (`\begin{columns}`) used in the 2022 talk for text-left / figure-right layouts. Not verified as universal.

**[anti-pattern]** Lorem-ipsum-style walls of text — mocked in bad-example.

---

## 6. Hidden presenter notes — his defining tool

**[evidence]** Francis uses `\note[item]{...}` extensively; many slides have multiple note items. The notes are:
- Conversational, in first person ("Today pose simple question…")
- Full sentences that would read like a transcript
- Sometimes include stage directions and time cues (verified in 2011 JM talk: "[Approx 10 minutes left]", "[Skip if Necessary]", "[30 minutes remaining]"). Not verified as universal across his talks.
- Sometimes include self-reminders (verified in 2011 JM: "\alert{Comment on the regularity conditions needed!}", "\alert{Breeze over this slide if necessary}")

**[evidence]** Rendering options: he builds both versions — with notes for rehearsal/seminar, without notes for handouts or distribution. The `\setbeameroption{hide notes}` line is toggled per build.

**[seen in 2011 JM talk]** Time-management cues embedded in the notes ("[Approx 10 minutes left]") — a way to know where to cut if running behind. Not verified in later talks.

**[confirmed by Francis]** Writing the running script is **how he prepares for a talk** — it's not a backup or insurance policy. The preparation work is composing the note for each slide; the talk is the performance of that composed material. The visible slide stays sparse because the speaking content lives in the notes, which is where the preparation happens.

---

## 7. Tables

**[evidence]** Tables are large, colored, and often *are* the slide. Examples:
- 2011 JM talk: 14×9 tables showing RMSE differences with red cells marking the "include invalid instrument wins" region — the table is the punchline.
- 2018 talk: simulation result tables with coefficients colored.
- EUI: tables with color coding for Inc/Valid/FMSC rows.

**[anti-pattern]** 17-significant-digit tables with tiny font crammed with identical numbers — mocked in bad-example.

**[seen in 2011 JM talk]** `\singlespacing` applied around tables to keep them compact. Table titles written as the question the table answers ("RMSE(Include w) - RMSE(Exclude w)", "FMSC — Correct Decision Rates (%)"). Not verified as a universal practice across his talks.

---

## 8. Figures

**[evidence]** Two kinds of figures dominate:
- **TikZ schematics** drawn from scratch for conceptual figures (e.g., spillover diagram with urns and stick figures in 2022, direct/indirect effects plot with colored lines in 2022, DAG-like notation diagrams).
- **External plots** (PDF, from R or similar) for simulation/empirical results.

**[seen in 2022 talk]** Custom named colors defined for the co-author's presentation palette (`camilo-green`, `camilo-purple`, `camilo-orange`). Not verified across other talks.

**[anti-pattern]** Distorted figures reused from the paper without reformatting for slide aspect ratio — mocked in bad-example with stretched normal-density plots.

**[evidence]** `\framesubtitle` used to cite source of a figure ("Coleman et al. (N Engl J Med, 2012)").

---

## 9. Appendix strategy ("Magic Appendix Trick")

**[evidence]** Francis uses `appendixnumberbeamer` so appendix slides don't count toward the main deck's page total (the footer shows `N / main_total`, then resets for appendix).

**[evidence]** Appendix slides are labeled: `\begin{frame}[label=BOUNDS_APPEND]`, and main-deck slides link to them via:
```latex
\hyperlink{BOUNDS_APPEND}{\beamergotobutton{more}}
```

**[evidence against Ruhl]** Ruhl warns against buttons ("buttons are dangerous"). Francis uses them regularly. Either he tolerates the risks Ruhl flags or hasn't hit them.

**[seen in 2018 talk]** Appendix slides labeled `BOUNDS_APPEND`, `IV_APPEND`, `MEQS_APPEND`, `INEQ_APPEND` — containing derivations and additional detail that the main deck links to. Not verified as to exact contents across all talks.

---

## 10. How he ends

**[evidence across talks]** Francis's closing slide has varied:
- 2011 JM talk: `Future Work` slide (two blocks: "Applications" and "Extensions")
- 2018 and 2022: `Conclusion` slide (`\frametitle{Conclusion}` in both)
- 2026 EUI: `Thanks for listening!` — a final slide titled exactly that

**[don't over-extrapolate]** The EUI "Thanks for listening!" ending is one data point — not a stated view, not a pattern, possibly context-specific or a last-minute choice. Don't conclude from this that Francis recommends a thank-you ending. The 2011/2018/2022 talks use `Conclusion` or `Future Work`.

**[pattern]** In all four, the content of the penultimate slide is substantive (future work, key findings, application punchline) — he doesn't just end on the thanks.

---

## 11. Slide ↔ voice division of labor (the Winston position)

**[confirmed by Francis]** Francis's core view on what a slide is for:

> "I use abbreviations *on the slide* because I define things and give the intuition *verbally*. I do *not* write all that text on the slide!"

The slide carries a **minimal visual anchor** — symbols, short labels, terse block headers, equations. The **speaker carries the semantics** — definitions of notation, intuition, why the assumption matters, what the result implies. The hidden `\note[item]{}` entries are the script for that voice channel.

### This IS the Winston position

This is not a Francis-against-the-corpus quirk. It's Winston's explicit argument in *How to Speak*:

> "You want the slides to be condiments to what you're saying, not the main event."

> "We have only one language processor, and we can either use it to read stuff or to listen to the speaker. And so if we have too many words on the slide, it forces people in the audience to read this stuff and not listen."

> "By reducing the number of words on the slide, I'm allowing you to pay more attention to me and less to what's written on the slide."

> "Slides are for exposing ideas, not teaching ideas."

Francis's practice implements exactly this. The slide is a condiment to the speaker; the audience's language processor listens to the speaker; the slide shows only what benefits from being seen (symbols, equations, structure).

### The corpus has two camps, not one consensus

- **"Slide as condiment" / "Voice-primary"** (Francis sits here): Winston, Cochrane ("slides are fine that only contain equations, tables and graphs — things we really need to see"), partially Shapiro ("make the slides tell the story *with your voice*").
- **"Slide-as-message" / "At-a-glance"**: Meager ("contain as little information as possible, conditional on it conveying your point *at a glance*"), Alley (assertion titles = self-contained message), Gur ("refer to notation by what it means rather than Greek letter" — translate on the slide itself), Ruhl.

These camps aren't fully contradictory — both want less text. But they differ on whether the slide has to communicate alone. Meager's "at a glance" presumes yes; Winston's "condiment" presumes no.

### Misreading to avoid

A slide that doesn't stand alone is NOT unclear or "opaque." Papers have to work alone on the page. Talk slides don't. A talk slide is one component of a performance — saying "this slide needs more explanation to be understood on its own" applies paper-reading norms to the wrong genre. Francis's slides are clear at their actual job: being the thing you point at while you talk.

### The actual failure mode

Not terseness. The failure is a **terse slide with nothing prepared to say about it** — no note, no rehearsed script, nothing the speaker will actually do with it. That's a speaker-preparation failure, not a slide failure, and it's what the skill should flag.

### Evidence: Francis always does the verbal translation

Every jargon term on his slides has a corresponding `\note[item]{}` that defines or unpacks it. Verified by grep of his actual talks:

- SUTVA (slide) → "AKA when SUTVA is violated" + "spillovers or interference" (note)
- Partial interference (slide) → "each individual belongs to a single, known group, and there are no spillovers between different groups" (note)
- IOR (slide) → "'individualistic offer response' or IOR for short" + "take-up depends only on own offer" (note)
- LATE complier (slide) → "LATE defn. of 'complier' (someone who takes treatment iff offered) is well-defined" (note)
- RIC (slide) → "Regularization-Induced Confounding" + multi-sentence explanation (note)
- Neyman orthogonality (slide) → "Achieve Neyman orthogonality, then in the second stage you don't even need to account for preliminary estimation" (note)
- BDML (slide) → "Bayesian Double Machine Learning" + full explanation of aim (note)

The slide shows the term; the speaker explains. Both channels together carry the meaning — neither is expected to do it alone.

**[implication for the skill]** When checking one of Francis's decks: don't flag "undefined term" or "missing context" just because the slide is terse. The correct check pairs the two channels — is there a `\note{}` or rehearsed explanation that unpacks the term? If yes, the slide is doing its job. If no, flag it.

---

## 12. Things Francis mocks in the bad-example deck (summary)

Consolidated list of anti-patterns he flags:
1. Beamer sidebars with section titles
2. Overly long slide titles
3. Dark-blue-bar / heavy default template
4. Cite-everything literature-review slides
5. Tables with 17 significant digits / tiny font / repeated numbers
6. Reused paper figures distorted to fit the slide
7. Lorem-ipsum-style text walls
8. Titles that "convey no information"
9. Running over time *and then* rushing the last 20 slides
10. The combination signals no respect for the audience's time

---

## 12.5. "Every talk is a job market talk"

**[confirmed by Francis]** A core value claim that shapes everything else:

> "Every talk is a job market talk!"

The job market talk is the setting where most academics accept that talk quality determines outcomes — your career depends on five minutes of clarity (echoing Winston: "If you haven't expressed your vision... in five minutes, you've already lost"). Francis extends this stake to every talk: seminars, conferences, brown bags. No "it's just a seminar" escape hatch.

**Implications (for his own talks):**
- No casual decks. Every talk gets the preparation, structure, and rehearsal a JM talk would.
- The 3-min/slide pacing rule isn't a rough heuristic — it's a budget a prepared speaker can actually hit.

**[implication for the skill]** The skill should not soften its critique based on venue ("this is just a brown bag, so it's fine that..."). All venues get held to the same standard.

---

## 13. Specific technical preferences

Verified from `slides.sty` (shared style file used across his projects) and talk preambles:

- **Pacing:** **3 minutes per slide**, always. 60-min seminar → ~20 main slides; 75-min seminar → ~25; 15-min talk → ~5. Strictest position in the corpus (Bellemare is 1/min; Dingel/Ruhl/Gur are ≥2 min; Francis is 3).
- **Line spacing:** `\linespread{1.3}` (set in `slides.sty` and in good-example preamble)
- **Font:** `\usepackage{lmodern}` — Latin Modern. Same typeface family as Beamer's default (Computer Modern), but scalable and T1-encoded (avoids the pixelation you get from the raw CM defaults). Visually near-identical to default; the difference is rendering quality and symbol coverage.
- **Aspect ratio:** 16:9 (`aspectratio=169`) in 2022 talk and later
- **Package stack (from `slides.sty`):** `setspace, amssymb/amsmath/amsthm, centernot, rotating, multirow, graphicx, synttree, verbatim, fancybox, color, tikz, hyperref, mathrsfs, lmodern, subcaption, diagbox, appendixnumberbeamer, bbm, booktabs`
- **Footer template:** `slides.sty` defines one; exact content varies — 2022 network-iv footer shows `short-author -- short-title -- short-date -- N / total`; binary-regressor footer is simpler (just `N / total`).
- **Block-math spacing tweak:** `\addtobeamertemplate{block begin}{\setlength\abovedisplayskip{0pt}}{\setlength{\belowdisplayskip}{0pt}}` — tightens display math inside blocks.
- **Navigation symbols:** hidden (`\setbeamertemplate{navigation symbols}{}`)
- **Color usage in talks:** `\alert{...}` (red) for emphasis; `\textcolor{blue}{}` / `\textcolor{red}{}` for "good stuff / bad stuff" contrast in derivations (EUI)
- **Math macros:** `\mathbbm` for blackboard-bold; custom macros for expectations/probability (`\expect`, `\var`, `\p`, etc.) defined in 2011 JM talk preamble

---

## 14. Where Francis sits in the corpus

The corpus contains **two camps**, not a single consensus. Much of Francis's practice aligns with one camp against the other — it's not "Francis vs. everyone," it's "Francis takes a position in an internal debate."

### 14a. Within-corpus camp choices (Francis with Winston/Cochrane, against Meager/Bellemare)

| Issue | Meager/Bellemare camp | Winston/Cochrane camp (Francis) |
|---|---|---|
| What the slide is for | "convey your point at a glance" (Meag) — self-contained message | "condiments to what you're saying" (Wins) — one channel of a two-channel talk |
| Math on slides | "emphasize intuition over mathematical sophistication" (Bell) | "equations, tables and graphs — things we really need to see" (Coch). Math *is* the content. |
| Translating jargon | Define on the slide itself (Gur: name, not Greek letter) | Show the term on the slide; define verbally (Francis, supported by Winston's "language processor" argument) |
| Assertion titles | Always assertion (Alley) | Mixed: assertion for payoffs, topic for scaffolding |

These aren't disagreements with "the consensus" — they're positions within an active debate in the corpus.

### 14b. Within-corpus positions where Francis takes a side

Several items I'd earlier called "departures" turn out to be Francis picking one camp over another inside the corpus, not disagreeing with everyone.

| Issue | Francis | Agrees with | Disagrees with |
|---|---|---|---|
| Outline slide | Skips it | Gur ("matter of personal taste"), no outline in Shapiro's own deck | Bell ("always have one"), Ruhl uses one |
| Lit review slide | Never uses one | Coch ("none in a seminar"), Bell ("never, ever"), McK-S ("really, really minimal"), Gur ("skip the lit review slide") | No one strongly requires a lit review slide |
| Pacing | 3 min/slide | Gur (≥2 min/slide), Ruhl (2-3 min/slide) | Bell (~1/min), McK-S (~1/min) |

### 14c. Narrow departures

| Issue | Francis | Against |
|---|---|---|
| Appendix buttons | Uses `\beamergotobutton{more}` | Ruhl ("buttons are dangerous") — only advisor to flag this |

**[implication for skill]** When reviewing Francis's own decks:
- **14a items are not flags** — Winston-camp design choices, not violations.
- **14b items have advisor support** — skipping an outline or lit review slide shouldn't be flagged as a rule-break.
- **14c items are narrow preferences** — the skill can mention Ruhl's concern about buttons without insisting.

---

## 15. Alignment with the 18-source consensus

Where Francis's practice matches the consensus imperatives:

- **Get to the contribution fast** — no "clearing the throat" motivation; a concrete example then the `Contributions` alertblock
- **Concrete examples anchor the talk** — at least one empirical example is introduced in the opening sequence of every talk
- **Graphs and tables carry the content, not prose** — slides are math/tables/figures plus short block headers
- **Bad-example mocks what the corpus also mocks** — cite-everything lit review, 17-sig-dig tables, distorted reused figures, lorem-ipsum text walls, running over and rushing — all are targets in his bad-example deck too
- **Mocking reused paper figures** is his explicit anti-pattern (bad-example, slide 4), which aligns with Dingel's "figures and tables that are optimal for your paper are rarely also optimal for your slides" — but whether Francis actually produces distinct figure versions for his real talks isn't something I verified

---

## 16. Open questions worth asking Francis directly

1. **Does he practice talks out loud with people who don't know the work?** (Winston's advice) The time-cue notes suggest yes but confirmation useful.
