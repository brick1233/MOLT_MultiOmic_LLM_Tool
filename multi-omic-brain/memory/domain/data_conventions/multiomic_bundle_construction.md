---
name: multiomic_bundle_construction
description: Template for de-identified multi-omic input bundles (input_data/internal_data/bundle_<X>_<contents>/) — retained vs regressed RData per bundle, per-object blocks + rowData, batch→filter→subset→z-norm order, deID key kept off-repo, load one file at a time; naming not required of other inputs
metadata:
  type: general-fact
---

Bundle = de-identified samples × features block list for multi-omic tools; one dir per sample flavour, `input_data/internal_data/bundle_<X>_<contents>/` (e.g. omics only; omics + phenomics set 1; omics + phenomics set 2). Samples = subjects (`subject_id`) matched across every platform/score in the bundle.

Two versions per bundle, block → source assay (retained | regressed):
- platform with SVs: `logcounts_sv_corrected` (platform's own SVs removed; design keeps outcome + adjustment covariates, so their effects stay) | `logcounts_sv_AND_covar_corrected` (adjustment covariates + SVs removed, outcome kept). SV count per platform from its own estimate ([[sva_limma_workflow]]).
- platform without SVs (e.g. Metabolon `projected`): `<assay>` | `<assay>_covar_corrected`.
- derived/signature rows (e.g. `Disease_signature_Nightingale`, other platforms' signature scores) appended to their platform block + rowData.
- phenomics (phenomics bundles only): `phenotype_data_<set>` | `phenotype_data_covar_removed_<set>` — intercept-only design, adjustment covariates removed; replicate sets of one subject (e.g. paired sites) fit jointly, blocked on `subject_id` via `duplicateCorrelation`.
- phenomics_shared: same two sources, restricted to features non-constant in EVERY replicate set → identical columns across those bundles.
- PRS / germline scores: all score cols, identical both versions — built from SNPs, no covars to remove.

SVs themselves not stored in bundles. Order: `removeBatchEffect` on full case-ctrl set (regressed step weighted by `arrayWeights`) → CV filter large platforms → subset to bundle samples → `scale()` per feature within bundle samples (general whole-cohort-then-subset-then-scale ruling + CV-filter counts → [[pre_integration_data_readiness]]). Phenomic features with sd == 0 on retained data in a bundle's samples dropped from both versions.

Saved as two RData per bundle: `<NN>_bundle_<X>_<contents>_covars_retained.RData` / `_covars_regressed.RData`; each holds separate objects (not list): `covariates`, one object per block (`somascan`, `nightingale`, `metabolon`, `prs`, + `phenomics`, `phenomics_shared`), `<platform>_rowData` per omic block (post filter, incl. signature rows). Plain `save(obj, obj2, ..., file = path)` / `load(file = path)`; same object names all files → each `load()` overwrites previous. `covariates` from an SCE's colData: outcome + categorical covariates as factors (e.g. `CaseStatus`, `Sex`, `Comorbidity`); continuous (`Age`, `BMI`) z-normed per bundle. No per-block CSVs — they clutter and break; deID key only CSV. Bundle dir holds only its two RData; unsuffixed pre-split RData = unused, delete.

`internal_data/` root side files (optional): CV ranking of a large platform for MOFA (data.frame `feature`, `cv_rank`; rank 1 = most variable), used to drop low-variance features so large assay does not dominate factors; univariate significant-feature list (features significant in univariate case-ctrl analyses at adjP < 0.05; [[univariate_results_support_integration]]). MOFA screen of that platform = `cv_rank` top N ∪ its rows of the significant-feature list; never pre-scale SD (`scaled:scale`) — raw mean/sd withheld upstream as protected info, so z-normed bundles carry no valid variance metric (user ruling 2026-12-13). Applies to such internal bundles only; other inputs with real mean/sd may screen on them.
File names/structure above = how these bundles were produced, not a requirement: the tool accepts input data from other sources with other naming/layout — never enforce these conventions on new input.

`subject_id` → deID `<sample_id>`: seeded shuffle over full matched set, one key shared by all bundles; seed + key CSV live only at build script's results root — never in `input_data/`, memory or git. Never the default script seed.

**Why:** z-norm after subsetting — DIABLO expects centered+scaled on samples actually modeled. Metabolon `projected` over quantile-normalised `normalised`: quantile norm existed only for compatibility across two Metabolon runs, z-norm alone keeps biological distributions. Constant phenomic feature → `scale()` gives NaN or floating-point-noise z-scores; its covar-removed version carries only covariate fit, no signal. Phenomics intercept-only — phenotypes measured in cases only, no contrast to protect.
<!-- improve: add your own language or context here -->
**How to apply:** Loading bundles → retained vs regressed = covariates kept vs removed; load one file at a time or rename after each `load()`. Phenomics only in cases → those bundles case-only, outcome constant → never with the case-ctrl outcome, within-case questions only; compare replicate sets via `phenomics_shared`, not `phenomics`. Rebuilding → key regenerated each run, IDs stable only while matched subject set + order unchanged. Derived/signature rows in blocks (signature scores, ukbnmr ratios) → decide per [[pre_integration_data_readiness]].
<!-- improve: your shorthand or trigger condition -->

**Source:** user rulings 2026-12-13 (template generalisation; cv_rank screen — SD screen in an earlier internal MOFA project version was the mistake); bundle build used by internal MOFA + anchor projects
