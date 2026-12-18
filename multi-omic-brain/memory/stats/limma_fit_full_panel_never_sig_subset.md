---
name: limma_fit_full_panel_never_sig_subset
description: limma fits full feature panel; filter on detectability, never significance — sig subset distorts eBayes priors, arrayWeights, duplicateCorrelation; ward.D2 heatmaps then reshuffle
metadata:
  type: stat-fact
  kind: pitfall
---

Fit on full panel (post detectability/QC filter). Restrict to significant / prior-signature features post hoc on results table, then BH on restricted set if that is the family. Never subset assay to sig features before `lmFit`.

Sig-subset fit breaks: `eBayes` pools `s2.prior`, `df.prior`, `trend = TRUE` curve across features → estimated from small high-signal set over truncated abundance range. `arrayWeights` + `duplicateCorrelation` estimated on that subset → logFC shifts. `hclust(dist(mat), "ward.D2")` greedy → sub-noise logFC shifts flip near-tied merges, `cutree()` relabels clusters — small model change, visibly different dendrogram.

Related: weights/correlation hoisted out of per-test loops (estimate once on base design) — moving them shifts logFC + clustering again; absorb both changes in one refit.

**Why:** limma's moderation assumes priors from representative feature set; selecting on outcome biases variance shrinkage. Basis rule (weights/correlation/SVs on non-derived basis, final model on full assay) in [[sva_limma_workflow]]; EB model → [[limma_framework]].
<!-- improve: add your own language or context here -->
**How to apply:** Any feature restriction before fit → only detectability/QC. Heatmap/cluster changed after modelling tweak → check weights/priors basis before suspecting data. Refits affecting weights → batch into one regeneration.
<!-- improve: your shorthand or trigger condition -->
