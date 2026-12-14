---
name: lit-harvest
description: Harvest papers into topic memory for any project — check each paper has a readable PDF (local, Paperpile or open access), triage against existing atoms, atomize per paper into use_case/implementation/framework-style proposals, adversarially verify per memory folder, merge into the project's atom store + literature/ records. Driven by a per-project harvest profile. Use when the user asks to ingest, atomize, harvest or "read into memory" papers, a reading list or a Paperpile folder. Not for whole-memory cleanup (that is memory-refine).
---

# lit-harvest

Papers → verified, source-linked memory atoms. Project/topic specifics live in a **harvest profile**, not here. First built on the multi-omic methods tool (batch 1 2026-12-10, 7 sources; batch 2 2026-12-11, 17 papers, 25 agents, ~2.7M subagent tokens, ~20 min).

## Profile
-   Path: `<project>/literature/harvest_profile.json` (or user-named). Example: `profiles/example_multiomic_methods.json` in this skill.
-   Fields: `memory_root`, `atom_root` (folders under it = atom folders), `index`, `index_link_prefix`, `graveyard_root`, `readonly_memory`, `memory_skill`, `literature_dir`, `pdf_store`, `further_reading`, `atom_types`, `atom_kinds`, `goals`, `scope`, `verify` (language, run command, how, lib_note), `style_examples`, `core_items`, `paperpile_folders`.
-   No profile → build it with the user (topic, goals, scope, atom kinds, folder scheme, verification language) before step 1; show it for approval. No atom folders yet → propose a scheme, user decides.
-   Main session reads the profile and passes it as `args.profile` to workflows (workflows cannot read files).

## Philosophy
-   **PDF = source of record.** Every ingested paper must have a readable PDF that a future review can open: local file in `pdf_store`, or PDF attached in Paperpile (record reference id), or both. No PDF → not ingested (abstract-only never). Paperpile is a convenience provider, not a requirement.
-   Goals, atom kinds, scope: from profile. Implementation-type atoms: exact calls/args/defaults verified by running installed code.
-   One fact, one home. Propose only NEW or CORRECTIVE facts vs existing atoms.
-   Provenance on every atom: last line `**Source:** <citekey> p.N` (PDF page numbers); package facts add `pkg docs <pkg> <version> (verified <date>)`.
-   Inaccessible paper → skip + log. Important + inaccessible → PDF hand-off (step 5).
-   Never invent DOIs, pages, function names, defaults. Unverifiable → write "unverified".

## Approval
Memory writes follow the profile's `memory_skill` approval rule unless the user explicitly waives it for the batch (waiver = that batch only). Waived → verifier agents stand in; user gets end summary. Not waived → show staged summary + sample atoms before apply.

## Steps
1.  **Scratch:** `/private/tmp/<batch>/` with `agents/`, `audit/`, `merge/`. Copy `scripts/` there. Read profile.
2.  **Coverage digest:** `Rscript /private/tmp/<batch>/build_coverage.R <profile> /private/tmp/<batch>/coverage.md` → every atom's description + Source line; reading-list DOI/author hits.
3.  **Sources + PDF check (per paper):**
    -   Local PDF given or in `pdf_store` → use it.
    -   Paperpile: `get_references_from_library` (folder or citekeys) → attachment present? `PDF crawl: BLOCKED` / `NO_URL` = no PDF. Re-sync with `refresh = true` after user attaches. Local copy wanted (`pdf_store` set) → `download_reference_files` (ZIP: PDF + markdown + BibTeX) → fetch URL (needs network allowance) → unzip to `pdf_store/<citekey>.pdf`.
    -   Open access: curl to scratch, check `%PDF-` header (publishers often return HTML), then move to `pdf_store`.
    -   Record per paper: `{citekey, title, hint, pdf: {path?, paperpile_id?}}`.
4.  **Triage (main, inline):** per paper vs `coverage.md` and profile `scope` → ingest | skip + reason + hint (target folders/topics). >30 papers → consider a triage workflow (3 scorers + completeness critic). Show ingest list = checkpoint.
5.  **PDF hand-off checkpoint:** important papers without a readable PDF → list citation, DOI, gap filled, atoms extended → user supplies PDF (attach in Paperpile or drop file into `pdf_store`) → re-check. Atomize waits for hand-back.
6.  **Atomize + verify workflow:** Workflow `scriptPath: .claude/skills/lit-harvest/scripts/lit-atomize.js`, args `{root, scratch, date, profile, folders, papers}` (`folders` = subdir names of `atom_root`; `root`/`scratch` absolute). One `general-purpose` agent per paper: reads full PDF (local path via Read, ≤20 pages per call; else Paperpile `get_text_content`), verifies implementation claims via profile `verify` → barrier (cross-paper dedupe per folder) → one adversarial verifier per touched folder → `keep | fix | drop` per proposal. Missing verdict = unverified, skipped. Agents never write memory.
7.  **Stage:** `python3 -I /private/tmp/<batch>/merge_atomize.py <profile> <workflow_output_file>` → `merge/atoms/<folder>/<slug>.md` + `merge/report.txt` (collisions, unresolved replaces, dangling links, missing Source).
8.  **Fix report items by hand** in staged files (Edit tool): replace whose `old_text` not found (appended instead), link to non-existent slug.
9.  **Apply:** same command + `--apply` → copies atoms into `atom_root`, adds index lines under `### <folder>` in `index`, writes `<literature_dir>/<citekey>.md` (agent `source_md` + `PDF:` line with path / Paperpile id).
10. **Bookkeeping (Edit tool):** `literature/README.md` batch table (citekey, topic, PDF location, atom folders fed, skipped + reason; rows link `summaries/<citekey>.md`); status line in `further_reading`; index header batch line.
11. **Check:** `python3 -I /private/tmp/<batch>/check_memory.py <profile>` → atoms == index lines, name == slug, one Source line, no dangling `[[links]]`, every cited citekey has `<literature_dir>/<citekey>.md` with a PDF line.
12. **Summary to user:** per paper pages read / supplements missing / PDF location; proposals + verdict counts; atoms added/edited per folder; contradictions; packages not installed; offer `memory-refine`.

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
