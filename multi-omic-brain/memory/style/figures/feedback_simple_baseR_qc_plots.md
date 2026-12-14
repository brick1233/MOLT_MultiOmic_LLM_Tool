---
name: feedback_simple_baseR_qc_plots
description: Prefer terse base-R barplot for weight/QC diagnostic plots over multi-line faceted ggplot; ggplot reserved for result figures
metadata:
  type: user-feedback
---

Weight/QC diagnostics → base-R `barplot(sce$weights, col = as.integer(as.factor(<factor>)))` + matching `legend(...)`, colored by a colData factor. Shipped as set of 2-3 barplot+legend pairs, one per factor (site, sex, treatment), stacked in one chunk before the fit. Not faceted multi-line ggplot with `labs()`/`facet_wrap()`. Base-R diagnostic never the only visualisation of a result — results get ggplot.

**Why:** quick throwaway QC checks — speed + readability over polish. Simple QC plot coarsely assessing sample weight distributions to flag variable patients.
<!-- improve: where DO you want ggplot instead (publication figs)? -->
Scope = QC/weight plots only; final-figure ggplot conventions → [[style_theme_classic_default]] / [[style_volcano]].
**How to apply:** diagnostic/QC plot → base-R barplot/plot, color by factor via `c("col1","col2")[as.integer(as.factor(x))]`, add matching `legend()`. Reserve ggplot for result/publication figures.
<!-- improve: your shorthand -->
