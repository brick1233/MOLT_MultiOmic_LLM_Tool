---
name: derived_feature_rowdata_provenance
description: Derived/signature rows added to a feature table (SCE rowData) must fill every field existing rows carry (ID, description, type, unit, reference-panel + platform-native flags, derivation formula) and carry the platform in the rowname; ask the user for non-obvious values
metadata:
  type: rule
  kind: data_practice
---

New feature-annotation (`rowData`) row for a derived/signature feature (not a raw platform measurement) MUST fill the rowname (feature ID) + every field the existing rows carry — typically ID (`<feature_id_col>`), description, type, unit, reference-panel flag, platform-native flag, derivation formula.

Platform goes in the rowname of a derived score, always (`<score>_<platform>`) — two platforms can each produce a same-named score (e.g. a disease risk score), so a bare name is ambiguous and collides on `rbind`. Same-named scores from two platforms are not interchangeable → [[stat_cross_platform_scores_not_interchangeable]].

**Why:** reference-panel / platform-native / derivation-formula fields aren't redundant flags — reference-panel flag = can the feature be found/derived in the reference panel (e.g. UKB: native ukbnmr panel OR a personal derivation; [[ukb_nightingale_panel_diff]]); platform-native flag = native to the assay itself (FALSE for any derived/composite row, since it isn't a measured analyte); derivation formula = how the feature was actually calculated (model/derivation provenance, or misc note). A signature score can therefore be reference-available = TRUE yet platform-native = FALSE. The reference-panel flag may drive a downstream modelling-set filter — a wrong value silently adds/drops the row; a derived row whose `<unit_col>` is not "%" stays in a `<unit_col> != "%"` variance basis unless excluded explicitly ([[sva_limma_workflow]]).
<!-- improve: add more worked examples as other derived rows get added -->

**How to apply:** Before any `rowData(sce)` addition for a derived/composite feature (signature score, ratio, index), fill all fields present on existing rows. If a field's correct value isn't obvious from context, ask the user rather than infer/default it — unless the user has already supplied that value directly, in which case use it as given, no re-derivation. Derived rows later excluded from variance-basis estimation → [[sva_limma_workflow]].
<!-- improve: your own trigger phrasing -->
