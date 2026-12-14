---
name: sce_rowdata_signature_row_template
description: Canonical rowData field set required when adding any derived/signature row to an SCE (not a raw platform metabolite); platform always in a signature rowname
metadata:
  type: rule
---

New SCE rowData row for a derived/signature feature (not a raw platform metabolite) MUST fill: rowname (feature ID) + `Metabolite.Description`, `Met_ID`, `Type`, `Unit`, `Shorthand.name.in.CSV.file`, `UKB`, `Nightingale`, `Full.Formula`.

Canonical worked example (`Disease_signature_Nightingale`):
```
rownames(night_rd) <- "Disease_signature_Nightingale"
night_rd$Metabolite.Description <- "Nightingale_Signature"
night_rd$Met_ID <- "Nightingale_Disease_Signature"
night_rd$Type <- "Signature"
night_rd$Unit <- "Calculated_Signature"
night_rd$Shorthand.name.in.CSV.file <- "Disease_signature_Nightingale"
night_rd$UKB <- TRUE
night_rd$Nightingale <- FALSE
night_rd$Full.Formula <- "Risk score predicted by a model made by <author> in <source project>"
```

Platform goes in the rowname of a signature row, always — both platforms produce a disease risk score, so a bare `Disease_signature` is ambiguous and collides on `rbind`. Metabolon-derived score = `Disease_Signature_Metabolon`, Nightingale-predicted = `Disease_signature_Nightingale`. Scores not interchangeable → [[stat_cross_platform_scores_not_interchangeable]].

**Why:** `UKB`/`Nightingale`/`Full.Formula` aren't redundant flags — `UKB` = can the met be found/derived in UKB (native ukbnmr panel OR a personal derivation; [[ukb_nightingale_panel_diff]]); `Nightingale` = native to the NMR assay itself (FALSE for any derived/composite row, since it isn't a measured analyte); `Full.Formula` = how the feature was actually calculated (model/derivation provenance, or misc note). A signature row like `Disease_signature_Nightingale` is `UKB=TRUE` (kept by a downstream `rowData(sce)$UKB` modeling-set filter) but `Nightingale=FALSE` (not a native analyte).
<!-- improve: add more worked examples as other signature rows get added (e.g. Metabolon-derived rows) -->

**How to apply:** Before any `rowData(sce)` addition for a derived/composite feature (signature score, ratio, index), fill all 8 fields above. If a field's correct value isn't obvious from context, ask the user rather than infer/default it — unless the user has already supplied that value directly, in which case use it as given, no re-derivation. Derived rows later excluded from variance-basis estimation → [[sva_limma_workflow]].
<!-- improve: your own trigger phrasing -->
