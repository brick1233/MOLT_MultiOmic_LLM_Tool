---
name: style_clean_reload_roundtrip
description: Save→wipe→reload ritual — after writing an RDS/RData, rm(list=setdiff(ls(),"res_path")) then re-read the just-saved file (#clean!), so downstream runs off the persisted object
metadata:
  type: user-style
---

Between major stages: after `write_rds`/`save`, run `rm(list = setdiff(ls(), "res_path"))` (tagged `#clean!` / `# clean and reload`), then re-read the just-written file. The save→wipe→reload round-trip guarantees the next stage runs off the on-disk artifact, not lingering in-memory state.

The wipe also OPENS a section, not only closes one — it appears as the first statement of an analysis chunk under banners like `# tidy up` / `# tidy Up!` / `# Clean the env` / `# first clean!`. In that role the keep-list grows well past `res_path` to the whole set of tidy result frames and plot-dir locals still needed downstream, and the list is copy-forwarded between sibling sections (occasionally leaving a duplicated entry).

**How to apply:** Multi-stage script for this user → after each object is saved, wipe and reload before the next stage; keep the `#clean!` banner. Opening a new analysis section → wipe to `res_path` PLUS the named objects that section consumes, rather than reducing to `res_path` alone and re-loading everything.
<!-- improve: your shorthand for this ritual -->
