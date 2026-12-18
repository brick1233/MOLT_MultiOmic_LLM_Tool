---
name: style_complexheatmap
description: Project-agnostic ComplexHeatmap style for effect-size heatmaps — row-scale, optional direction-flip, ward.D2, colorRamp2 anchored at real min/max with 0 midpoint (median when 0 is meaningless)
metadata:
  type: user-style
---

ComplexHeatmap style for effect-size / response heatmaps. Build matrix from an EXTRACTED assay copy (never mutate master SCE); row-scale; cluster ward.D2; diverging color centered at 0; row labels assigned LAST. Direction-flip OPTIONAL, not default — only for interpretability.

```r
library(ComplexHeatmap)
library(circlize)   # colorRamp2

# matrix from an EXTRACTED assay copy (never mutate master SCE)
mat <- assay(sce_subset, "<effect_assay>")

# row-scale
mat_scaled <- t(scale(t(mat)))

# OPTIONAL (NOT default): direction-flip chosen rows so every row reads one consistent
# "improvement" direction. Use only when a same-direction read aids interpretability
# (e.g. rows with opposing baseline signs); off by default.
for(met in flip_met_ids){
  mat_scaled[met, ] <- mat_scaled[met, ] * -1    # flip easy to misread — keep this comment
}

# row labels assigned to the extracted copy LAST, after annotations aligned by the ID key
rownames(mat_scaled) <- rowData(sce_subset)$<readable_name_col>

# col fun (min to max, unless a different scale is preferable)
col_fun <- colorRamp2(c(min(mat_scaled), 0, max(mat_scaled)),
                      c("#0A83C1", "white", "#D03C1B"))

Heatmap(
  mat_scaled,
  col                       = col_fun,
  clustering_method_rows    = "ward.D2",
  clustering_method_columns = "ward.D2",
  top_annotation            = top_ha,    # sample covariates: <covariate_cols> ...
  right_annotation          = row_ha     # an effect-size logFC column (optional ×-1 flip so "better" reads positive)
)

# export idiom: draw once into the device, close it, then draw AGAIN so the figure
# also lands in the console/knit — the draw() argument block is duplicated verbatim
png(filename = <path>, width = <w>, height = <h>, units = "in", res = 300)
draw(ht, heatmap_legend_side = "bottom", column_title = <title>)
dev.off()
draw(ht, heatmap_legend_side = "bottom", column_title = <title>)
```

`<readable_name_col>`: use the readable-name column of the platform at hand.

Cluster-block-collapsed variant (body collapsed to one median per cluster×feature-cluster block): z-score each continuous covariate ACROSS SAMPLES first, then average within cluster — raw means put demographic/clinical covariates (e.g. age, BMI) on incompatible scales needing one ramp each, so rows can't be compared; on z-scale every bar reads in SD units off one shared ramp centered at 0. Binary covariates stay within-cluster proportions of a 0/1 indicator on fixed `colorRamp2(c(0, 0.5, 1), ...)` — already interpretable, don't z-score. Categorical LABELS (group / arm / sample type) never collapsed: keep per-sample so strip shows each cluster's actual composition.

`Heatmap(name =)` sets default legend title, but `heatmap_legend_param = list(title = ...)` OVERRIDES it — stale `name =` is inert for display. Check `heatmap_legend_param` title before believing a legend is mislabelled.

**Colour-ramp anchors.** Three breakpoints read off the matrix being plotted — real `min` and `max`, never symmetric `±max(abs(.))`, so ramp spans what is actually present rather than padding the shorter tail. Midpoint `0` for effect sizes (diverging, blue negative / red positive). Where 0 carries no meaning → `c(min, median, max)`.
<!-- improve: which data earn a median midpoint over 0 -->
