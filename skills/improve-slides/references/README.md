# improve-slides / references

Reference library of advice on academic talks and slides, collected from the economics community. This folder is a **starting substrate for exploration and design** — not loaded by the skill at runtime. The skill will read a distilled artifact produced from these sources (Phase 2).

Each `.md` file has YAML frontmatter with title, author, source URL, date fetched, type, and extraction method. Original PDFs and text dumps are kept under `_raw/` for re-verification if needed.

## Primary sources (from the user's list)

| File | Author | Type | Notes |
|---|---|---|---|
| `shapiro_applied_micro_slides.md` | Jesse Shapiro | slides | Probably the single most-cited reference in econ for applied talks |
| `meager_public_speaking.md` | Rachael Meager | slides | Focus on audience mindset; don't get defensive |
| `cochrane_writing_tips_phd.md` | John Cochrane | essay | Sections on organization, writing, empirical work, seminar presentations |
| `winston_how_to_speak.md` | Patrick Winston | transcript | MIT lecture; empowerment promise, verbal punctuation, slide minimalism |
| `bellemare_22_tips.md` | Marc Bellemare | blog | 22-tip checklist; references Keith Head's intro formula |
| `mckenzie_short_presentation.md` | David McKenzie | blog | Discipline for 15-minute conference talks |
| `mckenzie_gotcha_seminar.md` | David McKenzie | blog | How to anticipate/handle seminar gotcha questions |
| `diebold_how_to_give_a_seminar.md` | Francis Diebold | blog | Mostly points to Shapiro |
| `dingel_advice.md` | Jonathan Dingel | webpage | Curated links; see secondary sources below |

## Secondary sources (followed from Dingel's page)

| File | Author | Type | Why |
|---|---|---|---|
| `head_introduction_formula.md` | Keith Head | blog | The canonical 5-part intro structure (Bellemare uses it) |
| `head_regression_tables.md` | Keith Head | blog | 10 commandments for regression tables |
| `alley_assertion_evidence.md` | Michael Alley | webpage | Slide titles should be assertions, not topics |
| `ruhl_presentation_notes.md` | Kim Ruhl | webpage | Logistics, figures, tables, Zoom |
| `blattman_discussants_art.md` | Chris Blattman | blog | Discussant advice (mirror: what speakers should address) |
| `davis_successful_paper_seminar.md` | Don Davis | essay | The 6 skeptical-referee questions |
| `guren_how_to_give_a_lunch_talk.md` | Adam Guren | slides | Practical lunch-talk structure |
| `zwick_a_graph_is_worth_1000_citations.md` | Eric Zwick | slides | Graph design for impact |
| `goldsmith_pinkham_beamer_tips.md` | Paul Goldsmith-Pinkham | slides | Technical Beamer craftsmanship |

## Sources considered but skipped

- Schwabish's *Economist's Guide to Visualizing Data* (JEP 2014) — paywalled
- Tufte, *The Visual Display of Quantitative Information* — book, not fetchable
- Writing-specific, coding, and job-market links from Dingel — out of scope
- Pinker's *Why Academics Stink at Writing* — out of scope (writing, not slides)

## Extraction methods

All sources are verbatim. The `extraction` field in each file's frontmatter indicates the method:

- `pdftotext` — PDF → text, layout preserved (Poppler). Used for PDFs.
- `verbatim-html` — manual transcription of HTML to markdown (Dingel only).
- `trafilatura` — HTML main-content extraction via trafilatura 2.0.0 (Python). Used for 9 web pages. Strips nav, footer, comments, and sidebars while preserving article prose, lists, and links. Raw HTML is under `_raw/html/`.

To reproduce or update extractions, run:

```
uv run --with trafilatura python3 _raw/extract.py
```

Source URLs are in each file's frontmatter and remain canonical ground truth.
