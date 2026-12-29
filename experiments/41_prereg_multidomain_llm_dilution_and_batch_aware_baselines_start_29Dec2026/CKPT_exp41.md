# CKPT: Experiment 41 (Cross-Domain `MMLU` Multi-Family Pretrained-LLM Dilution & Batch-Aware Baselines)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/41_prereg_multidomain_llm_dilution_and_batch_aware_baselines_start_29Dec2026/CKPT_exp41.md>

**As of:** 12-29-2026 14:35 CST — **COMPLETE (`210/210` runs verified, `VERIFY41 PASS`, `2/2` `pytest`, GPUs & `/tmp/tdc_exp41` freed)**.

- **Pre-registration freeze commit (before any gated run):** `eb8a48ed` (`PREREG.md`, `PROTOCOL.md`, `run41.py`, `analyze41.py`, `verify41.py`, `test_exp41.py`).
- **Execution:** SNAP `skampere2` NVIDIA H200 GPUs `2` (`SmolLM2-360M`, `105/105`, peak `17.8 GB`), `3` (`Qwen3-0.6B-Base` seed `41105`, `21/21`, peak `19.6 GB`), and `4` (`Qwen3-0.6B-Base` seeds `41101..41104`, `84/84`, peak `19.6 GB`); wall-clock `1h38m`; `$0.00` paid API spend; `/tmp/tdc_exp41` removed and `0` leftover processes verified.
- **Outcome (`0/105` and `0/105` censored; `0` zero-interval crossings; Holm-Bonferroni `m=6`):**
  - `Qwen/Qwen3-0.6B-Base`: **`5/6 SUPPORTED`** (`G1` `0.670`, `G2` `0.272`, `G3` `+0.227`, `G4a` `+81.1%`, `G5` `+0.577`, all `p_Holm=0.0003`); `G4b` vs. 2D power law `NOT_ESTABLISHED` (`+19.8% [-75.9%, +61.5%]`).
  - `HuggingFaceTB/SmolLM2-360M`: **`4/6 SUPPORTED`** (`G1` `0.719`, `G2` `0.245`, `G4a` `+80.1%`, `G5` `+0.523`, all `p_Holm=0.0003`); `G3` (`+0.073`, `NE`) and `G4b` vs. 2D power law (`-149.6% [-502.2%, -18.6%]`, `NE` — 2D power law wins!) retained with equal prominence.
