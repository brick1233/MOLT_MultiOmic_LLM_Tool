---
name: style_named_args_always
description: Function arguments spelled out by name even where positional would do — pattern =, x =, path =, file =, levels =, filename =, plot =
metadata:
  type: user-style
---

Arguments are keyed by name even when positional passing is unambiguous: `gsub(pattern = , replacement = , x = )`, `dir.create(path = )`, `readRDS(file = )`, `write_rds(x, file = )`, `ggsave(filename = , plot = )`, `factor(x, levels = )`, `png(filename = )`.

**Why:** the call says what each value IS without the reader knowing that function's signature — which matters most for the string functions where argument order is easy to invert (`gsub` pattern/replacement/x) and for IO calls where a misplaced positional argument silently writes to the wrong place.
<!-- improve: add your own reasoning here -->
**How to apply:** writing any call with more than one argument → name them, matching this spelling. Do not "tidy" existing named arguments down to positional.
<!-- improve: your shorthand or trigger condition -->
