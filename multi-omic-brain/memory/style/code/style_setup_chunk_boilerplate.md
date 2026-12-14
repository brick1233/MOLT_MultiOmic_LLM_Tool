---
name: style_setup_chunk_boilerplate
description: Canonical script preamble — exact bookdown YAML header + setup chunk (grouped libraries, setwd/getwd, rm/gc, set.seed(404), res_path + dir.create) every numbered script opens with; seed 404 threaded through stochastic calls
metadata:
  type: user-style
---

Every numbered `analysis/` script opens with this exact header + setup chunk. Reuse verbatim, swapping only title/subtitle/author, the `wd` root, and `res_<NN>` (layout → `CLAUDE.local.md`). Library set varies per script (grouped-load style + order is the constant): each GROUP carries a purpose comment (`# basic data handling`, `# for pretty plots/tables`, `# modeling`), and any library beyond the standard set gets its own one-line `# for <the function it supplies>` note (e.g. `# for melt` above `reshape2`, `# for colorRamp2` above `circlize`). `wd` = placeholder, no user path in memory. Unclear → ask user for preamble.

    ---
    title: "<Script Title>"
    subtitle: "<Subtitle>"
    author:
    - name: <comment_author>
      affiliation: 
      email:
    date: "`r format(Sys.time(), '%d %B %Y %H:%M:%S %Z')`"
    output:
      bookdown::html_document2:
        df_print: paged
        fig_caption: yes
        theme: cerulean
        toc: yes
        toc_float: true
        toc_depth: 3
    vignette: |
      %\VignetteIndexEntry{}
      %\VignetteEncoding{UTF-8}
      %\VignetteEngine{knitr::rmarkdown}
    editor_options: 
      chunk_output_type: console
    ---


    ```{r setup, include=FALSE}
    knitr::opts_chunk$set(echo = TRUE)

    # basic data handling
    library(tidyverse)
    library(SingleCellExperiment) 

    # for pretty plots/tables
    library(kableExtra)
    library(ggrepel)


    # modeling
    library(limma)


    #set wd
    wd <- "<project root path>"
    setwd(wd)
    getwd()

    #clean!
    rm(list=ls())
    gc()

    set.seed(404)

    #path to store results
    res_path <- "<version root>/results/res_<NN>/"
    dir.create(path = res_path)

    ```

Header fixed points: date always dynamic via `Sys.time()`, never hardcoded; output always `bookdown::html_document2`, never plain `html_document`; `chunk_output_type: console`; `toc_depth: 3`.

Seed: default `set.seed(404)` (preference, not derived — "I like it"), after `rm(list=ls())`/`gc()`. Any script needing reproducibility (sampling, CV folds, stochastic fits) uses 404 unless user says otherwise. One `set.seed(404)` fixes the whole subsequent RNG stream, incl. draws inside loops — many draws is NOT a reason to change seed; change only to get a deliberately DIFFERENT reproducible stream. In practice 404 is THREADED through: passed as local `seed =` arg of any call taking one (e.g. `geom_text_repel(seed = 404)`), and `set.seed(404)` re-called immediately before a stochastic step mid-script, on top of the setup call. Belt-and-braces — local `seed =` keeps that call reproducible regardless of prior RNG use, which matters when chunks are re-run out of order interactively.

Rest of document skeleton → [[style_rmd_report_structure]]; chunk headers → [[style_rmd_bare_chunks]].
<!-- improve: anything you'd change in the standard preamble; any context where you'd want a different seed -->
