---
name: style_assign_named_result_objects
description: Persist a results list as separately-loadable objects — assign() each element to res_<name>, save(list=obj_names), consume downstream via get(paste0("res_",coef))
metadata:
  type: user-style
---

To persist a per-key results list so `load()` restores each element as its own object (not one nested list): `obj_names <- paste0("res_", names(results_list))`, `for`-loop `assign(obj_names[i], results_list[[i]])`, then `save(list = obj_names, file = ...)`. Downstream scripts pull each back via `get(paste0("res_", coef))`.

**How to apply:** Saving a named list of per-contrast/per-group results → assign to individually-named `res_<name>` objects + `save(list=)`; read back with `get(paste0("res_", ...))`. Format split: ONE object → `saveRDS()`/`readRDS()`, so it can be reloaded under a different name later. MULTIPLE result sets of the same structure → one `.RData` via `save(list=)`, which restores them under their saved names as a bulk set. File naming → [[style_output_conventions]].
<!-- improve: when you'd rather keep it a single list instead -->
