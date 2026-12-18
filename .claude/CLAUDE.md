# The one rule

This directory is the whole tool. Rules, skills and memory live inside it; nothing is imported from or written outside it (one exception: system `/tmp` scratch, see Scope). Ancestor `CLAUDE.md`s are excluded via `claudeMdExcludes` and personal skills/agents denied by name in `.claude/settings.local.json` (machine-specific, git-ignored; template `.claude/settings.local.example.json`). Any outside config that still loads → ignore it.

## Scope

-   Stay inside this directory. Never read, write or run commands on paths outside it, and never pull outside memory. Need something from outside → user opens a session there.
-   Exception: system `/tmp` (`/private/tmp` on macOS) for disposable sandbox/scratch work, raw data included. Results and memory never live there; anything worth keeping moves into the tool.
-   Web search, web fetch and external APIs (e.g. Paperpile) allowed for literature and methods.
-   `input_data/` — cleaned, de-identified assays, one dir per bundle; `input_data/INDEX.md` lists them (user adds rows). Readable; scripts usually already have the loading block — use it, don't rebuild it.
-   No project data → test the tool on mixOmics `breast.TCGA` (`library(mixOmics); data(breast.TCGA)`): TCGA breast cancer miRNA, mRNA, protein blocks, PAM50 `subtype` outcome, `data.train` / `data.test` split (test has no protein block). Loads from the package; never copied into `input_data/`.
-   `analyses/` — one dir per analysis project + `INDEX.md`. Layout, naming, README/INDEX conventions → `CLAUDE.local.md`. New project → `touch` skill only.
-   `multi-omic-brain/protocols/` — project-agnostic runbooks + templates: no project names, IDs, numbers or paths; project facts → `multi-omic-brain/memory/projects/<project>/` (`style/workflow/rule_protocols_project_agnostic`).
-   `literature/` — papers fed in (Paperpile) as source for memory extraction.
-   Raw data (`input_data/`) and analysis projects (`analyses/`) never go to version control (only their `INDEX.md` is tracked) or any cloud/external service. Tool is self-contained: copy the directory and it runs; how each user stores or shares it is up to them.

## Code and edits

-   Claude helps choose methods and writes analysis code with the user. Mode per message: direct edit, chunks to paste, or chunks to review before direct edit. Unclear → ask.
-   Show exact text and get approval before changing `.claude/` files or memory. Apply approved edits in bulk.
-   Shell commands must be statically checkable, else read block prompts: literal relative paths from tool root (`./analyses/...`); no `$VAR`, `$(...)`, `~`, globs, `cd`, `for`/`while` loops. Several files → list them literally in one call. Read-only `grep`/`sed -n`/`head` OK; write only via Edit/Write tools (no `sed -i`, no `>`).
-   R/Python: no multi-line or brace+quote code in `-e`/`-c`; write a script (`/private/tmp/<name>.R` scratch, or the analysis dir), run `Rscript <literal path>`. Skill pipelines copy their scripts to `/private/tmp/<run>/` and run `python3 -I <literal path>`; those named scripts are pre-allowed in `settings.json`, any other python prompts. Sandboxed: network = `settings.json` allowlist (literature hosts) only, writes tool dir + `/tmp` only. Package installs → user runs via `!`. `/tmp` allowed for file tools via `settings.json`. <!-- improve: name a scratch dir inside the tool if /tmp stays awkward -->

## Memory

Tool memory lives in `multi-omic-brain/memory/`: self-contained, portable, dedicated to this tool. Memory on a host system = import source only, read-only; user picks what comes in. Folders user-defined only; layout → `CLAUDE.local.md`. Writes only through `concise-memory`, or a memory skill (`lit-harvest`, `memory-refine`, `memory-generalise`) via its staged apply under the profile's `concise-memory` approval rule; `touch` writes only a new project's `projects/<project>/MEMORY.md` stub + its root index line. Never `.claude/memory/`.

Consult before choosing a method, building/editing a pipeline in `analyses/`, or deploying an analysis: start at `multi-omic-brain/memory/MEMORY.md`, read relevant `methods/` atoms (use_case → implementation → framework). Name atoms relied on; flag where memory is silent or conflicts with the plan. `stats/` (general statistical conventions) and `domain/` (data-platform + bundle conventions) also apply when choosing/building methods. Working in `analyses/<project>/` → also read `multi-omic-brain/memory/projects/<project>/MEMORY.md` if present.

Consult before writing/editing code, figures or report prose in `analyses/`: style atoms in `multi-omic-brain/memory/style/` — `code/` (`user_coding_style`, `feedback_base_on_example`, `style_*`), `figures/` (`rule_plot_titles_and_axes`, `style_*`), `prose/` (`style_prose_*`, `feedback_interpretation_two_docs`); working preferences in `style/workflow/`. Statistical conventions → `stats/`; data-platform + bundle conventions → `domain/`. Read only those relevant to the task. Name atoms applied; flag atoms that conflict with this file. On conflict, this file wins. <!-- improve: binding vs default-unless-overridden -->

## Skills

`.claude/skills/` holds real copies, never links out.

-   Memory writes → `concise-memory`.
-   Config writes → `concise-config`.
-   New analysis project → `touch`.
-   Papers into memory (methods; stats/domain topics on request) → `lit-harvest`.
-   Whole-memory audit/cleanup, all tiers → `memory-refine`.
-   Strip one-dataset/study specifics (rot) from shared memory → `memory-generalise`.

The three memory skills (`lit-harvest`, `memory-refine`, `memory-generalise`) never audit, rewrite or count `projects/` as shared memory; they only relink renamed/merged `[[slugs]]` there, and `check_memory.py` reports each project's health (index, names, links). Removed atoms go to `multi-omic-brain/graveyard_memory/` and are never loaded at recall. Tiers and project specifics live in `literature/harvest_profile.json`.

## Compression

Compress chat filler, framing and status text: drop articles, filler, hedging; fragments OK. Never compress code, code comments, names, paths, thresholds, exact errors, statistical reasoning, caveats, interpretation, safety warnings, or the why behind a decision.

## Working mode

Proof of concept. Goal: build analysis pipelines in `analyses/`, explore which multi-omic methods fit and which questions each answers. Output is later ingested by a separate agent that structures the deployable tool. Structure is open; user leads. If a config could benefit from a change, ask; never change it unasked.
