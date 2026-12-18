---
name: diablo_interpretation_implementation
description: Running post-fit DIABLO interpretation — template copy + params, inputs, template specifics (permutation null, sister matching), annotation/grading agent lessons (reuse, URL separators, coverage guard, duplicate names, mislabels), validation record
metadata:
  type: stat-fact
---

Runbook (steps, inputs, file-gated stages, output columns, grading table, agent briefs) → `multi-omic-brain/protocols/diablo_interpretation_protocol.md`; decisions + read thresholds → [[diablo_interpretation_decisions]]. This atom = template setup + lessons beyond the runbook.

**Setup:** copy `multi-omic-brain/protocols/diablo_interpretation_template.Rmd` into the analysis project per the analysis-layout/naming convention (local config; interpretation script named after its parent run, own output dir). Edit only YAML params (`version_dir`, `interp_run`, `final_run`, `sister_runs`), `Project Config!` chunk (outcome_label, folds/dist/seed = final script's, signature_features, annotation_rowData + annotation_cols per block, derived_pattern), Step 0 prose, `INTERP_*`. Frame first: final run + why, sister runs = checks not competitors; unclear → ask user. Inputs = each fitted run's results dir (runbook step 4); ncomp ≥ 2; sister runs same samples, same order. Stages gated on curated CSVs in the version's info dir (runbook step 8).

**Template specifics:** permutation null refits with fixed keepX, `perm_nrepeat` 2, cached (null optimistic); stability = `perf()$features$stable` mean over repeats, absent = 0; sister comps matched by max |r| of consensus scores over common blocks, Jaccard on `feature_id`, sign agreement sign-corrected; single-block modules list their top-3 sub-cutoff cross-block partners.

**Annotation (stage 2) lessons:** general-purpose agents in parallel, one per block (split > 40 by comp), brief = runbook Step 7; shared functional_group vocabulary.
- Merge `read.csv(check.names = FALSE)` (`function` reserved); guard exact feature coverage, no NA group.
- Coverage guard = every feature any downstream doc displays (synthesis leads, reader labels), not only stage-1 list; missing → one extra agent, re-merge.
- Reuse curated rows across runs by feature_id; research only new features.
- Normalise `source_urls` separators before spot-check (agents mix `;` and ` | `).
- `<annotation_name_col>` not unique (affinity platforms can have several reagents per protein) → display = name + table label when duplicated.

**Grading (stage 3) lessons:** one connector agent on group pairs (module × functional-group pair across blocks) + feature pairs |r| ≥ 0.7. Edges inherit group grade; feature grade overrides; guard every edge graded. Spot-check every A + new A/B sources; fix mislabels (part-whole ≠ same analyte); mark unverified where source doesn't name the item. Anchor mode (one anchor, no modules): connector grades anchor × each functional group; format → runbook Step 7.

**Validated:** template reproduces a hand-built interpretation of a DIABLO run exactly (features, stability, modules, graded edges, ratings; e.g. 544 graded edges in one run); breast.TCGA 3-class, no annotation → clean. Reused for MOFA + anchor mode (e.g. 76 group pairs / 30 groups in one run). Lesson: spot-check every A grade — sampling a subset of A grades missed some (e.g. 8 of 21 sampled; URL spot-check 57/58 annotations ok) (gap: rule = every A).

**Why:** reusable, offline-reproducible interpretation (web research curated once into the version's info dir), comparable across runs/projects.
<!-- improve: add your own language or context here -->
**How to apply:** new DIABLO result → runbook + this atom; render `Rscript /private/tmp/<script>.R` (rmarkdown::render, params); stopped agent (e.g. safeguard flag) → report to user, offer manual grading, never do its work; check genetic-score coding with user before reading signs.
<!-- improve: your shorthand or trigger condition -->

**Source:** `multi-omic-brain/protocols/diablo_interpretation_protocol.md` v1.3, `multi-omic-brain/protocols/diablo_interpretation_template.Rmd`, `multi-omic-brain/protocols/anchor_synthesis_protocol.md` (tested 2026-12-13)
