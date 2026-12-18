---
name: memory-generalise
description: Clean "rot" out of shared memory — specifics of one user's data, processing or study (custom column/assay names, factor labels, project/bundle IDs, file names, study-bound phrasing, personal code as canon, analysis-named atoms, pointers to outside sources) — by rewriting atoms into transferable data-handling practices and platform guidelines. Deterministic scan + independent audit find candidates, user confirms the term list each run, generalisers rewrite, adversarial verifier guards meaning, then stage/apply with renames, relinks and index resync. Use after importing memory from a host system, when project memory leaked into shared tiers, or when the user asks to generalise, de-project or de-rot memory. Not for routine dedupe (memory-refine) or papers (lit-harvest).
---

# memory-generalise

Shared memory (every profile tier; `projects/` never scanned or rewritten, only relinked on renames) should hold platform guidelines + transferable practices, not one user's processing. Specifics belong in `projects/<project>/` or nowhere. Tiers + paths from the harvest profile (`literature/harvest_profile.json`, spec in `lit-harvest`). Staging/apply/check reuse `../memory-refine/scripts/` (`stage_refine.py --generalise`, `summarize_refine.py`, `check_memory.py`).

## Philosophy
-   **Categories, never tokens.** `rot_categories.md` defines rot. Tokens are found fresh each run (scan + independent audit), confirmed by the user, kept only in scratch. Nothing in this skill names a dataset, study, platform column or person; examples use invented placeholders (`<id_col>`, `<platform_A>`, `<study_label>`).
-   **Public facts stay.** Vendor/reference facts with evidence (package export or reference table, citekey + page, vendor URL) are platform guidelines, not rot. No evidence → candidate, user decides.
-   **Meaning survives.** Every Why / How-to-apply / caveat / threshold / statistical reason is kept in generalised wording; verifier checks clause by clause.
-   **Specifics dropped, not archived.** Replaced text is gone (git = backup). Whole atoms that end up empty or merged → graveyard (memory-refine graveyard rules).
-   **style/:** preferences are not rot; only their example tokens and outside-source pointer lines change.
-   Approval: profile `memory_skill` rule; two user gates (term list, staged rewrites).

## Steps
1.  **Scratch + units + scan:** `/private/tmp/<run>/` with `audit/`; copy `scripts/` of this skill and of `../memory-refine/scripts/` there.
    -   `python3 -I /private/tmp/<run>/list_units.py <profile> /private/tmp/<run> --mode generalise` → `units.json` (one per tier; `--split <tier>` only if the user wants; rot there is usually sparse). Exit 1 / `UNCOVERED` → fix before step 2. Never hand-build units.
    -   `python3 -I /private/tmp/<run>/scan_rot.py <profile> /private/tmp/<run>` → `pattern_hits.json` (regex categories 3/4/6/7 + identifier candidates).
    -   `Rscript /private/tmp/<run>/known_symbols.R /private/tmp/<run>/pattern_hits.json` → marks identifiers that are installed-package API names.
    -   `python3 -I /private/tmp/<run>/check_memory.py <profile>` → baseline.
2.  **Discover (workflow):** Workflow `scriptPath: .claude/skills/memory-generalise/scripts/memory-generalise.js`, args `{root, scratch, date, profile, mode: "discover", units, rot}` (`units` = contents of `units.json`; `rot` = text of `rot_categories.md`). One auditor per unit; agents never see `pattern_hits.json` (no anchoring). Returns hits with evidence, study-analysis atoms (lesson, proposed slug, home tier, merge candidate), new categories.
3.  **User gate 1 — term list:** `python3 -I /private/tmp/<run>/merge_discover.py <profile> /private/tmp/<run> <workflow_output_file>` → `rot_terms.json` + `rot_table.md` (found by scan | audit | both). Show the table; user moves rows `ask` → `confirmed` (with placeholder) or `public`, rules on each study-analysis atom (`rename | merge | keep`), approves or rejects new categories. Run-wide rulings (e.g. keep ruling stamps) → `run_rules` list in `rot_terms.json`; rewriters treat them as overriding. Edit `rot_terms.json` accordingly, then `merge_discover.py <profile> /private/tmp/<run> --finalise` → `rewrite_args.json`.
4.  **Rewrite (workflow):** same `scriptPath`, args `{…, mode: "rewrite", units, rot, terms, atoms}` from `rewrite_args.json` (`atoms` keyed by atom folder, e.g. `domain/platforms`; each unit gets every key at or below its folder — a tier-root unit covers all its subfolders; keys no unit covers are logged `UNCOVERED` and returned in `uncovered` → stop, re-run with a covering unit list). `terms`/`rot` may be passed as a pointer telling agents to read the scratch files, which keeps args small. One generaliser per unit → `fix | rename | merge_into | graveyard` with full `new_text` + `dropped` list → one adversarial verifier (lost clauses, residual tokens, invented claims, style drift, format) → verdicts applied in the workflow.
5.  **Summarise + stage:** `python3 -I /private/tmp/<run>/summarize_refine.py <workflow_output_file>` → `refine_result.json`; `python3 -I /private/tmp/<run>/stage_refine.py <profile> --generalise` → `merge3/`. Multi-touched slugs (`merge3/reconcile/`) → one `general-purpose` reconcile agent writes the merged file into `merge3/atoms/<folder>/`.
6.  **User gate 2 — rewrites:** table per atom: old → new slug, old → new description, `dropped` list, verifier verdict. Exact text on request.
7.  **Apply:** `python3 -I /private/tmp/<run>/stage_refine.py <profile> --apply <date>` → files copied, renames moved (index line re-homed under its tier heading), graveyards moved, `[[old]]`/`[[merged]]` relinked in memory + profile `link_dirs` + `projects/` (links only; project content never rewritten).
8.  **Check:**
    -   `check_memory.py <profile>` → no new DANGLING / not indexed (pure-graveyard links: fix by hand).
    -   Re-run `scan_rot.py` + `known_symbols.R` → every remaining hit is a public fact or a confirmed keep.
    -   `scan_rot.py <profile> /private/tmp/<run> --self` → no confirmed token in any `.claude/skills/` file (exit 1 = fix the skill text first).
9.  **Categories:** user-approved new categories → add to `rot_categories.md` (generic wording, no tokens; re-run step 8 `--self`).
10. **Summary:** atoms generalised / renamed / merged / graveyarded per tier; categories added; open items → `<memory_root>/memory_discrepancies_for_review.md`.

## Rewrite rubric
| Found | Move |
|---|---|
| Public platform/vendor fact with evidence | keep as platform guideline |
| User identifier / label / file name | placeholder naming its role, or drop if sentence holds |
| Study analysis with a transferable lesson | general practice + why; rename slug to the practice; merge if it duplicates a general atom; move to its home tier |
| Pure provenance ("reproduced for…", run notes) | drop |
| Outside-source pointer | drop pointer, keep rule |
| Personal code as canon | keep the decision; snippet only if the code IS the decision, with placeholders |
| Atom empty after stripping | graveyard |

## Traps
-   Placeholder soup: a How-to-apply line that is only placeholders is unusable → state the role in words (`<subject_key>` = the per-subject identifier column).
-   Package names + API of any public package are not rot, installed or not (installable = portable). `known_symbols.R` auto-clears package names and installed exports/args; API of uninstalled packages and output list components → audit marks evidence `pkg docs <pkg>`, user confirms.
-   Loading many namespaces can try network (annotation hubs) → blocked in sandbox, package just counts as not installed.
-   Sample sizes / dataset names in PDF-verified tiers are cited paper facts, not rot (scan skips the sample-size pattern there).
-   Renaming across tiers: index line must move to the new `## tier` heading (stage does) and every `[[old]]` relinked (stage does for memory + `link_dirs`; check config files by hand with `grep -rn <old_slug> .claude`).
-   A rewrite that changes a user ruling's meaning is not generalisation → verifier drops it; raise as a conflict.
-   Never write confirmed tokens into this skill, the profile, or memory "for next time": the next run discovers them again if they reappear.
