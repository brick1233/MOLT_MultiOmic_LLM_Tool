---
name: multiomic_input_bundle_practices
description: Practices for de-identified multi-omic input bundles — covariates-retained vs regressed version per bundle, one object per block + feature annotation, batch→filter→subset→z-norm order, drop constant features, variance screen never on z-normed data, deID key kept off-repo, load one file at a time; layout is one practice, never enforced on new input
metadata:
  type: general-fact
  kind: data_practice
---

Bundle = de-identified samples × features block list for multi-omic tools; one directory per bundle, each a sample flavour (e.g. omics only; omics + phenotype set 1; omics + phenotype set 2). Samples = subjects (`<subject_key>`) matched across every platform/score in the bundle.

Two versions per bundle, block → source assay (covariates retained | regressed):
- platform with SVs: SV-corrected assay (platform's own SVs removed; design keeps outcome + adjustment covariates, so their effects stay) | SV- and covariate-corrected assay (adjustment covariates + SVs removed, outcome kept). SV count per platform from its own estimate ([[sva_limma_workflow]]).
- platform without SVs: `<assay>` | covariate-corrected `<assay>`. Prefer the non-quantile-normalised assay when quantile normalisation existed only to bridge runs.
- derived/signature rows (`<signature_row>`, other platforms' signature scores) appended to their platform block + feature annotation.
- phenotype block (phenotype bundles only): retained | covariate-removed — intercept-only design, adjustment covariates removed; replicate sets of one subject (e.g. paired sites/tissues) fit jointly, blocked on `<subject_key>` via `duplicateCorrelation`.
- shared-feature subset of the phenotype block: same two sources, restricted to features non-constant in EVERY replicate set → identical columns across those bundles.
- PRS / germline scores: all score columns, identical in both versions — built from SNPs, no covariates to remove.

SVs themselves not stored in bundles. Order: `removeBatchEffect` on the full case-control set (regressed step weighted by `arrayWeights`) → CV filter large platforms → subset to bundle samples → `scale()` per feature within bundle samples (general whole-cohort-then-subset-then-scale ruling + CV-filter counts → [[pre_integration_data_readiness]]). Phenotype features with sd == 0 on retained data in a bundle's samples dropped from both versions.

Storage: two files per bundle (covariates retained / regressed); each holds separate objects (not a list): covariate table, one object per block, feature annotation per omic block (post filter, incl. signature rows). Plain `save(obj, obj2, ..., file = path)` / `load(file = path)`; identical object names across files → each `load()` overwrites the previous. Covariate table from an SCE's colData: `<outcome>` + categorical covariates as factors; continuous covariates z-normed per bundle. No per-block CSVs — they clutter and break; deID key is the only CSV. Bundle dir holds only its two files; a leftover pre-split combined file = unused, delete.

Optional side files at the bundle-collection root: CV ranking of a large platform's features for MOFA (data.frame `feature`, `cv_rank`; rank 1 = most variable), used to drop low-variance features so the large assay does not dominate factors; univariate significant-feature list (features significant in univariate case-control analyses at adjP < 0.05; [[univariate_results_support_integration]]). MOFA screen of that platform = CV top N ∪ its rows of the significant-feature list; never screen on pre-scale SD (`scaled:scale`) — when raw mean/sd are withheld upstream as protected info, z-normed bundles carry no valid variance metric (user ruling 2026-12-13). Applies only to bundles whose raw mean/sd were withheld; inputs with real mean/sd may screen on them.
Layout/naming above = one way such bundles are produced, not a requirement: the tool accepts input from other sources with other naming/layout — never enforce these conventions on new input.

`<subject_key>` → deID `<sample_id>`: seeded shuffle over the full matched set, one key shared by all bundles; seed + key CSV live only with the build script's outputs — never in the input-data directory, memory or git. Never the default script seed.

**Why:** z-norm after subsetting — DIABLO expects centered+scaled data on the samples actually modeled. Non-quantile-normalised assay: quantile normalisation that existed only for compatibility across runs is unnecessary here; z-norm alone keeps biological distributions. Constant feature → `scale()` gives NaN or floating-point-noise z-scores; its covariate-removed version carries only covariate fit, no signal. Intercept-only phenotype design — if a block is measured in one outcome group only, there is no outcome contrast to protect.
<!-- improve: add your own language or context here -->
**How to apply:** Loading bundles → retained vs regressed = covariates kept vs removed; load one file at a time or rename after each `load()`. Block measured in one outcome group only → those bundles are single-group, outcome constant → never with the case-control outcome, within-group questions only; compare replicate sets via the shared-feature subset, not the full phenotype block. Rebuilding → key regenerated each run, IDs stable only while matched subject set + order unchanged. Derived/signature rows in blocks (signature scores, ukbnmr ratios) → decide per [[pre_integration_data_readiness]].
<!-- improve: your shorthand or trigger condition -->

**Source:** user rulings 2026-12-13
