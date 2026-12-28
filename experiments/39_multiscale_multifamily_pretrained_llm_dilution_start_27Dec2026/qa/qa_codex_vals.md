# Wave-4 QA — FAIL

**0 Critical · 4 Major · 4 Minor**

Exp 39 materially improves the paper. The two-family replication is genuine, and the primary numerical results reproduce exactly. However, the leakage guarantees, independent verification, and claims of threshold invariance remain overstated.

**ICML 2027 acceptance readiness: 6.5/10**  
**Best-Paper Award readiness: 3/10**

Read-only audit completed against the current working tree, based on commit `e0dfcd94` and the uncommitted Wave-4 artifacts. No files modified.

## 1. Wave-3 critiques reassessed

| Critique | Wave-4 verdict | Finding |
|---|---|---|
| M2 — Threshold sensitivity | ⚠️ Partial | All six thresholds reproduce. G3/G5 conclusions remain threshold-sensitive. |
| M3 — Right censoring | ✅ Resolved for primary slopes | Genuine Gaussian Tobit maximum likelihood estimation with survival probabilities. |
| M4 — Overstatement | ⚠️ Partial | Exp 38 is appropriately qualified. Exp 39 introduces new overstatements. |
| M5 — Zero leakage | ⚠️ Partial | Disjoint split logic and zero early stopping are genuine. Independent certification remains incomplete. |
| M6 — Independent verification | ⚠️ Partial | Standalone verifier works, but checks substantially less than advertised. |
| Five-seed bootstrap | ✅ PASS | 20,000 draws, five seed blocks, all 126 distinct compositions represented. |

## 2. Independent numerical replay

I replayed all 210 trajectories, comprising 2,030 checkpoint observations. Every run reached 524,288 tokens, with the correct seed grid, learning rates and checkpoint schedule.

All **222/222 SHA-256 manifest entries matched**.

### Primary results

The following estimates and 95% five-seed block-bootstrap intervals reproduce exactly from the raw data.

| Gate | Qwen2.5-3B | Granite-3B-Code | Verdict, both families |
|---|---:|---:|---|
| G1 — Batch elasticity | 0.636 [0.627, 0.644] | 0.619 [0.608, 0.631] | **SUPPORTED** |
| G2 — Masked elasticity, B=128 | 0.079 [0.052, 0.107] | 0.136 [0.090, 0.182] | **SUPPORTED** |
| G3 — Small-batch amplification | +0.066 [−0.104, +0.266] | +0.111 [−0.006, +0.242] | **NOT_ESTABLISHED** |
| G4 — Held-out log-RMSE reduction | +86.4% [77.6%, 92.3%] | +80.5% [75.5%, 86.0%] | **SUPPORTED** |
| G5 — Text minus masked elasticity | +0.148 [−0.050, +0.270] | +0.041 [+0.006, +0.075] | **NOT_ESTABLISHED** |

G4 measures the reduction in root mean squared log-prediction error relative to the batch-blind baseline. Higher is better.

**Primary parity passes. Exact overall parity fails** because of the secondary interpolation discrepancy below.

## 3. Major issues

All experiment-relative paths below refer to [`experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/`](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/).

### M1. The zero-leakage guarantee exceeds the evidence

- [PROTOCOL.md:9–11](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/PROTOCOL.md#L9)
- [run39.py:83–94, 96–138, 316–329](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/run39.py#L83)
- [verify39.py:97–98](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/verify39.py#L97)

On a cold cache, pilot preparation reads, formats, tokenizes and saves the held-out data. This contradicts the explicit “never loaded” guarantee.

The pilot evaluation itself uses only calibration chunks. I found **no demonstrated held-out outcome leakage**.

However, cache validation compares stored fingerprints without recomputing them from the underlying packed data or current dataset contents. The verifier trusts three recorded overlap counts.

The artifacts support disjoint evaluation by design. They cannot independently certify every advertised leakage guarantee.

### M2. The reported evaluation population is misleading

- [run39.py:49–64, 118–120, 167–182](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/run39.py#L49)
- [results.md:9](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/results.md#L9)
- [00_main.tex:232](paper_latex_and_notes/icml2027/00_main.tex#L232)

The held-out partition contains 660 items, but packing stops after 64 chunks.

The actual evaluation comprises **16,320 next-token predictions per checkpoint**, from a prefix of that partition. The exact number of represented questions is unreported.

The two tokenizers may also consume different subsets of questions. Consequently, the cross-family comparison is less tightly matched than the manuscript implies.

### M3. Threshold invariance is overstated

- [PROTOCOL.md:30–35](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/PROTOCOL.md#L30)
- [analyze39.py:277–309](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/analyze39.py#L277)
- [results.md:23–35](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/results.md#L23)
- [00_main.tex:37, 232](paper_latex_and_notes/icml2027/00_main.tex#L232)

Applying the frozen gate criteria to the recomputed sensitivity intervals gives:

| Model | Threshold | G3 | G5 |
|---|---:|---|---|
| Qwen | 1.40 | NE | NE |
| Qwen | **1.41** | **NE** | **NE** |
| Qwen | 1.42 | NE | Supported |
| Granite | 1.20 | Supported | Supported |
| Granite | **1.22** | **NE** | **NE** |
| Granite | 1.24 | Supported | Supported |

NE means `NOT_ESTABLISHED`. Bold thresholds are the registered primary analyses.

Qwen's G5 estimate changes from **−0.181 to +0.208** across the band. Granite's secondary interpolation improvement ranges from **13.0% to 40.2%**.

G1/G2/G4 genuinely pass throughout the band. The broader invariance language is unjustified. Furthermore, the frozen protocol specifies five gates without designating the three eventual successes as “core.”

### M4. Independent verification remains overstated

- [verify39.py:2–7, 61–91, 94–133](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/verify39.py#L94)
- [verify_numbers.py:102–124, 133–151](paper_latex_and_notes/icml2027/verify_numbers.py#L102)
- [results.md:5](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/results.md#L5)

`verify39.py` is genuinely standalone and successfully reproduces selected primary estimates and intervals. It does not independently verify:

- Actual item-hash disjointness.
- Complete checkpoint schedules and terminal budgets.
- Ordinary least-squares sensitivity estimates.
- All five stored gate verdicts.
- Threshold-band results and secondary predictions.

The paper verifier has a particularly serious blind spot. In an in-memory mutation test, I changed the negative verdict wording to supported and replaced a confidence endpoint with `+9.999`.

**The verifier still returned `64/64 PASS`.**

Its regular expressions establish numerical presence without reliably enforcing scientific attribution.

## 4. Minor issues

| Issue | Exact location | Finding |
|---|---|---|
| m1. Numerical parity | [summary39.json:433](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/summary39.json#L433), [results.md:20,35](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/results.md#L20), [00_main.tex:232](paper_latex_and_notes/icml2027/00_main.tex#L232), PDF p.7 | Granite interpolation is `0.4024537134774118`, which rounds to **40.2%**, whereas prose reports **40.3%**. |
| m2. Stale tests | [test_exp39.py:21–42](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/test_exp39.py#L21) | Omits Granite seeds 39404–39405, includes unused 397xx seeds, tests the wrong token cap and uses synthetic item strings. |
| m3. Interpolation specification | [PROTOCOL.md:28](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/PROTOCOL.md#L28), [analyze39.py:43–57](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/analyze39.py#L43) | “Log-linear” is ambiguous. Implementation interpolates raw tokens linearly before taking logarithms. This matters because 27/35 Qwen and 29/35 Granite B=8 runs cross by the first positive checkpoint. |
| m4. Ranking table | [README.md:32,38](README.md#L32) | “Non-censored” contradicts `1/105`. The unescaped pipe in `M\|8` risks breaking the Markdown table. The `10/10` and “Decisive ICML/Oral” characterization is overconfident. |

## 5. Strict equal prominence

**FAIL under the requested strict standard.**

| Location | Assessment |
|---|---|
| [results.md:11–17](experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/results.md#L11) | All five gates appear together, but successful estimates receive stronger bold emphasis. |
| [README.md:32](README.md#L32) | Successes receive bold numerical treatment. Failures receive abbreviated `NE` without estimates. |
| [00_main.tex:37,52](paper_latex_and_notes/icml2027/00_main.tex#L37) | Abstract and introduction quantify successes while grouping failures qualitatively. |
| [00_main.tex:232](paper_latex_and_notes/icml2027/00_main.tex#L232) | **PASS.** Both failed gates receive point estimates, intervals and explicit negative verdicts. |
| [00_main.tex:286](paper_latex_and_notes/icml2027/00_main.tex#L286) | Appendix ledger suppresses numerical estimates for G3/G5. |

The failures are disclosed. Their prominence is unequal.

## 6. ICML 2027 compliance

I inspected the [compiled PDF](paper_latex_and_notes/icml2027/00_main_icml2027.pdf), its metadata, extracted text and matching build log against the [official ICML 2027 author instructions](https://icml.cc/Conferences/2027/AuthorInstructions).

| Check | Result |
|---|---|
| Main body ≤8 pages | ✅ References begin on page 8 |
| Total PDF | ✅ 11 pages |
| Overfull horizontal boxes | ✅ 0 |
| Double-blind author metadata | ✅ Anonymous Authors |
| Identifying text outside references | ✅ No detected leaks |
| Separate Impact Statement | ✅ [TeX:245–246](paper_latex_and_notes/icml2027/00_main.tex#L245) |
| Separate AI Disclosure Statement | ✅ [TeX:248–249](paper_latex_and_notes/icml2027/00_main.tex#L248) |
| Build PDF matches delivered PDF | ✅ Byte-identical |

Six embedded Type 3 fonts occur on pages 6–8. The [formatting example](https://media.icml.cc/Conferences/ICML2027/styles/example_paper.pdf) discourages them, although the official author instructions explicitly waive the Type 3 check this year. I would not classify this as a submission blocker.

## 7. Updated brutally honest rating

| Dimension | Wave 3 | Wave 4 |
|---|---:|---:|
| ICML acceptance readiness | 5/10 | **6.5/10** |
| Best-Paper Award readiness | 2/10 | **3/10** |
| Empirical breadth | — | 9/10 |
| Scientific rigor | — | 7/10 |
| Reproducibility | — | 7/10 |
| Narrative focus | — | 5/10 |

**Acceptance: Borderline accept.** The prospective two-family extrapolation result substantially strengthens the submission. The strongest remaining reviewer objection is whether the step-plus-token law offers a uniquely informative explanation beyond beating a deliberately batch-blind baseline.

**Best Paper: Unlikely.** The paper has impressive breadth and unusually extensive verification, but its central scientific contribution is diluted across too many tracks. The real-model evidence establishes three of five gates on two similarly sized models, using one evaluation domain. That falls short of an award-level generalization claim.

These are subjective readiness scores, not calibrated acceptance probabilities.

**Verification accounting:** 1 model, 1 stage. Both supplied verifiers passed. All three unit tests passed with the Transformers model backend disabled to accommodate the read-only sandbox. No training reruns, manuscript rebuilds or file changes.

**TLDR-end:** [the-difficulty-confound: Wave-4 QA] **Verdict: FAIL — 0 Critical, 4 Major, 4 Minor. ICML acceptance 6.5/10. Best-Paper Award 3/10.**