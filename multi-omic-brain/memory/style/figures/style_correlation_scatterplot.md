---
name: style_correlation_scatterplot
description: Cross-study effect-vs-effect correlation scatterplot style — 4-group sig coloring, ggrepel + lm + ggpubr::stat_cor on the both-significant set only, n>=3 floor
metadata:
  type: user-style
---

Scatterplot comparing two per-feature effect estimates — a reference effect (e.g. disease case-control logFC) vs a treatment-contrast logFC. 4 mutually-exclusive sig groups drive color; labels/lm/r use both-significant set ONLY; n-floor + finite ggrepel max.overlaps. Presentation styling: neutral black lm line + light grey CI ribbon (color already encodes sig_group, so a colored fit line reads decorative), `ggpubr::stat_cor` rather than hand-pasted r label, near-zero panel expansion via `expansion(mult=)`, `theme_classic` ([[style_theme_classic_default]]). Title/axes/units per [[rule_plot_titles_and_axes]].

```r
library(ggplot2)
library(ggrepel)
library(ggpubr)

# 4 mutually-exclusive significance groups drive point color
ref_sig      <- !is.na(joined$ref_adj.P.Val) & joined$ref_adj.P.Val < 0.05
contrast_sig <- !is.na(joined$adj.P.Val)     & joined$adj.P.Val     < 0.05   # use P.Value for nominal threshold
sig_group <- character(nrow(joined))
for(i in seq_len(nrow(joined))){
  if(ref_sig[i] && contrast_sig[i]) sig_group[i] <- "Reference + contrast"
  else if(ref_sig[i])               sig_group[i] <- "Reference only"
  else if(contrast_sig[i])          sig_group[i] <- "Contrast only"
  else                              sig_group[i] <- "None"
}
joined$sig_group <- factor(sig_group, levels = c("None","Reference only","Contrast only","Reference + contrast"))

# fixed color per significance group — kept constant across all contrast plots for comparability
sig_colors <- c("None"="grey80","Reference only"="#E69F00","Contrast only"="skyblue3","Reference + contrast"="maroon4")

# labels, lm line, and Pearson r all use the both-significant set ONLY
shared <- joined[joined$sig_group == "Reference + contrast", ]

p <- ggplot(joined, aes(x = ref_logFC, y = logFC)) +
  geom_point(aes(color = sig_group), alpha = 0.6, size = 2) +
  geom_hline(yintercept = 0, linetype = 2, linewidth = 0.6) +
  geom_vline(xintercept = 0, linetype = 2, linewidth = 0.6) +
  # reference line: slope = 1 when the two effects are expected to agree in direction,
  # slope = -1 when the second effect is expected to oppose/correct the first (treatment reversing a disease effect)
  geom_abline(slope = -1, intercept = 0, linetype = 2, color = "red", alpha = 0.5, linewidth = 0.6) +
  scale_color_manual(values = sig_colors, drop = FALSE) +           # constant legend across plots
  scale_x_continuous(expand = expansion(mult = 0.01)) +             # small pad on both axes
  scale_y_continuous(expand = expansion(mult = 0.01)) +
  theme_classic(base_size = 16) + theme(legend.position = "bottom")

# labels at n>=1; lm line + r only at n>=3 (2 pts -> r=+/-1, zero resid df; <2 -> cor() errors "no complete element pairs")
if(nrow(shared) >= 1){
  p <- p + geom_text_repel(data = shared, aes(label = rownames(shared)),
                           seed = 404, max.overlaps = 25)   # finite: Inf -> ggrepel "depth" NULL-grob error (ggplot2 >= 3.5)
}
if(nrow(shared) >= 3){
  p <- p +
    # neutral fit line: black line + grey70 ribbon at alpha 0.25; fullrange extends the lm across the whole panel
    geom_smooth(data = shared, method = "lm", formula = y ~ x, se = TRUE,
                color = "black", fill = "grey70", alpha = 0.25, fullrange = TRUE, linewidth = 0.7) +
    # stat_cor computes r and p from `shared` itself, so the label cannot drift out of sync with the fitted line
    ggpubr::stat_cor(data = shared, method = "pearson", cor.coef.name = "r",
                     r.accuracy = 0.01, p.accuracy = 0.01,   # p.accuracy gives "p < 0.01" via scales::pvalue, not a misleading "p = 0.00"
                     label.x.npc = "right", label.y.npc = "top",
                     hjust = 1.1, vjust = 1.5, size = 5.5, fontface = "bold")
}
```
<!-- improve: swap in your own group-label wording / x,y column names if the generic ones read wrong -->
