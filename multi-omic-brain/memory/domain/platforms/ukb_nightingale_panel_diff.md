---
name: ukb_nightingale_panel_diff
description: UK Biobank Nightingale panel reference — glycerol absent from UKB panel; Corrected_Ala = UKB spectrometer-drift-corrected alanine, a dataset reusing the name without a correction is plain alanine; ukbnmr::nmr_info is the source; nmr_info$Nightingale == FALSE = ukbnmr-computed rows; user-derived features absent from nmr_info
metadata:
  type: general-fact
  kind: platform_fact
---

UK Biobank Nightingale panel lacks glycerol (present in single-site internal datasets, absent in UKB; no glycerol in `ukbnmr::nmr_info$Biomarker`).

UKB carries `Corrected_Ala` (ukbnmr name; "Spectrometer-corrected alanine"): alanine was the most variable metabolite across UKB's 6 spectrometers, so UKB applied inter-spectrometer drift correction. `nmr_info` lists `Ala` and `Corrected_Ala` as separate biomarkers. Single-spectrometer data needs no drift correction; if a dataset names alanine `Corrected_Ala` only to match UKB, treat it as plain alanine — check whether a correction was actually applied.

`ukbnmr` R package is the reference for UKB Nightingale panel composition + naming (`ukbnmr::nmr_info`). See [[nightingale_lp_definitions]].

`ukbnmr::nmr_info$Nightingale == FALSE` marks biomarkers ukbnmr computes itself (extended ratios `*_pct_C`, `*_FC_by_CE`, class/total `*_pct`, `Omega_*_pct_PUFA`; `*_FA` estimates) — not platform measurements. Collinearity-sensitive analyses (TRADE, feature-independence assumptions; [[reference_tradetools_bivariate]]) → drop them, filter at runtime from `nmr_info` (no hardcoded list). User-derived features (custom ratios, signature scores) and analytes outside the UKB panel are absent from `nmr_info` → an `nmr_info`-based filter keeps them unless excluded explicitly. Derived-feature judgement before integration → [[pre_integration_data_readiness]].

**Why:** UKB is the largest Nightingale reference dataset; consistent naming avoids merge/join mismatches when comparing or borrowing UKB-derived reference values. UKB's `Corrected_Ala` reflects a spectrometer-drift correction applied on their side; other data may adopt the name for easier integration with UKB without any correction having been applied to the values.
<!-- improve: add your own reason or context here -->
**How to apply:** comparing any non-UKB Nightingale data to UKB — expect glycerol missing from the UKB side; a `Corrected_Ala` column in single-spectrometer data == alanine unless a correction was actually applied.
<!-- improve: your shorthand or trigger condition -->
