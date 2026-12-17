---
name: style_inline_result_pinning
description: Pin a just-computed diagnostic scalar (correlation, consensus value) as a trailing inline # <number> comment on the line that printed it — in-code sanity record
metadata:
  type: user-style
---

When an interactive `cor()`/consensus/summary scalar is printed, freeze the observed value as a trailing `# <number>` comment on the same line — e.g. `cor$consensus.correlation # 0.47`, `cor(res$logFC, res2$logFC) # -0.86`. Keeps the expected number next to its call as a sanity record for re-runs. This rule is for the LLM to audit itself when writing code — less for the user, more for the LLM to provide diagnostics.

Not restricted to scalars. `decideTests`/`summary` COUNTS and a first-person verdict get pinned the same way, including null results and open questions — e.g. `summary(results) # no interaction!`, or a count plus a doubt like `# yep! there are interactions 39 up (is this just the effect of <covariate>?)`. A deferred decision can also be parked inline as a parenthetical question rather than a TODO.

Limit: one short trailing pin per genuinely important check, never a multi-line results paragraph → [[style_comment_voice]].

**How to apply:** Writing a diagnostic scalar print for this user → after they report the value, pin it inline as `# <value>` on that line. Same for a `summary`/`decideTests` verdict: pin the counts and the read. A pinned value is only as current as the last run — if the code feeding it changes, flag the pin as stale rather than leaving it to be quoted.
<!-- improve: your rule for when a value is worth pinning -->
