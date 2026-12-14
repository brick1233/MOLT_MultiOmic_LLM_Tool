---
name: style_named_vector_config_map
description: A run's item list and per-item destination live in one named character vector; loop unique() to create dirs then names() with vec[key] — items skipped by commenting their line
metadata:
  type: user-style
---

A loop's item list and each item's destination/label live in ONE named character vector (name = item, value = destination), declared above the loop. Loop `unique(vec)` once to create the destinations, then loop `names(vec)` and look the value up with `vec[key]`. Not parallel vectors, not a branch inside the loop. An item is dropped from a run by commenting out its single line in the vector.

**Why:** item and destination cannot drift out of sync the way parallel vectors do, the full run manifest is readable in one place, and commenting one line is a reversible, self-documenting way to narrow a run — the commented entries stay visible as the things deliberately skipped.
<!-- improve: add your own reasoning here -->
**How to apply:** writing a loop over contrasts/arms/groups that each write somewhere → one named vector, `unique()` pass for dirs, `names()` pass for work. To skip an item, comment its line rather than editing the loop body or filtering the vector.
<!-- improve: your shorthand or trigger condition -->
