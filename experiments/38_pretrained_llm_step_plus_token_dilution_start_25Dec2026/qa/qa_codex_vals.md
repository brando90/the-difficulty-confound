**Wave-3 QA — FAIL.** The formal mathematics passes, the numerical results reproduce, and the PDF passes the three requested formatting checks. The scientific interpretation still overreaches the evidence, particularly for Experiment 38.

Read-only audit of the current working tree, including uncommitted changes. **1 model, 1 stage.** No files modified.

## 1. Verification scorecard

| Check | Result |
|---|---|
| Lean 4.18.0 compilation | ✅ 3/3 theorems |
| Lean axioms | ✅ Only `propext`, `Quot.sound` |
| Deterministic Python tests | ✅ 4/4 |
| Experiment 37 artifact hashes | ✅ 9/9 |
| Experiment 38 artifact hashes | ✅ 73/73 |
| `verify37.py` | ✅ PASS |
| `verify38.py` | ✅ PASS |
| `verify_numbers.py` | ✅ 60/60 |
| Reported Experiment 37–38 numbers | ✅ Match JSON at displayed precision |
| Frozen Experiment 38 verdicts | ✅ All four `NOT_ESTABLISHED` |
| Strict zero-leakage certification | ⚠️ Incomplete |
| Statistical interpretation | ❌ FAIL |
| ICML main-body length | ✅ References begin on page 8 |
| Overfull `\hbox` | ✅ Zero |
| PDF anonymity | ✅ No identifying disclosure found |

The read-only environment prevented Matplotlib cache initialization. I ran the Experiment 38 numerical verifier and tests with its three plotting imports suppressed in memory. I inspected the existing PDF and matching build log without rebuilding.

## 2. Critical issues

**No critical mathematical error, fabricated numerical result, or demonstrated train/test contamination found.**

There are, however, submission-blocking Major issues.

## 3. Major issues

### M1. Experiment 37 compares different evaluation populations

- [Experiment 37/results.md, lines 18–23](experiments/37_two_batch_anchor_identifiability_start_25Dec2026/results.md#L18)
- [analyze37.py, lines 71–98](experiments/37_two_batch_anchor_identifiability_start_25Dec2026/analyze37.py#L71)
- [00_main.tex, lines 37, 51, 215, 243](paper_latex_and_notes/icml2027/00_main.tex#L215)

The advertised `M|8` improvement from −1.822 to +0.404 compares a baseline evaluated on batches 16 and 64 against an anchor evaluated exclusively on batch 64.

I independently recomputed the comparison on identical held-out batch-64 observations.

| Calibration | All four cells, n=112, log-RMSE | M\|8, n=30, log-RMSE | M\|8 log-R² |
|---|---:|---:|---:|
| Frozen batch-128 baseline | 0.449 | 0.603 | −1.809 |
| Refit batch-128, matched estimator and arms | 0.310 | 0.353 | +0.038 |
| Two-batch anchor | **0.273** | **0.278** | **+0.404** |

Lower root-mean-square error (RMSE) is better.

The improvement survives. Its magnitude is substantially smaller under controlled comparison. The matched-estimator pooled reduction is approximately **12.0%**, with an absolute log-RMSE reduction of 0.037 and a conditional 95% paired seed-bootstrap interval of [0.032, 0.043], enumerating all 27 ordered three-seed resamples.

Furthermore, the frozen baseline is incorrectly called **Tobit**. [Experiment 26/analyze26.py, lines 135–166](experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/analyze26.py#L135) implements nonlinear least squares on per-share means using `none` and `hmm` arms. Experiment 37 additionally includes `masked` observations.

The current comparison changes the estimator, training population and evaluation population simultaneously.

### M2. Experiment 38's interference conclusion is threshold-sensitive

- [analyze38.py, lines 29–45, 79–107](experiments/38_pretrained_llm_step_plus_token_dilution_start_25Dec2026/analyze38.py#L29)
- [results.md, lines 28–30](experiments/38_pretrained_llm_step_plus_token_dilution_start_25Dec2026/results.md#L28)
- [00_main.tex, lines 37, 232, 285](paper_latex_and_notes/icml2027/00_main.tex#L232)

I recomputed WikiText share elasticity at batch 32 using the existing Qwen2.5-0.5B trajectories, three seeds and four target shares per seed.

| Exploratory test threshold | Censored runs, entire grid | WikiText elasticity at B=32 |
|---|---:|---:|
| 1.500 nats | 1/63 | **1.158** |
| 1.505 nats | 0/63 | **0.985** |
| 1.510 nats | 0/63 | **0.968** |

A threshold change of just **0.005 nats** reverses the headline above-one conclusion.

The reported 1.158 is numerically correct. The interpretation that the experiment cleanly isolates active gradient interference is insufficiently supported.

### M3. Right-censoring is treated as an observed crossing

- [analyze38.py, lines 45, 110–120](experiments/38_pretrained_llm_step_plus_token_dilution_start_25Dec2026/analyze38.py#L45)
- [Affected raw trajectory, lines 2–13](experiments/38_pretrained_llm_step_plus_token_dilution_start_25Dec2026/raw/run_s38303_B32_text_a0.125.csv#L2)

The censored trajectory is precisely the influential WikiText batch-32, α=0.125 observation for seed 38303.

The analysis substitutes 524,288 tokens and subsequently treats that value as an exact crossing in ordinary least squares and RMSE calculations.

That observation establishes a lower bound. The reported exploratory estimates are consequently cap-imputed estimates, and their intervals omit censoring uncertainty.

### M4. Frozen failures are disclosed, but the abstract oversells exploratory evidence

- [PROTOCOL.md, lines 25–30](experiments/38_pretrained_llm_step_plus_token_dilution_start_25Dec2026/PROTOCOL.md#L25)
- [summary38.json, lines 20–29](experiments/38_pretrained_llm_step_plus_token_dilution_start_25Dec2026/summary38.json#L20)
- [00_main.tex, lines 37, 232, 285](paper_latex_and_notes/icml2027/00_main.tex#L37)

All 63 frozen runs genuinely fail to reach 0.70 nats. The minimum observed test negative log-likelihood across the entire grid was **1.408124 nats**.

The body and appendix correctly retain G1–G4 as `NOT_ESTABLISHED`. The abstract nevertheless presents the exploratory mechanism as established without explicitly identifying the replacement thresholds.

The manuscript also omits important predictive counterevidence.

| Exploratory held-out B=32 | Masked RMSE reduction | WikiText RMSE reduction |
|---|---:|---:|
| Test ≤1.50 | +16.7% [−2.0%, +27.7%] | −26.0% [−35.0%, −17.5%] |
| Validation ≤0.72 | −3.8% [−8.6%, −1.0%] | −66.3% [−111.9%, −41.9%] |

These are 95% three-seed bootstrap intervals with 20,000 draws. Positive means improvement over the token-only law.

**Neither exploratory masked comparison meets the frozen G4 criterion.** The paper's strongest real-model predictive claim remains unestablished.

### M5. Zero leakage is asserted more strongly than verified

- [run38.py, lines 45–82, 135–147, 197–201, 235–246](experiments/38_pretrained_llm_step_plus_token_dilution_start_25Dec2026/run38.py#L45)
- [test_exp38.py, lines 31–37](experiments/38_pretrained_llm_step_plus_token_dilution_start_25Dec2026/test_exp38.py#L31)

The declared dataset indices and pilot/gated seeds are disjoint. All 63 gated trajectories reach the cap, so test-dependent early stopping did not affect these runs.

However:

- Pilot execution evaluates test loss before protocol freezing.
- Early stopping explicitly consults test loss.
- Cached packed datasets are reused without validating dataset or tokenizer fingerprints.
- The test suite checks integer target counts and seed disjointness, without checking actual data overlap.

I found no demonstrated contamination. The claim that pilot threshold selection occurred without inspecting test outcomes cannot be independently certified from these artifacts.

### M6. Independent verification is overstated

- [verify37.py, lines 34–92](experiments/37_two_batch_anchor_identifiability_start_25Dec2026/verify37.py#L34)
- [verify38.py, lines 12–37](experiments/38_pretrained_llm_step_plus_token_dilution_start_25Dec2026/verify38.py#L12)
- [analyze38.py, lines 161–167](experiments/38_pretrained_llm_step_plus_token_dilution_start_25Dec2026/analyze38.py#L161)
- [verify_numbers.py, lines 23–27, 97–108, 117–135](paper_latex_and_notes/icml2027/verify_numbers.py#L23)

`verify37.py` omits confidence-interval checks promised by its protocol. I independently reproduced those intervals.

`verify38.py` calls the original analysis implementation. Both scripts infer frozen censoring from final losses, which can miss earlier crossings. The frozen gate labels are hardcoded.

`verify_numbers.py` searches for numerical substrings anywhere in the manuscript. It cannot guarantee correct attribution, signs, denominators, interval endpoints or complete gate reporting.

The current values pass. These checks would miss material future regressions.

## 4. Minor issues

| Location | Finding |
|---|---|
| [IdentifiabilityLaw.lean:185–202](experiments/37_two_batch_anchor_identifiability_start_25Dec2026/lean/IdentifiabilityLaw.lean#L185) | Theorems correctly prove algebraic sensitivity and identification. They do not establish noisy-estimator stability or guarantee successful two-batch calibration. |
| [Experiment 37/results.md:14–23](experiments/37_two_batch_anchor_identifiability_start_25Dec2026/results.md#L14) | Confidence intervals are advertised but omitted from the table. Unescaped vertical bars in `M\|8` also risk malformed Markdown. |
| [run38.py:23–26, 196–199](experiments/38_pretrained_llm_step_plus_token_dilution_start_25Dec2026/run38.py#L196) | All 21 batch-64 trajectories duplicate the 16,384-token checkpoint. No numerical effect detected. |
| [analyze38.py:122](experiments/38_pretrained_llm_step_plus_token_dilution_start_25Dec2026/analyze38.py#L122) | Three independent seeds give only ten distinct unordered bootstrap compositions. Twenty thousand draws provide limited inferential resolution. |
| [00_main.tex:225–229, 286](paper_latex_and_notes/icml2027/00_main.tex#L225) | The manuscript says 6/49 complete and 43 queued. The [current checkpoint:5–10](experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/CKPT_exp30.md#L5) records 9/49 complete and one running. |
| [00_main.tex:234–249](paper_latex_and_notes/icml2027/00_main.tex#L234) | The Impact Statement is a paragraph inside Discussion. ICML requests a separate section. |

## 5. ICML 2027 compliance

The [submission PDF](paper_latex_and_notes/icml2027/00_main_icml2027.pdf) passes the three requested checks.

| Requirement | Observed | Verdict |
|---|---|---|
| Main body ≤8 pages | References start on page 8 | PASS |
| Zero Overfull `\hbox` | 0 in corresponding build log | PASS |
| Double-blind anonymity | Anonymous author metadata, no identifying text outside bibliography, no embedded files or external URLs | PASS |
| AI Disclosure Statement | Present before References | PASS |
| Separate Impact Statement | Embedded paragraph | Minor deviation |

The official [ICML 2027 Author Instructions](https://icml.cc/Conferences/2027/AuthorInstructions) and [Call for Papers](https://icml.cc/Conferences/2027/CallForPapers) support these requirements. The PDF contains 11 pages total, including references and appendix.

## 6. Brutally honest readiness assessment

| Dimension | Rating |
|---|---:|
| Mathematical correctness | 9/10 |
| Numerical reproducibility | 8/10 |
| Statistical rigor | 5/10 |
| Scientific claim calibration | 4/10 |
| Novelty and potential significance | 7/10 |
| Narrative coherence | 5/10 |
| **ICML 2027 acceptance readiness** | **5/10 — Borderline reject** |
| **Best-Paper Award readiness** | **2/10** |

The controlled exposure reversals and formal identifiability results are credible strengths. The manuscript attempts to establish too many mechanisms simultaneously. Its most ambitious pretrained-model conclusion rests on a completely censored prospective experiment and a threshold-sensitive exploratory analysis.

The decisive improvement would be a fresh, prospectively frozen pretrained-model replication with an independently calibrated reachable threshold, matched training arms, censoring-aware estimation and successful held-out predictive gates.

The present evidence supports a substantial paper about exposure-dependent difficulty. It does not yet justify the manuscript's strongest claims of mechanistic generality.

**TLDR-end:** [the-difficulty-confound: Wave-3 QA] **FAIL — 0 Critical, 6 Major, 6 Minor. ICML acceptance readiness 5/10. Best-Paper readiness 2/10.**