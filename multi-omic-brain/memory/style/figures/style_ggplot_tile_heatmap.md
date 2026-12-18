---
name: style_ggplot_tile_heatmap
description: Simple ggplot geom_tile heatmap for a small labelled contrast×feature grid — manual factor ordering, diverging muted red/blue, optional in-tile % labels; the un-clustered alternative to style_complexheatmap
metadata:
  type: user-style
---

Simple ggplot `geom_tile` heatmap for a SMALL labelled grid (contrast × metabolite/feature), no clustering — un-clustered alternative to [[style_complexheatmap]]. Rows manually ordered by a chosen contrast's logFC, locked via `factor(levels=)` — `<feature_id_col>` = whatever signal is measured; `melt` long over contrast columns compared side by side; diverging `scale_fill_gradient2` muted red/blue centered 0. Optional in-tile value labels via `geom_text` + `guides(fill="none")`; `(2^logFC-1)*100` for % change. x-axis names contrast/state (ticks = group tested); effect magnitude = fill color, NOT axis — relabel raw column-name levels to readable names via `scale_x_discrete(labels=)`. Title/axes/units per [[rule_plot_titles_and_axes]]: color-only version (no `geom_text`) keeps fill legend, titled with units (`logFC (log2 fold-change)` or `% change`). `theme_bw()` below = EDA stage; final → [[style_theme_classic_default]].

```r
library(reshape2)   # melt
library(ggplot2)

# order rows by a chosen contrast's logFC, then lock that order as factor levels
# (ggplot honors factor level order on a discrete axis — this fixes the y-axis order)
tile_res <- tile_res[order(tile_res$<order_logFC_col>), ]
tile_res$<feature_id_col> <- factor(tile_res$<feature_id_col>, levels = tile_res$<feature_id_col>)

# long form over the contrast columns compared side by side
tile_long <- melt(tile_res, measure.vars = c("<contrastA_logFC>", "<contrastB_logFC>"))

# optional: log2 fold-change -> percent change, for in-tile labels / % fill
tile_long$value_percentage <- ((2^(tile_long$value)) - 1) * 100

ggplot(tile_long, aes(x = variable, y = <feature_id_col>, fill = value_percentage,
                      label = round(value_percentage, 1))) +
  geom_tile() +
  geom_text() +                          # drop this line for a plain color-only tile grid
  theme_bw() +
  scale_fill_gradient2(high = scales::muted("red"), low = scales::muted("blue")) +   # diverging, centered 0
  guides(fill = "none") +                # hide legend ONLY when values are printed in-tile
  scale_x_discrete(labels = c(           # relabel raw column-name levels to readable contrast names
    "<contrastA_logFC>" = "<Contrast A>",
    "<contrastB_logFC>" = "<Contrast B>"
  )) +
  labs(title = "<Effect/comparison> (<timepoint(s)>): <Platform> Metabolites",
       x = "Contrast", y = "Metabolite")
```
<!-- improve: your usual <feature_id_col> ordering column + how you like contrast ticks worded -->
