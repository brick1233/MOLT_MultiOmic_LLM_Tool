---
name: style_figure_export_conventions
description: Figures saved off the graphics state under a "# ggsave" banner with explicit width/height/dpi — 600 dpi hand-tuned, 300 dpi loop sweeps, units = "in" + res for device heatmaps
metadata:
  type: user-style
---

Plots printed as unnamed expression then saved off graphics state via `plot = get_last_plot()`, under a `# ggsave` banner, rather than assigned to a named object first. Every export states width/height/dpi explicitly; numbers held constant within a plot family: loop-generated sweeps `dpi = 300`, hand-tuned single figures `dpi = 600`, device-drawn heatmaps `units = "in", res = 300`, oversized faceted grids wrapped in `pdf()` instead of `ggsave`.

**Why:** explicit dimensions make artifact reproducible, not dependent on current device; constant size within a family makes sibling figures comparable side by side. Banner marks save as deliberate step, not side effect of rendering.
<!-- improve: add your own reasoning here -->
**How to apply:** saving a figure → `# ggsave` banner, `plot = get_last_plot()`, explicit width/height/dpi matching that family's existing numbers rather than picking new ones. Output dir/filename → [[style_output_conventions]]. Getter spelling, other formatting habits → [[user_coding_style]].
<!-- improve: your shorthand or trigger condition -->
