---
name: memory-refine
description: Whole-memory audit of a project's topic memory, driven by its harvest profile — one auditor per atom folder + cross-folder redundancy agent + completeness critic propose fix/trim/recompress/merge/graveyard, surface conflicts for user rulings, then stage, reconcile and apply with index resync and graveyard moves. Use when the user asks to clean up, audit, refine, dedupe, consolidate or prune topic memory, or after a lit-harvest batch. Not for ingesting papers (that is lit-harvest).
---

# memory-refine

Audit + trim topic memory. Project specifics come from the harvest profile (`<project>/literature/harvest_profile.json`; spec + example in `lit-harvest`). First run on the multi-omic methods tool 2026-12-11 (10 agents, ~1M subagent tokens, ~8 min; 75 proposals, 58 atoms rewritten, 0 merges).

## Philosophy
-   Goals, scope, atom kinds, core items: from profile.
-   One fact, one home: cross-folder duplicates → keep home, replace elsewhere with `[[link]]`.
-   Correctness beats brevity: a trim never removes a correction.
-   Scope = `atom_root` folders only. `projects/` under `memory_root` (per-project memory) never audited here: no PDF sources to verify against.
-   Every claim traceable to a PDF page: auditors check against the PDF recorded in `<literature_dir>/<citekey>.md` (`PDF:` line).
-   Removed atoms never deleted: moved to `graveyard_root/<folder>/<slug>.md` (outside memory → recall never loads them) with line `graveyard: <date> — <reason>; merged into [[slug]]`; one line per atom in `graveyard_root/README.md`.
-   Conflicts surfaced, not silently decided: `needs_user = true` → user rules; ruling recorded in atom as `User ruling <date>: …` with both sources cited.

## Approval
Profile `memory_skill` approval rule applies unless user waives it for the run. `needs_user` conflicts always go to the user before their atoms are finalised.

## Steps
1.  **Scratch:** `/private/tmp/<run>/` with `audit/`. Copy `scripts/` there. Read profile; list atom folders (subdirs of `atom_root`).
2.  **Pre-check:** `python3 -I /private/tmp/<run>/check_memory.py <profile>`. Also read `<memory_root>/memory_discrepancies_for_review.md` if present: open findings from earlier runs/harvests → include in audit (pass items to relevant folder auditors). After apply (step 10): remove resolved items, add new unresolved check findings. Package installs just done → confirm visible to runtime (e.g. R `.libPaths()`).
3.  **Workflow:** Workflow `scriptPath: .claude/skills/memory-refine/scripts/memory-refine.js`, args `{root, scratch, date, profile, folders}` (`root`/`scratch` absolute). One auditor per folder + cross-folder redundancy + completeness critic, in parallel. Each returns only non-keep actions (`fix | trim | recompress | merge_into | graveyard`, full `new_text`), conflicts, gaps.
4.  **Summarise:** `python3 -I /private/tmp/<run>/summarize_refine.py <workflow_output_file>` → action counts, multi-touched slugs, merges/graveyards, `needs_user` conflicts, critic coverage + other gaps. Saves `refine_result.json`.
5.  **Tell user:** `needs_user` conflicts (table: atoms, claim A vs B, sources, recommendation), packages still not visible, critical bugs. Ask for rulings.
6.  **Stage:** `python3 -I /private/tmp/<run>/stage_refine.py <profile>` → single-auditor slugs in `merge3/atoms/`; multi-auditor slugs + merge targets → `merge3/reconcile/<slug>.json`; graveyard list → `merge3/graveyard.json`.
7.  **Reconcile** multi-touched slugs with one `general-purpose` agent: keep folder-auditor corrections, apply cross-folder trims (content moved to its home + `[[link]]`), apply critic must-fix items, exactly one Source line; write to `merge3/atoms/<folder>/`; report genuine contradictions.
8.  **Apply:** `python3 -I /private/tmp/<run>/stage_refine.py <profile> --apply <date>` → copies staged atoms, moves graveyard atoms, removes their index lines, appends graveyard README. Graveyard path untested (0 merges in first run) → check by hand on first use; fix `[[links]]` to removed slugs.
9.  **User rulings** → Edit tool on affected atoms. Update index header line.
10. **Check:** `check_memory.py <profile>` again.
11. **Final spot-check (recommended):** 2 `general-purpose` reviewers split by paper; ≥2 claims per paper vs PDF pages (prefer numbers, defaults, new atoms) + ≥2 call signatures on installed packages; PASS/FAIL/UNCLEAR table; apply FAIL corrections; label unsupported text as inference.
12. **Summary:** atoms rewritten/merged/graveyarded per folder; rulings applied; spot-check result; remaining gaps (critic table); packages missing.

## Traps
-   Folder + cross-folder auditors both rewrite the same slug (13/58 in first run) → never apply both `new_text`s; reconcile (step 7).
-   Auditor "verified" claims can be wrong: a list-vs-element argument bug was caught only by running code. Prefer evidence that ran code.
-   Version drift: atoms cite development versions vs installed → cite installed.
-   `**Source:**` must be exactly one final line; batch edits add a second → check_memory flags it.
-   Agents write inferences as paper facts (2/118 spot-check FAILs) → require page evidence.
-   PDF text extraction garbles tables/symbols → page images before trusting table values.
-   Read-only memory (profile `readonly_memory`): link to it, never edit.
-   Workflow output file = JSON wrapper → scripts unwrap `result`.
