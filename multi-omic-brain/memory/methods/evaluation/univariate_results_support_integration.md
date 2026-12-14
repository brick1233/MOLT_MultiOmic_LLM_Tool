---
name: univariate_results_support_integration
description: Store per-omic univariate results next to bundles in input_data/internal_data/; use them to support/cross-check multi-omic findings; record contents, model, threshold; circularity + scope caveats
metadata:
  type: rule
---

Per-omic univariate results (feature-level tests run before integration) go in `input_data/internal_data/` beside the bundles (stored-file convention → [[multiomic_bundle_construction]]). Multi-omic findings (selected features, loadings, factor weights, modules) cross-checked against them.

On intake record: file path, contents (full stats vs feature names only), model, contrast, significance threshold, samples tested. Names-only lists → no direction/effect-size comparison possible; ask user for model + threshold if not recorded. Check feature IDs match block feature names, per platform.

Preferred format (ask user when missing):
- Full table, all tested features (not only significant): `feature`, `platform`, estimate (logFC / beta), SE, t/statistic, `P.Value`, `adj.P.Val`, direction (up/down in case).
- Metadata sidecar: model formula, contrast + reference level, covariates, SVs (n, how estimated), samples + n per group, FDR method + threshold, software/version, source script path, date.
- Same feature ID scheme as bundles.
Full stats enable direction agreement vs loading/weight sign, rank/enrichment comparisons, overlap tested against background of all tested features.

Caveats:
- Agreement = consistency, not independent validation: same samples, same preprocessing.
- Circularity: upstream filters that protected univariately significant features (e.g. low-CV drop sparing them) [[pre_integration_data_readiness]] → their presence in a block partly by construction.
- Scope: results support only the contrast tested; case-vs-ctrl list supports disease relevance, not within-case phenotype/severity associations or a subset with different samples.
- Feature not univariately significant ≠ wrong; multivariate methods pick correlated/conditional signal.

**Why:** univariate results ground multi-omic features in per-feature evidence + let tool skip re-running feature-level tests already done upstream.
<!-- improve: add your own language or context here -->
**How to apply:** new project → `touch` intake asks for univariate results, stored in `input_data/internal_data/`. Interpreting integration output → overlap of selected/top-weighted features with univariate list, per platform; report overlap + non-overlap; state caveats above.
<!-- improve: your shorthand or trigger condition -->

**Source:** user convention for tool intake (`.claude/skills/touch/SKILL.md` step a2; date not recorded); applied in two internal projects (DIABLO, MOFA)
