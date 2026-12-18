---
name: pitfall_key_on_row_index_not_resolved_id
description: Never key merges on an identifier resolved through different routes; key on the original 1-based row index
metadata:
  type: rule
---

Key every checkpoint and merge on the original row index (`row_id`, 1-based, source order). A resolved/derived identifier (e.g. resolved DOI) can collide across rows when different source rows resolve to the same record, so it is not unique.

**Why:** A resolved/derived ID can silently merge or drop rows.
**How to apply:** Any pipeline resolving identifiers from messy source fields: assert row coverage by index ([[style_defensive_checks]]), keep the source ID column untouched beside the resolved one.
<!-- improve: an omics-specific example (e.g. feature ID remapping) if one bites -->
