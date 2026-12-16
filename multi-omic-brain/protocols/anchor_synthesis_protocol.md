# Anchor synthesis protocol

Version 0.1 (2026-12-13). Project-agnostic. Synthesises several methods run on one anchor feature (a protein, gene or metabolite of interest) into one evidence table, tests whether the methods agree, grades links to known biology, and writes a reviewer doc + reader doc. Project-specific runs, numbers and file mappings live in project memory (`multi-omic-brain/memory/projects/<project>/`), never here. Memory pointer: `anchor_feature_triangulation`.

## Status

| Step | Tested | Template |
|---|---|---|
| 1–7 | once, hand-built synthesis script (no template yet) | no |

## Steps

1.  **Arms.** Each method run on the anchor = one arm, each with its own significance rule (e.g. univariate scan FDR, co-expression module membership, ranked-set enrichment leading edge, supervised multivariate stable selection, unsupervised factor ~ anchor top weights). Record each arm's rule and feature count.
    -   Supervised multivariate arm: confirm the design with the user before fitting. Do not use the anchor as the outcome unless the user specifies it.
    -   Unsupervised arm: the anchor must not be in the model (`stopifnot`), so factor ~ anchor is not circular.
    -   Every arm: drop the anchor feature (all its assays/aptamers) from the predictor blocks before fitting, and guard it (`stopifnot(!anchor_id %in% colnames(X_block))`). An anchor left among the predictors selects itself and its near-duplicates, so any link to the anchor is circular.
2.  **Evidence families, not arms.** Arms sharing one input statistic (e.g. a univariate t feeding a module and a ranked-set enrichment) form one family. Families are distinct, not independent (a supervised arm also uses the anchor). Tiers (convention): all families = high, ≥ 2 = moderate, 1 = weak.
3.  **Rank check.** Per feature: Spearman with the anchor on all samples vs without any high-leverage sample on the anchor; a feature that fails drops one tier. Factor level: partial Spearman (residualise factor and anchor on the design covariates, then Spearman).
4.  **Method agreement** — report all three:
    a.  Top-list overlap: Fisher test per arm pair; universe = features both methods could select (the factor model's view features when it is in the pair; only set-mapped features can enter a set arm). p descriptive only — features are correlated.
    b.  Whole-profile agreement: factor weights vs each feature's rho with the anchor (Spearman across features). Null = permute the anchor across samples (≥ 1000), recompute per-feature rho, weights fixed. Valid without refit only if the model, the feature screen and the factor choice never used the anchor; if the factor was chosen because it tracks the anchor, take the max over factors inside each permutation, or state the p as conditional on that choice. Permute within case/control strata. Restates factor ~ anchor across features; not separate confirmation.
    c.  Axis agreement: supervised component scores vs factor scores (Spearman, BH).
    Zero top-list overlap with profile agreement = same direction, different representatives of correlated blocks — not disagreement.
5.  **Pre-specified hypothesis sets** (from the anchor's literature) read separately from data-driven hits.
6.  **Annotation + anchor-mode link grading.** `multi-omic-brain/protocols/diablo_interpretation_protocol.md` Steps 6–7, anchor mode: connector grades anchor × each functional group (one row per group, `module` = `item_a` = anchor, `item_b` = group), A–U scale, spot-check every A. Coverage guard on every feature a downstream doc displays.
7.  **Documents.** Reviewer doc (synthesis Rmd: decisions, every table, caveats) + reader doc (next script number; sections = the questions: do methods agree? what moves with the anchor? how much is known biology?) per `feedback_interpretation_two_docs`. Review both with `work-reviewer`.

## Pitfalls

-   No top-list overlap ≠ disagreement (sparse methods pick different members of correlated blocks) → Step 4b.
-   Anchor leverage: check the anchor for single-sample leverage (|z|, rank rerun) before reading hit counts; label rank-robust features (Step 3).
-   **Outliers are not removed on data alone.** A sample is removed only when a technical reason is evident (assay failure, QC flag, handling error documented) and the user decides the sample was bad. Extreme values, high leverage or a factor carried by one sample → report, keep the sample. Record the user's ruling in project memory; once kept, do not re-raise it. The reader doc states the kept sample once (why extreme, reason kept, which results depend on it).
-   Exogenous and pre-analytical signals in hits: features from outside the body's own metabolism (medication, diet, supplements, microbiome products) or from sample handling (intracellular proteins released by cell lysis or activation, e.g. platelet/leukocyte content) → confounder check (exposure covariate, handling time, cell counts) before reading as biology.
-   Enrichment-only shifts: a class can move by set enrichment while per-feature rho ≈ 0; say so.
-   Near-significant results (nominal p < 0.05 AND 0.05 ≤ adjusted p < 0.10) in any arm, interaction or genetic-score test: report in the reviewer doc and the reader doc as possible signals with the exact adjusted p and their robustness checks; kept out of hit counts and tiers. Clear nulls (pre-specified sets, genetic scores, interactions far from significance) are reported as likely unrelated axes, not as proven absence. Rules: `multi-omic-brain/protocols/diablo_interpretation_protocol.md` Language rules.
-   Duplicate display names (several assays per protein) → disambiguate with the table label.
