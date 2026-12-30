# Checkpoint: Experiment 42

- **Updated:** 12-30-2026 15:43 CST
- **Freeze:** `961f1350` on `origin/main` before any Exp 42 score.
- **Pilot:** `lr_star=1e-4` from `cal_val` (`3e-5/1e-4/3e-4` → `2.3067/2.1964/2.2224`).
- **Gated:** `60/60` DONE on `mercury2` GPUs `0–9`; GPUs verified free (`nvidia-smi` 0% / 1 MiB).
- **Verdict:** G4b `NOT_ESTABLISHED` `-103.6% [-134.5%, -78.1%]`; G1 `e_B=-0.076` `NOT_ESTABLISHED`; G2 `SUPPORTED`; G4a `NOT_ESTABLISHED`.
- **Paper:** ICML 2027 PDF rebuilt; `verify_numbers.py` PASS (81/81 + 12/12 mutations); AI Disclosure on page 8; References start page 9.
- **Light QA:** `1 model, 1 stage` via `stanford-claude` `claude-opus-5-5` max (`claude-fable-5-1` blocked: usage credits). Verdict `PASS_WITH_FIXES`. Applied: rehash live docs; disclose `17/20` `B=128` first-step crossings; add Exp 42 to abstract/intro; `HOW_TO_READ_RESULTS.md`. Frozen analysis files unchanged.
- **Next harvest (Exp 30):** P s0 DONE on Sherlock (`22/49` cluster; `P_s0_summary.json` host `sh04-01n01`, H100, `39976960` tokens, manifest SHA `16863432…`; DONE SHA `017bb7b78ec4ff449d7142a4de9acf8fd0a16cefb2e515e7f3bbf2efc303a983`). `metrics.jsonl` download failed (`sherlockctl get` exit 75; wait `52840588831` log not found). Archived receipt remains `21/49`. Remaining queued: `57067274_[44-45,47-48]` and `57067278_[7-8,15-35]`. Next command: `sherlockctl get /scratch/users/brando9/tdc_gpu/runs/runs/qwen2.5-0.5b__poetry1__T610x32x2048__lr5e-06__s0/metrics.jsonl /tmp/tdc_exp30_harvest/P_s0_metrics.jsonl`. Wave 3 stopped polling at Minute 45.
