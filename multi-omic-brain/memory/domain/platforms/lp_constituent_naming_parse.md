---
name: lp_constituent_naming_parse
description: Parse Nightingale lipoprotein rownames <particle>_<constituent> — canonical user regex (gsub) + strsplit non-regex equivalent; absolute vs relative (_pct) token positions
metadata:
  type: general-fact
---

Parsing Nightingale lipoprotein (LP) rownames `<particle>_<constituent>` into particle / constituent / class columns. Acronym meanings (14 particles, constituent codes P/L/PL/CE/C/FC/TG) in [[nightingale_lp_definitions]].

CANONICAL parse = user's regex, use verbatim (user-provided regex OK per [[user_coding_style]]):
ABSOLUTE (`<particle>_<constituent>`): particle = `gsub("_[^_]+$", "", rn)`; constituent = `gsub("^.*_", "", rn)`.
RELATIVE (`<particle>_<constituent>_pct`, percent of total lipids): drop trailing `_pct` first — particle = `gsub("_[^_]+_pct$", "", rn)`; constituent = `gsub("^.*_", "", gsub("_pct$", "", rn))`.
Non-target rows (aggregate `VLDL_C`, `_size`, the `_pct_C` percent-of-cholesterol and `_by_CE` ratio families, non-LP mets) fall out at the level-factor filter (particle in the 14 levels, constituent in levels; [[style_factor_levels_order_and_whitelist]]) — same mechanism for both tables, no pre-subset needed.

Non-regex equivalent (strsplit, if authoring the parse fresh rather than reusing user code): `parts <- strsplit(rn, "_", fixed = TRUE)`; ABSOLUTE constituent = last token `x[length(x)]`, particle = `paste(x[-length(x)], collapse = "_")`; RELATIVE constituent = second-to-last `x[length(x)-1]`, particle = `paste(x[1:(length(x)-2)], collapse = "_")` (for loop over parts).

Relative constituent levels exclude P and L: only `PL, CE, C, FC, TG`.
Class grouping for column_split: VLDL (6) / IDL (1) / LDL (3) / HDL (4).
Parsing adds columns to the `res`/topTable copy (rownames from the fit) — never touches the SCE.
Previously reproduced for per-arm average treatment effects (Absolute + Relative LPP tables); the size-trend section there used the `strsplit` variant via `sapply` rather than a for loop.
<!-- improve: note any other study where this LP parse gets reused -->
