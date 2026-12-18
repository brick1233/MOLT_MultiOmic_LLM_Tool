---
name: style_volcano
description: Project-agnostic volcano-plot style — 3-tier adj.P × logFC sign coloring, labelled threshold linetype, descriptive title
metadata:
  type: user-style
---

Volcano style for limma results. x = logFC or pct_change, y = -log10(adj.P.Val). 3 significance tiers = adj.P.Val < 0.05 crossed with logFC sign only (no magnitude tiering). Vertical threshold line(s) carry a named `linetype` aesthetic so they appear in a legend; horizontal FDR line stays unlabelled. Title names specific effect/comparison + timepoint(s) + platform ([[rule_plot_titles_and_axes]]).

Threshold parameters only when x is percent change — create them and draw them. x = logFC → drop threshold lines/parameters, use default logFC range.

`theme_bw()` below = EDA stage; final figure → swap per [[style_theme_classic_default]].

```r
# Create a threshold for plotting given a percentage change (20%)
thresh <- 20
logfc_thresh_up <- log2(1+(thresh/100))
logfc_thresh_down <- log2((100-thresh)/100)


# volcano parameters (remove the "<contrast>" prefix)
res_volcano <- res
colnames(res_volcano) <- gsub(pattern = "<contrast>_", replacement = "", x = colnames(res_volcano))
res_volcano$sig <- "Not Sig"
res_volcano$sig[res_volcano$adj.P.Val<0.05 & res_volcano$logFC<0 ] <- "Sig Negative"
res_volcano$sig[res_volcano$adj.P.Val<0.05 & res_volcano$logFC>0 ] <- "Sig Positive"

ggplot(res_volcano, aes(x=<signal_var>, y=-log10(adj.P.Val)))+geom_point(alpha=0.3,aes(color=sig))+
   geom_hline(aes(yintercept = -log10(0.05), linetype = "FDR 0.05"))+
  geom_vline(aes(xintercept = -thresh, linetype = "20% change threshold"))+
  geom_vline(aes(xintercept = thresh, linetype = "20% change threshold"))+
  geom_label_repel(aes(label=<feature_label_col>),data=res_volcano[res_volcano$adj.P.Val<0.05,],size=3)+
  theme_bw()+
  scale_color_manual(values=c("grey77","blue","red"))+
  scale_linetype_manual(name = "Threshold", values = c("20% change threshold" = 2, "FDR 0.05" = 3))+
  labs(title = "<Effect/comparison description> (<timepoint(s)/context>): <Platform> Metabolites",
       x = "Percent Change (%)",
       y = expression(-log[10]~"(adj. P value)"))
```
<!-- improve: your preferred threshold value / label column name -->
