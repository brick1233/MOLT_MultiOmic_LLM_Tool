---
name: style_na_neutralized_never_imputed
description: NAs are neutralized at the point of use (complete.obs, na.rm, which(), na_col) and rendered as explicit absence — never silently filled; any imputation carries a written, flagged justification (method choice → methods imputation atoms)
metadata:
  type: user-style
---

Missing values are not filled in by default. They are neutralized where they are consumed — `use = "complete.obs"` on correlations, `na.rm = TRUE` on summaries, `[which(<test>), ]` for subscripts that must not carry `NA` rows — and rendered as explicit absence in figures (`na_col = "grey90"`) rather than as zero. Across the user's ~9,000-line script corpus there is exactly ONE imputation, and it carries an inline comment naming the decision's source.

Imputation IS allowed when a method requires it or the analysis justifies it, with the reason stated — method choice/thresholds → [[missing_data_method_choice]], R steps → [[omics_missing_value_imputation_implementation]].

**Why:** an imputed value is indistinguishable from a measured one downstream, so filling silently converts "not observed" into evidence. Neutralizing at the point of use keeps the missingness visible at every step and keeps each statistic honest about the n it was computed on. Rendering NA as a distinct colour rather than zero prevents a gap reading as a null effect.
<!-- improve: add your own reasoning here -->
**How to apply:** hitting NAs → neutralize at use, never fill silently. Any imputation needs an explicit reason in a comment and should be flagged when proposed, not slipped in; impute into a new named assay, never overwrite ([[user_coding_style]]). In a figure, give NA its own colour and say so in the legend/caption — do not let it collapse into the zero point of a diverging scale.
<!-- improve: your shorthand or trigger condition -->
