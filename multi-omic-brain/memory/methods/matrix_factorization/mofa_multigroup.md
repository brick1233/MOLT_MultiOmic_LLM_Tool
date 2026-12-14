---
name: mofa_multigroup
description: MOFA+ multi-group mode — groups = non-overlapping sample sets (condition/batch/site/cohort), group-wise ARD on factors, per-group centring; goal = shared vs group-specific variation not mean differences; create_mofa(groups=), defaults, guards, caveats
metadata:
  type: stat-fact
---

Model (Argelaguet2020-gn): samples split into G non-overlapping groups, features into M views; Y_gm = Z_g W_m^T + ε_gm. Weights W_m shared across groups; factor activity can differ per group through group-wise ARD prior on factors (plus optional spike-and-slab on factors). G = 1 → plain MOFA. Overview → [[mofa_framework]].

What it answers:
- Which factors are active in all groups vs only some → R² per factor × group × view.
- NOT differential mean levels between groups: features centred per group (intercepts removed) before fitting → group mean shifts removed by design. prepare_mofa message: aim is variability *within* groups; to find a factor separating groups, do NOT use multi-group.
- Groups usually from design (conditions, batches); data-driven groups allowed. No "right" grouping, only more or less useful ones.

R steps (MOFA2 1.20.2 installed):
1. `MOFAobject <- create_mofa(data_list, groups = grp)`; signature `create_mofa(data, groups = NULL, extract_metadata = TRUE, ...)` (GitHub master adds `assays = NULL`). `grp` = character vector, one label per sample (column), same order as matrix columns. `groups = NULL` → all samples in "group1".
2. Feature selection: account for group effect before choosing highly variable features → HVFs per group then take union, or regress out group effect before HVF selection (prepare_mofa advice).
3. `get_default_data_options()`: `center_groups = TRUE`, `scale_groups = FALSE`, `scale_views = FALSE`, `use_float32 = TRUE`. **Modifiable:** `scale_groups` / `scale_views` = TRUE → unit variance per group/view (when group/view variance scales differ and should not drive factors). Keep `center_groups = TRUE`: per-group centring is the point of the design (source comment: mandatory).
4. `get_default_model_options()`: G > 1 → `ard_factors` TRUE automatically (FALSE for G = 1); `spikeslab_factors = FALSE`. **Modifiable:** `spikeslab_factors <- TRUE` → sparse factor values (factor active in subset of samples).
5. `prepare_mofa` → `run_mofa(..., use_basilisk = TRUE)` as in [[mofa_implementation]]. `prepare_mofa` warns if any group has < 10 samples and prints multi-group advice.
6. Read: `plot_variance_explained(MOFAobject, x = "group", y = "factor")` (or `split_by = "view"`) → shared vs group-specific factors.

Caveats:
- Group size affects solution: more samples per group → more complexity → more factors retrieved (Argelaguet2020-gn p.13). Inference (not in paper): unbalanced groups may let largest group's structure dominate factors.
- Bulk cohort of ~100s split into groups → per-group n small; warning at < 10; stability → [[integration_robustness_sample_size]].
- Batch: regress out a priori or use batch as group ([[batch_and_confounder_adjustment]]). Batch confounded with condition → per-group centring also removes condition mean effects (inference from centring design).

**Source:** Argelaguet2020-gn p.2-3, p.10-11, p.13; pkg MOFA2 1.20.2 installed (create_mofa, prepare_mofa, default options; verified 2026-12-11); GitHub master R/create_mofa.R (assays arg, 2026-12-11)
