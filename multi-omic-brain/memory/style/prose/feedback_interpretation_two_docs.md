---
name: feedback_interpretation_two_docs
description: Results interpretation = two docs — thorough reviewer record (methods, every table, caveats) + reader doc (intro → results → brief discussion; captioned figures with how-to-read, plain-language tables); proteins named readable-name (code)
metadata:
  type: user-feedback
---

Every interpretation ships as two documents:
1. Reviewer doc — thorough, methods-heavy: every table, caveat, source. For collaborators, reviewers, LLMs (e.g. `<NN>_interp<parent>_DIABLO_<variant>_final.Rmd`).
2. Reader doc — next script number, for mixed backgrounds who get lost in prose. Order: short general intro (disease, data, method in plain words) → results assessment (model performance, comps side by side) → features moving together (concerted trends, group-level plots) → biology ranked by confidence + agreement with other analyses → brief summary of most interesting findings + next step. Code hidden, short paragraphs, few numbers, figures carry the story (e.g. same dir, `<NN+1>_interp<parent>_DIABLO_summary.Rmd`).
Both docs: proteins named readable name followed by code/table label, e.g. "vascular adhesion protein-1 (VAP-1)".

Reader-doc figures and tables:
- Every figure (knit-specific; saved `ggsave` copies for slides follow [[rule_plot_titles_and_axes]] standalone rules): labelled chunk + `fig.cap` (bookdown numbers it); caption says how to read the plot (what a dot is, what each side/direction means) + one line per A./B. panel. Short title + subtitle. Chunk `fig.width`/`fig.height` = `ggsave` size, else HTML default (7 in) cuts titles.
- Direction claims in captions (e.g. which side cases sit) computed from the data, not hand-typed; check rendered plot against caption.
- Link/correlation scatterplots: short reading guide before figure (rising line = positive r, both up together; falling = negative r, one up as other down; tighter around line = stronger; r −1 to 1, 0 = none); strip names `x:` and `y:` feature + r; group-average diamonds show which end of link cases sit on.
- Count/tier tables: plain-language `What it means` column per row + caption saying read order.
- Data-source column = platform (SomaScan, Metabolon, Nightingale, Genetic risk score), not data type.

Script naming for interp docs → `CLAUDE.local.md`. Method-specific runbooks: `multi-omic-brain/protocols/diablo_interpretation_protocol.md`, `multi-omic-brain/protocols/mofa_interpretation_protocol.md`. Multi-method synthesis reader doc: sections = the questions; agreement figures per `multi-omic-brain/protocols/anchor_synthesis_protocol.md`.

**Why:** methods-heavy HTML suits a collaborator or LLM, but take-home results drown (user, 2026-12-13). Uncaptioned facet plots and bare count tables were not intuitive to a reader; long titles were cut off (user review of the first DIABLO reader doc, 2026-12-13).
<!-- improve: add your own language or context here -->
**How to apply:** interpretation task → plan both docs; reader doc reads reviewer doc's saved results, never refits. Reader-doc prose → `style_prose_*` atoms (e.g. [[style_prose_short_declarative]], [[style_prose_inline_gloss]]). Reader-doc figures/tables → block above. Format refined 2026-12-13 on the first DIABLO reader doc; user called it an acceptable summary draft.
<!-- improve: your shorthand or trigger condition -->

**Source:** user 2026-12-13; reference pair = internal DIABLO project (reviewer doc + reader doc)
