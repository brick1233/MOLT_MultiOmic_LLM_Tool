# Coverage digest of topic memory for triage/atomize agents.
# Run from project root: Rscript <scratch>/build_coverage.R <profile.json> <scratch>/coverage.md
# Needs jsonlite.
a <- commandArgs(trailingOnly = TRUE)
stopifnot(length(a) == 2)
prof <- jsonlite::fromJSON(a[1])
out_file <- a[2]
files <- list.files(prof$atom_root, pattern = "\\.md$", recursive = TRUE, full.names = TRUE)
out <- c(paste0("# Coverage digest of ", prof$atom_root, " (profile ", prof$name, ")"),
         paste0("Atoms: ", length(files)), "")
for (f in sort(files)) {
  txt <- readLines(f, warn = FALSE)
  desc <- sub("^description: *", "", grep("^description:", txt, value = TRUE)[1])
  src <- grep("^\\*\\*Source:\\*\\*", txt, value = TRUE)
  src <- if (length(src)) src[length(src)] else "**Source:** (none)"
  out <- c(out, paste0("## ", f, " (", length(txt), " lines)"), paste0("- ", desc), paste0("- ", src), "")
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
