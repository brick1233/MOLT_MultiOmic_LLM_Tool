---
name: stat_log_backtransform_and_mean
description: Absolute change needs back-transform before differencing (log diff = log FC again); average change as geometric mean (mean of log FC) — outlier-resistant default
metadata:
  type: stat-fact
  kind: convention
---

Log-scale assay → difference of logs = log fold change, never absolute change. Absolute change = back-transform first (`2^logcounts` for log2, no pseudocount → no −1), then subtract native-unit baseline. 2^(log FC) = ratio, not change.

Averaging across samples: mean of log FC = geometric-mean FC; mean of absolute change = arithmetic-mean Δ. Default = geometric mean — protects against outliers; large single-sample ratios pull arithmetic mean, log scale compresses them. Arithmetic Δ only when native-unit magnitude is the question.

Units from `rowData` unit column, never recalled. Legend states estimand: "log2FC" vs "Change in <unit>". Write "Change in", not Δ — Δ renders as ".." in `png()`.

**Why:** Subtracting logs just rebuilds the log-FC assay; mislabelled legends ("Δ units" over log2FC) misreport scale. Geometric mean down-weights extreme responders in skewed ratio data.
<!-- improve: add your own language or context here -->
**How to apply:** Need absolute Δ → back-transform, then difference. Summarising change across pts → mean of log FC by default; name which mean in legend/text. Pseudocount used upstream → back-transform must subtract it. Per-patient log-change assay build → [[convention_zero_scale_longitudinal]].
<!-- improve: your shorthand or trigger condition -->
