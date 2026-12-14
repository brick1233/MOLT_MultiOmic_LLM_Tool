---
name: ukb_nightingale_panel_diff
description: UK Biobank Nightingale panel reference — glycerol absent from UKB panel; corrected_alanine is UKB inter-spectrometer naming, not an applied correction; ukbnmr is the source; nmr_info$Nightingale == FALSE = ukbnmr-computed rows
metadata:
  type: general-fact
---

UK Biobank Nightingale panel lacks glycerol (present in single-site internal datasets, absent in UKB).

UKB uses variable name `corrected_alanine`: alanine was the most variable metabolite across UKB's 6 spectrometers, so they applied inter-spectrometer drift correction. Single-spectrometer data needs no such correction — the `corrected_alanine` name is adopted to align with UKB convention, NOT because a correction was applied to the values. Treat `corrected_alanine` as the same metabolite as alanine.

`ukbnmr` R package is the reference for UKB Nightingale panel composition + naming (`ukbnmr::nmr_info`). See [[nightingale_lp_definitions]].

`ukbnmr::nmr_info$Nightingale == FALSE` marks biomarkers ukbnmr computes itself (extended ratios `*_pct_C`, `*_FC_by_CE`, class/total `*_pct`, `Omega_*_pct_PUFA`; `*_FA` estimates) — not platform measurements. Collinearity-sensitive analyses (TRADE, feature-independence assumptions; [[reference_tradetools_bivariate]]) → drop them, filter at runtime from `nmr_info` (no hardcoded list). Project-derived ratios + glycerol absent from `nmr_info` entirely → filter keeps them unless excluded explicitly. Derived-feature judgement before integration → [[pre_integration_data_readiness]].

**Why:** UKB is the largest Nightingale reference dataset; consistent naming avoids merge/join mismatches when comparing or borrowing UKB-derived reference values. The UKB NMR carries `corrected_alanine` because a spectrometer-drift correction was applied on their side; single-spectrometer data has no such correction, but adopting the column name eases integration with UKB.
<!-- improve: add your own reason or context here -->
**How to apply:** comparing any internal Nightingale data to UKB — expect glycerol missing from UKB side; treat `corrected_alanine` == alanine, no methodological difference in the values.
<!-- improve: your shorthand or trigger condition -->
