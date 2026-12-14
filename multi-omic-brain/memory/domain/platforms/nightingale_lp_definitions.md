---
name: nightingale_lp_definitions
description: Nightingale lipoprotein-particle (LPP) acronym dictionary — 14 size-ordered particles across VLDL/IDL/LDL/HDL + constituent codes P/L/PL/CE/C/FC/TG/FA; canonical source ukbnmr::nmr_info; XXL_VLDL is a chylomicron/VLDL mix, not a clean VLDL rung; FA = derived fatty-acid-chain conc. per particle (CE+2PL+3TG), confirmed via nmr_info
metadata:
  type: general-fact
---

Nightingale lipoprotein-particle (LPP) naming. Rows are `<particle>_<constituent>`.

Particles — 14, size-ordered, grouped by density class:
- VLDL (very-low-density): `XXL_VLDL, XL_VLDL, L_VLDL, M_VLDL, S_VLDL, XS_VLDL`
- IDL (intermediate-density): `IDL`
- LDL (low-density): `L_LDL, M_LDL, S_LDL`
- HDL (high-density): `S_HDL, M_HDL, L_HDL, XL_HDL`
Size prefixes: `XXL/XL/L/M/S/XS` = extra-extra-large → extra-small.

Constituent codes:
- `P`  = particle concentration
- `L`  = total lipids
- `PL` = phospholipids
- `CE` = cholesteryl esters
- `C`  = total cholesterol
- `FC` = free cholesterol
- `TG` = triglycerides
- `FA` = fatty acid chain concentration in that particle — DERIVED (`ukbnmr::nmr_info$Type == "Estimate"`, not independently measured): `<particle>_FA = <particle>_CE + 2*<particle>_PL + 3*<particle>_TG` (1 acyl chain/CE, 2/PL, 3/TG molecule). Present for all 14 particles, no `_pct` variant. New addition to the `ukbnmr` panel — confirmed via `nmr_info$Full.Formula`/`Simplified.Formula`, Sept 2026.

`L` overloaded: size prefix in a particle name (`L_VLDL` = large VLDL) AND constituent code (`L` = total lipids) — position disambiguates. PL/CE/C/FC/TG also appear as RELATIVE amount (percentage of total lipids in that particle), distinct from absolute concentration; abbreviation alone doesn't distinguish them — full biomarker name / unit does.

Aggregate `Total_*` rows exist for an absolute family (`Total_C`, `Total_TG`, `Total_PL`, `Total_FC`, `Total_CE`, `Total_L`, `Total_P`, `Total_FA`) and for TWO percentage families with DIFFERENT denominators: `Total_<X>_pct` = share of total lipids, `Total_FC_pct_C` and `Total_CE_pct_C` = shares of total CHOLESTEROL. Suffix is the only distinguisher, and `FC`/`CE` appear in both — the two percentage families not interchangeable, cannot be pooled into one composition view.

TWO class bases in use, easy to swap by mistake. Constituent-heatmap grid keeps all 6 VLDL rungs plus IDL (`column_split` = VLDL 6 / IDL 1 / LDL 3 / HDL 4). SIZE-TREND basis narrower ([[lpp_sizetrend_scaled_basis_rationale]]): VLDL runs `XS_VLDL, S_VLDL, M_VLDL, L_VLDL, XL_VLDL` only — `XXL_VLDL` excluded for chylomicron reason below — and IDL dropped entirely, being a single particle with no size gradient to correlate against. State which basis a figure uses.

`XXL_VLDL` not a clean rung on the VLDL ladder. Nightingale's own definition: "chylomicrons and extremely large VLDL particles," diameter ≥75nm, no defined upper bound. Chylomicrons are intestinal (apoB48, exogenous/dietary lipid) vs VLDL's hepatic origin (apoB100, endogenous lipid) — distinct particle class, not just a size step. Chylomicrons clear within hours under fasting, so `XXL_VLDL` far more fasting/diet-sensitive than `XL/L/M/S/XS_VLDL`. Treat separately from rest of VLDL ladder — don't pool into one continuous hepatic-particle gradient.

**Why:** canonical UK Biobank Nightingale definitions — look up in `ukbnmr` package (`ukbnmr::nmr_info`), authoritative biomarker reference, rather than hand-maintaining a list or inferring from rownames. `XXL_VLDL` caveat is Nightingale's own platform definition (biomarker documentation), not an inference.
**How to apply:** decoding any Nightingale LP rowname / building a particle×constituent view → use this dictionary; confirm class / derived-flag / unit against `ukbnmr::nmr_info` ([[ukb_nightingale_panel_diff]]). Rowname parse idiom in [[lp_constituent_naming_parse]]. Any VLDL-ladder trend analysis or LP-based signature → keep `XXL_VLDL` out of the "clean" VLDL gradient; flag `XXL_VLDL` hits as possibly fasting/diet-driven, same shape of caution as comorbidity (e.g. diabetes) confounding. Heatmap style → [[style_complexheatmap]].
<!-- improve: add fasting-protocol detail for this cohort once confirmed -->
