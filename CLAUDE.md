# Project: brando90/the-difficulty-confound

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/AGENTS.md>

**TLDR:** Standalone research repository investigating how much measured AI task difficulty is explained by training exposure versus intrinsic complexity and shared structure. Prefer numbered, dated experiment folders directly on `main` over branches, PRs, or GitHub issues; preserve existing experiment paths and SHA-256 receipts; retain all `NOT_ESTABLISHED` / counterevidence gates; and follow Brando's shared `agents-config` standards. `AGENTS.md` and `CLAUDE.md` are byte-identical.

## Start here

At each new non-trivial task, refresh and read the home-level index `~/agents-config/INDEX_RULES.md`, and follow its triggered rules:

```bash
if [ -d "$HOME/agents-config/.git" ]; then git -C "$HOME/agents-config" pull --ff-only
else git clone https://github.com/brando90/agents-config.git "$HOME/agents-config"; fi
```

If offline, read <https://raw.githubusercontent.com/brando90/agents-config/main/INDEX_RULES.md>. Also read `~/agent-sync/PRIORITIES.md`, `~/agent-sync/coding/STATE.md`, and the last 20 lines of `~/agent-sync/coding/log.md` at task start, and append one log line (plus update `coding/STATE.md` if state changed) at task end.

## 1. Repository identity and layout (Brando, 11-29-2026; updated 12-23-2026)

- **Standalone repository:** `origin` is `brando90/the-difficulty-confound` (<https://github.com/brando90/the-difficulty-confound>, not a fork). Single `main` branch.
- **Active research tracks:**
  - **Exact 3-digit addition & TMLR series:** [experiments/archive/](experiments/archive/README.md) (`01_*`–`11_*`), with the TMLR manuscript draft in [paper_latex_and_notes/tmlr/](paper_latex_and_notes/tmlr/) and the archived second-look audit in [SECOND_LOOK_AUDIT_ISSUE_08.md](experiments/archive/SECOND_LOOK_AUDIT_ISSUE_08.md).
  - **Complexity-versus-alignment & shared-structure series:** top-level `experiments/11_*`–`29_*` and `experiments/31_*`–`34_*` (number `30_` is reserved for the planned real-LLM `g2`/`g3` study) plus [experiments/archive/16_carry_alignment_crossed_arithmetic/](experiments/archive/16_carry_alignment_crossed_arithmetic/), indexed in [experiments/README.md](experiments/README.md).
  - **Real-LLM GPU plans:** [experiments/gpu/](experiments/gpu/README.md) (`g1` hard-to-easy, `g2` cross-domain, `g3` LLM elasticity).
- **Numbering note:** `experiments/archive/11_transformer_calibrated_pretraining_horizon/` (addition series) and `experiments/11_dfa_exact_complexity_vs_alignment/` (complexity-vs-alignment series) are separate series that both carry number `11` on disk and do not overlap. Preserve both paths.
- **Path stability (never break live imports or freeze hashes):** Existing folders (`experiments/archive/01_*`–`16_*`, `experiments/11_*`–`29_*`, `experiments/31_*`–`34_*`, `experiments/gpu/`) keep their established paths because downstream scripts import them by path (for example, Exp 25 imports Exp 24 and Exp 13; Exp 24 imports Exp 13; Exp 23 imports Exp 13 and Exp 17; Expts 19–20 import Exp 11; Exp 16 imports Expts 06, 08, 11, and 12; Expts 03–11 import Exp 02) and `ARTIFACT_SHA256.json` / frozen `PROTOCOL.md` receipts pin them. Never rename or move an existing experiment folder without grepping all live imports and checking freeze hashes first.

## 2. Research workflow: numbered dated experiment folders straight to `main`

- **Directory & naming convention:** Put every **new** experiment in `experiments/NN_<descriptive_setup>_start_<DDMonYYYY>/` (next free two-digit number is **`35_`**, plain setup-descriptive name, local `America/Los_Angeles` `<DDMonYYYY>` date per `~/agents-config/rules/research.md` Trigger Rule 88 and `skills/experiment-dates`). Number **`30_`** is reserved for the planned real-LLM `g2`/`g3` study and has no folder yet. Put unstarted proposals in `experiments/ideas/<descriptive_setup>/` (no `_start_`/`_end_`).
- **Archiving rule:** Move newly completed experiments to `experiments/archive/NN_<descriptive_setup>_start_<DDMonYYYY>_end_<DDMonYYYY>/` in the same commit as the final verdict **only after** grepping `experiments/`, `src/`, tests, and `paper_latex_and_notes/` to verify no live experiment or script imports code or data from that path; if downstream experiments depend on it, keep it at top level and document the live dependency in its `README.md`.
- **Keep data and code together:** Put each experiment's `README.md` (question, hypothesis, decision criterion), `PROTOCOL.md`, prompts, scripts, manifests, configs, `CKPT_*.md`, logs, results, `ARTIFACT_SHA256.json`, and `results.md` / `RESULTS_*.md` under its `experiments/NN_.../` folder. Update [experiments/README.md](experiments/README.md) (and [experiments/archive/README.md](experiments/archive/README.md) if archived) in the same commit as any new or moved folder; `git log --follow` is the date authority.
- **Merge with `main` by default; prefer numbered experiment folders over branches:** Commit and push every study straight to `origin/main` inside its own `experiments/NN_<descriptive_setup>_start_<DDMonYYYY>/` folder. Do not create branches, PRs, or GitHub issues as substitutes for experiment folders. If any non-`main` branch turns up locally or on `origin`, inspect its diff against `main` so no unique work is lost, merge it into `main` by default (no force-push; use `git merge -s ours` only after verifying all contents are already landed/superseded on `main`), push `main` to `origin`, and delete the merged branch so only `main` remains on `origin`. If two efforts pick the same number, keep the one already on `main` and renumber the new folder to the next free number.
- **Explicit pathspecs & no `.gitignore` edits:** Always stage with explicit pathspecs (`git add -- <files>`), never `git add -A`. Do not edit root `.gitignore` unless Brando explicitly asks. Credentials, API keys, `.env`, and private secrets never enter Git.

## 3. Scientific and empirical research standards

- **Pre-registration & leak-free splits:** Freeze and commit `PROTOCOL.md` (locked scientific question, hypotheses, primary & secondary metrics, fit/held-out splits, functional forms, numerical gates, budget cap) **before** measured runs. Disclose any calibration pilot before gated runs and never reuse pilot seeds in gated runs. Use `train` / `validation` / `test` splits only (never "dev set") with zero train/eval overlap.
- **Retain all counterevidence:** Report `NOT_ESTABLISHED` and `NOT_SUPPORTED` gates with the same prominence as `SUPPORTED` gates. Never drop outlier seeds, right-censored runs, or invalid forecasts.
- **Uncertainty & replay verification:** Compute 95% confidence intervals via paired seed-block or two-stage cluster bootstrap (`20,000` draws in this repository's frozen protocols; `>= 1,000` minimum), never treating items or checkpoints within a seed as independent. Verify independent second-fitter agreement, replay-check saved checkpoints (`verify*.py`), and commit `ARTIFACT_SHA256.json`.
- **Proofs & mathematical claims (Lean 4 + deterministic `pytest`):** Every formal mathematical claim stated as a theorem or lemma is machine-checked in Lean 4 (pinned toolchain, zero `sorry`, zero custom axioms, `#print axioms` showing only `propext`, `Classical.choice`, `Quot.sound`, compiler output saved; use `lake exe cache get`, never rebuild Mathlib) alongside a deterministic seeded `pytest` numerical check (exact fractions where rational, claimed-false cases tested as failing cases, identical output across runs). Label anything not Lean-checked explicitly (`"numerically checked, Lean pending"`, `"analytical"`, or `"cited"`).
- **Research precision:** Read every setting, definition, number, and citation from committed scripts, configs, or JSON receipts before writing it; never fabricate numbers or citations. Do not edit frozen `PROTOCOL.md`, `ARTIFACT_SHA256.json`-pinned files, or frozen result tables retroactively.

## 4. Result clarity, plots, live `results.md`, companion Google Docs, and reporting

- **Every reported number, table, plot, and caption** must state:
  1. **Data & split:** `train`, `validation`, or held-out `test`, exact `n`, and prior exposure (label in-sample numbers explicitly).
  2. **Metric:** name, one-line definition, range/units, better direction, and baseline/reference scale; spell out acronyms on first use.
  3. **Difference order in words:** always subtract the same metric on the same data and state the subtraction order and sign meaning in words.
  4. **Uncertainty:** interval type and level, resampling unit, and bootstrap draws.
  5. **Model, effort, harness & compute:** exact model/architecture, optimizer/budget/learning rate, harness (`single-call LLM` vs coding/agent harness where applicable), and hardware/seed details.
- **Plots & result docs:** Always call `ax.grid(True)` on every new or regenerated Matplotlib data subplot (major gridlines, faint minor on log axes); label axes with metric, split, and difference order. Never rewrite frozen result files; add `HOW_TO_READ_RESULTS.md` when clarifying frozen results.
- **Live `results.md`, checkpoints, Google Docs & mega tech report (Trigger Rules 37, 44, 92, 93):** Keep `results.md` / `RESULTS_*.md` and `CKPT_*.md` live; mirror finished experiment results to one dated Google Doc (Rule 92) and add one `.tex` fragment per new result + rebuild `mega_tech_report.pdf` (Rule 93).
- **Replies:** Keep replies short and results-first, suggest model + effort + harness with hand-offs, and end with `TLDR-end: [the-difficulty-confound: <task>] ...`.

## 5. Verification, opt-in QA, and hardware

- **Deterministic checks (always mandatory before pushing):** Run relevant experiment `pytest` / `test_*.py` suites, verify `ARTIFACT_SHA256.json` for touched/merged experiments, run `cmp -s CLAUDE.md AGENTS.md`, verify local Markdown links resolve on edited docs, and check `git diff --check`.
- **Model-reviewer QA is explicit opt-in only (Hard Rule 3):** Run `light qa` (1 model, 1 stage), `mid qa` (2 sequential stages stepping up a tier or fresh ultra-critical pass), or `mega qa` (3 sequential cross-company stages) only when Brando asks. No repo hook may auto-trigger QA on push.
- **SNAP / Sherlock / FarmShare GPUs:** Follow `~/agents-config/machine/snap.md`, clean up zombie processes, and verify GPUs are freed (`nvidia-smi`) after completion.

## 6. Related repositories

Keep claims and terminology consistent across related repositories and cross-link rather than duplicate:
- `brando90/agents-config`
- `brando90/agent-sync`
- `madanva/alignment-scaling-laws`
- `brando90/rl-4-code-verification`
- `brando90/veribench`
- `brando90/trustworthy-theorem-judges`
