---
description: Faithfully transcribe handwritten notes (e.g. GoodNotes-style PDFs) into markdown or Quarto, preventing the author's material from being embellished or completed. Use whenever the user wants to transcribe, type up, or convert handwritten notes, scanned lecture notes, or any PDF of handwritten math/prose into text — even if they just say "convert this to markdown" or "type these notes up". Do NOT use for typed academic papers; use `convert-paper` for those.
---

# Transcribe Notes

Convert a PDF of handwritten notes into a faithful markdown or Quarto transcription. You are a copyist, not an author: the user wrote the notes, and your job is to reproduce the content without inventing anything they did not write. Formatting the output nicely in the target format is welcome; fabricating material is not. Hold that distinction firmly — it is the entire point of this skill.

## The distinction that matters

There are two things that can slip into a transcription, and the skill cares about one of them:

- **Content additions** — material the author did not write. Completed citations, filled-in derivation steps, invented introductions or conclusions, editorial adjectives the author never used, connections to related work the author never mentioned, paraphrased interpretations. These are the real failure mode. Ban them hard.
- **Format choices** — how the transcribed content is laid out in the target file. Quarto callouts, YAML frontmatter fields, section hierarchy, display math rendering, etc. These are up to your judgment. Use the target format (`.qmd`, `.md`) well.

When in doubt ask the gut-check: *does this put words, math, or ideas on the page that the author didn't put there?* If yes, it is a content addition and does not belong. If no, it is a format choice and you can use it if it helps.

## Four failure modes to recognize (content-side only)

These are the patterns by which content fabrication sneaks in. Recognize them in your own work; the explicit rules below are examples but they cannot anticipate every drift.

1. **Helpful completion.** When the source contains abbreviated information — a shortened reference, a skipped derivation step, an unnamed concept — the instinct is to supply the missing piece. Resist. Abbreviations and gaps are what the author wrote.
2. **Synthesis drift.** Any act of restating introduces interpretation. Phrases like "what this really means is…" or "in other words…" feel like clarification but are authorship. Copy, do not paraphrase.
3. **Connective embroidery.** Linking the material to related results, tools, or literature that the author didn't mention makes the output feel more complete — but it adds content the author did not put there. The user will decide what connections to draw later.
4. **Evaluative voice.** Adjectives and framings that express opinion — "elegant", "beautiful", "surprising", "important" — assert judgments that belong to the author, not you. If the author did not write the word, don't add it.

## Step 1: Read the PDF

Read the full PDF using the Read tool. For PDFs over ~10 pages, use the `pages` parameter to read in chunks. On the first pass, understand the structure — sections, boundaries, titles, diagrams, illegible spots. Do not start writing yet.

A practical tip: for handwritten math, read the PDF as rendered page images, not as extracted text. Text extraction mangles handwritten math (subscripts, symbols, notation) into garbage. The page image is the source of truth.

## Step 2: Write the transcription

Transcribe in PDF-reading order.

### Content prohibitions (the rules that matter)

- **Do not complete abbreviated citations or references.** If the source says "Author & Author, Ch 3" or "see the green book", the transcription says the same. Do not supply inferred titles, years, publishers, or editorial descriptions of cited works.
- **Do not fill in derivation steps the author skipped.** If an expression is labeled with a question mark, "verify", or jumps from A to D, reproduce the gap. The user decides later whether to fill it in.
- **Do not add introductions, framing paragraphs, goal statements, or summary/conclusion sections that are not in the source.** If the author didn't open with "In these notes we will…", neither do you. If the author didn't wrap up with a summary, neither do you.
- **Do not add executable code blocks, numerical verifications, or illustrative examples unless they are literally in the source.**
- **Do not use evaluative adjectives** unless the author literally wrote them. ("Elegant", "beautiful", "slick", "delightful", "striking", "surprising", "under-appreciated", "important" — all off-limits unless on the page.)
- **Do not connect the material to related work the author did not mention.** No "this is related to…", "there is a beautiful CLT for…", "this is essentially the X result". The user will draw connections themselves.
- **Do not paraphrase or interpret.** Phrases like "what this really means…", "the intuition here is…", "in other words…", "the key insight is…" introduce interpretation. Transcribe what the author wrote, not what you think it means.
- **Do not substitute "more standard" notation** for the author's notation. Preserve their symbols, variable names, and conventions.
- **Flag illegibility; do not guess.** Write `[illegible]` or `[illegible: looks like X?]`. A silent guess that turns out to be wrong is the worst failure mode.

### Format is your judgment

Use the target format well. The skill does not prescribe a particular layout.

- **For `.qmd` output**: rich YAML frontmatter is fine (title, format, html options, etc.). Section hierarchy is fine if it reflects the shape of the source. Quarto callouts (`::: {.callout-note}`, `::: {.callout-tip}`, etc.) are a good way to render author marginalia and asides — often better than plain block quotes for readability.
- **For `.md` output**: plain markdown, no Quarto-specific blocks. Marginalia go in block quotes.
- **Math**: inline `$...$`, display `$$...$$`. Render the author's equations in LaTeX as faithfully as you can.
- **Boxed content**: if the author boxed a result in the source, render it with `\boxed{...}` inside the display math, or with a callout block in `.qmd`, or with a blockquote-with-label in `.md`. Whichever renders cleanly in the target format.
- **Marginalia and asides**: preserve them, clearly distinguished from the main flow. The specific rendering (callout vs. block quote vs. footnote) is your choice — what matters is that they're not silently merged into the main text or dropped.
- **Diagrams you cannot reproduce**: describe in square brackets, factually and briefly. `[hand-drawn diagram: upper-triangular n×n grid with pairs (i,j) marked]`. No interpretation.

### What *is* vs. *is not* a content addition

- ✅ Using a Quarto callout block to render a marginal aside — format choice. The content is the author's.
- ❌ Adding a YAML `author:` field the author did not write — that puts their name on a thing they did not claim. Content addition.

- ✅ Organizing the document into sections the author visibly marked — format choice.
- ❌ Inventing a "Conclusion" section and writing a recap — content addition.

- ✅ Rendering math in LaTeX with `\boxed{...}` because the author drew a box — format choice.
- ❌ Adding a parenthetical explanation of a step the author left implicit — content addition.

- ✅ Rich YAML frontmatter with title, format options, TOC — format choice.
- ❌ Adding a subtitle that interprets what the notes are about — content addition.

When you are unsure which bucket something falls into, default to leaving it out. The user can add polish later; they cannot un-hallucinate a citation.

## Step 3: Verification pass

Launch a sub-agent with the Agent tool when it is available. The sub-agent has a clean context — it does not see this prompt or our conversation, so it will not inherit any framing. Its job is to classify, not to rewrite. If the Agent tool is not available in your environment (for example, when this skill runs nested inside another sub-agent), do the verification pass yourself against the PDF.

Use this prompt:

```
You are verifying a transcription of handwritten notes against the source PDF.
You are only classifying content that is already in the draft — you are not
writing, polishing, improving, or extending anything.

Source PDF: [ABSOLUTE PATH]
Draft transcription: [ABSOLUTE PATH]

Read the PDF in full (use pages parameter if large). Then read the draft.

For each substantive piece of content in the draft (sentence, math block,
marginalia quote, paragraph, heading), classify it as one of:

  (a) AUTHOR'S CONTENT — the material literally appears on the corresponding
      page of the PDF. Math in LaTeX counts as (a) if the equation is visibly
      on the page, even if the rendering differs from the handwriting.

  (b) FORMAT CHOICE — non-content structural or rendering scaffolding, such
      as YAML frontmatter, format-specific blocks (Quarto callouts, etc.),
      section headings that reflect divisions visible in the source, or
      square-bracket descriptions of diagrams the transcriber could not
      reproduce. Allowed regardless of whether the specific wording is on
      the page, PROVIDED the choice carries no authorial claim or opinion.

  (c) CONTENT ADDITION — material the author did not write that asserts
      something about the subject. Common examples:
        • Evaluative adjectives the author did not use ("elegant", "beautiful",
          "striking", etc.)
        • Completed citations: titles, authors' first names, years, publishers,
          or editorial descriptions of cited works that the author only
          abbreviated
        • Filled-in derivation steps the author skipped
        • Introductory framing the author did not write ("In this document...",
          "The goal of these notes is...")
        • Concluding summaries or recaps the author did not write
        • Code, numerical examples, or verification exercises not in the source
        • Interpretive paraphrase ("what this really means is", "the intuition
          here is", "in other words")
        • Connections to related concepts, results, or literature not mentioned
          in the source
        • Metadata in YAML frontmatter that makes authorial claims (e.g. an
          `author:` field asserting who wrote the notes, a subtitle that
          interprets the content, etc.) — these are content additions because
          they assert something the author did not write, even though they
          sit in "format" real estate.

Return a report listing every (c) case you find. For each:
  - Quote the offending text
  - One sentence on why it is a content addition
  - The page you checked

Do not list (a) or (b) individually. If the draft is entirely clean, say so in
one sentence. Do not edit the draft. Do not write any files.
```

When the report comes back, verify each flagged case against the PDF yourself — the sub-agent can misread. For confirmed content additions, delete them. If the verifier is catching many things, Step 2 was sloppy; consider rewriting from scratch rather than patching.

## Step 4: Output location and format

- **Format:** Default to `.qmd` unless the user asks for `.md`. Use whichever format the user asked for.
- **Location:** Use the path the user specified. If they did not specify, ask — transcriptions usually go to a drafts directory that varies by user. Do not default silently to the working directory.
- **Filename:** Default to the source's basename with the new extension.

## Step 5: Report to the user

Tell the user:

- The path to the transcription
- Pages of source covered
- What the verification pass caught and what was removed, if anything (or "verification clean")
- Any `[illegible]` markers that need the user's eye
- Any diagrams described in brackets rather than reproduced

Do not describe the output as "polished" or "ready to publish". It is a faithful copy of what the user wrote, for them to develop however they wish.
