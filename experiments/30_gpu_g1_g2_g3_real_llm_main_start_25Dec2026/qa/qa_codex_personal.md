# Wave 5 — Independent ICML 2027 Area Chair QA Report

**Review date:** 12-28-2026  
**Repository:** `brando90/the-difficulty-confound`  
**Review target:** Local Wave 5 working tree, including uncommitted artifacts, based on `764c3b38`  
**Review mode:** Read-only, 1 model, 1 stage. No files modified, created, or deleted.

## 1. Overall Verdict

# NEEDS MAJOR REVISION

The principal Experiment 30 results reproduce, including the headline \(e_\alpha=0.271\,[0.253,0.288]\). The completed Experiment 39 replication is genuinely compelling. However, I found **two incorrect reported accuracy values, a false universal empirical claim, an important calibration-exposure problem, substantial verifier blind spots, and an ICML formatting violation**.

The strongest scientific results survive this audit. The assertion that Wave 5 is fully verified and submission-ready does not.

| Audit dimension | Verdict |
|---|---|
| Experiment 30 archive integrity | PASS |
| Experiment 30 headline numerical reproduction | PASS |
| Complete numerical accuracy of `results.md` | **FAIL** |
| All nine Experiment 30 gates remain `NOT_ESTABLISHED` | PASS |
| Experiment 38 frozen censoring preserved | PASS |
| Experiment 39 G3/G5 primary counterevidence preserved | PASS |
| Calibration and evaluation independence | **MAJOR CONCERNS** |
| Independent verifier coverage | **FAIL** |
| Eight-page main-body limit | PASS |
| PDF anonymity | PASS |
| Zero Type-3 fonts | PASS |
| Full ICML 2027 typography compliance | **FAIL** |
| Experiment-impact ranking | MINOR–MAJOR FIXES |
| Venue and award probability calibration | **FAIL** |

## 2. Calibrated Scores

These are my judgmental estimates for the present scientific manuscript, assuming administrative submission requirements are satisfied. They are not statistically calibrated acceptance forecasts.

| Assessment | My estimate | Repository assessment |
|---|---:|---:|
| ICML 2027 reviewer score | **5.5/10** | 6.5–7.8/10 |
| ICML 2027 acceptance | **35%** | 60–78% |
| TMLR eventual acceptance, with revisions | **70%** | 88–95% |
| ICML Best-Paper Award | **0.05%** | 1–3% |

The strongest contribution is the prospective two-family batch-extrapolation result, supported by controlled experiments and formal analysis. The manuscript spreads that contribution across too many partially connected studies, and several statements about verification, preregistration, and generality exceed the evidence. Completing Experiment 30 would improve completeness, but its existing seed-0 results already prevent two positive gate outcomes under the frozen rules.

**Area Chair recommendation:** Weak reject in the present form. Credible acceptance potential after substantive revision.

---

## 3. Findings

### Path abbreviations

All paths below are relative to the repository root.

- `E30/` = `experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/`
- `E38/` = `experiments/38_pretrained_llm_step_plus_token_dilution_start_25Dec2026/`
- `E39/` = `experiments/39_multiscale_multifamily_pretrained_llm_dilution_start_27Dec2026/`
- `ICML/` = `paper_latex_and_notes/icml2027/`
- `MEGA30` = `paper_latex_and_notes/mega_tech_report/results/30_gpu_g1_g2_g3_real_llm_main.tex`
- `ASSESSMENT` = `ICML/HONEST_ICML2027_AND_AWARD_ASSESSMENT_12-28-2026.md`

# [Critical]

### C1. Experiment 30 reuses calibration seeds and calibration evaluation sets

**Files**

- `AGENTS.md:38`
- `E30/PROTOCOL.md:5,11,18–20`
- `experiments/gpu/common/suite.json:64–73,80–84`
- `experiments/gpu/common/runs.py:201–228`
- `experiments/gpu/CKPT.md:48–60`
- `ICML/00_main.tex:47,107,220,229`

The pilot selected the learning rate using final bits per byte on `L1_heldout` and `L3_heldout`. Those same evaluation sets subsequently determine the Experiment 30 half-gain threshold and complexity multiplier.

The pilot used seed 0. The main tier uses seeds 0, 1, and 2. The intermediate three-seed study also used seeds 0, 1, and 2.

This directly conflicts with the repository's current prohibition on reusing calibration seeds in gated experiments. More importantly, the L1/L3 evaluation sets have participated in hyperparameter selection.

This does **not** demonstrate training-document leakage or invalidate the numerical measurements. It does undermine their interpretation as untouched confirmatory evaluation.

**Concrete fix**

1. Preserve the current results and original plans.
2. Explicitly disclose the pilot selection sets and seed reuse in Section 6.
3. Classify the existing L1/L3 results as conditional on calibration.
4. Use genuinely fresh seeds and an independent evaluation partition for any subsequent confirmatory replication.

The current paper's blanket language about prospective evaluation independence is too strong.

### C2. Two published HellaSwag accuracies are incorrect

**Files**

- `E30/results.md:23–30`
- `E30/analyze30.py:238–255,353–365`
- `E30/summary30.json:708–729`
- `E30/verify30.py:115–165`

I independently read the archived final-checkpoint HellaSwag correctness arrays and `acc_norm` fields.

| Arm | Reported | Correct | Correct predictions | Reporting error |
|---|---:|---:|---:|---:|
| H, seed 0 | 49.10% | **48.10%** | 962/2,000 | +1.00 pp |
| N, seed 0 | 49.30% | **49.00%** | 980/2,000 | +0.30 pp |

The evaluation split is HellaSwag validation, with 2,000 examples and length-normalized multiple-choice accuracy.

The error changes the substantive direction for H. Relative to the 48.70% base model, H decreases accuracy by **0.60 percentage points**, whereas the published table implies an improvement of 0.40 points.

Neither incorrect value is represented in the corresponding seed-0 JSON summary, so the verifier cannot catch it.

**Concrete fix:** Correct both cells, add seed-0 HellaSwag and full MATH-500 accuracy to the machine-readable summary, and recompute every displayed table cell from the archive. Preserve the original receipt through a dated correction.

# [Major]

### M1. The claim that every completed math arm degrades poetry is false as written

**Files**

- `E30/results.md:38,50`
- `E30/analyze30.py:185–208,267–301`
- `ASSESSMENT:19`
- `MEGA30:9`

The statement “Every completed math arm degrades held-out poetry” omits the completed math-plus-web mixtures.

I recomputed final poetry bits per byte for these arms using all three seeds and 1,000 held-out documents.

| Training mixture | Arm minus base, bits/byte | 95% paired document bootstrap | 95% three-seed \(t(2)\) |
|---|---:|---:|---:|
| 100% L1 | +0.02697 | [+0.02637, +0.02757] | [+0.02487, +0.02907] |
| 50% L1 + 50% L3 | +0.01887 | [+0.01836, +0.01936] | [+0.01832, +0.01941] |
| 100% repeated L3 | +0.08225 | [+0.08087, +0.08360] | [+0.07623, +0.08826] |
| 10% L1 + 90% web | **−0.00238** | [−0.00272, −0.00204] | [−0.00603, +0.00127] |
| 3% L1 + 97% web | **−0.00213** | [−0.00248, −0.00178] | [−0.00396, −0.00030] |

Positive means worse poetry modeling. Document intervals use 10,000 paired draws, conditional on the observed seeds.

Every seed of both diluted mixtures improves poetry relative to base. The 10% mixture's seed-level interval nevertheless includes zero.

**Concrete fix:** Restrict the statement to **math-only arms** and report the diluted mixtures as descriptive counterevidence. Avoid interpreting their improvement as evidence that math itself improves poetry, because web exposure is a confound.

### M2. A1 and A3a can no longer achieve `SUPPORTED` under the frozen rules

**Files**

- `E30/PROTOCOL.md:26–30,43`
- `experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/analyze.py:59–96`
- `experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/results.md:13–16`
- `ICML/00_main.tex:229`
- `README.md:26,34`

The manuscript correctly leaves all nine verdicts pending. It does not explain that two positive outcomes are already mathematically impossible given the observed seed-0 data.

| Gate | Frozen requirement | Existing seed-0 observation |
|---|---|---|
| A1 | Every seed has E − H > 0 | **−1.29 pp** |
| A3a | Every seed has earlier H − final H > 0 | Step 40 − final = **−0.76 pp**, step 160 − final = **−0.83 pp** |

For A3a, neither eligible earlier checkpoint can satisfy the seed-0 condition. Additional seeds cannot repair this.

The positive crossover interpretation also requires A1 support.

**Concrete fix:** Retain all nine `NOT_ESTABLISHED` labels until the frozen completion condition is met, but explicitly disclose these constraints. Distinguish an impossible positive verdict from a formally established falsification.

The README's suggestion that completion will automatically improve the paper's acceptance prospects is especially poorly justified here.

### M3. `verify30.py` substantially overstates its coverage

**Files**

- `E30/verify30.py:2–15,84–113,115–165,167–209`
- `E30/test_exp30.py:13–38`
- `E30/analyze30.py:324–397`

The standalone verifier does valuable independent work. Its success message nevertheless overstates the checks actually implemented.

| Quantity | Independently verified? |
|---|---|
| Archive SHA-256 and 18 DONE receipts | Yes |
| Main three-seed GSM8K means | Yes |
| Eight paired accuracy bootstrap contrasts | Yes |
| Three-seed contrast \(t\) intervals | **No** |
| Seed-0 H/N reported performance | **No** |
| Poetry difference bootstrap intervals | **No** |
| HellaSwag accuracy | **No** |
| Full MATH-500 accuracy | **No** |
| L1 pooled elasticity | Yes |
| L1 per-seed elasticity and \(t\) interval | **No** |
| L1 retained-gain fractions | **No** |
| Seed-0 L3 complexity multiplier | **No** |
| Exact identity of the nine gates | **No** |
| Scheduler state and failure counts | **No** |

I performed an **in-memory negative test**, leaving the actual files unchanged. I substituted incorrect elasticity intervals, poetry intervals, a contrast \(t\) interval, seed-0 H accuracy and a renamed gate in the verifier's parsed summary.

**Result:** `VERIFY30 PASS` still printed.

The manifest check continued to validate the original file bytes. This demonstrates missing semantic checks independently of hash protection.

**Concrete fix:** Independently reconstruct the complete scientific summary, compare all numerical fields and gate identifiers, and add negative tests that deliberately corrupt each class of claim. Make the manifest mandatory.

### M4. `verify_numbers.py` permits false scientific statements in Section 6 and Table 3

**Files**

- `ICML/verify_numbers.py:25–40,115–184,186–224`
- `ICML/00_main.tex:229,232,285–287`
- `ICML/build_icml_figures.py:230–257`

The verifier searches for numerical strings anywhere in the manuscript and uses several regular expressions that can span unrelated claims.

I tested an in-memory manuscript containing the following changes simultaneously.

| Deliberate corruption | Detected? |
|---|---|
| Learning-rate interaction +2.81 → +99.81 | No |
| L1 censoring 0/9 → 8/9 | No |
| M − E reversed to E − M | No |
| Calibration sample size 659 → 777 | No |
| Experiment 38 censoring 63/63 → 0/63 | No |
| Table 3 G3/G5 NE → Supported | No |
| Table 3 Experiment 30 completion 18/49 → 49/49 | No |
| Table 3 elasticity 0.271 → 0.971 | No |
| Table 3 main-tier NE → Supported | No |

**Result:** `VERIFY_NUMBERS PASS (87/87 checks OK...)`.

This is a decisive failure of the claimed paper-level verification coverage.

Figure 3 also hardcodes the learning-rate interaction and its interval at `build_icml_figures.py:243,251`.

**Concrete fix:** Bind each check to its section, experiment, metric, subtraction order, split, denominator, interval and gate status. Parse Table 3 independently. Generate figures and tables from structured receipts and check the rendered PDF against those receipts.

### M5. The claimed decontamination coverage exceeds the implementation

**Files**

- `E30/PROTOCOL.md:12,18`
- `experiments/gpu/common/prep_data.py:183–196,212–229`
- `ICML/00_main.tex:47,107`

The protocol claims 13-word decontamination against all evaluation sets.

The implementation applies the 13-word filter to mathematical documents against five mathematics evaluation sets. Web and poetry documents undergo exact-prefix hash checking against held-out web and poetry documents. HellaSwag is absent from the 13-word exclusion set.

Consequently, the audit cannot establish global zero-overlap coverage.

**Concrete fix:** Document the actual filtering matrix, including the distinction between mathematical n-gram filtering, book-level separation and exact-text hashing. Report other contamination checks as unverified unless independently demonstrated.

### M6. Section 6 omits information required to interpret its confidence intervals

**Files**

- `ICML/00_main.tex:107,220,225,229,287`
- `E30/results.md:21–46`
- `MEGA30:7–11`
- `README.md:34,198`

The headline values reproduce, but Section 6 omits crucial details.

- GSM8K official test contains **1,319** items.
- MATH-500 Levels 4–5 contains **262** items.
- Each held-out document set contains **1,000** documents.
- Accuracy intervals use **10,000 paired item-bootstrap draws**, conditional on the observed seeds.
- Poetry intervals use byte-weighted paired document resampling.
- The elasticity interval uses three seed-level slopes and Student's \(t\) with two degrees of freedom.
- The L1 threshold is half the median full-share final improvement.

These distinctions matter. For example, Hrep minus base is positive under the item bootstrap but inconclusive across seeds.

| GSM8K contrast | Estimate, pp | 95% item bootstrap | 95% seed \(t(2)\) |
|---|---:|---:|---:|
| E − base | +14.25 | [+11.75, +16.73] | [+13.60, +14.91] |
| M − base | +15.01 | [+12.56, +17.46] | [+12.54, +17.48] |
| M − E | +0.76 | [−0.66, +2.22] | [−1.88, +3.39] |
| E − Hrep | +11.27 | [+9.32, +13.27] | [+5.82, +16.72] |
| Hrep step 160 − step 610 | +11.60 | [+9.91, +13.29] | [+8.86, +14.34] |
| Hrep − base | +2.98 | [+0.61, +5.36] | **[−2.39, +8.36]** |

Source: `E30/summary30.json:562–706`.

**Concrete fix:** Include a compact uncertainty-method paragraph and an appendix table containing both interval types. Identify Hrep's decline as an earlier-minus-final contrast consistently.

### M7. Experiment 39's interpolation implementation differs from its frozen wording

**Files**

- `E39/PROTOCOL.md:28–35`
- `E39/analyze39.py:43–57`
- `E39/verify39.py:30–40`
- `E39/results.md:35`
- `ICML/00_main.tex:232,286,295`

The protocol specifies log-linear interpolation. Both the analyzer and verifier interpolate raw token counts and subsequently take the logarithm.

Experiment 30, in contrast, interpolates directly in log-token space.

The Experiment 39 results document acknowledges the implementation, but the manuscript does not disclose the difference.

I replayed the archived Experiment 39 trajectories in memory using log-token interpolation wherever both checkpoint token counts were positive. I retained linear interpolation for the initial interval beginning at zero, where the logarithm is undefined.

| Primary metric | Qwen published | Qwen sensitivity | Granite published | Granite sensitivity |
|---|---:|---:|---:|---:|
| G1 \(e_B\) | 0.636 | 0.629 | 0.619 | 0.616 |
| G2 masked \(e_\alpha\) | 0.079 | 0.085 | 0.136 | 0.135 |
| G3 \(\Delta_B\) | +0.066 | +0.052 | +0.111 | +0.101 |
| G4 extrapolation improvement | 86.4% | 87.9% | 80.5% | 82.5% |
| G5 interference difference | +0.148 | +0.142 | +0.041 | +0.041 |

All five primary verdicts on both families survived this sensitivity analysis, using the original 20,000-draw seed-block procedure.

That is reassuring. It does not eliminate the reporting discrepancy.

**Concrete fix:** Add a dated protocol-deviation disclosure defining the actual interpolation, including the zero-token convention. Preserve both analyses without retroactively editing the frozen protocol.

### M8. Experiment 38's exploratory evidence is incorrectly characterized

**Files**

- `ICML/00_main.tex:232,285`
- `ICML/verify_numbers.py:115–120`
- `E38/summary38.json:21–54,200–220,368–390`
- `E38/results.md:16–26`

The manuscript attributes masked sub-linearity to \(e_B=0.831\). That quantity measures batch-size elasticity at full target share.

The actual masked share elasticity at \(B=64\) is **0.268 [0.199, 0.383]** at the exploratory test threshold of 1.500 nats.

There are two additional issues.

- The WikiText estimate of 0.985 is below one. The two thresholds produce estimates on opposite sides of one.
- The validation masked prediction improvement is **−3.8% [−8.6%, −1.0%]**. Its interval is entirely negative, so describing all exploratory comparisons as inconclusive conceals unfavorable evidence.

The WikiText prediction-law failures of −26.0% and −66.3% also deserve explicit reporting.

**Concrete fix:** Separate batch elasticity from share elasticity. State that the frozen threshold yielded 63/63 censored runs, and that the exploratory analysis gives mixed predictive results, including significant deterioration on validation.

### M9. The PDF fails the official Type-1-only formatting instruction

**Files**

- `ICML/build_icml_figures.py:15–19`
- `ICML/verify_numbers.py:203–206`
- `ICML/00_main_icml2027.pdf`, pages 6–8 and 12

The PDF passes the requested zero-Type-3 check. However, the official [ICML 2027 formatting instructions](https://media.icml.cc/Conferences/ICML2027/styles/example_paper.pdf) require embedded Type-1 fonts.

My independent `pdffonts` inspection found:

| Font type | Count |
|---|---:|
| Type 1 | 21 |
| CID TrueType | **8** |
| Type 3 | 0 |

The figure builder deliberately requests TrueType with `pdf.fonttype=42`.

**Concrete fix:** Regenerate figures with an embedded Type-1-compatible LaTeX rendering pipeline. Extend the verifier to check all font types and embedding status.

### M10. The manuscript's strongest real-LLM result has an insufficiently competitive primary baseline

**Files**

- `ICML/00_main.tex:37,52,232,243`
- `E39/PROTOCOL.md:34`
- `E39/analyze39.py:148–166`

The headline 86.4% and 80.5% improvements compare a batch-aware model against a batch-blind model while deliberately extrapolating batch size.

This is a valid preregistered comparison, but the baseline cannot represent the intervention being extrapolated.

I therefore performed an additional **exploratory, read-only baseline audit** using the existing Experiment 39 records. I fitted an unrestricted log-linear power law containing both batch size and target share on the same uncensored training observations.

| Model | Training observations | Held-out \(B=128\) observations | Step-law log-RMSE | Power-law log-RMSE | Relative reduction, 95% CI |
|---|---:|---:|---:|---:|---:|
| Qwen2.5-3B | 39 | 20 | 0.200 | 0.683 | **70.6% [23.8%, 87.8%]** |
| Granite-3B-Code | 40 | 20 | 0.265 | 0.502 | **47.2% [3.2%, 69.3%]** |

The comparison uses the original primary thresholds, masked and full-share arms, training batches 8 and 32, and 20,000 five-seed block-bootstrap draws with refitting. Positive means lower test log-RMSE for the proposed step law.

**This materially strengthens my assessment of the underlying contribution.** The proposed law also beats a plausible batch-aware alternative on both families, albeit with considerably wider uncertainty.

**Concrete fix:** Include this type of comparison as explicitly post-hoc evidence. Preserve the preregistered G4 verdict and avoid conflating the two analyses.

### M11. The venue assessment is overconfident and lacks empirical calibration

**Files**

- `README.md:25–29,33–34`
- `ASSESSMENT:5–7,17–19,22–39`

The assessment presents two model-generated review opinions as calibrated probabilities. No historical decision dataset, forecast-validation procedure, reliability analysis or defensible mapping from reviewer scores to conference outcomes is supplied.

The forecast rise to 75–86% after Experiment 30 completion is particularly questionable given the existing negative seed-0 evidence.

The award assessment also invents an unsupported requirement that winners demonstrate frontier-scale results at 7B–70B parameters.

**Concrete fix:** Label the estimates as subjective reviewer judgments. Remove the automatic acceptance uplift and unsupported award criteria. Separate current readiness, potential after revision and uncertain future experimental outcomes.

# [Minor]

### m1. Preregistration provenance identifies the wrong disclosure commit

**Files:** `E30/PROTOCOL.md:5`, `E30/results.md:10`, `MEGA30:7`.

Git history identifies three distinct milestones.

| Commit | Date | Function |
|---|---|---|
| `7c1f2195` | 10-18-2026 | Original GPU plans |
| `688944ea` | 10-19-2026 | Pilot learning-rate disclosure |
| `a119c5d9` | 11-29-2026 | Later execution checkout |

The Wave 5 `PROTOCOL.md` itself is currently untracked.

**Fix:** Cite the original plan and disclosure commits separately from the execution checkout. Label the new protocol as a retrospective consolidation of earlier plans.

### m2. The consolidated protocol omits two falsification conditions

**Files:** `E30/PROTOCOL.md:29–30`, `experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/PLAN.md:30–33`.

Both A3a and A3b have frozen falsification conditions when the confidence-interval upper bound falls below zero. The consolidated protocol lists only their support conditions.

**Fix:** Restore the missing conditions in a dated clarification, including the upward selection bias for the best earlier checkpoint.

### m3. The verifier's checkpoint-row total is incomplete

**File:** `E30/verify30.py:209`.

The success message describes \(56\times17+10\) rows. This omits 99 generation-evaluation rows.

The archive contains:

\[
17(56)+11(9)+10=\mathbf{1,061}
\]

unique metric rows.

**Fix:** Compute and print the actual row count, and reject duplicate checkpoint keys before dictionary construction.

### m4. The \(10^{-9}\) claim needs qualification

**Files:** `experiments/gpu/common/evals.py:78`, `E30/verify30.py:40–43,185,209`, `E30/results.md:6`.

Per-document bits-per-byte values are rounded to six decimal places in the archive. I measured a maximum discrepancy of approximately \(5.13\times10^{-8}\) bits/byte between the stored aggregate and reconstruction from rounded document values.

The verifier also uses a \(10^{-6}\)-token tolerance for geometric-mean crossing times.

**Fix:** Describe numerical agreement as agreement with the specified reconstruction from archived observations, with field-specific tolerances.

### m5. Poetry uncertainty does not capture book-level dependence

**Files:** `E30/raw/data_manifest.json:34–39,79–83`, `E30/analyze30.py:62–71`, `experiments/gpu/common/prep_data.py:183–196`.

The 1,000 held-out poetry documents come from only 15 held-out books. Resampling documents individually does not account for dependence within books.

**Fix:** Retain the preregistered document bootstrap and add a book-cluster sensitivity analysis when document-to-book identifiers are available. Clearly state the conditioning of the present intervals.

### m6. The elasticity interval conditions on a shared estimated threshold

**Files:** `E30/analyze30.py:258–265,276–310,374–378`, `E30/results.md:42–46`.

The three slopes share a half-gain threshold estimated from the same three full-share seeds. Their \(t(2)\) interval does not propagate the threshold's estimation uncertainty.

**Fix:** Label the interval conditional on the fitted threshold. Add a sensitivity analysis that recomputes the reference threshold during resampling, without replacing the frozen estimate.

### m7. Several expressions imply stronger causal conclusions than the experiment supports

**Files:** `README.md:34,38,42`, `ICML/00_main.tex:37,237,243`, `E30/results.md:36–37`.

Examples include “repetition collapse,” “proves intrinsic complexity is real,” and the characterization of the L1 cost as negligible.

Hrep changes both repetition and unique training-document support. The data cannot isolate repetition as the causal mechanism. The existing results document does acknowledge this confound, but the paper and ranking do not consistently preserve it.

**Fix:** Use “decline under repeated, capped hard-data training” and distinguish measured complexity proxies from intrinsic complexity itself.

### m8. The PDF contains a warning and exceptionally small figure text

**Files:** `ICML/_build/00_main.log:564,1166–1282`, `ICML/build_icml_figures.py:97–195,208–281,289–318`, `ASSESSMENT:5`.

The build log contains an ignored empty `hyperref` anchor and numerous underfull boxes. The claim of zero warnings is false.

The rendered figures contain approximately 3.3-point labels in Figure 2, 3.8-point numerical annotations in Figure 3, and 4-point legend text in Figure 4.

**Fix:** Increase effective figure text size, simplify internal titles, shorten the abstract, and move interpretive material into captions. The official template also instructs authors to omit titles inside graphics.

### m9. The status documentation contains stale and internally inconsistent statements

**Files**

- `E30/CKPT_exp30.md:9,14`
- `experiments/gpu/CKPT.md:65,70,73–74`
- `paper_latex_and_notes/tmlr/GOOGLE_DOC_PENDING.md:5,9`

Findings:

- The checkpoint claims 39.72 GB exceeds 48 GB. This is arithmetically false, although an earlier L40S out-of-memory failure is documented.
- The GPU checkpoint still says the g2/g3 main tiers remain unrun.
- The Google Doc status header says unsynchronized despite the later completion entry.
- Historical `13/49` and `43/49` strings remain in dated checkpoint records.

**Fix:** Correct the current status descriptions while preserving dated historical records. Distinguish zero failed registry runs from earlier failed scheduler attempts.

### m10. The experiment-impact guide is comprehensive but inconsistently ranked

**Files:** `README.md:25–56`, `experiments/README.md:32–44,53–64`.

The guide accounts for the numbered experiments through Experiment 40, including the separate archived Experiment 11 and Experiment 22b. Its broad prioritization is sensible.

Specific problems:

- Experiment 30 receives the same 9.5/10 as completed, independently supported experiments despite all nine primary gates remaining pending.
- A purported ten-study Tier 1 actually contains eleven separately numbered studies when Experiments 36 and 37 are counted separately.
- Experiments 19–21 are grouped into one row linking only to Experiment 19.
- Experiments 11–12 similarly link only to Experiment 11.
- Experiment 15 contains supported secondary findings, despite being grouped among diagnostic dead ends.
- The experiment guide describes Experiment 38 as awaiting Experiment 39 even though Experiment 39 is complete.

**Fix:** Separate current evidential value from potential future value. Rank completed Experiments 39, 26, 35 and Archive 06 ahead of unfinished Experiment 30.

---

## 4. Independent numerical reproduction

### Experiment 30 — Registry integrity

| Check | Independently verified |
|---|---:|
| Manifest entries matching SHA-256 | 12/12 |
| Archived DONE hashes matching metrics | 18/18 |
| Unique registry runs | 49 |
| Completed registry runs | 18 |
| Missing registry runs | 31 |
| g1 | 12/16 |
| g2 | 6/13 |
| g3 | 11/37 |
| Trained runs | 17 |
| Untrained base evaluations | 1 |
| Metric rows | 1,061 |
| Main-tier gates `NOT_ESTABLISHED` | 9/9 |

The training budget reproduces exactly.

\[
610\times32\times2,048=39,976,960\text{ tokens}.
\]

All 17 trained runs report NVIDIA H100 80GB HBM3, PyTorch `2.6.0+cu124`, and peak GPU allocation of 39.72 GB.

The archived evidence establishes 31 missing runs. Their live Slurm queue state and the contemporaneous SNAP availability audit were not independently queried.

### Experiment 30 — L1 half-gain elasticity

Sources: `E30/summary30.json:730–831`, `E30/analyze30.py:257–317`.

| Target share | Geometric mean \(T^\star\) | Relative token cost | Final gain retained | Censored |
|---:|---:|---:|---:|---:|
| 1.00 | 619,287 | 1.000× | 100.0% | 0/3 |
| 0.10 | 983,964 | 1.589× | 88.0% | 0/3 |
| 0.03 | 1,659,798 | 2.680× | 83.5% | 0/3 |

The independently reconstructed reference gain and half-gain threshold are:

\[
D_{\max}=0.0655458632,\qquad
0.5D_{\max}=0.0327729316
\]

in bits per byte on 1,000 L1 held-out documents.

| Quantity | Recomputed |
|---|---:|
| Seed 0 slope | 0.276015 |
| Seed 1 slope | 0.262817 |
| Seed 2 slope | 0.272729 |
| Pooled slope | 0.270520 |
| Three-seed 95% \(t(2)\) interval | [0.253454, 0.287587] |
| Seed-0 L3 crossing | 1,618,424 tokens |
| Seed-0 complexity multiplier | 2.613627 |

**Verdict: PASS.** The reported \(0.271\,[0.253,0.288]\), 2.68× cost, 33.3× dilution and 83.5% retained gain are numerically correct.

The result applies to three completed L1 target shares. It does not establish C1, C2 or the full complexity-versus-alignment elasticity ratio.

### Experiment 38 and 39 — Counterevidence ledger

| Experiment | Gate | Verified outcome |
|---|---|---|
| 38 | Frozen G1–G4 | **NOT_ESTABLISHED**, 63/63 right-censored |
| 39 | G1 | SUPPORTED on both families |
| 39 | G2 | SUPPORTED on both families |
| 39 | G3 | **NOT_ESTABLISHED** on both families |
| 39 | G4 | SUPPORTED on both families |
| 39 | G5 | **NOT_ESTABLISHED** on both families |

Experiment 39's primary G3 and G5 values reproduce.

| Gate | Qwen2.5-3B | Granite-3B-Code |
|---|---:|---:|
| G3 masked batch difference | +0.066 [−0.104, +0.266] | +0.111 [−0.006, +0.242] |
| G5 text minus masked | +0.148 [−0.050, +0.270] | +0.041 [+0.006, +0.075] |

These are 95% intervals from 20,000 five-seed block-bootstrap draws. Granite G5 correctly remains unestablished because its point estimate fails the frozen \(>0.05\) requirement.

The Experiment 39 data metadata supports 659 calibration items, 660 held-out candidate items, zero recorded item-string overlap, and 64 packed evaluation chunks containing 16,320 next-token predictions per checkpoint. The actual score is computed on the packed prefix, so 660 should never be presented as the number of independently scored questions.

**Equal-prominence assessment:** The primary failed gates are visible in the abstract, Section 6, limitations, Table 3 and Figure 4. I found no conversion of these failed gates into positive primary verdicts. Experiment 38's adverse exploratory predictive results remain underreported.

---

## 5. ICML 2027 PDF compliance

I inspected the rendered PDF, metadata, extracted text, PDF objects, fonts and build log.

| Requirement | Observed | Verdict |
|---|---|---|
| Main body ≤8 pages | Ends on page 8 | PASS |
| Impact statement | Page 8 | PASS |
| AI disclosure | Begins page 8, continues page 9 | PASS |
| References | Pages 9–10 | PASS |
| Appendix | Pages 11–12 | PASS |
| Total pages | 12 | PASS |
| PDF author | Anonymous Authors | PASS |
| Identifying metadata or external links | None detected | PASS |
| Identifying names outside bibliography | None detected | PASS |
| Type-3 fonts | 0 | PASS |
| Embedded Type-1-only requirement | 8 CID TrueType fonts | **FAIL** |
| Stale `43/49`, `36/49`, `13/49` in PDF | 0 | PASS |
| Overfull boxes | 0 detected | PASS |
| Zero build warnings | False | FAIL |
| Figure readability | Several labels below 4 pt | NEEDS FIXES |

The AI disclosure continuation on page 9 is permitted because it is excluded from the main-body limit under the [official ICML 2027 author instructions](https://icml.cc/Conferences/2027/AuthorInstructions).

The bibliography contains ordinary third-person references to authors named Miranda. I found no identifying self-reference requiring anonymization.

The major visual problem is density. Section 6 compresses numerous distinct experimental questions, metrics and uncertainty methods into two long paragraphs. Appendix Table 3 has substantial unused space below it that could accommodate a clearer uncertainty and counterevidence ledger.

---

## 6. Recommended revision priorities

| Priority | Revision | Expected impact |
|---|---|---|
| **10/10** | Correct HellaSwag values and the universal poetry claim | Scientific accuracy |
| **10/10** | Disclose calibration-set and seed reuse | Confirmatory validity |
| **10/10** | Repair semantic verifier coverage and add negative controls | Reproducibility |
| **9/10** | Disclose A1/A3a support impossibility | Counterevidence integrity |
| **9/10** | Correct Experiment 38 interpretation and Experiment 39 interpolation disclosure | Statistical validity |
| **9/10** | Repair PDF font compliance | Submission compliance |
| **9/10** | Add batch-aware predictive baselines | Scientific competitiveness |
| **8/10** | Rewrite Section 6 and shorten the abstract | Reviewer comprehension |
| **7/10** | Recalibrate README ranking and venue probabilities | Decision quality |

## 7. Final Area Chair judgment

The paper's best contribution is stronger than its current presentation suggests. The step-plus-token law predicts held-out batch behavior on two independent pretrained-model families and survives my additional batch-aware baseline comparison. The controlled arithmetic reversals and their finite-budget boundaries are also scientifically credible.

The largest weakness is that the manuscript treats the quantity of experiments, formal proofs and verifier successes as cumulative evidence of a single unified explanation. Several of those results establish different phenomena under different estimands. The paper needs a sharper central claim with explicitly identified limitations.

The existing Experiment 30 interim evidence is useful descriptive science. Its numerical headline survives audit. Its confirmatory interpretation requires significant qualification.

**Verification record:** Both supplied verifiers passed on the original working tree, all twelve Experiment 30 pinned hashes matched, and the four Experiment 30 test assertions were exercised read-only, including isolated crossing-function checks. The full pytest runner, LaTeX rebuild, live Sherlock scheduler query and external Google Doc synchronization were not performed. All reported adversarial substitutions and supplementary numerical analyses ran in memory. No repository changes were made.

**TLDR-end:** [the-difficulty-confound: Wave 5 QA] **NEEDS MAJOR REVISION — ICML 5.5/10, 35% acceptance, TMLR 70%, Best Paper 0.05%.** The headline elasticity and all nine pending gate labels reproduce. Two reported accuracies are wrong, calibration independence is overstated, and the 87/87 verifier can pass materially false scientific statements.