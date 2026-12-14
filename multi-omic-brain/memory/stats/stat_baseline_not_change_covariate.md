---
name: stat_baseline_not_change_covariate
description: Use the pre-treatment BASELINE level as a covariate, never the on-treatment change — adjusting for a treatment-affected (post-randomization) variable is mediator/over-adjustment bias
metadata:
  type: stat-fact
---

As a model covariate use the pre-treatment BASELINE level (e.g. baseline logcounts), never the on-treatment change (e.g. zero_scaled). A variable measured after randomization and affected by treatment is a mediator; adjusting for it absorbs part of the treatment effect (over-adjustment / mediator bias). Baseline is fixed before treatment, so it is a clean confounder adjustment. Building the colData column → [[convention_coldata_baseline_covariate]].
<!-- improve: your own phrasing of the mediator/over-adjustment point -->

Example — accounting for a patient's initial metabolic profile: when testing the association of a metabolite on a patient's response, use the initial (pre-treatment baseline) value of that metabolite as a covariate, and exclude that metabolite from the tested outcomes to avoid circularity. Baseline-level covariates used as moderators in longitudinal treatment designs (e.g. `Initial_gly_Nightingale`, `Initial_alaGly_Nightingale`); outcome-exclusion step not confirmed there. Case-control instance: glycine-controlled (glyCtrl) disease effect — baseline glycine as covariate, glycine excluded from the tested outcomes.
