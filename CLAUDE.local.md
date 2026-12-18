# Tool layout — study-specific companion to `.claude/CLAUDE.md`

## Top-level tree
-   `.claude/` — `CLAUDE.md`, `settings.json`, `settings.local.json` (machine-specific, git-ignored) + `settings.local.example.json` (template, not loaded), `skills/` (one folder per skill), `plans/`.
-   `input_data/` — de-identified bundles, one dir per bundle (`bundle_<X>_<contents>`), listed in `input_data/INDEX.md` (only tracked file). Never to git or external services.
-   `analyses/` — analysis projects + `INDEX.md` (only tracked file; project dirs local-only).
-   `literature/` — Paperpile papers. `summaries/` = one `<citekey>.md` per source; `pdfs/` = full texts. Root: `README.md` (source list), `further_reading.md`, `harvest_profile.json`.
-   `multi-omic-brain/memory/` — tool memory; entry `MEMORY.md`. `methods/` = literature-derived methods atoms; `projects/<project>/` = memory from one analysis project (results, project decisions), own `MEMORY.md`; `style/` = user code/figure/prose style + working preferences; `stats/` = general statistical conventions (non-literature); `domain/` = data-platform + input-bundle conventions. Removed atoms → `multi-omic-brain/graveyard_memory/` (never loaded).
-   `multi-omic-brain/protocols/` — reusable analysis protocols + Rmd templates (e.g. `diablo_interpretation_protocol.md`); runbook + status inside each. Brain top level, not under `memory/`.

## Analysis projects
-   Name `multiOmics_PRJ<YYYY><NNN>` (e.g. `multiOmics_PRJ2026001`). NNN = next free number in that year, 3-digit zero-padded; first project of a new year → `001`. Auto-assigned; not tied to any external project numbering.
-   Create only via `touch` (builds layout, README stub, INDEX row).
-   Layout:

        multiOmics_PRJ<YYYY><NNN>/
        ├── README.md       aim, data, versions
        └── version<###>/   version001, version002, …
            ├── analysis/   numbered pipelines `NN_<description>.Rmd` (e.g. `01_DIABLO_test_pipeline.Rmd`)
            ├── info/       notes, data dictionaries, sample/design metadata for that version
            └── results/    all outputs of that version; read freely to interpret

-   One number per script, no sub-numbers. Interpretation script = next free number + parent in name: `<NN>_interp<parent>_<description>.Rmd` (e.g. `05_interp03_DIABLO_covarsRegressed_<outcome>.Rmd`). Output `results/res_<NN>/`, file prefix `<NN>_`.
-   New version = new `version<###>/` with same 3 subdirs + one line under README `## Versions`.
-   `analyses/INDEX.md` — one row per project: name, created (YYYY-MM-DD), one-line description. Row added by `touch`; edit when aim changes.
