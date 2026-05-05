---
title: "Synthesis of advice on academic talks"
author: "Claude (synthesis of the references in this folder)"
note: |
  This is an LLM-generated synthesis of the 18 source documents in this folder.
  Any characterization of a specific author's position should be checked against
  the original source — see the corresponding `.md` file (frontmatter has the
  source URL and extraction method) for the verbatim text.
---

# Synthesis of advice on academic talks

A cross-cut of the 18 references in this folder, organized by topic. Each item is tagged:

- **Consensus** — most/all sources agree. These are the safest recommendations.
- **Majority / Dissent** — most agree but at least one prominent source disagrees. Noted with names.
- **Idiosyncratic** — a distinctive claim from a single source that others don't address (not necessarily contested — just unique).

Source abbreviations: Shap (Shapiro), Meag (Meager), Coch (Cochrane), Wins (Winston), Bell (Bellemare), McK-S (McKenzie short), McK-G (McKenzie gotcha), Ding (Dingel), HeadF (Head intro), HeadR (Head tables), Alley, Ruhl, Blat (Blattman), Dav (Davis), Gur (Guren), Zwi (Zwick), GP (Goldsmith-Pinkham), Dieb (Diebold, just points to Shap).

---

## 1. The central goal of a talk

**Consensus.** The audience should leave with (a) one clear bottom-line take-away, (b) knowing why they should care, and (c) knowing why they should believe it. Say this in concrete terms, not abstractions. Shap: "Have a bottom line — a single qualitative or (ideally) quantitative take-away." Coch: "Figure out the *one* central and novel contribution." Gur: "at most three" take-aways, the "through line." Zwi: "people only remember one idea from a paper (at best). That idea better be in a graph." Wins (for job talks): you have 5 minutes to convey vision (a problem people care about + something new) and evidence you've done something.

**Consensus.** You are selling the work. Meag: "As soon as you are standing in front of a room full of people who do not know what you know, or believe what you believe, you are in sales." Bell: "Giving talks is the most effective way to communicate your excitement about your research." Wins: inspiration = someone who exhibited passion about what they were doing.

**Consensus.** The audience cares about themselves, not you. Meag: "Your presentation is not about you... it's about them." Coch: implicitly throughout — readers/audience are busy, impatient, skimming.

---

## 2. The introduction (first 3–5 slides)

### What everyone agrees on

- **Get to your point fast.** Coch: "Here's the rule: There should be nothing before the main result that a reader does not need to know in order to understand the main result." Coch on seminars: "Most seminars are a disaster. They start with pointless motivation and policy implications…" Shap: "Make sure the audience *cares* about your research question… by the time you finish the intro." McK-S: within 15 min, tight narrative; "you don't have academic seminar time."
- **State a clear research question.** Shap: "State a research question" (policy/counterfactual, a deep parameter, or a theoretical test). Dav: "What is the question that you want to answer? If it takes you more than a few sentences, you likely have not thought about it hard enough."
- **Convey the contribution explicitly.** Shap: "Outline what your paper does and why… convey why you have something to add." Coch: give the *fact* behind the result, not the abstract claim. Dav: "What do you have to say about the problem that is new?" HeadF: "Value-Added" paragraph is "the most important one for convincing referees not to reject your paper." Wins: "vision" (problem + new approach) in 5 minutes.
- **Motivate with anecdotes/facts/policy questions, not with literature.** Shap: "anecdotes, facts, policy questions." Bell: Keith Head's hook. HeadF: Hook = "Y matters / is puzzling / is controversial / is big."
- **Avoid "clearing your throat."** Coch: no "Financial economists have long wondered if…" / "The literature has long been interested in…" / "this issue is important for policy." Gur: "Don't apologize at the start. Of course it's preliminary."
- **Keep literature review minimal or absent.** Bell: "Never, ever have a literature review in your slides." McK-S: "Really, really minimal. If you do it at all, choose only the papers that you are either going to build on in a major way or contradict." Coch: "You don't need any literature review or motivation in a seminar." Gur: "Skip the lit review slide (but have it to skip over), incorporate key cites into intro." HeadF: antecedents are part of the intro but only the *essential* ones.

### Disagreements

- **Should you preview results?** Majority YES (Shap, Bell, Ruhl, Gur, McK-S implicitly): "Preview of findings… assume the audience is about to leave; make sure they walk out with something" (Shap). "Always provide a preview of your results. This isn't a murder mystery" (Bell, quoted by McK-S). "Let the audience know up front what the resolution will be. Otherwise, the audience will spend the seminar trying to guess it" (Ruhl). Gur: intro should "preview results and economic intuitions." **Dissent: Coch** — "Don't 'preview' results. It wastes time; why say it twice rather than say it once, right?"
- **Separate outline slide?** Bell: "Always have an outline slide, unless you use a Beamer theme that shows the outline on top." Gur: "Formal outline of rest of talk is matter of personal taste. But should give sense of where you are going." Coch doesn't explicitly weigh in on talk outlines but argues against roadmap paragraphs in the paper's intro. GP: shows code for a per-section table-of-contents. No strong dissent, but clearly optional.

### Idiosyncratic

- Dav's 6 referee questions are the only source that gives an explicit checklist of what the intro must answer: *What is the question? Why should we care? What's new? Why should we believe you? How convinced should I be? In what way should I change my view?*
- Wins: start with an **empowerment promise** — "tell people what they're going to know at the end of the hour that they didn't know at the beginning." Don't start with a joke (people's laptops are still closing).
- Shap: "Applied research questions are motivated by economics and not the economics literature." (Not "what happens if we apply model X to industry Y?")
- Gur: "In 3–5 slides" — tightest bound on intro length.

---

## 3. Body of the talk

### What everyone agrees on

- **Nothing before the main result that isn't needed to understand it.** Coch states this as "the rule." Shap's whole talk is essentially an illustration.
- **Limit the model/theory to what you use.** Coch: don't write a general model and then specialize — "Work out only the specialized model that you actually take to data." Bell: "If you have a theoretical model in the context of an empirical paper, unless your theory is your main contribution, it might be sufficient to just present your assumptions and testable predictions, and have your full-blown model in your appendix."
- **Model/identification must be *explicit*.** Shap devotes multiple slides to this: "Be Explicit / Be More Explicit / Be Even More Explicit" — write the equation, define the fixed effects, write `E(ε|X, α, δ)=0`. Coch: "Identification, Identification, Identification. Describe your identification strategy clearly." Gur: "Not clearly introducing notation is a common pitfall." HeadR: regression tables must show dep var and estimation method.
- **Don't show your "underwear."** Shap: "No one wants to know how you processed the data." McK-S: "You don't have time to go through the nitty gritty of the data." Coch (empirical): "Do not do warmup exercises, extensive data description (especially of well-known datasets), preliminary estimates, replication of others' work." Gur: "skip how you solve your model."
- **Do credit novel data, measurement, or sources of variation.** Shap: "Be sure to get credit for novel data, new ways of measuring, new sources of variation."
- **Pause before key pivots to discuss vulnerabilities — briefly.** Shap: "Discuss the most important vulnerabilities of your modeling approach. *Do not* try to anticipate every possible criticism." Gur: "Be an academic. Do not oversell. Be the first to criticize your own research." Meag: "All ideas and all people are flawed. Sell on advantages, admit flaws where necessary."
- **Use transitions.** Gur: "Transitions between sections are absolutely critical." Wins: "verbal punctuation — landmark places where you're announcing it's a good time to get back on [the bus]." Wins: **cycling** — go around an idea multiple times because "at any given moment, about 20% of you will be fogged out." (Gur's version: "Signpost, signpost, signpost.")
- **Build a fence around your idea** (Wins) — distinguish it from similar ideas so the audience doesn't confuse them.

### Disagreements

None substantial on body structure. Everyone wants you to get to the main result quickly, with the theory/model/data minimized to what's essential. The real dissent is on whether to *preview* the main result (see §2).

### Idiosyncratic

- Wins: **empathetic mirroring** theory of why chalk > slides ("mirror neurons" — you can feel the presenter writing on the board).
- Shap: the "Even Better If" move — "You can lay out explicit economic assumptions that justify your econometric assumptions."

---

## 4. Conclusion

### What most agree on

- **Keep it short.** Coch: "Thus, conclusions should be short and sweet. Do not restate all of your findings." Bell: omit the generic "Questions?" or "Thank You!" slide. Wins: the final slide should be a **contribution slide** (not "conclusions," "thank you," or "acknowledgments").
- **End on a high note.** Gur: "Do not end on something weak. Too often people put in 'extensions' or 'future work' that is muddled and vague that ends on a low note."
- **Don't just list co-authors at the end.** Wins: "when you show a whole gigantic list of collaborators at the end of a talk, it's a kind of let down because it suggests that nobody knows. Well, did you do anything significant? … recognize your collaborators on the first slide."

### Disagreements

- **Should you say "Thank you"?** Wins: no — "it's a weak move"; suggests the audience stuck it out from politeness. Bell: "thank people for their time and attention either at the beginning or at the end." No strong dissent among others; Coch doesn't address this.

### Idiosyncratic (Winston)

- Wins: **Winston's star** — to be remembered, your work needs a Symbol, Slogan, Surprise, Salient idea, and Story.
- Wins: **how to stop** — salute the audience, tell a joke (audience has adjusted to your voice by now), or use convention (benediction, "ite missa est"). Do NOT end with "thank you."
- Wins: "There's nothing wrong with ending early." (Coch agrees in passing: "There's nothing wrong with ending early!")

---

## 5. Slide-level design

### What everyone agrees on (near-universal)

- **One idea per slide.** Ruhl. Gur: "Put only what is essential for the audience to know." Meag: "A slide should contain as little information as possible, conditional on it conveying your point at a glance." Coch: don't have bullets for every word. GP: "Better to make one point well on a slide than to overwhelm an audience with text."
- **Don't read your slides aloud.** Bell: "Do not read your slides. Do not learn them by heart." Wins: "reading will just annoy [the audience]." Meag: implicit. Coch: slides with a bullet for every word "forces you into a preplanned order."
- **Minimize text; maximize white space.** Wins: "too many words on the slide" is the single most common crime. Gur: "Do NOT fill slides to the brim. White space is important." GP: "Don't change the font size to fit the text. You're likely putting too much text if you do." Meag: "Never write anything on a slide the audience cannot read."
- **Slide titles should state the message ("assertion"), not the topic.** Alley: the core assertion-evidence idea; Alley reports a treatment effect from this. Ding: "I like slide titles to state conclusions, not topics. Instead of 'skill premia and city size', title the slide 'Skill premia are higher in larger cities'." Ruhl: "Use titles like 'firm decision problem' or 'fact #1: Large firms are R&D intensive.'" Gur: "Titles should give main take away of slide in one line. Bad: 'Results,' 'Simulations,' 'Theorem.' Good: 'Sticky Prices Cause Quantity Adjustment, Non-Neutrality.'" Zwi: sometimes the message works as the title.
- **Fonts must be large enough.** Wins: "35 is beginning to get too small… 40 or 50." GP: at least enough that you don't have to shrink to fit text.
- **16:9 aspect ratio.** Ding: `\documentclass[aspectratio=169]{beamer}`. Ruhl: "Most projectors are now set up for 16×9." GP: "These slides are in beautiful 16:9… it's much more modern looking."

### Majority view with one dissent

- **Don't overload slides with bullets.** Universal consensus. Even Coch — who is otherwise austere — agrees: "Don't make slides with a bullet point for every word."

### Idiosyncratic

- Wins: the "print it out and lay it on a table" test for checking whether a talk is too heavy.
- Wins: the *hapax legomenon* slide — "the kind of slide you can get away with exactly once" (e.g., one deliberately impenetrable slide to make a point about complexity).
- Ruhl: **buttons are dangerous** — don't count on mouse access; distracting; minimize them.
- GP: **transition frames** between sections; **wideitemize environment** for enforced spacing; store colors in LaTeX so they're consistent.

---

## 6. Tables

### Consensus

- **Graphs beat tables whenever possible.** Shap: "Use figures wherever possible." Bell: "a picture is really worth a thousand words." Meag: "graphs > tables." Zwi: "Graphs are higher resolution data reporting devices than regressions." McK-S: "Sometimes, taking that really packed table which is currently in 12 point font and turning it into a graph is going to help."
- **Focus the presented table on the coefficient(s) of interest.** Bell: "Tables of empirical results should focus on your coefficient(s) of interest… 'Control Variables? Yes.'" HeadR: "If necessary, place some of your control variables in an auxiliary table." Shap: "Not to show coefficient on every control variable (unless these tell an important story)."
- **Never paste paper tables into slides as-is.** Bell: "Never cut and paste a table from your paper onto a slide." (quoted in McK-S as AEA CSWEP advice) Meag: "Slide tables will look different to paper tables." Ruhl: minimize sig digits for presentation. GP: Use `\makebox` with tabular; don't use the `table` environment.
- **Limit significant digits.** Coch: "4.56783 with a standard error of 0.6789 should be 4.6 with a standard error of 0.7." Ruhl: "If it is not important that Z=3.122 compared to Z=3.123, go with Z=3.12 or even 3.1." HeadR: "coefficients should only use the first two or three places to the left or right of the decimal point."
- **Standard errors below coefficients, in parentheses** — not in a separate column. HeadR. Coch: "every important number should include a standard error."

### Specific disagreements on significance notation

- HeadR: "Use 'a' (1%), 'b' (5%), and 'c' (10%) superscripts… Using multiple asterisks (***) to display statistical significance wastes scarce horizontal space. A table stuffed with asterisks looks like you are showing off." McK-S (quoting CSWEP): use asterisks. **→ Low-stakes disagreement.**
- HeadR: "Display standard errors, not t-statistics or p-values." Coch agrees on SEs.

### Idiosyncratic

- HeadR: "Insert key tables inside the body of the paper" (not at the end).
- GP: row-by-row or column-by-column reveal via `\onslide` for step-through tables; Tikz highlights for cells.

---

## 7. Figures / graphs

### Consensus

- **Graphs communicate patterns better than tables.** Universal. Coch: "Good figures really make a paper come alive." Bell: "a picture is really worth a thousand words." Zwi: the whole point of his document.
- **Labels must be large enough and axes must be labeled.** Coch. Ruhl: "Use big labels on figures (axes labels, legend text,...). The default size you use for the paper is too small." Zwi: "Label your axes. Use precise language to describe the variables in the graph and their units of measurement."
- **Design for colorblindness.** ~8% of males are red-green colorblind. Ding (is himself red-green colorblind). Ruhl. Zwi: "Don't forget color-blind and black-and-white readers." GP: "The traditional red-blue colors are bad for those who are color blind. Crib from the above [palette]!"
- **Squint-test your slides.** Ruhl: "Now pretend you are old: squint at the slides. Is everything still clear?"
- **Label lines directly on the graph; avoid legends.** Ruhl: "If you only have two or three lines on a figure and they are clearly distinct, label the lines with text directly on the figure, rather than use a legend." Zwi: "Avoid legends if you can. Label series directly on the graph." Gur: "always explain [figures] to audience, verbally saying what each axis is and what each line is."
- **Consider logs, normalization, alternative scales.** Ruhl: "Would this figure be better in logs? Normalized by size/sales/employment/population?" Zwi: "choose axis ranges deliberately to support the message."
- **Don't use dotted lines or dashes for volatile series.** Coch.
- **Different figures for the paper vs the slides.** Ding: "The figures and tables that are optimal for your paper are rarely also optimal for your slides. Produce distinct versions." Gur agrees implicitly.

### Idiosyncratic

- Zwi's "Tufte" lineage explicit: "What would Tufte do?" Ding also points to Tufte.
- Zwi: "Master the art of binscatter." "Avoid twin y-axes."
- Zwi: "If you do not have a clear, concise graph that illustrates the central mechanism in your model, you (probably) do not have a clear, precise understanding of the central mechanism in your model."
- Zwi: "Try to use a graph in every slide."
- GP: Tikz for annotations and research-design diagrams.

---

## 8. Notation & math

### Consensus

- **Define notation clearly and refer to meaning, not symbols.** Gur: "Throughout the talk, try to refer to notation by what it means rather than by its greek letter. Example: Your slide can say σ, but say 'inter-temporal elasticity of substitution' out loud instead of 'sigma.'" Coch: "define them clearly in an easy-to-find place. It's best to give them a name too."
- **Keep math minimal.** Coch: "The less math used, the better. The simpler the estimation technique, the better." Meag: implicit.
- **If you show an equation, make it central / colored / annotated.** Gur: "Can you label the pieces of the equation or use color to bring out intuition?" GP: "Try adding color and text to highlight the relevant formula."

---

## 9. Delivery (voice, body, pace)

### Consensus

- **Speak slowly, loudly, clearly.** Coch: "Speak loudly, slowly and clearly." Meag: "Be loud enough that they can hear you. Be slow enough that they can process what you say." Gur: "Speak slowly and clearly. Be economical with your words."
- **Look at the audience.** Meag: "Look at the audience, and talk to the audience." Ruhl's laser-pointer advice (from Wins): "You can't use a laser pointer without turning your head and pointing it at something, and when you do that, you lose contact with the audience."
- **Don't stand in front of slides.** Meag. Gur: "Stand to audience's left of slides."
- **Use your voice for emphasis — don't be monotone.** Gur. Wins: implicitly throughout.
- **Pause only deliberately.** Shap: "No pauses. Unless you really want to stress something." Wins: the 7-second pause after a question is fine ("standard amount of time").
- **Conversational tone; don't memorize.** Bell: "Keep the tone of your presentation conversational. Abstain from making jokes: as a grad student, you want to signal that you have competently investigated an important question." Wins: don't start with a joke (people aren't ready yet).
- **Own the room.** Meag: "Take ownership of the room. You are responsible for what happens during your talk. This is your time."
- **Don't pace.** Meag: "Do not pace around the room. It makes you look nervous and cuts you off from the audience." Gur: "Do not pace, move around a lot."
- **Hands out of pockets / visible.** Wins: gives the cultural anecdote about Serbia; hands in pockets suggests concealing a weapon. Use the board or a prop as a target for your hands.

### Disagreement on humor

- Bell (for grad students): "Abstain from making jokes." Wins: you *can* tell a joke at the end ("people have adjusted themselves to your voice parameters"). Blat (for discussants): "Feel free to entertain… Have fun, don't make fun."

### Idiosyncratic (Winston)

- Wins: don't use a laser pointer — "you lose contact with the audience." Put an arrow on the slide instead.
- Wins: express passion. "What I saw from everyone is that they were inspired when someone exhibited passion about what they were doing."

---

## 10. Q&A

### Consensus

- **Listen to the whole question.** Coch: "Listen to the questions, all the way to the end, then count to three before answering." Gur: "Make sure you understand the question… Do not be afraid to ask for a clarification." Meag: "Don't interrupt or assume you know what someone will ask. Demonstrate 'active listening'."
- **Don't immediately capitulate when questioned.** Meag: the "I can change it!" problem — "the person who asks this wants you to explain your reasoning, not immediately capitulate." (But also: give a 1-sentence explanation, not a life story.)
- **Admit when you don't know.** Bell: "If you don't know, say that you don't know. If your answer is tentative, explain that your answer is off the top of your head." Meag: "it is better to concede the point. Fine to say 'I need to think about that.'" Gur: "Quality of response matters more than speed."
- **Don't get defensive.** Meag: "Criticism of the work is not criticism of you… There is nothing your audience hates more than when you make things about you." Gur: "Do not treat questions as the start of a confrontation." Blat (from discussant's side): "Be constructive."
- **Defer off-topic questions.** Bell: "If a question is obviously of little interest to most people, or takes you too far afield, politely offer to discuss it with the person who asked after the talk." Meag: "Can say 'I don't think we'll resolve this now, let's discuss offline' if you have tried to resolve a question twice already."
- **Keep a notepad handy.** Coch: "You may not have a quick answer to every question, and some questions may point to good things to change in the paper." Gur: "Write down every question you get in a talk."

### Idiosyncratic

- **Specific gotcha preparation (McK-G):** placebo checks for exogeneity; show characteristics of compliers for LATE-vs-ATE; disciplined speculation + modeling for SUTVA; check that clustering matches experimental design. These are *technical* defenses not found in any other source.
- Dav: the "skeptical referee" framing itself is distinctive.

---

## 11. Practice / preparation

### Consensus

- **Practice out loud, timed.** Bell: "Practice over and over, and time yourself." McK-S: "Practice. This is the great thing about a 15-minute talk: You can actually afford to run through it, out loud." Gur: "Practice Out Loud. Practice speaking concisely and clearly." Coch: implicit. Wins: "practice is important."
- **Your advisor is NOT the ideal practice audience.** Wins: "your faculty supervisor is not a very good person to help you debug a talk because they, in fact, know what you're doing. And they will, in fact, hallucinate there's material in your presentation that isn't there." Gur: "Practice With Friends (After Practice Alone)."
- **Anticipate difficult questions.** Gur: "Practice answers and practice again in half as many words." McK-G: a catalog of standard questions to prepare for.
- **Give the talk the time it deserves.** Gur: "Spend at least a week crafting, practicing, and honing." Gur: "Improving your results by ε, running another robustness test or extension, etc. is nowhere near as important as communicating your ideas effectively."

### Dissent on own practice

- Bell: "I never practice my talks and I have done reasonably well following this foolhardy strategy, but this does not mean you should be equally foolhardy." → Explicit acknowledgment that practice is essential for the learner even if seniors can skip.

---

## 12. Physical / logistical

### Idiosyncratic (Winston, Ruhl)

- Wins: **case the room** beforehand. "Keep the lights full up. It's extremely hard to see slides through closed eyelids."
- Wins: **well-lit room**, roughly half full or more (not echoing with empty seats).
- Wins: 11 AM is ideal.
- Ruhl: every seminar room has a PC — "if you normally work on a Mac, make sure you know your way around windows." Open slides in a PDF viewer, not a browser. `Ctrl+L` for full screen.
- Ruhl: bring your own presentation remote (especially for job market). Know which button is the laser.
- Ruhl: for Zoom, `Ctrl+Alt+Shift+H` hides the video and meeting controls.

---

## 13. Meta / mindset

### Consensus

- **Don't try to show how hard you worked.** Meag: "don't try to show how hard you worked. This is boring for the audience which makes them think you don't respect their time." Shap: "Be sure to get credit for novel data… but no one cares that this dataset took a long time to download." Coch: "A good paper is not a travelogue of your search process."
- **Present the work you have, not the work you wish you had.** Meag: "Nobody else knows what you wanted to get done but couldn't: that information is not in their minds. Do not put it there." Coch: "Don't speculate; the reader wants to know your facts not your opinions."
- **Don't oversell.** Gur: "Be the first to criticize your own research." Meag: "Sell on advantages, admit flaws where necessary."
- **Don't assume the audience knows what you know.** Meag: "Grad students often vastly overestimate what the audience knows." Coch: "The most important thing in writing is to keep track of what your reader knows and doesn't know. Most Ph.D. students assume far too much." Shap: the "Too Much Detail" slide makes this point by contrast with "Good Level of Detail."
- **Confidence ≠ perfection.** Meag: "Expect to make a few dumb mistakes every presentation. Then when you fumble a question, you can think 'I expected this.'" Gur: "Be friendly and collegial but authoritative."

---

## 14. Slide count and pacing — the clearest quantitative disagreement

Direct contradictions in how many slides and at what rate:

| Source | Rule |
|---|---|
| Bell | "~1 slide per minute… most of my seminar presentations have fewer than 60 slides [for 75 min]." |
| Ding | "Budget at least 2 minutes per slide. A 60-minute talk should have about 25 slides." |
| Ruhl | "Plan on 2-3 minutes per slide. An hour-long talk might be just 20 slides." |
| Gur | "Less than one slide per two minutes you have allocated." |
| Coch | "You have to leave slides up for a decent amount of time in order for people to digest them. That means you will not be able to put up 1 slide per minute!" |
| McK-S (15-min) | No more than ~15 slides. |
| GP | Not prescriptive; warns against step-through slide bloat. |

**Range:** roughly 0.5–1 slide per minute at the loose end (Bell), 0.33–0.5 at the strict end (Ding, Ruhl, Gur, Coch). **~2 min/slide is the modal advice for seminars.** Bell is the outlier in the loose direction.

The skill should probably surface this range rather than picking one number.

---

## 15. Other useful disagreements to surface

1. **Preview of results:** Yes (Shap, Bell, Ruhl, Gur, McK-S) vs. No (Coch). Real stakes: Cochrane's argument is that a preview wastes time; the majority view is that without it the audience gets lost.
2. **Outline slide:** Usually yes (Bell, Gur, GP). Coch doesn't use roadmap paragraphs for papers; not explicit about talks.
3. **"Thank you" slide / saying thanks:** Skip (Wins, Bell) vs. thank at start or end (Bell as alternative). No one insists on a "Questions?" slide.
4. **Humor:** Grad students should abstain (Bell); fine at the end once voice is calibrated (Wins); fine for discussants (Blat).
5. **LaTeX/Beamer vs PowerPoint:** Bell, Gur, Ding, GP all advocate Beamer. No one argues for PowerPoint; but Alley's assertion-evidence framework is PowerPoint-native.

---

## 16. What's *not* covered by this corpus

Worth noting for any future skill design:

- **Specific field norms (theory vs. applied vs. empirical micro vs. macro)** — Shap is applied-micro; Gur is macro-facing; Bell notes theory-specific advice exists (William Thomson). No theory-specific guide in the corpus.
- **Diversity / inclusion in talk delivery** — not addressed.
- **Online / Zoom talks** beyond Ruhl's brief note — not deeply treated.
- **Posters** — Bell has one tip; otherwise absent.
- **Discussant role** (Blat covers it, but from the discussant side, not how to anticipate discussants).

---

## Summary of the strongest signals

If a skill had to reduce this to 10 imperatives that would apply to *any* economics talk, the ones with essentially no dissent are:

1. Make the take-away obvious and concrete within the first few minutes.
2. Eliminate or radically minimize the literature review.
3. Nothing in the slides that isn't needed to understand the main result.
4. Slide titles should state the message, not the topic.
5. One idea per slide; lots of white space; legible fonts.
6. Graphs > tables whenever possible; labels large; colorblind-safe.
7. Don't read your slides.
8. Don't oversell, don't get defensive, don't make it about you.
9. Practice out loud with someone who doesn't already know your work.
10. Appendix slides let you keep the main deck short while being prepared for questions.

The rest is variation along known axes (slide count, preview y/n, lit review presence, humor, thank-yous).
