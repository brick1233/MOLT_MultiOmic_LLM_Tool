# MOLT — Multi-Omic LLM Tool

A Claude Code workspace for choosing, building and interpreting multi-omic integration analyses in R (DIABLO, MOFA2, sGCCA, limma, multiGSEA, COSMOS/MOON, …). The LLM works from a curated, source-linked methods memory, not from recall. Last updated 2026-12-16.

## Layout
- `.claude/` — `CLAUDE.md` (operating rules), `settings.json` (permissions, sandbox), `skills/` (one folder per skill)
- `multi-omic-brain/memory/` — tool memory; entry `MEMORY.md`. `methods/` = literature-derived atoms (use case → implementation → framework per method); `stats/`, `domain/`, `style/` = statistical, data-platform and coding/figure/prose conventions
- `multi-omic-brain/protocols/` — project-agnostic runbooks + Rmd templates (DIABLO, MOFA interpretation; anchor synthesis)
- `literature/` — source papers (`pdfs/`), summaries (`summaries/`), source list, further reading, harvest profile
- `analyses/` — analysis projects (`INDEX.md`); created via the `touch` skill
- `input_data/` — local data bundles; **not included**

## Skills
- `lit-harvest` — papers → verified methods-memory atoms
- `memory-refine` — audit / dedupe methods memory
- `concise-memory`, `concise-config` — write memory / config in compressed style
- `touch` — create a new numbered analysis project

## Use
Open this folder in Claude Code; it is self-contained (no outside config or memory loaded). With no project data, try it on mixOmics `breast.TCGA` (`library(mixOmics); data(breast.TCGA)`).

## Not in this repo
Raw data, per-project result memory and session plans are kept local (see `.gitignore`). No internal-level data is included.

## License
GNU General Public License v3.0 (GPL-3.0) — see `LICENSE`. Covers this repo's own code, memory and documentation; papers in `literature/pdfs/` remain under their publishers' copyright and licenses.
