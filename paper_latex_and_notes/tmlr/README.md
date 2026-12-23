# TMLR draft (12-23-2026)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/paper_latex_and_notes/tmlr/README.md>

**TLDR:** Draft only, not a submission. The tracked PDF was rebuilt on 12-23-2026 from the corrected sources; the final LaTeX log has no undefined references or citations. The anonymous release header, affiliation/coauthors, OpenReview ID, actual posting, and companion Google Doc synchronization remain unresolved.

Style files `tmlr.sty`, `tmlr.bst`, and `fancyhdr.sty` are vendored from <https://github.com/JmlrOrg/tmlr-style-file> at commit `7bf90efe3a0debbba703c05c43f3ff7e4d4a2992` (Apache-2.0; see `TMLR_STYLE_LICENSE.txt`).

Numbers come from committed results files under `experiments/archive/` and top-level `experiments/`; frozen files are read through errata rather than edited retroactively. A `% Provenance:` comment marks the source next to each block of results. Intervals are the studies' eight-seed block bootstraps. Where a file says p-val=n/a, the draft keeps that.

Compile from this directory:

```bash
latexmk -pdf -interaction=nonstopmode -f -outdir=_build main.tex
cp _build/main.pdf 00_main_tmlr.pdf
```

`_build/` is gitignored. `00_main_tmlr.pdf` is the tracked PDF. On 12-23-2026 the build produced 15 pages with `_build/STATUS=PASS`; the abstract is 1,823 approximate plain-text characters (265 words), below the 1,920-character arXiv metadata guide with margin. The exact final arXiv metadata string has not been submitted or verified.
