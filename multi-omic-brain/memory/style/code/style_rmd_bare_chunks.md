---
name: style_rmd_bare_chunks
description: Every Rmd chunk is bare and unlabelled with no chunk options; the only optioned chunk is the single setup chunk, and figure sizing lives on the export call
metadata:
  type: user-style
---

Code chunks are written bare — ```` ```{r} ```` — with no options and no labels. The one exception per script is `{r setup, include=FALSE}`. Figure size and resolution are never chunk options; they live on the export call (`ggsave(width =, height =, dpi =)`, `png(units = "in", res =)`).

Above each chunk: short `#`/`##`/`###` header on the line directly before the fence (`### Model` then the chunk). Notes = short `- ` bullets under the header (`- NOTE: ...`). No prose paragraphs between chunks, no header + paragraph + sentence stacks - user can't read text on text (2026-11-13).
Exception 2: slow chunk cached via `{r <label>, cache = TRUE}` keeps its label; label + code then frozen, editing either reruns it.

Overrides analyzr chunk-option defaults (`echo=FALSE` default, separate optioned library chunk, `global_options` chunk with `fig.width = 12`/`fig.height = 8`/`prompt`/`comment`). Never `eval=FALSE` on a results chunk — comment the code out instead ([[style_commented_code_in_place]]).

**Why:** knit output is a working record rather than a typeset document, so per-chunk display tuning earns nothing, while sizing on the export call keeps the on-disk artifact's dimensions defined next to the write that produces it — one place to look, and correct whether or not the document is knitted.
<!-- improve: add your own reasoning here -->
**How to apply:** adding a chunk → plain ```` ```{r} ````, no `echo`/`message`/`warning`/`fig.*`/label. Need a specific figure size → put it on `ggsave`/`png`/`pdf`, not the chunk header.
<!-- improve: your shorthand or trigger condition -->
