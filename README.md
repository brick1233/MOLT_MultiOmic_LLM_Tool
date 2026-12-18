# MOLT — Multi-Omic LLM Tool

A Claude Code workspace for choosing, building and interpreting multi-omic integration analyses in R (DIABLO, MOFA2, sGCCA, limma, multiGSEA, COSMOS/MOON, …). The LLM works from a curated, source-linked methods memory, not from recall. Last updated 2026-12-18.

## Layout
- `.claude/` — `CLAUDE.md` (operating rules), `settings.json` (permissions, sandbox, network allowlist), `skills/` (one folder per skill), `settings.local.example.json` (template for your own git-ignored `settings.local.json`: machine paths, ancestor-`CLAUDE.md` excludes, personal skills/agents to deny)
- `multi-omic-brain/memory/` — tool memory; entry `MEMORY.md`. `methods/` = literature-derived atoms (use case → implementation → framework per method); `stats/`, `domain/`, `style/` = statistical, data-platform and coding/figure/prose conventions
- `multi-omic-brain/protocols/` — project-agnostic runbooks + Rmd templates (DIABLO, MOFA interpretation; anchor synthesis)
- `literature/` — source papers (`pdfs/`), summaries (`summaries/`), source list, further reading, harvest profile
- `analyses/` — analysis projects, listed in `INDEX.md`; created via the `touch` skill; project dirs stay local (only `INDEX.md` tracked)
- `input_data/` — local data bundles, listed in `INDEX.md`; **not included** (only `INDEX.md` tracked)

## Skills
- `lit-harvest` — papers → verified memory atoms (methods; stats/domain topics on request)
- `memory-refine` — audit / dedupe all memory tiers
- `memory-generalise` — strip one study's specifics ("rot") from shared memory
- `concise-memory`, `concise-config` — write memory / config in compressed style
- `touch` — create a new numbered analysis project

## Memory writes
- `concise-memory` — every hand-written memory change; exact text shown and approved first.
- `lit-harvest`, `memory-refine`, `memory-generalise` — stage proposals in scratch, user approves, then a scripted apply (index resync, relinks, graveyard moves). Unit lists come from `list_units.py`, which checks that every atom is covered. Per-project memory (`projects/`) is never rewritten by them; only renamed/merged links are updated there, and `check_memory.py` reports its health.
- `touch` — only a new project's `projects/<project>/MEMORY.md` stub + its line in the root index.

## Use
Open this folder in Claude Code; it is self-contained (no outside config or memory loaded). Copy `.claude/settings.local.example.json` → `.claude/settings.local.json` and fill in your machine's values. With no project data, try it on mixOmics `breast.TCGA` (`library(mixOmics); data(breast.TCGA)`).

## Not in this repo
Raw data, analysis projects, per-project result memory, local settings and session plans are kept local (see `.gitignore`). No internal-level data is included.

## License
GNU General Public License v3.0 (GPL-3.0) — see `LICENSE`. Covers this repo's own code, memory and documentation; papers in `literature/pdfs/` remain under their publishers' copyright and licenses.
