## **Overall Verdict**

**FAIL — substantive statistical and claim-scope corrections are needed.** Artifact consistency is strong. No repository files were changed.

Verified:

- **Experiment 30:** 21/49 registry entries comprise 20 trained runs plus the untrained baseline; 1,247 metric rows. All requested three-seed readouts reproduce: A1 −1.42 percentage points, A2 +3.18, A3a −0.30, A3b +12.69, complexity multiplier \(M_K=2.583\), and target-share elasticity \(e_\alpha=0.271\). Pilot learning-rate conditioning is disclosed; all nine official gates remain `NOT_ESTABLISHED_PENDING_28_OF_49`.
- **Experiment 41:** All 210 trajectories reach 524,288 tokens with the prescribed checkpoints, seeds, and learning rates. Crossings, Tobit estimates, bootstrap outputs, sensitivity analyses, and programmed gate decisions reproduce. G4b correctly remains `NOT_ESTABLISHED` for both models: **+19.8% [−75.9%, +61.5%]** and **−149.6% [−502.2%, −18.6%]**, using the specified 20,000-draw five-seed bootstrap.
- **Pre-registration:** `eb8a48ed` precedes `b37bb1b8`; the protocol, runner, analysis, and verifier are unchanged between them. This establishes commit ordering; retained artifacts do not independently establish the actual first execution timestamp.
- **Checks:** 236/236 pinned-file hashes, 7/7 tests, and 80 positive plus 12 negative manuscript checks pass. Unused plotting imports were disabled **in memory** because Matplotlib attempted cache writes.
- **PDF:** 12 total pages; main text, Impact Statement, and Artificial Intelligence Disclosure finish on page 8; References begin on page 9; 52/52 font entries are embedded Type-1. No identifying body text, metadata, or external hyperlinks were detected. The requested page boundary passes; the disclosures are actually excluded from the official page limit. [ICML instructions](https://icml.cc/Conferences/2027/AuthorInstructions)
- Both indexes and the compiled technical report preserve the principal numbers and negative gates.

## **CRITICAL Issues**

None established.

## **MAJOR Issues**

1. **The significance calibration is not justified by the cited correction.**  
   [analyze41.py:254](/Users/brandomiranda/the-difficulty-confound/experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/analyze41.py:254), [analyze41.py:271](/Users/brandomiranda/the-difficulty-confound/experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/analyze41.py:271).  
   The code counts violations in an **uncentered empirical bootstrap**, without constructing a null distribution or establishing its calibration. For Qwen’s small-batch amplification gate, every possible seed-resampled mean is positive; consequently, `0.0003` is the adjusted simulation floor, \(6/20001\). More bootstrap draws would make that floor smaller without adding observations. Holm’s arithmetic is correct, but its false-positive guarantee requires valid input p-values. The [Phipson–Smyth result](https://gksmyth.github.io/pubs/PermPValuesPreprint.pdf) does not itself validate this construction. The effect estimates may survive a defensible analysis; the advertised significance guarantee is presently unsupported.

2. **The “independent verifier” does not verify important inferential outputs.**  
   [verify41.py:110](/Users/brandomiranda/the-difficulty-confound/experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/verify41.py:110).  
   Its Holm check only requires adjusted values to exceed raw values. It does not independently recompute confidence intervals, bootstrap p-values, or gate decisions. In-memory adversarial mutations replacing an interval with `[-99,99]`, changing failed gates to `SUPPORTED`, and setting every adjusted p-value to 1 **all passed** `indep_verify`. I separately reproduced the current outputs, so this is a verification-coverage defect, not evidence that the stored values are wrong.

3. **“Exact law” and “proofs” overstate the empirical result.**  
   [00_main.tex:69](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_main.tex:69), [results.md:40](/Users/brandomiranda/the-difficulty-confound/experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/results.md:40).  
   The manuscript claims an “exact” dilution law, while line 105 correctly says Lean verifies algebraic consequences of an **assumed** law. The results document calls empirical gate successes “proofs.” Neither wording is defensible given the heuristic derivation and prospective failure against the batch-aware comparator. The negative G4b results are honestly reported, but these stronger statements contradict that restraint.

4. **The completed complexity contrast does not isolate intrinsic complexity.**  
   [00_main.tex:238](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_main.tex:238), [results.md:46](/Users/brandomiranda/the-difficulty-confound/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/results.md:46).  
   \(M_K=2.583\) compares different domains, different pretraining familiarity, and different half-gain thresholds—approximately 0.0328 versus 0.0121 bits/byte. The frozen C1 criterion passes, but this does not identify a causal intrinsic-complexity multiplier. The original [plan’s validity discussion:80](/Users/brandomiranda/the-difficulty-confound/experiments/gpu/g3_llm_complexity_vs_alignment_elasticity/PLAN.md:80) explicitly acknowledges these confounds; the manuscript’s concluding interpretation needs the same qualification.

5. **Cross-domain “invariance” exceeds the experimental design.**  
   [results.md:39](/Users/brandomiranda/the-difficulty-confound/experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/results.md:39), [00_main.tex:233](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_main.tex:233).  
   These are four model–domain configurations, not a crossed four-model/two-domain study. Model family, scale, and domain change together. Moreover, Massive Multitask Language Understanding (MMLU) evaluation measures **full-text next-token loss on 128 packed chunks**, not multiple-choice accuracy or demonstrated coverage of every subject. Five training seeds quantify variability conditional on that fixed slice. The evidence supports consistency across tested configurations; “invariance” and broad benchmark-level implications require narrower wording.

## **MINOR Issues**

- **Test-loading and denominator wording are inaccurate.**  
  [PREREG.md:25](/Users/brandomiranda/the-difficulty-confound/experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/PREREG.md:25) says test data are never loaded during pilot mode, but [run41.py:114](/Users/brandomiranda/the-difficulty-confound/experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/run41.py:114) loads them and line 152 packs them during cache construction. Pilot **evaluation** correctly uses validation only; this is not demonstrated test-score leakage. [results.md:11](/Users/brandomiranda/the-difficulty-confound/experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/results.md:11) gives 14,042 items, while [raw metadata:12](/Users/brandomiranda/the-difficulty-confound/experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/raw/data_meta_qwen3_06b.json:12) records **14,015 after filtering**. Zero overlap is supported by construction and metadata, not independently reconstructed from retained item identities.

- **“Does not forget” converts an unresolved result into an absence claim.**  
  [results.md:38](/Users/brandomiranda/the-difficulty-confound/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/results.md:38).  
  A3a is correctly `UNRESOLVED`; its three-seed interval is **[−4.33, +3.72] percentage points**. That does not establish absence of forgetting.

- **Repetition and censoring denominators need correction.**  
  [results.md:29](/Users/brandomiranda/the-difficulty-confound/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/results.md:29) says `15×`; the nominal budget/cap ratio is **15.990784**, approximately 16 passes, consistent with the original plan. At [line 43](/Users/brandomiranda/the-difficulty-confound/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/results.md:43), `0/14 censored` includes the untrained baseline: there are **13 trained trajectories** with crossing outcomes.

- **Minor index/provenance defects remain.**  
  [README.md:41](/Users/brandomiranda/the-difficulty-confound/README.md:41) ranks impact 8.4 above two 8.5 entries despite claiming descending order. The frozen [Experiment 30 protocol:44](/Users/brandomiranda/the-difficulty-confound/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/PROTOCOL.md:44) links a missing `metrics_18of49.tar.xz`; an immutable historical link would preserve the frozen record.

- **The anonymous registration draft needs temporal qualification.**  
  [PREREG.md:63](/Users/brandomiranda/the-difficulty-confound/experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/PREREG.md:63).  
  The form’s **“Yes”** answer is appropriate. The paste block is anonymous, but depositing it now would be a retrospective public copy of an earlier Git freeze—not a new prospective registration. Its blanket independence wording should retain Experiment 30’s pilot exception. Public pre-registration is optional under the [actual policy](https://blog.icml.cc/2026/12/28/introducing-protections-against-p-hacking-and-llm-based-p-hacking/).

## **Independent Honest ICML 2027 / TMLR / Award Calibration**

These are subjective judgments, not statistically calibrated forecasts. Split-paper estimates assume focused rewriting and correction of the issues above, without assuming favorable future experiments.

| Submission | Independent score | Estimated probability |
|---|---:|---:|
| Unified International Conference on Machine Learning (ICML) 2027 submission, current draft | **5/10** | **25–40% acceptance** |
| Focused ICML Track B, including relevant language-model evidence | **6/10** | **40–60% acceptance** |
| Separate Transactions on Machine Learning Research (TMLR) Track A paper | **7/10** | **65–80% eventual acceptance** |
| ICML Best/Outstanding Paper Award | **2/10 competitiveness** | **0.05–0.2%**, unconditional on acceptance |

The [existing assessment:30](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/HONEST_ICML2027_AND_AWARD_ASSESSMENT_12-29-2026.md:30) is **overly optimistic**, especially its 72–82% split-paper forecast and 8.8/10 empirical-rigor rating. Its recognition of narrative overload, failed baselines, and low award prospects is sound. TMLR is a better fit because its criteria emphasize supported claims and clear, useful findings rather than novelty alone. [TMLR criteria](https://jmlr.org/tmlr/acceptance-criteria.html)

The two remaining weaknesses most likely to sink ICML are:

1. **An insufficiently established mechanism:** questionable significance calibration, confounded generalization claims, and failure against the strongest prospective comparator.
2. **An unclear central contribution:** three research narratives compressed into eight pages, with algebraic formalization and numerous gate outcomes obscuring the practical scientific advance.

**TLDR-end:** [the-difficulty-confound: Wave 2 audit] FAIL for inference and claim scope; recorded numbers, negative gates, hashes, and requested PDF layout largely check out. No files changed.