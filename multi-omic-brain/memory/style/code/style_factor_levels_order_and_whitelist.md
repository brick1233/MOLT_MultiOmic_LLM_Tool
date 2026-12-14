---
name: style_factor_levels_order_and_whitelist
description: Display order comes from a hand-authored level vector → factor(levels=) → order(); the same factor doubles as a membership whitelist, non-members becoming NA and dropped by !is.na()
metadata:
  type: user-style
---

Display order is imposed deliberately, never left to alphabetical or to data order: a hand-authored level vector → `factor(x, levels = )` → `order()` on the factor plus a secondary key. The same `factor(levels = )` call doubles as a membership WHITELIST — anything outside the enumerated levels becomes `NA` and is removed by a following `!is.na()` filter, instead of a separate `%in%` test.

**Why:** the level vector is the single place both the ordering and the inclusion rule are stated, so a figure's row order and its row membership cannot disagree. Because a value outside the vocabulary silently becomes `NA`, the `!is.na()` line is doing real filtering work and must not be "simplified" away.
<!-- improve: add your own reasoning here -->
**How to apply:** ordering any discrete axis or heatmap dimension → hand-author the level vector, `factor(levels=)`, then `order()`. When the same factor is being relied on to drop non-members, comment that the `!is.na()` is the membership filter, not just NA hygiene.
<!-- improve: your shorthand or trigger condition -->
