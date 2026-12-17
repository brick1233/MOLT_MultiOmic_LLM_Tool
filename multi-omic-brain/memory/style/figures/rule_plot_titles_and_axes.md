---
name: rule_plot_titles_and_axes
description: Every plot gets explicit axis titles + descriptive, concise main title + metric units (axis or legend) so it self-explains without the code; knitted docs: title must fit document width (overflow → subtitle/caption); plot versions and facet panels get "A./B." prefixes
metadata:
  type: rule
---

Every ggplot: explicit axis labels (`labs(x=, y=)`) + descriptive main title (`labs(title=)`) — not generic ("Volcano Plot") but naming the actual effect/comparison, relevant timepoint(s), platform. Format: `"<Effect/comparison description> (<timepoint(s)/context>): <Platform> Metabolites"` (swap feature type for other omics), e.g. `"Average Effect of <Treatment> (<timepoints>): <Platform> <Feature type>"`. Concise always. Fit depends on output:
- Knitted doc (Rmd HTML/PDF): document sets plot width (chunk `fig.width`/`fig.height`, default 7 in) → title must fit at that size, never hang over or get cut. Context that doesn't fit (covariates removed, platforms combined, n) → `labs(subtitle=)`; how to read the plot → caption (`fig.cap`).
- Standalone file (`ggsave`) or presentation slide: no document constraint → set width/height so the title fits; subtitle optional; caption lives on the slide/report, not in the plot.

Units required: metric's unit in axis title or legend title (e.g. `Percent Change (%)`, `logFC (log2 fold-change)`) — prefer axis, else legend. Fill/color encodes effect (heatmap tiles) → unit on legend, axis names contrast/state, not effect. No unit exists (PCA, MDS, tSNE score axes) → don't force one; label axis with component/dimension name.

Multiple versions of same plot (e.g. pre/post filter) or facet panels of one figure → capital-letter prefix in title or strip label: `"A. Pre-filtered"`, `"B. Post-filtered"`.

**Why:** plot must stand alone when shared/reviewed later, without code that made it — reader knows what's plotted, over what timeframe, on what platform, in what units without asking. Plots must be understood by themselves. Knitted docs constrain plot width, so long titles get cut off there; saved files and slides set their own dimensions (user, 2026-12-13). Letter prefixes let sibling versions and panels be referenced unambiguously in text and captions.
**How to apply:** any plot output (volcano, scatterplot, heatmap, tile plot) → `labs(title=, x=, y=)` required + units on axis or legend title. Title names specific effect/contrast + timepoint + platform, concise; knitted doc → fit chunk width, spill-over → subtitle or caption; saved file/slide → size the export to fit. Unitless plots (PCA/MDS/tSNE) → component/dimension name, no unit. Several versions or facet panels → `A.`/`B.` prefixes. See [[style_volcano]], [[style_correlation_scatterplot]], [[style_complexheatmap]], [[style_ggplot_tile_heatmap]].
<!-- improve: any plot type where you DON'T want units forced (e.g. unitless PCA score axes)? -->
