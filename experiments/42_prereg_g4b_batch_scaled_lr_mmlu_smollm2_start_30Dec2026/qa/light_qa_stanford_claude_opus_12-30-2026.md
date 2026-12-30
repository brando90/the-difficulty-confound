**VERDICT: PASS_WITH_FIXES.** Light quality assurance (QA): one model, one stage, no critical findings, three major and nine minor.

The Exp 42 numbers are correct and the pre-registration was honored. But the verifier fails on the current worktree, and several documents read a "reversed step floor" into what is really a checkpoint-resolution limit.

Terms used below:
- **Exp 42 folder:** `experiments/42_prereg_g4b_batch_scaled_lr_mmlu_smollm2_start_30Dec2026/`.
- **Paper:** *The Difficulty Confound: Separating Training Exposure, Shared Structure, and Optimization Budget from Intrinsic Task Complexity*.
- **Model and metric:** LR is learning rate, `lr_star` is the learning rate the pilot selected, and NLL is next-token negative log-likelihood on MMLU (Massive Multitask Language Understanding).
- **Gates and verdicts:** G1/G2/G4a/G4b are the pre-registered gates, NE means `NOT_ESTABLISHED`, and Holm means the Holm–Bonferroni correction over the four gates.
- **Quantities:** T* is tokens-to-threshold, Δ* = 0.055 nats is the threshold, `e_B` is the slope of ln T* on ln B at α=1, `e_α` is the slope of ln T* on ln α with the sign flipped, and RMSE is root-mean-square error.

## Your direct questions

- **Did the frozen files drift from `961f1350`?** No. `PREREG.md`, `PROTOCOL.md`, `run42.py`, `analyze42.py` and `verify42.py` are byte-identical to the freeze (SHA-256 hashes match).
  - The freeze reached `origin/main` at 14:58:31 CST.
  - The first Exp 42 file appeared at 14:59:32, the pilot ran 15:00:19–15:00:44 (validation split only, seed 42000), and the gated runs finished 15:01–15:09.
  - The gated files' timestamps spread over 8 minutes, so they reflect live completion rather than a bulk copy.
- **Any number mismatch against `summary42.json`?** None.
  - I refit all 60 raw run files with my own code, which imports nothing from the repo. Point estimates match to within 2.2e-7: `e_B` = −0.0757, `e_α`(B=128) = 0.1839, G4a = −140.05%, G4b = −103.60%.
  - The per-seed values (G4b negative in 5/5 seeds), mean T* (27,850 / 20,911 / 22,459), Holm p for G2 (0.0002 = 4/20,001), the Δ* sensitivity band and the linear-crossing sensitivity all match.
  - `results.md`, the paper, both READMEs, the assessment document and the mega tech report fragment all agree with these numbers.
- **Does the paper overclaim Exp 42 as rescuing G4b?** No. `00_main.tex:233` says G4b "remains NE at −103.6% [−134.5%, −78.1%]", and `:244` says it "does not repair G4b". The overreach is elsewhere (findings 2 and 3).

## MAJOR

1. **`verify42.py` fails right now, and pytest passes only 2/3.**
   - The builder edited `CKPT_exp42.md` (Exp 42 folder) at 15:31:57, after `ARTIFACT_SHA256.json` was written at 15:16:51.
   - The manifest pins that checkpoint at `ARTIFACT_SHA256.json:78` (pinned `aa4cb703…`, actual `df46804f…`). It also pins the live `README.md` at `:4`. The other 76 pins match.
   - So "VERIFY42 PASS, 3/3 pytest" is currently false in these places:
     - Exp 42 folder: `README.md:8`, `results.md:8`
     - `experiments/README.md:61`
     - the mega tech report fragment, lines 4 and 11
     - the assessment document, line 21
   - **Fix:** regenerate the manifest after the last checkpoint edit, or better, stop pinning live documents. Then rerun the verifier and pytest.

2. **The "step floor reverses / `e_B` flips negative" reading comes from checkpoint resolution, and the documents don't disclose this.**
   - All 17 "zero-interval" crossings are at B=128:
     - α=1: 5/5
     - masked 0.5: 5/5
     - masked 0.25: 5/5
     - masked 0.125: 2/5
   - So 17 of the 20 held-out B=128 runs reach Δ* within the first optimizer step, because the first checkpoint is one step (32,768 tokens).
   - The mean B=128 α=1 T* of 22,459 tokens is 0.69 of a step, produced by linear interpolation inside step 1 (`analyze42.py:51-52`). For example, seed 42101 drops 2.352097 → 2.269024 after one step, which gives T* = 0.662 × 32,768.
   - Exp 41 SmolLM2 had 0 such crossings. The comparison "Exp 41 `e_B` 0.719 → Exp 42 −0.076" therefore sets a resolved measurement against an unresolved one.
   - **My post hoc diagnostic** (not a gate, existing data only, 2,000-draw 5-seed block bootstrap): I gave those 17 runs one full step instead of a fraction. The results:
     - `e_B` = **+0.061 [0.035, 0.099]**
     - `e_α`(B=128) = 0.016 (instead of 0.184)
     - G4b −14.3% [−28.4%, −2.3%]
     - G4a −127.1% [−163.2%, −100.2%]
   - **What this means:** the gate verdicts hold either way. But the *sign* of `e_B`, and what G2 means at B=128, depend on the sub-step interpolation. The drop from B=8 to B=32 (27,850 → 20,911 tokens) is resolved and real.
   - **Affected text:**
     - `00_main.tex:233` "the step floor reverses" and `:244` "flips e_B negative"
     - `results.md:26` and `:34`
     - the assessment document at `:9`, and `:22` "removes the step floor"
     - `README.md:26` "closed the objection … reverses the step floor"
     - `experiments/README.md:61`, and the mega tech report fragment at lines 5 and 10
   - **Fix:** keep the pre-registered verdicts. Disclose "17/20 B=128 runs cross Δ* within one step", and add the same resolution caveat to G2 at B=128.

3. **The abstract and introduction omit Exp 42's pre-registered counterevidence.**
   - The abstract (`00_main.tex:38`) and the introduction bullet (`:53`) say all 4/4 configurations pass G1 and beat the batch-blind baseline (+80.1% to +86.4%). Neither says "under fixed LR", and neither mentions Exp 42.
   - In Exp 42, the paper's step-plus-token law (Eq. 1) loses even to the batch-blind null (G4a −140.0%, still −127% in my diagnostic).
   - Exp 42 appears only in the last sentence of Section 6, the Limitations (which skip G4a) and the appendix table.
   - The repo's equal-prominence rule asks for "under fixed LR" plus one Exp 42 clause. Recheck the 8-page fit afterwards, because the AI Disclosure already ends page 8.

## MINOR

1. `test_exp42.py:68` was changed after the data: the G4b Holm-p mutation went from 1.0 to 0.0, because the observed value is already 1.0 and the old mutation did nothing. The change is harmless but undisclosed.
2. `results.md` doesn't define the RMSE cut (baseline RMSE minus Eq. 1 RMSE, divided by baseline RMSE; negative means Eq. 1 is worse), `e_B` or `e_α`, and doesn't restate the AdamW optimizer settings.
3. `results.md:7` says "~4.84 GiB". `run42.py:264` records MiB, so 4,840 MiB is 4.73 GiB.
4. The Exp 42 figure uses a y-only grid (`analyze42.py:284`) and its axis label doesn't name the split. The script is frozen, so note this in a `HOW_TO_READ_RESULTS.md` instead of editing it.
5. `README.md:26` says Exp 42 "closed" the fixed-LR objection, but only one square-root schedule on one model was tested. The assessment document's line 26 says "fails on MMLU" without naming SmolLM2-360M.
6. The README column promises "(n, CI/p)", but most rows give no interval or p-value. Ranking Exp 42 first "by acceptance value" also needs its criterion stated, since its headline gate is NE.
7. `00_main.tex:250` dropped "human oversight" from the AI Disclosure. Adding "by the authors" (two words) would restore it.
8. The paragraph title at `00_main.tex:232` lists "Exps 38, 39, 41" but the paragraph now includes Exp 42. The Exp 42 sentence also doesn't say it reuses the Exp 41 MMLU test items, which the PREREG discloses.
9. `paper_latex_and_notes/icml2027/_build/` is untracked build output and should stay unstaged.

## Claims that checked out

- **Paper build:** 12 pages, AI Disclosure on page 8 and References starting on page 9, with 0 overfull boxes, 0 undefined references and 0 Type 3 fonts.
- **Paper content:** Exp 30 is kept at the archived 21/49 with plan-level gates NE.
- **Anonymity:** authors and PDF metadata read "Anonymous Authors", self-citations are in the third person, and the figure metadata only names Matplotlib.
- **README:** the columns match exactly, and the verdict reads 5.2/10 ICML, 7.4/10 TMLR, award NO, with Exp 30 at 49/49 as the #1 blocker.
- **Reruns:** I reran these myself without writing to the repo:
  - `verify_numbers.py` passes (81/81 checks and 12/12 mutations).
  - VERIFY30 passes (21/49) and VERIFY41 passes (250/250 hashes).
  - `CLAUDE.md` and `AGENTS.md` are byte-identical.
  - `git diff --check` is clean.
  - All 170 relative links resolve.

## Fixes for the builder (not applied: this review was read-only)

- **[p 10/10] Regenerate or unpin the manifest, then rerun the verifier and pytest.** Leaving it would push a false "VERIFY42 PASS".
- **[p 9/10] Rewrite the step-floor wording and add the 17/20 disclosure and the G2 caveat.** As written it misreads a resolution limit as a result.
- **[p 8/10] Add the fixed-LR scope and an Exp 42 G4a/G4b clause to the abstract and introduction, and G4a to the Limitations.** This is required for equal prominence.
- **[p 5/10] Minors 1–9.** Cheap clarity and disclosure fixes.

These are text edits only, so the builder's own Codex session at default `high` effort is enough.

## About this review

- **Who reviewed:** Claude Code `claude-opus-5-5`. My effort setting isn't visible to me. The QA rules name `claude-fable-5-1` at max effort as the strongest tier for accepting substantive results; if that gate applies, treat this pass as advisory.
- **What I reviewed:** commit `961f1350` plus the uncommitted Wave 3 changes as of 15:33 CST. Only the checkpoint file changed during my review.
- **Nothing written to the repo:** I made no repo edits and didn't log to agent-sync, per your read-only instruction. My scratch scripts are in `/tmp/qa_exp42_review/`.
- **Rules refresh failed:** the agents-config pull failed because the local copy diverged (3 ahead, 66 behind), so I read the fetched `origin/main` rules instead.
- **Agent-sync conflict:** `~/agent-sync/coding/log.md` has unresolved merge-conflict markers. I left it untouched.
- **Time:** I gave no time estimate at the start; the review took about 21 minutes.

**TLDR-end:** [the-difficulty-confound: Wave 3 light QA] PASS_WITH_FIXES: the Exp 42 freeze holds, every number matches `summary42.json`, and the paper does not claim a G4b rescue. Before committing, fix the failing `verify42.py` manifest, qualify the "step floor reverses" claim (17 of 20 B=128 runs cross within one optimizer step), and bring Exp 42 into the abstract and introduction.
