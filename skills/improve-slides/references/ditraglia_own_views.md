---
title: "My Views on Academic Talks"
author: "Francis J. DiTraglia"
---

# My Views on Academic Talks

## Beamer template

- Minimalist: white background, blue title text, black body, no sidebar, no top section nav, navigation symbols hidden.
- 16:9 aspect ratio.
- `lmodern` font; `\linespread{1.3}`.
- `appendixnumberbeamer` so appendix slides don't count toward the main page total.
- Note-toggle built in (`\setbeameroption{show notes}` / `hide notes`, switched per build).
- Custom footer template.
- Block-math spacing tweak to tighten display math inside blocks.
- Package stack from `slides.sty`: `setspace, amssymb/amsmath/amsthm, centernot, rotating, multirow, graphicx, synttree, verbatim, fancybox, color, tikz, hyperref, mathrsfs, lmodern, subcaption, diagbox, appendixnumberbeamer, bbm, booktabs`.

## Title slide

- Minimal: title, authors with `\inst{N}` markers, institute block, date.
- No subtitle unless needed.
- No date on the teaching template's title slide.
- `[short title]` in metadata but not displayed anywhere.

## Opening sequence

- Title → concrete motivation (a specific example or puzzle, never a general "motivation" slide) → a "This Paper" / "Contributions" `alertblock` with 3–5 numbered contributions → sometimes a second empirical example before diving in.
- The "Contributions" `alertblock` is the stable framing device.
- No outline slide.
- No separate literature-review slide. Lit appears via `\framesubtitle` under example slides and parenthetical citations in alertblocks.

## Slide titles

Mixed by function: assertion titles for payoff/result slides; topic titles for scaffolding (notation, assumptions, results placeholders).

## Slide body

- Heavy use of `\begin{block}{...}` and `\begin{alertblock}{...}` for visual architecture.
- Math lives prominently. For an econometrics talk, the math IS the content — don't minimize it.
- Color coding: `\alert{...}` (red) for emphasis; `\textcolor{blue}{...}` / `\textcolor{red}{...}` for good-stuff / bad-stuff pairing.

## Hidden presenter notes

- I use `\note[item]{...}` extensively, often multiple per slide.
- Notes are conversational, first-person, full sentences — transcript-like.
- I build both versions: with notes for rehearsal, without for handout.
- **Writing the running script IS how I prepare.** Preparation = composing the note for each slide; the talk is the performance of that composed material. The visible slide stays sparse because the speaking content lives in the notes.

## Tables

Tables are large, colored, and often *are* the slide.

## Figures

- Two kinds: TikZ schematics drawn from scratch for conceptual figures; external plots (R, etc.) for simulation/empirical results.
- `\framesubtitle` to cite figure source.

## Appendix

Appendix slides labeled (`\begin{frame}[label=...]`); main-deck slides link via `\hyperlink{...}{\beamergotobutton{more}}`.

## How I end

Closing-slide title varies (Future Work / Conclusion / Thanks), but the penultimate slide should be substantive — don't end on a thanks-shaped void.

## The core philosophy: slide ↔ voice

- **The slide is a condiment to the speaker, not the main event.** The slide carries a minimal visual anchor — symbols, equations, terse block headers. The speaker carries the semantics — definitions, intuition, why it matters. The hidden `\note{}` items are the script for the voice channel.
- Every jargon term on a slide has a corresponding `\note{}` that defines or unpacks it verbally.
- A terse slide is NOT an unclear slide. Paper-reading norms don't apply to talks.
- The actual failure mode is a terse slide with nothing prepared to say about it.

## Pacing

**3 minutes per slide, always.** 60-min seminar → ~20 main slides; 75-min → ~25; 15-min → ~5.

## Core value

**Every talk is a job market talk.** No casual decks, no "it's just a seminar" softening; every venue gets the same standard.

## Anti-patterns (mocked in my bad-example deck)

1. Beamer sidebars with section titles.
2. Overly long slide titles that convey no information.
3. Dark-blue-bar / heavy default template.
4. Cite-everything literature-review slides.
5. Tables with 17 significant digits, tiny font, repeated numbers.
6. Reused paper figures distorted to fit the slide aspect ratio.
7. Lorem-ipsum walls of text.
8. Running over time and rushing the last 20 slides.
