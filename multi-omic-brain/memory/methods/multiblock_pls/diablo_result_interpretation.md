---
name: diablo_result_interpretation
description: DIABLO output plots and how to read them — plotDiablo, plotIndiv consensus/per-block, plotVar, plotLoadings contrib='max', circosPlot cutoff 0.7, network cutoff 0.4, cimDiablo; enrichment of selected features; correlation ≠ regulation
metadata:
  type: stat-fact
---

Calls (pkg docs, verified on installed mixOmics 6.34.0, 2026-12-11) + reading:
- `plotDiablo(model, ncomp = 1)`: correlation between block components on a component set.
- `plotIndiv(model, ind.names = FALSE, legend = TRUE)`: per-block sample plots; consensus plot = average of components across blocks. Test samples can be overlaid on training 95% confidence ellipses to check reproducibility. Expect clear condition separation; separation on training data alone optimistic → confirm with CV error.
- `plotVar()`: correlation circle of selected variables.
- `plotLoadings(model, comp = , contrib = 'max', method = 'median')`: absolute loading weights per block = variable importance; colour = group where feature maximally expressed (`contrib = 'max'`); sign = direction along component. Defaults: `contrib = NULL` (no class colouring), `method = "mean"`.
- `circosPlot(model, cutoff = 0.7)` (`cutoff` required, no default → error "'cutoff' is missing"; `comp = 1:min(object$ncomp)` default): between/within-block correlations of selected variables; similarity score analogous to Pearson r (González 2012); colour-coded +/- links above cutoff; side colours = omics type; optional per-group expression line plots (`line = TRUE`). Strong cross-layer links → trans-omics relationships invisible in single-layer analysis; correlation ≠ regulation.
- `network(model, blocks = , cutoff = 0.4)` (default `cutoff = 0` → set it): correlated selected variables (Singh used |r| > 0.4); communities by edge betweenness (igraph).
- `cimDiablo(model, comp = )` (block.splsda objects only; generic `cim()` also exists): clustered image map, Euclidean distance + complete linkage; default samples in rows (colour bar = outcome group) × selected variables (centered, scaled) in columns (colour bar = omics type); `transpose = TRUE` flips.
- `selectVar(model, block = , comp = )`: selected features per component and layer → pathway enrichment ([[factor_component_pathway_enrichment]]). keepX=10 per layer gives very short lists → enrichment underpowered (Anagho); size panel for enrichment at tuning ([[diablo_implementation]]).
- Systematic post-fit read (confidence grade, modules on raw r — circos similarity groups features by component, not biology — graded descriptive biology) → [[diablo_interpretation_decisions]].

**Source:** Singh2019-wx p.3, p.6; supp p.25-26, p.32; Anagho-Mattanovich2026-ju p.8, p.9; Rohart2017-eg p.12 (Fig 4); pkg source github.com/mixOmicsTeam/mixOmics R/plotDiablo.R, R/circosPlot.R, R/network.R, R/cimDiablo.R, R/plotLoadings.R, NAMESPACE (verified 2026-12-10); pkg docs mixOmics 6.34.0 (installed, verified 2026-12-11)
