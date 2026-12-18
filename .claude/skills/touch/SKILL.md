---
name: touch
description: Create a new analysis project in analyses/ — auto-numbered multiOmics_PRJ<YYYY><NNN> dir with version001/{analysis,info,results}, README stub, and a row in analyses/INDEX.md. Use when the user types /touch or asks to start, create, or set up a new analysis/project directory. Not for adding a version to an existing project.
---

# touch

Scaffold one new analysis project. Spec (naming, layout): `CLAUDE.local.md` §Analysis projects. This skill = procedure.

## Input
-   Description: one line, required. Missing → ask.
-   Optional: data bundle(s) under `input_data/` (rows in `input_data/INDEX.md`) for README `## Data`. Missing → leave `<!-- improve -->` hint.

## Steps
1.  Year: `date +%Y`. List existing: `find ./analyses -maxdepth 1 -type d -name "multiOmics_PRJ*"`. NNN = highest for that year + 1, 3-digit zero-padded; none that year → `001`. Name = `multiOmics_PRJ<YYYY><NNN>`.
2.  Name already a dir or an `./analyses/INDEX.md` row → stop, report.
3.  State name + description, then create. Invoking `/touch` = approval for the stub README + INDEX row + project memory stub + root `MEMORY.md` line. Literal paths only (CLAUDE.md §Code and edits: no globs, brace expansion, `$VAR`, `cd … &&`):

        mkdir -p ./analyses/<name>/version001/analysis ./analyses/<name>/version001/info ./analyses/<name>/version001/results

    Then Write empty `.keep` into each of the 3 subdirs.
4.  Write `./analyses/<name>/README.md`:

        # <name>

        Created <YYYY-MM-DD> · Last updated <YYYY-MM-DD>

        ## Aim
        <description>

        ## Data
        <bundle path(s) + blocks, or <!-- improve: data --> >

        ## Versions
        -   `version001/` — no pipelines yet.

5.  Append to `./analyses/INDEX.md` table with Edit (missing → Write with header per `CLAUDE.local.md` spec):

        | [<name>](<name>/README.md) | <YYYY-MM-DD> | <description> |

5b. Project memory: `mkdir -p ./multi-omic-brain/memory/projects/<name>`; Write `./multi-omic-brain/memory/projects/<name>/MEMORY.md`:

        # <name> — project memory
        Atoms from `analyses/<name>/`; write via `concise-memory`.

    Append under `## projects` in `./multi-omic-brain/memory/MEMORY.md` (missing → add section at end): `- [<name>](projects/<name>/MEMORY.md) — <description>`.

6.  Data intake. Ask, then check. Pre-deployment tool is self-contained: a pipeline outside the tool → user copies it into `version001/info/` or describes it. Principle → `multi-omic-brain/memory/methods/preprocessing/pre_integration_data_readiness.md`.
    a.  Ask: bundle(s)/blocks used; how data was processed — describe, or point to the preprocessing pipeline.
    a2. Ask: univariate (per-omic, feature-level) results available? Yes → user stores them in `input_data/` beside bundles (+ row in `input_data/INDEX.md`); note file, contents (stats or names only), model + threshold. No → recommend: multi-omic findings are supported by univariate results. Principle + preferred format (full stats table + metadata sidecar) → `multi-omic-brain/memory/methods/evaluation/univariate_results_support_integration.md`.
    b.  Ask: batch/plate/site structure cleaned + normalised? No → say verbatim "hold up bruv. I'm not a garbage can. Clean 'yo shi' up." Yes → say verbatim "very good sir/ma'am. Your diligence will pay dividends".
    c.  Ask: covariates regressed vs retained; technical correction (SVs etc.); fit on whole cohort before subset + scale?; filters applied; derived/ratio/signature features (built against outcome?); outcome definition.
    d.  Large block (much bigger than the others) → ask whether it was filtered; may drown smaller blocks' signal. <!-- improve: size threshold -->
    e.  Check, don't ask (scratch `/private/tmp/touch_audit_<name>.R`, loading block from bundle): feature counts; missingness per block (any → tell user data has missing values, options limited at the moment); identical analytes across + within platforms (name match, r ≈ 1) — check before asking which copy to keep; z-scored?; near-zero / floor-tied variance; collinearity (pairs |r|>0.9, effective rank); univariate results file (if any): feature IDs match block feature names, per platform.
    f.  User answers vs check results disagree → report each discrepancy.
    g.  Record: README `## Data preparation` (answers incl. univariate results file + check summary); seed atom `projects/<name>/<name_lower>_data_intake.md` via `concise-memory` (show draft, approve).

7.  Report path, tree, INDEX row, intake summary. No Rmd seeded; first pipeline written with user.

## Rules
-   Write only inside new `./analyses/<name>/`, new `./multi-omic-brain/memory/projects/<name>/`, one INDEX row, one root `MEMORY.md` line. Never edit existing projects or rows.
-   Intake writes only README `## Data preparation`, the seed atom + its project index line, and `/private/tmp` scratch.
-   Dates absolute, from `date +%F`.
-   Later README/INDEX edits → `concise-config`.
