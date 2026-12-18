---
name: lit-harvest
description: Harvest papers into topic memory for any project — check each paper has a readable PDF (local, Paperpile or open access), triage against existing atoms, ask the user which stats/domain topics to carry over, atomize per paper into use_case/implementation/framework-style proposals (+ stats/domain atoms on request), adversarially verify per memory folder, merge into the project's atom store + literature/ records. Driven by a per-project harvest profile. Use when the user asks to ingest, atomize, harvest or "read into memory" papers, a reading list or a Paperpile folder. Not for whole-memory cleanup (that is memory-refine).
---

# lit-harvest

Papers → verified, source-linked memory atoms. Project/topic specifics live in a **harvest profile**, not here. Cost guide: ~17 papers ≈ 25 agents, ~2.7M subagent tokens, ~20 min.

## Profile
-   Path: `<project>/literature/harvest_profile.json` (or user-named). Example: `profiles/example_multiomic_methods.json` in this skill.
-   Fields: `memory_root`, `atom_root` (folders under it = atom folders), `index`, `index_link_prefix`, `graveyard_root`, `readonly_memory`, `tiers` (optional, shared with memory-refine: per tier `root`, `layout` flat|nested, `harvest` on|ask|never, `refine`, `verify`, `source` required|optional, `kinds`), `protected_types`, `link_dirs`, `memory_skill`, `literature_dir`, `pdf_store`, `further_reading`, `atom_types`, `atom_kinds`, `goals`, `scope`, `verify` (language, run command, how, lib_note), `style_examples`, `core_items`, `paperpile_folders`.
-   No profile → build it with the user (topic, goals, scope, atom kinds, folder scheme, verification language) before step 1; show it for approval. No atom folders yet → propose a scheme, user decides.
-   Main session reads the profile and passes it as `args.profile` to workflows (workflows cannot read files).
-   `tiers` present → folders are paths relative to `memory_root` (`methods/evaluation`, `stats`, `domain/platforms`); absent → `atom_root` only, `readonly_memory` untouched (legacy).

## Philosophy
-   **PDF = source of record.** Every ingested paper must have a readable PDF that a future review can open: local file in `pdf_store`, or PDF attached in Paperpile (record reference id), or both. No PDF → not ingested (abstract-only never). Paperpile is a convenience provider, not a requirement.
-   Goals, atom kinds, scope: from profile. Implementation-type atoms: exact calls/args/defaults verified by running installed code.
-   One fact, one home. Propose only NEW or CORRECTIVE facts vs existing atoms. Home rule: package calls/args → methods implementation atom; method-independent statistical convention → stats; platform property / data-handling practice → domain; style never from papers.
-   Stats/domain atoms only for topics the user picks per batch (step 4), max `cap` (default 3) per paper per tier; over-cap proposals come back to the user, not dropped. Transfer test: "would this change a decision in a different study on the same platform or design?" — study findings, biomarker hits, cohort effects fail.
-   User rulings are protected: papers may add a cited line or flag a conflict (`NEEDS_USER` → user), never replace. Source on a user-ruling atom: user part first, citekey appended (`user ruling <date>; <citekey> p.N`; no prior Source → `user convention (pre-<date>); <citekey> p.N`).
-   No rot: paper's own column names, cohort labels, file names stay out unless the specific IS the transferable fact (categories: `.claude/skills/memory-generalise/rot_categories.md`).
-   Provenance on every paper-derived atom: last line `**Source:** <citekey> p.N` (PDF page numbers); package facts add `pkg docs <pkg> <version> (verified <date>)`.
-   Inaccessible paper → skip + log. Important + inaccessible → PDF hand-off (step 5).
-   Never invent DOIs, pages, function names, defaults. Unverifiable → write "unverified".

## Approval
Memory writes follow the profile's `memory_skill` approval rule unless the user explicitly waives it for the batch (waiver = that batch only). Waived → verifier agents stand in; user gets end summary. Not waived → show staged summary + sample atoms before apply.

## Steps
1.  **Scratch + folders:** `/private/tmp/<batch>/` with `agents/`, `audit/`, `merge/`. Copy `scripts/` there. Read profile. `python3 -I /private/tmp/<batch>/list_units.py <profile> /private/tmp/<batch> --mode harvest` → `units.json` `{folders}` (every atom folder + empty first-level subfolders of non-`never` tiers; flat tiers = tier root only). Never hand-build the folder list.
2.  **Coverage digest:** `Rscript /private/tmp/<batch>/build_coverage.R <profile> /private/tmp/<batch>/coverage.md` → every atom's description + Source line across harvestable tiers, flagged `(user convention)` / `(protected)`; reading-list DOI/author hits.
3.  **Sources + PDF check (per paper):**
    -   Local PDF given or in `pdf_store` → use it.
    -   Paperpile: `get_references_from_library` (folder or citekeys) → attachment present? `PDF crawl: BLOCKED` / `NO_URL` = no PDF. Re-sync with `refresh = true` after user attaches. Local copy wanted (`pdf_store` set) → `download_reference_files` (ZIP: PDF + markdown + BibTeX) → fetch URL (needs network allowance) → unzip to `pdf_store/<citekey>.pdf`.
    -   Open access: curl to scratch, check `%PDF-` header (publishers often return HTML), then move to `pdf_store`.
    -   Record per paper: `{citekey, title, hint, pdf: {path?, paperpile_id?}}`.
4.  **Triage (main, inline):** per paper vs `coverage.md` and profile `scope` → ingest | skip + reason + hint (target folders/topics). >30 papers → consider a triage workflow (3 scorers + completeness critic). Show ingest list = checkpoint.
    -   **Stats/domain carry-over (tiers with `harvest: "ask"`):** from titles/abstracts/hints propose candidate topics per tier (e.g. stats: a multiple-testing or validation convention the papers argue for; domain: a platform property such as detection limits, derived-vs-measured features, batch behaviour) and ask with AskUserQuestion (multiSelect, per tier; Other = user's own topic). Picks → `carry = {<tier>: [topics]}`; cap per paper per tier → `cap` (default 3; over-cap proposals return as `OVER CAP` deferred candidates). No pick → methods-style tiers only; ideas come back as `deferred_candidates`.
5.  **PDF hand-off checkpoint:** important papers without a readable PDF → list citation, DOI, gap filled, atoms extended → user supplies PDF (attach in Paperpile or drop file into `pdf_store`) → re-check. Atomize waits for hand-back.
6.  **Atomize + verify workflow:** Workflow `scriptPath: .claude/skills/lit-harvest/scripts/lit-atomize.js`, args `{root, scratch, date, profile, folders, papers, carry, cap, rot}` (`folders` = `units.json` `folders`: with `tiers` paths relative to `memory_root`, workflow keeps only harvestable ones; new atoms in tiers with `kinds` must set `atom_kind` → `metadata.kind`; legacy = subdir names of `atom_root`; `rot` = text of `rot_categories.md`; `root`/`scratch` absolute). One `general-purpose` agent per paper: reads full PDF (local path via Read, ≤20 pages per call; else Paperpile `get_text_content`), verifies implementation claims via profile `verify` → barrier (cross-paper dedupe per folder) → one adversarial verifier per touched folder (check per tier `verify` mode; transfer test for stats/domain) → `keep | fix | drop` per proposal. Missing verdict = unverified, skipped. Agents never write memory.
7.  **Stage:** `python3 -I /private/tmp/<batch>/merge_atomize.py <profile> <workflow_output_file>` → `merge/atoms/<folder>/<slug>.md` + `merge/report.txt` (collisions, unresolved replaces, dangling links, missing Source, `REFUSED` never-tier targets / subfolder of a flat tier / missing index heading / missing or wrong `atom_kind`, `NEEDS_USER` replaces on protected atoms, `DEFERRED` stats/domain ideas, `OVER-CAP` proposals) + `merge/needs_user.json`. Show NEEDS_USER + OVER-CAP items to the user before apply; promoted over-cap items → re-run atomize for those papers with a raised `cap`, or user-approved hand-written atom via concise-memory.
8.  **Fix report items by hand** in staged files (Edit tool): replace whose `old_text` not found (appended instead), link to non-existent slug.
9.  **Apply:** same command + `--apply` → copies atoms into their tier folder, adds index lines under `## <tier>` / `### <sub>` (legacy: `### <folder>`) in `index`, appends unresolved NEEDS_USER items to `<memory_root>/memory_discrepancies_for_review.md`, writes `<literature_dir>/<citekey>.md` (agent `source_md` + `PDF:` line with path / Paperpile id).
10. **Bookkeeping (Edit tool):** `literature/README.md` batch table (citekey, topic, PDF location, atom folders fed, skipped + reason; rows link `summaries/<citekey>.md`); status line in `further_reading`; index header batch line.
11. **Check:** `python3 -I /private/tmp/<batch>/check_memory.py <profile>` → atoms == index lines, name == slug, Source lines per tier (`required` = 1, `optional` ≤ 1), no dangling `[[links]]`, every cited citekey has `<literature_dir>/<citekey>.md` with a PDF line.
12. **Summary to user:** per paper pages read / supplements missing / PDF location; proposals + verdict counts; atoms added/edited per tier + folder; NEEDS_USER conflicts; deferred + over-cap stats/domain candidates (offer to promote); contradictions; packages not installed; offer `memory-refine` batch mode on the new/edited slugs.

## Traps
-   DOIs verified, never invented; supplements often not attached → log unread; protocol advice can conflict with package docs/vignette; built-in tuning/performance functions can leak without nested CV; defaults from package source, not papers; slug = filename = `name:`; link only existing atoms; check matrix orientation conventions per package.
-   Sandbox network blocks most publisher hosts → curl gets HTML paywall pages (~5 KB `.pdf`).
-   Paperpile crawl can be BLOCKED (CAPTCHA) or hold only the supplement → agent returns `partial`; record in README; ask user for main PDF.
-   PDF text extraction scrambles tables and drops symbols (|β|, column order) → check page images (Paperpile `get_page_images`, or Read on the PDF page) before trusting table values.
-   Workflow output file = JSON wrapper `{summary, agentCount, logs, result}` → scripts unwrap `result`.
-   Link checker: code like `x[[1]]`, `pathways[[omics]]` looks like links → only snake_case slugs count.
-   Verify behaviour by RUNNING installed code, not reading docs: a roxygen-based call (`impute.MAR.MNAR(x, ms[[1]])`) shipped wrong; running showed whole `ms` list required.
-   User-installed packages may land outside the runtime's library path → re-check versions; keep "not installed" flags until visible.
-   Agents state inferences as facts (spot-check found "paper says X" where X was inference) → verifier and final spot-check must demand page evidence; label inferences "inference (not in paper)".
-   Same-slug proposals from several papers → verifier merges or drops with `duplicate_of`; staging applies edits in order.
-   Stats/domain creep: applied papers tempt study findings into domain atoms → transfer test + cap; verifier drops with reason.
-   Same subfolder name in two tiers → always pass folders as full paths from `memory_root`.
-   `check_memory.py` and `list_units.py` are identical copies of memory-refine's → change both.
-   `projects/` is never a harvest target; check_memory reports its health separately.
