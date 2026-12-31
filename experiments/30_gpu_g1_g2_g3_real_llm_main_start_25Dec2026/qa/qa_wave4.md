# Experiment 30 · Wave 4 independent review (12-30-2026)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/qa/qa_wave4.md>

**As of 12-30-2026.** Light QA, 1 model, 1 stage. The requested Stanford Claude account returned a usage limit before reviewing files. The authorized fallback, Grok 4.7 High in Cursor ask mode, reviewed [651ebe1b through 2a3fbb07](https://github.com/brando90/the-difficulty-confound/compare/651ebe1b...2a3fbb07) read-only. Result **PASS_WITH_FIXES**, zero critical issues. No second model pass.

The reviewer reproduced the matched point estimates and checked the timing, signs, conditional uncertainty, registry coverage, nine open decisions and manuscript. The response contained a wording slip about positive denominators. The [machine-readable output](../wave4/summary.json) and [independent calculation](../wave4/verify_wave4.py) both count **nonpositive** denominators. There were none among 10,000 passage draws or 20,000 book draws.

| Finding | Resolution |
|---|---|
| Experiment folder showed 21/49 | Added a [dated guide](../HOW_TO_READ_RESULTS.md) and linked the new results and checkpoint from the indexes. The [original manifest](../ARTIFACT_SHA256.json) pins the earlier README, results and checkpoint. They must remain byte-identical. |
| Root index still offered number 42 | Corrected to 43 after checking the directories and the experiment index. |
| General methods omitted the book bootstrap | Sections 3 and 6 now distinguish passage and book intervals. Added checks for the unit, confidence level and draw count, including a deliberate substitution. |
| Report index mixed dates | Marked the earlier row as the 12-29 snapshot and the later one as the 12-30 update. |

**Deterministic retest.** All 26 tests for Experiments 30, 35, 39, 41 and 42 passed. The original Experiment 30 archive and Wave 4 passed separate replays. The new analysis reproduced the JSON byte for byte. Standalone verifiers passed for Experiments 35, 38, 39, 41 and 42. All 680 entries across seven checksum manifests matched.

The [paper](../../../paper_latex_and_notes/icml2027/00_main_icml2027.pdf) passed [94 source and PDF checks plus 18 negative controls](../../../paper_latex_and_notes/icml2027/verify_numbers.py). The eight-page body includes the disclosure. References begin on page 9. The PDF has 14 pages total, 51/51 Type 1 fonts and no detected identity leaks. The [technical report](../../../paper_latex_and_notes/mega_tech_report/mega_tech_report.pdf) has 17 pages. Neither build reported overfull boxes or undefined references.

**TLDR-end:** [the-difficulty-confound: Wave 4 review] All four findings addressed. The matched result remains conditional on one training seed.
