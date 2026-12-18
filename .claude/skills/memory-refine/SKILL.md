---
name: memory-refine
description: Whole-memory audit of a project's topic memory across all tiers in the harvest profile (e.g. methods, stats, domain, style; never projects/) — one auditor per unit + cross-tier redundancy agent + completeness critic propose fix/trim/recompress/merge/graveyard and flag rot, surface conflicts for user rulings, then stage, reconcile and apply with index resync, relinks and graveyard moves. Batch mode reviews just-harvested atoms against all memory. Use when the user asks to clean up, audit, refine, dedupe, consolidate or prune memory, or after a lit-harvest batch. Not for ingesting papers (lit-harvest) or bulk rot cleanup (memory-generalise).
---

# memory-refine

Audit + trim topic memory. Project specifics come from the harvest profile (`<project>/literature/harvest_profile.json`; spec + example in `lit-harvest`). Tier list = profile `tiers` (shared with lit-harvest); profile without `tiers` → `atom_root` only (legacy).

## Philosophy
-   Goals, scope, atom kinds, core items, tiers: from profile.
-   Scope = every tier in `tiers`. `projects/` (per-project memory, by design specific) is never audited, rewritten or counted as shared memory; apply only relinks `[[old]]` → `[[new]]` there (renames/merges) and `check_memory.py` reports its health (index, names, links).
-   Units are never hand-built: `list_units.py` derives them from the profile and proves they cover every atom.
-   Tiers with `kinds` (e.g. stats, domain) carry `metadata.kind`; keep it, add a missing one via `fix`.
-   Verification per tier `verify`: `pdf` = every claim traceable to the PDF in `<literature_dir>/<citekey>.md` (`PDF:` line); `reasoning` = statistical logic + code claims run on installed packages; `reference` = vendor/package reference or cited PDF; `none` = preferences, never judged.
-   Tier `refine` limits actions (e.g. style: `trim | recompress | merge_into` — a preference is never rewritten).
-   One fact, one home, across tiers: package calls → methods implementation; method-independent convention → stats; platform property / data practice → domain; preference → style. Duplicates → keep home, replace elsewhere with `[[link]]`.
-   Correctness beats brevity: a trim never removes a correction, Why, caveat or threshold.
-   Rot flagged in every run (categories from `.claude/skills/memory-generalise/rot_categories.md`); bulk rot → memory-generalise.
-   Removed atoms never deleted: moved to `graveyard_root/<path>/<slug>.md` (outside memory → recall never loads them) with line `graveyard: <date> — <reason>; merged into [[slug]]`; one line per atom in `graveyard_root/README.md`.
-   Conflicts surfaced, not silently decided: `needs_user = true` → user rules; ruling recorded in atom as `User ruling <date>: …` with both sources cited. Anything overriding an existing user ruling = `needs_user`.

## Approval
Profile `memory_skill` approval rule applies unless user waives it for the run. `needs_user` conflicts always go to the user before their atoms are finalised.

## Modes
-   **Full** (default): all tiers. Units from `list_units.py --mode refine` (one per subfolder of tiers > 30 atoms, one per smaller tier, `--split` to override) → typically 10+ units + cross-tier + critic. Tell the user the agent count before launching.
-   **Batch** (`batch` = slug list, e.g. after lit-harvest): only the `units.json` units containing batch atoms; auditors review only those atoms; cross-tier agent checks batch vs ALL memory; critic only if the batch adds core items (`critic: true`).

## Steps
1.  **Scratch + units:** `/private/tmp/<run>/` with `audit/`. Copy `scripts/` there. `python3 -I /private/tmp/<run>/list_units.py <profile> /private/tmp/<run> --mode refine` → `units.json` (`[{tier, folder, n, root_only?}]`, folder relative to `memory_root`); exit 1 / `UNCOVERED` = atoms no unit reaches → fix before launching. Batch subset or hand edits → re-run with `--check /private/tmp/<run>/units.json` (batch: check full list first, then subset).
2.  **Pre-check:** `python3 -I /private/tmp/<run>/check_memory.py <profile>`. Also read `<memory_root>/memory_discrepancies_for_review.md` if present: open findings from earlier runs/harvests → pass items to relevant unit auditors. After apply (step 10): remove resolved items, add new unresolved findings. Package installs just done → confirm visible to runtime (e.g. R `.libPaths()`).
3.  **Workflow:** Workflow `scriptPath: .claude/skills/memory-refine/scripts/memory-refine.js`, args `{root, scratch, date, profile, units, batch?, critic?, rot}` (`root`/`scratch` absolute; `units` = contents of `units.json`; `rot` = text of `rot_categories.md`). Returns per unit only non-keep actions (`fix | trim | recompress | merge_into | graveyard`, full `new_text`), conflicts, gaps.
4.  **Summarise:** `python3 -I /private/tmp/<run>/summarize_refine.py <workflow_output_file>` → action counts per auditor + per tier, multi-touched slugs, merges/graveyards, `needs_user` conflicts, critic coverage + other gaps. Saves `refine_result.json`.
5.  **Tell user:** `needs_user` conflicts (table: atoms, claim A vs B, sources, recommendation), rot fixes (table: atom, what is generalised), packages still not visible, critical bugs. Ask for rulings.
6.  **Stage:** `python3 -I /private/tmp/<run>/stage_refine.py <profile>` → single-auditor slugs in `merge3/atoms/<folder>/`; multi-auditor slugs + merge targets → `merge3/reconcile/<slug>.json`; graveyard list → `merge3/graveyard.json`. Actions a tier does not allow → `SKIPPED`.
7.  **Reconcile** multi-touched slugs with one `general-purpose` agent: keep unit-auditor corrections, apply cross-tier trims (content moved to its home + `[[link]]`), apply critic must-fix items, Source line per tier rule; write to `merge3/atoms/<folder>/`; report genuine contradictions.
8.  **Apply:** `python3 -I /private/tmp/<run>/stage_refine.py <profile> --apply <date>` → copies staged atoms (new files indexed under their `## tier` / `### sub` heading), moves graveyard atoms + drops their index lines, appends graveyard README, relinks `[[merged]]` → `[[target]]` in memory + profile `link_dirs` + `projects/` (printed `relinked (project)`; nothing else there changes). Same-slug folder moves delete the old file; pure moves (same slug, byte-identical text) pass even in restricted tiers (e.g. style). Pure-graveyard links → fix by hand (check_memory `DANGLING`, `PROJECT DANGLING`).
9.  **User rulings** → Edit tool on affected atoms. Update index header line.
10. **Check:** `check_memory.py <profile>` again (shared tiers + `KIND` + per-project health lines; `ROT LINK` = shared atom pointing into `projects/` → generalise or drop the link).
11. **Final spot-check (recommended):** 2 `general-purpose` reviewers split by paper; ≥2 claims per paper vs PDF pages (prefer numbers, defaults, new atoms) + ≥2 call signatures on installed packages; PASS/FAIL/UNCLEAR table; apply FAIL corrections; label unsupported text as inference.
12. **Summary:** atoms rewritten/merged/graveyarded per tier; rot fixed; rulings applied; spot-check result; remaining gaps (critic table); packages missing.

## Traps
-   Unit + cross-tier auditors both rewrite the same slug → never apply both `new_text`s; reconcile (step 7).
-   Auditor "verified" claims can be wrong: a list-vs-element argument bug was caught only by running code. Prefer evidence that ran code.
-   Version drift: atoms cite development versions vs installed → cite installed.
-   `**Source:**` per tier: `required` = exactly one final line; `optional` = at most one; batch edits add a second → check_memory flags it.
-   Agents write inferences as paper facts → require page evidence.
-   PDF text extraction garbles tables/symbols → page images before trusting table values.
-   User-ruling atoms in reasoning/reference tiers: no PDF to "correct" them against → disagreement is a conflict, never a silent fix.
-   Profile `readonly_memory` = read-only for lit-harvest (legacy), not for refine; refine obeys tier `refine`.
-   Same subfolder name in two tiers (e.g. `workflow`) → always pass folder as full path from memory root.
-   Workflow output file = JSON wrapper → scripts unwrap `result`.
