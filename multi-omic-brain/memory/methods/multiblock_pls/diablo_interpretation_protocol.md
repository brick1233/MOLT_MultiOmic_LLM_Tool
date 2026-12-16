---
name: diablo_interpretation_protocol
description: Post-fit DIABLO interpretation decisions — read-only on fitted block.splsda, descriptive biology (no ORA/GSEA), modules on raw r not circos similarity, confidence-read thresholds, sparse-vs-baseline optimism, A–U graded links with D/U kept; runbook in multi-omic-brain/protocols/
metadata:
  type: stat-fact
---

Runbook home: `multi-omic-brain/protocols/diablo_interpretation_protocol.md` (status, runbook, Steps 0–8, language rules, pitfalls incl. blocked web sources + stopped-agent rule). Pipeline `multi-omic-brain/protocols/diablo_interpretation_template.Rmd` — copy per run, edit params + `Project Config!` only. Template setup + agent lessons → [[diablo_interpretation_implementation]]; plot calls → [[diablo_result_interpretation]].
- Reads fitted `block.splsda`; never re-fits/re-tunes. Biology descriptive, no ORA/GSEA: DIABLO gives no per-feature p, keepX panels too small.
- circosPlot similarity = products of cor(feature, block comps) → groups features by component, not biology (one real run: similarity communities = exactly comp1 vs comp2). Modules on raw |r| ≥ 0.4 within + across blocks, `cluster_edge_betweenness`, unlinked features kept as own modules.
- Sparse BER ≪ non-sparse `block.plsda` baseline → signal in few features + selection optimism (keepX tuned on same folds `perf` reuses).
- Confidence reads (protocol conventions, not published thresholds): WeightedVote BER at headline comp (comp1) vs chance 1−1/K, bands × K/2: < 0.15 strong, < 0.30 moderate, < 0.40 weak, else ≈ chance. Silhouette comp1–2 per block + consensus > 0.25 = visible groups, compared with unsupervised PCA per block. Block-component r > 0.6 = shared axis. Selection stability ≥ 0.8 stable, < 0.5 fragile (marked, kept). Label-derived share of squared loadings > 0.5 → block restates label, rerun without. Duplicates/derived features listed.
- Biology: functional groups + A/B/C/D/U grades with sources; grade = documented biology, not r. D/U = experiment's findings, own report section, never dropped.

**Source:** `multi-omic-brain/protocols/diablo_interpretation_protocol.md` v1.3 + `multi-omic-brain/protocols/diablo_interpretation_template.Rmd` (tested 2026-12-13 on a real 2-class run + mixOmics `breast.TCGA` 3-class); Singh2019-wx (circos 0.7 / network 0.4 cutoffs); first worked example = internal DIABLO project interpretation run
