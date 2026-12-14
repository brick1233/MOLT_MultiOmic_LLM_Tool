---
name: style_theme_classic_default
description: theme_classic default for final/presentation figures (theme_bw only early EDA) + fixed per-plot theme() override block (bold title, grey30 subtitle, big axis text, bottom legend, minor grid blanked); palettes defined once near top as colorXxx
metadata:
  type: user-style
---

`theme_classic()` = default theme for any final/presentation figure. `theme_bw()` reserved for early EDA, where background gridlines help read values off panel. Always call a theme explicitly; never ship ggplot2 default grey theme.

Presentation figures carry a fixed `theme()` override block pasted on top of `theme_classic(base_size = )`, column-aligned, reused near-verbatim per plot rather than hoisted into a shared theme object: bold oversized `plot.title`, `grey30` subtitle, enlarged `axis.title`/`axis.text`, bold `legend.title`, `legend.position = "bottom"`, `panel.grid.minor = element_blank()`. Individual sizes tuned down per figure where labels are long.

Colour palettes defined once near top of document, named `colorXxx` camelCase (e.g. `colorSpecDark <- brewer.pal(n = 8, name = "Dark2")` for group-level colouring, applied via `scale_color_manual(values = colorSpecDark)`); fixed per-plot maps kept constant across sibling plots (e.g. `sig_colors` in [[style_correlation_scatterplot]]).

Overrides analyzr group default (`theme_bw()` for most plots, `theme_classic()` only for PCA/ordination): user rule above wins.

**Why:** theme_classic is simple, professional — stripped panel forces plot components to work together or expose themselves as noisy, which a presentation figure needs. theme_bw grid = EDA scaffolding. Override sizes set for projected/embedded viewing, where ggplot defaults are too small; block kept per-plot so one crowded figure can be adjusted without shifting every other figure — duplication accepted for same reason helper functions are avoided ([[style_no_helper_functions]]). Palettes defined once keep group colours consistent across a document.
<!-- improve: add your own reasoning, the stage where you switch over, or your preferred base sizes -->
**How to apply:** new ggplot for result/figure → `theme_classic(base_size = <n>)` + override block, matching existing sizes; adjust one entry for that figure rather than editing a shared theme. Existing `theme_bw()` in an atom or script (e.g. [[style_volcano]], [[style_ggplot_tile_heatmap]]) fine for EDA stage; one-line swap when plot goes final — don't mass-rewrite memory or scripts.
<!-- improve: your trigger for "this plot is now final" -->
