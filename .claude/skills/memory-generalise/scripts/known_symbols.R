# memory-generalise step 1b. Run from project root: Rscript <scratch>/known_symbols.R <scratch>/pattern_hits.json
# Marks each identifier candidate known = TRUE when it is an exported object or a formal argument of an exported function
# in a package the memory references (pkg::, or an installed package named anywhere in memory text) or base R. Known = API name, not rot (category 1).
# Package names themselves (referenced via pkg::, library(pkg), or installed) are always known: public packages are portable.
# Unknown = candidate only: the discovery audit + user decide (API of packages not installed here is still not rot).
a <- commandArgs(trailingOnly = TRUE)
stopifnot(length(a) == 1)
hits <- jsonlite::fromJSON(a[1], simplifyVector = FALSE)
installed <- rownames(installed.packages())
named_pkgs <- intersect(unlist(hits$words), installed)  # packages named anywhere in memory text
pkgs <- unique(c("base", "stats", "utils", "methods", "graphics", "grDevices", unlist(hits$packages), named_pkgs))
known <- character(0)
missing_pkgs <- character(0)
for (pkg in pkgs) {
  if (!requireNamespace(pkg, quietly = TRUE)) {
    missing_pkgs <- c(missing_pkgs, pkg)
    next
  }
  exports <- getNamespaceExports(pkg)
  known <- c(known, exports)
  ns <- asNamespace(pkg)
  for (obj_name in exports) {
    obj <- tryCatch(get(obj_name, envir = ns), error = function(e) NULL)
    if (is.function(obj)) known <- c(known, names(formals(obj)))
  }
}
known <- unique(c(known, pkgs, unlist(hits$library_pkgs)))
n_known <- 0
for (i in seq_along(hits$identifiers)) {
  is_known <- hits$identifiers[[i]]$token %in% known
  hits$identifiers[[i]]$known <- is_known
  n_known <- n_known + is_known
}
hits$packages_not_installed <- as.list(missing_pkgs)
hits$words <- NULL
writeLines(jsonlite::toJSON(hits, auto_unbox = TRUE, pretty = TRUE, null = "null"), a[1])
cat("identifiers:", length(hits$identifiers), "| package-known:", n_known,
    "| unknown (candidates):", length(hits$identifiers) - n_known, "\n")
cat("packages not installed:", paste(missing_pkgs, collapse = ", "), "\n")
