---
name: style_rmd_report_structure
description: Rmd document skeleton (Study info → QC → analysis → export → summary → References + Session info, unnumbered), per-section note of what/why/what output shows, inline `r` values not hardcoded numbers, cited packages; tables shown via kableExtra, saved as R object or delimited file, never DT
metadata:
  type: user-style
---

Section skeleton for a numbered `.Rmd` pipeline:

```
# Study information
## Required R libraries
## Color palettes

# Data pre-processing and QC
## Loading data
## [Specific QC steps]

# [Main analysis section]
## [Sub-steps]

# Export results

# Report summary

# References {.unnumbered}

# Session info {.unnumbered}
```

- No code-only report: each section gets a few short human-style `- ` bullets capturing the important scope (what was done, parameters chosen, what the output shows) — never long prose ([[style_rmd_bare_chunks]] wins over analyzr "prose before/after every chunk"). Markup: `*italics*` method names/parameters, `**bold**` key values, backticks for objects/functions.
- Computed values referenced inline, never hardcoded: `` `r round(median(x$samples$lib.size)/1E6, 2)` ``, `` **`r min.count.filter`** ``.
- `# References {.unnumbered}`: author, year, title, journal, DOI for published methods; at minimum cite the R packages behind core analytical methods.
- `# Session info {.unnumbered}`: `sessionInfo()`.
- Tables in the knit → `kableExtra` (`kable() %>% kable_styling()`). Never `DT::datatable` (user dislikes it).
- Tables kept for later use → saved as R object (`.RDS`) or delimited file (`.csv`/`.tsv`), `<NN>_` prefix ([[style_output_conventions]]); the knit display is not the stored copy.

Overrides (user atoms win over analyzr source): chunk options → [[style_rmd_bare_chunks]]; YAML header + setup/library chunk → [[style_setup_chunk_boilerplate]]; analyzr "use `.Rmd` only for external deliverables, else `.R`" → tool pipelines are `.Rmd` (`CLAUDE.local.md`). Interpretation documents → [[feedback_interpretation_two_docs]].
<!-- improve: whether Report summary/References are wanted in every numbered script -->
