# Coverage digest of topic memory for triage/atomize agents.
# Run from project root: Rscript <scratch>/build_coverage.R <profile.json> <scratch>/coverage.md
# Needs jsonlite. Profile `tiers` -> every tier except harvest = "never" (path shown relative to memory_root);
# legacy profile -> atom_root only. Flags: "(user convention)" = no Source line; "(protected)" = user ruling
# (metadata type in protected_types, or a "user ruling" line) -> papers may only add / flag_wrong.
a <- commandArgs(trailingOnly = TRUE)
stopifnot(length(a) == 2)
prof <- jsonlite::fromJSON(a[1], simplifyVector = FALSE)
out_file <- a[2]
memory_root <- sub("/$", "", prof$memory_root)
protected_types <- if (is.null(prof$protected_types)) c("rule", "user-feedback") else unlist(prof$protected_types)
if (is.null(prof$tiers)) {
  roots <- c(atom = prof$atom_root)
} else {
  roots <- character(0)
  for (tier_name in names(prof$tiers)) {
    tier <- prof$tiers[[tier_name]]
    if (identical(tier$harvest, "never")) next
    roots[tier_name] <- if (is.null(tier$root)) paste0(memory_root, "/", tier_name) else tier$root
  }
}
files <- character(0)
for (root in roots) files <- c(files, list.files(root, pattern = "\\.md$", recursive = TRUE, full.names = TRUE))
files <- files[basename(files) != "MEMORY.md"]
out <- c(paste0("# Coverage digest of ", paste(roots, collapse = ", "), " (profile ", prof$name, ")"),
         paste0("Atoms: ", length(files)), "")
for (f in sort(files)) {
  txt <- readLines(f, warn = FALSE)
  desc <- sub("^description: *", "", grep("^description:", txt, value = TRUE)[1])
  src <- grep("^\\*\\*Source:\\*\\*", txt, value = TRUE)
  atom_type <- sub("^ *type: *", "", grep("^  type:", txt, value = TRUE)[1])
  flags <- character(0)
  if (!length(src)) flags <- c(flags, "(user convention)")
  if (isTRUE(atom_type %in% protected_types) || any(grepl("user ruling", txt, ignore.case = TRUE))) flags <- c(flags, "(protected)")
  src <- if (length(src)) src[length(src)] else "**Source:** (none)"
  shown <- if (is.null(prof$tiers)) f else sub(paste0("^", memory_root, "/"), "", f)
  out <- c(out, paste0("## ", shown, " (", length(txt), " lines) ", paste(flags, collapse = " ")),
           paste0("- ", desc), paste0("- ", src), "")
}
# Which reading-list entries already appear in atoms (by DOI, first author + year)
fr_file <- prof$further_reading
if (!is.null(fr_file) && file.exists(fr_file)) {
  fr <- readLines(fr_file, warn = FALSE)
  entries <- grep("^- \\*\\*", fr, value = TRUE)
  all_txt <- unlist(lapply(files, readLines, warn = FALSE))
  out <- c(out, "# Reading-list entries: mentions in existing atoms", "")
  for (e in entries) {
    author <- sub("^- \\*\\*([^ ,]+).*", "\\1", e)
    doi <- sub(".*DOI: ([^ ]+) .*", "\\1", e)
    year <- sub(".*\\(([0-9]{4})\\).*", "\\1", e)
    hits_doi <- sum(grepl(doi, all_txt, fixed = TRUE))
    hits_auth <- sum(grepl(paste0(author, ".{0,15}", year), all_txt))
    out <- c(out, paste0("- ", author, " ", year, " | DOI ", doi, " | atom lines citing DOI: ", hits_doi,
                         " | author+year mentions: ", hits_auth))
  }
}
writeLines(out, out_file)
cat("files:", length(files), "\n")
