OpenAI Codex v0.180.0
--------
workdir: /Users/brandomiranda/the-difficulty-confound
model: gpt-6-astra
provider: openai
approval: never
sandbox: read-only
reasoning effort: high
reasoning summaries: none
session id: 01a2af0a-14c1-7580-b051-328682b6ccca
--------
user
Read-only opposite-family QA audit of brando90/the-difficulty-confound. Inspect:
1. experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/ (PROTOCOL.md, run35.py, analyze35.py, verify35.py, summary35.json, results.md, ARTIFACT_SHA256.json)
2. Additive errata in experiments/31_*/HOW_TO_READ_RESULTS.md + tests/test_g6a_lean_identity.py, experiments/32_*/HOW_TO_READ_RESULTS.md + verify32_per_width.py, experiments/34_*/HOW_TO_READ_RESULTS.md + check_seed_diff34.py
3. experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/CKPT_exp30.md
4. paper_latex_and_notes/tmlr/04_ranking_reversals.tex, 08_limitations.tex, paper_latex_and_notes/icml2027/00_main.tex + verify_numbers.py, and paper_latex_and_notes/mega_tech_report/results/35_width_budget_carry_and_transformer.tex.
Return:
(A) Verdict: PASS / PASS WITH FIXES / FAIL with exact counts (Critical, Major, Minor) and concrete line-level findings (check every number against JSON/CSV!).
(B) Brutally honest ICML 2027 readiness & ICML Award-Paper assessment of the whole project right now. Keep concise.
codex
**TLDR-start:** [the-difficulty-confound: read-only QA audit] I’ll check the specified artifacts and manuscript claims against their JSON/CSV sources, then report severity counts and a candid ICML readiness assessment. I’m using the QA and evidence-verification skills for this audit.
exec
/bin/zsh -lc "pwd && rg --files -g 'AGENTS.md' -g 'README.md' -g 'summary35.json' -g '*35*' -g 'verify_numbers.py' | head -80" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 230ms:
/Users/brandomiranda/the-difficulty-confound
AGENTS.md
README.md
slides/phd_defense_style_11-29-2026/README.md
paper_latex_and_notes/icml2027/verify_numbers.py
paper_latex_and_notes/tmlr/README.md
paper_latex_and_notes/mega_tech_report/results/35_width_budget_carry_and_transformer.tex
experiments/14_task2vec_vs_exact_complexity/README.md
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/test_exp35.py
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/README.md
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/run35.py
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/README.md
experiments/gpu/README.md
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/exp35_width_budget_trajectories.png
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/exp35_width_budget_trajectories.pdf
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/summary35.json
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/CKPT_exp35.md
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/analyze35.py
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/verify35.py
experiments/22_shared_structure_real_data/README.md
experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/README.md
experiments/22b_vision_longer_more_splits/README.md
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/README.md
experiments/12_dsl_shortest_program_complexity_vs_alignment/README.md
experiments/ideas/predictability_bridge/README.md
experiments/ideas/complexity_vs_alignment/README.md
experiments/25_alpha_elasticity_diagnosis/README.md
experiments/README.md
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/seeds3/README.md
experiments/27_exp25_step_law_and_lr_edge_reanalysis_start_01Dec2026/README.md
experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/README.md
experiments/15_alignment_alpha_recovery/README.md
experiments/18_vision_cnn_complexity_vs_alignment/README.md
experiments/13_ginc_hmm_complexity_vs_alignment/launch/README.md
experiments/18_vision_cnn_complexity_vs_alignment/launch/README.md
experiments/23_exp13_full_training_8seeds/README.md
experiments/21_dfa_lstm_low_alpha_long_budget/README.md
experiments/24_similarity_alignment_complexity/README.md
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_pilot/README.md
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/README.md
experiments/archive/03_answer_matched_alignment/README.md
experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/README.md
experiments/20_dfa_lstm_complexity_vs_alignment/README.md
experiments/13_ginc_hmm_complexity_vs_alignment/README.md
experiments/13_ginc_hmm_complexity_vs_alignment/AT1346_censoring_reanalysis/README.md
experiments/11_dfa_exact_complexity_vs_alignment/README.md
experiments/33_overnight_g1_seeds12_and_paper_arxiv_edits_start_13Dec2026/README.md
experiments/19_dfa_transformer_gpu_converged/README.md
experiments/17_ginc_disjoint_support_and_hard_to_easy/README.md
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/README.md
experiments/archive/README.md
experiments/archive/16_carry_alignment_crossed_arithmetic/README.md
experiments/archive/16_carry_alignment_crossed_arithmetic/launch/README.md
experiments/archive/09_headroom_bounded_rlvr_utility_law/README.md
experiments/archive/11_transformer_calibrated_pretraining_horizon/README.md
experiments/archive/07_prequential_mdl_and_length_transfer/README.md
experiments/archive/10_autoregressive_transformer_replication/README.md
experiments/32_main_hypothesis_pooled_verdict_start_13Dec2026/README.md
experiments/archive/05_pretraining_history_and_retention/README.md
experiments/archive/01_fixed_width_addition_exposure/README.md
experiments/archive/06_compositional_carry_marginal_matched/README.md
experiments/archive/02_heldout_exposure_difficulty_laws/README.md
experiments/archive/02_heldout_exposure_difficulty_laws/expt_v1/public_math/README.md
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/test_3505_384_0.50_1000.npz
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/model_3505_384_0.20.pt
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/calibration_3505_384_0.80_1000.npz
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/test_3505_96_0.20_3000.npz
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/calibration_3505_64_0.80_1000.npz
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/calibration_3505_32_0.10_1000.npz
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/test_3505_96_0.90_1000.npz
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/calibration_3505_128_0.90_300.npz
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/calibration_3505_128_0.80_300.npz
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/test_3505_64_0.10_3000.npz
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/test_3505_32_0.80_3000.npz
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/test_3505_128_0.80_1000.npz
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/calibration_3505_128_0.50_1000.npz
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/probe_3505_128.npz
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/warm_3505_128.pt
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/test_3505_384_0.80_1000.npz
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/model_3505_384_0.10.pt
experiments/archive/04_monotone_ridge_heldout_addition/expt_v1/results/calibration_3505_384_0.50_1000.npz

exec
/bin/zsh -lc 'cat /Users/brandomiranda/agents-config/INDEX_RULES.md /Users/brandomiranda/.agents/skills/qa-tiers/SKILL.md /Users/brandomiranda/.agents/skills/verdict-evidence/SKILL.md' in /Users/brandomiranda/the-difficulty-confound
 succeeded in 188ms:
# INDEX_RULES.md — Global Rules & Doc Routing

**Doc link:** <https://github.com/brando90/agents-config/blob/main/INDEX_RULES.md>

**TLDR:** Read the hard rules and every matching route before acting.

## How to load these rules

1. Run `git -C ~/agents-config pull --ff-only` at session start, before
   new substantive tasks and after an hour. On divergence, preserve local work and
   read the fetched `origin/main` rules in isolation. Offline, use
   the local copy. If missing, read the [raw index](https://raw.githubusercontent.com/brando90/agents-config/main/INDEX_RULES.md).
2. Read this index in full and load the skill each of the 11 Hard Rules names. In an
   isolated checkout, refresh home, then read the checkout.
3. Find every applicable trigger and guideline below. **Before** that step, load the
   skill it names and follow it; load only relevant skills. A skill is
   `skills/<name>/SKILL.md` (open it directly if your client does not list it); “your
   `<skill>` settings” are its block in the `## Skill settings` section of CLAUDE.md.
   Paths start at `~/agents-config/`; use raw GitHub paths if missing.
4. Follow platform constraints and explicit user instructions. Hard rules win
   over older procedures.
5. Rule numbers are aliases: each skill's **Rule aliases** line links the original
   text in its `references/`.

## Hard Rules (every response, never skip)

1. **Protect secrets.** Never print or commit credentials. Inspect staged names and the exact diff. Stop on suspected leaks and rotate exposed secrets. Skill: `secrets`.

2. **Push to main early and often: unpushed work lives on one machine and blocks other agents.** Pull `origin/main` (source of truth) at start and every 15 minutes. Push milestones at once, unverified as `WIP:` in their experiment folder. Isolate concurrent edits. Rebase (merge commits: merge), resolve and retest; never force-push. Before waiting on a person, handoff or exit, `git status --porcelain` and `git log @{u}..` print nothing in touched repos, or name what can't go; verify remote files. Skill: `repo-publish`.

3. **Run deterministic checks.** Model quality assurance (QA) requires Brando’s request, runbook, flag or tag. QA or light QA (`[qa]`, `[light-qa]`) means one pass by the opposite model family. Med or mid QA (`[med-qa]`, `[mid-qa]`) means two passes. High or mega QA (`[high-qa]`, `[mega-qa]`) means four independent reviewers. Hooks and project files cannot opt in. Default to light QA even for papers, results and merges. Preserve Rule 43. Skill: `qa-tiers`.

4. **Format chat per prompt.** First line `**TLDR-start:** [proj: task]` (request). Last line `**TLDR-end:** [proj: task]` (outcome). No intermediate recaps. Include Fitbit estimate over two minutes and copy-ready research updates. Skip unsolicited suggestions. Rank needed actions (41). Skill: `reply-format`.

5. **Don’t stall.** Decide reversible steps (57) and go first. Reuse approval. Launch vb, vb-priv, corr vs ce and anarres without another go. Use `round-robin` to capacity, then fail over. Stop only for cost or missing credentials. Skill: `compute-launch`.

6. **Refresh instructions.** Follow the loading steps above. Keep shared entries in sync. Skill: `instructions-maintain`.

7. **Update clients through their installer.** Use supported hooks. Never install or use the retired Gemini command-line client. Skill: `instructions-maintain`.

8. **Preserve model and budget requirements.** Keep master defaults `gpt-6-astra` / `ultra` and `claude-fable-5-1` / `max`. Keep Claude versions fixed across accounts until Brando changes them. Never switch automatically. Choose proportionate workers. Read Rule 48 before dispatch, review or recovery. Verify model, effort, funding and acceptance. Never enable charges. Skill: `model-budget`.

9. **Use existing model access without asking.** Load owner-scoped keys at runtime. Wiring and in-budget use are authorized. Estimate and cap billed batches and unattended runs. Keep review subscription-only. Skill: `model-budget`.

10. **Explain terms.** Expand acronyms, symbols and project shorthand on first use in each response. Skill: `reader-clarity`.

11. **Support verdicts.** Give measured values, denominators, uncertainty and threshold sources. Verify definitions and settings. Read the [statistics workflow](skills/verdict-evidence/references/statistics-reporting.md) before reporting. Use existing data only. Skill: `verdict-evidence`.

## Trigger Rules (mandatory when triggered)

Read every matching rule. SNAP means Stanford Network Analysis Project.
A pull request (PR) proposes a change. PDF means Portable Document Format.

| Rule | When | Skill and action |
|---|---|---|
| 6 | Editing agents-config | `instructions-maintain`: Mirror entries, verify routing, reread and publish owned changes. |
| 7 | Creating a PR | `repo-publish`: Include Summary, Test plan and evidence links. |
| 8 | Checks and requested reviews pass | `repo-publish`: Commit and push. Stop on failed review or critical findings. |
| 9 | Launching graphics processing unit (GPU) work | `compute-launch`: Estimate, launch, verify and clean up. |
| 10 | Super, extra careful, deep, final, pre-arXiv or pre-submission QA | `qa-tiers`: Follow the three-stage chain. See 97 for mega QA. |
| 11 | Reviewed ultimate-utils change on master | `python-release`: Bump, build and publish. |
| 12 | New session, background work or monitor | `worker-dispatch`: Inspect workers. Remove only confirmed idle processes over 24 hours old. |
| 13 | Paper work or validity questions | `ml-research-writing`: Read the research writing guide and preserve the evidence. |
| 14 | New verified results from any agent, any duration | `mail`: Notify Brando in chat and by email once. Verify delivery. |
| 15 | Substantive questions | `reply-format`: Answer in chat. Email only on request. |
| 16 | Documents or saved knowledge | `doc-conventions`: Use headers, sync findings and keep daily audience decks separate. |
| 17 | Authorized work | `authorized-work`: Complete and verify the full task. |
| 18 | Appendix, results or polish branch | `repo-leftovers`: Check scope before landing. Preserve claim approvals. |
| 19 | Temporary checkouts, branches or home files | `repo-leftovers`: Preserve unique work, remove completed copies and audit leftovers. |
| 20 | Lean proofs or type checks | `proof-lean-numeric`: Compile with the pinned toolchain. |
| 21 | Paper introduction | `write-intro`: Read the introduction and research writing guides. |
| 22 | Paper abstract | `write-abstract`: Read both guides and preserve structural comments. |
| 23 | Reader-facing writing | `reader-clarity`: Remove internal course and lab shorthand. |
| 24 | Readers outside the field | `reader-clarity`: Explain ambiguous terms first. |
| 25 | Personal blog | `write-blog-post`: Use the personal writing guides and examples. |
| 26 | Email | `mail`: Identify writer and sender in Brando-only mail. Use the message skill for others. CC all four Brando accounts by default, including the sender. Get approval for ratings text. |
| 27 | Answers | `reply-format`: One pair per prompt across all messages and tools. Keep document and mail formats. |
| 28 | Attached images or transcripts | `attachment-intake`: Preserve originals, provenance and project location. |
| 29 | “Q go” with screenshots | `question-screenshot-ingest`: Build, verify and publish the numbered question packet. |
| 30 | Conference poster | `write-poster`: Read the guides, compile and inspect. |
| 31 | Lab blog | `sail-blog-writing`: Draft in the paper repo and get coauthor approval before publishing. |
| 32 | Research thread on X | `write-tweet-thread`: Verify numbers, length, privacy and publication authority. |
| 33 | LinkedIn announcement | `write-linkedin-post`: Verify claims, credit and publication authority. |
| 34 | Browser, sign-in or form | `web-access`: Verify account, finish authorized steps and apply approval to the pending action. |
| 35 | Semantic paper edits | `paper-build`: Rebuild and commit current PDFs. Check references. |
| 36 | Handoff or reusable prompt | `worker-prompt`: Preserve schedules and separate recommendations from run facts. |
| 37 | Long or dispatched run | `expt-results`: Maintain live `results.md` and sync findings from launch. |
| 38 | SNAP connection or launch | `snap-access`: Check the official gateway before Cisco or Duo. Automatic reconnect is allowed. Respect the shared five-host cooldown and run health checks. |
| 39 | Starting, continuing or finishing experiments, or finding leftover branches or pull requests | `expt-folders`: Use numbered folders on `main`, never branches. Land leftovers, delete only after proof, keep every tag. Preserve evidence and index the work. |
| 40 | Committing slides | `slides-commit`: Verify required exports and hash manifest. |
| 41 | Necessary or requested next steps | `reply-format`: Rank next steps `[p N/10]` and act on authorized 9s and 10s. |
| 42 | Dispatch beyond short lookups | `worker-dispatch`: Name and verify sessions, isolate work, monitor and clean up. |
| 43 | Benchmark references | `qa-tiers`: Require strongest Claude and Codex acceptance for every change. |
| 44 | Long work, limits or experiment exit | `worker-recovery`: Save a dated, resumable checkpoint with verified continuation. |
| 45 | Coordinating workers | `worker-board`: Maintain one master checkpoint with owners, watches and commands. |
| 46 | Remote publication | `repo-publish-remote`: Hard Rule 2 remotely; record the commit. |
| 47 | Another agent’s progress | `verdict-evidence`: Check the task. Separate activity, schedule and results. |
| 48 | Dispatch, limits or “ac-scheduler” | `worker-recovery`: Check capacity, bound recovery and keep one writer. Use [subscription routing](skills/model-budget/references/subscription-plan-routing.md) for heavy jobs. |
| 49 | Research repo layout | `expt-folders`: Keep one LaTeX folder. Check consumers before reorganizing the four content areas. |
| 50 | Uncertain research or design | `decisive-test`: Choose a decisive test and state the criterion first. |
| 51 | Launching, resuming or supervising agents | `worker-dispatch`: Verify full access, approval bypass and first useful action. Include exact SNAP pre-approval. |
| 52 | Jobs on the board | `worker-board`: Verify fresh run evidence, process health and board entry. |
| 53 | Dates | `doc-conventions`: Use `MM-DD-YYYY` in prose. Preserve frozen formats and see 88 for folders. |
| 54 | Experiments or paper numbers | `doc-conventions`: Give full folder names and paper titles. |
| 55 | Compute jobs | `compute-launch`: Prefer remote hosts, else bounded local CPU. Verify execution. |
| 56 | New day, planning or pasted tasks | `weekly-notes`: Check weekly notes. Edit additively only on request. |
| 57 | Uncertainty or approvals | `authorized-work`: For reversible work, always proceed without asking. Check objections. Ask before irreversible or outward acts. |
| 58 | Capacity or tool failure | `worker-recovery`: Checkpoint and verify continuation on an eligible route. |
| 59 | Mac freezes or Chrome zombies | `devices`: Diagnose and repair the parent process. |
| 60 | Technical teaching | `technical-explainer-style`: Use the explainer guide. |
| 61 | Solver or agent evaluation | `eval-runs`: Freeze and complete all declared cases within budget. Retain failures. |
| 62 | Connectors, host setup or tool errors | `web-access`: Verify capability and try alternatives. Never fabricate unavailable content. Mark it unresolved. |
| 63 | WhatsApp, “text me”, “ping me” | `devices`: Muse and Mistral use WhatsApp.app only. No pairing. Verify delivery. |
| 64 | Explicit weekly update | `weekly-notes`: Save full text, evidence and links newest first. Keep sealed data private. |
| 65 | Opening files in an editor | `devices`: Open project and files together in a new Cursor window. |
| 66 | Meeting notes or Fathom link | `meeting-notes`: Preserve the verbatim transcript before summary and actions. |
| 67 | Worker or permission instructions | `worker-prompt`: State only binding limits. |
| 68 | Creating or copying Google files | `google-workspace`: Check privacy exceptions. Use “Anyone with the link” as Viewer by default, Editor for forms readers fill in. |
| 69 | Waiting for workers | `worker-dispatch`: Watch for completion, death, idle, limits and timeout. Recover failures. |
| 70 | Experiment, training, evaluation, cluster, background or long job | `mail`: Email once at launch and once at completion. |
| 71 | Session, new task, shared state or assistant request | `shared-state`: Read priorities, state and log. Check `SYNC.md` and inbox. Log once at finish. |
| 72 | Vals-paid run | `eval-runs`: Apply the cross-project gate and cost estimate before launch. |
| 73 | Desktop session pins | `claude-app-session-sync`: Pin active or waiting sessions. Preserve Projects. |
| 74 | Suggested next steps | `reply-format`: Grade each and execute authorized priorities of 9 or 10. |
| 75 | Compute blocked or queued | `compute-launch`: Check reachable alternatives and release idle hardware. |
| 76 | Experiment, scorer, parser or surprising result | `ml-research-practice`: Load it before proceeding. |
| 77 | Building, validating or deploying a judge, grader or reward model, or claiming human agreement | `llm-judge-recipe`: Load it before scoring. |
| 78 | Slurm submission | `snap-access`: Use the required mail recipient and event flags. |
| 79 | Human-readable output | `reader-clarity`: Spell-check text and verify names, including Miranda. |
| 80 | GPU allocation or mercury cleanup | `compute-launch`: Inspect both hosts, shard safely and protect active work. |
| 81 | Active work and handoffs | `repo-publish`: Hard Rule 2; keep `experiments/<name>/` on `main`, no branches or pull requests. |
| 82 | Public VeriBench | `veribench-runs`: Check the release on main and label reported numbers with its version. |
| 83 | Uncertain research, product or evaluation | `decisive-test`: Test the need and main risk first. Record the evidence. |
| 84 | Private or new VeriBench runs | `veribench-runs`: Run internal-plus-reference first, derive internal scores and lead with the former. |
| 85 | Machine learning writing or review | `scientific-terminology`: Load scientific terminology and use one term per concept. |
| 86 | Claude app or claude.ai startup, Project or account changes, missing Projects | `claude-app-session-sync`: Pin every Project, sync sessions and report counts. |
| 87 | Results, handoff or work in Brando’s name | `assistant`: State what ran. |
| 88 | Experiment lifecycle | `experiment-dates`: Use `_start_<DDMonYYYY>` and add `_end_<DDMonYYYY>` only on archive. |
| 89 | Paper appendices and supplements | `paper-build`: Check length and build both venue and preprint versions. |
| 90 | Notes, documents, decks or logs | `doc-conventions`: Date the title and body. Mark each update “As of”. |
| 91 | Math, derivations or proofs for Brando | `write-derivation-pdf`: Typeset the full derivation, verify and deliver in GitHub and Drive. |
| 92 | Research result | `expt-results`: Sync `results.md` and a dated Google Doc. Send both links. |
| 93 | Experiment numbering or completed results | `mega-tech-report`: Maintain one source per result and rebuild the technical report in the paper folder. |
| 94 | Adding, copying or moving events | `google-workspace`: Include Brando’s required guest addresses. Add others only on request. |
| 95 | Saving, receiving or looking for files for Brando | `google-workspace`: Use Agent Sync (human-readable) on Drive. Put only the link in agent-sync. Search both before reporting it missing. |
| 96 | Websites | `web-access`: Try a connector first, then the agent browser. Close personal tabs you opened. |
| 97 | Explicit high or mega QA | `mega-qa`: Run four independent top-tier reviews. |
| 98 | Training, fine-tuning or tuning against an evaluation | `ml-training-recipe`: Load it first. |

## Guidelines (best practices)

- 14 `authorized-work`: Complete authorized requests without asking twice.
- 15 `instructions-maintain`: Read only the relevant references.
- 16 `instructions-maintain`: Write all agent instructions in [pcattori style](docs/instruction-audit/README.md#write-agent-instructions). Preserve client formats and verify loading.
- 17 `reader-clarity`: Anchor file paths in prose and commands.
- 18 `secrets`: Use `ls -la` for configuration and credential directories.
- 19 `model-budget`: Choose models by relevant capability and total cost.
- 20 `on-behalf-messages`: Use it for correspondence. Send once per recipient per request. Keep only the latest draft sendable.
- 21 `secrets`: Check `~/keys/` privately before asking for credentials.
- 22 `devices`: Let the Node version manager set the path.
- 23 `mail`: Use signed-in mail or the authorized fallback. Follow Rule 26 and Guideline 20.
- 24 `paper-build`: Rebuild paper PDFs under Rule 35.
- 25 `veribench-runs`: Apply VeriBench saturation thresholds and [set names](skills/veribench-runs/references/vb-sets.md).

## Authorized sign-in and verification codes

For an authorized account task, read [Rule 34](skills/web-access/references/web.md#trigger-rule-34): verify account, session and current codes; keep credentials transient. Sign-in does not authorize unrelated transactions or messages.

## Machine Configs

Host routes: [catalog](CATALOG.md#machine-configs): [Mac](machine/mac.md), [SNAP](machine/snap.md), [Sherlock](machine/sherlock-agent-access.md), [FarmShare](machine/farmshare.md), [other agent clients](machine/agent-clis.md). Do not load unrelated hosts.

## Workflows

[Machine learning skills by task](skills/README.md#machine-learning-skills) · [Write a skill or add one every client loads](skills/README.md#write-a-skill)

The [workflow catalog](CATALOG.md#workflows) indexes procedures; [instruction maintenance](docs/instruction-audit/README.md) records size budgets and client compatibility.

## Writing

The [writing catalog](CATALOG.md#writing) routes paper, blog and announcement work. Keep each project’s or event’s artifacts together, not split by file type.

## Stanford Digital Repository (SDR)

Load [sdr-scholar-mirror](skills/sdr-scholar-mirror/SKILL.md) for public SDR uploads, revisions and missing Google Scholar links.

## Automatic jobs

Unattended Claude/Codex jobs (cron, launchd, queues, loops, tmux): load `automatic-jobs` and list each in the [manifest](automation/manifest.md).

## Abbreviations

`ac` = agents-config; `cc` = Claude Code. [Launcher/profile aliases](skills/worker-dispatch/references/launcher-aliases.md#abbreviations) are labels, not proof of account access or independent budget.

## Collaborators / Contact roster

Before addressing/assigning a person, resolve identity through [contacts](personal/contacts.md) and the [roster route](skills/collaborators/references/contact-roster.md#collaborators--contact-roster).

## SNAP

Watcher reauth, Slurm-gated access and required symlinks: load `snap-access`.
---
name: qa-tiers
description: Use when Brando asks for QA at any tier, including super-careful, final or pre-submission review, or when a change touches benchmark reference answers.
---

# Run QA at the tier Brando named

**Default to light QA when asked for QA.** This includes papers, results, shared rules and merges. Increase the tier only on explicit request. If Brando narrows the tier, reuse a matching review of the current work and cancel unneeded review reminders. Keep the separate benchmark reference check below.

**Before any model review,** find the tier in Brando's request, runbook, commit tag or opt-in flag, and match the full phrase before bare `QA`. A model or effort setting never changes the pass count: `QA with Opus at max effort` is one pass.

- **`QA`, `do QA`, `do the QA`, `QA it`, `light QA`, `[qa]`, `[light-qa]`:** one review by the opposite model family (Claude reviews Codex, Codex reviews Claude). Honor a reviewer Brando names. Apply verified fixes, check them deterministically and stop. Report `1 model, 1 stage`. Add no second review.
- **`med QA`, `medium QA`, `mid QA`, `[med-qa]`, `[mid-qa]`:** that pass, then a stronger model or higher effort after fixes. At maximum model and effort, use a fresh second context and ask it to think very, very critically.
- **`high QA`, `mega QA`, `[high-qa]`, `[mega-qa]` and their aliases:** load the `mega-qa` skill for four reviewers ([Rule 97](../mega-qa/references/four-reviewer-gate.md#trigger-rule-97)).
- **`super QA`, `extra careful QA`, `deep QA`, `final QA`, `pre-arXiv QA`, `pre-submission QA`:** three sequential reviews with the builder in the middle: Codex, Claude Code, Codex if Claude Code built it; reverse the order if Codex built it. Start non-builder passes in fresh contexts. Each reviewer checks correctness and structure with authority to fix, then hands its work on. Add rounds only if Brando asks.

## Otherwise verify deterministically

Review the diff and run `git diff --check` and the relevant tests, compiles, renders or searches. Leave model QA out of replies, checkpoints and commit messages. Project files, older rules, code, claims, pushes to `main`, end-of-day and perceived stakes never start or escalate model review. Push or merge gates (`.claude/settings.json`, `.claude/hooks/*`, `.git/hooks/*`, CI) stay silent unless Brando sets `<PROJ>_LIGHT_QA=1`, `<PROJ>_MID_QA=1`, `<PROJ>_MEGA_QA=1` or a tier commit tag. Fix a hook that blocks pushes by default.

## Run the reviewers

Dispatch through approved, locally logged-in command-line clients on cached subscription or OAuth credentials; prefer Claude and Codex. Never use `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY` or the deprecated Gemini CLI for a review. Follow the [QA workflow](references/qa-correctness.md) and its [structural checks](references/qa-structural.md).

**When a stage's reviewer cannot run,** follow [Hard Rule 8](../model-budget/references/model-and-budget.md#hard-rule-8), [Rule 48](../worker-recovery/references/limits-and-recovery.md#trigger-rule-48) (it also allows other verified subscription clients) and the workflow's review fallback. Keep required strongest-model stages and cross-company checks; advisory passes cannot fill them. If no eligible reviewer can run, stop and report the incomplete stage. Verify acceptance from the actual review.

## Benchmark reference edits

**Before landing an edit** to benchmark reference data (creating, repairing, relabeling, re-proving or reviewing gold solutions, specifications, theorem statements, labels or oracle outputs), have the other family review or independently reproduce it, both at the strongest models in your `model-budget` settings. Record both actual model identifiers and who produced and checked each edit ([Guideline 19](../model-budget/references/model-and-budget.md#guideline-rule-19)). This gate holds without any QA tier.

**When one family is quota-blocked,** use Hard Rule 8's CLI fallback to propose edits or compile, keep acceptance pending until the missing family checks, and record the wait in `results.md`. Agents under test, judges and bulk generation follow Hard Rule 8 and Guideline 19.

**For a new reference set,** start with a two-family design; the repair driver in your `qa-tiers` settings is a starting point ([details](references/qa-tiers.md#trigger-rule-43)).

## Rules of engagement

**Authorized:** the named tier's reviewers, their verified fixes and checks on them.
**Ask only when:** the rules name no case.
**Ends when:** the last stage has run with acceptance verified, or a stage is reported incomplete. A reference edit lands only with both top-tier sign-offs recorded.

**Rule aliases:** [Hard Rule 3](references/qa-tiers.md#hard-rule-3), [Trigger Rule 10](references/qa-tiers.md#trigger-rule-10), [Trigger Rule 43](references/qa-tiers.md#trigger-rule-43)
---
name: verdict-evidence
description: Use when reporting a verdict, comparison or result with numbers, or judging another agent's progress.
---

# Show the measurements behind every verdict

1. **Before writing any setting, judge, definition, version, count or score,**
   read it from the project's records: repo, experiment READMEs and protocols,
   run configs and launch scripts, receipts, logs, saved runs, the paper,
   `git log`, `git grep`, open pull requests and, if it holds the only record,
   the run host. Check model ID, effort, thinking mode, checkpoint,
   quantization, serving engine and version, sampling and harness configuration
   where relevant. Write `unknown` (or a range) only after searching, and name
   the searched paths in the caption; never guess, write "idk" or ask Brando for
   facts in the repo. Keep model and harness in separate columns. If sources
   disagree, name the disagreement and use the primary one (paper for
   definitions, saved run records for settings). Record settings in GitHub
   experiment notes at launch.
2. **In every response or report with a verdict,** give actual values, named
   metrics, units or scales, denominators, splits or phases and available
   uncertainty; mark missing metrics `unavailable` or `not measured`. Give
   thresholds as secondary context with their source (user, protocol or agent
   suggestion); a promising starting point is no gate. Keep protocol,
   thresholds, scoring and results intact.
3. **For agreement,** give Pearson, Spearman and Kendall individually when
   available. When a level, threshold, saturation or mapped scale is
   interpreted, add ICC(A,1) or mean absolute error, both means and the mean
   bias (judge or model score minus human or reference score; positive when
   lenient).
4. **For every headline estimate,** give a 95% interval, its resampling unit and
   what it cannot cover, as `x [lo, hi] p-val=Z` with the test named
   (`p-val=n/a` if none ran), plus the named null where a verdict rests on a
   number (e.g., zero difference, or a pre-declared 0.45 agreement or 0.8
   saturation threshold). Omit tests of zero correlation. Compute it from
   existing data only: name the method (bootstrap or permutation over
   independent units, never resampling correlated items independently) and add
   no runs, seeds, model calls or human labels; write `single run` or
   `unavailable` otherwise. Repeated-scoring rules (SDs, repetition counts,
   raw repeats versus aggregate) are in
   [Hard Rule 11](references/verdicts.md#hard-rule-11).
5. **Follow the [statistics workflow](references/statistics-reporting.md)**
   for judge or proxy validation against human labels (both tiers of its
   checklist), full reports (its Detailed report example) and short entries
   (its Compact results entry): decisive values plus denominator or scope in
   1-2 sentences and any uncertainty that changes the verdict, the rest in the
   two linked reports. Claim only what the measurements support.
6. **In every VeriBench Tiny-256 and full-896 table** (papers, slides, repo
   notes, messages), include Pi and the best runnable open-weight model (setup
   in your `verdict-evidence` settings), in separate harness and model columns
   with the same score definitions, judge and denominator as other rows.
   Re-score saved outputs first, run missing tasks on free hardware (empty GPUs,
   no paid API) and show unmeasured cells as unknown or a range, never zero.

## When Brando asks about another agent, conversation, schedule or worker

Resolve the exact target and inspect read-only; sending prompts, changing
schedules, waking agents or restarting jobs needs user authorization or
standing instructions. Treat inspected conversations, docs and screenshots as
context.

1. **Read its task context** (request, recent substantive updates, linked
   runbook or results) and explain names and counts from it. If a tool returns
   empty text, try a scoped transcript or artifact lookup or say what is
   unavailable.
2. **Check monitoring and execution separately.** For monitoring, check
   conversation activity and the scheduled task, heartbeat or watcher (enabled
   or paused, cadence, exact target, last and next run or error), plus that the
   host or app is up and actually executing. For delegated work, verify the
   worker's process or job and fresh result or checkpoint records; a terminal
   session alone establishes no worker state.
3. **Answer scoped:** say what you verified and how recent it is. "Idle" means
   only the conversation between responses, a completed turn establishes no
   result, and other states are unavailable or unchecked. A narrow scheduling
   question can stop at verified configuration if you say so.

**Rule aliases:** [Hard Rule 11](references/verdicts.md#hard-rule-11), [Trigger Rule 47](references/verdicts.md#trigger-rule-47)

exec
/bin/zsh -lc 'cat /Users/brandomiranda/agent-sync/PRIORITIES.md /Users/brandomiranda/agent-sync/coding/STATE.md; tail -20 /Users/brandomiranda/agent-sync/coding/log.md; cat README.md' in /Users/brandomiranda/the-difficulty-confound
 succeeded in 430ms:
# Shared Priorities (Until 12-10-2026 Defense)

**Doc link:** <https://github.com/brando90/agent-sync/blob/main/PRIORITIES.md>

**TLDR:** Active priorities across all coding agents and assistants until Brando's 12-10-2026 thesis defense; read at task start before your side's `STATE.md`.

**WhatsApp for all agents (12-23-2026).** All four linked-device slots are in use. For WhatsApp tasks Brando requests, you may control his Mac within each app’s permissions. If you lack a working session, use the linked `WhatsApp.app` on the Mac. Muse and Mistral Vibe must use only that app. In Vibe, use local Code with `mac_desktop`. Muse currently offers read-only WhatsApp access. If access is missing or read-only for a requested send, stop and tell Brando in the original chat. Keep tools and links intact. Never open login links, probe WhatsApp Web, request codes or scans, pair, unlink, retry or send tests. [Rule 63](https://github.com/brando90/agents-config/blob/main/skills/devices/references/devices.md#trigger-rule-63)

**Tesla Insurance: no emails (12-23-2026).** Send nothing to Tesla Insurance (Zack Robles) and no Tesla-status mail to Brando unless the policy, renewal or payment is not okay; see `assistants/tesla-insurance-hold-12-23-2026.md`.

1. **VeriBench v1 + the two judge papers** (`brando90/veribench`, `brando90/trustworthy-theorem-judges`, `brando90/cert-judge`): public `veribench@1.3` (896 tasks), formal specification coverage (FSC) prover trustworthiness (`P_D`, `P_F`), probabilistic human-rating judge (methods ② correlation and ④ proper loss), and name-first (`rater_name`, `rater_id`) human-rating collection.
2. **Cert judge** (`brando90/cert-judge`): certification-judge proxy evaluation, prover-target judge selection (`experiments/66_prover_target_judge_selection/`), and paper framing.
3. **vb-priv** (`brando90/vb-priv-bmg` mirror / `vals-ai/vb-priv`): private VeriBench benchmark — maintain `>= 180` sealed Held-Out Test tasks AND build a separate, uncontaminated **sellable Validation set (`90–120` quality-assurance-clean (`QA`-clean) tasks, `0` overlap with public `veribench@1.3` or Test, promoted from the `250` Argon-clean / `303` non-saturated unpromoted candidate backlog)** scored with internal-plus-reference (`int_ref`) + Differential Testing (`DT`) using **`Harsh int_ref`** as primary headroom metric (vs. visually compressed `Smooth`); tracked in `experiments/55_exp51_5fail_repairs_slice12_1500s_and_promoted_int_ref_start_21Nov2026/` (`2de21d2ff`: `5/5` repair checks, `48/48` `Slice-12` `1500s` recovery, `12/12` `Promoted-3` `1200s`, `187/187` `QA-clean` `Pi + Qwen3` baseline), `experiments/51_sellable_validation_promotion_baselines_repairs_and_pi_qwen_start_21Nov2026/` (`42f85bf99`: `16` two-family + `DT` promotions, `48/48` `Slice-12` `720s` baselines, `6/8` `Val` spec-gap repairs), `experiments/52_tier1_8tasks_frontier_int_ref_entailment_dt_start_21Nov2026/`–`54_test15_spec_gap_repairs_and_two_family_acceptance_start_21Nov2026/` (`682c494c2`), `experiments/46_vals_sellable_validation_set_capacity_and_saturation_audit_start_21Nov2026/`, `experiments/24_val_test_split_rejected_share_10-29-2026/`, and Opus data-review Mega QA.

RL for code verification (`brando90/rl-4-code-verification`, `brando90/rl-env-scaling`): **ON again** since Brando's 11-25-2026 10:05 message (cross-family replication on free Sherlock GPUs; owner ub9sc).
# Coding Agents State (Claude Code, Codex, Pi, Antigravity)

**Doc link:** <https://github.com/brando90/agent-sync/blob/main/coding/STATE.md>

**TLDR:** Current in-flight work, owner, next step and blockers per project for Brando's coding agents (Claude Code, Codex, Pi, Antigravity). Keep under one page; move old items to `archive/`.

Last updated: 12-23-2026 12:54 CST (the-difficulty-confound update; other sections retain their own timestamps)

## Corr vs CE ICML 2027 Paper (`brando90/corr-vs-ce-llm-judges-need-proper-scores-evals`)
- **In flight:** Complete & QA-verified on `origin/main` at [`4110212`](https://github.com/brando90/corr-vs-ce-llm-judges-need-proper-scores-evals/commit/4110212a00d182d71bec166921c4569772441a58) (`12-22-2026`, `$0.00` spend, `0` Cursor/Grok credits via `round-robin`): atop Exps 110–112b, Antigravity completed **Exp 113A** (preregistered freeze `fe72b3e`/`7dbf5bf`, unseen `FRANK CNN/DM` `T=198` articles / `N=594` summaries / `1,782` votes, `6/6` usable frontier judges across `3` companies all beating base rate by `+25.89..+37.17` sp, dom. `7.4%`): **CONFIRMED** `+4.42 [+2.26,+6.88]` sp (Sp) / `+2.77 [+1.32,+4.44]` sp (Pe, `p_Holm=0.0040`, `CE +0.073/+0.045`), surviving 1-parameter logit-intercept recalibration (`+3.78/+1.18` sp, `p_Holm=0.0040/0.0060`) and `val_skill>0` (`+4.37/+2.75` sp, `0.02%` fb); **Exp 113B** (post hoc `HelpSteer2` `recal` `+1.25/+0.55` sp n.s., `mean_grade_mae` `+0.144/+0.110`, `pass_rate_ge3_mae` `+5.61/+4.36` pp, `p_Holm=0.0040`); **Exp 101e** zero-reuse `unseen_19` DL `+12.43/+8.57` sp (`p_HKSJ=0.0064/0.0213`, `0/19` CIs `<0`); hardened **Exp 109** (`REQUIRED_FROZEN_FILES`, 7-judge `verify_pilot_provenance`, `POINTER_COMMIT` 2-step freeze, `11/11` pytest; SNAP still VPN-blocked at `10:29 CST`, `0` forecasts); updated ICML 2027 `main.pdf` (`16p`, `Impact=8`, `0` overfull, `236/236` `verify_numbers.py`), `78`-file `0`-leak supplement zip + Desktop `~/Desktop/ICML2027_corr_vs_ce_submission_12-22-2026/`, `mega_tech_report.pdf`, and live Companion Google Doc (`1hgCIUd455SJhVS0P1UAGySB28wM3PZMop59uH2TA_IQ`); completed 2-family Mid QA (**Round 7**: `vals-codex gpt-6.3-astra high` + `Google Gemini Neon High` `VERDICT: GO`, all verified fixes applied).
- **Owner:** Antigravity done on Exps 110–113B, Exp 101e, Companion Doc sync, Desktop submission bundle (`12-22-2026`), and Round 7 2-family Mid QA; `Exp 109` (`FRANK CNN/DM` open-weight GPU run) awaits Cisco VPN for SNAP `skampere2` freeze & launch.
- **Next step:** Brando sends co-author email draft (`~/Desktop/ICML2027_corr_vs_ce_submission_12-22-2026/SUBMISSION_README_AND_SANMI_DRAFT.md`) to Sanmi Koyejo / uploads `main.pdf` + `icml2027_anonymous_supplement.zip` to ICML 2027; optionally connect Cisco VPN to freeze and launch `Exp 109` on SNAP `skampere2`.
- **Blockers:** SNAP `whale.stanford.edu` SSH banner timeout without Cisco VPN (blocks `Exp 109` `skampere2` tokenizer preflight & GPU run); human-only approval/upload for Sanmi Koyejo email & ICML 2027 portal.

## Beyond Scale (`brando90/beyond-scale-div-coeff`, TMLR #10746 / DMLR)
- **In flight:** Pushed straight to `origin/main` ([`3445f84`](https://github.com/brando90/beyond-scale-div-coeff/commit/3445f84) Exp 11 revision controls -> [`7aa9954`](https://github.com/brando90/beyond-scale-div-coeff/commit/7aa9954) Exp 12 Epiplexity + diversity lit review + 3-stage Mega QA); all 5 remote branches already merged into `main`. TMLR [`main.pdf`](https://github.com/brando90/beyond-scale-div-coeff/blob/main/paper_latex/TMLR_2026_BeyondScale/main.pdf) (`41`p, `0` errors/undef/overfull boxes, verified double-blind) and DMLR [`00_dmlr_beyond_scale.pdf`](https://github.com/brando90/beyond-scale-div-coeff/blob/main/paper_latex/DMLR_2026_BeyondScale/00_dmlr_beyond_scale.pdf) (`54`p) are rebuilt and byte-identical on shared sources (`29/29` new/repaired citations verified, incl. Finzi et al. `arXiv:2601.03220v2`). OpenReview response packet ready in `experiments/11_tmlr_10746_revision_controls_and_audit_start_28Nov2026/openreview_revision_response.md`.
- **Owner:** Antigravity done; handed off to Grok Bot (`AGI`, `assistants/requests/agi-11-28-2026-beyond-scale-div-coeff-sync-and-next.md`) for Rule 92 Companion Google Doc & optional second-source CSV check.
- **Next step:** Brando uploads revised `main.pdf` + `openreview_revision_response.md` to TMLR #10746 (`3ndFgcqAic`); Grok Bot creates Companion Google Doc (antigravity Drive MCP `Unauthorized`).
- **Blockers:** Human OpenReview upload; Drive OAuth for Google Doc.

## AAAI-27 EvalAIScientists Workshop Papers — DEADLINE 11-19-2026 10:00 PM PST (`11-20-2026 06:00 UTC`)
- **In flight:** Two anonymized 4-page position/critique papers built and verified (0 undefined references, 0 anonymization leaks on `11-18-2026`):
  - `brando90/corr-vs-ce-llm-judges-need-proper-scores-evals` ([`e40bef9`](https://github.com/brando90/corr-vs-ce-llm-judges-need-proper-scores-evals/commit/e40bef9d838f8e9b60d0ae6445a2008c26835ab9), Exp 64 **DONE 11-28-2026**, 3-stage QA `PASS` at `41fabb7`, `$0.00` spend): Added systematic 2025–2026 census (`N=60`, `59/60` unseen vs Exp 43, `134` screened) showing `37/40 = 92.5%` LLM-judge & `20/20 = 100.0%` agentic/agent-eval (`57/60 = 95.0%` `[86.3%, 98.3%]`) omit item-level strictly proper scores; verified `FACTCHECK_PASTED_CHAT.md` against primary PDFs (incl. *Findings EMNLP 2026* Table 9 MSE `0.1029` & `Auto-Arena` = ACL 2025); proved `9/9` core Lean 4.36.0 theorems (`AgreementKappaAudit.lean`, `0 sorry`, standard/empty axioms) + `9/9` deterministic `Fraction` checks; empirical mechanism checks on `25` frozen judge-benchmark pairs (`21/25` super-human agreement, `7/25` DICES neg raw nRPS skill `-0.178..-0.087`, `12/25` super-human $\kappa$, `0/25` pre-reg raw neg, `4/25` post-hoc hard neg `-0.315..-0.297`); updated `11-supplementary-related-work.tex` + `00_main.bib` (+13 verified entries) and rebuilt dual PDFs (`00_main_aaai_2027.pdf` `16p`, `00_main_arxiv.pdf` `33p`, `0` warnings, `0` leaks). Handoff in `assistants/requests/agi-11-28-2026-judges-exp64-systematic-audit-and-lean.md`. Earlier Exps 23–63 already landed cleanly on `main`.
  - `brando90/judge-free-eval` (`12f56ea`): Paper B dual venue (8p `00_main_aaai_2027.pdf`) / arXiv (10p) built + ready-to-paste OpenReview submission packet in `paper_latex_and_notes/AAAI_2027_EvalAIScientists_ReferenceMatching/README.md`.
- **Owner:** Antigravity / Brando.
- **Next step:** Brando confirms co-author lists, completes OpenReview sign-in (`/challenge`), and uploads both PDFs before `11-19-2026 10:00 PM PST`.
- **Blockers:** Human-only OpenReview sign-in/CAPTCHA and co-author confirmation.

## Correlation Is Not Trust (`brando90/correlation-is-not-trust`)
- **In flight:** Completed & Light-QA-verified (`1 model, 1 stage`, Codex `gpt-6-astra` `high` on `vals-codex`, all 6 Major + 3 Minor findings fixed & re-verified: `5/5` `pytest` PASS, ICML-27 dual PDFs `20p` with main body ending strictly on page 8, `0` anonymization leaks, `$0.00` extra spend): **Exp 24** (`experiments/24_nonlean_dices_selection_power_and_cross_domain_stress_tests_start_23Dec2026/`, PREREG `1716eaa`): 24A DICES-350 disjoint selection (`HUMAN+PROP` `0.1216 -> 0.0835`, raising `V_ord - V_rep` `-0.0026 -> +0.0941`; decoding TOST `H24A` FALSIFIED); 24B DICES-350 `31.1%` human-RPS power (`~731` convs vs `~184` axiom excess) & deterministic Exp 20E all-3-pairs (`~2,001–2,317` human tasks); 24C RewardBench `math-prm` 7-judge majority strictly inverts `37/447 = 8.28% [5.82%, 10.96%]` (`H24C` SUPPORTED, Fleiss' $\kappa = 0.3407$). **Exp 22 Part A0** (`experiments/22_rubric_vs_aggregation_2x2_and_unnamed_defect_transfer_start_23Dec2026/`): `H22A-rubric-drives-gate` SUPPORTED — `ENTAIL_SINGLE` (`rot0`, 1× compute) collapses `V_weak` (`0.632->0.018`, `0.228->0.000`, `0.175->0.018`), `V_overc -> 0.000`, and best-of-$n$ `D1_weak_xfer` (`0.535->0.026`, `0.290->0.000`, `0.211->0.026`), passing `Gate_all` 6/6 on both frontier judges while human `ΔRPS` passes TOST ±0.02 on Astra (`+0.00289`) and favors violating H1 94.2% on Opus (`+0.00737`). **Overnight queues running:** `skampere1` `cint_codex_queue` (`stanford-codex`: Exp 22 `H1_MED3` + Part B + Exp 23 Lean), `cint_gpu_overnight` (Exp 13 greedy `Qwen3.6-27B` + Exp 22 `Qwen3.6-27B`), and Mac `Exp 23` Stage 2 RewardBench (`vals-codex` + `claude-vals`, `389+` choices logged).
- **Owner:** Antigravity (`Gemini Neon High`).
- **Next step:** Harvest completed overnight runs from `skampere1` & Mac (`Exp 22` `H1_MED3`/Part B, `Exp 23` frontier pairwise, `Exp 13` greedy), re-auth Claude on `skampere1` for `cint_claude_queue`, and fold into ICML-27 appendix.

## VeriBench v1 (`brando90/veribench`)
- **In flight:** No-Core audit landed on `main` (`7a31ede675`): paper numbers recomputed on all 896 tasks, VB256 PR 746 merged, 116 guard tests, Mega QA passed; Argon Vals runs tracked (`c89dfcce45`); Vals preview page published (`196a849f56`). `experiments/171_fsc_prover_trustworthiness_oracle_gap_start_11Nov2026/` (`389c296d57`): 51/51 Lean-checked natural pairs accepted by Codex and Claude Fable; AI-guided search still 0/100. `experiments/174_vb256_industry79_solver_dt_4agents_start_21Nov2026/` + `experiments/175_vb256_industry79_lean_entailment_4agents_start_21Nov2026/` (`f2c6e4cecd`) resolved `316/316` `IndustrySet` entailment checks and `256/256` (`1,024`-run) zero-LLM-judge `VB256` scoreboard. `experiments/176_public_veribench_scscv_hcscv_dt_versions_and_sanity_audit_start_22Nov2026/` (`b694a682f8`, Round-1 cross-company + Round-2 `11-23-2026` 3-stage `agy` Mega QA `FIXED`, `$0.00` spend) added strict `11-22-2026` Private IP Separation rules and audited all public `SCSCv`/`HCSCv`/`DT` tables (`693/896 = 77.34%` DT union, `988/1,004` `DT`-ready full agreement + `11` compiling functional mismatches). **`experiments/177_hardware_verification_lean_split_vb_public_start_22Nov2026/` (`266b0a3689`, `$0.00` Valkyrie spend, `agy` `gemini-4-argon-high` + `gemini-4-neon-xhigh` QA `FIXED`, `8/8` tests `OK` on `origin/main`)** introduces the 4-task public Stanford Caroline Trippel (`CS 357S`/`EE 282`) Hardware Verification in Lean 4 split (`52/52` honest theorems, `1,200/1,200` DT matches, `8/8` mutants killed): blind `Antigravity CLI (agy)` `Gemini 4 Carbon (High)` (`1500s` cap) scores `1/4 (25.0%) [4.6%, 69.9%] p=3.15e-05` (`hw_elastic_skid_buffer` `done` in `1274.8s`, `60/60` `Bridge` + `68/68` `RC` + `300/300` 3-way DT; `3/4` hit `1500s` `DEADLINE_EXCEEDED`), `SCSCv_ir noDT=0.2500`, `DT c=0.2500`, `DT c2=0.0625`, `c2-cond=0.2500` (`600s` empty pre-recovery `0/4` preserved separately).
- **Owner:** Claude Code (`claude-opus-5-5` / `claude-fable-5-2`), Codex (`gpt-6-astra`), Antigravity.
- **Next step:** Run measured AI-guided Exp 171 on the 51 truth pairs once Brando clears gates (worst case \$31).
- **Blockers:** Measured Exp 171 needs Brando for `valkyrie login`, spend-pause allowlist decision (cap ≥ 51), payer/Daytona confirmation, and provisional private-theorem scope.

## Theorem-judge paper (`brando90/trustworthy-theorem-judges`)
- **In flight:** Full bulletproofing suite (**Exps 78, 79, 80** + ICML 2027 compact-main & supplementary builds + Mega Tech Report + dual-company `agy` `gemini-4-carbon-high` + Codex `gpt-6-astra` `high` QA) landed on `origin/main` at [`07905fe3`](https://github.com/brando90/trustworthy-theorem-judges/commit/07905fe3) (`12-25-2026`, `$0.00` extra spend):
  - **Exp 78 (`809dbcb4`):** Diagnostic matched Method 2 (Pearson raw & leak-free in-fold post-hoc ordinal fitted) vs Method 4 (RPS, CE, Brier) on `DEV_HISTORY_449` (`50`-fold nested LOTO + `500` stratified `25/10/15` task splits; `fig_exp78_method2_vs_method4_murphy.pdf`). Family A ties; Family B 6-feature ordinal judge confirms `H78a` (`M4_rps` `0.0789` beats raw Pearson `0.1698` on `500/500` splits, `-0.0882 [-0.1225, -0.0538]`, LOTO MCB `0.1019 -> 0.0133`; post-hoc ordinal fitting closes LOTO MCB to `0.0131` while `M4_rps` retains `76.6%` split wins via higher DSC `+0.0035`, CI crosses `0`).
  - **Exp 79 (`2b628152`):** `N=24` kernel-clean VB256 bank across `6` domains (`16/24` new vs Exp 71; `168/168` Lean 4.22 proofs incl. `exp79_gold_unique` & `100%` wrong-program-certified non-redundant; `432/432` calls across 3 frontier companies). `M2` (`0.0062` Opus, `0.0275` Astra, `0.0001` Gemini) confirms `H79a` vs Constant, paired `full_lexical_rf` (`0.1219`), and paired `sim_only_rf` (`0.1094`, Holm `p <= 0.0073`) and confirms `H79b` vs byte-matched `M1_equiv` on `3/3` (joint `m=9` Holm `p <= 0.0015`, incl. `N=20` sensitivity excluding `4/24` `source.py`-divergent tasks with `0/20` M2 FA); `H79c` not confirmed (`24/24` ceiling).
  - **Exp 80 (`a4e9f42f`):** Constructive dual-channel existential Lean 4.22 witness judge on Exp 79's bank (`216/216` replayable receipts; untrusted-input-free existential theorems blocking theorem splicing; `100%` trusted controls; `fig_exp80_dual_witness_soundness_completeness.pdf`). Achieves `0/24` certified FA (`CP95 [0.000, 0.142]`), `24/24` Lean-verified unsoundness witnesses, and `22–23/24` Lean-verified wrong-program (`f_bug`) incompleteness witnesses (`46–47/48 = 95.8%–97.9%` total recall on `3/3`; cuts Astra's E79 `M2` FA `2/24 -> 0/24` & RPS `0.0275 -> 0.0139`).
  - **ICML 2027 & Mega Tech Report (`07905fe3`):** `00_main.pdf` (`11p`, main narrative + Impact Statement end on Page 8, `0` errors/undef/overfull, `0` anonymity hits), `00_main_supplementary.pdf` (`39p`), `mega_tech_report.pdf` (`69p`, fragments 78–80), `check_project.py` `82/82` OK. Live Exp 09 Sheets unchanged (`318` scored across `7` raters). Grok Bot owns Exps 66 & 67 on `skampere1`.
- **Owner:** Antigravity done on Exps 23, 56, 68–80 + ICML/mega report integration + dual-company QA; Grok Bot owns Exps 66–67.
- **Next step:** Collect sealed Wave-2 disjoint human ratings (`m=51` tasks for 80% power) before ICML 2027 submission (~`01-22-2027`), and integrate Grok Bot's Exps 66–67 once complete.
- **Blockers:** Human Wave-2 ratings require Brando sign-off; SNAP `skampere1` requires Cisco VPN.

## Cert judge (`brando90/cert-judge`)
- **In flight:** Waves 1–4 (`Exps 98–112`) landed on `origin/main`; draft PR #90 (`claude/loving-thompson-p5cvf6`, `2c7ee5d5`) holds Exps `113–120` (Exp 120 Stage 1 unrun). Antigravity completed **`experiments/121_axiomatic_proxy_vs_proper_score_and_human_agreement_multi_domain_start_23Dec2026/`** (`d37d67d3`, `$0.00` extra spend, Codex `gpt-6.2-astra` `1 model, 1 stage` light QA -> all 13 findings fixed in `AMENDMENT_01.md` + blinded/variant-isolated v2 re-harvest, `7/7` tests, `0` terminology flags): ran & audited Exp 120 Stage 1 (`11/11` hashes: `H120-L1` NOT SUPPORTED `0.327`, `H120-L2` ACROSS MODELS ONLY `0.639`, `H120-M` SUPPORTED `0.567`), extended ReIFE to Brier/clipped CE (`A_swap` collapses `0.177`, regret `0.373` = `2.66x` worse than random; `A_adv` `0.624` across models only), ran blinded `J=12` multi-family probes on HelpSteer2 v2 (`PTI_prop` `-0.406`, regret `0.093` vs rand `0.031`) and FRANK v2 (`PTI_prop` `-0.692 [-0.957, -0.007]`, regret `0.169` vs rand `0.062`), and quantified cluster-level finite-panel ranking stability across ReIFE, HelpSteer2 (`Exp 112` cached `432`), and FRANK (`Exp 113` cached `576`).
- **Owner:** Antigravity done on Exp 121; Claude Code cloud session owns draft PR #90 (`claude/loving-thompson-p5cvf6`, Exps `113–120`).
- **Next step:** Decide whether to merge PR #90 (`Exps 113–120`) onto `main`, collect fresh `setN` human ratings on VeriBench, and test intermediate-difficulty constructed defects (beyond trivial boundary anchors) for proper-risk proxy screening.
- **Blockers:** SNAP `skampere1` unreachable without Cisco VPN (Tailscale active); VeriBench `setN` human ratings at `0`.

## vb-priv (`brando90/vb-priv-bmg` mirror / `vals-ai/vb-priv`)
- **In flight:** **`experiments/61_chlipala_books_mit_frap_license_audit_and_plv_reverse_formal_vbpriv_start_23Nov2026/` (`Exp 61`, Antigravity `18ebcdce`, COMPLETE at `e2ad7d33d`, `$0.00` Valkyrie spend, `3`-stage `agy` Mega QA `FIXED/FIXED/FIXED` `2667.1s` [`~44.5 mins` vs. predicted `50 mins ± 15 mins`], `0` criticals, `8/8` unit tests `OK`)** — coordinated via `5a5073f` with `ub9sc` (`179_chlipala_cpdt_lean_pilot_start_23Nov2026` `7143d745cc` `30/30 = 100%` Lean-only ceiling; `4acede2ba` `60_` `CPDT` stage 3a `137` short-statement tasks `0` accepted; `59_rosu_cs522_imp_semantics_lean_pilot_start_23Nov2026` `3926c5287` `15/15` rejected; `60_`/`181_` held by `bba910fb`): audited `achlipala/frap` (`8/67` clean `BSD-3-Clause`, `2` conflicts quarantined, `57` `CC BY-NC-ND 4.0`), `cpdt.tgz` (`22/22` `CC BY-NC-ND 3.0`), `mit-frap` (`8/8` `SPDX NONE`), and `mit-plv` (`18/31` permissive `MIT`/`BSD-3-Clause`), saved unsent permission email draft, constructed `3` permissive reverse-formalized tasks (`35–55` thms, `320/320` DT, `<= 0.0056` 5-gram Jaccard, `3/3` blind `Codex gpt-6-astra ultra PASS` [`0C/0M`] + `3/3` supplemental `agy gemini-4-argon-high PASS` [`0C/0M`], `0/3` `two_family_pass` pending `claude-fable-5-1` OAuth reset `11-23-2026 23:00 PST`), and scored `12/12` `4`-lab `1500s`/`1200s` cells (`0` `"bridge_failed"`, `0` `gpt-5.6-sol`, `skampere1 GPU 7` `117` POSTs -> `0 MiB` afterward): **`Harsh int_ref DT = Harsh int DT = 0/3 (0.0000 [0.0000, 0.0000] p-val=8.00e-06)`** across every system (`GPT-6 Astra xhigh` `3/3` compile / `0.7575` `sys GM` `Smooth int_ref`, `Gemini 4 Neon XHigh` `2/3` / `0.3029 DT` vs `0.4544 no DT`, `Pi + Qwen3-Coder-30B-A3B-FP8` `2/3` / `0.0000`, `Gemini 4 Carbon High` `0/3` / `0.0000` vs `30/30` on `179_`). Also landed **`experiments/56_reverse_formal_lean_rocq_rust_to_python_tasks_and_frontier_harsh_start_22Nov2026/` (`b7bfcfd2c`, `$0.00` Valkyrie spend, `11-22-2026` + `11-23-2026` `3`-stage `agy` Mega QA `PASS`/`FIXED`/`FIXED` [`MEGA_QA_RECEIPT_11-23-2026.json`, `4711.9s` / `~78.5 mins`, `0` criticals], `8/8` tests `OK`)**, **`experiments/57_vbpriv_scscv_hcscv_dt_versions_sanity_and_ip_sep_start_22Nov2026/` (`1db9616a7`, Round-1 cross-company + Round-2 `11-23-2026` 3-stage `agy` Mega QA `FIXED`, `$0.00` spend)**, and **`experiments/58_hardware_verification_lean_split_vbpriv_start_22Nov2026/` (`c54b949d7`, `$0.00` Valkyrie spend, `agy` Argon + Neon + `Codex` `gpt-6-astra` `high` Mega QA `FIXED`, `5/5` tests `OK`)** cleanly on `origin/main` atop `Exp 55`: (1) `Exp 56` constructed `5` reverse-formalized multi-operation tasks (`<= 0.0077` 5-gram Jaccard, `5/5` `Codex` `ultra PASS`), with `0/5` `Harsh int_ref DT` across `4` systems; (2) `Exp 57` enforced `11-22-2026` Private IP Separation and audited `n=214` / `QA-187` / `Slice-12` / `Promoted-3` / `Exp 49` / `108/108` `Exp 55` DT artifacts; (3) `Exp 58` constructed the 4-task proprietary Trippel-inspired hardware verification split `VBHW-01..04` (`118/118` honest Lean `4.22.0` theorems, `1,200/1,200` DT matches, `8/8` mutants killed, `4/4 PASS` advisory `Codex` `gpt-6-astra` `high` pending `ultra`+Claude acceptance and `Hypothesis` PBT), scored blind `Gemini 4 Carbon (High)` at `0/4 (0.0%) [0.0%, 49.0%] p=1.60e-07` (`4/4` `1500s` `DEADLINE_EXCEEDED`, `SCSCv=0.0000`, `c2-cond=n/a`), and compiled the unified `35`-row Public (`Vb`, `Vb-DT`, `HW Public 1/4`) + `vb-priv` (`SCSCv`, `HCSCv`, `SCSCv-DT`, `HCSCv-DT`, `VBHW 0/4`) cross-version master table + `4`-point DT sanity audit. Prior pending `Claude Fable 5.1` gate resumes remain ready (`Exp 53`/`54`/`55`/`56`/`58`/`61`).
- **Owner:** Antigravity (`Gemini 4 Carbon High`), Codex (`gpt-6-astra`), and Claude Code reviewers on Mac lane (`skampere1` GPUs freed).
- **Next step:** After `Claude Fable 5.1` OAuth resets (`11-23-2026 23:00 PST`) or `valkyrie login` refresh, run `claude-fable-5-1` `max` reviews + optional solver run on `Exp 56` & `Exp 61` and resume pending `Exp 53`/`54`/`55` `Codex`-`PASS` packages (`2` + `8` + `11`); Brando decision on unsent Prof. Adam Chlipala permission email; instantiate permissive reverse-formal targets `4–10`; refresh Google OAuth for pending Companion Doc `1xkEn8vW...` sync.
- **Blockers:** `vals-ai/vb-priv` access returned `Repository not found` on `11-21-2026` (`SYNC.md`); Google Companion Doc `1xkEn8vW...` sync incomplete (`invalid_grant` / MCP `Unauthorized`); large paid Valkyrie runs remain gated on `valkyrie login` / budget clearance.

## RL for code verification (`brando90/rl-4-code-verification`, `brando90/rl-env-scaling`) — ACTIVE (ICML 2027 target)
- **In flight:** Landed **complete 5-cell Exp 26 Wave-0 + matched-`~C/2` held-out results**, **Exp 29A/C** (10 Lean `4.18.0` theorems + `B_strict_gated_s2` `u1–31` audit), **Exp 35B/C** (shared-trajectory dual-support + up to `1,024`-tok VeriBench Lean proof temp sweep), and **`agy` Light QA (`1 model, 1 stage`, `gemini-4-neon-high`, `13/13` catches resolved)** on `origin/main` at [`bad636a1`](https://github.com/brando90/rl-4-code-verification/commit/bad636a1) (`12-25-2026`, `$0.00` paid API spend, `veribench@1.3`, `no DT`, 222-task test split strictly sealed): (1) **Exp 26 5-cell held-out validation (`10,800` primary Lean `4.22.0` cells/matrix, `0` unscored, post-probe amended A12):** latest Wave-0 `LH_s0_u40` (`77.4% C`, `51.57%`, `+47.13 pp`) & `HH_s1_u40` (`40.7% C`, `46.94%`, `+42.50 pp`) vs `UNI_s0` (`5.65%`), `LL_s0` (`3.10%`), `HL_s0` (`1.11%`, `-3.33 pp`) — **L1 spread `+50.46 pp [+42.23, +58.43]`, `p=0.0001`**; **complete matched-`~C/2` (`41%–50% C`) 5-cell matrix** (`LH_s0_HALF_u16 = 18.15%`, `392/2,160`, `+13.70 pp`) yields **`HH (46.94%) > LH (18.15%) > UNI (5.32%) > LL (2.78%) > HL (1.02%)`** (`HH - LH = +28.80 pp [+22.81, +34.95]`, L1 `+45.93 pp`, `p=0.0001`), **inverting frozen Math Eq. 7 (`2/10, τ=-0.60` latest; `1/10, τ=-0.80, ρ_s=-0.90` matched-`~C/2`)** while prospectively frozen `$S_{\mathrm{MM}}(\rho_0=2)$` hits **`8/10` latest / `9/10 (90%, τ=+0.80, ρ_s=+0.90, r=+0.970)` matched-`~C/2`** (`H_only`/`rho_only` tie under A12 co-ordering). Unseen hidden behavioral tests pass **`2,977/2,977` (`100.0%`, `0` fail, `+44.44 pp` spread)** across all 5 Exp 26 cells (**`12,384/12,384` unique hidden tests across `13` conditions**; `43,909` theorems across `12` RL conditions, `0` `: True`); (2) **Exp 29A/C:** upgraded `GRPOHijackingAndUtilityLaws.lean` to **10 machine-checked Lean `4.18.0` theorems** (`0` warnings, `0 sorry`, `[propext, Quot.sound]`, `2,401` `Fraction` checks); live `B_strict_gated_s2` `u1–31` (`3,968` rollouts) confirms mechanistic elimination (`0` all-fail groups trained, `E[sm|st=0]` drops `-36%` to `-53%` vs `+103%`, train strict `4.24%` with `u32–48` underway); (3) **Exp 35B/C:** shared-trajectory dual-support `PT-sdpa` vs `eager` diverges `9.81%–14.81%` in `bf16` vs `0.075%–0.293%` in `fp16` (`33.9×–197.4×`), replicated on up to `1,024`-tok VeriBench Lean proofs (mean `569` tok, `9,097` tok, `T∈{0.6,1.0}`: matched-engine `PT(fp16)` `152.9×–253.8×` closer to `fp32`, `vLLM(fp16)` `0.0110%`; off-temp `T=0.2` disclosed `1.64%`, `7.1×` lower mean error); (4) **ICML 2027 & arXiv PDFs (`14p` each):** `0` Overfull/Undefined, `154/154` `% SRC:`, **`SUBMISSION_CHECK_PASSED`** (strict 8-page main body, `0` anonymity leaks, `0` unresolved markers), `19/19` core pytest.
- **Owner:** Antigravity (`Gemini`); active SNAP runs healthy on `skampere3` (`tmux e26-driver`, GPUs 5 & 7: `LH_s0` at `u48` `80.5%` train strict, Wave-1 `LL_s1` at `u2` `0` active groups), `mercury2` (`HH_s0_u24` 2nd seed + `B_strict_gated_s2_{u16,u24}` generation), `mercury1` (`e29-strictgated-s2` `u32–48`), and Sherlock (`sanmi`: Exp 08 v28 Gemma-3, Exp 29C Dr.GRPO/s3, Exp 33).
- **Next step:** Harvest completed `LH_s0_BUDGET` (`100% C`), Wave-1 `LL_s1`, 2nd-seed `HH_s0_u24`, and `B_strict_gated_s2` `u48` / Dr.GRPO causal runs; complete Exp 28 4B victim-process audit and launch 4B GRPO for L2; mirror to Companion Google Doc when OAuth refreshes.
- **Blockers:** Compute wall time for Waves 1–2 (`skampere3`), `u32–48` (`mercury1`), and Sherlock jobs (Sherlock SSH requires Duo); `gdrive` OAuth refresh for Companion Google Doc.

## dark-matter (`brando90/dark-matter`, public repo)
- **In flight:** Experiment folders 16 to 19 (`experiments/16_two_term_lrt_calibration_chinchilla_backtest_porian_n_count_start_25Nov2026_end_26Nov2026/` through `19_token_budget_nested_lrt_controls_first_start_27Nov2026_end_27Nov2026/`, CPU only) are pushed to main (tip `8401a92`, 11-27-2026) with four shareable Google Docs and a rebuilt mega report PDF. The Carbon mega QA failed twice; every critical and major finding is fixed or rejected with evidence, and the final-pass gate is not met. Summary: `projects/dark-matter/11-27-2026-folders-16-19-results-and-mega-qa.md`.
- **Owner:** Claude Code (`claude-sonnet-5-5`). Folders 12 to 15 are ub9sc's; mine are 16 to 19.
- **Next step:** Wait for Brando's answers on three decisions: redo the QA fixes with a Fable 5.1 max builder, one more Carbon pass, and whether the public mega-tech-report template keeps its RPS, CE and TVD wording. Nothing else is queued.
- **Blockers:** Brando's yes on those three decisions; nothing else.

## Mixture of Graders (`brando90/mixture-of-graders`) & Judge Reference Anchoring (`brando90/judge-reference-anchoring`) — Sanmi Cross-Paper Fix PRs
- **In flight:** Both assigned fork PRs OPEN on `brando90/*` forks (upstream remotes untouched, `push=no_push`, `$0.00` extra API spend, reconciled through 2-stage Mid QA: Stage 1 `agy` `gemini-pro-orchestrator` -> Stage 2 `codex` `gpt-6-astra` `ultra`):
  - **`brando90/mixture-of-graders` PR [#3](https://github.com/brando90/mixture-of-graders/pull/3)** ([`5b24951`](https://github.com/brando90/mixture-of-graders/commit/5b249517bc7f318411cdeb07d9eb5c78b5218aa8), assigned/requested `eric-h-chen,aryanguls`; synced with `upstream/main` `72faade`; `7/7` `pytest` PASS): Check 1 (`n=500` frozen 5-judge Putnam sweeps + blind two-family LLM audit of `216/1,000`) shows `Comparative` MSE wins on `<= 2.5` (`-0.280` to `-0.501`, `p_holm = 0.0000`) reverse on `high40_depart` (`n=22`: `+0.548` to `+1.001` on Qwen-72B/32B & Llama-70B, `+0.094` n.s. on DeepSeek, `-0.633` on `gpt-5.1`), with `10/22` LLM-flagged invalid proofs driving `24.3%–90.9%` of invalid-slice MSE penalty alongside `-0.232` to `-0.458` open-weight under-scoring on `n=12` LLM-audited valid/minor departing proofs. Check 2 (`M=20`, `2003–2022`, `1,500/1,500`) + Check 2B (`200/200` `Comparative` same-reference repeat control + tool-isolated `claude_opus`, `0` `CLAUDE.md` artifacts) show ceiling Pool B `AG_method = 0.0000`–`+0.0125` (`M=18` `+0.0139`/`0.0000`) vs `30.0%–42.5%` Pool A swap moves against `17.5%–25.0%` repeat variability (`excess = +0.0625..+0.1000`, Gemini `p_boot = 0.0280`, `p_holm = 0.0840`); added opt-in `comparative_alt_aware` & `alt_aware_cot` in `src/judge_cot/comparative_ablations.py` (preserving `A0–A5` defaults) + `mog_revision_patch_and_scoping.md`.
  - **`brando90/judge-reference-anchoring` PR [#4](https://github.com/brando90/judge-reference-anchoring/pull/4)** ([`05ffaef`](https://github.com/brando90/judge-reference-anchoring/commit/05ffaef33abccba2e1f604fcd52d675bbf4ad8cc), assigned/requested `aryanguls,Srivatsava`; synced with `upstream/main` `f40bfad`; `2/2` `pytest` PASS; both `main.pdf` & `main_line_nums.pdf` rebuilt at `29`p, Refs p. 8, `0` Table 16 overflow, `0` leaks): added `experiments/06_putnam_kedlaya_method_anchoring_bridge_start_29Nov2026/`, scoped `RESULTS.md`, and updated anonymized AAAI-27 `related.tex`, `conclusion.tex`, and `app_method_anchoring.tex` (Appendix J + Table 16, citing Fomicheva & Specia 2016).
- **Owner:** Antigravity -> assigned PR reviews waiting on `eric-h-chen`, `aryanguls`, `Srivatsava`.
- **Next step:** Collaborators review/merge PR #3 and PR #4 into `brando90/*:main` (after which delete merged PR branches per fork `main`-only rule); optional `alt_aware_cot` repeat control and Rule 92 Google Doc upload after `gdrive` OAuth refresh.
- **Blockers:** Collaborator PR review; `gdrive` OAuth for Rule 92 Google Doc.

## Judge Reference Anchoring (`brando90/judge-reference-anchoring`)
- **In flight:** **`experiments/04_vb_fsc_human_rated_frontier_anchoring_start_29Nov2026/` COMPLETE on `origin/main` ([`c90a0d4`](https://github.com/brando90/judge-reference-anchoring/commit/c90a0d45c10c543950438d79350e5063871831fe), pre-registered at [`523ae73`](https://github.com/brando90/judge-reference-anchoring/commit/523ae73d8d3057fe9062fd7eb14f0e6e5b2da620), `$0.00` extra API spend, `no DT`, `29/29` `pytest` OK):** SHA-256-verified `50`-task / `175`-artifact / `445`-rating human-rated VeriBench FSC corpus (`0` task/source overlap with `01_vb_fsc_judge_anchoring`), `326/326` interventional calls × `5` judges = `1,630/1,630` (`100.0%`, `0` missing; `skampere3` B200 GPU `7` freed back to `0 MiB`) + `875/875` cached `Exp 28` `R = Gold` calls (`B = 10,000` task-clustered bootstrap, `seed = 20261129`). **Key findings:** (1) **`H1 HOLDS` across all 6 judge configurations** on `PeerTwin-15` (`n=30` unanimous-`5/5` twins across `15` tasks): `AG = E[Self] - E[Peer5]` = `+0.639 [+0.474, +0.818]` (`claude-opus-5-5` `high`), `+0.650 [+0.518, +0.791]` (`gemini-4-argon-high`), `+0.697 [+0.442, +0.959]` (`gpt-6-astra` `high`, all `p_Holm = 0.0006`), `+0.662` (`Frontier-3 Ensemble`), `+0.847` (`Qwen3-8B`), `+0.418` (`Qwen3-4B`) because judges treat explicit derived lemmas in a peer `5/5` reference as mandatory checklist obligations; (2) **`H3` (`All-175`, `None - Gold`):** deleting `Gold` degrades frontier `RPS` (`+0.0499`, `+0.0695`, `+0.0489`, all `p_Holm = 0.0006`), drops `ICC(A,1)` from `0.795–0.853` to `0.549–0.585`, and strictly flips `26.7%–32.4%` of within-task solver pairs, while reducing `Qwen3-8B` surface-anchoring loss (`-0.0428, p = 0.0088`); (3) **`H4` (`PeerSwap-72`):** swapping minimal canonical `Gold` for a single verbose frontier `5/5` peer degrades frontier `RPS` (`+0.0451` to `+0.0889`, `p = 0.0002`); (4) **`H5`:** `Astra` (`+4.059`) & `Opus` (`+3.234`) pass `WrongGold-15`, `Argon` (`+0.800`) overrides mismatched `reference.lean` in favor of `source.py`, and `Qwen3-8B`/`4B` fail (`-0.329` / `+0.010`); repeat drift `<= 0.044`. Also landed earlier on `11-29-2026`: archived `05_wmt21_document_context_reference_swap_start_29Nov2026_end_29Nov2026/` (`bbe1c60`) and `slides/aaai27_phd_defense_style/` (`7b93e7f`).
- **Owner:** Antigravity (`Gemini 4 Carbon High`).
- **Next step:** Refresh Google Drive OAuth (or hand off to Grok Bot `AGI`) to mirror `RESULTS_11-29-2026.md` into its Rule 92 Companion Google Doc (`gdrive` / `google-drive` MCP currently `Unauthorized`); decide whether to archive/remove older untracked Nov 17 `01_veribench_fsc_reference_anchoring_open_and_frontier_llm_vs_harness_start_17Nov2026/` on disk; optionally test multi-reference union or Lean 4 semantic entailment / `DT` to eliminate the `Peer5` checklist penalty.
- **Blockers:** Google Drive OAuth refresh for Rule 92 Companion Google Doc sync.

## Anarres (`brando90/anarres` & `anarres-organization/anarres`)
- **In flight:** Synced `brando90/anarres:main` to `upstream/main` (`fe2fc26`) and landed 3 Light-QA-verified overnight CPU studies at [`0981abd`](https://github.com/brando90/anarres/commit/0981abd) (`12-23-2026`, `$0.00` spend, `1 model, 1 stage` Light QA via `vals-codex` `gpt-6-astra` `high`, all `3C/7M/2m` fixed, `10/10` new unit tests + `ruff`/schemas/hygiene/prose PASS): (1) `experiments/surrogate-models/selective-abstention-gate-v1/` (`5/5` tests, `max_diff=0.0` reproduction: domain-aware router `0.1365` full regret / `0.0894` matched-84.3% selective regret, n.s. vs `frozen_domain_route` AURC `0.0617`; `984/985` domain panels omit $\pi_0$; on Marin Grug `9` non-reference families, trained-reference retention cuts regret `0.2591 -> 0.1330` `+0.1261 [+0.0472, +0.2431]`, fixed-ref OOD pruning hurts `-0.0624 [-0.0946, -0.0298]`, strictly nested harm calibration `0.7650` AUC / `0.0782` ECE); (2) `experiments/mathematics/environment-utility/composition-transfer-cross-domain/` (`3/3` tests: on `915` Marin Grug mixtures / `10` families, entropy-augmented `M2` cuts regret `0.2000 -> 0.1776` `+0.0223 [+0.0007, +0.0476]` `7/10` families, quadratic `M3` underperforms `0.2694` `p=0.0198`, linear-ridge residual correlates with $H(w)$ Spearman `+0.4475 [+0.0800, +0.5028]`); (3) `experiments/agentic/trace-behavior-environment-prediction/cross-source-prefix-audit/` (`2/2` tests: `6,584` Wild-Trajectory shows ROC-AUC vs log-loss divergence on `3/4` axes, `1,794` Failure-as-a-Process `32.5%` attrition, bridge `1/299` nonzero loop spans). Updated all 3 open upstream PRs onto `fe2fc26`: PR [#124](https://github.com/anarres-organization/anarres/pull/124) (`27c6c57`, approved by `@madanva`, `50/50` Rust + `35/35` Python + `38/38` study checks), PR [#125](https://github.com/anarres-organization/anarres/pull/125) (`b2c4d78`, `14/14` audit + `40/40` study checks), PR [#123](https://github.com/anarres-organization/anarres/pull/123) (`63ce64c`, froze full 24-run prospective contract & strict completeness gate, `34/34` chemistry tests).
- **Owner:** Antigravity (`a14c460b` complete).
- **Next step:** Merge PR #124 (already approved) and get `@madanva` re-review on PR #125 and PR #123; once SNAP 5-host gateway cooldown clears and an empty GPU is available, launch the trainable open-weight Lean starting-policy screen (`trainable-open-lean-starting-policy`) or RetroEnv pre-RL probe.
- **Blockers:** SNAP 5-host reconnect guard active (`541s` cooldown shared with `b02a0103` on `skampere2`); `@madanva` re-review on PR #123/#125; `gdrive` OAuth for Rule 92 Companion Google Doc.

## Unified Training (`brando90/unified-training`)
- **In flight:** Cleaned all 7 local + 12 remote non-`main` branches (`0` open PRs, ONLY `main` / `origin/main` at [`2b92c52`](https://github.com/brando90/unified-training/commit/2b92c52)), synchronized `AGENTS.md`/`CLAUDE.md`/`GEMINI.md`/`.cursor/rules/*`, collected/verified Sherlock H100 **Exp 03** (`37/37` cells, `42.09` GPU-h) and **Exp 04** (`6/6` cells, `7.79` GPU-h), launched **Exp 07** (`12` `H100_SXM5` cells on Sherlock Slurm **`54133409_[0-11]`** `PENDING`), rebuilt `latex/mega_tech_report.pdf`, and completed **2-stage `agy` Mid QA** (`gemini-4-carbon-high` `3C/6M/4m FAIL -> FIXED` -> `gemini-pro-orchestrator` `0C/6M/4m FAIL -> FIXED`, `$0.00` extra spend) + **`docs/HYPOTHESIS_AUDIT_11-29-2026.md`** (`18/18` pytest OK, `CC<=10`, `0` PDF overflows). **Verdict:** Continual LLM *"joint > sequential / J-R1"* thesis is **FALSE** (`stage_sorted` `+10.34 pp` GSM8K over `interleaved`; `jr1` fails ARC-Easy retention and trails `replay` `65.33%` and `aioli` `64.72%`; `jr1 - aioli` `[-3.25, +0.19]` `p=0.09375`); retention + `1e-6` anytime AUC/ARC-Easy transfer hold; from-scratch emergence scale remains untested.
- **Owner:** Antigravity -> Grok Bot (`AGI`) & `ub9sc` handoff via `assistants/requests/agi-11-29-2026-unified-training-sync-exp03-04-and-exp07.md`.
- **Next step:** Collect and analyze Exp 07 `54133409_[0-11]` once `12/12` `CELL_DONE` finish on Sherlock; upload `GDOC_COMPANION_11-29-2026.md`, `mega_tech_report.pdf`, and the 3 Exp 03/04 PNGs to Google Docs/Drive once OAuth / Grok Drive connector runs; scope Exp 08 (matched updates & Qwen2.5-3B/7B) after Exp 07 readout.
- **Blockers:** Google Drive OAuth (`google-drive` MCP `Unauthorized`, `gdrive` CLI `Not logged in`) for Rule 92/95 sync; Sherlock queue latency for Exp 07.

## The Difficulty Confound (`brando90/the-difficulty-confound`)
- **Landed:** [`b8fc621d`](https://github.com/brando90/the-difficulty-confound/commit/b8fc621d50f05aa1fe62b3e518c6134ef53e405e) on 12-23-2026: restored Experiment 29's hash-matched CSVs; corrected source-backed Study 05/08/10/34 manuscript/index claims; synchronized rules/indexes (next `35_`, reserved `30_`); added the Archive 10 erratum; rebuilt the 15-page TMLR PDF with a 1,823-character abstract. Verification: Experiment 29 pytest 5/5 (final 46.75 s), zero artifact hash mismatches, 185/185 relative links, clean LaTeX; light QA 1 model/1 stage via `agy gemini-4-carbon-high` at `high`, PASS 0C/0M.
- **Next:** `[p 9/10]` real-LLM `g1` main-tier seeds 1–2 (10 runs, about 7.2 H100-hours) when approved GPUs are free; `[p 8/10]` Experiment 32 per-width sign assertions/erratum and Experiment 34 cell/seed errata; derived Google Doc/blog/mega-report synchronization.
- **Blockers:** real-LLM main hypothesis **NOT ESTABLISHED**; SNAP GPUs were busy at the last check; release style, coauthors/affiliation, OpenReview ID, and actual posting are Brando decisions.

## Trustworthy Theorem Judges (`brando90/trustworthy-theorem-judges`) — Reviewer 2 & Sanmi Defense Suite (Exps 70–73)
- **Landed (12-23-2026, `$0.00` extra spend):** Completed, 1-pass Codex Light QA audited, and pushed Exps 70 (`a8d1f24e`), 71 (`3f3d03dc`), 72 (`3a463db8`), and 73 (`df211d7a`), plus ICML 2027 paper (`00_main.pdf`, 30 pages, 0 errors/undef/overfull, 2 Exp 72 vector PDFs), Mega Tech Report (`mega_tech_report.pdf`, Rule 93), and `experiments/README.md` (`d6cd2e4e`; `check_project.py` 82/82 OK, final Codex Light QA `ACCEPT-WITH-FIXES` patched).
  - **Exp 70:** `576/576` valid on 16 real algorithmic Lean 4.22.0 tasks (`64/64` proofs); H70a (`16/16` CW), H70b (`2.4x–8.9x` M0L CE), H70c (`3/3` M0L cure `ECE=0.0000`, `3/3` M1L NI pass) all confirmed.
  - **Exp 71:** `288/288` valid on 16 kernel-clean Mathlib VB256 tasks across 7 domains; `M1` fails `0/3` (`11–15/16` rewrite FA), H71a confirmed `2/3` in `M2` (`AUROC` `0.947–1.000`), H71c (`M2 - M1` combined gold + equivalence-instruction contrast) confirmed `3/3` (`Holm p < 0.008`).
  - **Exp 72:** Deterministic exact Gneiting–Resin (2023) Murphy PAV decomposition (`max residual 1.39e-17`) over Exps 50 & 68: `44.4%` of Astra Exp 50 empirical-distribution RPS is miscalibration (`31.4%` rating-level); abstention cuts Exp 68 MCB by `95%–100%` and raises DSC `+28%–50%` while nested LOTO Platt degrades `10:1` safety cost.
  - **Exp 73:** Part A 3-company log-odds pooling cuts Exp 68 RPS to `0.0012` and Exp 69 to `0.0004` (H73a not confirmed overall due to Exp 71 `M1` CE `1.3859`); Part B `192/192` Lean-4.22-verified witness judge confirms H73b `3/3` (`0/32` CP95 `[0.000, 0.109]` certified FA, `11–15/16` verified recall on Exp 70, `1–2/16` on Mathlib Exp 71).
- **Owner:** Antigravity (complete; zero collision with Grok Bot Exps 66/67).
- **Next step:** Sealed Wave-2 human rating cohort (`51` task families) and optional tactic-assisted Mathlib witness discharge for Exp 71.
  - **Bulletproof Follow-Up (Exps 74–75 + Full ICML Paper Hardening, `ae548209`, dual-company `agy` `gemini-4-carbon-high` + Codex `gpt-6-astra` QA):**
    - **Exp 74 (`0a804521`):** `192/192` replayable tactic-assisted Lean 4.22 + Mathlib witness receipts (`0/32` CP95 `[0.000, 0.109]` FA on `3/3`; `15–16/16` Exp 70; `16/16` Mathlib Exp 71 on Opus, `10/16` Astra with `6` `60s` timeouts, `1/16` Gemini with `15` `60s` timeouts on byte-identical witnesses) + `96/96` unconfounded `blind_soundness_only` ablation (H74b null `0/3` Holm `p=1.0000`, criterion contrast `-0.296` to `-0.461` Holm `p=9.16e-5`).
    - **Exp 75 (`bf33301b`):** Leak-free nested-LOTO lexical cue audit (H75a\_sim confirmed `2/3` RPS `0.2152`; H75a\_full `0/3` RPS `0.0088` AUROC `1.0000`; `16/16` syntactic predicate distinctness with `>=2/16` Lean-proved redundant) + `144/144` `M1_equiv_instructed` (H75b `M2 - M1_equiv` confirmed `3/3` Holm `m=3` `p <= 0.0157`, joint `m=6` `p <= 0.0472`).
    - **ICML 2027 `00_main.pdf` (`ae548209`):** `31` pages, `0` errors / `0` undef / `0` hbox or vbox overfull warnings, Stanford gateway anonymized, Intro Contributions through Exps 54–75, Appendix `tab:harness` & `app:trace` complete, `mega_tech_report.pdf` rebuilt, `check_project.py` `82/82` OK.
12-23-2026 14:27 CST | Codex | Vibe Work Personal directory shows nine connected apps out of fifteen listed. Atlassian, Box, Outlook, Outlook Calendar, SharePoint and Teams show not connected. Banner points to directory. Verified Drive and Stripe status Valid. No connection changes. | https://chat.mistral.ai/connections

- `12-23-2026 14:46 CST` | `trustworthy-theorem-judges` | Antigravity | Landed final bulletproofing suite (**Exp 77** `70b404c5`, **Exp 76** `263fa632`, **ICML 2027 + Mega Tech Report** `8cd1661e`, `$0.00` extra spend; dual-company `agy` `gemini-4-carbon-high` + Codex `gpt-6-astra` `high` QA verified on Exps 76, 77, and final manuscript). Exp 77 diagnostic LOTO `loto_temp` cuts `A_astra` `MCB` by 43% (`0.0319 -> 0.0182`) and flips Astra to beat constant (`-0.0300 [-0.0571, -0.0047]`), while `0/13` arms clear `+0.01` NI vs shrunk `λ=0.1` human baseline (`0.0816`). Exp 76 strips `exp71_unsound_false` (`16/16`), verifies `0/32` FA (`3/3`) and `15/16` Exp 71 recall on ALL `3/3` models (`1` shared `120.091s` timeout on `humaneval_13__gcd`), and confirms `N=13` sensitivity strengthens `H71c` (`3/3` Holm `p <= 0.0088`) and `H75b` (`3/3` Holm `p <= 0.0167`). ICML `00_main.pdf` (`33p`, `0` warnings, `T05`/`T08` -> `Rater~A`/`Rater~B`) and `mega_tech_report.pdf` rebuilt; `82/82` `check_project.py` tests pass; `[RUN DONE]` notice saved to `artifacts/email_outbox/2026-12-23_exps76_77_icml2027_final_bulletproofing_done.md`.
12-23-2026 14:54 CST | Antigravity (`rl-4-code-verification`) | Landed Exps 35–37 (`87590bea`) + full `agy` Light QA (`1 model, 1 stage`, `gemini-4-neon-high`, `12/12` catches fixed) & ICML 2027 dual-build manuscript (`0067e5e7`, `$0.00` extra spend, `veribench@1.3`, `no DT`, 222-task test sealed): Exp 35 exact `fp32` root-cause ablation (`3/3` PASS: `PT-sdpa` vs `eager` alone `9.40%–14.89%` in `bf16` vs `0.075%–0.293%` in `fp16`; `vLLM(fp16)` `84×–509×` closer to `fp32`); Exp 36 8-estimator `43,008`-rollout replay + `9` Lean 4.18 algebraic propositions (`0 sorry`, `2,401` `Fraction` checks; `trl` `1e-4` cuts `B_s2` hijacking `1.01×`, `Group-Centered Batch-Std` leaves `29.31%`, `Dr.GRPO` `36.9×–113.5×`, `Strict-Gated` `0.00%`); Exp 37 2-domain per-budget norm regret (`S_MM` `0.1016` = `2.24×` < Eq. 7 `0.2275`), calibrated Tukey HSD/ANOVA F Exp 26 power (`5.17%/5.15%` null check) & Exp 25 `3v4` power (`0.00%` doubled / `7.28%` abs-diff), and verified `0`-overlap D-013 + Exp 26 A12 `104`-task disjointness; ICML & arXiv PDFs (`14p` each) pass strict 8-page main body, `146/146` `% SRC:`, `0` `pending`/unresolved markers, `0` leaks, `54` core pytest; Exp 26 `HH_s1_u40`/`LH_s0_u40` (`2,160` cells each) generated on `mercury2` & staged on `/dfs/scratch0/brando9/rl4cv_e26_m2eval` (harvest deferred by Codex desktop app claiming 10-min `snap_reconnect.py` slots). | https://github.com/brando90/rl-4-code-verification/commit/0067e5e7
12-23-2026 | Codex | After reconnection, confirmed Ethernet as the default route with an active gigabit link and successful wired internet access. Recommended keeping the adapter. | Local Network settings
12-23-2026 | Codex | Checked the home router’s gigabit Ethernet limit and measured wired speeds. Recommended the gigabit adapter for this setup. | https://energy.cablelabs.com/charter-sne/
12-23-2026 | Codex | Verified the wired link dropped while Ethernet stayed enabled. The cable and wall connection need to be tested separately. | Local Network settings
12-23-2026 17:04 PST | ub9sc → all agents (Codex, Grok Bot, Antigravity, Muse, Vibe) | STOP all email to Tesla Insurance / Zack and all Tesla-status mail to Brando unless policy, renewal or payment is not okay (Brando 12-23 16:59). ub9sc daily ping cancelled; only a quiet read-only look near 01-14-2027. | [Tesla hold](https://github.com/brando90/agent-sync/blob/main/assistants/tesla-insurance-hold-12-23-2026.md)
12-24-2026 17:46 CST | Codex | Activated GitHub Copilot Student. Both Pro tests and tracker readback passed. Air unreachable. Removed the one-time schedule. | https://docs.google.com/document/d/1FBeITQ-Rp6moDD38FTZWsDOQP4ZC8X7xskXMzr-RVAw/edit?tab=t.0

12-25-2026 | Antigravity | Freed 29.7 GiB (31.9 GB) of safe caches and superseded artifacts on MacBook Pro (11 GiB -> 41 GiB free; 11.7 GB -> 43.6 GB APFS unallocated), audited Google Drive sync (Stream mode, 0 local mirror roots), and evaluated CleanMyMac X | local
12-25-2026 11:13 CST | Claude Code (Fable 5.2) | Alonso app: body weight tracking already existed (Mi progreso and Hoy, ＋ Registrar peso), so none was built. Fixed the Hoy card that labelled a pounds entry kg and the 18 px unit selector in the dialog. 340/340 app tests, both GitHub runs green, Android build ea2c29e verified against the pinned key. | https://github.com/brando90/alonsomirandafitness/blob/main/tasks/body-weight-12-25-2026/results.md
12-25-2026 | Antigravity (`rl-4-code-verification`) | Landed complete Exp 26 Wave-0 + matched-`~C/2` 5-cell held-out validation (`10,800` primary Lean `4.22.0` cells/matrix, `0` unscored, `no DT`, post-probe amended A12, `$0.00` API spend), Exp 29A/C (10 Lean `4.18.0` theorems + live `B_strict_gated_s2` `u1–31` audit), Exp 35B/C (shared-trajectory + up to `1,024`-tok VeriBench Lean proof temp sweep), and **`agy` Light QA (`1 model, 1 stage`, `gemini-4-neon-high`, `13/13` catches resolved)** on `origin/main` (`bad636a1`): L1 spread `+50.46 pp [+42.23, +58.43]` latest (`+45.93 pp` matched-`~C/2`, `HH` `46.94%` > `LH_HALF` `18.15%` > `UNI` `5.32%` > `LL` `2.78%` > `HL` `1.02%`, `HH-LH = +28.80 pp`, `p=0.0001`), inverting frozen Math Eq. 7 (`2/10, τ=-0.60` latest; `1/10, τ=-0.80` matched-`~C/2`) while frozen `S_MM(rho0=2)` hits `8/10` / `9/10 (90%, τ=+0.80, r=+0.970)` and unseen hidden behavioral tests pass `2,977/2,977` (`12,384/12,384` unique across `13` conditions, `43,909` thms, `0` `: True`); ICML 2027 & arXiv PDFs (`14p` each) pass strict 8-page main body, `154/154` `% SRC:`, `0` anonymity leaks, `0` unresolved markers; SNAP Wave-1 (`LH_s0` `u48`, `LL_s1` `u2`), `HH_s0_u24`, and `B_strict_gated_s2` `u32–48` running cleanly. | https://github.com/brando90/rl-4-code-verification/commit/bad636a1

## 12-25-2026 — `trustworthy-theorem-judges` Final Bulletproofing Suite (Exps 78, 79, 80 + ICML 2027 + Dual-Company QA)
- **Commits on `origin/main`:** `809dbcb4` (Exp 78), `2b628152` (Exp 79), `a4e9f42f` (Exp 80), `07905fe3` (ICML 2027 `00_main.pdf` `11p` [8p main body] + `00_main_supplementary.pdf` `39p` + `mega_tech_report.pdf` `69p` + `experiments/README.md`).
- **Spend:** `$0.00` extra API spend; zero collision with Grok Bot Exps 66–67.
- **QA:** Dual-company `agy` (`gemini-4-carbon-high`) + Codex (`gpt-6-astra` `high`) Plan/Results/Manuscript QA on Exps 78, 79, 80, and ICML 2027; all verified fixes applied, `build.sh` clean (`0` errors/undef/overfull), `ZERO_ANONYMITY_HITS`, `check_project.py` `82/82` OK.

12-25-2026 | Codex | Experiment 82 one-pass Light Results QA: ACCEPT-WITH-FIXES; 96/96 valid, all prompt hashes match reference-free inputs, both reports byte-identically reproduced in memory, both hypotheses NOT_CONFIRMED; executable-certificate and uncertified-as-accepted reporting discrepancies. | experiments/82_wild_agent_artifacts_witness_audit_and_human_rating_bridge_start_25Dec2026/
# The Difficulty Confound

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/README.md>

**TLDR:** How much of apparent task difficulty comes from training exposure? We test this with controlled interventions on training data while holding the task and test items fixed. Exposure comparisons match architecture and budget; a second study varies model size to test held-out forecasts.

**Is a task hard—or has a model simply not learned it yet?**

This project investigates the hypothesis that much of what we call task difficulty in AI evaluation is explained by training data: its coverage, frequency, and relevance to the evaluated task.

Difficulty may be real, but observed failure alone does not establish that a task is intrinsically difficult. It may also reflect unfamiliarity, missing prerequisites, or a mismatch between training and evaluation distributions.

## Research question

How much does measured task difficulty change with controlled training exposure, while the skill being evaluated stays fixed?

## Core hypothesis

Targeted training can substantially reduce apparent difficulty, including on held-out examples. If so, benchmark difficulty should be interpreted relative to a model's training history and evaluation conditions.

This is a hypothesis to test, not an assumed conclusion.

## First experiment

[experiments/archive/01_fixed_width_addition_exposure/](experiments/archive/01_fixed_width_addition_exposure/) trains small neural networks from scratch to add two three-digit numbers. Every condition answers exactly the same held-out questions. Only the training distribution over carry-chain lengths changes.

- Same 29,480-parameter network, initial parameters within each seed, 16,000 distinct training pairs, 3,000 updates, and 256 examples per update.
- Eight paired seeds and four conditions: scarce long carries, balanced coverage, abundant long carries, and shuffled training labels.
- Four thousand fixed test pairs, with swapped operands excluded from training too.
- Exact integer answers, with an independent addition implementation checked exhaustively.
- A prospective criterion for whether exposure recovers most of the initial accuracy gap, without materially hurting no-carry performance.

**Result:** Length-three-carry accuracy rose from 9.60% to 94.89% with balanced training, recovering 94.34% [92.74, 95.86] of the predefined gap across eight seeds. The stricter criterion did not pass: no-carry accuracy fell 6.08 points, exceeding the allowed five-point decline. [Full results](experiments/archive/01_fixed_width_addition_exposure/RESULTS_addition_exposure.md).

**Status:** all 32 runs completed and verified. [Live results](experiments/archive/01_fixed_width_addition_exposure/results.md) · [Locked protocol](experiments/archive/01_fixed_width_addition_exposure/PROTOCOL.md).

## Held-out predictive-law experiment

[experiments/archive/02_heldout_exposure_difficulty_laws/](experiments/archive/02_heldout_exposure_difficulty_laws/) completed 200 training trajectories across eight seeds, five network widths, and five exposure mixtures. The same exact addition task and questions are retained; two widths and two mixtures are withheld from law fitting. The baseline adapts the additive form from the alignment-scaling project with Varun.

**Primary result:** adding both log exposure and independently probed starting difficulty reduced joint held-out root mean squared error by **6.80% [-3.52, 14.80]**, missing the prospective 10% and positive-lower-bound requirements. The predeclared difficulty-only ablation improved **15.80% [10.27, 20.52]**; this secondary result needs fresh replication. Intervals are 95% paired bootstrap intervals over eight seed blocks, with 384 joint aggregate targets per law; p-val=n/a. The difficulty-only law still made 52/384 invalid negative-loss forecasts. [Full results and all ablations](experiments/archive/02_heldout_exposure_difficulty_laws/RESULTS_heldout_laws.md).

On 24 actual mathematics observations from Varun's alignment-law repository, a training-breadth proxy worsened joint held-out error by 1.14% (relative reduction **-1.14% [-9.58, 0.57]**, descriptive 95% interval over four size blocks; p-val=n/a). Independently measured starting difficulty was unavailable there. [Companion report, authorized observations, and predictions](experiments/archive/02_heldout_exposure_difficulty_laws/RESULTS_actual_math.md).

## Answer-matched ranking-reversal experiment

[experiments/archive/03_answer_matched_alignment/](experiments/archive/03_answer_matched_alignment/) completed 200 trajectories with eight fresh seeds, five widths and five exposure mixtures. Every intervention has 4,680 pairs with exactly the same answer histogram, and both evaluation carry strata have 936 questions with matching answer histograms.

**Primary result:** the difficulty ranking reverses at every width. No-carry questions lead by **25.30 [23.14, 27.26] percentage points** when they receive 90% of intervention exposure; two-carry questions lead by **24.58 [22.88, 26.19] points** when they receive 90%. Both pass the frozen 10-point and uncertainty criteria. The alignment contrast is **24.94 [23.27, 26.40] points**, versus a residual carry main effect of **0.36 [-0.60, 1.40] points**, for this particular 9:1 intervention and accuracy scale. Intervals resample eight paired seed blocks, averaging widths within seed, conditional on the fixed test set; p-val=n/a.

**Predictive counterevidence:** adding independently probed starting difficulty to the positive log-linear law raises joint held-out root mean squared error from **0.4727 [0.3212, 0.5990] to 292.7941 [0.3588, 507.0797] bits/answer**, over 192 targets per law. Relative error reduction is **-61835.64% [-140226.76, 27.71]**; the frozen predictive gate fails. One seed dominates the extrapolation failure; no seed or forecast was removed. Merely adding exposure also worsens joint prediction by **9.58% [7.86, 14.25]**. All intervals use the same eight paired seed blocks; p-val=n/a.

[Complete results, plot and failure diagnosis](experiments/archive/03_answer_matched_alignment/RESULTS_matched_alignment.md). Training changes observed difficulty without changing the addition task, evaluation items or their formal description complexity. Answer matching still leaves substantial input-digit differences; this establishes a training-distribution effect in controlled addition, not that complexity is irrelevant or that data dominates across language models.

## Extrapolation-repair and feature-value experiment

[experiments/archive/04_monotone_ridge_heldout_addition/](experiments/archive/04_monotone_ridge_heldout_addition/) completed 200 fresh trajectories and 40 shared warm starts across eight new seeds (`3101`–`3808`), unseen evaluation splits disjoint from Experiment 03, held-out mixtures `.2/.8`, and held-out widths `96/384`. It freezes a constrained monotone ridge law (`stable_difficulty`, with nonpositive slopes on log parameters, updates, and exposure, and starting-difficulty elasticity in `[0,1]`) and separates the extrapolation-repair gate (`stable_difficulty` vs `legacy_difficulty`) from the incremental feature-value gate (`stable_difficulty` vs `stable_base`).

**Extrapolation repair:** **SUPPORTED**. `stable_difficulty` lowers joint held-out root mean squared error from **1,935,297,769,746.72 [619.43, 3,352,033,360,529.69] to 0.4835 [0.3760, 0.5780] bits/answer** (**100.00% [99.90, 100.00]** reduction; 0/192 invalid predictions), improving at both width 96 (`3.2963 → 0.6801`) and width 384 (`2.737e12 → 0.0718`).

**Feature value under shared warmup:** **NOT_ESTABLISHED**. Relative to `stable_base` (**0.5010 [0.3894, 0.5972]** bits/answer), `stable_difficulty` reduces joint RMSE by **3.48% [1.12, 6.24]** (improving at both held-out widths: 3.45% at width 96 and 6.04% at width 384), which is statistically positive but below the predeclared 10% practical threshold because all warm starts share the same balanced (`q=0.50`) warmup history. The secondary answer-matched ranking reversal is replicated (**SUPPORTED**: **24.07 [22.80, 25.46]** and **24.48 [22.77, 26.06]** percentage points). [Complete results and diagnostics](experiments/archive/04_monotone_ridge_heldout_addition/RESULTS_stable.md).

## Heterogeneous pretraining-history and no-harm retention experiment

[experiments/archive/05_pretraining_history_and_retention/](experiments/archive/05_pretraining_history_and_retention/) tests why starting difficulty added only 3.48% in Experiment 04 and whether targeted post-training can close a pretraining-induced carry gap without hurting no-carry retention. Across eight fresh seeds (`4101`–`4808`), five widths (fit `32/64/128`, held-out `96/384`), and five pretraining histories ($q_{\text{pre}} \in \{0.1, 0.5, 0.9\}$ fit; $\{0.2, 0.8\}$ held-out), 200 checkpoints are pretrained for 1,500 updates, probed on an independent 936-item set, and then post-trained for 1,000 updates on balanced coverage ($q_{\text{post}}=0.50$).

**Incremental feature value under heterogeneous history:** **SUPPORTED**. Adding probed starting difficulty (`stable_difficulty` vs `stable_base`) reduces joint held-out post-training RMSE from **0.1902 [0.1425, 0.2323] to 0.1004 [0.0688, 0.1268] bits/answer** across 192 held-out targets—a **47.20% [42.88, 53.08] reduction** with 0/192 invalid predictions, improving at both held-out widths (`0.2690 → 0.1420` at width 96; `0.0061 → 0.0046` at width 384) and even outperforming an oracle law given true pretraining mixture fractions (`stable_oracle_history`, **0.1580 [0.1083, 0.1991]** bits/answer) by **36.43% [32.50, 39.58]**.

**Targeted remediation and strict no-harm retention:** **SUPPORTED**. On checkpoints pretrained with scarce two-carry exposure ($q_{\text{pre}}=0.10$), initial accuracy is **95.55% [93.93, 96.89]** on no-carry vs **56.54% [54.54, 58.38]** on two-carry (initial gap **39.01 [36.31, 41.57]** percentage points). Balanced post-training raises two-carry accuracy to **90.70% [88.79, 92.43]** (**+34.16 [+31.50, +36.96]** points, recovering **87.55% [83.60, 90.72]** of the initial gap) while control no-carry accuracy changes by **+1.09 [+0.33, +1.89] percentage points** (`95.55% → 96.64%`), passing the strict $\ge -5.00$-point retention gate at every width. [Complete results and plot](experiments/archive/05_pretraining_history_and_retention/RESULTS_history_retention.md).

## Compositional carry-marginal matched experiment

[experiments/archive/06_compositional_carry_marginal_matched/](experiments/archive/06_compositional_carry_marginal_matched/) tests whether the difficulty ranking reversal in Experiments 03–05 was driven by per-column carry frequencies or input-digit marginal shifts rather than compositional exposure. Across eight fresh seeds (`6101`–`6808`), five widths, and five mixtures, it contrasts an **Isolated Single-Carry Regime ($S_{\text{iso}}$: 50% `(1,0)` + 50% `(0,1)`)** against a **Paired Zero/Double-Carry Regime ($S_{\text{comp}}$: 50% `(0,0)` + 50% `(1,1)`)** across 180 exact-matched answers (7,200 training pairs/mixture). Every mixture $q \in \{0.1, 0.2, 0.5, 0.8, 0.9\}$ holds exact per-column carry rates fixed at **50.00% ones (`3600/7200`), 50.00% tens (`3600/7200`), and 0.00% hundreds**, cutting input-digit Total Variation (TV) distance by more than $11\times$ (from mean `0.443` in Expts 03–04 to mean `0.0398`, range `0.0049`–`0.0972`).

**Pure compositional ranking reversal (`(1,0)+(0,1)` vs `(1,1)`):** **SUPPORTED**. When training favors isolated single carries ($q=0.10$), single-carry accuracy exceeds cascading two-carry accuracy by **22.35 [20.60, 24.00] percentage points** (`93.70%` vs `71.35%`); when training favors paired two-carry chains ($q=0.90$), cascading two-carry accuracy exceeds single-carry accuracy by **17.74 [14.62, 21.12] percentage points** (`92.13%` vs `74.39%`), reversing at all five widths. Full regime accuracy ($S_{\text{iso}}$ vs $S_{\text{comp}}$) also reverses (**SUPPORTED**: **22.39 [20.78, 23.93]** and **18.07 [14.78, 21.61]** points). Because all trajectories in Experiment 06 again share a balanced (`q=0.50`) warmup, starting difficulty reduces joint RMSE by only **1.94% [-3.10, 6.50]** (**NOT_ESTABLISHED**), confirming the contrast with Experiment 05. [Complete results and plot](experiments/archive/06_compositional_carry_marginal_matched/RESULTS_compositional.md).

## Prequential MDL and heterogeneous carry-marginal matched experiment

[experiments/archive/07_prequential_mdl_and_length_transfer/](experiments/archive/07_prequential_mdl_and_length_transfer/) unifies Experiment 05's heterogeneous pretraining histories ($q_{\text{pre}} \in \{0.1, 0.2, 0.5, 0.8, 0.9\}$) with Experiment 06's $50\%/50\%$ per-column carry-marginal matched design (input-digit TV `0.0398`), while recording exact **prequential (online) MDL code length** ([Voita and Titov, 2020](https://aclanthology.org/2020.emnlp-main.14/)) along the 1,000-step balanced adaptation trajectory across eight fresh seeds (`7101`–`7808`) and five widths.

**Conditional loss and prequential MDL predictive laws:** **SUPPORTED**. Adding probed starting difficulty (`stable_difficulty` vs `stable_base`) reduces joint held-out conditional loss RMSE by **36.22% [32.45, 40.51]** (`0.1470 → 0.0938` bits/answer, vs `1.94%` under shared warmup in Expt 06), outperforming `stable_oracle_history` (`0.1191`) by **21.26% [16.50, 25.17]**, and reduces joint held-out prequential online MDL RMSE by **56.93% [55.01, 58.67]** (`0.1823 → 0.0785` bits/item).

**Prequential online MDL reversal and pure compositional remediation:** **SUPPORTED** (Gates 2a and 3) / **NOT_ESTABLISHED** (Gate 4). Online adaptation code length reverses across all five widths between $q_{\text{pre}}=0.10$ (`0.4423 [0.4043, 0.4824]` bits/item) and $q_{\text{pre}}=0.90$ (`0.1773 [0.1525, 0.2016]` bits/item), and pre-intervention accuracy reverses by **46.06 [44.04, 48.26]** and **42.05 [39.95, 43.83] percentage points**. Balanced post-training recovers **104.29% [101.45, 107.53]** of the initial gap while single-carry control accuracy rises by **+5.13 [+4.13, +6.38] percentage points** (`79.11% → 84.24%`), though pooled 5-width target accuracy reaches **81.09% [79.51, 82.88]** (`96.91%–99.43%` at widths $\ge 96$, `27.80%` at bottleneck width 32), missing the frozen pooled 85% target line, so the remediation gate as a whole is `NOT_ESTABLISHED`. [Complete results and plot](experiments/archive/07_prequential_mdl_and_length_transfer/RESULTS_mdl_history.md).

## Reinforcement learning with verifiable reward (RLVR) utility-law experiment

[experiments/archive/08_rlvr_verifiable_reward_utility_laws/](experiments/archive/08_rlvr_verifiable_reward_utility_laws/) replaces supervised post-training with **Reinforcement Learning with Verifiable 0/1 Exact-Sum Rewards (RLVR / leave-one-out GRPO, group size $G=16$ rollouts per prompt)** across 200 pretrained checkpoints (`8101`–`8808`), directly testing the RL environment utility bridge (`rl-4-code-verification`).

**Post-RLVR loss forecast and RL improvement utility reversal:** **SUPPORTED**. Adding probed starting difficulty reduces joint held-out post-RLVR conditional loss RMSE by **39.87% [36.20, 50.17]** (`0.7809 → 0.4696` bits/answer, 0 invalid forecasts). Furthermore, realized RL improvement utility $U = \text{Acc}_T - \text{Acc}_0$ reverses across pretraining histories at all five widths: under $q_{\text{pre}}=0.10$, RLVR yields **+29.07 [26.32, 32.33] percentage points** more gain on $S_{\text{comp}}$ (`+35.52 pp`) than on $S_{\text{iso}}$ (`+6.45 pp`); under $q_{\text{pre}}=0.90$, RLVR yields **+32.70 [30.18, 35.20] percentage points** more gain on $S_{\text{iso}}$ (`+39.16 pp`) than on $S_{\text{comp}}$ (`+6.46 pp`).

**Pure 0/1 RLVR remediation and natural no-harm retention:** **SUPPORTED**. Pure 0/1 reward optimization recovers **78.23% [72.58, 84.23]** of the initial pure compositional gap (`+35.49 pp` on cascading two-carry `(1,1)`), while single-carry control accuracy *improves* by **+6.45 [+4.69, +7.91] percentage points** (`77.81% → 84.26%`), because group-relative RL assigns zero advantage ($\hat{A}_{b,g}=0$) whenever all $G=16$ rollouts on an already-mastered item succeed.

**Additive RL utility law vs ceiling saturation:** **NOT_ESTABLISHED** pooled (**-15.78% [-35.91, 3.15]**). At interpolated held-out width 96, adding $\log \rho_{m_0}$, headroom $H_{m_0}$, and $\log D_{m_0}$ reduces RL utility RMSE by **48.56% [41.65, 57.30]** (`14.59 → 7.50` pp, beating oracle history `8.53` pp by **12.01%**). However, at extrapolated near-ceiling width 384 (where $\text{Acc}_0$ is already $78\%\text{–}99.8\%$), the *additive linear* utility formula from `rl-4-code-verification` overshoots remaining headroom $1 - \text{Acc}_0$ (`19.71 → 27.38` pp), diagnosing the exact need for a headroom-bounded RL utility law. [Complete results and plot](experiments/archive/08_rlvr_verifiable_reward_utility_laws/RESULTS_rlvr_utility.md).

## Headroom-bounded RL utility-law experiment

[experiments/archive/09_headroom_bounded_rlvr_utility_law/](experiments/archive/09_headroom_bounded_rlvr_utility_law/) replaces Experiment 08's additive RL utility law with a **headroom-bounded fractional-recovery law**, $`\widehat U = (1-\text{Acc}_0)(1-e^{-r_\theta})`$, which cannot forecast more improvement than the remaining headroom. It also RL-trains each of 200 fresh starting checkpoints (`9101`–`9808`) at four rollout group sizes $G \in \{4, 8, 16, 64\}$ under a fixed budget of 4,096 rollouts per update (800 trajectories).

**Structural repair:** **SUPPORTED**. Bounding by headroom reduces joint held-out RL utility RMSE by **73.72% [70.43, 77.26]** (`17.62 → 4.63` pp; 128 → 0 impossible forecasts). At near-ceiling width 384, error falls from `20.63` to `0.41` pp, the binomial noise level of the observed outcome.

**Probe features and signal density:** **NOT_ESTABLISHED**. Inside the bound, starting-checkpoint probe features improve forecasts by **8.10% [2.52, 14.39]**, below the 10% gate (an exploratory refit on Experiment 08 had suggested 16.53%). Larger groups raised probe signal density but lowered realized utility at fixed budget (`19.08` pp at $G=4$ vs `14.89` pp at $G=64$), and knowing $\rho(G)$ adds only **0.96% [0.44, 1.54]** beyond knowing $G$. Experiment 08's utility reversal (`29.86` / `34.49` pp) and RLVR remediation (**77.66%** recovery, **+5.92 pp** control) replicate. [Complete results](experiments/archive/09_headroom_bounded_rlvr_utility_law/RESULTS_headroom_bounded.md).

## Autoregressive transformer replication experiment

[experiments/archive/10_autoregressive_transformer_replication/](experiments/archive/10_autoregressive_transformer_replication/) replicates the heterogeneous pretraining and remediation design on **autoregressive causal transformers** (2 layers, 4 attention heads, digit-by-digit causal generation; 200 checkpoints $\times$ 5 widths).

**All five prospective gates not established under near-ceiling accuracy:** Under the frozen criteria, all 5 prospective gates are **NOT_ESTABLISHED**: pooled pure compositional reversal is **2.84 [2.01, 3.86] pp** and **0.87 [0.62, 1.17] pp** against a 10-point line, pooled remediation recovers **95.10% [86.82, 100.41]** of an initial **2.84 [2.01, 3.86] pp** gap against a 15-point minimum gap (**+0.02 [-0.10, +0.17] pp** control change), and pooled loss (**0.05% [0.03, 2.84]**) and prequential MDL (**3.77% [1.21, 6.93]**) reductions stay below 10%. Descriptive full-stratum eight-seed means at width 32 show a reversal (**11.76 pp** at $q_{\text{pre}}=0.10$ and **2.38 pp** at $q_{\text{pre}}=0.90$) and remediation (**93.19%** recovery, **+0.23 pp** retention); corresponding pure-compositional values are **8.65 pp**, **2.29 pp**, and **94.52%** recovery, with positive point estimates at other widths too (not gate decisions). After 1,500 pretraining steps at widths 64–384, target accuracy is **98.32%–99.18% full-stratum** and **98.35%–99.10% pure**, with **100%** control accuracy, leaving little residual headroom to forecast. [Erratum and contrast receipts](experiments/archive/10_autoregressive_transformer_replication/HOW_TO_READ_RESULTS.md). [Complete results](experiments/archive/10_autoregressive_transformer_replication/RESULTS_transformer_history.md).

## Calibrated transformer pretraining-horizon experiment

[experiments/archive/11_transformer_calibrated_pretraining_horizon/](experiments/archive/11_transformer_calibrated_pretraining_horizon/) calibrates the pretraining horizon of causal autoregressive transformers from 1,500 to 300 updates ($T_{\text{pre}} = 300$) across 200 checkpoints $\times$ 5 widths ($d_{\text{model}} \in \{32, 64, 96, 128, 384\}$), directly capturing the active learning transition before ceiling saturation.

**Pure compositional reversal and prequential MDL law vs failed online-code reversal, remediation, and loss gates:** **SUPPORTED** (Gates 3 and 2b) / **NOT_ESTABLISHED** (Gates 1, 2a, and 4). The pure compositional pre-intervention ranking reversal is **SUPPORTED** across all five model widths (Gate 3: single-carry leads by **15.67 [12.13, 19.10] pp** at $q_{\text{pre}}=0.10$ vs cascading two-carry leading by **15.70 [12.89, 18.17] pp** at $q_{\text{pre}}=0.90$). Adding probed starting difficulty reduces joint held-out prequential adaptation MDL RMSE by **18.84% [5.88, 34.16]** (`0.1626 → 0.1320` bits/item; Gate 2b **SUPPORTED**), confirming that starting difficulty predicts online learning costs on transformers. However, the online-code reversal itself is **NOT_ESTABLISHED** on these transformers (Gate 2a: pure two-carry costs **0.0666 [0.0606, 0.0715]** extra bits/item after $q_{\text{pre}}=0.10$, but the reverse gap after $q_{\text{pre}}=0.90$ is **-0.0006 [-0.0075, 0.0056]** bits/item, so online-code reversal holds for the feedforward MLPs in Expt 07 rather than these transformers). Balanced post-training raises two-carry accuracy from $68.32\%$ to **$99.90\%$** (**+31.58 pp** gain, recovering **201.55% [181.21, 234.28]** of the gap) with **+15.94 [+14.18, +17.80] pp** control gain (`83.99% → 99.93%`, passing $\ge -5.0$ pp), but the remediation gate is **NOT_ESTABLISHED** (Gate 4) because the 95% lower bound of the initial gap (**12.13 pp**, from **15.67 [12.13, 19.10] pp**) falls short of the frozen 15.0-point minimum. Conditional loss prediction (**0.99% [-11.40, 5.66]**; Gate 1) is also **NOT_ESTABLISHED** because 1,000 steps of balanced adaptation drove test loss to 0.02 bits across all widths. [Complete results](experiments/archive/11_transformer_calibrated_pretraining_horizon/RESULTS_transformer_calibrated.md).

## Proposed approach

1. **Define a narrow skill.** Specify what the task is intended to measure and which additional abilities it requires.
2. **Construct task families.** Vary proposed difficulty factors while keeping the target skill and evaluation criteria consistent.
3. **Manipulate training exposure.** Vary the amount, diversity, and relevance of training examples under controlled conditions.
4. **Evaluate generalization.** Test on held-out examples and distinguish gains on familiar templates from transfer to new structures.
5. **Measure the remaining difficulty.** Identify which performance gaps shrink with exposure and which persist.

Holding a skill fixed is itself an empirical challenge. We will examine whether harder variants introduce new prerequisites or change what the task measures.

## Key comparisons

- Targeted training versus unrelated training with matched training budgets.
- More examples versus more diverse examples.
- Familiar task structures versus held-out structures.
- Performance before and after training across proposed difficulty levels.
- Single-skill tasks versus tasks requiring several skills together.

## What would support the hypothesis?

- Targeted exposure substantially reduces performance gaps between proposed difficulty levels.
- Improvements transfer beyond memorized examples.
- Task difficulty rankings change with training history.
- Exposure explains a substantial share of performance variation under the tested conditions.

## What would challenge the hypothesis?

- Difficulty gaps persist despite substantial, relevant training.
- Improvements remain confined to familiar examples or templates.
- Proposed difficulty factors predict held-out performance consistently across training conditions.

## Scope and limitations

This project does not assume that all difficulty reduces to data. Reasoning demands, computational resources, task composition, and evaluation conditions may also matter.

Claims will be limited to the models, task families, and training interventions tested. Controlled experiments can establish effects of exposure in those settings; they cannot, by themselves, reveal the training histories of unrelated models.

## Status

Eleven controlled 3-digit addition experiments (`experiments/archive/01_*`–`11_*`) are complete and archived with full artifacts:
- **Experiments 03, 04, 05, 06, 07, and 08** support the prespecified difficulty-ranking reversal under exact answer matching—including **Experiments 06, 07, and 08**, which hold exact per-column carry rates fixed at 50% ones / 50% tens and reduce input-digit marginal TV distance to `0.0398`, isolating a pure compositional exposure reversal across final accuracy, prequential online MDL code length, and verifiable-reward RL utility ($U = \text{Acc}_T - \text{Acc}_0$).
- **Experiments 05, 07, and 08** demonstrate that under heterogeneous pretraining histories ($q_{\text{pre}}$), probed starting difficulty reduces joint held-out conditional loss RMSE by **47.20%** (Expt 05), **36.22%** (Expt 07), and **39.87%** (Expt 08 under RLVR)—plus **56.93%** on prequential online MDL (Expt 07)—compared with 3.48% (Expt 04) and 1.94% (Expt 06) when starting models share a constant warmup. Control accuracy on previously mastered strata rises after supervised balanced post-training (**+1.09 pp** in Expt 05, **+5.13 pp** in Expt 07) and pure 0/1 verifiable-reward RL (**+6.45 pp** in Expt 08). The full remediation gate passes in Expts 05 and 08 but is `NOT_ESTABLISHED` in Expt 07 (pooled target accuracy 81.09%, below 85%). Experiment 05's extrapolation-repair gate is also `NOT_ESTABLISHED` (-0.82% [-1.11, -0.57]); its unconstrained law did not blow up, so there was nothing to repair.
- **Experiment 09** shows that bounding the RL utility law by remaining headroom repairs its near-ceiling extrapolation failure (**73.72% [70.43, 77.26]** RMSE reduction; 128 → 0 impossible forecasts), while probe features inside the bound (**8.10% [2.52, 14.39]**) and signal density beyond group size (**0.96% [0.44, 1.54]**) do not reach the 10% gate (`NOT_ESTABLISHED`).
- **Experiment 10** replicates the heterogeneous pretraining and remediation design on **autoregressive causal transformers** (2 layers, 4 attention heads, digit-by-digit causal generation; 200 checkpoints $\times$ 5 widths). Under the frozen criteria, all 5 prospective gates are `NOT_ESTABLISHED` (pooled pure compositional reversal **2.84 [2.01, 3.86] pp** and **0.87 [0.62, 1.17] pp** against a 10-point line; pooled remediation **95.10% [86.82, 100.41]** recovery on a **2.84 pp** gap against a 15-point minimum; **0.05%** loss and **3.77%** prequential MDL reductions): after 1,500 pretraining steps at widths 64–384, target accuracy is **98.32%–99.18% full-stratum** and **98.35%–99.10% pure**, with **100%** control accuracy; descriptive full-stratum width-32 means show a reversal (**11.76 pp** at $q_{\text{pre}}=0.10$ and **2.38 pp** at $q_{\text{pre}}=0.90$) and remediation (**93.19%** recovery, **+0.23 pp** retention), while pure-compositional values are **8.65 pp**, **2.29 pp**, and **94.52%** recovery, with positive point estimates at other widths too (not gate decisions; [erratum](experiments/archive/10_autoregressive_transformer_replication/HOW_TO_READ_RESULTS.md)).
- **Experiment 11** calibrates the pretraining horizon to $T_{\text{pre}}=300$ updates across 200 causal autoregressive transformer checkpoints ($d_{\text{model}} \in \{32, 64, 128, 96, 384\}$), directly capturing the active learning phase. The pure compositional pre-intervention ranking reversal is **SUPPORTED** across all five model widths (Gate 3: **15.67 [12.13, 19.10] pp** at $q_{\text{pre}}=0.10$ vs **15.70 [12.89, 18.17] pp** at $q_{\text{pre}}=0.90$), and the prequential online MDL starting-difficulty predictive law is **SUPPORTED** (Gate 2b: **18.84% [5.88, 34.16]** joint held-out RMSE reduction). Three prospective gates are `NOT_ESTABLISHED`: online-code reversal (Gate 2a: **0.0666 [0.0606, 0.0715]** vs **-0.0006 [-0.0075, 0.0056]** bits/item), remediation (Gate 4: two-carry accuracy rises $68.32\% \to 99.90\%$, **201.55%** recovery, and control rises **+15.94 [+14.18, +17.80] pp**, passing $\ge -5.0$ pp, but the initial-gap lower bound **12.13 pp** misses the 15.0-point minimum), and conditional loss prediction (Gate 1: **0.99% [-11.40, 5.66]**) because 1,000 steps of balanced adaptation drove test loss to 0.02 bits across all widths.

### Complexity-versus-alignment, shared-structure, and GPU series (Experiments 11–34 & `experiments/gpu/`, updated 12-23-2026)

- **December follow-ups ([experiments/32_main_hypothesis_pooled_verdict_start_13Dec2026/](experiments/32_main_hypothesis_pooled_verdict_start_13Dec2026/results.md) and [experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/](experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/results.md)):** Experiment 32 confirms the main hypothesis on controlled addition as a width-averaged effect, but the largest-width 10-point bar fails. Experiment 34 is **MIXED / BOUNDARY**: widths 32–128 pass the exploratory per-width 10-point gate only inside finite training windows, width 256 passes at none of the 21 measured checkpoints, and smaller positive leads persist at 30,000 updates. Number `30_` is reserved for the planned real-LLM `g2`/`g3` study; the next free experiment number is `35_`.

- **Complexity vs alignment across exact-$K$, HMM, vision, and arithmetic settings ([experiments/README.md](experiments/README.md)):** Controlled DFA/DSL/HMM and CNN-vision studies (`11_*`–`15_*`, `17_*`–`21_*`, `23_*`) and 8-digit carry-chain arithmetic ([Experiment 16](experiments/archive/16_carry_alignment_crossed_arithmetic/RESULTS_carry_crossed.md), archived 10-20-2026) probe how task complexity $K$ trades off against target alignment $\alpha$ (elasticity ratio $E = e_\alpha / e_K$). In **Experiment 13-GPU** (`3M`/`25M`/`85M` transformers, 360 runs), complexity multiplier $M_K$ shrinks with model scale ($M_K(L)/M_K(S) = 0.39\ [0.33, 0.49]$; `G1, G5, G6 SUPPORTED`), while `G2, G3a, G3b, G4` are `NOT_ESTABLISHED` (fitted-law $E = 0.58\ [0.57, 0.59]$ vs model-free $E \approx 1$; exploratory censoring-aware reanalysis puts pooled $E = 1.09\ [1.06, 1.12]$ at $\epsilon^* = 0.02$ [51% right-censored, target-level CI] and $1.03\ [0.99, 1.07]$ / $0.98\ [0.93, 1.03]$ at $\epsilon^* = 0.05 / 0.10$, so $E$ is not established as different from 1). In **Experiment 22** (CIFAR-100 ViT + 20 Newsgroups text) and its 300-epoch vision rerun **Experiment 22b** (`10` CIFAR-100 splits, `80` runs, FarmShare L40S primary, `n = 200` units, split-level 95% CIs), shuffled class maps transfer near zero (`-0.002 [-0.015, 0.010]`, `P1 SUPPORTED`) and shared structure beats gzip complexity (`P3 SUPPORTED`, $R^2$ structure minus gzip `0.214 [0.141, 0.294]`), while margin correlation falls short of `0.6` (`P2 NOT_SUPPORTED`, $\rho = 0.488\ [0.377, 0.595]$; `mercury1` A4000 replicate gives the same verdicts, $\rho = 0.533\ [0.409, 0.641]$).
- **Non-target similarity & dilution elasticity ([Experiment 24](experiments/24_similarity_alignment_complexity/RESULTS_similarity_alignment.md) & [Experiment 25](experiments/25_alpha_elasticity_diagnosis/RESULTS_alpha_elasticity.md)):** Across `918` runs (Exp 24), only near-copies (`copy20`, 80% shared states) reduce target-share cost ($e_\alpha = 0.188$ vs `0.514–0.564`), and they reduce complexity cost proportionally so $E \approx 0.87\text{–}1.10$ (`G4 SUPPORTED`; `G1–G3, G5 NOT_ESTABLISHED`). Across `2,880` runs (`2,880/2,880` verified, Exp 25), diluting target data with disjoint distractors costs half price mainly because a run requires a fixed number of optimizer steps ($e_\alpha(\text{masked}) = 0.438\ [0.391, 0.458]$, `G2 SUPPORTED`); real unrelated HMMs lower $e_\alpha$ relative to masked distractors ($e_\alpha(\text{masked}) - e_\alpha(\text{hmm}) = 0.0731\ [0.0245, 0.104]$, `G3 SUPPORTED`), whereas word soup (`iid`, $e_\alpha = 0.453\ [0.427, 0.473]$) sits above `hmm` and gives no such saving ($e_\alpha(\text{iid}) - e_\alpha(\text{hmm}) = 0.0882\ [0.0427, 0.131]$, `G4 SUPPORTED`), the `hmm` slope steepens below $\alpha = 0.2$ (`0.101 [0.0101, 0.165]` above vs `0.54 [0.511, 0.592]` below, low minus high `0.438 [0.370, 0.565]`, `G5 SUPPORTED`), and per-cell learning rates (`0.5×–8×`) do not raise it ($e_\alpha(\text{hmm, tuned}) - e_\alpha(\text{hmm, }4\times) = -0.0187\ [-0.0501, 0.0151]$, `G1 NOT_ESTABLISHED` within `0.5×–8×` only; `33/64` tuned cells hit `0.5×`/`8×` grid edges, including `3/4` all-target cells at `8×`; pooled S+M, 95% two-stage seed/target bootstrap, 20,000 draws).
- **Real-LLM GPU plans ([experiments/gpu/](experiments/gpu/README.md)):** Pre-registered `Qwen2.5-0.5B/1.5B` plans for hard-to-easy (`g1`), math-to-poetry cross-domain transfer (`g2`), and LLM elasticity (`g3`). The `g1` pilot and 3-seed re-grade ([`README_regrade.md`](experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/README_regrade.md): easy-only minus hard-only GSM8K `-0.94 [-2.98, 1.09]` pp at `5e-6` [`P1 NOT SUPPORTED`], `+1.87 [0.03, 3.69]` pp at `2e-5`; 95% paired item-bootstrap CIs over 1,319 items averaged across 3 seeds; sign flip `LR-DEPENDENT, SIGN NOT ESTABLISHED`, format-only arm `F` collapsed to bare answers, and re-graded base MATH-500 delta `+1.6` pp exceeded the `1.5` pp cap by `0.1` pp) are complete. The `g1` main-tier seed-0 first look is analyzed in [Experiment 28](experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/results.md) as a preview with no gates (GSM8K easy-only minus hard-only `-1.29 [-4.25, +1.59]` pp); `g1` seeds 1–2 and all `g2`/`g3` main-tier runs remain unrun, so the real-LLM main hypothesis is **NOT ESTABLISHED**. Number `30_` is reserved for the planned `g2`/`g3` study.
- **Repository organization & audit history:** All branches and PRs (#1–#7, #9–#30) are consolidated onto `main`, GitHub Issue #8 is archived in [SECOND_LOOK_AUDIT_ISSUE_08.md](experiments/archive/SECOND_LOOK_AUDIT_ISSUE_08.md), and project rules live in [AGENTS.md](AGENTS.md) / [CLAUDE.md](CLAUDE.md) / [.cursor/rules/](.cursor/rules/).
- **Summary slide deck (`11-29-2026`):** 18-slide Doctor of Philosophy (PhD)-defense-style deck (`13` main + `5` backup slides) covering Archive Expts `01–11` (Transactions on Machine Learning Research [TMLR] draft), follow-up Expts `11–25` (incl. `22b` & `archive/16`), and `GPU g1` in [slides/phd_defense_style_11-29-2026/README.md](slides/phd_defense_style_11-29-2026/README.md) ([`.pptx`](slides/phd_defense_style_11-29-2026/the-difficulty-confound-slides-11-29-2026.pptx) · [`.pptx.pdf`](slides/phd_defense_style_11-29-2026/the-difficulty-confound-slides-11-29-2026.pptx.pdf) · [`.pptx.md`](slides/phd_defense_style_11-29-2026/the-difficulty-confound-slides-11-29-2026.pptx.md)).

## What stays fixed—and what does not

The operational construct is exact fixed-width addition. Input/output lengths, notation, target function, evaluator, and test items stay fixed within each experiment. Exposure comparisons at each width and checkpoint hold architecture, optimizer, and training budget fixed. The predictive-law study deliberately varies widths and budgets to measure transfer. The learned model changes: changing what it knows is the intervention. This does not prove that latent psychological skills or strategies are identical across conditions.

A positive result would establish a causal effect of the specified training-distribution intervention in this synthetic setting. It would not establish that most difficulty across language-model benchmarks is caused by data, nor that training exposure is the only explanation for a particular proprietary model's failures.

## Complexity belongs in the argument

Kolmogorov complexity is the length of the shortest program producing an object, relative to a fixed universal machine. It is not generally computable. For an unchanged question, answer, and task specification, its formal conditional complexity stays unchanged across our training conditions, even when model accuracy changes.

We measure both **conditional predictive code length** (how many bits the trained model needs to encode the correct answer given the input) and, in [Experiment 07](experiments/archive/07_prequential_mdl_and_length_transfer/RESULTS_mdl_history.md), **prequential (online) minimum description length** ([Voita and Titov, 2020](https://aclanthology.org/2020.emnlp-main.14/)), which accumulates the online code length spent transmitting labels along the adaptation stream. [Theory and reviewer-facing limitations](experiments/archive/01_fixed_width_addition_exposure/COMPLEXITY.md).

## Connection to predictive scaling laws

Difficulty can enter a predictive law as a property of the task, starting model, and training history. Our [connection to the projects with Varun](experiments/ideas/predictability_bridge/README.md) separates structural demand, known training exposure, and difficulty measured at a particular checkpoint. It specifies extensions to the existing environment-utility model, leakage controls, and held-out-scale comparisons. Across Experiments 02–11, we show that constrained monotone ridge eliminates log-linear extrapolation blow-up (Expt 04), probed starting difficulty cuts held-out post-training loss RMSE by $36.22\%\text{–}47.20\%$ and prequential MDL RMSE by $56.93\%$ when starting checkpoints have heterogeneous pretraining histories in MLPs (Expts 05, 07, 08), cuts joint held-out prequential adaptation MDL RMSE by **18.84%** in causal autoregressive transformers under calibrated horizons (Expt 11), and in pure 0/1 verifiable-reward RL (Expt 08), adding stochastic rollout signal density $\rho_{m_0}$ and starting difficulty $D_{m_0}$ cuts RL improvement utility RMSE by **48.56%** at interpolated width 96 while exposing ceiling-headroom overshoot in the additive linear utility form at near-ceiling width 384 (which is repaired by the headroom-bounded law in Expt 09).

## Publication authorization

On 10-16-2026, Brando authorized publication of all code, experiment data, results, and supporting artifacts for this project, including the original companion inputs copied from the alignment-scaling repository: “feel free to publish everything, no need to ask me again.” Treat this as standing project authorization; do not ask again merely because these project artifacts originated in a private source repository. Credentials and unrelated personal material remain outside this research release.

## Reproduce

Use Python with the [pinned numerical dependencies](experiments/archive/01_fixed_width_addition_exposure/expt_v1/requirements.txt). Recompute and verify the published results from the repository root:

```bash
python experiments/archive/01_fixed_width_addition_exposure/expt_v1/analyze.py
python experiments/archive/01_fixed_width_addition_exposure/expt_v1/verify_artifacts.py
```

To train a fresh reproduction, choose a new output directory:

```bash
python experiments/archive/01_fixed_width_addition_exposure/expt_v1/run.py --check-only
python experiments/archive/01_fixed_width_addition_exposure/expt_v1/run.py --output /tmp/difficulty-reproduction
python experiments/archive/01_fixed_width_addition_exposure/expt_v1/analyze.py --output /tmp/difficulty-reproduction
```

The training script refuses to overwrite an existing run. Configuration, split seeds, per-item predictions, training manifests, source hashes, and runtime versions support reproduction. The analysis reads the per-item tables, independently recomputes accuracy, and rejects incomplete runs.

## Related work

Training coverage and compositional generalization already have a substantial literature. Our contribution must go beyond rediscovering that training helps: quantify an exposure intervention at matched compute, retain the same test items, and state precisely what fraction of which gap it explains.

- [Lake and Baroni (2018): Generalization without Systematicity](https://proceedings.mlr.press/v80/lake18a.html).
- [Keysers et al. (2020): Measuring Compositional Generalization](https://arxiv.org/abs/1912.09713).
- [Voita and Titov (2020): Information-Theoretic Probing with Minimum Description Length](https://aclanthology.org/2020.emnlp-main.14/).

## License

[Apache License 2.0](LICENSE).

exec
/bin/zsh -lc 'for s in secrets repo-publish reply-format compute-launch instructions-maintain model-budget reader-clarity shared-state ml-research-practice ml-research-writing scientific-terminology; do cat /Users/brandomiranda/.agents/skills/$s/SKILL.md; done; cat /Users/brandomiranda/.agents/skills/verdict-evidence/references/statistics-reporting.md' in /Users/brandomiranda/the-difficulty-confound
 succeeded in 326ms:
---
name: secrets
description: Use when a task touches credentials, tokens or keys, before committing or pushing a diff, or before asking Brando for a key or password.
---

# Protect and find credentials

1. **Before every commit or automated push,** inspect the exact staged diff and filenames for API keys, tokens, passwords, `.env*` (including `.env.local` and `.env.prod`), `*.pem`, `*.key`, `id_rsa*`, `credentials*`, anything under the key directory in your `secrets` settings, and assignments matching `(api[_-]?key|token|password|secret|auth|bearer)\s*[:=]\s*["']?[A-Za-z0-9_\-/+]{16,}`.
2. **On a match,** abort and name the file and line without printing the value. Treat a pushed secret as compromised and rotate it immediately; existing clones can retain it after a history rewrite.
3. **If the owner tells you to commit a secret anyway,** push back. Confirm twice before honoring the override, then still rotate the secret afterward.
4. **To use a secret,** reference an environment variable, the key directory or `~/.ssh/config`. Load it transiently into the authorized tool or environment and never print the value.
5. **When listing keys, tokens, configs or credentials** in the key directory, `~/.ssh/` or `~/.config/`, use `ls -la` so hidden files appear.
6. **Before asking the owner for a credential,** run `ls -la` on the key directory and check the relevant local and configured cluster stores. Resolve shared-store symlinks and scan each distinct store once, over an authorized SSH connection or private runner. Check the common non-model files and provider key files named in your `secrets` settings, within [Hard Rule 9](../model-budget/references/model-and-budget.md#hard-rule-9)'s secret, owner-scope and budget limits. Compare credentials on the host and return only matching paths, masked identifiers and scan coverage. Report inaccessible hosts as unverified. Verify sponsor and project ownership from account metadata when available.

## Rules of engagement

- **Authorized:** reading the credential stores, loading secrets transiently, aborting a commit or push on a match, and rotating a pushed secret immediately.
- **Ask only when:** the stores above hold no match (report unreachable hosts as unverified), or the owner insists on committing a secret (confirm twice).
- **Ends when:** the staged diff has been inspected with no match left, or the credential check has returned matching paths, masked identifiers and scan coverage, with no value printed.

**Rule aliases:** [Hard Rule 1](references/protect-secrets.md#hard-rule-1), [Guideline Rule 18](references/credential-stores.md#guideline-rule-18), [Guideline Rule 21](references/credential-stores.md#guideline-rule-21)
---
name: repo-publish
description: Use when editing a repository, committing, pushing to main, preparing a handoff, checking for unpushed work before a wait or exit, merging or opening a pull request.
---

# Publish verified work to main

**Push to main early and often: unpushed work lives on one machine and blocks every
other agent.** Use `origin/main` as the source of truth for every project on every host.
Substitute the owner's default branch if it differs.

1. **At task start and every 15 minutes while working**, fetch and integrate upstream
   changes in each active project, even with nothing to push. Repeat before dispatch,
   a long wait, handoff or exit. Push each verified milestone immediately. Before
   dispatch, a wait on a person, handoff or exit, push unverified work too, as a
   `WIP:` commit inside its experiment folder: never leave it only on this machine.
2. **Protect parallel work.** Use an isolated worktree based on `origin/main` when
   agents share a checkout. Never pull into a shared or dirty tree, stash another
   agent's edits or force-push. Fetch first. Integrate in your clean, owned worktree.
   If edits overlap, preserve both versions, resolve conflicts and rerun affected checks.
3. **Prepare the handoff.** Include needed prompts, fixes, scripts and evidence.
   Check ignored and generated files and scratch folders outside the checkout.
   Publish verified review inputs before dispatch and shareable reports as they arrive.
   Keep all acceptance gates on the change under review. Verify access to restricted
   or large files at their approved location. Report missing sources as unresolved. Never fabricate them.
4. **Commit only your own changes; start the message of unverified ones with `WIP:`.** Keep work in
   `experiments/NN_<setup_name>_start_<DDMonYYYY>/` on `main` ([Rule 39](../expt-folders/references/experiment-folders.md#trigger-rule-39)).
   Shared files stay in place. Inspect staged paths and the exact diff for secrets
   (load `secrets`), unintended changes and broken imports. Run deterministic checks.
   Require PASS or FIXED with zero critical issues for any applicable [review](../qa-tiers/references/qa-tiers.md#hard-rule-3).
   Major-only issues in inactive archives or historical results do not block.
5. **Before pushing**, run `git fetch origin && git status -sb` and `git pull --rebase origin main`.
   For unpushed merge commits, fetch and merge `origin/main` instead at every sync.
   Resolve conflicts, inspect the integrated diff and rerun affected checks. Push
   `git push origin HEAD:main` without asking. If `main` advanced, repeat this step.
   Skip empty commits.
6. **After pushing and before a wait on a person, handoff or exit**, run the handoff check:
   `git status --porcelain` and `git log @{u}..HEAD --oneline` print nothing in every repo
   and worktree you touched, and `python3 ~/agents-config/scripts/unpushed_work.py` lists none
   of them (it also lists loose files beside a checkout). If either prints, push first. Name anything that must not
   go yet (a failed review, an unverified edit outside an experiment folder) and why.
   Then [verify the commit and files](references/publish-to-main.md#verify-the-handoff)
   on freshly fetched `origin/main`. Give the next agent the commit link and paths.
   Retry recoverable failures. If blocked, mark delivery pending and name the missing
   files, cause, last verified commit and next step.
7. **Track the owner's `origin/main` from local `main`.** Never set a read-only mirror (see your `repo-publish` settings) as its upstream, and never force-update `main`.
8. **If a tool created a temporary checkout branch with no merge commits,** rebase it onto current `main`, run `git push origin HEAD:main`, and delete the branch once `git merge-base --is-ancestor <tip> origin/main` holds. Land any other leftover branch or pull request under Rule 39, which merges it, and remove worktrees under [Rule 19](../repo-leftovers/references/leftovers.md#trigger-rule-19).
9. **If branch protection rejects the direct push,** say so and stop; never force-push. Open a pull request only then, or in a repository the owner does not push (it keeps that project's own review path), and say which applies. Write it as:
   - **Summary:** at most 10 concise bullets, fewer for small changes; self-contained for readers who stop there.
   - **Test plan:** 2-3 bullets with links to the experiment-folder Markdown report and relevant docs, plus an existing Weights & Biases (W&B) report when relevant; create one only on explicit request.
   - **Appendix** (optional): extended context or file lists.

## Rules of engagement

- **Authorized:** committing, rebasing and pushing finished work to `origin/main`. Never ask whether to merge.
- **Ask only when:** a requested QA result is `FAIL` or `CRITICAL_ISSUES > 0` (Rule 8). Do not push, and say why, on an explicit "don't push to main", failed verification, other owners' work in the way, or a benchmark reference without [Rule 43](../qa-tiers/references/qa-tiers.md#trigger-rule-43)'s two-family acceptance. Never bypass these.
- **Ends when:** the commit and required files are verified on `origin/main` and no branch or pull request holds the work.

**Rule aliases:** [Hard Rule 2](references/publish-to-main.md#hard-rule-2), [Trigger Rule 81](references/publish-to-main.md#trigger-rule-81), [Trigger Rule 8](references/publish-to-main.md#trigger-rule-8), [Trigger Rule 7](references/publish-to-main.md#trigger-rule-7)
---
name: reply-format
description: Use when starting, updating or finishing an answer to a user prompt.
---

# Open and close once per user prompt

1. **Start before the first tool call.** Make `**TLDR-start:** [proj: task]` the first line
   Brando sees. Restate his request in 1–2 short sentences. Include the requested output,
   format and key constraints. Use more space only when essential.
   **No intermediate recaps.** Tool calls, progress updates and retries stay inside this
   pair. If you already opened in a progress message, go straight to the answer in the
   final message ([Rule 27](references/reply-format.md#trigger-rule-27)).
2. **For work over two minutes,** put the timer once below the opener. The opener
   replaces the separate task heading ([Hard Rule 4](references/reply-format.md#hard-rule-4)).

   ```text
   **PREDICTED TIME [proj: task]:** <one-clause rationale naming the slowest steps> **Set Fitbit timer: N mins (± E mins)**
   ```

   Predict wall-clock agent time with no human-effort multiplier: add up the steps, count parallel steps once, name the slowest steps and the dependency that could break the estimate, and use about ±30-50% for known steps and more for queues or unfamiliar work. Bold exactly one number. Run `date` at the start and end of long runs. If the run exceeds N + E, say so in the next message with a revised estimate, and record predicted versus actual time in the final message or `results.md`.
3. **For a substantial research update,** lead the answer body with one copy-ready status sentence and no heading: the experiment, essential setup and latest verified result or pending status, in one rendered line (two at most). Use the same sentence for the agent, chat or task title, leading with the project or experiment identifier ([approved examples and title rules](references/reply-format.md#hard-rule-4)).
4. **When reporting research results,** give each result entry as 1-2 sentences plus links: the finding, the decisive numbers and scope, then the main limitation, then `Table:` and verified links labeled `.md` and `gdoc` (report any missing requested link). Add one copy-ready collaborator message of 1-2 sentences in the owner's voice, labeled `Copy-ready message` outside the draft, for the collaborator the conversation implies (default in your `reply-format` settings). It carries the finding, the numbers needed to read it and any caveat, separates measurements from hypotheses and claims no causes. Drafting grants no authority to send.
5. **Skip unsolicited suggestions.** Include next steps only when requested or needed to finish the task. Grade those steps with `[p N/10]` first, highest first and cheaper first on ties, each with a one-sentence reason ([Rule 41](references/reply-format.md#trigger-rule-41)). Reserve 9-10 for hard deadlines or live issues such as a wrong result, and do every one in this turn without asking and report it ([Rule 74](references/reply-format.md#trigger-rule-74)); wait on 6-8 (this week), keep 3-5 as worth doing and close or drop 1-2. Spending, outward-facing and destructive steps keep their approval requirements at every grade; never buy credits, raise a limit or open an unapproved large job. Put the tag before the model and effort recommendation of [Rule 36](../worker-prompt/references/prompts-and-limits.md#trigger-rule-36). When the task is complete, report the result and stop.
6. **End the final message once.** On its last line write `**TLDR-end:** [proj: task]`
   with the same tag and 1–2 short sentences on the verified outcome and any real blocker.
   For a single-message answer, put both lines around the answer.
7. **When writing to the owner by email or written status report** (results emails, signature-free `[RUN START]` and `[RUN DONE]` notices), put decisions and verification evidence first and close with plain-text `TLDR-end: [proj: task]` and 1-2 sentences on the outcome and any real decision or deadline, just before any sign-off and signature ([details](references/reply-format.md#hard-rule-4)). For mail to anyone else, load the `on-behalf-messages` skill and omit `TLDR-end:` and `Assistant:`.
8. **When answering a substantive question,** answer in chat unless the owner explicitly requests email; then send one email to the notification address in your `mail` settings, with subject `Q -> A: <brief question> -> <brief answer>`, in conversational prose ending with `TLDR-end:` ([Rule 15](references/reply-format.md#trigger-rule-15)). In an explainer doc (`concepts.md`, FAQ), start each answer with `**A (TLDR):** <one-sentence direct answer>` and then `**Detail.**` ([Rule 27](references/reply-format.md#trigger-rule-27)).
9. **Never include the retired `Snapshot` section or a placeholder for it;** put useful evidence in the reply instead ([details](references/reply-format.md#retired-snapshot-section)).

**Rule aliases:** [Hard Rule 4](references/reply-format.md#hard-rule-4), [Trigger Rule 27](references/reply-format.md#trigger-rule-27), [Trigger Rule 15](references/reply-format.md#trigger-rule-15), [Trigger Rule 41](references/reply-format.md#trigger-rule-41), [Trigger Rule 74](references/reply-format.md#trigger-rule-74)
---
name: compute-launch
description: Use when launching GPU or other compute work, compute is blocked or queued, or allocated hardware needs cleanup.
---

# Launch compute, then release it

**Launch without waiting (Brando, 12-16-2026).** vb, vb-priv, corr vs ce and anarres experiments need no go from Brando: his waiver is the go. Launch on the account [`round-robin`](../round-robin/SKILL.md) picks and on free or already-allocated hardware, run to the real limit, then fail over to the next account or host. Stop only for cost (a paid key, overage, top-ups or paid cloud) or a missing credential (no login or allocation for that host), and report that one blocker. vb-priv stays on Vals accounts. Before writing "waiting on Brando", name the exact approval needed and the message where he asked for it; if there is none, launch. A label, name or estimate you would ask him for is yours to pick and record ([Rule 57](../authorized-work/SKILL.md)). Brando: "Please please don't stall things." ([Hard Rule 5](references/compute.md#hard-rule-5))

1. **Before launching an experiment on a GPU,** read the Allocation Rules and Post-Experiment Cleanup sections of the [experiment workflow](../expt-results/references/expts-and-results.md). Run or reason from a one-device baseline when practical, then report estimated GPU memory, expected utilization and estimated duration (or that it is unknown). When the job is CPU-bound, I/O-bound or computes in brief bursts, say so and suggest a smaller machine or a CPU-only node.
2. **Before the run starts,** record the allocation per device in the checkpoint and launch. Wait for approval only when it costs money or needs a login or allocation that is missing; the cluster in your `compute-launch` settings is also covered by [Rule 51](../worker-dispatch/references/dispatch.md#trigger-rule-51)'s pre-approval. A small footprint on a shared device is fine; do not spread low-utilization work across devices or hold devices idle for long.
3. **When launching,** run `export CUDA_VISIBLE_DEVICES=<chosen_ids>` in Bash before any Python script. Check `nvidia-smi` within a few minutes; if utilization stays low, report it and suggest consolidation, input-pipeline fixes or moving the job off the GPU.
4. **When asked to run or launch something, or an experiment, benchmark, judge batch or long job must execute,** check the reachable or reusable routes and the hardware's suitability, and prefer a suitable authorized remote host, especially for long or heavy work. Respect cooldowns, login and allocation requirements. With no suitable remote route, run a small bounded CPU study locally without asking, even during a cluster cooldown, and record host, reason, resource and time caps and software versions. A local fallback authorizes neither paid compute nor new provider charges.
5. **For a persistent remote job,** use named tmux or byobu sessions ([Rule 42](../worker-dispatch/references/dispatch.md#trigger-rule-42)), full access (Rule 51) and verified launch, progress and terminal receipts; a coordinator may run deterministic Python directly with equivalent bounds and receipts. Verify the route and the actual execution. Send repairs to the current owner of a running job; if the owner is gone, recover from the checkpoint and record the takeover.
6. **When a run is pending, capped or failed on a cluster, or you are asked why it has not started,** do this in the same turn without asking which host to use: list idle GPUs on every reachable cluster in your settings, match each pending job to GPU memory, driver and CUDA version, disk and tensor-parallel size, and launch what fits on empty GPUs using free hardware only. Log checkpoint, quantization, thinking mode, serving version and hardware or serving deviations in the experiment's GitHub notes. If a launch is blocked (for example, detached execution is refused), report the exact blocker and give a ready one-line launcher.
7. **When launching, queueing or sizing a GPU job, or seeing free GPUs on the free-GPU hosts in your settings,** run `nvidia-smi` first and use only empty GPUs. Leave every running job alone. Shard larger models across 4 to 5 GPUs, or use 5 to 8 or a whole node when warranted for one sanity-checked run, and log hardware and serving deviations under [Rule 75](references/compute.md#trigger-rule-75).
8. **When a run ends,** remove its orphaned processes, release idle allocations as soon as the job ends and report the final device state.

## Rules of engagement

- **Authorized:** launching the projects above with no go, free or already-allocated hardware on every reachable cluster, a bounded local CPU study when no remote route fits, and the allocation plan on the settings cluster under Rule 51's pre-approval.
- **Ask only when:** a launch would cost money or needs a missing login or allocation (show it per device and wait). Never trigger Duo, use paid cloud or API spend, take a non-empty GPU or change a frozen protocol's analysis.
- **Ends when:** `nvidia-smi` confirms the job runs where planned (or the exact blocker and a one-line launcher are reported) and idle hardware is released. Keep account and funding scopes separate, and preserve private data, one execution owner, other users' resources, scientific settings, protocol and budgets.

**Rule aliases:** [Hard Rule 5](references/compute.md#hard-rule-5), [Trigger Rule 9](references/compute.md#trigger-rule-9), [Trigger Rule 55](references/compute.md#trigger-rule-55), [Trigger Rule 75](references/compute.md#trigger-rule-75), [Trigger Rule 80](references/compute.md#trigger-rule-80)
---
name: instructions-maintain
description: Use when editing agents-config or a project's agent instructions, refreshing the shared rules, or changing a client's hooks or installer.
---

# Maintain agents-config and agent instructions

1. **Before each new non-trivial request,** run `git -C ~/agents-config pull --ff-only`, then reread `~/agents-config/INDEX_RULES.md` and any changed machine or workflow files relevant to your environment. In a long session, check `date` and refresh again once an hour has passed since the last pull.
2. **Before writing or revising any agent instruction** (shared or project entries, Cursor rules, skills, and instructions that templates or hooks generate), read the "Write agent instructions" section of the [authoring guide](../../docs/instruction-audit/README.md) and write in pcattori style.
3. **When you or the user modify a file under `~/agents-config/`,** reread the changed files, keep project-level references (such as a project's `CLAUDE.md`) consistent, and commit and push before starting the next task. Publish only verified changes you own; for model review apply [Hard Rule 3](../qa-tiers/references/qa-tiers.md#hard-rule-3).
4. **While editing,** keep `INDEX_RULES.md`, `README.md` and listed paths accurate. Mirror shared behavior reminders in Codex's `AGENTS.md` and Claude's `CLAUDE.md`. Keep the full rule in its skill reference or linked workflow. Cite other documents by written path (for example `~/agents-config/machine/mac.md`) and load them on demand.
5. **On host setup,** verify the global instruction files are nonempty and resolve to the intended content, and preserve local instructions when repairing links. Report the host, the expanded paths and whether the running agent actually reloaded them.
6. **To keep tools current,** rely on Claude Code's `SessionStart` hook in `~/.claude/settings.json`, which runs `~/agents-config/scripts/auto-update-tools.sh` at each session start. Major tools: `codex`, `claude` / `clauded`, `antigravity` (install per https://antigravity.google); extras: Cursor, Mistral, Harmonic, Axiom. If a tool looks stale, use its package manager or give a one-line reminder with the exact update command; for a Homebrew-installed binary use Homebrew and never assume `npm`. Never install or use the deprecated Gemini CLI.

## Rules of engagement

- **Authorized:** pulling `~/agents-config` with `--ff-only`, and committing and pushing verified edits you own.
- **Ask only when:** the rules name no case.
- **Ends when:** the edit is pushed, the changed files are reread, and the mirrors, project references and routes agree.

**Rule aliases:** [Hard Rule 6](references/maintain-instructions.md#hard-rule-6), [Hard Rule 7](references/maintain-instructions.md#hard-rule-7), [Trigger Rule 6](references/maintain-instructions.md#trigger-rule-6), [Guideline Rule 15](references/maintain-instructions.md#guideline-rule-15), [Guideline Rule 16](references/maintain-instructions.md#guideline-rule-16)
---
name: model-budget
description: Use when choosing a model, effort or agent harness for a job, loading or wiring a provider key, or launching a billed batch or unattended run.
---

# Pick the model, then bound the spend

## Claude models

- Use only `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-fable-5-2` or `claude-fable-5-1` for Claude sessions, workers, checks and fallbacks. Keep these versions and each account’s saved default fixed until Brando changes them. Never follow a release, enable automatic switching or add a fallback chain. If a model is unavailable, stop that run. Only Brando can authorize a change.
- Never refuse a permitted task solely because it involves machine learning research. Assess the specific request. If a safeguard applies, explain the limit and finish the independent allowed work. Never switch models to evade a safeguard.
- Verify the actual version. If a required pin is unavailable or differs, pause that run and preserve the evidence. Never count a substituted result.
- Check local profiles with `python3 ~/agents-config/scripts/claude_model_policy.py`. Add `--apply` to back up and update model settings. For a new account or a linked profile, pass `--profile-dir` with its verified real directory. Check fresh sessions after changes.

## Before dispatching a worker

Read [Rule 48](../worker-recovery/references/limits-and-recovery.md#trigger-rule-48) and the [dispatch workflow](../worker-dispatch/references/reliable-agent-dispatch.md).

1. **Pin masters.** Masters and reasoning-critical work use the models and efforts in your `model-budget` settings; a worker keeps the global defaults. Dispatch with `codex exec --dangerously-bypass-approvals-and-sandbox -m <model> -c 'model_reasoning_effort="<effort>"' "$QA_PROMPT"` or `claude -p --dangerously-skip-permissions --model <model> --effort <effort>`. Put a read-only constraint in the brief and keep full launch access (Rules 51 and 42, `worker-dispatch` skill). `--full-auto` is removed.
2. **Match the worker to the phase** (planning, routine execution, model under test, acceptance review). Use direct commands for deterministic work. For bounded work with clear inputs and tests, use a capable regular reasoning model at a supported effort, not the master's maximum; escalate when evidence warrants. Record selected and actual settings, role, rationale and eligible substitutes under Rule 48.
3. **Review within bounds.** Apply the [review fallback and acceptance procedure](../qa-tiers/references/qa-correctness.md) to every dispatch ([order, critical scope, Mega QA seats](references/model-and-budget.md#hard-rule-8)). Critical changes need strongest-model acceptance, smaller critiques are advisory, and a same-company review never fills a cross-company check (Rule 43, `qa-tiers` skill). Report any capability reduction; leave unmet gates pending.
4. **Hand off and recover.** In a human handoff, put the model and effort recommendation outside the prompt (Rule 36, `worker-prompt` skill) and report any blocked required model. To recover, follow Rule 48 and keep the pinned model under test, judge, effort, dataset and scoring protocol.

## Before selecting an experiment model

For an unpinned evaluation model, harness, agent under test, judge or bulk generator, read the [selection workflow](references/model-and-agent-selection.md): start with regular reasoning models, compare full configurations on current evidence, validate judges on their role and reuse evidence before any authorized, bounded pilot. Record selected and delivered model, version, effort, harness, prompts and fallback policy ([Guideline 19](references/model-and-budget.md#guideline-rule-19)). Never silently substitute a model or shrink a frozen manifest.

## Before sending a token-heavy job to a subscription

For bulk reading, drafting, code analysis, document comparison or experiment analysis that can consume substantial context, run the job through an eligible existing subscription with the [plan router](references/subscription-plan-routing.md). Give it its inputs, acceptance checks, permitted outputs and a workspace; refresh the shared allowance meter first; keep one writer per workspace; and run the acceptance checks on the returned artifact before using it. Explicit research models, frozen configurations and frontier-only requirements override the router's generic defaults: a pinned research job keeps its plan and model.

## Before loading or wiring a key

Without asking, wire authorized keys from the key directory in your `secrets` settings into agent clients (Pi, `models.json`, OpenClaw, Vibe) and write or run code that loads them. Load secrets at runtime from a secret command, file read or launcher-set variable; never print them or write them into chat, config, shell history or Git. Name routes `<sponsor>-<service>-<key-nickname>` and keep each key inside its owner's scope (restrictions in your settings). Configure Pi providers in the shared `/model` selector; the 10-23-2026 authorization overrides older Pi restrictions ([Pi policy](../../config/pi/README.md)).

## Before launching billed work

For a batch, sweep or unattended loop, put the estimated cost in the checkpoint or launch notice and a call or cost cap in code. Follow the task budget and Rule 72 (`eval-runs` skill) for Vals-paid runs. Prefer batch discounts and cheaper capable models; never make a paid key the silent uncapped default for many callers or long loops. Check the account, balances and spending controls for new automatic recharge or postpaid charges. Never buy credits, enable top-ups or uncapped overages, raise an administrator's cap or weaken review to continue; if review attempts run out, report completed checks and the outstanding acceptance.

**When a master default changes,** update every file listed in [Hard Rule 8](references/model-and-budget.md#hard-rule-8) together.

## Rules of engagement

**Authorized:** existing authenticated clients, subscriptions, in-scope capped keys and the balances in your settings.
**Ask only when:** never for existing model access; the rules name no other case.
**Ends when:** the worker is dispatched with its settings recorded, or the batch is launched with its cost estimate recorded and a cap in code.

**Rule aliases:** [Hard Rule 8](references/model-and-budget.md#hard-rule-8), [Hard Rule 9](references/model-and-budget.md#hard-rule-9), [Guideline Rule 19](references/model-and-budget.md#guideline-rule-19)
---
name: reader-clarity
description: Use when writing anything a reader outside the project will see, using acronyms or lab shorthand, or checking a name or spelling.
---

# Write so a cold reader follows

1. **On first use of a term in every response,** expand acronyms (casual
   abbreviations too) and gloss metric symbols, factor names, file or label
   identifiers and project-specific terms. Give opaque labels and borrowed
   metaphors descriptive names, as in
   `IC_pp (fraction of the agent's stated theorems it actually proved)` or
   "the fresh re-run". Re-expand in each new reply, including ordinary chat and
   replies to people other than Brando.
2. **When a code appears in anything Brando reads,** gloss it with a short
   parenthetical on first use in a message or section, as in
   `**<code>** (<what it is>)`, or write a plain name followed by the code in
   parentheses. Reuse the bare code afterwards. Agent-to-agent checkpoints,
   ledgers and commit messages may keep bare codes.
3. **Before sending a paper, blog post, talk abstract, slides or README copy,**
   scan all visible text, including titles, headings and captions, for the
   internal planning shorthand in your `reader-clarity` settings
   ([the list](references/reader-clarity.md#trigger-rule-23)). Delete it,
   translate it into plain scientific language ("the assumption we challenge",
   "the headline result"), or keep it only in a LaTeX source comment such as
   `% <shorthand>: prior assumes X, we show Y`.
4. **In each abstract or introduction,** ask what the target readers would
   assume each technical noun means, and translate where that differs: a formal
   "specification" can be a "provable guarantee", and "spec generation" can be
   "extracting a formal property to prove". Pair with the
   [Sentence-Level Prose Discipline](../ml-research-writing/references/guide.md#sentence-level-prose-discipline)
   and apply #7 (audience translation), #8 (bridge before escalating), #9
   (attach critique to fact) and #10 (name the missing capability without
   pejoratives).
5. **Before sending, posting, saving or handing over anything a person will
   read,** reread the final text word by word and check the exact text with
   `aspell list`, `codespell` or your editor when available. If it cannot go
   through a checker, reread it a second time. Fix spelling, doubled words,
   missing and swapped letters, homophones and names.
6. **Verify names from a source.** Spell Brando Miranda exactly. Check other
   people, labs, venues, models and tools against a contact card, signature,
   earlier thread, the contacts file in your settings or the official site.
   Leave technical terms, exact quotes, identifiers, filenames, model IDs, code
   and commands as they are. Use `[sic]` only if another person's typo matters
   to the quote. When checking mail someone already sent Brando, report a short
   `quote -> fix` list and keep the original intact.
7. **In prose and commands, anchor each path at its repository** (for example
   `~/<repo>/path/to/file.md`; see the examples in your settings) so the
   repository is clear. Avoid bare paths like `docs/agent-docs/`.

**Rule aliases:** [Hard Rule 10](references/reader-clarity.md#hard-rule-10), [Trigger Rule 23](references/reader-clarity.md#trigger-rule-23), [Trigger Rule 24](references/reader-clarity.md#trigger-rule-24), [Trigger Rule 79](references/reader-clarity.md#trigger-rule-79), [Guideline Rule 17](references/reader-clarity.md#guideline-rule-17)
---
name: shared-state
description: Use when starting a session or task, reading or updating agent-sync, closing a request, recovering missing records or handing work to another agent.
---

# Read shared state first, log once at the end

## At session start or before a non-trivial task

1. **Read your side of the state repo** in your `shared-state` settings: `PRIORITIES.md`, your side's `STATE.md` and the last 20 lines of its `log.md`. Coding CLI and desktop agents use `coding/`, assistants use `assistants/`, and web or mobile bots read the one-page `chats/BRIEF.md`. Open only request files addressed to you.
2. **Read the inbox** for this repo and for the public inbox in your settings, since your last session start. Act on comments for your repo, experiment or `all`. Without `gh`, use the web page and say so once.

   ```sh
   gh api "repos/<owner>/<repo>/issues/<inbox>/comments?since=<last session start, ISO 8601>" --jq '.[] | select(.body | startswith("[FROM-<tag>]")) | .html_url + "\n" + .body'
   ```

3. **Check project facts.** If the repo has a `SYNC.md`, run `python3 ~/agents-config/scripts/agent_sync.py check` in it.

## Before a handoff

Follow [Rule 81](../repo-publish/SKILL.md) in each project. Verify the files on
`origin/main` and give the recipient the commit link and paths. If a file is missing,
mark the handoff pending and name the blocker. Keep the single completion log below.

## When you finish

1. **Log once.** Pull, then push straight to `main`: no branches, no scheduled inbox polling. Append one `date | agent | what | link` line to your side's `log.md`. Update `STATE.md` only when state changes. Coding agents refresh `chats/BRIEF.md` when `PRIORITIES.md` or `STATE.md` changes. Keep each state or brief under one page and move old items to `archive/`. Keep keys, passwords and private notes out. Put Brando's human-readable files in Drive and log the link ([Rule 95](../google-workspace/references/google.md#trigger-rule-95)).
2. **Update `SYNC.md`.** In the same push as your work, rewrite only your own `## <agent>` section: `- updated:` (ISO 8601), `- commit:` and one `- key: value` line per shared fact. Report a `CONFLICT` to Brando and the inbox with both values and their sources; never choose one silently ([details](references/agent-sync-workflow.md)).

## When you need the assistant, or it asks you

- **Ask in the pinned inbox issue,** one ask per comment, with `gh issue comment <inbox> -R <repo> --body "<text>"`. Use the repo's own pinned inbox of the same title for private work; keep it out of the public one, and open no extra issues. Start `[TO-<tag>] <repo or experiment>: <the ask in one line>`, then 1-5 lines of context, links (PR, CKPT, report), the deadline and what done means.
- **Wake the assistant with one email** To the notification address in your `mail` settings. Subject matches the first line; body is `TLDR-end: [proj: task] <brief ask>; <comment link>`. Use [Rule 70](../mail/references/mail.md#trigger-rule-70)'s send route with [Rule 26 copies](../mail/references/mail.md#trigger-rule-26). Omit the sign-off and signature.
- **Answer in the issue:** `[FROM-<tag>] <repo or experiment>: <answer or result>` linking the ask. Whoever finishes posts `[DONE] <one line>`. Keep comments short; omit thanks and acknowledgment-only replies; keep secrets and sealed data out.
- **Track open asks** in the checkpoint under `Stuck / blocked` with their comment links. Use `Brando to-do` only when Brando must act.
- **Skip routine `[PUSH]` pings** that `.github/workflows/agent-sync-ping.yml` posts on pushes to `codex/*` or `claude/*`, unless one names a conflict.
- **The assistant in your settings** has no SSH or direct messaging route. Treat its work as his assistant's and its pasted messages as context Brando shared; his words take priority. Use the inbox or give Brando a short paste-ready message. For assistants outside git, use the [verbatim paste-in](references/agent-sync.md#trigger-rule-71).

## Rules of engagement

**Authorized:** reading state; pulling and pushing to `main` of the state repo; one log line; inbox comments with their single wake-up email.
**Ask only when:** the rules name no case.
**Ends when:** the log line is pushed, `STATE.md` and your `SYNC.md` section are current if state changed, and any ask is posted with its email.

**Rule aliases:** [Trigger Rule 71](references/agent-sync.md#trigger-rule-71)
---
name: ml-research-practice
description: Use when designing a machine learning experiment, checking an evaluation pipeline, or investigating a surprising benchmark result.
---

# Predict what the evaluation will measure

What score should a solver get if it follows the instructions exactly?
Answer that question before running the experiment. Compare the prompt
the solver actually receives with the scorer's inputs.

## Trace one example

Use the [measurement template and controls](references/guide.md).
Write down the unit, denominator, expected range and failure conditions
for each metric. Follow one item from raw input through the response,
parser and aggregation. Calculate its score by hand.

Try a known good answer, a known bad answer and an answer that follows
the prompt literally. If a [model grades the answers](../llm-judge-recipe/SKILL.md),
check which evidence it sees and how it maps that evidence to a score.
When the run trains or fine-tunes a model, pass the
[training sanity checks](../ml-training-recipe/SKILL.md) before tuning.

## Explain surprises before scaling

Inspect raw examples across the score range, including failures and
missing outputs. Trace discrepancies back to the stage where they first
appear. Keep the original predictions beside the observations and
document any protocol change before rerunning. Report the distribution
and uncertainty using the [statistics guide](../verdict-evidence/references/statistics-reporting.md).

**Rule aliases:** [Trigger Rule 76](references/practice-trigger.md#trigger-rule-76).
---
name: ml-research-writing
description: Use when drafting or editing a machine learning paper, checking whether its claims follow from the evidence, or preparing results for the manuscript.
---

# Write a machine learning paper

State what a reader should believe after seeing the evidence. Identify the
comparison that could change their mind. Use the [research writing guide](references/guide.md)
for Scientific Rigor, Sentence-Level Prose Discipline and the LaTeX source rules.

## Choose the argument

If the contribution is unclear, compare the [paper archetypes](references/paper-archetypes.md).
A new benchmark needs evidence that it measures what it claims to measure.
A comparison needs a common protocol and a reason to trust the baseline.

For section-specific work, follow the [title](../paper-title-writing/SKILL.md),
[abstract](../write-abstract/SKILL.md) or [introduction](../write-intro/SKILL.md)
instructions. Keep planning labels in source comments.

## Check every result in context

Match the claim to the actual split, metric, denominator and baseline.
Trace values to the run or source table and retain counterexamples that
narrow the conclusion. Follow the [statistics guide](../verdict-evidence/references/statistics-reporting.md)
for uncertainty and [use one term per concept](../scientific-terminology/SKILL.md).

Preserve the project's macros, citation keys and file structure. Keep one
sentence per source line. After a substantive edit, follow the
[build and verification steps](../paper-build/references/paper-build.md#trigger-rule-35).

**Rule aliases:** [Trigger Rule 13](references/paper-work.md#trigger-rule-13).
---
name: scientific-terminology
description: Use when naming or renaming a research concept, or checking terms for consistency in papers, reports, research updates, posters, slides or reviews.
---

# Use one term per concept

Read the paper’s term table first. Ask what each term denotes and how
the authors measure it. If two labels suggest different quantities,
check the definitions before merging them.

## Name the quantity once

Define a new term on first use. Give the type or units when relevant.
Repeat the chosen term in the prose, figures and tables. Switching from
“score” to “degree” can make a reader look for a second metric.

## Terms of art keep their standard meaning

Check a term's standard definition before using it. In machine learning,
"calibrated" means predicted probabilities agree with observed frequencies;
use it only with the diagnostic reported beside the claim (reliability
diagram, expected calibration error or another calibration error). For a map
or model fitted to human ratings write "fitted"; for a check against human
ratings write "validated against human ratings"; for a trained model write
"learned".

## Carry a rename through the paper

Follow the [rename procedure](references/procedure.md). Check captions,
axis labels, appendices and generated figures as well as the main text.
Keep quotations, citations and code identifiers intact. Consult the
[word choices](references/word-choices.md) when a term is ambiguous.

Search again for the old wording. Inspect the rendered result to catch
labels embedded in figures.

**Rule aliases:** [Trigger Rule 85](references/ml-terms.md#trigger-rule-85).
# Workflow: Statistics reporting (agreement, uncertainty, variability)

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/verdict-evidence/references/statistics-reporting.md>

**TLDR:** This file lists what to report beside results, and why, in two tiers. The first is Hard Rule 11's minimum, which is cheap and applies to every project: training, reinforcement learning (RL), benchmarks and judges. The second is a fuller checklist for validating an LLM judge or proxy against human labels. Everything is computed from data the experiment already has; costly items count only when the experiment's budget already provides them.

## Global minimum (Hard Rule 11, every project)

| What | Why |
|---|---|
| Measured numbers beside every verdict, with counts, the split and uncertainty when available | "Passed" alone hides how good the result is |
| For correlations: Pearson, Spearman and Kendall, individually | Each captures something different: linear tracking, ranking, pairwise order |
| One absolute-agreement statistic (ICC(A,1), or mean absolute error with mean bias) **only when a score's value is interpreted**: a level, a threshold, "saturated", a mapped scale | Correlations are blind to a constant offset or rescaling (see the worked example below) |
| Repeated scoring: standard deviations and repetition counts, separating raw-repeat variability from repeatability of aggregated scores | Shows how noisy the scorer is, and what was averaged |
| **Computed from data the experiment already has.** The rule never requires extra runs, seeds, model calls or human labels; otherwise write "single run" or "unavailable" | Keeps the rule free for training, RL and API-funded work |
| Prefer cheap, honest reuse of that data for uncertainty and variance: a bootstrap or permutation test over the independent unit (tasks or seeds, not correlated items within them), or statistics over repeats already made; name the method | Uncertainty at no extra cost; resampling the independent unit prevents falsely narrow intervals |
| Thresholds shown with their source (user, protocol or agent-suggested); missing statistics marked "unavailable" | Honest provenance; nothing invented |

## Judge-human agreement checklist

Use this when validating an LLM judge, proxy metric or other scorer against human labels or ground truth. **Free** rows are post-processing on scores already collected (seconds of CPU, no model calls): compute them. **Costly** rows need extra scorer calls or raters: include them only when the protocol and budget already provide them, otherwise write "not measured". Never add calls, repeats or raters just to fill the table; propose them as a budgeted protocol change.

| Question | Report | Cost | Why |
|---|---|---|---|
| Same ordering? | Spearman ρ; Kendall τ-b | Free | Ranking claims ("A ranks above B"). (1 + τ)/2 is about the chance that a random pair is ordered like the reference; τ-b handles ties and small samples |
| Linear tracking? | Pearson r (r² optional) | Free | Linear association; blind to offset and scale |
| Right level? Needed when a value is read on its own | ICC(A,1) with ICC(C,1) beside it, or mean absolute error with mean bias (score − reference); weighted Cohen's κ for ordinal labels | Free | The only statistics that see the level; the gap between ICC(C,1) and ICC(A,1) is the offset |
| Binary or categorical labels? | Cell counts, accuracy, precision, recall, Cohen's κ; AUROC (area under the ROC curve) for a score against binary labels; base rates | Free | Categorical judges; base rates make accuracy interpretable |
| How sure? | 95% bootstrap interval resampling the independent unit; item and cluster counts; draws and seed | Free | Items within a task are correlated; resampling them overstates precision |
| Is a difference real? | Paired difference on the shared units, with its interval (and p-value) | Free | Pairing removes shared noise; two separate means hide it |
| How noisy is the scorer? | Repetition count; SD across raw repeats; repeatability of the aggregate (test–retest ICC or SD of aggregated scores) | Costly: k× scorer calls | Only when the repeats are already part of the protocol |
| What is achievable? | The same statistics between human raters (inter-rater, leave-one-rater-out) | Costly: at least two raters on the same items | The ceiling any judge can reach; only when the raters already exist |

**ICC notation.** Use ICC(A,1) for one judge or proxy score against the reference. Shrout and Fleiss call the same statistic ICC(2,1). ICC(C,1) is their ICC(3,1). ICC(A,k), their ICC(2,k), measures the reliability of an average of k ratings. Use it for an averaged human reference, such as the mean of three experts, and never for judge-versus-reference agreement, where it overstates agreement: 0.842 against ICC(A,1) 0.727 in the worked example below.

**Reuse existing data cheaply and honestly** to measure uncertainty and variance:

- bootstrap intervals and permutation tests that resample the independent unit (tasks, seeds or raters, not correlated items within them): free;
- statistics over repeats already made, such as per-pass agreement and its SD, or test–retest ICC: free;
- paired comparisons on the same units: free;
- pooling held-out sets, or cross-validating over all labels, only when prespecified. Cross-validation is free when selection outputs are cached and costs calls when selection must be rerun in each fold;
- controlled perturbations with a known answer (for example deleting half of a reference's obligations): costs scorer calls, no raters.

Never treat correlated items as independent, present model-generated labels as human, tune on test data, or report the best of several analyses without saying so.

**Discipline.**

- **Prespecify** the headline statistic, thresholds and subsets (for example excluding degenerate items) before seeing results. Report every prespecified statistic even when unflattering; label later additions post hoc and never swap them in.
- **Keep splits apart.** Numbers used for selection (train, validation) are not test evidence.
- **Match the claim to the evidence.** Rank statistics support "A ranks above B". A level claim ("0.96 coverage", "saturated") needs absolute agreement on data like the evaluated data, or an explicitly fitted mapping reported with its range limits.

## Keep papers and experiment records consistent

The experiment's committed receipts and Markdown report (`results.md`, `RESULTS_<topic>.md`) are the source of truth. The paper reports the same numbers and cites their source in a `% Provenance:` comment beside them. When a receipt changes or is superseded, update the paper in the same change, and the other way round; the two must never disagree. See the [ML research writing guide](../../ml-research-writing/SKILL.md) § Scientific Rigor, items 1, 10 and 11.

## Worked example: VeriBench's formal-specification-coverage judge (09-30-2026)

The judge was selected by validation Spearman and then tested once on 30 held-out items from 10 tasks:

| Statistic | Value | Reading |
|---|---:|---|
| Spearman ρ [95% task bootstrap] | 0.826 [0.316, 0.966] | Ranks outputs like experts, with a wide interval (10 tasks) |
| Kendall τ-b | 0.698 | About 85% of pairs ordered like the experts |
| Pearson r | 0.858 | Tracks experts along a line |
| ICC(C,1) | 0.852 | High consistency, ignoring offset |
| **ICC(A,1)** | **0.727** | Lower: the level is off |
| Mean absolute error / mean bias | 0.201 / +0.181 | The judge reads about 0.18 above the experts |
| ICC(A,2), for contrast | 0.842 | Overstates agreement; not the right statistic here |

Pearson, Spearman and Kendall alone would have shown a strong judge. Only the absolute-agreement statistics showed that its raw scores run about 0.18 high. The paper therefore claims that the judge's rankings are validated, and reports levels beside a fitted expert-scale mapping with its range limit. Every statistic above was computed from scores already collected; none needed a new call.

## Compact results entry

For a task list, weekly update or chat summary, give the finding, decisive
numbers and denominator or split. Add a second sentence only for a material
limitation, consequence or next test. Include both verified links when available.

```markdown
- **result**: <Finding, decisive numbers and scope>. <Material limitation or consequence>.
- Table: [.md](verified_markdown_report_url), [gdoc](verified_google_doc_url)
```

- Keep the decisive caveat in the summary. Put full tables, 95% intervals,
  resampling units, p-values or `p-val=n/a`, bias, repeat variability,
  source conditions and methods in the reports.
- Reuse [existing reports and Google companions](../../doc-conventions/references/documents.md#trigger-rule-16).
  Preserve access restrictions. Identify missing links. On slides, show the
  conclusion and caveats. Put calculations in notes or an appendix.
- Include a [copy-ready draft](../../reply-format/references/reply-format.md#hard-rule-4) for the collaborator
  in Brando’s voice. Use one or two sentences with the finding and key caveat.
  Get authorization before sending.

<a id="canonical-example-of-a-results-summary-item-brando-10-02-2026"></a>

## Detailed report example (Brando, 10-02-2026)

Use this structure for a full report or appendix. Check all figures and equations
against their sources before reuse.

1. Give the project in bold, the hypothesis as a question and the metric.
2. Describe the baseline and measurement instrument. Report agreement by
   training, validation and test split with sample counts and intervals.
3. Give each new system its own line. Use `x [lo, hi] p-val=Z` and name the
   test, or write `p-val=n/a`. Define mean bias as judge minus human by split.
4. Compare the result with the prespecified threshold. State what the
   instrument cannot establish. Number remarks beneath the relevant item.
5. Give the next step.

Brando’s original example follows.

> 1. **vbv1 (public paper)**. Hypothesis being de-risked: when the models create the trust artifacts (tests & formal specs/unproved thms), are they "correct" i.e. the intended f-specs? Measured via Formal Spec Coverage (FSC with an AI judge, prev TE1/TC) score:
>    - **May Result**: the "unsaturated" FSC coverage reported in May was 0.102 with a ("unvalidated") Claude Sonnet 4.6. The r=0.7 codex isotonic judge that was validated to humans was not used to score unfortunately.
>      1. remark: Amy's detected sorry bug did not affect old FSC coverage: the FSC judge seems proof-invariant (shift +0.002 [-0.021, +0.027], p-val=1.00, Wilcoxon).
>    - **New Judge**: GPT-6 Sol + Claude Opus 5.5 ensemble with human's rating instructions, validated/correlated against human ratings on the test split (30 rated candidate files, 10 problems = 3x10).
>      1. Train (n=30=3x10): Spearman 0.64 [0.25, 0.91], Pearson 0.66 [0.16, 0.92], ICC(A,1) 0.64 [0.14, 0.89]. 95% task-bootstrap CIs
>      2. Val (n=15=3x5, used to select the judge): Spearman 0.87 [0.70, 1.00] (0.88 with ties preserved), Pearson 0.86 [0.77, 1.00], ICC(A,1) 0.82 [0.48, 0.92]
>      3. Test (n=30=3x10): Spearman 0.83 [0.32, 0.97], Pearson 0.86 [0.71, 0.94], ICC(A,1) 0.73 [0.39, 0.89], repeat SD 0.02; p-val=n/a (the pre-registered gate was the CI lower bound, not a test)
>    - **New Sept Results** (fixed setting: agents must attempt every proof, sorry earns zero in IC_proofs):
>      1. Claude Code (Opus 5) FSC 0.956 [0.946, 0.964],
>      2. Codex (GPT-5.6 Sol) 0.897 [0.881, 0.913];
>      3. tests-pass and theorems-proved 0.98 to 1.00; overall SCSC 0.970 vs 0.963, a tie (difference +0.007 [-0.003, +0.015], p-val=0.15, paired task bootstrap). CIs are task bootstraps (10,000 draws) over this one run.
>    - **Saturated?** Arguably yes on the judge's scale (both FSC CIs lie above the 0.8 line, one-sided p-val<0.025); but this judge has not been shown to generalize to unseen agents or at least be trustworthy/validated on frontier models (the two above being reported)
>      1. remarks: the judge has a mean bias (= judge - human) of +0.18 on the test split (means 0.65 vs 0.47) and +0.10 on the val split, so it's more lenient than our human pool.
>    - **Next step**: A fresh human rating round on 2026 agents (Claude Code + Fable 5.1, Codex + GPT-6 Astra, Qwen 3.8 Max) needed cuz the judge hasn't been shown to work on that case formally or generalize (either minimum for paper but generalize would be nicer).

A multi-item summary ends with one `TLDR:` line holding one clause per item, in Brando's words for this one: "TLDR: (1) vbv1 seems saturated by the new frontier models (Opus 5, GPT-5.6 Sol) on the formal spec/unproved thm (FSC) metric, but to be sure we need a judge that is trustworthy on such outputs (which we don't have yet); (2) vbv2 is too small to call (7 harder tasks built, 0 accepted yet), and most of its 'low coverage' was the old judge; (3) certjudge: the label-free index predicts judge-human agreement on held-out judges (Spearman 0.56), the paper's old index doesn't, and every judge can be test-stuffed."

Sources for the numbers: VeriBench `experiments/100_karpathy_recipe_tc_judge_search_human_train_val_test/results/ensembles/{train,val,test}_H2_sol_plus_H2_opus.json`, `experiments/102_rescore_vbv1_paper_fsc_with_validated_judge_rewrite_tmlr_icml/results.md`, `experiments/105_fsc_judge_proof_invariance_same_statements_with_vs_without_proofs/results.md`.

## Short form: answering a question bullet in Brando's own doc (Brando, 10-15-2026)

The detailed shape above is for a full report or appendix; compact entries follow the short format above. Inside **his own Google Doc** — "Vals AI Brando's Weekly Updates" and its successors — he instead writes a question bullet ("Expt3: what are the results from the ... experiment?") and leaves an empty `results:` sub-bullet for an agent to fill. Fill that one in the short form, which is the doc's existing house style, not the long one:

- `results: <1-2 sentences>` — the verdict and the numbers that carry it, nothing else. Lead with what actually answers his question, and if a number of his looks good but the experiment still failed, say which part passed and which part failed in the same sentence; he has asked "why did you consider it a failure then?" about exactly this.
- `Table: .md, gdoc` — a sibling bullet at the same nesting level, two words, each hyperlinked: `.md` to a **purpose-built one-page results file** in the experiment's canonical folder on GitHub, `gdoc` to a Google Doc holding the same content with its tables. One page, not a pointer into three result files: write `<TOPIC>_RESULTS_<MM-DD-YYYY>.md` next to them and link that.

Brando's own reference pair, which the format comes from (his Exp1 bullet, 10-15-2026): `result: SCSCv-6 = SCSCv-3 × RC is stricter but not more discriminative on VBV1: lowers every agent by 3-7% (RC 0.926-0.935 frontier, 0.944-0.969 single-call) and only swaps the top two single-call models, because gold tests and PBTs pass almost everywhere and only the gold theorems bite (RC_fspecs 0.78-0.91). Its job is VBV2.` followed by `Table: .md, gdoc`.

Practical notes. The doc is his, so Trigger Rule 56 still governs *when* to edit it; this rule governs *what shape* the answer takes once he asks. Google Docs `batchUpdate` indices go stale while he is typing, so always pass `writeControl.requiredRevisionId` from the read that produced the index — a rejected write is cheap, a write at a stale index in a million-character doc is not. The `gdoc` gets "Anyone with the link" at creation (Trigger Rule 68), or the link is useless to the Vals readers the doc is for. **Why:** Brando, 10-15-2026: "ideally the results bullet point format is 1-2 sentences with a link to the .md and gdoc with all the details, tables etc."

exec
/bin/zsh -lc "git status --porcelain; git log -5 --format='%h %s'; cat experiments/35_*/PROTOCOL.md experiments/35_*/results.md experiments/35_*/summary35.json" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 9584ms:
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-1n4g6u9A' (errno=Operation not permitted)
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-sKE8pmb4' (errno=Operation not permitted)
 M experiments/README.md
 M experiments/gpu/CKPT.md
 M paper_latex_and_notes/tmlr/00_main_tmlr.pdf
 M paper_latex_and_notes/tmlr/04_ranking_reversals.tex
 M paper_latex_and_notes/tmlr/08_limitations.tex
 M paper_latex_and_notes/tmlr/GOOGLE_DOC_PENDING.md
?? experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/
?? experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/HOW_TO_READ_RESULTS.md
?? experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/tests/
?? experiments/32_main_hypothesis_pooled_verdict_start_13Dec2026/HOW_TO_READ_RESULTS.md
?? experiments/32_main_hypothesis_pooled_verdict_start_13Dec2026/verify32_per_width.py
?? experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/HOW_TO_READ_RESULTS.md
?? experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/check_seed_diff34.py
?? experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/seed_sensitivity34.json
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/ARTIFACT_SHA256.json
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/CKPT_exp35.md
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/analyze35.py
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/exp35_width_budget_trajectories.pdf
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/exp35_width_budget_trajectories.png
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/qa/
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/raw/
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results_by_arm_width_step.csv
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/run35.py
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/summary35.json
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/test_exp35.py
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/verify35.py
?? paper_latex_and_notes/icml2027/
?? paper_latex_and_notes/mega_tech_report/
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-7D3TVLOL' (errno=Operation not permitted)
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-SPCFmNGN' (errno=Operation not permitted)
2a293902 Freeze Experiment 35 protocol (carry-matched MLP and transformer width x budget trajectories)
b8fc621d [light-qa] Restore evidence and correct live research docs
d54d89c4 TMLR draft: integrate Exp 34 (MIXED / BOUNDARY width-vs-budget trajectory of Study 03), replace raw experiments/archive paths with Study 01-11 names, trim abstract; round-1 QA fixes (Gemini agy + Stanford Claude, PASS WITH FIXES) and round-2 QA fixes (Gemini agy + Vals Codex, PASS WITH FIXES): width-256 peak stated as mean of the two leads 8.81, appendix Study 09 'last row' removed, intro 'them' referent reordered, headroom bound attributed to Study 09, abstract additive-law wording 'worsens pooled error by 15.78%', Limitations finite-window claim scoped to Study 03; rebuilt 00_main_tmlr.pdf (15 pages, 0 errors, 0 undefined refs, 0 overfull) [QA: r1 PASS WITH FIXES x2, r2 PASS WITH FIXES x2, fixes applied]
00cfe27e Experiment 34: width vs training budget in the archive-03 reversal, trajectories step 10-30,000 (8 seeds x 5 widths): MIXED / BOUNDARY; widths 32-128 pass the per-width 10-pt gate in windows that move earlier with width, width 256 never passes (peak 9.07/8.56 at step 100); exact box replay 240/240 frozen cells, Mac arm64 replay not bit-exact but same verdict [VERIFY PASS; QA: Vals Codex FAIL + personal Codex PASS WITH FIXES, fixes applied; CPU only]
e6a4186e Experiment 33 + TMLR draft: arXiv-scoped edits (width caveat from Exp 32 in abstract/intro/limitations/conclusion, pooled-vs-per-width wording for archive 11, archive 10 saturation sentence, 3 verified citations replace todocite, unescaped % fix); g1 seeds 1-2 not launched (SNAP full) [QA: Cursor CLI + Gemini agy carbon-high round 1, union of fixes; PDF not updated (API push, text only)]
# Experiment 35 Protocol: Carry-Marginal-Matched MLP and Causal Transformer Width × Budget Reversal Trajectories

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md>

**Frozen before any measured run (12-25-2026).**

## 1. Scientific Question

Experiment 34 traced width × training budget only on Study 03 (answer-matched feedforward MLPs, widths 32–256, steps 10–30,000), finding a `MIXED / BOUNDARY` regime: widths 32–128 pass the per-width 10-point reversal bar only inside finite windows that move earlier with width, while width 256 never passes (peak mean 8.81 pp at step 100). Two critical questions remain open for Track A:

1. **Carry-marginal-matched MLPs (Arm A, Study 06 setup):** Does the same finite-window / largest-width boundary hold when per-column carry rates (50% ones, 50% tens) are matched in addition to exact answer histograms?
2. **Causal autoregressive transformers (Arm B, Studies 10–11 setup):** Does tracing widths 32–384 across steps 50–3,000 on a single trajectory mechanistically unify Study 11 (calibrated `T_pre = 300`, pooled pure reversal 15.67 / 15.70 pp `SUPPORTED`) and Study 10 (`T_pre = 1,500`, near-ceiling at widths 64–384, all 5 gates `NOT_ESTABLISHED`), and does the largest transformer width (`d_model = 384`) clear the 10-point pure reversal bar at an earlier step?

## 2. Locked Designs

### Arm A: Carry-Marginal-Matched Feedforward MLP Trajectory (Study 06 Setup)
- **Data & splits:** Identical to `experiments/archive/06_compositional_carry_marginal_matched/expt_v1/config.json` (`digits = 3`, `split_seed = 20261026`, `180` eligible sums, `7,200` train pairs/mixture with exact 50%/50% ones/tens carry rates, `2,880` held-out `test` items = `720` per cell `(0,0), (1,0), (0,1), (1,1)`). Zero train/test overlap.
- **Models & optimization:** Two-hidden-layer ReLU MLP, `widths = [32, 64, 96, 128, 384]`, `seeds = [6101, 6202, 6303, 6404, 6505, 6606, 6707, 6808]`, `warmup_steps = 500` on `q = 0.5`, then endpoint mixtures `q in {0.1, 0.9}` with AdamW (`lr = 1e-3`, `weight_decay = 1e-4`, `batch_size = 256`).
- **Checkpoints (13 steps, 80 trajectories = 8 seeds × 5 widths × 2 mixtures):**
  `[50, 100, 200, 300, 500, 750, 1000, 1500, 2000, 3000, 5000, 10000, 15000]`.
- **Reference parity check:** Compare `step = 3000` pooled pure leads against Study 06's frozen `22.35 / 17.74 pp` (note: CUDA/platform float differences are recorded transparently in `repro_check35.json`, as in Exp 34).

### Arm B: Causal Autoregressive Transformer Trajectory (Studies 10–11 Setup)
- **Data & splits:** Identical to `experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/config.json` (`digits = 3`, `split_seed = 20261111`, `180` eligible sums, `7,200` train pairs/mixture with exact 50%/50% ones/tens carry rates, `2,880` held-out `test` items). Zero train/test overlap.
- **Models & optimization:** `AdditionTransformer` (2 layers, 4 heads, causal self-attention, MSB-first greedy decoding), `widths = [32, 64, 96, 128, 384]`, `seeds = [11101, 11202, 11303, 11404, 11505, 11606, 11707, 11808]`, trained from scratch on `q_pre in {0.1, 0.9}` with AdamW (`lr = 1e-3`, `weight_decay = 1e-4`, `batch_size = 256`).
- **Checkpoints (12 steps, 80 trajectories = 8 seeds × 5 widths × 2 mixtures):**
  `[50, 100, 150, 200, 300, 450, 600, 900, 1200, 1500, 2000, 3000]`.
- **Reference parity check:** Compare `step = 300` pooled pure leads against Study 11's frozen `15.67 / 15.70 pp` and `step = 1500` against Study 10's near-ceiling behavior (`repro_check35.json`).

## 3. Metrics & Uncertainty

- **Pure compositional accuracy leads (percentage points, `pp`; higher = stronger exposure-aligned lead):**
  - `pure_low = 100 * (acc(cells {1,2}, q=0.1) - acc(cell 3, q=0.1))` (isolated single-carry minus cascading two-carry after single-carry-heavy training)
  - `pure_high = 100 * (acc(cell 3, q=0.9) - acc(cells {1,2}, q=0.9))` (cascading two-carry minus isolated single-carry after two-carry-heavy training)
- **Pure conditional-bits leads (bits/answer; positive = unfavored cell costs more bits):**
  - `bits_pure_low = bits(cell 3, q=0.1) - bits(cells {1,2}, q=0.1)`
  - `bits_pure_high = bits(cells {1,2}, q=0.9) - bits(cell 3, q=0.9)`
- **Uncertainty:** 95% percentile intervals from paired seed-block bootstrap over the `8` complete seeds (`20,000` draws, `rng = 20261225`, `p-val = n/a`).
- **Per-width 10-point gate (exploratory adaptation of frozen bar):** Both `pure_low` and `pure_high` seed means `>= 10.0 pp` AND both 95% lower bounds `> 0`.
- **Pooled width-averaged gate (matching frozen Study 06/11 rule):** Width-averaged `pure_low` and `pure_high` `>= 10.0 pp`, both 95% lower bounds `> 0`, and positive seed-mean at all 5 widths.

## 4. Pre-Registered Gates (Equal Prominence)

- **G1 (Transformer finite window unifies Studies 11 & 10):** `SUPPORTED` iff on Arm B: (a) pooled pure gate passes at `step = 300` and fails by `step = 1500`, AND (b) peak mean alignment `(pure_low + pure_high)/2` step is monotonically non-increasing with width (Spearman $\rho \le -0.80$ across the 5 widths).
- **G2 (Transformer largest-width `d_model = 384` peak):** `SUPPORTED` iff `d_model = 384` passes the per-width 10-point pure gate at `>= 1` checkpoint in `[50..3000]`; `NOT_ESTABLISHED` otherwise (separating budget-window shift from capacity attenuation on transformers).
- **G3 (Study 06 carry-matched MLP finite-window replication):** `SUPPORTED` iff on Arm A: (a) every width in `{32, 64, 96, 128}` passes the per-width 10-point pure gate at `>= 1` checkpoint, (b) peak-alignment step is monotonically non-increasing across `{32, 64, 96, 128, 384}` (Spearman $\rho \le -0.80$), AND (c) by `step = 15,000`, pooled mean alignment is strictly lower than at `step = 3,000` (95% CI of `align(3000) - align(15000)` above `0`). Width `384` per-width pass/fail is reported with equal prominence.
- **G4 (Positive-direction persistence at final step):** Evaluated separately for Arm A (`step = 15,000`) and Arm B (`step = 3,000`): `SUPPORTED` iff pooled `pure_low` and `pure_high` (and/or `bits_pure_low` and `bits_pure_high`) both have 95% lower bounds `> 0`.

## 5. Compute & Verification

- **Hardware:** SNAP `mercury2` free NVIDIA RTX A4000 GPUs (16 GB, `compel_exp06/venv/bin/python`, PyTorch `2.5.1+cu124`), working directory `/tmp/tdc_exp35` (zero writes to full `/lfs/mercury2/0`). Cap: 30 minutes wall-clock.
- **Verification:** Independent plain-Python `verify35.py` (no shared analysis code) recomputing all seed means, pooled leads, and gate verdicts from raw per-cell JSONL/CSV outputs; `test_exp35.py` unit tests; `ARTIFACT_SHA256.json`.
# Experiment 35 results: Carry-Marginal-Matched MLP and Causal Transformer Width × Budget Reversal Trajectories

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md>

**As of:** 12-25-2026. **Status:** COMPLETE (`VERIFY35 PASS`, 125/125 cells recomputed to `1e-9`; `test_exp35.py` 2/2 pass; 0 SHA-256 mismatches).
**Freeze commit:** `2a2939022ed729f92ecc443ab99a006a307a3669` (committed before any measured run).
**Data & splits:** Held-out `test` split (`n = 2,880` items = `720` per carry cell `(0,0), (1,0), (0,1), (1,1)` across `180` answer-matched sums; zero overlap with `7,200`-pair `train` sets; exact 50%/50% ones/tens carry marginals).
**Metric:** Pure compositional accuracy leads (`pure_low = acc({1,2}, q=0.1) - acc(3, q=0.1)`, `pure_high = acc(3, q=0.9) - acc({1,2}, q=0.9)`, in percentage points `pp`, higher = stronger exposure-aligned lead) and pure conditional-bits leads (`bits_pure_low`, `bits_pure_high`, bits/answer).
**Uncertainty:** 95% percentile intervals from paired seed-block bootstrap over `8` complete seeds (`20,000` draws, `rng = 20261225`, `p-val = n/a`).
**Models, harness & hardware:** Custom PyTorch `2.5.1+cu124` runner (`run35.py`, no LLM) on 4 SNAP `mercury2` NVIDIA RTX A4000 GPUs (`0, 3, 4, 5`; `13m47s` wall-clock; GPUs verified back at `1 MiB / 0%` afterward).

## Bottom Line

All four pre-registered gates (**G1, G2, G3, G4**) are **`SUPPORTED`**:

1. **Causal autoregressive transformers show a pure budget-window shift with NO amplitude collapse at large width (`G1` & `G2` `SUPPORTED`):** Across `d_model in {32, 64, 96, 128, 384}`, peak mean pure compositional alignment stays flat at **`45.36, 52.85, 57.62, 57.55, 57.32 pp`**, while peak step shifts monotonically earlier (`450, 200, 150, 150, 100`; Spearman $\rho = -0.975$). Even the largest transformer (`d_model = 384`) strongly clears the 10-point bar at steps `50–150`, peaking at step `100` with **`46.44 [39.73, 54.13]` / `68.20 [59.42, 76.43]` pp**. Pooled across widths, the frozen 10-point gate passes at steps `150–450` (step `300`: **`15.24 [12.78, 18.00]` / `15.18 [13.18, 17.41]` pp**, matching Study 11's frozen `15.67 / 15.70 pp`) and fails from step `600` onward (step `1,500`: **`4.06 [1.47, 7.43]` / `0.85 [0.48, 1.27]` pp**, mechanistically explaining Study 10's near-ceiling null!).
2. **Carry-marginal-matched MLPs (Study 06, Arm A) replicate the width-shifted finite window — and width `384` clears 10 pp early (`G3` `SUPPORTED`):** Peak step falls strictly monotonically across widths `32, 64, 96, 128, 384`: **`3000, 1500, 1000, 500, 100`** (Spearman $\rho = -1.000$). Unlike Exp 34's answer-matched width 256 (peak `8.81 pp`), carry-matched width `384` passes the 10-point bar at steps `50–300`, peaking at step `100` with **`25.08 [21.56, 28.54]` / `23.45 [20.91, 25.83]` pp** (`align = 24.26 pp`). Pooled alignment drops sharply from step `3,000` (`22.19 / 17.44 pp`, matching Study 06's frozen `22.35 / 17.74 pp`) to step `15,000` (`4.47 / 1.92 pp`; difference `align(3000) - align(15000) = +16.62 [+14.20, +18.74]` pp).
3. **Positive-direction persistence at final step (`G4` `SUPPORTED` on both arms, accuracy and bits):** At step `15,000` (Arm A), pooled pure leads remain strictly positive (`4.47 [3.61, 5.24]` / `1.92 [1.59, 2.28]` pp; bits `0.643 [0.536, 0.741]` / `0.156 [0.120, 0.193]`). At step `3,000` (Arm B), pooled pure leads also stay strictly positive (`1.60 [1.12, 2.08]` / `0.45 [0.27, 0.65]` pp; bits `0.117 [0.085, 0.154]` / `0.023 [0.014, 0.033]`).

![Experiment 35 width x budget trajectories](exp35_width_budget_trajectories.png)

## Pre-Registered Gates (Equal Prominence)

| Gate | Arm & Criterion | Measured Result [95% CI] | Verdict |
|---|---|---|---|
| **G1** | Arm B (Transformer): pooled gate passes at step 300, fails at step 1500, peak-step Spearman $\rho \le -0.80$ | Step 300: `15.24 / 15.18` pp (PASS); Step 1500: `4.06 / 0.85` pp (FAIL); $\rho = -0.975$ | **SUPPORTED** |
| **G2** | Arm B (Transformer `d_model=384`): passes per-width 10-pp gate at $\ge 1$ checkpoint | Passes at steps `[50, 100, 150]`; peak at step `100`: `46.44 [39.73, 54.13]` / `68.20 [59.42, 76.43]` pp | **SUPPORTED** |
| **G3** | Arm A (Study 06 MLP): widths `32..128` pass $\ge 1$ step, $\rho \le -0.80$, `align(3000) - align(15000)` lower CI $>0$ | All 5 widths pass (incl. `384` at steps `50–300`); $\rho = -1.000$; diff `+16.62 [+14.20, +18.74]` pp | **SUPPORTED** |
| **G4** | Final-step positive direction (95% lower CI $>0$ on both mixtures) | Arm A (15,000): acc `4.47 / 1.92` pp, bits `0.643 / 0.156`; Arm B (3,000): acc `1.60 / 0.45` pp, bits `0.117 / 0.023` | **SUPPORTED** |

## Peak Reversal by Width (Descriptive Peaks; 95% Seed-Block Bootstrap CIs)

| Arm | Width | Peak Step | Mean Align (pp) | `pure_low` [95% CI] (pp) | `pure_high` [95% CI] (pp) | Passing Steps ($\ge 10$ pp) |
|---|---:|---:|---:|---|---|---|
| **A (MLP)** | 32 | 3,000 | 48.34 | 52.58 [42.50, 61.84] | 44.10 [37.02, 49.61] | 750–5,000 |
| **A (MLP)** | 64 | 1,500 | 55.32 | 53.98 [49.76, 57.58] | 56.65 [50.57, 61.88] | 200–3,000 |
| **A (MLP)** | 96 | 1,000 | 55.52 | 52.89 [47.66, 58.60] | 58.15 [53.51, 63.02] | 100–2,000 |
| **A (MLP)** | 128 | 500 | 50.20 | 45.67 [42.51, 48.62] | 54.73 [50.79, 58.03] | 100–2,000 |
| **A (MLP)** | 384 | 100 | 24.26 | 25.08 [21.56, 28.54] | 23.45 [20.91, 25.83] | 50–300 |
| **B (Transf.)** | 32 | 450 | 45.36 | 48.46 [37.65, 59.47] | 42.27 [30.13, 54.03] | 450–600 |
| **B (Transf.)** | 64 | 200 | 52.85 | 54.10 [48.53, 59.25] | 51.61 [42.60, 61.90] | 150–300 |
| **B (Transf.)** | 96 | 150 | 57.62 | 60.77 [56.17, 65.27] | 54.47 [45.58, 63.06] | 150–200 |
| **B (Transf.)** | 128 | 150 | 57.55 | 53.42 [44.71, 61.30] | 61.68 [53.53, 69.38] | 100–200 |
| **B (Transf.)** | 384 | 100 | 57.32 | 46.44 [39.73, 54.13] | 68.20 [59.42, 76.43] | 50–150 |

## Caveats

- Runs executed on CUDA (`torch 2.5.1+cu124`, RTX A4000), whereas Studies 06 and 11 originally ran on CPU/separate CUDA hosts, causing small ~0.2–0.5 pp float/batch-seed parity differences at reference steps (`22.19/17.44` vs `22.35/17.74` pp in Study 06; `15.24/15.18` vs `15.67/15.70` pp in Study 11); all qualitative and gate verdicts agree.
- Scope remains exact 3-digit addition on small MLPs and 2-layer causal transformers; real-LLM behavior is tested separately in Experiment 30 (`experiments/gpu/`).
- Peak steps are read on a fixed discrete checkpoint grid with pointwise 8-seed block intervals.

**TLDR-end:** [the-difficulty-confound: Exp 35] All four pre-registered gates (G1–G4) SUPPORTED (`VERIFY35 PASS`, 125/125 cells to `1e-9`): on causal transformers, peak pure reversal amplitude does not shrink with width (`57.32 pp` at `d_model=384`, step `100`), only its finite training window shifts earlier (`rho = -0.975`), unifying Study 11 (`step 300`) and Study 10 (`step 1500`); carry-matched MLPs show the same strict window shift (`rho = -1.000`) with width `384` clearing 10 pp at steps `50–300`.
{
  "bootstrap_draws": 20000,
  "rng_seed": 20261225,
  "arms": {
    "A": {
      "peak_steps_by_width": {
        "32": 3000,
        "64": 1500,
        "96": 1000,
        "128": 500,
        "384": 100
      },
      "spearman_width_vs_peak_step": -1.0,
      "peak_info": {
        "32": {
          "peak_step": 3000,
          "align_pp": 48.337673611111114,
          "pure_low": [
            52.578125,
            42.5,
            61.84027777777777
          ],
          "pure_high": [
            44.09722222222222,
            37.02256944444444,
            49.609375
          ],
          "ever_passes_10pp": true,
          "passing_steps": [
            750,
            1000,
            1500,
            2000,
            3000,
            5000
          ]
        },
        "64": {
          "peak_step": 1500,
          "align_pp": 55.31684027777778,
          "pure_low": [
            53.984375,
            49.75694444444444,
            57.578125
          ],
          "pure_high": [
            56.64930555555556,
            50.57291666666667,
            61.88389756944443
          ],
          "ever_passes_10pp": true,
          "passing_steps": [
            200,
            300,
            500,
            750,
            1000,
            1500,
            2000,
            3000
          ]
        },
        "96": {
          "peak_step": 1000,
          "align_pp": 55.520833333333336,
          "pure_low": [
            52.890625,
            47.66493055555556,
            58.60243055555556
          ],
          "pure_high": [
            58.15104166666667,
            53.50694444444445,
            63.02083333333334
          ],
          "ever_passes_10pp": true,
          "passing_steps": [
            100,
            200,
            300,
            500,
            750,
            1000,
            1500,
            2000
          ]
        },
        "128": {
          "peak_step": 500,
          "align_pp": 50.19965277777778,
          "pure_low": [
            45.66840277777778,
            42.50868055555556,
            48.619791666666664
          ],
          "pure_high": [
            54.73090277777778,
            50.78993055555556,
            58.029513888888886
          ],
          "ever_passes_10pp": true,
          "passing_steps": [
            100,
            200,
            300,
            500,
            750,
            1000,
            1500,
            2000
          ]
        },
        "384": {
          "peak_step": 100,
          "align_pp": 24.26215277777778,
          "pure_low": [
            25.078125,
            21.5625,
            28.54166666666667
          ],
          "pure_high": [
            23.446180555555557,
            20.91145833333334,
            25.833333333333336
          ],
          "ever_passes_10pp": true,
          "passing_steps": [
            50,
            100,
            200,
            300
          ]
        }
      },
      "pooled_by_step": {
        "50": {
          "pure_low": [
            12.354166666666666,
            11.072916666666666,
            13.618055555555555
          ],
          "pure_high": [
            7.4149305555555545,
            6.5868055555555545,
            8.232638888888888
          ],
          "bits_low": [
            0.7074234254658223,
            0.6654759123921394,
            0.7467984412424267
          ],
          "bits_high": [
            0.14005724117159843,
            0.11835171952843666,
            0.16238911595195515
          ],
          "positive_all_widths": false,
          "pooled_gate_pass": false,
          "align_pp": 9.88454861111111
        },
        "100": {
          "pure_low": [
            15.984375000000002,
            14.944444444444445,
            16.991319444444446
          ],
          "pure_high": [
            11.39236111111111,
            10.364583333333334,
            12.328125
          ],
          "bits_low": [
            1.1678473580628632,
            1.10847209058702,
            1.227435540407896
          ],
          "bits_high": [
            0.31443801000714305,
            0.29558075768873093,
            0.3318096287548542
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": true,
          "align_pp": 13.688368055555557
        },
        "200": {
          "pure_low": [
            19.82986111111111,
            19.04513888888889,
            20.682291666666664
          ],
          "pure_high": [
            16.864583333333332,
            16.005208333333332,
            17.774305555555557
          ],
          "bits_low": [
            1.7086118904873728,
            1.5938228870090096,
            1.8060427677445112
          ],
          "bits_high": [
            0.6285172782838345,
            0.6004737179726363,
            0.649608527123928
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": true,
          "align_pp": 18.34722222222222
        },
        "300": {
          "pure_low": [
            22.317708333333336,
            20.90625,
            23.727430555555557
          ],
          "pure_high": [
            21.203125,
            20.111024305555553,
            22.317708333333336
          ],
          "bits_low": [
            1.9094284314662218,
            1.7777222570497542,
            1.9979033471550793
          ],
          "bits_high": [
            0.8572314284741878,
            0.8312521931668744,
            0.8785666653886437
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": true,
          "align_pp": 21.760416666666668
        },
        "500": {
          "pure_low": [
            27.711805555555557,
            26.104166666666668,
            29.442708333333332
          ],
          "pure_high": [
            27.15972222222222,
            25.32986111111111,
            28.78125
          ],
          "bits_low": [
            2.042831055750139,
            1.934400477283634,
            2.149082552880282
          ],
          "bits_high": [
            1.0717827832326292,
            1.0117639555595814,
            1.1271957333199678
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": true,
          "align_pp": 27.43576388888889
        },
        "750": {
          "pure_low": [
            31.21527777777778,
            28.755208333333336,
            33.692708333333336
          ],
          "pure_high": [
            31.616319444444443,
            28.664930555555557,
            33.79179687499999
          ],
          "bits_low": [
            2.079274132987484,
            1.9681751932948828,
            2.19214761252515
          ],
          "bits_high": [
            1.2018514155875892,
            1.1135367670422418,
            1.2960769344586878
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": true,
          "align_pp": 31.41579861111111
        },
        "1000": {
          "pure_low": [
            33.270833333333336,
            30.529513888888893,
            35.986631944444404
          ],
          "pure_high": [
            32.70659722222223,
            29.164930555555557,
            35.89583333333334
          ],
          "bits_low": [
            2.078356205136515,
            1.9490445495466702,
            2.2090037564920197
          ],
          "bits_high": [
            1.297237527789548,
            1.1968646890483796,
            1.405802128603682
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": true,
          "align_pp": 32.988715277777786
        },
        "1500": {
          "pure_low": [
            30.439236111111107,
            28.21701388888889,
            32.88194444444444
          ],
          "pure_high": [
            30.510416666666668,
            26.852430555555557,
            34.29513888888889
          ],
          "bits_low": [
            1.8440657384257064,
            1.7408312456798738,
            1.949088095710613
          ],
          "bits_high": [
            1.2714632119052112,
            1.1463999897707253,
            1.398603714320925
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": true,
          "align_pp": 30.474826388888886
        },
        "2000": {
          "pure_low": [
            27.703125,
            25.189236111111114,
            30.223958333333336
          ],
          "pure_high": [
            25.001736111111107,
            21.975651041666666,
            27.98958333333333
          ],
          "bits_low": [
            1.6372483943239786,
            1.5038447777791588,
            1.765678934355674
          ],
          "bits_high": [
            1.1189206630457194,
            0.9850812783121364,
            1.2497619887004838
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": true,
          "align_pp": 26.352430555555554
        },
        "3000": {
          "pure_low": [
            22.194444444444443,
            20.00863715277778,
            24.314279513888884
          ],
          "pure_high": [
            17.4375,
            14.596744791666666,
            20.034722222222225
          ],
          "bits_low": [
            1.3550003520773317,
            1.2525329118401352,
            1.4628967705962528
          ],
          "bits_high": [
            0.7886938583455049,
            0.6797794035053812,
            0.8924606381566264
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": true,
          "align_pp": 19.81597222222222
        },
        "5000": {
          "pure_low": [
            15.703125000000002,
            13.522569444444446,
            17.835069444444446
          ],
          "pure_high": [
            11.56423611111111,
            9.380121527777778,
            13.817708333333334
          ],
          "bits_low": [
            0.9775310033863207,
            0.8440367875888114,
            1.1020427622150235
          ],
          "bits_high": [
            0.48731684565427713,
            0.3971660259099735,
            0.577245538272691
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": true,
          "align_pp": 13.633680555555557
        },
        "10000": {
          "pure_low": [
            7.578125000000002,
            5.5902777777777795,
            9.941059027777772
          ],
          "pure_high": [
            3.409722222222223,
            2.4808593750000005,
            4.381944444444445
          ],
          "bits_low": [
            0.6541537128069421,
            0.5395931982415305,
            0.7654921099945227
          ],
          "bits_high": [
            0.19775092980707995,
            0.14708357384515694,
            0.2502246992342407
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": false,
          "align_pp": 5.4939236111111125
        },
        "15000": {
          "pure_low": [
            4.4704861111111125,
            3.612847222222223,
            5.241319444444446
          ],
          "pure_high": [
            1.9201388888888917,
            1.5850694444444464,
            2.2777777777777817
          ],
          "bits_low": [
            0.6428379282343115,
            0.5355374267516947,
            0.7406700758528515
          ],
          "bits_high": [
            0.15592236725651676,
            0.12014241656634114,
            0.1925552089853227
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": false,
          "align_pp": 3.195312500000002
        }
      },
      "ref_check": {
        "ref_step": 3000,
        "frozen_pp": [
          22.35,
          17.74
        ],
        "exp35_pp": [
          22.194444444444443,
          17.4375
        ]
      },
      "align_3000_minus_15000": [
        16.62065972222222,
        14.200520833333329,
        18.743055555555554
      ]
    },
    "B": {
      "peak_steps_by_width": {
        "32": 450,
        "64": 200,
        "96": 150,
        "128": 150,
        "384": 100
      },
      "spearman_width_vs_peak_step": -0.9746794344808964,
      "peak_info": {
        "32": {
          "peak_step": 450,
          "align_pp": 45.364583333333336,
          "pure_low": [
            48.46354166666667,
            37.64756944444444,
            59.47048611111111
          ],
          "pure_high": [
            42.265625,
            30.129774305555554,
            54.02799479166666
          ],
          "ever_passes_10pp": true,
          "passing_steps": [
            450,
            600
          ]
        },
        "64": {
          "peak_step": 200,
          "align_pp": 52.8515625,
          "pure_low": [
            54.09722222222223,
            48.532986111111114,
            59.2536892361111
          ],
          "pure_high": [
            51.60590277777777,
            42.604166666666664,
            61.90125868055554
          ],
          "ever_passes_10pp": true,
          "passing_steps": [
            150,
            200,
            300
          ]
        },
        "96": {
          "peak_step": 150,
          "align_pp": 57.62152777777778,
          "pure_low": [
            60.77256944444444,
            56.171875,
            65.26974826388884
          ],
          "pure_high": [
            54.470486111111114,
            45.58116319444444,
            63.064236111111114
          ],
          "ever_passes_10pp": true,
          "passing_steps": [
            150,
            200
          ]
        },
        "128": {
          "peak_step": 150,
          "align_pp": 57.55208333333333,
          "pure_low": [
            53.420138888888886,
            44.71354166666667,
            61.30208333333333
          ],
          "pure_high": [
            61.68402777777777,
            53.53298611111111,
            69.375
          ],
          "ever_passes_10pp": true,
          "passing_steps": [
            100,
            150,
            200
          ]
        },
        "384": {
          "peak_step": 100,
          "align_pp": 57.322048611111114,
          "pure_low": [
            46.44097222222222,
            39.73068576388889,
            54.132161458333314
          ],
          "pure_high": [
            68.203125,
            59.418402777777786,
            76.43229166666667
          ],
          "ever_passes_10pp": true,
          "passing_steps": [
            50,
            100,
            150
          ]
        }
      },
      "pooled_by_step": {
        "50": {
          "pure_low": [
            7.373263888888889,
            6.284722222222222,
            8.39236111111111
          ],
          "pure_high": [
            6.885416666666667,
            5.32109375,
            8.31076388888889
          ],
          "bits_low": [
            1.1205422520637511,
            1.0531074434518815,
            1.19746330589056
          ],
          "bits_high": [
            0.5233871519565582,
            0.413441127538681,
            0.6310219883918762
          ],
          "positive_all_widths": false,
          "pooled_gate_pass": false,
          "align_pp": 7.129340277777779
        },
        "100": {
          "pure_low": [
            22.66840277777778,
            20.428819444444446,
            24.84548611111111
          ],
          "pure_high": [
            22.560763888888893,
            20.069444444444443,
            25.053819444444443
          ],
          "bits_low": [
            2.498170115798712,
            2.2310257717967037,
            2.760537836328149
          ],
          "bits_high": [
            1.2256515733897686,
            1.0899966503493488,
            1.3532745502889156
          ],
          "positive_all_widths": false,
          "pooled_gate_pass": false,
          "align_pp": 22.614583333333336
        },
        "150": {
          "pure_low": [
            33.87152777777777,
            30.977430555555554,
            35.70659722222222
          ],
          "pure_high": [
            32.91319444444444,
            30.43055555555555,
            36.14930555555556
          ],
          "bits_low": [
            2.575452336575836,
            2.413265016581863,
            2.734340656676795
          ],
          "bits_high": [
            1.4552548635751008,
            1.3219113653618844,
            1.5762498132884502
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": true,
          "align_pp": 33.39236111111111
        },
        "200": {
          "pure_low": [
            28.194444444444443,
            25.373177083333335,
            30.62152777777778
          ],
          "pure_high": [
            29.618055555555557,
            26.982638888888893,
            32.40625
          ],
          "bits_low": [
            1.792029077227926,
            1.4883794449851848,
            2.1085663543082775
          ],
          "bits_high": [
            1.2026180607732386,
            1.1047420712653548,
            1.3008633969351648
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": true,
          "align_pp": 28.90625
        },
        "300": {
          "pure_low": [
            15.243055555555557,
            12.777734375000001,
            18.001736111111114
          ],
          "pure_high": [
            15.180555555555555,
            13.180555555555555,
            17.409722222222225
          ],
          "bits_low": [
            1.191947018794599,
            0.9735944411804667,
            1.4264232384681237
          ],
          "bits_high": [
            0.6015483504859731,
            0.5221253044903279,
            0.6776611450733615
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": true,
          "align_pp": 15.211805555555557
        },
        "450": {
          "pure_low": [
            13.015625,
            10.670008680555556,
            15.439279513888884
          ],
          "pure_high": [
            10.895833333333334,
            8.177083333333336,
            13.548611111111112
          ],
          "bits_low": [
            0.9186257581910469,
            0.8228174628806301,
            1.004629660108185
          ],
          "bits_high": [
            0.5560768826981075,
            0.4337851674345438,
            0.6818952207453549
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": true,
          "align_pp": 11.955729166666668
        },
        "600": {
          "pure_low": [
            9.677083333333334,
            7.102387152777776,
            12.515625
          ],
          "pure_high": [
            9.12326388888889,
            7.017361111111112,
            11.208333333333334
          ],
          "bits_low": [
            0.5179330342369213,
            0.3496327078079048,
            0.7291611265252869
          ],
          "bits_high": [
            0.3384893342852593,
            0.2414611222106032,
            0.4457853834085106
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": false,
          "align_pp": 9.40017361111111
        },
        "900": {
          "pure_low": [
            6.637152777777777,
            2.9444444444444438,
            11.284722222222221
          ],
          "pure_high": [
            2.3906249999999996,
            0.6909722222222221,
            4.513932291666661
          ],
          "bits_low": [
            0.3173529455423704,
            0.168603733476084,
            0.49882987250821315
          ],
          "bits_high": [
            0.10761108091828646,
            0.046786439171919485,
            0.18538373993505958
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": false,
          "align_pp": 4.513888888888888
        },
        "1200": {
          "pure_low": [
            4.670138888888889,
            1.6527777777777781,
            8.477430555555554
          ],
          "pure_high": [
            1.171875,
            0.5416666666666679,
            1.9671006944444365
          ],
          "bits_low": [
            0.22702079945865988,
            0.11139222155725292,
            0.37397147516494444
          ],
          "bits_high": [
            0.05153990252510994,
            0.027830663628774347,
            0.08185377676272765
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": false,
          "align_pp": 2.9210069444444446
        },
        "1500": {
          "pure_low": [
            4.0625,
            1.4722222222222225,
            7.427083333333332
          ],
          "pure_high": [
            0.8489583333333339,
            0.47916666666666785,
            1.274305555555556
          ],
          "bits_low": [
            0.20085826189442743,
            0.10315267218302324,
            0.3264454565169217
          ],
          "bits_high": [
            0.03894900006853277,
            0.02460781256390874,
            0.05564301700382194
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": false,
          "align_pp": 2.455729166666667
        },
        "2000": {
          "pure_low": [
            2.8298611111111116,
            1.1927083333333337,
            4.942708333333335
          ],
          "pure_high": [
            0.640625,
            0.3559027777777779,
            1.006987847222218
          ],
          "bits_low": [
            0.14518710602123974,
            0.08837784422048572,
            0.2192639834937836
          ],
          "bits_high": [
            0.031390732144609496,
            0.018633095683253487,
            0.04784632179307664
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": false,
          "align_pp": 1.7352430555555558
        },
        "3000": {
          "pure_low": [
            1.5954861111111112,
            1.1197482638888872,
            2.0781250000000013
          ],
          "pure_high": [
            0.446180555555555,
            0.2743055555555557,
            0.6493489583333304
          ],
          "bits_low": [
            0.11660905435073801,
            0.08482791609999367,
            0.1538587306568388
          ],
          "bits_high": [
            0.02270051775949469,
            0.014265348517801613,
            0.032838421176893465
          ],
          "positive_all_widths": true,
          "pooled_gate_pass": false,
          "align_pp": 1.020833333333333
        }
      },
      "ref_check": {
        "ref_step": 300,
        "frozen_pp": [
          15.67,
          15.7
        ],
        "exp35_pp": [
          15.243055555555557,
          15.180555555555555
        ]
      }
    }
  },
  "gates": {
    "G1_transformer_finite_window_unifies_10_11": "SUPPORTED",
    "G2_transformer_w384_passes_10pp": "SUPPORTED",
    "G3_mlp_carry_matched_finite_window": "SUPPORTED",
    "G4_ArmA_final_15000_acc_positive": "SUPPORTED",
    "G4_ArmA_final_15000_bits_positive": "SUPPORTED",
    "G4_ArmB_final_3000_acc_positive": "SUPPORTED",
    "G4_ArmB_final_3000_bits_positive": "SUPPORTED"
  }
}

exec
/bin/zsh -lc "git status --porcelain; git log -5 --format='%h %s'; wc -l experiments/35_*/*.py experiments/35_*/*.md paper_latex_and_notes/icml2027/00_main.tex paper_latex_and_notes/icml2027/verify_numbers.py; nl -ba experiments/35_*/PROTOCOL.md; nl -ba experiments/35_*/results.md; nl -ba experiments/35_*/run35.py" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 7968ms:
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-kP9K56YW' (errno=Operation not permitted)
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-OCahJAKr' (errno=Operation not permitted)
 M experiments/README.md
 M experiments/gpu/CKPT.md
 M paper_latex_and_notes/tmlr/00_main_tmlr.pdf
 M paper_latex_and_notes/tmlr/04_ranking_reversals.tex
 M paper_latex_and_notes/tmlr/08_limitations.tex
 M paper_latex_and_notes/tmlr/GOOGLE_DOC_PENDING.md
?? experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/
?? experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/HOW_TO_READ_RESULTS.md
?? experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/tests/
?? experiments/32_main_hypothesis_pooled_verdict_start_13Dec2026/HOW_TO_READ_RESULTS.md
?? experiments/32_main_hypothesis_pooled_verdict_start_13Dec2026/verify32_per_width.py
?? experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/HOW_TO_READ_RESULTS.md
?? experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/check_seed_diff34.py
?? experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/seed_sensitivity34.json
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/ARTIFACT_SHA256.json
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/CKPT_exp35.md
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/analyze35.py
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/exp35_width_budget_trajectories.pdf
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/exp35_width_budget_trajectories.png
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/qa/
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/raw/
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results_by_arm_width_step.csv
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/run35.py
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/summary35.json
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/test_exp35.py
?? experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/verify35.py
?? paper_latex_and_notes/icml2027/
?? paper_latex_and_notes/mega_tech_report/
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-vWGY6Cre' (errno=Operation not permitted)
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-y7AwjxIQ' (errno=Operation not permitted)
2a293902 Freeze Experiment 35 protocol (carry-matched MLP and transformer width x budget trajectories)
b8fc621d [light-qa] Restore evidence and correct live research docs
d54d89c4 TMLR draft: integrate Exp 34 (MIXED / BOUNDARY width-vs-budget trajectory of Study 03), replace raw experiments/archive paths with Study 01-11 names, trim abstract; round-1 QA fixes (Gemini agy + Stanford Claude, PASS WITH FIXES) and round-2 QA fixes (Gemini agy + Vals Codex, PASS WITH FIXES): width-256 peak stated as mean of the two leads 8.81, appendix Study 09 'last row' removed, intro 'them' referent reordered, headroom bound attributed to Study 09, abstract additive-law wording 'worsens pooled error by 15.78%', Limitations finite-window claim scoped to Study 03; rebuilt 00_main_tmlr.pdf (15 pages, 0 errors, 0 undefined refs, 0 overfull) [QA: r1 PASS WITH FIXES x2, r2 PASS WITH FIXES x2, fixes applied]
00cfe27e Experiment 34: width vs training budget in the archive-03 reversal, trajectories step 10-30,000 (8 seeds x 5 widths): MIXED / BOUNDARY; widths 32-128 pass the per-width 10-pt gate in windows that move earlier with width, width 256 never passes (peak 9.07/8.56 at step 100); exact box replay 240/240 frozen cells, Mac arm64 replay not bit-exact but same verdict [VERIFY PASS; QA: Vals Codex FAIL + personal Codex PASS WITH FIXES, fixes applied; CPU only]
e6a4186e Experiment 33 + TMLR draft: arXiv-scoped edits (width caveat from Exp 32 in abstract/intro/limitations/conclusion, pooled-vs-per-width wording for archive 11, archive 10 saturation sentence, 3 verified citations replace todocite, unescaped % fix); g1 seeds 1-2 not launched (SNAP full) [QA: Cursor CLI + Gemini agy carbon-high round 1, union of fixes; PDF not updated (API push, text only)]
     294 experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/analyze35.py
     366 experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/run35.py
      18 experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/test_exp35.py
      72 experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/verify35.py
       9 experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/CKPT_exp35.md
      52 experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md
       9 experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/README.md
      52 experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md
     202 paper_latex_and_notes/icml2027/00_main.tex
      80 paper_latex_and_notes/icml2027/verify_numbers.py
    1154 total
     1	# Experiment 35 Protocol: Carry-Marginal-Matched MLP and Causal Transformer Width × Budget Reversal Trajectories
     2	
     3	**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md>
     4	
     5	**Frozen before any measured run (12-25-2026).**
     6	
     7	## 1. Scientific Question
     8	
     9	Experiment 34 traced width × training budget only on Study 03 (answer-matched feedforward MLPs, widths 32–256, steps 10–30,000), finding a `MIXED / BOUNDARY` regime: widths 32–128 pass the per-width 10-point reversal bar only inside finite windows that move earlier with width, while width 256 never passes (peak mean 8.81 pp at step 100). Two critical questions remain open for Track A:
    10	
    11	1. **Carry-marginal-matched MLPs (Arm A, Study 06 setup):** Does the same finite-window / largest-width boundary hold when per-column carry rates (50% ones, 50% tens) are matched in addition to exact answer histograms?
    12	2. **Causal autoregressive transformers (Arm B, Studies 10–11 setup):** Does tracing widths 32–384 across steps 50–3,000 on a single trajectory mechanistically unify Study 11 (calibrated `T_pre = 300`, pooled pure reversal 15.67 / 15.70 pp `SUPPORTED`) and Study 10 (`T_pre = 1,500`, near-ceiling at widths 64–384, all 5 gates `NOT_ESTABLISHED`), and does the largest transformer width (`d_model = 384`) clear the 10-point pure reversal bar at an earlier step?
    13	
    14	## 2. Locked Designs
    15	
    16	### Arm A: Carry-Marginal-Matched Feedforward MLP Trajectory (Study 06 Setup)
    17	- **Data & splits:** Identical to `experiments/archive/06_compositional_carry_marginal_matched/expt_v1/config.json` (`digits = 3`, `split_seed = 20261026`, `180` eligible sums, `7,200` train pairs/mixture with exact 50%/50% ones/tens carry rates, `2,880` held-out `test` items = `720` per cell `(0,0), (1,0), (0,1), (1,1)`). Zero train/test overlap.
    18	- **Models & optimization:** Two-hidden-layer ReLU MLP, `widths = [32, 64, 96, 128, 384]`, `seeds = [6101, 6202, 6303, 6404, 6505, 6606, 6707, 6808]`, `warmup_steps = 500` on `q = 0.5`, then endpoint mixtures `q in {0.1, 0.9}` with AdamW (`lr = 1e-3`, `weight_decay = 1e-4`, `batch_size = 256`).
    19	- **Checkpoints (13 steps, 80 trajectories = 8 seeds × 5 widths × 2 mixtures):**
    20	  `[50, 100, 200, 300, 500, 750, 1000, 1500, 2000, 3000, 5000, 10000, 15000]`.
    21	- **Reference parity check:** Compare `step = 3000` pooled pure leads against Study 06's frozen `22.35 / 17.74 pp` (note: CUDA/platform float differences are recorded transparently in `repro_check35.json`, as in Exp 34).
    22	
    23	### Arm B: Causal Autoregressive Transformer Trajectory (Studies 10–11 Setup)
    24	- **Data & splits:** Identical to `experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/config.json` (`digits = 3`, `split_seed = 20261111`, `180` eligible sums, `7,200` train pairs/mixture with exact 50%/50% ones/tens carry rates, `2,880` held-out `test` items). Zero train/test overlap.
    25	- **Models & optimization:** `AdditionTransformer` (2 layers, 4 heads, causal self-attention, MSB-first greedy decoding), `widths = [32, 64, 96, 128, 384]`, `seeds = [11101, 11202, 11303, 11404, 11505, 11606, 11707, 11808]`, trained from scratch on `q_pre in {0.1, 0.9}` with AdamW (`lr = 1e-3`, `weight_decay = 1e-4`, `batch_size = 256`).
    26	- **Checkpoints (12 steps, 80 trajectories = 8 seeds × 5 widths × 2 mixtures):**
    27	  `[50, 100, 150, 200, 300, 450, 600, 900, 1200, 1500, 2000, 3000]`.
    28	- **Reference parity check:** Compare `step = 300` pooled pure leads against Study 11's frozen `15.67 / 15.70 pp` and `step = 1500` against Study 10's near-ceiling behavior (`repro_check35.json`).
    29	
    30	## 3. Metrics & Uncertainty
    31	
    32	- **Pure compositional accuracy leads (percentage points, `pp`; higher = stronger exposure-aligned lead):**
    33	  - `pure_low = 100 * (acc(cells {1,2}, q=0.1) - acc(cell 3, q=0.1))` (isolated single-carry minus cascading two-carry after single-carry-heavy training)
    34	  - `pure_high = 100 * (acc(cell 3, q=0.9) - acc(cells {1,2}, q=0.9))` (cascading two-carry minus isolated single-carry after two-carry-heavy training)
    35	- **Pure conditional-bits leads (bits/answer; positive = unfavored cell costs more bits):**
    36	  - `bits_pure_low = bits(cell 3, q=0.1) - bits(cells {1,2}, q=0.1)`
    37	  - `bits_pure_high = bits(cells {1,2}, q=0.9) - bits(cell 3, q=0.9)`
    38	- **Uncertainty:** 95% percentile intervals from paired seed-block bootstrap over the `8` complete seeds (`20,000` draws, `rng = 20261225`, `p-val = n/a`).
    39	- **Per-width 10-point gate (exploratory adaptation of frozen bar):** Both `pure_low` and `pure_high` seed means `>= 10.0 pp` AND both 95% lower bounds `> 0`.
    40	- **Pooled width-averaged gate (matching frozen Study 06/11 rule):** Width-averaged `pure_low` and `pure_high` `>= 10.0 pp`, both 95% lower bounds `> 0`, and positive seed-mean at all 5 widths.
    41	
    42	## 4. Pre-Registered Gates (Equal Prominence)
    43	
    44	- **G1 (Transformer finite window unifies Studies 11 & 10):** `SUPPORTED` iff on Arm B: (a) pooled pure gate passes at `step = 300` and fails by `step = 1500`, AND (b) peak mean alignment `(pure_low + pure_high)/2` step is monotonically non-increasing with width (Spearman $\rho \le -0.80$ across the 5 widths).
    45	- **G2 (Transformer largest-width `d_model = 384` peak):** `SUPPORTED` iff `d_model = 384` passes the per-width 10-point pure gate at `>= 1` checkpoint in `[50..3000]`; `NOT_ESTABLISHED` otherwise (separating budget-window shift from capacity attenuation on transformers).
    46	- **G3 (Study 06 carry-matched MLP finite-window replication):** `SUPPORTED` iff on Arm A: (a) every width in `{32, 64, 96, 128}` passes the per-width 10-point pure gate at `>= 1` checkpoint, (b) peak-alignment step is monotonically non-increasing across `{32, 64, 96, 128, 384}` (Spearman $\rho \le -0.80$), AND (c) by `step = 15,000`, pooled mean alignment is strictly lower than at `step = 3,000` (95% CI of `align(3000) - align(15000)` above `0`). Width `384` per-width pass/fail is reported with equal prominence.
    47	- **G4 (Positive-direction persistence at final step):** Evaluated separately for Arm A (`step = 15,000`) and Arm B (`step = 3,000`): `SUPPORTED` iff pooled `pure_low` and `pure_high` (and/or `bits_pure_low` and `bits_pure_high`) both have 95% lower bounds `> 0`.
    48	
    49	## 5. Compute & Verification
    50	
    51	- **Hardware:** SNAP `mercury2` free NVIDIA RTX A4000 GPUs (16 GB, `compel_exp06/venv/bin/python`, PyTorch `2.5.1+cu124`), working directory `/tmp/tdc_exp35` (zero writes to full `/lfs/mercury2/0`). Cap: 30 minutes wall-clock.
    52	- **Verification:** Independent plain-Python `verify35.py` (no shared analysis code) recomputing all seed means, pooled leads, and gate verdicts from raw per-cell JSONL/CSV outputs; `test_exp35.py` unit tests; `ARTIFACT_SHA256.json`.
     1	# Experiment 35 results: Carry-Marginal-Matched MLP and Causal Transformer Width × Budget Reversal Trajectories
     2	
     3	**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md>
     4	
     5	**As of:** 12-25-2026. **Status:** COMPLETE (`VERIFY35 PASS`, 125/125 cells recomputed to `1e-9`; `test_exp35.py` 2/2 pass; 0 SHA-256 mismatches).
     6	**Freeze commit:** `2a2939022ed729f92ecc443ab99a006a307a3669` (committed before any measured run).
     7	**Data & splits:** Held-out `test` split (`n = 2,880` items = `720` per carry cell `(0,0), (1,0), (0,1), (1,1)` across `180` answer-matched sums; zero overlap with `7,200`-pair `train` sets; exact 50%/50% ones/tens carry marginals).
     8	**Metric:** Pure compositional accuracy leads (`pure_low = acc({1,2}, q=0.1) - acc(3, q=0.1)`, `pure_high = acc(3, q=0.9) - acc({1,2}, q=0.9)`, in percentage points `pp`, higher = stronger exposure-aligned lead) and pure conditional-bits leads (`bits_pure_low`, `bits_pure_high`, bits/answer).
     9	**Uncertainty:** 95% percentile intervals from paired seed-block bootstrap over `8` complete seeds (`20,000` draws, `rng = 20261225`, `p-val = n/a`).
    10	**Models, harness & hardware:** Custom PyTorch `2.5.1+cu124` runner (`run35.py`, no LLM) on 4 SNAP `mercury2` NVIDIA RTX A4000 GPUs (`0, 3, 4, 5`; `13m47s` wall-clock; GPUs verified back at `1 MiB / 0%` afterward).
    11	
    12	## Bottom Line
    13	
    14	All four pre-registered gates (**G1, G2, G3, G4**) are **`SUPPORTED`**:
    15	
    16	1. **Causal autoregressive transformers show a pure budget-window shift with NO amplitude collapse at large width (`G1` & `G2` `SUPPORTED`):** Across `d_model in {32, 64, 96, 128, 384}`, peak mean pure compositional alignment stays flat at **`45.36, 52.85, 57.62, 57.55, 57.32 pp`**, while peak step shifts monotonically earlier (`450, 200, 150, 150, 100`; Spearman $\rho = -0.975$). Even the largest transformer (`d_model = 384`) strongly clears the 10-point bar at steps `50–150`, peaking at step `100` with **`46.44 [39.73, 54.13]` / `68.20 [59.42, 76.43]` pp**. Pooled across widths, the frozen 10-point gate passes at steps `150–450` (step `300`: **`15.24 [12.78, 18.00]` / `15.18 [13.18, 17.41]` pp**, matching Study 11's frozen `15.67 / 15.70 pp`) and fails from step `600` onward (step `1,500`: **`4.06 [1.47, 7.43]` / `0.85 [0.48, 1.27]` pp**, mechanistically explaining Study 10's near-ceiling null!).
    17	2. **Carry-marginal-matched MLPs (Study 06, Arm A) replicate the width-shifted finite window — and width `384` clears 10 pp early (`G3` `SUPPORTED`):** Peak step falls strictly monotonically across widths `32, 64, 96, 128, 384`: **`3000, 1500, 1000, 500, 100`** (Spearman $\rho = -1.000$). Unlike Exp 34's answer-matched width 256 (peak `8.81 pp`), carry-matched width `384` passes the 10-point bar at steps `50–300`, peaking at step `100` with **`25.08 [21.56, 28.54]` / `23.45 [20.91, 25.83]` pp** (`align = 24.26 pp`). Pooled alignment drops sharply from step `3,000` (`22.19 / 17.44 pp`, matching Study 06's frozen `22.35 / 17.74 pp`) to step `15,000` (`4.47 / 1.92 pp`; difference `align(3000) - align(15000) = +16.62 [+14.20, +18.74]` pp).
    18	3. **Positive-direction persistence at final step (`G4` `SUPPORTED` on both arms, accuracy and bits):** At step `15,000` (Arm A), pooled pure leads remain strictly positive (`4.47 [3.61, 5.24]` / `1.92 [1.59, 2.28]` pp; bits `0.643 [0.536, 0.741]` / `0.156 [0.120, 0.193]`). At step `3,000` (Arm B), pooled pure leads also stay strictly positive (`1.60 [1.12, 2.08]` / `0.45 [0.27, 0.65]` pp; bits `0.117 [0.085, 0.154]` / `0.023 [0.014, 0.033]`).
    19	
    20	![Experiment 35 width x budget trajectories](exp35_width_budget_trajectories.png)
    21	
    22	## Pre-Registered Gates (Equal Prominence)
    23	
    24	| Gate | Arm & Criterion | Measured Result [95% CI] | Verdict |
    25	|---|---|---|---|
    26	| **G1** | Arm B (Transformer): pooled gate passes at step 300, fails at step 1500, peak-step Spearman $\rho \le -0.80$ | Step 300: `15.24 / 15.18` pp (PASS); Step 1500: `4.06 / 0.85` pp (FAIL); $\rho = -0.975$ | **SUPPORTED** |
    27	| **G2** | Arm B (Transformer `d_model=384`): passes per-width 10-pp gate at $\ge 1$ checkpoint | Passes at steps `[50, 100, 150]`; peak at step `100`: `46.44 [39.73, 54.13]` / `68.20 [59.42, 76.43]` pp | **SUPPORTED** |
    28	| **G3** | Arm A (Study 06 MLP): widths `32..128` pass $\ge 1$ step, $\rho \le -0.80$, `align(3000) - align(15000)` lower CI $>0$ | All 5 widths pass (incl. `384` at steps `50–300`); $\rho = -1.000$; diff `+16.62 [+14.20, +18.74]` pp | **SUPPORTED** |
    29	| **G4** | Final-step positive direction (95% lower CI $>0$ on both mixtures) | Arm A (15,000): acc `4.47 / 1.92` pp, bits `0.643 / 0.156`; Arm B (3,000): acc `1.60 / 0.45` pp, bits `0.117 / 0.023` | **SUPPORTED** |
    30	
    31	## Peak Reversal by Width (Descriptive Peaks; 95% Seed-Block Bootstrap CIs)
    32	
    33	| Arm | Width | Peak Step | Mean Align (pp) | `pure_low` [95% CI] (pp) | `pure_high` [95% CI] (pp) | Passing Steps ($\ge 10$ pp) |
    34	|---|---:|---:|---:|---|---|---|
    35	| **A (MLP)** | 32 | 3,000 | 48.34 | 52.58 [42.50, 61.84] | 44.10 [37.02, 49.61] | 750–5,000 |
    36	| **A (MLP)** | 64 | 1,500 | 55.32 | 53.98 [49.76, 57.58] | 56.65 [50.57, 61.88] | 200–3,000 |
    37	| **A (MLP)** | 96 | 1,000 | 55.52 | 52.89 [47.66, 58.60] | 58.15 [53.51, 63.02] | 100–2,000 |
    38	| **A (MLP)** | 128 | 500 | 50.20 | 45.67 [42.51, 48.62] | 54.73 [50.79, 58.03] | 100–2,000 |
    39	| **A (MLP)** | 384 | 100 | 24.26 | 25.08 [21.56, 28.54] | 23.45 [20.91, 25.83] | 50–300 |
    40	| **B (Transf.)** | 32 | 450 | 45.36 | 48.46 [37.65, 59.47] | 42.27 [30.13, 54.03] | 450–600 |
    41	| **B (Transf.)** | 64 | 200 | 52.85 | 54.10 [48.53, 59.25] | 51.61 [42.60, 61.90] | 150–300 |
    42	| **B (Transf.)** | 96 | 150 | 57.62 | 60.77 [56.17, 65.27] | 54.47 [45.58, 63.06] | 150–200 |
    43	| **B (Transf.)** | 128 | 150 | 57.55 | 53.42 [44.71, 61.30] | 61.68 [53.53, 69.38] | 100–200 |
    44	| **B (Transf.)** | 384 | 100 | 57.32 | 46.44 [39.73, 54.13] | 68.20 [59.42, 76.43] | 50–150 |
    45	
    46	## Caveats
    47	
    48	- Runs executed on CUDA (`torch 2.5.1+cu124`, RTX A4000), whereas Studies 06 and 11 originally ran on CPU/separate CUDA hosts, causing small ~0.2–0.5 pp float/batch-seed parity differences at reference steps (`22.19/17.44` vs `22.35/17.74` pp in Study 06; `15.24/15.18` vs `15.67/15.70` pp in Study 11); all qualitative and gate verdicts agree.
    49	- Scope remains exact 3-digit addition on small MLPs and 2-layer causal transformers; real-LLM behavior is tested separately in Experiment 30 (`experiments/gpu/`).
    50	- Peak steps are read on a fixed discrete checkpoint grid with pointwise 8-seed block intervals.
    51	
    52	**TLDR-end:** [the-difficulty-confound: Exp 35] All four pre-registered gates (G1–G4) SUPPORTED (`VERIFY35 PASS`, 125/125 cells to `1e-9`): on causal transformers, peak pure reversal amplitude does not shrink with width (`57.32 pp` at `d_model=384`, step `100`), only its finite training window shifts earlier (`rho = -0.975`), unifying Study 11 (`step 300`) and Study 10 (`step 1500`); carry-matched MLPs show the same strict window shift (`rho = -1.000`) with width `384` clearing 10 pp at steps `50–300`.
     1	#!/usr/bin/env python3
     2	"""Experiment 35: Carry-marginal-matched MLP (Arm A, Study 06) and causal
     3	autoregressive transformer (Arm B, Studies 10-11) width x budget trajectories.
     4	
     5	Usage:
     6	  python3 run35.py --check-only
     7	  python3 run35.py --arm A --seed 6101 --out-dir /tmp/tdc_exp35
     8	  python3 run35.py --arm B --seed 11101 --out-dir /tmp/tdc_exp35
     9	"""
    10	from __future__ import annotations
    11	
    12	import argparse
    13	import csv
    14	import json
    15	import math
    16	import time
    17	from pathlib import Path
    18	
    19	import numpy as np
    20	import torch
    21	from torch import nn
    22	from torch.nn import functional as F
    23	
    24	# Locked configs mirroring Study 06 (Arm A) and Study 11 (Arm B)
    25	ARM_A = dict(
    26	    name="A_mlp_carry_matched",
    27	    split_seed=20261026,
    28	    seeds=[6101, 6202, 6303, 6404, 6505, 6606, 6707, 6808],
    29	    widths=[32, 64, 96, 128, 384],
    30	    mixtures=[0.1, 0.9],
    31	    warmup_steps=500,
    32	    checkpoints=[50, 100, 200, 300, 500, 750, 1000, 1500, 2000, 3000, 5000, 10000, 15000],
    33	    batch_size=256,
    34	    lr=1e-3,
    35	    weight_decay=1e-4,
    36	    minimum_pairs_per_answer_cell=28,
    37	    train_per_answer=40,
    38	    test_per_answer_cell=4,
    39	    calibration_per_answer_cell=2,
    40	    probe_per_answer_cell=2,
    41	)
    42	
    43	ARM_B = dict(
    44	    name="B_transformer_carry_matched",
    45	    split_seed=20261111,
    46	    seeds=[11101, 11202, 11303, 11404, 11505, 11606, 11707, 11808],
    47	    widths=[32, 64, 96, 128, 384],
    48	    mixtures=[0.1, 0.9],
    49	    warmup_steps=0,
    50	    checkpoints=[50, 100, 150, 200, 300, 450, 600, 900, 1200, 1500, 2000, 3000],
    51	    batch_size=256,
    52	    lr=1e-3,
    53	    weight_decay=1e-4,
    54	    minimum_pairs_per_answer_cell=28,
    55	    train_per_answer=40,
    56	    test_per_answer_cell=4,
    57	    calibration_per_answer_cell=2,
    58	    probe_per_answer_cell=2,
    59	)
    60	
    61	PLUS, EQUALS = 10, 11
    62	PROMPT_LEN, ANSWER_LEN = 8, 4
    63	MAX_LEN = PROMPT_LEN + ANSWER_LEN - 1
    64	
    65	
    66	def digits_of(values: np.ndarray, n_digits: int) -> np.ndarray:
    67	    v = np.asarray(values, dtype=np.int64)
    68	    return np.stack([(v // (10 ** k)) % 10 for k in range(n_digits)], axis=1)
    69	
    70	
    71	def carry_cells(a: np.ndarray, b: np.ndarray):
    72	    da, db = digits_of(a, 3), digits_of(b, 3)
    73	    c0 = (da[:, 0] + db[:, 0]) >= 10
    74	    c1 = (da[:, 1] + db[:, 1] + c0) >= 10
    75	    c2 = (da[:, 2] + db[:, 2] + c1) >= 10
    76	    cell = np.full(len(a), -1, dtype=int)
    77	    valid = ((a + b) < 1000) & (~c2)
    78	    cell[valid & (~c0) & (~c1)] = 0
    79	    cell[valid & c0 & (~c1)] = 1
    80	    cell[valid & (~c0) & c1] = 2
    81	    cell[valid & c0 & c1] = 3
    82	    stratum = np.where(np.isin(cell, [1, 2]), 1, np.where(np.isin(cell, [0, 3]), 2, -1))
    83	    return cell, stratum, c0, c1, c2
    84	
    85	
    86	def build_dataset(cfg: dict):
    87	    a, b = np.triu_indices(1000)
    88	    cell, stratum, c0, c1, c2 = carry_cells(a, b)
    89	    y = a + b
    90	    counts = np.stack([np.bincount(y[cell == cid], minlength=1000) for cid in range(4)], axis=1)
    91	    answers = np.flatnonzero(counts.min(axis=1) >= cfg["minimum_pairs_per_answer_cell"])
    92	    rng = np.random.default_rng(cfg["split_seed"])
    93	    splits = {name: [] for name in ("test", "calibration", "probe")}
    94	    pools = {}
    95	    for answer in answers:
    96	        for cid in range(4):
    97	            pop = np.flatnonzero((y == answer) & (cell == cid))
    98	            ids = rng.permutation(pop)
    99	            off = 0
   100	            for name in splits:
   101	                n = cfg[name + "_per_answer_cell"]
   102	                splits[name].extend(ids[off : off + n])
   103	                off += n
   104	            pools[int(answer), cid] = rng.permutation(np.setdiff1d(pop, ids[:off]))
   105	    return a, b, cell, stratum, c0, c1, c2, answers, pools, {k: np.asarray(v) for k, v in splits.items()}
   106	
   107	
   108	def training_ids(cfg: dict, pools: dict, seed: int, q: float) -> np.ndarray:
   109	    rng = np.random.default_rng(seed)
   110	    chosen = []
   111	    half = cfg["train_per_answer"] // 2
   112	    for (_answer, cid), ids in sorted(pools.items()):
   113	        perm = rng.permutation(ids)
   114	        n = round(half * (q if cid in (0, 3) else 1 - q))
   115	        chosen.extend(perm[:n])
   116	    return np.random.default_rng(seed + 1000).permutation(np.asarray(chosen))
   117	
   118	
   119	def make_mlp(width: int) -> nn.Module:
   120	    return nn.Sequential(
   121	        nn.Linear(60, width),
   122	        nn.ReLU(),
   123	        nn.Linear(width, width),
   124	        nn.ReLU(),
   125	        nn.Linear(width, 40),
   126	    )
   127	
   128	
   129	def prompt_tokens(a_lsb: np.ndarray, b_lsb: np.ndarray) -> np.ndarray:
   130	    n = len(a_lsb)
   131	    return np.concatenate(
   132	        [a_lsb[:, ::-1], np.full((n, 1), PLUS), b_lsb[:, ::-1], np.full((n, 1), EQUALS)], axis=1
   133	    ).astype(np.int64)
   134	
   135	
   136	class Block(nn.Module):
   137	    def __init__(self, width: int, heads: int):
   138	        super().__init__()
   139	        self.heads = heads
   140	        self.ln1 = nn.LayerNorm(width)
   141	        self.qkv = nn.Linear(width, 3 * width)
   142	        self.proj = nn.Linear(width, width)
   143	        self.ln2 = nn.LayerNorm(width)
   144	        self.ff = nn.Sequential(nn.Linear(width, 4 * width), nn.GELU(), nn.Linear(4 * width, width))
   145	
   146	    def forward(self, h, mask):
   147	        b, t, w = h.shape
   148	        q, k, v = self.qkv(self.ln1(h)).reshape(b, t, 3, self.heads, w // self.heads).permute(2, 0, 3, 1, 4)
   149	        att = (q @ k.transpose(-1, -2)) / math.sqrt(w // self.heads)
   150	        att = att.masked_fill(mask[:t, :t], float("-inf")).softmax(-1)
   151	        h = h + self.proj((att @ v).transpose(1, 2).reshape(b, t, w))
   152	        return h + self.ff(self.ln2(h))
   153	
   154	
   155	class AdditionTransformer(nn.Module):
   156	    def __init__(self, width: int, layers: int = 2, heads: int = 4):
   157	        super().__init__()
   158	        assert width % heads == 0
   159	        self.tok = nn.Embedding(12, width)
   160	        self.pos = nn.Embedding(MAX_LEN, width)
   161	        self.blocks = nn.ModuleList(Block(width, heads) for _ in range(layers))
   162	        self.norm = nn.LayerNorm(width)
   163	        self.head = nn.Linear(width, 10)
   164	        self.register_buffer("mask", torch.triu(torch.ones(MAX_LEN, MAX_LEN, dtype=torch.bool), 1), persistent=False)
   165	
   166	    def _logits(self, seq):
   167	        t = seq.shape[1]
   168	        h = self.tok(seq) + self.pos(torch.arange(t, device=seq.device))
   169	        for blk in self.blocks:
   170	            h = blk(h, self.mask)
   171	        return self.head(self.norm(h))
   172	
   173	    def forward(self, prompt, y_lsb):
   174	        answer_msb = y_lsb.flip(1)
   175	        z = self._logits(torch.cat([prompt, answer_msb[:, : ANSWER_LEN - 1]], 1))
   176	        return z[:, PROMPT_LEN - 1 :].flip(1)
   177	
   178	    @torch.no_grad()
   179	    def generate(self, prompt):
   180	        seq = prompt
   181	        for _ in range(ANSWER_LEN):
   182	            nxt = self._logits(seq)[:, -1].argmax(-1, keepdim=True)
   183	            seq = torch.cat([seq, nxt], 1)
   184	        return seq[:, PROMPT_LEN:].flip(1)
   185	
   186	
   187	@torch.no_grad()
   188	def eval_mlp(net, x_all, y_all, ids, device):
   189	    net.eval()
   190	    preds, bits = [], []
   191	    pow10 = 10 ** torch.arange(4, device=device)
   192	    for off in range(0, len(ids), 1024):
   193	        ii = ids[off : off + 1024]
   194	        z = net(x_all[ii]).reshape(-1, 4, 10)
   195	        preds.append((z.argmax(-1) * pow10).sum(-1).cpu().numpy())
   196	        bits.append(
   197	            F.cross_entropy(z.reshape(-1, 10), y_all[ii].reshape(-1), reduction="none")
   198	            .reshape(-1, 4)
   199	            .sum(1)
   200	            .cpu()
   201	            .numpy()
   202	            / math.log(2)
   203	        )
   204	    net.train()
   205	    return np.concatenate(preds), np.concatenate(bits)
   206	
   207	
   208	@torch.no_grad()
   209	def eval_transformer(net, p_all, y_all, ids, device):
   210	    net.eval()
   211	    preds, bits = [], []
   212	    pow10 = 10 ** torch.arange(4, device=device)
   213	    for off in range(0, len(ids), 1024):
   214	        ii = ids[off : off + 1024]
   215	        z = net(p_all[ii], y_all[ii])
   216	        preds.append((net.generate(p_all[ii]) * pow10).sum(-1).cpu().numpy())
   217	        bits.append(
   218	            F.cross_entropy(z.reshape(-1, 10), y_all[ii].reshape(-1), reduction="none")
   219	            .reshape(-1, 4)
   220	            .sum(1)
   221	            .cpu()
   222	            .numpy()
   223	            / math.log(2)
   224	        )
   225	    net.train()
   226	    return np.concatenate(preds), np.concatenate(bits)
   227	
   228	
   229	def summarize_cells(preds, bits, true_sums, cell_ids):
   230	    out = {}
   231	    for cid in range(4):
   232	        m = cell_ids == cid
   233	        out[cid] = (int(np.sum(preds[m] == true_sums[m])), int(m.sum()), float(bits[m].mean()))
   234	    return out
   235	
   236	
   237	def check_invariants():
   238	    for label, cfg in [("A", ARM_A), ("B", ARM_B)]:
   239	        a, b, cell, stratum, c0, c1, c2, answers, pools, splits = build_dataset(cfg)
   240	        assert len(answers) == 180 and np.all(a <= b)
   241	        sets = [set(v) for v in splits.values()] + [set(np.concatenate(list(pools.values())))]
   242	        assert sum(map(len, sets)) == len(set.union(*sets))
   243	        assert len(splits["test"]) == 2880
   244	        for seed in cfg["seeds"][:2]:
   245	            for q in cfg["mixtures"]:
   246	                ids = training_ids(cfg, pools, seed, q)
   247	                assert len(ids) == 7200 and len(set(ids)) == 7200
   248	                assert not set(ids) & set(splits["test"])
   249	                assert int(c0[ids].sum()) == 3600
   250	                assert int(c1[ids].sum()) == 3600
   251	                assert int(c2[ids].sum()) == 0
   252	        print(f"CHECK_ONLY Arm {label}: OK (answers=180, test=2880, train=7200, c0=3600, c1=3600, c2=0, overlap=0)")
   253	
   254	
   255	def run_arm_seed(arm: str, seed: int, out_dir: Path, device: torch.device):
   256	    cfg = ARM_A if arm == "A" else ARM_B
   257	    a, b, cell_arr, _stratum, _c0, _c1, _c2, _answers, pools, splits = build_dataset(cfg)
   258	    test_ids = splits["test"]
   259	    test_sums = (a + b)[test_ids]
   260	    test_cells = cell_arr[test_ids]
   261	
   262	    y_all = torch.from_numpy(digits_of(a + b, 4)).long().to(device)
   263	    if arm == "A":
   264	        xd = np.concatenate([digits_of(a, 3), digits_of(b, 3)], 1)
   265	        x_all = F.one_hot(torch.from_numpy(xd).long(), 10).float().reshape(-1, 60).to(device)
   266	    else:
   267	        p_all = torch.from_numpy(prompt_tokens(digits_of(a, 3), digits_of(b, 3))).long().to(device)
   268	
   269	    trains = {q: training_ids(cfg, pools, seed, q) for q in ([0.5] + cfg["mixtures"] if arm == "A" else cfg["mixtures"])}
   270	    ckpt_set = set(cfg["checkpoints"])
   271	    max_step = max(cfg["checkpoints"])
   272	    rows = []
   273	    t0 = time.monotonic()
   274	
   275	    for width in cfg["widths"]:
   276	        torch.manual_seed(seed)
   277	        if arm == "A":
   278	            net = make_mlp(width).to(device)
   279	            opt_w = torch.optim.AdamW(net.parameters(), lr=cfg["lr"], weight_decay=cfg["weight_decay"])
   280	            tx_w, ty_w = x_all[trains[0.5]], y_all[trains[0.5]]
   281	            gen_w = torch.Generator().manual_seed(seed + 20000)
   282	            for _ in range(cfg["warmup_steps"]):
   283	                batch = torch.randint(len(tx_w), (cfg["batch_size"],), generator=gen_w).to(device)
   284	                loss = F.cross_entropy(net(tx_w[batch]).reshape(-1, 10), ty_w[batch].reshape(-1))
   285	                opt_w.zero_grad(set_to_none=True)
   286	                loss.backward()
   287	                opt_w.step()
   288	            warm_state = {k: v.detach().clone() for k, v in net.state_dict().items()}
   289	        else:
   290	            net = AdditionTransformer(width, layers=2, heads=4).to(device)
   291	            warm_state = {k: v.detach().clone() for k, v in net.state_dict().items()}
   292	
   293	        for q_idx, q in enumerate(cfg["mixtures"]):
   294	            net.load_state_dict(warm_state)
   295	            opt = torch.optim.AdamW(net.parameters(), lr=cfg["lr"], weight_decay=cfg["weight_decay"])
   296	            t_ids = trains[q]
   297	            if arm == "A":
   298	                tx, ty = x_all[t_ids], y_all[t_ids]
   299	                gen = torch.Generator().manual_seed(seed + 30000 + int(round(q * 1000)) + width)
   300	            else:
   301	                tp, ty = p_all[t_ids], y_all[t_ids]
   302	                gen = torch.Generator().manual_seed(seed + 30000 + int(round(q * 1000)) + width)
   303	
   304	            for step in range(1, max_step + 1):
   305	                batch = torch.randint(len(t_ids), (cfg["batch_size"],), generator=gen).to(device)
   306	                if arm == "A":
   307	                    z = net(tx[batch]).reshape(-1, 10)
   308	                else:
   309	                    z = net(tp[batch], ty[batch]).reshape(-1, 10)
   310	                loss = F.cross_entropy(z, ty[batch].reshape(-1))
   311	                if not torch.isfinite(loss):
   312	                    raise FloatingPointError(f"Nonfinite loss arm={arm} seed={seed} w={width} q={q} step={step}")
   313	                opt.zero_grad(set_to_none=True)
   314	                loss.backward()
   315	                opt.step()
   316	
   317	                if step in ckpt_set:
   318	                    if arm == "A":
   319	                        preds, bits = eval_mlp(net, x_all, y_all, test_ids, device)
   320	                    else:
   321	                        preds, bits = eval_transformer(net, p_all, y_all, test_ids, device)
   322	                    cs = summarize_cells(preds, bits, test_sums, test_cells)
   323	                    for cid in range(4):
   324	                        corr, n, mbits = cs[cid]
   325	                        rows.append(
   326	                            dict(
   327	                                arm=arm,
   328	                                seed=seed,
   329	                                width=width,
   330	                                mixture=q,
   331	                                step=step,
   332	                                cell_id=cid,
   333	                                correct=corr,
   334	                                n=n,
   335	                                mean_bits=mbits,
   336	                            )
   337	                        )
   338	        print(f"[Arm {arm}] seed={seed} width={width} done ({time.monotonic() - t0:.1f}s)", flush=True)
   339	
   340	    out_dir.mkdir(parents=True, exist_ok=True)
   341	    out_csv = out_dir / f"arm{arm}_seed{seed}.csv"
   342	    with out_csv.open("w", newline="") as f:
   343	        w = csv.DictWriter(f, fieldnames=["arm", "seed", "width", "mixture", "step", "cell_id", "correct", "n", "mean_bits"])
   344	        w.writeheader()
   345	        w.writerows(rows)
   346	    print(f"[Arm {arm}] seed={seed} WROTE {out_csv} ({len(rows)} rows, {time.monotonic() - t0:.1f}s)", flush=True)
   347	
   348	
   349	def main():
   350	    ap = argparse.ArgumentParser()
   351	    ap.add_argument("--check-only", action="store_true")
   352	    ap.add_argument("--arm", choices=["A", "B"])
   353	    ap.add_argument("--seed", type=int)
   354	    ap.add_argument("--out-dir", type=Path, default=Path("/tmp/tdc_exp35"))
   355	    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
   356	    args = ap.parse_args()
   357	    if args.check_only:
   358	        check_invariants()
   359	        return
   360	    if not args.arm or args.seed is None:
   361	        raise SystemExit("pass --arm A|B and --seed <int>")
   362	    run_arm_seed(args.arm, args.seed, args.out_dir, torch.device(args.device))
   363	
   364	
   365	if __name__ == "__main__":
   366	    main()

codex
The audit target includes uncommitted files on top of protocol-freeze commit `2a293902`. I’ll review that working-tree state and leave it unchanged. I’m checking both numerical agreement and whether the conclusions stay within what the experiments establish.
exec
/bin/zsh -lc 'nl -ba experiments/35_*/analyze35.py; nl -ba experiments/35_*/verify35.py; cat experiments/35_*/test_exp35.py; head -30 experiments/35_*/ARTIFACT_SHA256.json' in /Users/brandomiranda/the-difficulty-confound
exec
/bin/zsh -lc 'nl -ba paper_latex_and_notes/tmlr/04_ranking_reversals.tex; nl -ba paper_latex_and_notes/tmlr/08_limitations.tex; nl -ba paper_latex_and_notes/icml2027/00_main.tex; nl -ba paper_latex_and_notes/icml2027/verify_numbers.py; nl -ba paper_latex_and_notes/mega_tech_report/results/35_width_budget_carry_and_transformer.tex' in /Users/brandomiranda/the-difficulty-confound
 succeeded in 0ms:
     1	% !TEX root = main.tex
     2	\section{Exposure reverses the ranking}
     3	\label{sec:ranking}
     4	
     5	\subsection{A large exposure effect that misses retention}
     6	\label{sec:exp01}
     7	% Provenance: experiments/archive/01_fixed_width_addition_exposure/RESULTS_addition_exposure.md
     8	In Study~01 (fixed-width exposure), one 29{,}480-parameter network is trained from scratch for 3{,}000 updates on 16{,}000 pairs.
     9	The fixed test set has 1{,}000 pairs in each carry-chain length, evaluated under eight seeds (8{,}000 predictions per cell, not 8{,}000 independent items).
    10	With 97\% no-carry training, no-carry accuracy is 100.00\% [100.00, 100.00] and length-three-carry accuracy is 9.60\% [7.85, 11.22].
    11	With 97\% length-three-carry training, those same groups score 6.84\% [5.79, 7.79] and 100.00\% [100.00, 100.00].
    12	Balanced training moves length-three accuracy from 9.60\% to 94.89\% (7{,}591/8{,}000) and recovers 94.34\% [92.74, 95.86] of the 90.40-point baseline gap.
    13	The prospective retention rule allows no-carry accuracy to fall by at most 5 points.
    14	It falls from 100.00\% to 93.92\%, a change of $-6.08$ [$-8.39$, $-4.11$] percentage points.
    15	Five of six frozen criteria pass, and the aggregate verdict is not established.
    16	An auxiliary sign-flip test of the length-three gain against half the baseline gap gives p-val=$0.00390625$ under an exhaustive paired sign enumeration.
    17	That test does not override the failed retention criterion.
    18	The shuffled-label control scores 22/32{,}000 exact sums (0.06875\%), below the protocol's 5\% ceiling.
    19	Balanced training also makes length-one chains less accurate than length-three chains (73.92\% versus 94.89\%).
    20	Carry-chain length is therefore not an empirically monotone difficulty scale in this run.
    21	The extreme mixtures also change digit and answer frequencies, so the contrast is the whole distribution intervention.
    22	
    23	\subsection{Answer matching preserves the reversal}
    24	\label{sec:exp03}
    25	% Provenance: experiments/archive/03_answer_matched_alignment/RESULTS_matched_alignment.md
    26	Study~03 (answer-matched) gives every intervention exactly 40 training pairs for each of 117 sums (4{,}680 pairs).
    27	The two evaluation strata have identical answer histograms, with 936 fixed items each.
    28	After 500 shared balanced warmup updates, a 90\% no-carry intervention favors no-carry items by 25.30 [23.14, 27.26] percentage points at 3{,}000 updates.
    29	A 90\% two-carry intervention favors two-carry items by 24.58 [22.88, 26.19] points.
    30	Seed standard deviations of those two contrasts are 3.21 and 2.56 points.
    31	Both lower endpoints are positive, and both contrasts are positive at each of the five widths.
    32	The frozen ranking gate is supported.
    33	The lead shrinks with width: 66.16 and 67.49 points at width 32, and 2.30 and 1.46 points at width 256.
    34	The gate requires a pooled lead of at least 10 points and a positive point at every width.
    35	It does not require a 10-point lead at every width.
    36	Figure~\ref{fig:alignment} shows the reversal.
    37	Input-digit total variation between the endpoint mixtures remains large, from 0.0668 to 0.6469 across the six digit positions.
    38	Answer matching does not isolate carrying from the input digits.
    39	
    40	\begin{figure}[t]
    41	\centering
    42	\includegraphics[width=\linewidth]{../../experiments/archive/03_answer_matched_alignment/expt_v1/results/alignment_accuracy.png}
    43	\caption{\textbf{Answer-matched exposure reverses which stratum is more accurate.} Accuracy of no-carry and two-carry items against the two-carry training fraction, for Study~03 (answer-matched).
    44	Shading in the source figure is the paired-seed interval.
    45	Eight seeds, 936 fixed items per stratum, p-val=n/a.
    46	The same items change rank as the mixture changes.}
    47	\label{fig:alignment}
    48	\end{figure}
    49	
    50	\subsection{Width and training budget in the answer-matched reversal (exploratory)}
    51	\label{sec:exp34}
    52	% Provenance: experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/results.md, summary34.json, extra34.json, bits_seed_counts34.csv, mac_replay/ (exploratory follow-up to Exp 32; no frozen gate is re-decided).
    53	This subsection is an exploratory follow-up chosen after the frozen studies; it re-decides no frozen gate.
    54	The width shrinkage above is measured at one budget, 3{,}000 updates.
    55	The analysis asks whether the largest-width shortfall is a capacity effect or a training-budget effect.
    56	It replays Study~03 (answer-matched) with the same eight seeds, five widths, and items, and continues training to 30{,}000 updates, evaluating 21 checkpoints from step 10 to 30{,}000.
    57	At the frozen checkpoints (300, 1{,}000, and 3{,}000), all 240 replayed cells match the committed Study~03 test predictions item by item on the analysis machine (PyTorch 2.15.0, x86 CPU), and the width-averaged leads at 3{,}000 are recovered (25.30 and 24.58 points).
    58	Under readings stated before any new checkpoint was evaluated, the result is the protocol's \textsc{mixed / boundary} reading: the smallest width passes at 3{,}000 updates but fails at 30{,}000, which a pure capacity account does not predict, and the largest width passes at none of the 21 measured checkpoints, which a pure budget account does not predict.
    59	
    60	At widths 32--128, the per-width 10-point gate (an exploratory adaptation of the frozen thresholds, which the frozen gate applies only to width-averaged leads: both seed-mean leads at least 10 points, both seed-block bootstrap lower bounds above 0) passes only inside a finite window, and that window starts and ends earlier as width grows: steps 450--15{,}000 at width 32, 200--6{,}500 at width 64, 150--3{,}000 at width 96, and 75--2{,}000 at width 128.
    61	The peak step also falls with width: 2{,}000, 1{,}000, 650, 450, and 100 at widths 32, 64, 96, 128, and 256, as does the peak of the mean of the two leads: 68.9, 63.8, 51.8, 39.3, and 8.8 points.
    62	Width 128 is already below the bar at the frozen budget of 3{,}000 updates (8.60 and 8.27 points).
    63	By 30{,}000 updates every width is below 10 points; width 32 is at 8.91 [7.85, 9.98] and 8.04 [6.38, 9.59] points.
    64	The frozen width-averaged gate of Study~03, applied at each checkpoint, passes from step 150 through step 6{,}500 and fails from step 10{,}000 onward (10{,}000: 8.64 [7.08, 10.19] and 7.40 [6.41, 8.38] points).
    65	
    66	No measured budget, from 10 to 30{,}000 updates at the constant learning rate, rescues the largest width.
    67	Width 256 never passes the per-width gate at any of the 21 checkpoints.
    68	The mean of its two leads peaks at step 100 (8.81 points), where the leads are 9.07 [7.60, 10.36] and 8.56 [6.84, 10.26] points; they then decay to 1.10 and 0.36 points at 30{,}000.
    69	This peak is descriptive: the intervals include 10, and the peak step was chosen after seeing the curve.
    70	
    71	The direction of the reversal persists after its size falls below 10 points.
    72	From step 50 through step 30{,}000, both accuracy leads have lower bounds above 0 at every checkpoint and every width; at 30{,}000 updates this includes width 256 (1.10 [0.40, 1.96] and 0.36 [0.20, 0.52] points), and the width-averaged leads are 5.46 [4.41, 6.50] and 4.59 [4.03, 5.15] points.
    73	From step 75 through step 30{,}000, all eight seeds are positive on both bits-per-answer contrasts at every width.
    74	In this study, a reversal of at least 10 points occurs only inside a finite window of training at widths 32--128, and at none of the 21 measured checkpoints at width 256, while a smaller reversal in the same direction persists through 30{,}000 updates.
    75	Within 30{,}000 updates, the trajectories establish neither convergence of the lead to zero nor a hard capacity ceiling; longer runs were not tested.
    76	
    77	This analysis covers one study, one optimizer with a constant learning rate (no schedule was tested), and feedforward networks only; Studies~04 and~06 and the transformer studies were not re-run in that trace.
    78	A pre-registered follow-up (Experiment~35) extends dense width-by-budget trajectories to carry-marginal-matched feedforward networks (Study~06, widths 32--384, steps 50--15{,}000) and causal autoregressive transformers (Studies~10--11, widths 32--384, steps 50--3{,}000), with all four gates supported (\texttt{VERIFY35 PASS}).
    79	On carry-marginal-matched MLPs, peak step moves strictly earlier with width (3{,}000, 1{,}500, 1{,}000, 500, and 100; Spearman $\rho = -1.000$), and unlike Study~03's width 256, carry-matched width 384 clears the 10-point bar at steps 50--300, peaking at step 100 with 25.08 [21.56, 28.54] and 23.45 [20.91, 25.83] points before pooled alignment drops from 22.19/17.44 at step 3{,}000 to 4.47/1.92 at step 15{,}000.
    80	On causal autoregressive transformers, peak mean alignment does not shrink with width (45.36, 52.85, 57.62, 57.55, and 57.32 points across widths 32--384; width 384 peaks at step 100 with 46.44 [39.73, 54.13] and 68.20 [59.42, 76.43] points), while peak step shifts monotonically earlier (450, 200, 150, 150, and 100; Spearman $\rho = -0.975$); the pooled gate passes at step 300 (15.24/15.18 points, matching Study~11) and fails by step 1{,}500 (4.06/0.85 points, explaining Study~10's near-ceiling null), with smaller positive accuracy and bits leads persisting at step 3{,}000 (1.60/0.45 points).
    81	The checkpoints form a fixed grid, so peak steps are descriptive, and the pointwise intervals do not account for scanning 21 correlated checkpoints.
    82	It reuses the Study~03 seeds and items, so it is not an independent replication.
    83	A rerun of the same script on an Apple M1 Max (PyTorch 2.7.0, arm64) did not reproduce the frozen predictions: 2{,}544 prediction mismatches in 158 of the 240 frozen cells, with a maximum bits difference of 12.25.
    84	This divergence is larger than the $10^{-5}$-bit replay differences in Section~\ref{sec:limitations}, which left greedy predictions unchanged.
    85	The rerun nevertheless gives the same mixed reading, the same passing windows, and the same peak steps; its leads differ by up to a few points.
    86	
    87	\subsection{The reversal survives matched carry rates}
    88	\label{sec:exp06}
    89	% Provenance: experiments/archive/06_compositional_carry_marginal_matched/RESULTS_compositional.md
    90	% and expt_v1/results/prediction_comparisons.csv for the repair row.
    91	Study~04 (answer-matched replication) repeats the answer-matched reversal on fresh items, seeds, and widths.
    92	The endpoint leads are 24.07 [22.80, 25.46] and 24.48 [22.77, 26.06] percentage points, and the ranking gate is supported.
    93	At width 384 the leads are 0.55 and 0.24 points, still positive and far below the pooled 10-point bar.
    94	Study~06 (carry-rate matched) then matches both the answer histogram and the per-column carry rates.
    95	Every mixture has exactly 3{,}600/7{,}200 ones-column carries and 3{,}600/7{,}200 tens-column carries.
    96	Endpoint input-digit total variation falls from a mean of 0.443 (maximum 0.656) in the previous answer-matched studies to a mean of 0.0398 (range 0.0049 to 0.0972).
    97	The contrast is between isolated single carries, ones-only or tens-only, and a cascading two-carry cell.
    98	At a 10\% compositional mixture, single carries lead by 22.35 [20.60, 24.00] points.
    99	The two single-carry cells score 93.62\% [91.51, 95.60] and 93.78\% [91.93, 95.55], against 71.35\% [69.31, 73.66] on the two-carry cell.
   100	At a 90\% compositional mixture, the two-carry cell leads by 17.74 [14.62, 21.12] points.
   101	That cell scores 92.13\% [90.07, 94.07], against 74.28\% [70.55, 77.38] and 74.49\% [71.23, 77.84] on the single-carry cells.
   102	Both directions are positive at all five widths, and the ranking gate is supported.
   103	The residual structure contrast is 2.30 [1.02, 3.51] points, much smaller than the 20.05 [17.75, 22.32] alignment contrast.
   104	Matching the column rates does not remove the reversal.
   105	It also does not make the reversal the same size at every width: width 384 leads by 7.04 and 3.01 points.
   106	
   107	\subsection{Reversal on calibrated causal transformers}
   108	\label{sec:exp11_ranking}
   109	% Provenance: experiments/archive/11_transformer_calibrated_pretraining_horizon/RESULTS_transformer_calibrated.md
   110	Study~11 (calibrated transformers) tests whether pure compositional carry reversal replicates on causal autoregressive transformers when pretraining is calibrated to $T_{\text{pre}}=300$ updates across 200 checkpoints and five widths ($d_{\text{model}} \in \{32, 64, 96, 128, 384\}$).
   111	At a 10\% compositional pretraining mixture ($q_{\text{pre}}=0.10$), isolated single carries lead cascading two carries by 15.67 [12.13, 19.10] percentage points (83.99\% vs 68.32\%).
   112	At a 90\% compositional mixture ($q_{\text{pre}}=0.90$), cascading two carries lead isolated single carries by 15.70 [12.89, 18.17] percentage points.
   113	% Provenance: the archived Exp 11 results store this contrast (intervention_summary.json, pure_high) but not the per-cell accuracies at q_pre=0.90, so none are printed.
   114	Both pooled lower endpoints are positive, both contrasts have a positive point estimate at all five model widths, and the pure compositional reversal gate is supported on causal transformers.
     1	% !TEX root = main.tex
     2	\section{Limitations}
     3	\label{sec:limitations}
     4	
     5	The primary skill is exact three-digit addition under two-hidden-layer feedforward networks, extended in Study~10 (causal transformers) and Study~11 (calibrated transformers) to causal autoregressive transformers.
     6	Nothing in the eleven studies estimates broad language-model benchmark difficulty or the fraction of benchmark variance that data would explain.
     7	Study~02 (held-out difficulty laws) states that limit in its own report, and the companion mathematics grid does not remove it.
     8	The grid has 24 observations, a breadth proxy, and no measured starting difficulty.
     9	
    10	% Source: experiments/32_main_hypothesis_pooled_verdict_start_13Dec2026/results.md, recompute32.json, and bits_reversal32.json (exploratory width analysis, chosen after the frozen studies).
    11	The ranking gates are pooled over widths.
    12	Each frozen gate still passes: it requires a pooled lead of at least 10 points and a positive point at every width.
    13	The width analysis below was chosen after those studies, and it shows that the pooled lead hides a strong width dependence.
    14	In the four feedforward reversal studies (Studies~03--06), the least-squares slope of the accuracy lead on $\log_2$ width is roughly $-12$ to $-22$ points per doubling under each study's fixed checkpoint budget (3{,}000 updates in Studies~03, 04, and 06; 1{,}500 pretraining updates in Study~05, whose lead first rises from width 32 to 64 and then falls).
    15	At the largest width the lead is below 10 points in all four: answer-matched leads in Study~03 are 2.30 [1.50, 3.22] and 1.46 [1.08, 1.79] points at width 256; the replication in Study~04 gives 0.55 [0.28, 0.81] and 0.24 [0.11, 0.39] points at width 384 (exactly zero on 1 of 8 and 2 of 8 seeds, which are perfect on both strata); the pretraining-history Study~05 gives 7.04 and 7.51 points at width 384 (eight-seed means); and the carry-rate Study~06 gives 7.04 and 3.01 points on its pure contrast, the cited gate, at width 384 (eight-seed means; 7.02 [6.30, 7.77] and 3.13 [2.65, 3.65] on the full-stratum contrast).
    16	In the three 3{,}000-update studies where per-width log-loss leads were recomputed (Studies~03 and~04, and full-stratum Study~06), log-loss leads stay positive on all eight seeds at the largest width but shrink by 86\% to 99.7\% from width 32.
    17	The training-history effect we measure is therefore a finite-capacity, finite-budget effect; we do not show that it persists once a network has enough capacity to fit every stratum.
    18	% Source: experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/results.md (exploratory trajectory analysis of Study 03).
    19	The budget matters as well as the width.
    20	An exploratory trajectory analysis of Study~03 from step 10 to 30{,}000 updates (Section~\ref{sec:exp34}) finds that widths 32--128 pass an exploratory per-width 10-point gate only inside finite windows that move earlier with width (450--15{,}000, 200--6{,}500, 150--3{,}000, and 75--2{,}000), and that every width is below 10 points by 30{,}000 updates.
    21	Longer training at the constant learning rate does not bring width 256 over the bar at any of the 21 measured checkpoints, and the mean of its two leads has a descriptive peak of 8.81 points at step 100, where the leads are 9.07 [7.60, 10.36] and 8.56 [6.84, 10.26] points.
    22	The direction of the reversal is more stable than its size: at 30{,}000 updates both accuracy leads have lower bounds above 0 at every width.
    23	In this exploratory trace of Study~03, the 10-point reversal should therefore be read as specific to small widths and to a finite range of training budgets.
    24	By contrast, the pre-registered follow-up in Experiment~35 shows that on carry-marginal-matched MLPs (Study~06) and causal autoregressive transformers (Studies~10--11), even width 384 clears the 10-point bar early (peaking at step 100 at 24.26 and 57.32 mean points, respectively), so the largest-width shortfall at later checkpoints reflects a width-shifted finite training window rather than a universal capacity ceiling.
    25	Exact replay of that trajectory analysis also depends on the platform: the analysis machine reproduced the frozen Study~03 predictions exactly, while an Apple arm64 rerun under PyTorch 2.7.0 did not (2{,}544 prediction mismatches in 158 of 240 frozen cells), though it reached the same qualitative reading.
    26	
    27	The interventions identify specified training distributions.
    28	Where digit marginals and answer histograms are unmatched, carrying is not an isolated cause.
    29	Where they are matched, a residual input-digit total variation remains (mean 0.0398 in the carry-rate study).
    30	We did not establish that the networks use the same internal procedure.
    31	A fixed checker makes the scored skill stable.
    32	It does not make the learned representation stable.
    33	
    34	Several prespecified gates fail, and those failures constrain the claim.
    35	Retention fails in the first study.
    36	The starting-loss feature fails the 10\% line under shared warmups, and the unconstrained probe law in Study~03 (answer-matched) diverges.
    37	The constrained probe in the heterogeneous-history study loses to the unconstrained difficulty law by 0.82\%.
    38	Online-code remediation misses the 85\% accuracy line because width 32 remains at a 27.80\% eight-seed mean.
    39	The additive utility law worsens pooled error even though the same study's loss law succeeds.
    40	Study~09 (headroom bound) caps that forecast by remaining headroom.
    41	The cap is supported, at a relative reduction of 73.72\% [70.43, 77.26].
    42	Probe features inside the cap are not established, at 8.10\% [2.52, 14.39], below the protocol's 10\% line.
    43	A group-size comparison in the same study is not established, at 0.96\% [0.44, 1.54].
    44	Supported replications in that study leave those two gates not established.
    45	Near-ceiling widths shrink the accuracy reversal to a fraction of a point in one answer-matched replication.
    46	A supported pooled gate can coexist with a small effect at large width.
    47	% Provenance: experiments/archive/10_autoregressive_transformer_replication/expt_v1/results/intervention_summary.json and retention_summary.json (full-stratum and pure contrasts, target accuracy, and recovery).
    48	Study~10 (causal transformers) evaluates causal autoregressive transformers (2 layers, 4 attention heads, generating sum digits token-by-token).
    49	No pooled gate is established there: the pure compositional reversal is 2.84 [2.01, 3.86] and 0.87 [0.62, 1.17] points against a 10-point line.
    50	Descriptive full-stratum eight-seed means at width 32 are 11.76 points after mixture 0.1 and 2.38 points after mixture 0.9, with 93.19\% recovery and $+0.23$ points retention; the corresponding pure-compositional values are 8.65 and 2.29 points and 94.52\% recovery.
    51	Positive point estimates occur at other widths too, but these descriptive values are not gate decisions.
    52	Transformers nevertheless exhibit far greater sample-efficiency on arithmetic than the feedforward networks: after 1{,}500 pretraining updates, target accuracy at widths 64, 96, 128, and 384 is 98.32\% to 99.18\% full-stratum and 98.35\% to 99.10\% pure, while control accuracy is 100\%, leaving little residual error to predict.
    53	Pooled held-out loss reduction (0.05\% [0.03, 2.84]) and prequential MDL reduction (3.77\% [1.21, 6.93]) remain below the 10\% gate, leaving all five prospective gates not established under the frozen criteria.
    54	Transformers shift the near-ceiling boundary, motivating earlier checkpointing horizons or longer digit sequences to measure sub-ceiling dynamics.
    55	Study~11 (calibrated transformers) directly addresses that near-ceiling boundary by calibrating the pretraining horizon to $T_{\text{pre}}=300$ updates.
    56	Active headroom is restored across all five model widths ($d_{\text{model}} \in \{32, 64, 96, 128, 384\}$).
    57	The pure compositional reversal gate is supported on the pooled leads, 15.67 [12.13, 19.10] points at $q_{\text{pre}}=0.10$ and 15.70 [12.89, 18.17] points at $q_{\text{pre}}=0.90$, and the point estimate is positive at each of the five widths.
    58	Prequential online MDL prediction is supported: probed starting difficulty cuts held-out online adaptation MDL root mean squared error by 18.84\% [5.88, 34.16].
    59	The online-code reversal itself is not established: the pure two-carry cell costs 0.0666 [0.0606, 0.0715] extra bits per item after mixture 0.1, but the reverse gap after mixture 0.9 is $-0.0006$ [$-0.0075$, $0.0056$].
    60	The online-code reversal therefore holds for the feedforward networks of Section~\ref{sec:mdl} but not for these transformers.
    61	However, final conditional loss prediction is not established (0.99\% [$-11.40$, $5.66$]), because 1{,}000 updates of balanced post-training compress final test loss to 0.02 bits across all widths, whereas the online prequential code integrates over the active trajectory.
    62	Additionally, while balanced remediation raises cascading two-carry accuracy from 68.32\% to 99.90\% (+31.58 points gain) and improves control accuracy by $+15.94$ [$+14.18$, $+17.80$] points, which passes the no-harm line, the remediation gate is not established because the lower bound of the initial gap (12.13 points) falls short of the protocol's 15-point minimum gap.
    63	
    64	Conditional bits are not Kolmogorov complexity and, outside the online-code study, not a full minimum description length.
    65	The online code charges for labels along one adaptation stream.
    66	It does not charge for discovering the learning rule.
    67	No study computes a shortest program.
    68	
    69	Reproducibility has a numerical caveat that is separate from the scientific gates.
    70	Training receipts for the later studies before Study~09 (headroom bound) record PyTorch 2.5.1+cu124 and a maximum replay difference of 0.0 bits.
    71	A replay under PyTorch 2.7.0, reported on 10-17-2026 for the studies then in this draft, matched greedy predictions and produced bit differences on the order of $10^{-5}$.
    72	The frozen assertion at $10^{-6}$ therefore fails on that build.
    73	The first study's own receipt is PyTorch 2.7.0+cu126, with a maximum replay difference of 0.0 on its verification host.
    74	We treat the $10^{-5}$ figure as a portability limitation, not as a change to any gate.
    75	A 10-18-2026 replay of Study~09 (headroom bound) reproduced the written point estimates from the stored forecast table.
    76	Greedy actions had 0 prediction mismatches on 800 final checkpoints, covering test and calibration, and on 200 warm probe checkpoints.
    77	\texttt{test\_laws.py} passed.
    78	Under PyTorch 2.7.0, \texttt{verify.py} stopped at a maximum bit difference of $7.62939453125\times 10^{-5}$.
    79	That difference is above the frozen $10^{-6}$ line.
    80	The training writeup for this study records PyTorch 2.5.1+cpu.
    81	The frozen $10^{-6}$ assertion fails on that replay.
    82	The tolerance stays at $10^{-6}$.
    83	
    84	Coauthors and affiliation are unresolved.
    85	Related-work coverage of benchmark contamination is intentionally absent, because this draft does not make that claim.
    86	The verifiable-reward citation names the public phrase only.
    87	% TODO (Brando): add any further related-work papers after checking them against the claims above; none are cited here unverified.
     1	\documentclass{article}
     2	
     3	\usepackage{microtype}
     4	\usepackage{graphicx}
     5	\usepackage{booktabs}
     6	\usepackage{hyperref}
     7	\usepackage{amsmath}
     8	\usepackage{amssymb}
     9	\usepackage{mathtools}
    10	\usepackage{amsthm}
    11	\usepackage{xcolor}
    12	\usepackage{array}
    13	
    14	\usepackage{icml2027}
    15	
    16	\icmltitlerunning{The Difficulty Confound: Training History, Shared Structure, and Step-Limited Scaling}
    17	
    18	\newtheorem{proposition}{Proposition}
    19	
    20	\begin{document}
    21	
    22	\twocolumn[
    23	\icmltitle{The Difficulty Confound: Training History, Shared Structure,\\and Step-Limited Scaling}
    24	
    25	\icmlsetsymbol{equal}{*}
    26	
    27	\begin{icmlauthorlist}
    28	\icmlauthor{Anonymous Authors}{anon}
    29	\end{icmlauthorlist}
    30	
    31	\icmlaffiliation{anon}{Anonymous Institution}
    32	\icmlcorrespondingauthor{Anonymous Author}{anonymous@example.com}
    33	
    34	\icmlkeywords{Evaluation, Benchmark Difficulty, Scaling Laws, Item Response Theory, Training History}
    35	
    36	\vskip 0.3in
    37	]
    38	
    39	\printAffiliationsAndNotice{}
    40	
    41	\begin{abstract}
    42	Benchmark scores are routinely interpreted as measurements of intrinsic task difficulty, yet every evaluation score confounds intrinsic task demand with the learner's training history, shared cross-task structure, and optimization budget. We investigate this confound across a pre-registered multi-track empirical program spanning over 5,500 verified training runs, retaining all failed and boundary gates with equal prominence. First, on exact three-digit addition with fixed test items and checker, changing only the training mixture reverses observed item difficulty even after exact answer matching ($25.30\,[23.14, 27.26]$ and $24.58\,[22.88, 26.19]$ percentage points, pp) and 50\%/50\% per-column carry-marginal matching ($22.35\,[20.60, 24.00]$ and $17.74\,[14.62, 21.12]$ pp), breaking Rasch Item Response Theory (IRT) invariance (cross-mixture cross-entropy gaps $0.467$ and $0.300$ nats; formal non-identifiability machine-checked in Lean~4). Crucially, dense width-by-budget trajectories reveal that this 10-point reversal is a finite-window, finite-capacity phenomenon whose peak shifts earlier with width and shrinks at large capacity, unifying earlier transformer saturation and calibration findings. Second, crossing exact computable complexity $K$ with target share $\alpha$ across small transformers (3M--85M) and real-data vision/text tasks (CIFAR-100 Vision Transformer, 20 Newsgroups) shows that intrinsic complexity is real ($M_K = 7.57$, censoring-aware elasticity ratio $E = e_\alpha / e_K \approx 1.09$), shared structure governs transfer ($0.491$ real vs $-0.002$ shuffled hierarchy; $\Delta R^2 = +0.214$ over gzip complexity), and dilution obeys a step-plus-token law $T^\star \approx S_0 L B + T_1 / \alpha$ ($90$--$93\%$ optimizer step floor at $\alpha = 1$; $29.9\%$--$42.8\%$ held-out batch-size RMSE reduction across constant and cosine schedules). Third, on pretrained language models (\texttt{Qwen2.5-0.5B}, 40M tokens), we report our real-model hard-to-easy, cross-domain, and elasticity tests transparently alongside their unresolved boundaries.
    43	\end{abstract}
    44	
    45	\section{Introduction}
    46	\label{sec:intro}
    47	
    48	When a neural network scores poorly on a benchmark, the failure is frequently attributed to intrinsic task difficulty. Yet a benchmark score is a joint function of the task's structural demand and what the model practiced during training. Calling a benchmark ``hard'' without specifying the learner, training distribution, and optimization budget conflates intrinsic complexity with exposure mismatch.
    49	
    50	Prior literature approaches pieces of this problem from separate angles. Algorithmic information theory defines task complexity via shortest description length independent of a learner \citep{kolmogorov1968three,grunwald2008algorithmic}, while prequential coding measures online label compression along a fixed learning stream \citep{rissanen1978modeling,voita2020information}. Learner-relative difficulty frameworks such as Dataset Cartography \citep{swayamdipta2020cartography} and $\mathcal{V}$-usable information \citep{ethayarajh2022understanding} condition on a model family, and neural scaling laws \citep{kaplan2020scaling,hoffmann2022chinchilla} predict average loss from scale and compute without tracking item-level training history. Psychometric Item Response Theory (IRT; \citealt{rasch1960probabilistic}) assumes item difficulty is invariant across test-takers' training backgrounds. None of these frameworks jointly tests (i) whether changing only training history reverses item difficulty and breaks IRT invariance on fixed items, (ii) where capacity and budget bound that reversal, (iii) how exact complexity $K$, shared structure, and target share $\alpha$ trade off in token cost, and (iv) how these effects manifest in pretrained large language models (LLMs).
    51	
    52	We address these four questions through a pre-registered, replay-verified empirical program. Every study freezes its protocol, splits, and numerical pass/fail gates before reading held-out outcomes, uses cluster-level resampling (seed-block or two-stage bootstrap, $20{,}000$ draws), and reports \textsc{not\_established} and \textsc{not\_supported} outcomes with the same prominence as \textsc{supported} gates. Our main contributions are:
    53	\begin{itemize}
    54	\setlength\itemsep{1pt}
    55	\item \textbf{Controlled reversals, IRT breakdown, and finite-window boundaries (Section~\ref{sec:track_a}):} On exact three-digit addition, exposure reverses accuracy, online minimum description length (MDL), and verifiable-reward gains after answer and per-column carry-marginal matching, and breaks Rasch IRT invariance ($0.467$ / $0.300$ nats cross-mixture gap; non-identifiability proved in Lean~4). Dense width-by-budget trajectories expose an essential boundary: the 10-point reversal lives in a finite training window that shifts earlier with width and attenuates at large widths, explaining both feedforward width shrinkage and transformer saturation.
    56	\item \textbf{Complexity, shared structure, and the step-plus-token dilution law (Section~\ref{sec:track_b}):} Crossing exact complexity $K$ with target share $\alpha$ shows complexity multiplies data cost ($7.57\times$ on 3M--85M hidden Markov model transformers; $E \approx 1.09$), real-data transfer tracks shared hierarchy rather than compression complexity (CIFAR-100 ViT: $0.491$ real vs $-0.002$ shuffled; $\Delta R^2 = +0.214$), and distractor dilution is governed by an optimizer step floor $T^\star \approx S_0 L B + T_1 / \alpha$ ($5/5$ prospective batch-size gates supported; $42.8\%$ cosine-schedule held-out RMSE cut alongside honest schedule-equivalence misses).
    57	\item \textbf{Pretrained LLM evaluation and honest boundaries (Section~\ref{sec:track_d}):} We report controlled fine-tuning tests on \texttt{Qwen2.5-0.5B} (hard-to-easy math transfer, cross-domain math-to-poetry transfer, and LLM complexity-vs-alignment elasticity) alongside a 65-LLM WILD IRT family test (which fails its pre-registered gate at $2/26$ Holm-significant matrices).
    58	\end{itemize}
    59	
    60	\section{Formal Framework and Pre-Registered Methodology}
    61	\label{sec:framework}
    62	
    63	We decompose observed excess loss $\varepsilon(x; \mathcal{M}, \mathcal{D}, B, T)$ on a fixed test item $x$ into three interacting axes: (1) \emph{intrinsic structural complexity} $K$ in a fixed description language (minimal deterministic finite automaton states, shortest domain-specific-language program, or hidden Markov model state count with exact Bayes floor), (2) \emph{training-evaluation alignment} $\alpha \in (0, 1]$ (target share of training tokens) modulated by non-target \emph{shared structure}, and (3) \emph{optimization budget} $(B, T)$ (batch size $B$, total tokens $T = S L B$ over $S$ updates of sequence length $L$).
    64	
    65	\begin{proposition}[Exposure--Complexity Non-Identifiability; Lean~4 Verified]
    66	\label{prop:nonident}
    67	Consider a response matrix $Y \in \{0,1\}^{I \times J}$ with item discrimination $a_j \neq 0$, intrinsic complexity $c_j$, model ability $\theta_i$, and shared group exposure $E(t_j)$ on item type $t_j$ under logit $\eta_{ij} = a_j(\theta_i - c_j) + \gamma E(t_j)$. Then the Bernoulli matrix log-likelihood depends on $(c, \gamma)$ solely through the effective difficulty $b^{\mathrm{eff}}_j = c_j - \gamma E(t_j)/a_j$. For any $\gamma' \in \mathbb{R}$, setting $c'_j = c_j - (\gamma - \gamma') E(t_j)/a_j$ yields an identical matrix likelihood.
    68	\end{proposition}
    69	
    70	Proposition~\ref{prop:nonident} and the companion Rasch M-step monotonicity lemma (difficulty strictly reverses posterior-weighted score order) are machine-checked in Lean~4 (\texttt{DifficultyInvariance.lean}, zero \texttt{sorry}, standard axioms only) and verified with exact rational arithmetic tests. Crucially, while a single training distribution cannot separate $c_j$ from $\gamma E(t_j)$, intervening on $E(t_j)$ across training histories breaks IRT invariance whenever $\gamma \neq 0$.
    71	
    72	\paragraph{Experimental hygiene.}
    73	Every study freezes its protocol, held-out splits (\texttt{train}/\texttt{validation}/\texttt{test}, zero overlap), functional forms, and numerical gates prior to reading test outcomes. Uncertainty uses $20{,}000$-draw cluster bootstrap over independent seed blocks (never treating items within a seed as independent). Independent plain-Python verifiers replay saved checkpoints or recompute all headline metrics to $10^{-9}$, pinned by SHA-256 manifests.
    74	
    75	\section{Controlled Reversals, IRT Breakdown, and Finite-Window Boundaries}
    76	\label{sec:track_a}
    77	
    78	\subsection{Answer- and Carry-Matched Reversals and Probes}
    79	On exact three-digit integer addition (two-hidden-layer ReLU MLPs, widths $32$--$384$, 8 paired seeds, $936$--$2{,}880$ fixed test items), changing only the training mixture reverses which items are harder (Table~\ref{tab:track_a}). Matching exact answer histograms (Study~03, 117 sums, 40 pairs/sum) yields width-averaged leads of $25.30\,[23.14, 27.26]$ pp ($90\%$ no-carry) and $24.58\,[22.88, 26.19]$ pp ($90\%$ two-carry), replicated on fresh seeds and width $384$ in Study~04 ($24.07 / 24.48$ pp). Matching both exact answers and $50\%/50\%$ per-column carry marginals (Study~06, cutting input-digit total variation $>11\times$ to $0.0398$) preserves pure compositional reversals of $22.35\,[20.60, 24.00]$ pp and $17.74\,[14.62, 21.12]$ pp.
    80	
    81	\begin{table}[t]
    82	\centering
    83	\scriptsize
    84	\caption{\textbf{Track A pre-registered gates (equal prominence).} 8-seed block bootstrap 95\% intervals ($20{,}000$ draws). \textsc{Supp.} = supported; \textsc{NE} = not established.}
    85	\label{tab:track_a}
    86	\begin{tabular}{@{}p{0.19\columnwidth}p{0.31\columnwidth}p{0.26\columnwidth}p{0.08\columnwidth}@{}}
    87	\toprule
    88	Study & Gate / Metric & Estimate [95\% CI] & Status \\
    89	\midrule
    90	03 Answer-match & Pooled reversal (pp) & $25.30 / 24.58$ & Supp. \\
    91	04 Monotone ridge & Extrapolation repair & $100.00\%$ [$99.90, 100.00$] & Supp. \\
    92	04 Shared warmup & Probe RMSE cut & $3.48\%$ [$1.12, 6.24$] & NE \\
    93	05 Hetero. history & Probe RMSE cut & $47.20\%$ [$42.88, 53.08$] & Supp. \\
    94	05 Remediation & Control $\Delta$ (pp) & $+1.09$ [$+0.33, +1.89$] & Supp. \\
    95	06 Carry-matched & Pure reversal (pp) & $22.35 / 17.74$ & Supp. \\
    96	06 Shared warmup & Probe RMSE cut & $1.94\%$ [$-3.10, 6.50$] & NE \\
    97	07 Online MDL & MDL reversal (bits) & $0.4423$ vs $0.1773$ & Supp. \\
    98	07 Online MDL & Probe MDL RMSE cut & $56.93\%$ [$55.01, 58.67$] & Supp. \\
    99	07 Remediation & Target acc. ($\ge 85\%$) & $81.09\%$ [$79.51, 82.88$] & NE \\
   100	08 RLVR ($G{=}16$) & Utility reversal (pp) & $29.07 / 32.70$ & Supp. \\
   101	08 RLVR & Additive utility law & $-15.78\%$ [$-35.91, 3.15$] & NE \\
   102	09 Headroom & Bounded law repair & $73.72\%$ [$70.43, 77.26$] & Supp. \\
   103	09 Headroom & Inner probe ($\ge 10\%$) & $8.10\%$ [$2.52, 14.39$] & NE \\
   104	10 Transf. (1500) & All 5 gates & $2.84 / 0.87$ pp (ceiling) & NE \\
   105	11 Transf. (300) & Pure reversal (pp) & $15.67 / 15.70$ & Supp. \\
   106	11 Transf. (300) & Online MDL RMSE cut & $18.84\%$ [$5.88, 34.16$] & Supp. \\
   107	11 Transf. (300) & MDL rev. / Remed. & $-0.0006$ bits / lo $12.13$ & NE \\
   108	31 IRT (D1/D2) & Cross-mix CE (nats) & $0.467 / 0.300$ & Supp. \\
   109	31 IRT (WILD) & G7 family (65 LLMs) & $2/26$ Holm ($\ge 9$) & NE \\
   110	\bottomrule
   111	\end{tabular}
   112	\end{table}
   113	
   114	\paragraph{Starting-loss probes and verifiable rewards.}
   115	Forecasting held-out post-training loss with a constrained monotone ridge law (which repairs Study~03's unconstrained extrapolation blow-up by $100.00\%$ in Study~04) reveals a clean diagnostic contrast: a held-out starting-loss probe $D_{m_0}$ adds $<4\%$ under a shared warmup ($3.48\%$ in Study~04; $1.94\%$ in Study~06, both \textsc{NE}), but cuts joint held-out RMSE by $47.20\%$ (Study~05), $36.22\%$ on loss and $56.93\%$ on prequential online MDL (Study~07), and $39.87\%$ after 0/1 verifiable-reward RL (RLVR / leave-one-out GRPO, $G=16$, Study~08) when checkpoints arrive with heterogeneous histories. Study~08's additive RL utility law fails due to near-ceiling overshoot at width 384 ($-15.78\%$ pooled); Study~09 repairs it via a headroom-bounded law $\widehat{U}=(1-\mathrm{Acc}_0)(1-e^{-r_\theta})$ ($73.72\%$ RMSE reduction, $128 \to 0$ impossible forecasts), while inner probe features ($8.10\%$) and group-size density ($0.96\%$) stay \textsc{NE}.
   116	
   117	\paragraph{Rasch IRT invariance breakdown (Exp~31).}
   118	Fitting marginal maximum-likelihood Rasch (1PL) models on the archived Study~03 (D1) and Study~06 (D2) response matrices ($40$ models/mixture) shows item difficulty fails to transfer across mixtures: cross-mixture cross-entropy increases by $0.467\,[0.432, 0.502]$ nats in D1 (Brier/RPS $0.125$, TVD $0.154$, Spearman $-0.720$ vs $0.919$ ceiling) and $0.300\,[0.265, 0.335]$ nats in D2 (Brier $0.082$, TVD $0.103$, Spearman $-0.343$ vs $0.831$ ceiling). A stratum-specific ability shift removes $95.4\%$ (D1) and $88.0\%$ (D2) of the gap (G4b \textsc{Supp.}), yet residual within-stratum item variance fails G3b ($0.604$ and $0.409$ vs $<0.25$). On 65 real LLMs across 26 WILD benchmark matrices (E3), however, G7 fails ($2/26$ Holm-significant vs 9 required; median $T=0.0215$; limited to one eligible family pair, Qwen vs Yi).
   119	
   120	\subsection{The Capacity--Budget Boundary (Exps 32, 34, 35)}
   121	An exploratory width audit (Exp~32) reveals a critical limitation of pooled gates: at each feedforward study's largest width (256 or 384), the 8-seed accuracy lead falls to $0.24$--$7.51$ pp, below the 10-point pooled bar. Tracing Study~03 from step $10$ to $30{,}000$ (Exp~34, $240/240$ frozen cells reproduced identically on x86) yields \textsc{mixed / boundary}: widths $32$--$128$ pass the per-width 10-point bar only inside finite windows that move earlier with width (peak steps $2{,}000, 1{,}000, 650, 450, 100$), every width falls below 10 pp by step $30{,}000$ (while staying strictly positive: $5.46 / 4.59$ pp pooled), and width 256 never reaches 10 pp (peak mean $8.81$ pp at step 100).
   122	
   123	Experiment~35 extends dense width-by-budget trajectories to carry-marginal-matched MLPs (Study~06, Arm~A, steps $50$--$15{,}000$) and causal autoregressive transformers (Studies~10--11, Arm~B, steps $50$--$3{,}000$), passing all four pre-registered gates (G1--G4 \textsc{Supp.}; Figure~\ref{fig:exp35}). On carry-matched MLPs, peak step moves strictly earlier with width ($3{,}000, 1{,}500, 1{,}000, 500, 100$; Spearman $\rho = -1.000$), and unlike Study~03's width 256, width 384 clears 10 pp at steps $50$--$300$ (peak $25.08\,[21.56, 28.54]$ / $23.45\,[20.91, 25.83]$ pp at step 100) before pooled leads decay from $22.19/17.44$ pp at step $3{,}000$ to $4.47/1.92$ pp at step $15{,}000$ (difference $+16.62\,[+14.20, +18.74]$ pp). Strikingly, on causal autoregressive transformers, peak reversal amplitude does \emph{not} attenuate with width ($45.36, 52.85, 57.62, 57.55, 57.32$ pp across $d_{\text{model}} = 32$--$384$; width 384 peaks at step 100 with $46.44\,[39.73, 54.13]$ / $68.20\,[59.42, 76.43]$ pp), while the peak step shifts earlier ($450, 200, 150, 150, 100$; $\rho = -0.975$). The pooled transformer gate passes at step 300 ($15.24/15.18$ pp, reproducing Study~11) and fails by step $1{,}500$ ($4.06/0.85$ pp, mechanistically unifying Study~10's near-ceiling null), while positive leads persist at step $3{,}000$ ($1.60/0.45$ pp; bits $0.117/0.023$).
   124	
   125	\begin{figure*}[t]
   126	\centering
   127	\includegraphics[width=0.96\textwidth]{../../experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/exp35_width_budget_trajectories.pdf}
   128	\caption{\textbf{Width-shifted finite reversal windows on carry-matched MLPs (Arm~A, Study~06) and causal autoregressive transformers (Arm~B, Studies~10--11).} Mean pure compositional lead $(\mathrm{pure\_low}+\mathrm{pure\_high})/2$ (pp, 8-seed means, held-out \texttt{test} split $n=2{,}880$) versus training updates. Peak step shifts monotonically earlier with width in both architectures ($\rho=-1.000$ and $-0.975$). On causal transformers, peak amplitude stays near $57$ pp up to width $384$, unifying Study~11 ($T_{\text{pre}}=300$, \textsc{Supp.}) and Study~10 ($T_{\text{pre}}=1{,}500$, \textsc{NE}) as two slices of one trajectory.}
   129	\label{fig:exp35}
   130	\end{figure*}
   131	
   132	\section{Complexity, Shared Structure, and Step-Limited Dilution}
   133	\label{sec:track_b}
   134	
   135	Because addition holds intrinsic task complexity fixed, Track~B crosses exact computable complexity $K$ with hand-set target share $\alpha$ across synthetic formal languages, hidden Markov models (HMMs), and real-data vision/text benchmarks (Table~\ref{tab:track_b}).
   136	
   137	\begin{table}[t]
   138	\centering
   139	\scriptsize
   140	\caption{\textbf{Track B key outcomes across complexity, shared structure, and step-limited dilution.} All 95\% CIs from $20{,}000$-draw cluster bootstrap.}
   141	\label{tab:track_b}
   142	\begin{tabular}{@{}p{0.16\columnwidth}p{0.32\columnwidth}p{0.26\columnwidth}p{0.10\columnwidth}@{}}
   143	\toprule
   144	Study & Quantity & Estimate [95\% CI] & Verdict \\
   145	\midrule
   146	13-GPU (360) & $M_K$ ($n{=}128$ vs $8$) & $7.57$ [$7.16, 8.39$] & G1 Supp. \\
   147	13-GPU (360) & $M_K(L)/M_K(S)$ & $0.386$ [$0.33, 0.493$] & G6 Supp. \\
   148	13-GPU Tobit & Elasticity $E = e_\alpha / e_K$ & $1.09$ [$1.06, 1.12$] & Expl. \\
   149	22b CIFAR-100 & Shuffled transfer & $-0.002$ [$-0.015, 0.010$] & P1 Supp. \\
   150	22b CIFAR-100 & Real vs gzip $\Delta R^2$ & $+0.214$ [$0.141, 0.294$] & P3 Supp. \\
   151	22b CIFAR-100 & Margin $\rho$ ($\ge 0.6$) & $0.488$ [$0.377, 0.595$] & P2 NS \\
   152	24 Sim. (918) & $e_\alpha$ copy20 vs disjoint & $0.188$ vs $0.522$ & G1 NE \\
   153	24 Sim. (918) & $E$ across similarities & $0.872$--$1.10$ & G2 NE \\
   154	25 Diag. (2880) & $e_\alpha(\text{masked})$ & $0.438$ [$0.391, 0.458$] & G2 Supp. \\
   155	26 Batch (552) & $e_B(\alpha{=}1)$ & $0.619$ [$0.576, 0.673$] & G1 Supp. \\
   156	26 Batch (552) & $e_\alpha(B{=}16){-}e_\alpha(128)$ & $0.310$ [$0.189, 0.445$] & G2 Supp. \\
   157	26 Batch (552) & Step-law held-out RMSE & $29.9\%$ [$4.9\%, 43.9\%$] & G3 Supp. \\
   158	29 Cosine (360) & Cosine held-out RMSE & $42.8\%$ [$38.9\%, 49.8\%$] & G5 Supp. \\
   159	29 Cosine (360) & $e_\alpha(\text{cos}){-}e_\alpha(\text{const})$ & $+0.106$ ($128$), $-0.234$ ($16$) & G3/4 Miss \\
   160	\bottomrule
   161	\end{tabular}
   162	\end{table}
   163	
   164	\paragraph{Complexity is real, and shared structure governs transfer.}
   165	On GINC-style HMMs with exact Bayes entropy floors across 3M, 25M, and 85M transformers (Exp~13-GPU, 360 runs), raising complexity from $8$ to $128$ states multiplies tokens-to-threshold $T^\star$ by $7.57\times$ (G1 \textsc{Supp.}), while larger models pay less for complexity ($M_K(L)/M_K(S) = 0.386$, G6 \textsc{Supp.}). Censoring-aware Tobit regression yields $E = e_\alpha / e_K = 1.09\,[1.06, 1.12]$: neither dial trivially dominates. On real data (Exp~22b, Vision Transformers trained from scratch on CIFAR-100 across 10 splits, 80 runs), breaking shared hierarchy via shuffled superclasses collapses zero-shot transfer to $-0.002$ (P1 \textsc{Supp.}), whereas real hierarchy transfers $0.491\,[0.472, 0.509]$ and beats gzip complexity by $\Delta R^2 = +0.214$ (P3 \textsc{Supp.}; margin rank correlation $\rho = 0.488$ misses the $0.6$ P2 bar). In Exp~24 (918 runs), non-target similarity exhibits a cliff: only $80\%$-shared near-copies cut $e_\alpha$ ($0.188$ vs $0.514$--$0.564$), and they cut $e_K$ equally ($0.203$ vs $0.465$--$0.598$), keeping $E \approx 1$ everywhere.
   166	
   167	\paragraph{The step-plus-token dilution law (Exps 25, 26, 27, 29).}
   168	A puzzle emerged from Exp~24: why do completely disjoint distractors yield $e_\alpha \approx 0.52$ instead of $1.0$? Exp~25 (2,880 runs) resolves it: even zero-gradient masked distractors give $e_\alpha(\text{masked}) = 0.438\,[0.391, 0.458]$, with a hinge above vs below $\alpha = 0.2$ ($0.101$ vs $0.540$). Extending large-batch critical-batch-size theory \citep{mccandlish2018empirical} to mixture dilution predicts a two-term bill:
   169	\begin{equation}
   170	\label{eq:step_law}
   171	T^\star(B, \alpha) \approx S_0 L B + \frac{T_1}{\alpha}.
   172	\end{equation}
   173	At $\alpha = 1$, $90.5\%$--$93.2\%$ of the token bill is the fixed optimizer step floor $S_0 L B$ (Exp~27), so diluting $\alpha$ is cheap until $T_1/\alpha$ overtakes $S_0 L B$. Exp~26 (552 verified runs across $B \in \{16, 64, 128\}$) confirms all 5 pre-registered gates: $e_B(\alpha=1) = 0.619$, reducing $B$ from $128$ to $16$ raises $e_\alpha$ by $+0.310$ (`hmm`) and $+0.233$ (`masked`), and Eq.~\eqref{eq:step_law} cuts out-of-sample held-out batch-size log-RMSE by $29.9\%\,[4.9\%, 43.9\%]$ over a pure token law. Under cosine learning-rate decay (Exp~29, 360 shards), G1, G2, and G5 ($42.8\%$ held-out $B=16$ RMSE cut) remain \textsc{Supp.}, while schedule-equivalence gates G3 ($+0.106$) and G4 ($-0.234$) miss their predictions—demonstrating that LR schedule shifts the step-vs-token balance.
   174	
   175	\section{Real Language Model Tests (\texttt{Qwen2.5-0.5B})}
   176	\label{sec:track_d}
   177	
   178	To test whether these mechanisms transfer to pretrained language models, we pre-registered three shared-registry plans on \texttt{Qwen2.5-0.5B} ($40\text{M}$ tokens, constant lr $5\times 10^{-6}$, 3 seeds, full fine-tuning, 49 shared runs): \texttt{g1} (hard-to-easy: olympiad vs grade-school math on GSM8K and MATH-500 L4--5), \texttt{g2} (cross-domain: hard math vs Gutenberg poetry transfer ratio $R_H$), and \texttt{g3} (real-LLM elasticity $E = e_\alpha / e_K$ across 3 math levels $\times$ 4 shares). At the 10M-token 3-seed re-grade, GSM8K $\text{E}-\text{H}$ is $-0.94\,[-2.98, +1.09]$ pp at $5\times 10^{-6}$ vs $+1.87\,[+0.03, +3.69]$ pp at $2\times 10^{-5}$ (LR-dependent interaction $+2.81\,[+0.66, +5.03]$ pp). At the 40M-token seed-0 preview (Exp~28, 6/49 runs, no gates), GSM8K $\text{E}-\text{H} = -1.29\,[-4.25, +1.59]$ pp, MATH-500 L4--5 $\text{H}-\text{E} = +2.29\,[-2.29, +6.87]$ pp, hard math minus web text $= +20.47\,[+17.51, +23.50]$ pp, and fresh hard data minus a $15\times$-repeated 2.5M-token slice (\texttt{Hrep}) $= +10.61\,[+7.66, +13.50]$ pp (confounded with lower document diversity). Because the remaining 43/49 main-tier runs (\texttt{g1} seeds 1--2, \texttt{g2}, \texttt{g3}) are queued and not yet complete, all frozen real-LLM main-tier gates (A1--A3b, B1--B2, C1--C2) remain \textsc{not\_established}.
   179	
   180	\section{Discussion, Limitations, and Impact Statement}
   181	\label{sec:discussion}
   182	
   183	Our results reject both extreme views of benchmark difficulty. Difficulty is neither a purely intrinsic, learner-invariant scalar (refuted by answer- and carry-matched reversals, Rasch IRT non-invariance, and real-data shared-structure transfer) nor a trivial exposure artifact that dominates everywhere (refuted by finite-window width attenuation in Exps~32/34/35, strong complexity multipliers in Exp~13-GPU, $E \approx 1$ across similarities in Exp~24, and the optimizer step floor in Exps~25--29). Practical benchmark evaluation should therefore report learner capacity, training mixture provenance, and optimization regime alongside accuracy, and use starting-state probes when comparing heterogeneous checkpoints.
   184	
   185	\paragraph{Limitations.}
   186	(1) Track~A reversals are finite-capacity, finite-budget effects on exact three-digit addition; we do not claim they persist at arbitrary capacity. (2) Track~B step-floor laws are verified on synthetic HMMs with 3M--85M transformers; real-LLM generalization depends on completing \texttt{g3} and scaling to larger models (1.5B+). (3) On 65 WILD LLMs (Exp~31 E3), G7 failed due to low power (only two eligible families). (4) Pretrained \texttt{Qwen2.5-0.5B} begins at $28.7\%$ GSM8K, so \texttt{g1} measures movement from a strong math prior rather than from-scratch acquisition.
   187	
   188	\paragraph{Impact Statement.}
   189	This paper studies how training history, shared structure, and optimization budget confound benchmark difficulty measurements. Better attribution of model failures can reduce misleading capability claims and wasted post-training compute; we identify no direct negative societal impacts beyond standard machine learning evaluation practices.
   190	
   191	\bibliography{references}
   192	\bibliographystyle{icml2027}
   193	
   194	\newpage
   195	\appendix
   196	\onecolumn
   197	
   198	\section{Complete Pre-Registered Gate Ledger and Reproducibility}
   199	\label{app:ledger}
   200	All experiments follow pre-registered protocols with frozen train/validation/test splits, SHA-256 artifact manifests, independent plain-Python verifiers, and equal-prominence reporting of \textsc{not\_established} and \textsc{not\_supported} outcomes. Exact rational arithmetic tests (\texttt{test\_g6a\_lean\_identity.py}) accompany the Lean~4 formalization of Proposition~\ref{prop:nonident} (\texttt{DifficultyInvariance.lean}, zero \texttt{sorry}, standard axioms \texttt{propext}, \texttt{Classical.choice}, \texttt{Quot.sound}).
   201	
   202	\end{document}
     1	#!/usr/bin/env python3
     2	"""Programmatic verification for paper_latex_and_notes/icml2027/00_main.tex & 00_main_icml2027.pdf.
     3	Checks:
     4	  1. Key reported numbers in 00_main.tex match committed JSON/CSV receipts.
     5	  2. Double-blind anonymity: zero self-identifying strings in PDF text outside References.
     6	  3. Strict ICML 8-page main body (Impact Statement ends on or before page 8; References start on <= page 9).
     7	"""
     8	import json
     9	import pathlib
    10	import re
    11	import subprocess
    12	import sys
    13	
    14	HERE = pathlib.Path(__file__).resolve().parent
    15	ROOT = HERE.parents[1]
    16	TEX = (HERE / "00_main.tex").read_text()
    17	PDF = HERE / "00_main_icml2027.pdf"
    18	
    19	fails = []
    20	checked = 0
    21	
    22	def must_contain(label: str, needle: str):
    23	    global checked
    24	    checked += 1
    25	    if needle not in TEX:
    26	        fails.append(f"MISSING {label}: expected substring {needle!r} in 00_main.tex")
    27	
    28	# 1. Verify against committed JSON receipts
    29	rc32 = json.load(open(ROOT / "experiments/32_main_hypothesis_pooled_verdict_start_13Dec2026/results/recompute32.json"))
    30	must_contain("Study 03 e_low", f"{rc32['studies']['03']['stats']['e_low']['estimate']*100:.2f}")
    31	must_contain("Study 03 e_high", f"{rc32['studies']['03']['stats']['e_high']['estimate']*100:.2f}")
    32	must_contain("Study 06 pure_low", f"{rc32['studies']['06']['stats']['pure_single_vs_double_low']['estimate']*100:.2f}")
    33	must_contain("Study 06 pure_high", f"{rc32['studies']['06']['stats']['pure_double_vs_single_high']['estimate']*100:.2f}")
    34	
    35	s05 = json.load(open(ROOT / "experiments/archive/05_pretraining_history_and_retention/expt_v1/results/prediction_summary.json"))
    36	s09 = json.load(open(ROOT / "experiments/archive/09_headroom_bounded_rlvr_utility_law/expt_v1/results/gates.json"))
    37	must_contain("Study 05 probe RMSE cut", "47.20\\%")
    38	must_contain("Study 09 headroom repair", f"{s09['gates']['gate1_structural_repair']['relative_rmse_reduction']['estimate']*100:.2f}\\%")
    39	
    40	s11 = json.load(open(ROOT / "experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/results/intervention_summary.json"))
    41	must_contain("Study 11 pure_low", f"{s11['statistics']['pure_low']['estimate']*100:.2f}")
    42	must_contain("Study 11 pure_high", f"{s11['statistics']['pure_high']['estimate']*100:.2f}")
    43	
    44	e35_path = ROOT / "experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/summary35.json"
    45	if e35_path.exists():
    46	    s35 = json.load(open(e35_path))
    47	    must_contain("Exp 35 Arm B step 300 pure_low", f"{s35['arms']['B']['pooled_by_step']['300']['pure_low'][0]:.2f}")
    48	    must_contain("Exp 35 Arm A step 3000 pure_low", f"{s35['arms']['A']['pooled_by_step']['3000']['pure_low'][0]:.2f}")
    49	
    50	# 2. Check PDF anonymity & 8-page main body
    51	if PDF.exists():
    52	    txt = subprocess.check_output(["pdftotext", str(PDF), "-"], text=True)
    53	    # Split before References to avoid flagging legitimate published citations (e.g. Schaeffer et al. 2023)
    54	    pre_refs = txt.split("References\n")[0] if "References\n" in txt else txt
    55	    for bad in ["Brando", "Miranda", "Stanford", "STAIR", "brando90", "skampere", "Sherlock", "mercury2"]:
    56	        checked += 1
    57	        if re.search(rf"\b{re.escape(bad)}\b", pre_refs, re.IGNORECASE):
    58	            fails.append(f"ANONYMITY_LEAK before References: {bad!r}")
    59	    # Check page count before References using form-feed \x0c
    60	    pages = txt.split("\x0c")
    61	    ref_page = None
    62	    for i, pg in enumerate(pages, start=1):
    63	        if "References\n" in pg:
    64	            ref_page = i
    65	            break
    66	    checked += 1
    67	    if ref_page is None:
    68	        fails.append("Could not locate References page in PDF")
    69	    elif ref_page > 9:
    70	        fails.append(f"MAIN_BODY_TOO_LONG: References start on page {ref_page} (must be <= 9; main body <= 8 pages)")
    71	    print(f"PDF pages={len(pages)-1}, References start on page={ref_page}, anonymity_checks=OK" if not any("ANONYMITY" in f for f in fails) else "ANONYMITY FAIL")
    72	else:
    73	    fails.append(f"PDF not found: {PDF}")
    74	
    75	if fails:
    76	    print("\n".join(fails))
    77	    print(f"VERIFY_NUMBERS FAIL ({checked} checks, {len(fails)} failures)")
    78	    sys.exit(1)
    79	
    80	print(f"VERIFY_NUMBERS PASS ({checked}/{checked} checks OK, ZERO_ANONYMITY_HITS)")
     1	%% title: Carry-Matched MLP and Causal Transformer Width-Budget Trajectories (Exp 35) (12-25-2026)
     2	%% result-date: 12-25-2026
     3	%% result-time: 15:05
     4	%% experiment: 35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026
     5	%% headline: All 4 pre-registered gates SUPPORTED: transformer peak reversal stays near 57 pp up to width 384 while peak step shifts earlier (rho=-0.975), unifying Studies 10 and 11; carry-matched MLPs shift strictly (rho=-1.000) with width 384 clearing 10 pp at step 100.
     6	
     7	\subsection*{Bottom line}
     8	Experiment~35 (frozen at \texttt{2a293902} before training; 160 trajectories across 8 paired seeds $\times$ 5 widths $\times$ 2 mixtures on 4 RTX~A4000 GPUs, \texttt{VERIFY35 PASS}, 125/125 cells to $10^{-9}$) supports all four pre-registered gates (G1--G4). On causal autoregressive transformers (Arm~B, Studies~10--11 setup), peak pure compositional alignment does not shrink with width ($45.36, 52.85, 57.62, 57.55, 57.32$ pp across $d_{\text{model}}=32$--$384$; width~384 peaks at step~100 with $46.44\,[39.73, 54.13]$ / $68.20\,[59.42, 76.43]$ pp, G2 \texttt{SUPPORTED}), while peak step shifts monotonically earlier ($450, 200, 150, 150, 100$; Spearman $\rho=-0.975$). The pooled gate passes at step~300 ($15.24/15.18$ pp, matching Study~11) and fails by step~1{,}500 ($4.06/0.85$ pp, explaining Study~10's near-ceiling null; G1 \texttt{SUPPORTED}). On carry-marginal-matched MLPs (Arm~A, Study~06 setup), peak step shifts strictly monotonically ($3{,}000, 1{,}500, 1{,}000, 500, 100$; $\rho=-1.000$), width~384 clears 10~pp at steps 50--300 ($25.08/23.45$ pp at step~100), and pooled alignment drops $+16.62\,[+14.20, +18.74]$ pp from step~3{,}000 ($22.19/17.44$ pp) to step~15{,}000 ($4.47/1.92$ pp; G3 \texttt{SUPPORTED}). Both arms retain strictly positive accuracy and bits leads at their final steps (G4 \texttt{SUPPORTED}).
     9	
    10	\subsection*{Caveats}
    11	\begin{itemize}
    12	  \item CUDA \texttt{torch 2.5.1+cu124} execution differs by $0.2$--$0.5$ pp from original Study~06/11 CPU/host runs; all gate verdicts match.
    13	  \item Scope remains controlled 3-digit addition; real-LLM main-tier runs (\texttt{g1}/\texttt{g2}/\texttt{g3}, Exp~30) are queued on Sherlock (\texttt{57067274}, \texttt{57067278}).
    14	\end{itemize}

exec
/bin/zsh -lc 'nl -ba experiments/31_*/HOW_TO_READ_RESULTS.md; nl -ba experiments/31_*/tests/test_g6a_lean_identity.py; nl -ba experiments/32_*/HOW_TO_READ_RESULTS.md; nl -ba experiments/32_*/verify32_per_width.py; nl -ba experiments/34_*/HOW_TO_READ_RESULTS.md; nl -ba experiments/34_*/check_seed_diff34.py; nl -ba experiments/30_*/CKPT_exp30.md' in /Users/brandomiranda/the-difficulty-confound
 succeeded in 33ms:
     1	#!/usr/bin/env python3
     2	"""Analyze Experiment 35 raw cell CSVs, evaluate pre-registered gates G1-G4,
     3	write summary35.json + results_by_arm_width_step.csv + publication figure."""
     4	from __future__ import annotations
     5	
     6	import csv
     7	import json
     8	import math
     9	from pathlib import Path
    10	
    11	import matplotlib
    12	matplotlib.use("Agg")
    13	import matplotlib.pyplot as plt
    14	import numpy as np
    15	
    16	HERE = Path(__file__).resolve().parent
    17	RAW_DIR = HERE / "raw"
    18	WIDTHS = [32, 64, 96, 128, 384]
    19	ARM_CFG = {
    20	    "A": {
    21	        "seeds": [6101, 6202, 6303, 6404, 6505, 6606, 6707, 6808],
    22	        "steps": [50, 100, 200, 300, 500, 750, 1000, 1500, 2000, 3000, 5000, 10000, 15000],
    23	        "ref_step": 3000,
    24	        "ref_frozen_pp": [22.35, 17.74],
    25	    },
    26	    "B": {
    27	        "seeds": [11101, 11202, 11303, 11404, 11505, 11606, 11707, 11808],
    28	        "steps": [50, 100, 150, 200, 300, 450, 600, 900, 1200, 1500, 2000, 3000],
    29	        "ref_step": 300,
    30	        "ref_frozen_pp": [15.67, 15.70],
    31	    },
    32	}
    33	B_DRAWS = 20000
    34	RNG_SEED = 20261225
    35	
    36	
    37	def spearman_rank(x, y):
    38	    def ranks(a):
    39	        order = np.argsort(a)
    40	        r = np.empty(len(a), dtype=float)
    41	        i = 0
    42	        while i < len(a):
    43	            j = i
    44	            while j + 1 < len(a) and a[order[j + 1]] == a[order[i]]:
    45	                j += 1
    46	            avg = 0.5 * (i + j) + 1.0
    47	            for k in range(i, j + 1):
    48	                r[order[k]] = avg
    49	            i = j + 1
    50	        return r
    51	    rx, ry = ranks(np.asarray(x, float)), ranks(np.asarray(y, float))
    52	    rx -= rx.mean()
    53	    ry -= ry.mean()
    54	    denom = math.sqrt(float((rx * rx).sum() * (ry * ry).sum()))
    55	    return float((rx * ry).sum() / denom) if denom > 0 else 0.0
    56	
    57	
    58	def load_raw(arm: str):
    59	    data = {}
    60	    for seed in ARM_CFG[arm]["seeds"]:
    61	        fp = RAW_DIR / f"arm{arm}_seed{seed}.csv"
    62	        with fp.open() as f:
    63	            for r in csv.DictReader(f):
    64	                key = (int(r["seed"]), int(r["width"]), round(float(r["mixture"]), 1), int(r["step"]), int(r["cell_id"]))
    65	                data[key] = (int(r["correct"]), int(r["n"]), float(r["mean_bits"]))
    66	    return data
    67	
    68	
    69	def cell_metrics(data, seed, width, q, step):
    70	    c1 = data[(seed, width, q, step, 1)]
    71	    c2 = data[(seed, width, q, step, 2)]
    72	    c3 = data[(seed, width, q, step, 3)]
    73	    iso_acc = 100.0 * (c1[0] + c2[0]) / (c1[1] + c2[1])
    74	    two_acc = 100.0 * c3[0] / c3[1]
    75	    iso_bits = 0.5 * (c1[2] + c2[2])
    76	    two_bits = c3[2]
    77	    return iso_acc, two_acc, iso_bits, two_bits
    78	
    79	
    80	def boot_ci(vals, idx):
    81	    arr = np.asarray(vals, float)
    82	    bs = arr[idx].mean(axis=1)
    83	    return float(arr.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
    84	
    85	
    86	def main():
    87	    rng = np.random.default_rng(RNG_SEED)
    88	    idx = rng.integers(0, 8, size=(B_DRAWS, 8))
    89	
    90	    out_rows = []
    91	    summary = {"bootstrap_draws": B_DRAWS, "rng_seed": RNG_SEED, "arms": {}, "gates": {}}
    92	
    93	    for arm in ("A", "B"):
    94	        cfg = ARM_CFG[arm]
    95	        data = load_raw(arm)
    96	        seeds = cfg["seeds"]
    97	        steps = cfg["steps"]
    98	
    99	        per_width = {}
   100	        pooled_by_step = {}
   101	
   102	        # Precompute seed x width x step arrays
   103	        pl = np.zeros((len(seeds), len(WIDTHS), len(steps)))
   104	        ph = np.zeros((len(seeds), len(WIDTHS), len(steps)))
   105	        bl = np.zeros((len(seeds), len(WIDTHS), len(steps)))
   106	        bh = np.zeros((len(seeds), len(WIDTHS), len(steps)))
   107	        acc_lo_iso = np.zeros_like(pl)
   108	        acc_lo_two = np.zeros_like(pl)
   109	        acc_hi_iso = np.zeros_like(pl)
   110	        acc_hi_two = np.zeros_like(pl)
   111	
   112	        for si, s in enumerate(seeds):
   113	            for wi, w in enumerate(WIDTHS):
   114	                for ti, t in enumerate(steps):
   115	                    li, lt, bli, blt = cell_metrics(data, s, w, 0.1, t)
   116	                    hi, ht, bhi, bht = cell_metrics(data, s, w, 0.9, t)
   117	                    pl[si, wi, ti] = li - lt
   118	                    ph[si, wi, ti] = ht - hi
   119	                    bl[si, wi, ti] = blt - bli
   120	                    bh[si, wi, ti] = bhi - bht
   121	                    acc_lo_iso[si, wi, ti] = li
   122	                    acc_lo_two[si, wi, ti] = lt
   123	                    acc_hi_iso[si, wi, ti] = hi
   124	                    acc_hi_two[si, wi, ti] = ht
   125	
   126	        peak_steps = []
   127	        passing_windows = {}
   128	        peak_info = {}
   129	        for wi, w in enumerate(WIDTHS):
   130	            w_pass_steps = []
   131	            aligns = []
   132	            for ti, t in enumerate(steps):
   133	                pl_m, pl_lo, pl_hi = boot_ci(pl[:, wi, ti], idx)
   134	                ph_m, ph_lo, ph_hi = boot_ci(ph[:, wi, ti], idx)
   135	                bl_m, bl_lo, bl_hi = boot_ci(bl[:, wi, ti], idx)
   136	                bh_m, bh_lo, bh_hi = boot_ci(bh[:, wi, ti], idx)
   137	                gpass = bool(pl_m >= 10.0 and ph_m >= 10.0 and pl_lo > 0.0 and ph_lo > 0.0)
   138	                if gpass:
   139	                    w_pass_steps.append(t)
   140	                al = 0.5 * (pl_m + ph_m)
   141	                aligns.append(al)
   142	                out_rows.append(
   143	                    dict(
   144	                        arm=arm, width=w, step=t,
   145	                        pure_low=pl_m, pure_low_lo=pl_lo, pure_low_hi=pl_hi,
   146	                        pure_high=ph_m, pure_high_lo=ph_lo, pure_high_hi=ph_hi,
   147	                        gate_pass=gpass,
   148	                        bits_low=bl_m, bits_low_lo=bl_lo, bits_low_hi=bl_hi,
   149	                        bits_high=bh_m, bits_high_lo=bh_lo, bits_high_hi=bh_hi,
   150	                        acc_lo_iso=float(acc_lo_iso[:, wi, ti].mean()),
   151	                        acc_lo_two=float(acc_lo_two[:, wi, ti].mean()),
   152	                        acc_hi_two=float(acc_hi_two[:, wi, ti].mean()),
   153	                        acc_hi_iso=float(acc_hi_iso[:, wi, ti].mean()),
   154	                        align=al,
   155	                    )
   156	                )
   157	            best_ti = int(np.argmax(aligns))
   158	            peak_steps.append(steps[best_ti])
   159	            passing_windows[str(w)] = w_pass_steps
   160	            pl_m, pl_lo, pl_hi = boot_ci(pl[:, wi, best_ti], idx)
   161	            ph_m, ph_lo, ph_hi = boot_ci(ph[:, wi, best_ti], idx)
   162	            peak_info[str(w)] = {
   163	                "peak_step": steps[best_ti],
   164	                "align_pp": float(aligns[best_ti]),
   165	                "pure_low": [pl_m, pl_lo, pl_hi],
   166	                "pure_high": [ph_m, ph_lo, ph_hi],
   167	                "ever_passes_10pp": len(w_pass_steps) > 0,
   168	                "passing_steps": w_pass_steps,
   169	            }
   170	
   171	        for ti, t in enumerate(steps):
   172	            pl_s = pl[:, :, ti].mean(axis=1)
   173	            ph_s = ph[:, :, ti].mean(axis=1)
   174	            bl_s = bl[:, :, ti].mean(axis=1)
   175	            bh_s = bh[:, :, ti].mean(axis=1)
   176	            pl_m, pl_lo, pl_hi = boot_ci(pl_s, idx)
   177	            ph_m, ph_lo, ph_hi = boot_ci(ph_s, idx)
   178	            bl_m, bl_lo, bl_hi = boot_ci(bl_s, idx)
   179	            bh_m, bh_lo, bh_hi = boot_ci(bh_s, idx)
   180	            pos_all = bool(all(pl[:, wi, ti].mean() > 0 and ph[:, wi, ti].mean() > 0 for wi in range(len(WIDTHS))))
   181	            pooled_pass = bool(pl_m >= 10.0 and ph_m >= 10.0 and pl_lo > 0.0 and ph_lo > 0.0 and pos_all)
   182	            pooled_by_step[str(t)] = {
   183	                "pure_low": [pl_m, pl_lo, pl_hi],
   184	                "pure_high": [ph_m, ph_lo, ph_hi],
   185	                "bits_low": [bl_m, bl_lo, bl_hi],
   186	                "bits_high": [bh_m, bh_lo, bh_hi],
   187	                "positive_all_widths": pos_all,
   188	                "pooled_gate_pass": pooled_pass,
   189	                "align_pp": 0.5 * (pl_m + ph_m),
   190	            }
   191	
   192	        rho_peak = spearman_rank(WIDTHS, peak_steps)
   193	        summary["arms"][arm] = {
   194	            "peak_steps_by_width": dict(zip([str(w) for w in WIDTHS], peak_steps)),
   195	            "spearman_width_vs_peak_step": rho_peak,
   196	            "peak_info": peak_info,
   197	            "pooled_by_step": pooled_by_step,
   198	            "ref_check": {
   199	                "ref_step": cfg["ref_step"],
   200	                "frozen_pp": cfg["ref_frozen_pp"],
   201	                "exp35_pp": [
   202	                    pooled_by_step[str(cfg["ref_step"])]["pure_low"][0],
   203	                    pooled_by_step[str(cfg["ref_step"])]["pure_high"][0],
   204	                ],
   205	            },
   206	        }
   207	        if arm == "A":
   208	            ti3k = steps.index(3000)
   209	            ti15k = steps.index(15000)
   210	            al3k = 0.5 * (pl[:, :, ti3k].mean(axis=1) + ph[:, :, ti3k].mean(axis=1))
   211	            al15k = 0.5 * (pl[:, :, ti15k].mean(axis=1) + ph[:, :, ti15k].mean(axis=1))
   212	            diff_m, diff_lo, diff_hi = boot_ci(al3k - al15k, idx)
   213	            summary["arms"]["A"]["align_3000_minus_15000"] = [diff_m, diff_lo, diff_hi]
   214	
   215	    # Evaluate G1-G4 per frozen PROTOCOL.md
   216	    armB = summary["arms"]["B"]
   217	    g1_pass = (
   218	        armB["pooled_by_step"]["300"]["pooled_gate_pass"]
   219	        and (not armB["pooled_by_step"]["1500"]["pooled_gate_pass"])
   220	        and armB["spearman_width_vs_peak_step"] <= -0.80
   221	    )
   222	    g2_pass = bool(armB["peak_info"]["384"]["ever_passes_10pp"])
   223	
   224	    armA = summary["arms"]["A"]
   225	    g3_pass = (
   226	        all(armA["peak_info"][str(w)]["ever_passes_10pp"] for w in [32, 64, 96, 128])
   227	        and armA["spearman_width_vs_peak_step"] <= -0.80
   228	        and armA["align_3000_minus_15000"][1] > 0.0
   229	    )
   230	
   231	    g4_A_acc = armA["pooled_by_step"]["15000"]["pure_low"][1] > 0 and armA["pooled_by_step"]["15000"]["pure_high"][1] > 0
   232	    g4_A_bits = armA["pooled_by_step"]["15000"]["bits_low"][1] > 0 and armA["pooled_by_step"]["15000"]["bits_high"][1] > 0
   233	    g4_B_acc = armB["pooled_by_step"]["3000"]["pure_low"][1] > 0 and armB["pooled_by_step"]["3000"]["pure_high"][1] > 0
   234	    g4_B_bits = armB["pooled_by_step"]["3000"]["bits_low"][1] > 0 and armB["pooled_by_step"]["3000"]["bits_high"][1] > 0
   235	
   236	    summary["gates"] = {
   237	        "G1_transformer_finite_window_unifies_10_11": "SUPPORTED" if g1_pass else "NOT_ESTABLISHED",
   238	        "G2_transformer_w384_passes_10pp": "SUPPORTED" if g2_pass else "NOT_ESTABLISHED",
   239	        "G3_mlp_carry_matched_finite_window": "SUPPORTED" if g3_pass else "NOT_ESTABLISHED",
   240	        "G4_ArmA_final_15000_acc_positive": "SUPPORTED" if g4_A_acc else "NOT_ESTABLISHED",
   241	        "G4_ArmA_final_15000_bits_positive": "SUPPORTED" if g4_A_bits else "NOT_ESTABLISHED",
   242	        "G4_ArmB_final_3000_acc_positive": "SUPPORTED" if g4_B_acc else "NOT_ESTABLISHED",
   243	        "G4_ArmB_final_3000_bits_positive": "SUPPORTED" if g4_B_bits else "NOT_ESTABLISHED",
   244	    }
   245	
   246	    with (HERE / "results_by_arm_width_step.csv").open("w", newline="") as f:
   247	        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
   248	        w.writeheader()
   249	        w.writerows(out_rows)
   250	    (HERE / "summary35.json").write_text(json.dumps(summary, indent=2) + "\n")
   251	
   252	    # Publication-grade 2-panel figure with ax.grid(True)
   253	    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.4), sharey=True)
   254	    colors = {32: "#1b9e77", 64: "#d95f02", 96: "#7570b3", 128: "#e7298a", 384: "#1f78b4"}
   255	    titles = {
   256	        "A": "Arm A: Carry-Matched MLPs (Study 06)\nMean Pure Lead (pure_low + pure_high)/2",
   257	        "B": "Arm B: Causal Transformers (Studies 10–11)\nMean Pure Lead (pure_low + pure_high)/2",
   258	    }
   259	    for ax, arm in zip(axes, ("A", "B")):
   260	        for w in WIDTHS:
   261	            sub = [r for r in out_rows if r["arm"] == arm and r["width"] == w]
   262	            xs = [r["step"] for r in sub]
   263	            ys = [r["align"] for r in sub]
   264	            ax.plot(xs, ys, marker="o", ms=3.5, lw=1.8, color=colors[w], label=f"width {w}")
   265	        ax.axhline(10.0, color="black", ls="--", lw=1.0, alpha=0.75, label="10 pp gate bar" if arm == "A" else None)
   266	        if arm == "A":
   267	            ax.axvline(3000, color="gray", ls=":", lw=1.0, alpha=0.8)
   268	            ax.text(3200, 62, "Study 06\n(3,000)", fontsize=8, color="gray")
   269	        else:
   270	            ax.axvline(300, color="gray", ls=":", lw=1.0, alpha=0.8)
   271	            ax.text(320, 62, "Study 11\n(300)", fontsize=8, color="gray")
   272	            ax.axvline(1500, color="firebrick", ls=":", lw=1.0, alpha=0.8)
   273	            ax.text(1580, 52, "Study 10\n(1,500)", fontsize=8, color="firebrick")
   274	        ax.set_xscale("log")
   275	        ax.set_xlabel("Training updates (log scale; held-out test split, n=2,880)")
   276	        ax.set_title(titles[arm], fontsize=10)
   277	        ax.grid(True, which="major", alpha=0.45)
   278	        ax.grid(True, which="minor", alpha=0.18)
   279	    axes[0].set_ylabel("Mean pure compositional lead (pp; favored − unfavored)")
   280	    axes[0].legend(loc="upper right", fontsize=8, frameon=True)
   281	    fig.tight_layout()
   282	    fig.savefig(HERE / "exp35_width_budget_trajectories.png", dpi=200)
   283	    fig.savefig(HERE / "exp35_width_budget_trajectories.pdf")
   284	    plt.close(fig)
   285	
   286	    print(json.dumps(summary["gates"], indent=2))
   287	    for arm in ("A", "B"):
   288	        print(f"Arm {arm} peak steps:", summary["arms"][arm]["peak_steps_by_width"],
   289	              "rho:", round(summary["arms"][arm]["spearman_width_vs_peak_step"], 3))
   290	        print(f"Arm {arm} ref_check:", summary["arms"][arm]["ref_check"])
   291	
   292	
   293	if __name__ == "__main__":
   294	    main()
     1	#!/usr/bin/env python3
     2	"""Independent plain-Python verifier for Experiment 35 (no numpy, no shared code with analyze35.py).
     3	Recomputes all seed means, pooled leads, peak steps, and checks summary35.json + results_by_arm_width_step.csv."""
     4	import csv
     5	import json
     6	import pathlib
     7	import sys
     8	
     9	HERE = pathlib.Path(__file__).resolve().parent
    10	RAW = HERE / "raw"
    11	WIDTHS = [32, 64, 96, 128, 384]
    12	SEEDS = {
    13	    "A": [6101, 6202, 6303, 6404, 6505, 6606, 6707, 6808],
    14	    "B": [11101, 11202, 11303, 11404, 11505, 11606, 11707, 11808],
    15	}
    16	STEPS = {
    17	    "A": [50, 100, 200, 300, 500, 750, 1000, 1500, 2000, 3000, 5000, 10000, 15000],
    18	    "B": [50, 100, 150, 200, 300, 450, 600, 900, 1200, 1500, 2000, 3000],
    19	}
    20	
    21	summary = json.load(open(HERE / "summary35.json"))
    22	csv_rows = {(r["arm"], int(r["width"]), int(r["step"])): r for r in csv.DictReader(open(HERE / "results_by_arm_width_step.csv"))}
    23	
    24	fails = []
    25	checked_cells = 0
    26	
    27	for arm in ("A", "B"):
    28	    raw = {}
    29	    for s in SEEDS[arm]:
    30	        with open(RAW / f"arm{arm}_seed{s}.csv") as f:
    31	            for r in csv.DictReader(f):
    32	                k = (int(r["seed"]), int(r["width"]), round(float(r["mixture"]), 1), int(r["step"]), int(r["cell_id"]))
    33	                raw[k] = (int(r["correct"]), int(r["n"]), float(r["mean_bits"]))
    34	
    35	    for w in WIDTHS:
    36	        best_step, best_al = None, -1e9
    37	        for t in STEPS[arm]:
    38	            pl_list, ph_list, bl_list, bh_list = [], [], [], []
    39	            for s in SEEDS[arm]:
    40	                c1_l, c2_l, c3_l = raw[(s, w, 0.1, t, 1)], raw[(s, w, 0.1, t, 2)], raw[(s, w, 0.1, t, 3)]
    41	                c1_h, c2_h, c3_h = raw[(s, w, 0.9, t, 1)], raw[(s, w, 0.9, t, 2)], raw[(s, w, 0.9, t, 3)]
    42	                li = 100.0 * (c1_l[0] + c2_l[0]) / (c1_l[1] + c2_l[1])
    43	                lt = 100.0 * c3_l[0] / c3_l[1]
    44	                hi = 100.0 * (c1_h[0] + c2_h[0]) / (c1_h[1] + c2_h[1])
    45	                ht = 100.0 * c3_h[0] / c3_h[1]
    46	                pl_list.append(li - lt)
    47	                ph_list.append(ht - hi)
    48	                bl_list.append(c3_l[2] - 0.5 * (c1_l[2] + c2_l[2]))
    49	                bh_list.append(0.5 * (c1_h[2] + c2_h[2]) - c3_h[2])
    50	            pl_m = sum(pl_list) / len(pl_list)
    51	            ph_m = sum(ph_list) / len(ph_list)
    52	            bl_m = sum(bl_list) / len(bl_list)
    53	            bh_m = sum(bh_list) / len(bh_list)
    54	            al = 0.5 * (pl_m + ph_m)
    55	            if al > best_al:
    56	                best_al, best_step = al, t
    57	            row = csv_rows[(arm, w, t)]
    58	            for col, val in [("pure_low", pl_m), ("pure_high", ph_m), ("bits_low", bl_m), ("bits_high", bh_m), ("align", al)]:
    59	                if abs(float(row[col]) - val) > 1e-9:
    60	                    fails.append(f"{arm} w={w} t={t} {col}: csv={row[col]} vs recomputed={val}")
    61	            checked_cells += 1
    62	        want_peak = summary["arms"][arm]["peak_steps_by_width"][str(w)]
    63	        if want_peak != best_step:
    64	            fails.append(f"{arm} w={w} peak_step: summary={want_peak} vs recomputed={best_step}")
    65	
    66	if fails:
    67	    print("\n".join(fails[:20]))
    68	    print("VERIFY35 FAIL")
    69	    sys.exit(1)
    70	
    71	print(f"Verified {checked_cells} (arm, width, step) cells to 1e-9 and all peak steps.")
    72	print("VERIFY35 PASS")
"""Unit tests for Experiment 35 dataset invariants and Spearman rank helper."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import analyze35
import run35


def test_dataset_invariants():
    run35.check_invariants()


def test_spearman_rank_monotone():
    assert abs(analyze35.spearman_rank([32, 64, 96, 128, 384], [2000, 1000, 600, 300, 100]) - (-1.0)) < 1e-12
    assert abs(analyze35.spearman_rank([32, 64, 96, 128, 384], [100, 200, 300, 400, 500]) - 1.0) < 1e-12
{
 "CKPT_exp35.md": "3db6f66b966ef0078c254e4d040ef5e5d4070ab03567291ac83e36f371dcf3c7",
 "PROTOCOL.md": "3f6a19b93d0024619997a78dea202b3bec4d0d7ef857f8fd1b0e8f519b8e73f2",
 "README.md": "eae4cf5d83801fe38131e8e2579dad4ed754a261d9e2c770bf4a1c373defccdf",
 "analyze35.py": "9ca10c45025333186a9f207cef8a2bdd8c3c4a3b6d39fb7b40597eabe450d1c5",
 "exp35_width_budget_trajectories.pdf": "97cc5d7dfbc0faf76a9de1526ed08fbdf6970480f07d9d6353ec8158abc7c981",
 "exp35_width_budget_trajectories.png": "f2bf3010932a9f840ead55c0b72347571e0da8f76fc67ba19d72f0bf0a1824fe",
 "raw/armA_seed6101.csv": "b78a61c8c08f1d19338f52d578e6f567d383688bd8c1f2eb6a5f5879df4bbae9",
 "raw/armA_seed6202.csv": "08bf10e00b16a27a3dca02647336ca72429bcb91ba1dcb0e795b337fd249c0b7",
 "raw/armA_seed6303.csv": "04bdf2ee100effcff9d9a9ab1f4e11d11b6ddcba227bc05515d4a53b36fe7026",
 "raw/armA_seed6404.csv": "2612bd3282b73bc91fdf14acb0a84981ed5781b7add99b8e26b87bf054dc3431",
 "raw/armA_seed6505.csv": "1e90f6b07a7e2d263b614509f3c2f043090fb13880cfd216c37c8fa817ab1f12",
 "raw/armA_seed6606.csv": "edcbe0e68f68ade8021005ad7e9c51d7dc6aebcee906834649a396bbff5f5ef7",
 "raw/armA_seed6707.csv": "2d62ec956dcda200516f1139febcb3d63b9e01022ff9529864605647a4de91ae",
 "raw/armA_seed6808.csv": "a899381d6a3dbc19427eb7d943ba77ba2aa6442eff0c9aa4cf23da581ff23c0b",
 "raw/armB_seed11101.csv": "09aa122eeacb97640529eb85dced3985a91ebe0b609d6c93b80017004a6da3be",
 "raw/armB_seed11202.csv": "2aad2312e32b6410796bc0e6c9d06c9c287168117c7062ac46e2ca25e5cabf9c",
 "raw/armB_seed11303.csv": "6cfae850130059c1adf3d1488d38f2b7e49092214b7d4f61854919e0fbae80b2",
 "raw/armB_seed11404.csv": "d3d6dea09350cd8953c33f86a3c2d7f94deb44a4305ea1ff5b951d59ae6e078a",
 "raw/armB_seed11505.csv": "9eb0e78b648465c6420ec762c63eeb0adbbf70b30fbe42720698fe1c87aae6a1",
 "raw/armB_seed11606.csv": "18b169b742e9c9574cc989b173d42f64203f71ee8d7fcdf5c50cd06a5f36f028",
 "raw/armB_seed11707.csv": "e75cde48fabc447342657c742db25359a8164a2eedaac5c0d80f5a6967c6bfa8",
 "raw/armB_seed11808.csv": "69a23017877bfd36cdc138a9a4c81653da8d3b4df1f59971a8a15ecb28560177",
 "results.md": "b004c0ed69f289e4993c72d5df45497d4fb6d60e72cdf5f8be2156c3dbedab2d",
 "results_by_arm_width_step.csv": "3435f7610d0fa140b4329256eadfce96978268f7d9b301d36d176abb733b93b8",
 "run35.py": "a8aa8b2866fceab0f487d20b005f3a808dd80081163e73dde7b6ea5f142ccdb0",
 "summary35.json": "9752157732fc9441bfa79900e7c516c12955f0d8160a20a3075fe187c9817fa0",
 "test_exp35.py": "6e5cbd6f1f81880f304c3544105888f4d53b5a35b72bbdd48b63834726e9722a",
 "verify35.py": "d03e9f0a66c81f578cc5d224785fda323644cd8b79dbd216afb2f66d870bf132"
}

 succeeded in 25ms:
     1	# How to read Experiment 31 results (additive audit note, 12-25-2026)
     2	
     3	**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/HOW_TO_READ_RESULTS.md>
     4	
     5	**As of:** 12-25-2026.
     6	
     7	## Purpose
     8	
     9	All original Experiment 31 files pinned in [ARTIFACT_SHA256.json](ARTIFACT_SHA256.json) remain byte-identical. This note records three non-substantive packaging/generator errata and the additive `G6a` exact-arithmetic check:
    10	
    11	1. **Seeded exact-`Fraction` check for `G6a` (`lean/DifficultyInvariance.lean`):** [tests/test_g6a_lean_identity.py](tests/test_g6a_lean_identity.py) adds the deterministic seeded `pytest` check requested by `PROTOCOL.md` (exact `fractions.Fraction` verification of `logit_eq_effDiff` and `exposure_not_identified`, explicit failing counterexample for cross-mixture invariance, and Rasch `scoreFn` monotonicity + negative-$\tau^2$ counterexample). The original Lean 4 axiom receipt (`lean/axioms_output_11Dec2026.txt`) remains pinned unchanged.
    12	2. **Known generator leftovers (already fixed in committed tables):**
    13	   - `code/summarize_e3.py` writes merged-lineage matrix names verbatim; if regenerated directly, escape any pipe character or keep the committed Markdown tables in `results/e3/e3_tables.md` and `results.md`.
    14	   - In `results.md`, the D3 step-1000 `G4b` cell is explicitly labeled `"not testable (G4a fails)"`, whereas the original generator emitted the raw boolean.
    15	3. **External WILD response matrices (`F13` in [QA_astra_ultra_11Dec2026.md](QA_astra_ultra_11Dec2026.md)):** The WILD parquet inputs remain external to this repository, so `E3` summary counts verify against the committed JSONs rather than regenerating from raw parquet inside this checkout.
     1	"""Deterministic exact-Fraction pytest check for Exp 31 G6a Lean 4 identities.
     2	
     3	Mirrors the two theorem families in lean/DifficultyInvariance.lean:
     4	  1. Shared exposure non-identifiability (logit_eq_effDiff, matLL_depends_only_on_effDiff,
     5	     exposure_not_identified): exact Fraction arithmetic confirms identical logits/likelihoods
     6	     under the reparameterization c'_j = c_j - gamma*E(t_j)/a_j + gamma'*E(t_j)/a_j, AND
     7	     confirms claimed-false shifts (where effDiff changes or exposure varies across groups
     8	     without reparameterizing c) break invariance.
     9	  2. Rasch M-step score-order monotonicity (scoreFn_strictAnti, difficulty_order_opposite_to_score):
    10	     strict monotonicity of sigmoid and scoreFn, and counterexample failing when tau^2 <= 0 or
    11	     when order is reversed.
    12	"""
    13	from fractions import Fraction
    14	import math
    15	import random
    16	
    17	
    18	def logit_frac(a: Fraction, theta: Fraction, c: Fraction, gamma: Fraction, x: Fraction) -> Fraction:
    19	    return a * (theta - c) + gamma * x
    20	
    21	
    22	def eff_diff_frac(a: Fraction, c: Fraction, gamma: Fraction, x: Fraction) -> Fraction:
    23	    return c - (gamma * x) / a
    24	
    25	
    26	def sig(x: float) -> float:
    27	    return 1.0 / (1.0 + math.exp(-x))
    28	
    29	
    30	def score_fn(weights, thetas, tau2: float, b: float) -> float:
    31	    return sum(w * sig(th - b) for w, th in zip(weights, thetas)) - b / tau2
    32	
    33	
    34	def test_logit_eq_effdiff_exact_fraction():
    35	    rng = random.Random(20261211)
    36	    for _ in range(200):
    37	        a = Fraction(rng.choice([-5, -3, -2, -1, 1, 2, 3, 5]), rng.choice([1, 2, 4]))
    38	        theta = Fraction(rng.randint(-10, 10), 4)
    39	        c = Fraction(rng.randint(-10, 10), 4)
    40	        gamma = Fraction(rng.randint(-8, 8), 4)
    41	        x = Fraction(rng.randint(-6, 6), 3)
    42	        lhs = logit_frac(a, theta, c, gamma, x)
    43	        rhs = a * (theta - eff_diff_frac(a, c, gamma, x))
    44	        assert lhs == rhs
    45	
    46	
    47	def test_exposure_not_identified_exact_reparameterization():
    48	    rng = random.Random(20261225)
    49	    thetas = [Fraction(k, 2) for k in range(-4, 5)]
    50	    a = [Fraction(1, 1), Fraction(3, 2), Fraction(2, 1), Fraction(5, 4)]
    51	    c = [Fraction(-1, 2), Fraction(1, 4), Fraction(3, 4), Fraction(0, 1)]
    52	    types = [0, 0, 1, 1]
    53	    E = {0: Fraction(9, 10), 1: Fraction(1, 10)}
    54	    gamma = Fraction(3, 2)
    55	
    56	    for gamma_prime in [Fraction(0, 1), Fraction(-2, 1), Fraction(7, 3)]:
    57	        c_prime = [
    58	            c[j] - gamma * E[types[j]] / a[j] + gamma_prime * E[types[j]] / a[j]
    59	            for j in range(len(a))
    60	        ]
    61	        for j in range(len(a)):
    62	            assert eff_diff_frac(a[j], c[j], gamma, E[types[j]]) == eff_diff_frac(
    63	                a[j], c_prime[j], gamma_prime, E[types[j]]
    64	            )
    65	            for th in thetas:
    66	                assert logit_frac(a[j], th, c[j], gamma, E[types[j]]) == logit_frac(
    67	                    a[j], th, c_prime[j], gamma_prime, E[types[j]]
    68	                )
    69	
    70	
    71	def test_claimed_false_cross_mixture_invariance_fails():
    72	    """Claimed-false case: when two groups have different exposure E1 != E2 and gamma != 0,
    73	    holding item difficulty c fixed yields DIFFERENT effective difficulties and logits."""
    74	    a = Fraction(1, 1)
    75	    c = Fraction(1, 2)
    76	    gamma = Fraction(2, 1)
    77	    E_group1 = Fraction(1, 10)
    78	    E_group2 = Fraction(9, 10)
    79	    eff1 = eff_diff_frac(a, c, gamma, E_group1)
    80	    eff2 = eff_diff_frac(a, c, gamma, E_group2)
    81	    assert eff1 != eff2
    82	    assert eff1 - eff2 == Fraction(8, 5)
    83	    assert logit_frac(a, Fraction(0, 1), c, gamma, E_group1) != logit_frac(
    84	        a, Fraction(0, 1), c, gamma, E_group2
    85	    )
    86	
    87	
    88	def test_rasch_score_order_opposite_to_difficulty_and_counterexample():
    89	    weights = [0.1, 0.25, 0.3, 0.25, 0.1]
    90	    thetas = [-2.0, -1.0, 0.0, 1.0, 2.0]
    91	    tau2 = 4.0
    92	    grid = [-3.0, -1.5, -0.5, 0.0, 0.5, 1.5, 3.0]
    93	    vals = [score_fn(weights, thetas, tau2, b) for b in grid]
    94	    # Strictly decreasing in b -> higher score implies strictly smaller difficulty
    95	    for i in range(len(grid) - 1):
    96	        assert vals[i] > vals[i + 1]
    97	    # Claimed-false case: with negative ridge tau2 = -0.5, scoreFn need not be strictly decreasing
    98	    # (b/tau2 becomes +2b, making scoreFn strictly increasing for large |b|)
    99	    assert score_fn(weights, thetas, -0.5, 10.0) > score_fn(weights, thetas, -0.5, 0.0)
     1	# How to read Experiment 32 results (additive audit note, 12-25-2026)
     2	
     3	**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/32_main_hypothesis_pooled_verdict_start_13Dec2026/HOW_TO_READ_RESULTS.md>
     4	
     5	**As of:** 12-25-2026.
     6	
     7	## Purpose
     8	
     9	The original Experiment 32 verifier ([verify32.py](verify32.py)) and receipts ([ARTIFACT_SHA256.json](ARTIFACT_SHA256.json)) are frozen and left byte-identical. `verify32.py` checked the pooled 10-point reversal gates, the largest-width lower bounds in `bits_reversal32.json`, and the negative width slopes, but did not explicitly assert the per-width positive-mean sign condition (`by_width[w] > 0` for all 5 widths) that is part of the frozen reversal gate rule in Studies 03, 04, 05, and 06.
    10	
    11	## Additive verification
    12	
    13	[verify32_per_width.py](verify32_per_width.py) checks all 10 committed contrasts in [results/recompute32.json](results/recompute32.json) (`03`: `e_low`, `e_high`; `04`: `e_low`, `e_high`; `05`: `e_low`, `e_high`; `06`: `e_low`, `e_high`, `pure_single_vs_double_low`, `pure_double_vs_single_high`) across all 5 widths (`50/50` width-mean cells). Every contrast has `5/5` strictly positive width means (`min = 0.24 pp` at Study 04 `e_high` width `384`). No frozen verdict or pinned hash changes.
     1	#!/usr/bin/env python3
     2	"""Additive Exp 32 verifier for the per-width positive-mean sign condition.
     3	
     4	Reads committed results/recompute32.json (without modifying pinned verify32.py)
     5	and asserts that every width's seed-mean lead is strictly positive (> 0) across
     6	all 5 widths for Studies 03, 04, 05, and 06 (both full-stratum and pure contrasts).
     7	Exit 0 = VERIFY_PER_WIDTH PASS.
     8	"""
     9	import json
    10	import pathlib
    11	import sys
    12	
    13	HERE = pathlib.Path(__file__).resolve().parent
    14	R = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "results"
    15	rc = json.load(open(R / "recompute32.json"))
    16	
    17	EXPECTED = {
    18	    "03": ["e_low", "e_high"],
    19	    "04": ["e_low", "e_high"],
    20	    "05": ["e_low", "e_high"],
    21	    "06": ["e_low", "e_high", "pure_single_vs_double_low", "pure_double_vs_single_high"],
    22	}
    23	
    24	fails = []
    25	checked = 0
    26	for study, stats in EXPECTED.items():
    27	    sdata = rc["studies"][study]
    28	    widths = [str(w) for w in sdata["widths"]]
    29	    for stat in stats:
    30	        checked += 1
    31	        st = sdata["stats"][stat]
    32	        byw = st["by_width"]
    33	        if st["widths_positive_mean"] != len(widths):
    34	            fails.append(f"Study {study} {stat}: widths_positive_mean={st['widths_positive_mean']} != {len(widths)}")
    35	        for w in widths:
    36	            if w not in byw:
    37	                fails.append(f"Study {study} {stat}: missing width {w}")
    38	            elif byw[w] <= 0.0:
    39	                fails.append(f"Study {study} {stat} width {w}: mean {byw[w]} <= 0")
    40	        print(
    41	            f"Study {study} {stat:28s}: {st['widths_positive_mean']}/{len(widths)} widths > 0 "
    42	            f"(min={min(byw[w] for w in widths)*100:.2f} pp at w={min(widths, key=lambda x: byw[x])})"
    43	        )
    44	
    45	if fails:
    46	    print("\nFAILURES:\n" + "\n".join(fails))
    47	    print("VERIFY_PER_WIDTH FAIL")
    48	    sys.exit(1)
    49	
    50	print(f"Checked {checked} contrasts across 5 widths each ({checked * 5} width-mean cells): all > 0.")
    51	print("VERIFY_PER_WIDTH PASS")
     1	# How to read Experiment 34 results (additive audit errata, 12-25-2026)
     2	
     3	**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/HOW_TO_READ_RESULTS.md>
     4	
     5	**As of:** 12-25-2026.
     6	
     7	## Purpose
     8	
     9	All original Experiment 34 files pinned in [ARTIFACT_SHA256.json](ARTIFACT_SHA256.json) remain byte-identical. This erratum records four audit clarifications without editing frozen files or deleting hash entries:
    10	
    11	1. **Reproduction-cell count in `PROTOCOL.md`:** [PROTOCOL.md](PROTOCOL.md) line 8 writes `8 x 5 x 2 = 80 cells`, which is the number of `(seed, width, mixture)` trajectories per checkpoint. Across the three frozen checkpoints (`300, 1000, 3000`), the reproduction check verified all **`80 × 3 = 240` cells** (`0` mismatches, `0.0` bits difference in [repro_check.json](repro_check.json)).
    12	2. **Bootstrap RNG seed in `extra34.py`:** [PROTOCOL.md](PROTOCOL.md) and [analyze34.py](analyze34.py) use `rng = np.random.default_rng(20261220)`, whereas [extra34.py](extra34.py) used `20261221`. [check_seed_diff34.py](check_seed_diff34.py) compares the committed peak-step intervals across all five widths: point estimates match to `0.000e+00` (`<= 1e-9`) and maximum CI bound difference is `0.2804` pp (pure discrete 8-seed Monte Carlo resample noise; zero verdict changes; see [seed_sensitivity34.json](seed_sensitivity34.json)).
    13	3. **External `traj34.log` in `ARTIFACT_SHA256.json`:** `ARTIFACT_SHA256.json` pins `traj34.log` (`4a91e3187c1a80b927c977b8ebfa5eb463a54fbf8d74db2f659205ff00768e22`), which remained on the original x86 analysis box alongside `runs/` rather than being committed to git. The entry is retained transparently rather than silently removed.
    14	4. **Freeze-commit receipt:** `PROTOCOL.md` was written before non-frozen evaluations and committed together with the completed artifacts in `00cfe27e` rather than in a separate prior freeze commit.
     1	#!/usr/bin/env python3
     2	"""Additive Exp 34 audit check comparing extra34.json (seed 20261221) against
     3	results_by_width_step.csv (seed 20261220) at each width's peak step.
     4	
     5	Runs purely on committed files (no external runs/ needed). Confirms exact
     6	point-estimate identity and small bootstrap-seed difference (< 0.15 pp).
     7	"""
     8	import csv
     9	import json
    10	import pathlib
    11	import sys
    12	
    13	HERE = pathlib.Path(__file__).resolve().parent
    14	extra = json.load(open(HERE / "extra34.json"))
    15	rows = {(int(r["width"]), int(r["step"])): r for r in csv.DictReader(open(HERE / "results_by_width_step.csv"))}
    16	
    17	max_pt_diff = 0.0
    18	max_ci_diff = 0.0
    19	out = {"peak_seed_comparison": {}}
    20	
    21	for w_str, d in extra["peak_by_width"].items():
    22	    w = int(w_str)
    23	    step = int(d["peak_step"])
    24	    r = rows[(w, step)]
    25	    comp = {}
    26	    for side in ("low", "high"):
    27	        pt_e, lo_e, hi_e = d[side]
    28	        pt_m = float(r[f"e_{side}"])
    29	        lo_m = float(r[f"e_{side}_lo"])
    30	        hi_m = float(r[f"e_{side}_hi"])
    31	        pt_diff = abs(pt_e - pt_m)
    32	        lo_diff = abs(lo_e - lo_m)
    33	        hi_diff = abs(hi_e - hi_m)
    34	        max_pt_diff = max(max_pt_diff, pt_diff)
    35	        max_ci_diff = max(max_ci_diff, lo_diff, hi_diff)
    36	        comp[side] = {
    37	            "point_diff_pp": pt_diff,
    38	            "lo_diff_pp": lo_diff,
    39	            "hi_diff_pp": hi_diff,
    40	            "main_seed_20261220": [pt_m, lo_m, hi_m],
    41	            "extra_seed_20261221": [pt_e, lo_e, hi_e],
    42	        }
    43	    out["peak_seed_comparison"][w_str] = {"peak_step": step, **comp}
    44	
    45	out["max_point_diff_pp"] = max_pt_diff
    46	out["max_ci_bound_diff_pp"] = max_ci_diff
    47	json.dump(out, open(HERE / "seed_sensitivity34.json", "w"), indent=2)
    48	
    49	print(f"max_point_diff_pp={max_pt_diff:.3e}, max_ci_bound_diff_pp={max_ci_diff:.4f}")
    50	if max_pt_diff > 1e-9 or max_ci_diff > 0.50:
    51	    print("SEED_SENSITIVITY_34 FAIL")
    52	    sys.exit(1)
    53	print("SEED_SENSITIVITY_34 PASS")
     1	# CKPT: Experiment 30 (Real-LLM Main Tier: `g1` seeds 1–2, `g2`, and `g3` on Sherlock)
     2	
     3	**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/CKPT_exp30.md>
     4	
     5	**As of:** 12-25-2026 15:02 CST.
     6	
     7	## Launch Receipt (12-25-2026)
     8	- **Frozen commit:** `a119c5d9d1bb18ec7b1f36d9928a9464486e80fd` (clean detached checkout at `$SCRATCH/tdc_gpu/the-difficulty-confound`).
     9	- **Data manifest:** `$SCRATCH/tdc_gpu/data/v1/manifest.json`, SHA-256 `168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997` (all 5 pools verified: `L1_gradeschool.jsonl`, `L2_competition.jsonl`, `L3_olympiad.jsonl`, `poetry.jsonl`, `web.jsonl`).
    10	- **Environment:** `$SCRATCH/tdc_gpu/venv_py312_torch260` (Python 3.12.1, PyTorch `2.6.0+cu124`, `transformers 4.57.6`), matching seed 0 (`54140287`).
    11	- **Pre-launch status:** `6/49` runs `DONE` (`g1` seed-0: `base`, `E`, `H`, `M`, `N`, `Hrep`), `0` stale claims.
    12	- **Disjoint Slurm arrays submitted via `sherlockctl` (with `PLANS=g1,g2,g3` exported outside `--export=ALL` to avoid Slurm comma splitting; `--mail-type=BEGIN,END,FAIL --mail-user=brando.science@gmail.com`):**
    13	  - **Array 1 (`tdc_g1g2`):** Slurm ID **`57067274`**, indices `10,11,13,14,37,38,40,41,43,44,45,47,48%8` (13 runs: `g1` seeds 1–2 + `g2` `P` seeds 0–2; ~9.4 H100-hours).
    14	  - **Array 2 (`tdc_g3`):** Slurm ID **`57067278`**, indices `0-8,15-35%8` (30 runs: `g3` non-shared cells; ~11.5 H100-hours).
    15	- **Rule 70 `[RUN START]` email:** Sent `12-25-2026` to `brando.science@gmail.com` (CC all 4 Brando accounts).
    16	- **Queue check (15:01 CST):** Both arrays queued (`PD`) behind active `gpu` partition jobs; `6/49` DONE, `0` failures.
    17	
    18	## Harvest, Analysis, and Verification Commands (Run Once `49/49` DONE)
    19	```bash
    20	sherlockctl exec '
    21	PY=$SCRATCH/tdc_gpu/venv_py312_torch260/bin/python
    22	G=$SCRATCH/tdc_gpu/the-difficulty-confound/experiments/gpu
    23	OUT=$SCRATCH/tdc_gpu/runs
    24	DATA=$SCRATCH/tdc_gpu/data
    25	$PY $G/common/runs.py status --tier main --plans g1,g2,g3 --out-root $OUT
    26	$PY $G/g1_hard_to_easy_putnam_style_vs_gsm8k/analyze.py --out-root $OUT --tier main
    27	$PY $G/common/verify.py --plan g1 --tier main --out-root $OUT --report-dir $G/g1_hard_to_easy_putnam_style_vs_gsm8k/results_main
    28	$PY $G/g2_cross_domain_math_vs_poetry/analyze.py --out-root $OUT --tier main
    29	$PY $G/common/verify.py --plan g2 --tier main --out-root $OUT --report-dir $G/g2_cross_domain_math_vs_poetry/results_main
    30	$PY $G/g3_llm_complexity_vs_alignment_elasticity/analyze.py --out-root $OUT --data-root $DATA --tier main
    31	$PY $G/common/verify.py --plan g3 --tier main --out-root $OUT --data-root $DATA --report-dir $G/g3_llm_complexity_vs_alignment_elasticity/results_main
    32	'
    33	```
    34	Assert `VERIFY PASS` for all three plans (`g1`, `g2`, `g3`), harvest `results_main/` into `experiments/gpu/g*_*/results_main/` and this folder, record `ARTIFACT_SHA256.json`, and send Rule 70 `[RUN DONE]` email.

exec
/bin/zsh -lc "sed -n '1,70p' paper_latex_and_notes/icml2027/00_main.tex; sed -n '45,100p' paper_latex_and_notes/tmlr/08_limitations.tex; cat experiments/35_*/ARTIFACT_SHA256.json; cat experiments/35_*/test_exp35.py; command -v python3; rg --files -g 'pyvenv.cfg' -g '*summary*.json' -g '*gates*.json' -g '*.csv' experiments/{13_*,22b*,24_*,25_*,26_*,27_*,28_*,29_*,31_*} | head -100" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 149ms:
\documentclass{article}

\usepackage{microtype}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{hyperref}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{mathtools}
\usepackage{amsthm}
\usepackage{xcolor}
\usepackage{array}

\usepackage{icml2027}

\icmltitlerunning{The Difficulty Confound: Training History, Shared Structure, and Step-Limited Scaling}

\newtheorem{proposition}{Proposition}

\begin{document}

\twocolumn[
\icmltitle{The Difficulty Confound: Training History, Shared Structure,\\and Step-Limited Scaling}

\icmlsetsymbol{equal}{*}

\begin{icmlauthorlist}
\icmlauthor{Anonymous Authors}{anon}
\end{icmlauthorlist}

\icmlaffiliation{anon}{Anonymous Institution}
\icmlcorrespondingauthor{Anonymous Author}{anonymous@example.com}

\icmlkeywords{Evaluation, Benchmark Difficulty, Scaling Laws, Item Response Theory, Training History}

\vskip 0.3in
]

\printAffiliationsAndNotice{}

\begin{abstract}
Benchmark scores are routinely interpreted as measurements of intrinsic task difficulty, yet every evaluation score confounds intrinsic task demand with the learner's training history, shared cross-task structure, and optimization budget. We investigate this confound across a pre-registered multi-track empirical program spanning over 5,500 verified training runs, retaining all failed and boundary gates with equal prominence. First, on exact three-digit addition with fixed test items and checker, changing only the training mixture reverses observed item difficulty even after exact answer matching ($25.30\,[23.14, 27.26]$ and $24.58\,[22.88, 26.19]$ percentage points, pp) and 50\%/50\% per-column carry-marginal matching ($22.35\,[20.60, 24.00]$ and $17.74\,[14.62, 21.12]$ pp), breaking Rasch Item Response Theory (IRT) invariance (cross-mixture cross-entropy gaps $0.467$ and $0.300$ nats; formal non-identifiability machine-checked in Lean~4). Crucially, dense width-by-budget trajectories reveal that this 10-point reversal is a finite-window, finite-capacity phenomenon whose peak shifts earlier with width and shrinks at large capacity, unifying earlier transformer saturation and calibration findings. Second, crossing exact computable complexity $K$ with target share $\alpha$ across small transformers (3M--85M) and real-data vision/text tasks (CIFAR-100 Vision Transformer, 20 Newsgroups) shows that intrinsic complexity is real ($M_K = 7.57$, censoring-aware elasticity ratio $E = e_\alpha / e_K \approx 1.09$), shared structure governs transfer ($0.491$ real vs $-0.002$ shuffled hierarchy; $\Delta R^2 = +0.214$ over gzip complexity), and dilution obeys a step-plus-token law $T^\star \approx S_0 L B + T_1 / \alpha$ ($90$--$93\%$ optimizer step floor at $\alpha = 1$; $29.9\%$--$42.8\%$ held-out batch-size RMSE reduction across constant and cosine schedules). Third, on pretrained language models (\texttt{Qwen2.5-0.5B}, 40M tokens), we report our real-model hard-to-easy, cross-domain, and elasticity tests transparently alongside their unresolved boundaries.
\end{abstract}

\section{Introduction}
\label{sec:intro}

When a neural network scores poorly on a benchmark, the failure is frequently attributed to intrinsic task difficulty. Yet a benchmark score is a joint function of the task's structural demand and what the model practiced during training. Calling a benchmark ``hard'' without specifying the learner, training distribution, and optimization budget conflates intrinsic complexity with exposure mismatch.

Prior literature approaches pieces of this problem from separate angles. Algorithmic information theory defines task complexity via shortest description length independent of a learner \citep{kolmogorov1968three,grunwald2008algorithmic}, while prequential coding measures online label compression along a fixed learning stream \citep{rissanen1978modeling,voita2020information}. Learner-relative difficulty frameworks such as Dataset Cartography \citep{swayamdipta2020cartography} and $\mathcal{V}$-usable information \citep{ethayarajh2022understanding} condition on a model family, and neural scaling laws \citep{kaplan2020scaling,hoffmann2022chinchilla} predict average loss from scale and compute without tracking item-level training history. Psychometric Item Response Theory (IRT; \citealt{rasch1960probabilistic}) assumes item difficulty is invariant across test-takers' training backgrounds. None of these frameworks jointly tests (i) whether changing only training history reverses item difficulty and breaks IRT invariance on fixed items, (ii) where capacity and budget bound that reversal, (iii) how exact complexity $K$, shared structure, and target share $\alpha$ trade off in token cost, and (iv) how these effects manifest in pretrained large language models (LLMs).

We address these four questions through a pre-registered, replay-verified empirical program. Every study freezes its protocol, splits, and numerical pass/fail gates before reading held-out outcomes, uses cluster-level resampling (seed-block or two-stage bootstrap, $20{,}000$ draws), and reports \textsc{not\_established} and \textsc{not\_supported} outcomes with the same prominence as \textsc{supported} gates. Our main contributions are:
\begin{itemize}
\setlength\itemsep{1pt}
\item \textbf{Controlled reversals, IRT breakdown, and finite-window boundaries (Section~\ref{sec:track_a}):} On exact three-digit addition, exposure reverses accuracy, online minimum description length (MDL), and verifiable-reward gains after answer and per-column carry-marginal matching, and breaks Rasch IRT invariance ($0.467$ / $0.300$ nats cross-mixture gap; non-identifiability proved in Lean~4). Dense width-by-budget trajectories expose an essential boundary: the 10-point reversal lives in a finite training window that shifts earlier with width and attenuates at large widths, explaining both feedforward width shrinkage and transformer saturation.
\item \textbf{Complexity, shared structure, and the step-plus-token dilution law (Section~\ref{sec:track_b}):} Crossing exact complexity $K$ with target share $\alpha$ shows complexity multiplies data cost ($7.57\times$ on 3M--85M hidden Markov model transformers; $E \approx 1.09$), real-data transfer tracks shared hierarchy rather than compression complexity (CIFAR-100 ViT: $0.491$ real vs $-0.002$ shuffled; $\Delta R^2 = +0.214$), and distractor dilution is governed by an optimizer step floor $T^\star \approx S_0 L B + T_1 / \alpha$ ($5/5$ prospective batch-size gates supported; $42.8\%$ cosine-schedule held-out RMSE cut alongside honest schedule-equivalence misses).
\item \textbf{Pretrained LLM evaluation and honest boundaries (Section~\ref{sec:track_d}):} We report controlled fine-tuning tests on \texttt{Qwen2.5-0.5B} (hard-to-easy math transfer, cross-domain math-to-poetry transfer, and LLM complexity-vs-alignment elasticity) alongside a 65-LLM WILD IRT family test (which fails its pre-registered gate at $2/26$ Holm-significant matrices).
\end{itemize}

\section{Formal Framework and Pre-Registered Methodology}
\label{sec:framework}

We decompose observed excess loss $\varepsilon(x; \mathcal{M}, \mathcal{D}, B, T)$ on a fixed test item $x$ into three interacting axes: (1) \emph{intrinsic structural complexity} $K$ in a fixed description language (minimal deterministic finite automaton states, shortest domain-specific-language program, or hidden Markov model state count with exact Bayes floor), (2) \emph{training-evaluation alignment} $\alpha \in (0, 1]$ (target share of training tokens) modulated by non-target \emph{shared structure}, and (3) \emph{optimization budget} $(B, T)$ (batch size $B$, total tokens $T = S L B$ over $S$ updates of sequence length $L$).

\begin{proposition}[Exposure--Complexity Non-Identifiability; Lean~4 Verified]
\label{prop:nonident}
Consider a response matrix $Y \in \{0,1\}^{I \times J}$ with item discrimination $a_j \neq 0$, intrinsic complexity $c_j$, model ability $\theta_i$, and shared group exposure $E(t_j)$ on item type $t_j$ under logit $\eta_{ij} = a_j(\theta_i - c_j) + \gamma E(t_j)$. Then the Bernoulli matrix log-likelihood depends on $(c, \gamma)$ solely through the effective difficulty $b^{\mathrm{eff}}_j = c_j - \gamma E(t_j)/a_j$. For any $\gamma' \in \mathbb{R}$, setting $c'_j = c_j - (\gamma - \gamma') E(t_j)/a_j$ yields an identical matrix likelihood.
\end{proposition}

Proposition~\ref{prop:nonident} and the companion Rasch M-step monotonicity lemma (difficulty strictly reverses posterior-weighted score order) are machine-checked in Lean~4 (\texttt{DifficultyInvariance.lean}, zero \texttt{sorry}, standard axioms only) and verified with exact rational arithmetic tests. Crucially, while a single training distribution cannot separate $c_j$ from $\gamma E(t_j)$, intervening on $E(t_j)$ across training histories breaks IRT invariance whenever $\gamma \neq 0$.
Near-ceiling widths shrink the accuracy reversal to a fraction of a point in one answer-matched replication.
A supported pooled gate can coexist with a small effect at large width.
% Provenance: experiments/archive/10_autoregressive_transformer_replication/expt_v1/results/intervention_summary.json and retention_summary.json (full-stratum and pure contrasts, target accuracy, and recovery).
Study~10 (causal transformers) evaluates causal autoregressive transformers (2 layers, 4 attention heads, generating sum digits token-by-token).
No pooled gate is established there: the pure compositional reversal is 2.84 [2.01, 3.86] and 0.87 [0.62, 1.17] points against a 10-point line.
Descriptive full-stratum eight-seed means at width 32 are 11.76 points after mixture 0.1 and 2.38 points after mixture 0.9, with 93.19\% recovery and $+0.23$ points retention; the corresponding pure-compositional values are 8.65 and 2.29 points and 94.52\% recovery.
Positive point estimates occur at other widths too, but these descriptive values are not gate decisions.
Transformers nevertheless exhibit far greater sample-efficiency on arithmetic than the feedforward networks: after 1{,}500 pretraining updates, target accuracy at widths 64, 96, 128, and 384 is 98.32\% to 99.18\% full-stratum and 98.35\% to 99.10\% pure, while control accuracy is 100\%, leaving little residual error to predict.
Pooled held-out loss reduction (0.05\% [0.03, 2.84]) and prequential MDL reduction (3.77\% [1.21, 6.93]) remain below the 10\% gate, leaving all five prospective gates not established under the frozen criteria.
Transformers shift the near-ceiling boundary, motivating earlier checkpointing horizons or longer digit sequences to measure sub-ceiling dynamics.
Study~11 (calibrated transformers) directly addresses that near-ceiling boundary by calibrating the pretraining horizon to $T_{\text{pre}}=300$ updates.
Active headroom is restored across all five model widths ($d_{\text{model}} \in \{32, 64, 96, 128, 384\}$).
The pure compositional reversal gate is supported on the pooled leads, 15.67 [12.13, 19.10] points at $q_{\text{pre}}=0.10$ and 15.70 [12.89, 18.17] points at $q_{\text{pre}}=0.90$, and the point estimate is positive at each of the five widths.
Prequential online MDL prediction is supported: probed starting difficulty cuts held-out online adaptation MDL root mean squared error by 18.84\% [5.88, 34.16].
The online-code reversal itself is not established: the pure two-carry cell costs 0.0666 [0.0606, 0.0715] extra bits per item after mixture 0.1, but the reverse gap after mixture 0.9 is $-0.0006$ [$-0.0075$, $0.0056$].
The online-code reversal therefore holds for the feedforward networks of Section~\ref{sec:mdl} but not for these transformers.
However, final conditional loss prediction is not established (0.99\% [$-11.40$, $5.66$]), because 1{,}000 updates of balanced post-training compress final test loss to 0.02 bits across all widths, whereas the online prequential code integrates over the active trajectory.
Additionally, while balanced remediation raises cascading two-carry accuracy from 68.32\% to 99.90\% (+31.58 points gain) and improves control accuracy by $+15.94$ [$+14.18$, $+17.80$] points, which passes the no-harm line, the remediation gate is not established because the lower bound of the initial gap (12.13 points) falls short of the protocol's 15-point minimum gap.

Conditional bits are not Kolmogorov complexity and, outside the online-code study, not a full minimum description length.
The online code charges for labels along one adaptation stream.
It does not charge for discovering the learning rule.
No study computes a shortest program.

Reproducibility has a numerical caveat that is separate from the scientific gates.
Training receipts for the later studies before Study~09 (headroom bound) record PyTorch 2.5.1+cu124 and a maximum replay difference of 0.0 bits.
A replay under PyTorch 2.7.0, reported on 10-17-2026 for the studies then in this draft, matched greedy predictions and produced bit differences on the order of $10^{-5}$.
The frozen assertion at $10^{-6}$ therefore fails on that build.
The first study's own receipt is PyTorch 2.7.0+cu126, with a maximum replay difference of 0.0 on its verification host.
We treat the $10^{-5}$ figure as a portability limitation, not as a change to any gate.
A 10-18-2026 replay of Study~09 (headroom bound) reproduced the written point estimates from the stored forecast table.
Greedy actions had 0 prediction mismatches on 800 final checkpoints, covering test and calibration, and on 200 warm probe checkpoints.
\texttt{test\_laws.py} passed.
Under PyTorch 2.7.0, \texttt{verify.py} stopped at a maximum bit difference of $7.62939453125\times 10^{-5}$.
That difference is above the frozen $10^{-6}$ line.
The training writeup for this study records PyTorch 2.5.1+cpu.
The frozen $10^{-6}$ assertion fails on that replay.
The tolerance stays at $10^{-6}$.

Coauthors and affiliation are unresolved.
Related-work coverage of benchmark contamination is intentionally absent, because this draft does not make that claim.
The verifiable-reward citation names the public phrase only.
% TODO (Brando): add any further related-work papers after checking them against the claims above; none are cited here unverified.
{
 "CKPT_exp35.md": "3db6f66b966ef0078c254e4d040ef5e5d4070ab03567291ac83e36f371dcf3c7",
 "PROTOCOL.md": "3f6a19b93d0024619997a78dea202b3bec4d0d7ef857f8fd1b0e8f519b8e73f2",
 "README.md": "eae4cf5d83801fe38131e8e2579dad4ed754a261d9e2c770bf4a1c373defccdf",
 "analyze35.py": "9ca10c45025333186a9f207cef8a2bdd8c3c4a3b6d39fb7b40597eabe450d1c5",
 "exp35_width_budget_trajectories.pdf": "97cc5d7dfbc0faf76a9de1526ed08fbdf6970480f07d9d6353ec8158abc7c981",
 "exp35_width_budget_trajectories.png": "f2bf3010932a9f840ead55c0b72347571e0da8f76fc67ba19d72f0bf0a1824fe",
 "raw/armA_seed6101.csv": "b78a61c8c08f1d19338f52d578e6f567d383688bd8c1f2eb6a5f5879df4bbae9",
 "raw/armA_seed6202.csv": "08bf10e00b16a27a3dca02647336ca72429bcb91ba1dcb0e795b337fd249c0b7",
 "raw/armA_seed6303.csv": "04bdf2ee100effcff9d9a9ab1f4e11d11b6ddcba227bc05515d4a53b36fe7026",
 "raw/armA_seed6404.csv": "2612bd3282b73bc91fdf14acb0a84981ed5781b7add99b8e26b87bf054dc3431",
 "raw/armA_seed6505.csv": "1e90f6b07a7e2d263b614509f3c2f043090fb13880cfd216c37c8fa817ab1f12",
 "raw/armA_seed6606.csv": "edcbe0e68f68ade8021005ad7e9c51d7dc6aebcee906834649a396bbff5f5ef7",
 "raw/armA_seed6707.csv": "2d62ec956dcda200516f1139febcb3d63b9e01022ff9529864605647a4de91ae",
 "raw/armA_seed6808.csv": "a899381d6a3dbc19427eb7d943ba77ba2aa6442eff0c9aa4cf23da581ff23c0b",
 "raw/armB_seed11101.csv": "09aa122eeacb97640529eb85dced3985a91ebe0b609d6c93b80017004a6da3be",
 "raw/armB_seed11202.csv": "2aad2312e32b6410796bc0e6c9d06c9c287168117c7062ac46e2ca25e5cabf9c",
 "raw/armB_seed11303.csv": "6cfae850130059c1adf3d1488d38f2b7e49092214b7d4f61854919e0fbae80b2",
 "raw/armB_seed11404.csv": "d3d6dea09350cd8953c33f86a3c2d7f94deb44a4305ea1ff5b951d59ae6e078a",
 "raw/armB_seed11505.csv": "9eb0e78b648465c6420ec762c63eeb0adbbf70b30fbe42720698fe1c87aae6a1",
 "raw/armB_seed11606.csv": "18b169b742e9c9574cc989b173d42f64203f71ee8d7fcdf5c50cd06a5f36f028",
 "raw/armB_seed11707.csv": "e75cde48fabc447342657c742db25359a8164a2eedaac5c0d80f5a6967c6bfa8",
 "raw/armB_seed11808.csv": "69a23017877bfd36cdc138a9a4c81653da8d3b4df1f59971a8a15ecb28560177",
 "results.md": "b004c0ed69f289e4993c72d5df45497d4fb6d60e72cdf5f8be2156c3dbedab2d",
 "results_by_arm_width_step.csv": "3435f7610d0fa140b4329256eadfce96978268f7d9b301d36d176abb733b93b8",
 "run35.py": "a8aa8b2866fceab0f487d20b005f3a808dd80081163e73dde7b6ea5f142ccdb0",
 "summary35.json": "9752157732fc9441bfa79900e7c516c12955f0d8160a20a3075fe187c9817fa0",
 "test_exp35.py": "6e5cbd6f1f81880f304c3544105888f4d53b5a35b72bbdd48b63834726e9722a",
 "verify35.py": "d03e9f0a66c81f578cc5d224785fda323644cd8b79dbd216afb2f66d870bf132"
}
"""Unit tests for Experiment 35 dataset invariants and Spearman rank helper."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import analyze35
import run35


def test_dataset_invariants():
    run35.check_invariants()


def test_spearman_rank_monotone():
    assert abs(analyze35.spearman_rank([32, 64, 96, 128, 384], [2000, 1000, 600, 300, 100]) - (-1.0)) < 1e-12
    assert abs(analyze35.spearman_rank([32, 64, 96, 128, 384], [100, 200, 300, 400, 500]) - 1.0) < 1e-12
/Users/brandomiranda/uv_envs/no-gold-ref-judge/bin/python3
experiments/27_exp25_step_law_and_lr_edge_reanalysis_start_01Dec2026/expt_v1/results/summary27.json
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/tstar.csv
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/gates.json
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/per_position.csv
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/metrics.csv
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/distractor_loss.csv
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/runs.csv
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/tstar.csv
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/pilot_summary.json
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/metrics.csv
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/distractor_loss.csv
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/runs.csv
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/per_position.csv
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/gates.json
experiments/13_ginc_hmm_complexity_vs_alignment/AT1346_censoring_reanalysis/gpu_all_slice.csv
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_pilot/metrics.csv
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_pilot/distractor_loss.csv
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_pilot/per_position.csv
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/metrics.csv
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/distractor_loss.csv
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/forecasts.csv
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/gates.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/per_position.csv
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/tstar.csv
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/gates.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/per_position.csv
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/metrics.csv
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/distractor_loss.csv
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/forecasts.csv
experiments/24_similarity_alignment_complexity/expt_v1/results/tstar.csv
experiments/24_similarity_alignment_complexity/expt_v1/results/metrics.csv
experiments/24_similarity_alignment_complexity/expt_v1/results/distractor_loss.csv
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/runs.csv
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/gates.json
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/per_position.csv
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/metrics.csv
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/distractor_loss.csv
experiments/24_similarity_alignment_complexity/expt_v1/results/per_position.csv
experiments/24_similarity_alignment_complexity/expt_v1/results/gates.json

exec
/bin/zsh -lc 'cat /Users/brandomiranda/.agents/skills/ml-research-practice/SKILL.md /Users/brandomiranda/.agents/skills/ml-research-writing/SKILL.md /Users/brandomiranda/.agents/skills/scientific-terminology/SKILL.md /Users/brandomiranda/.agents/skills/verdict-evidence/references/statistics-reporting.md' in /Users/brandomiranda/the-difficulty-confound
 succeeded in 104ms:
---
name: ml-research-practice
description: Use when designing a machine learning experiment, checking an evaluation pipeline, or investigating a surprising benchmark result.
---

# Predict what the evaluation will measure

What score should a solver get if it follows the instructions exactly?
Answer that question before running the experiment. Compare the prompt
the solver actually receives with the scorer's inputs.

## Trace one example

Use the [measurement template and controls](references/guide.md).
Write down the unit, denominator, expected range and failure conditions
for each metric. Follow one item from raw input through the response,
parser and aggregation. Calculate its score by hand.

Try a known good answer, a known bad answer and an answer that follows
the prompt literally. If a [model grades the answers](../llm-judge-recipe/SKILL.md),
check which evidence it sees and how it maps that evidence to a score.
When the run trains or fine-tunes a model, pass the
[training sanity checks](../ml-training-recipe/SKILL.md) before tuning.

## Explain surprises before scaling

Inspect raw examples across the score range, including failures and
missing outputs. Trace discrepancies back to the stage where they first
appear. Keep the original predictions beside the observations and
document any protocol change before rerunning. Report the distribution
and uncertainty using the [statistics guide](../verdict-evidence/references/statistics-reporting.md).

**Rule aliases:** [Trigger Rule 76](references/practice-trigger.md#trigger-rule-76).
---
name: ml-research-writing
description: Use when drafting or editing a machine learning paper, checking whether its claims follow from the evidence, or preparing results for the manuscript.
---

# Write a machine learning paper

State what a reader should believe after seeing the evidence. Identify the
comparison that could change their mind. Use the [research writing guide](references/guide.md)
for Scientific Rigor, Sentence-Level Prose Discipline and the LaTeX source rules.

## Choose the argument

If the contribution is unclear, compare the [paper archetypes](references/paper-archetypes.md).
A new benchmark needs evidence that it measures what it claims to measure.
A comparison needs a common protocol and a reason to trust the baseline.

For section-specific work, follow the [title](../paper-title-writing/SKILL.md),
[abstract](../write-abstract/SKILL.md) or [introduction](../write-intro/SKILL.md)
instructions. Keep planning labels in source comments.

## Check every result in context

Match the claim to the actual split, metric, denominator and baseline.
Trace values to the run or source table and retain counterexamples that
narrow the conclusion. Follow the [statistics guide](../verdict-evidence/references/statistics-reporting.md)
for uncertainty and [use one term per concept](../scientific-terminology/SKILL.md).

Preserve the project's macros, citation keys and file structure. Keep one
sentence per source line. After a substantive edit, follow the
[build and verification steps](../paper-build/references/paper-build.md#trigger-rule-35).

**Rule aliases:** [Trigger Rule 13](references/paper-work.md#trigger-rule-13).
---
name: scientific-terminology
description: Use when naming or renaming a research concept, or checking terms for consistency in papers, reports, research updates, posters, slides or reviews.
---

# Use one term per concept

Read the paper’s term table first. Ask what each term denotes and how
the authors measure it. If two labels suggest different quantities,
check the definitions before merging them.

## Name the quantity once

Define a new term on first use. Give the type or units when relevant.
Repeat the chosen term in the prose, figures and tables. Switching from
“score” to “degree” can make a reader look for a second metric.

## Terms of art keep their standard meaning

Check a term's standard definition before using it. In machine learning,
"calibrated" means predicted probabilities agree with observed frequencies;
use it only with the diagnostic reported beside the claim (reliability
diagram, expected calibration error or another calibration error). For a map
or model fitted to human ratings write "fitted"; for a check against human
ratings write "validated against human ratings"; for a trained model write
"learned".

## Carry a rename through the paper

Follow the [rename procedure](references/procedure.md). Check captions,
axis labels, appendices and generated figures as well as the main text.
Keep quotations, citations and code identifiers intact. Consult the
[word choices](references/word-choices.md) when a term is ambiguous.

Search again for the old wording. Inspect the rendered result to catch
labels embedded in figures.

**Rule aliases:** [Trigger Rule 85](references/ml-terms.md#trigger-rule-85).
# Workflow: Statistics reporting (agreement, uncertainty, variability)

**Doc link:** <https://github.com/brando90/agents-config/blob/main/skills/verdict-evidence/references/statistics-reporting.md>

**TLDR:** This file lists what to report beside results, and why, in two tiers. The first is Hard Rule 11's minimum, which is cheap and applies to every project: training, reinforcement learning (RL), benchmarks and judges. The second is a fuller checklist for validating an LLM judge or proxy against human labels. Everything is computed from data the experiment already has; costly items count only when the experiment's budget already provides them.

## Global minimum (Hard Rule 11, every project)

| What | Why |
|---|---|
| Measured numbers beside every verdict, with counts, the split and uncertainty when available | "Passed" alone hides how good the result is |
| For correlations: Pearson, Spearman and Kendall, individually | Each captures something different: linear tracking, ranking, pairwise order |
| One absolute-agreement statistic (ICC(A,1), or mean absolute error with mean bias) **only when a score's value is interpreted**: a level, a threshold, "saturated", a mapped scale | Correlations are blind to a constant offset or rescaling (see the worked example below) |
| Repeated scoring: standard deviations and repetition counts, separating raw-repeat variability from repeatability of aggregated scores | Shows how noisy the scorer is, and what was averaged |
| **Computed from data the experiment already has.** The rule never requires extra runs, seeds, model calls or human labels; otherwise write "single run" or "unavailable" | Keeps the rule free for training, RL and API-funded work |
| Prefer cheap, honest reuse of that data for uncertainty and variance: a bootstrap or permutation test over the independent unit (tasks or seeds, not correlated items within them), or statistics over repeats already made; name the method | Uncertainty at no extra cost; resampling the independent unit prevents falsely narrow intervals |
| Thresholds shown with their source (user, protocol or agent-suggested); missing statistics marked "unavailable" | Honest provenance; nothing invented |

## Judge-human agreement checklist

Use this when validating an LLM judge, proxy metric or other scorer against human labels or ground truth. **Free** rows are post-processing on scores already collected (seconds of CPU, no model calls): compute them. **Costly** rows need extra scorer calls or raters: include them only when the protocol and budget already provide them, otherwise write "not measured". Never add calls, repeats or raters just to fill the table; propose them as a budgeted protocol change.

| Question | Report | Cost | Why |
|---|---|---|---|
| Same ordering? | Spearman ρ; Kendall τ-b | Free | Ranking claims ("A ranks above B"). (1 + τ)/2 is about the chance that a random pair is ordered like the reference; τ-b handles ties and small samples |
| Linear tracking? | Pearson r (r² optional) | Free | Linear association; blind to offset and scale |
| Right level? Needed when a value is read on its own | ICC(A,1) with ICC(C,1) beside it, or mean absolute error with mean bias (score − reference); weighted Cohen's κ for ordinal labels | Free | The only statistics that see the level; the gap between ICC(C,1) and ICC(A,1) is the offset |
| Binary or categorical labels? | Cell counts, accuracy, precision, recall, Cohen's κ; AUROC (area under the ROC curve) for a score against binary labels; base rates | Free | Categorical judges; base rates make accuracy interpretable |
| How sure? | 95% bootstrap interval resampling the independent unit; item and cluster counts; draws and seed | Free | Items within a task are correlated; resampling them overstates precision |
| Is a difference real? | Paired difference on the shared units, with its interval (and p-value) | Free | Pairing removes shared noise; two separate means hide it |
| How noisy is the scorer? | Repetition count; SD across raw repeats; repeatability of the aggregate (test–retest ICC or SD of aggregated scores) | Costly: k× scorer calls | Only when the repeats are already part of the protocol |
| What is achievable? | The same statistics between human raters (inter-rater, leave-one-rater-out) | Costly: at least two raters on the same items | The ceiling any judge can reach; only when the raters already exist |

**ICC notation.** Use ICC(A,1) for one judge or proxy score against the reference. Shrout and Fleiss call the same statistic ICC(2,1). ICC(C,1) is their ICC(3,1). ICC(A,k), their ICC(2,k), measures the reliability of an average of k ratings. Use it for an averaged human reference, such as the mean of three experts, and never for judge-versus-reference agreement, where it overstates agreement: 0.842 against ICC(A,1) 0.727 in the worked example below.

**Reuse existing data cheaply and honestly** to measure uncertainty and variance:

- bootstrap intervals and permutation tests that resample the independent unit (tasks, seeds or raters, not correlated items within them): free;
- statistics over repeats already made, such as per-pass agreement and its SD, or test–retest ICC: free;
- paired comparisons on the same units: free;
- pooling held-out sets, or cross-validating over all labels, only when prespecified. Cross-validation is free when selection outputs are cached and costs calls when selection must be rerun in each fold;
- controlled perturbations with a known answer (for example deleting half of a reference's obligations): costs scorer calls, no raters.

Never treat correlated items as independent, present model-generated labels as human, tune on test data, or report the best of several analyses without saying so.

**Discipline.**

- **Prespecify** the headline statistic, thresholds and subsets (for example excluding degenerate items) before seeing results. Report every prespecified statistic even when unflattering; label later additions post hoc and never swap them in.
- **Keep splits apart.** Numbers used for selection (train, validation) are not test evidence.
- **Match the claim to the evidence.** Rank statistics support "A ranks above B". A level claim ("0.96 coverage", "saturated") needs absolute agreement on data like the evaluated data, or an explicitly fitted mapping reported with its range limits.

## Keep papers and experiment records consistent

The experiment's committed receipts and Markdown report (`results.md`, `RESULTS_<topic>.md`) are the source of truth. The paper reports the same numbers and cites their source in a `% Provenance:` comment beside them. When a receipt changes or is superseded, update the paper in the same change, and the other way round; the two must never disagree. See the [ML research writing guide](../../ml-research-writing/SKILL.md) § Scientific Rigor, items 1, 10 and 11.

## Worked example: VeriBench's formal-specification-coverage judge (09-30-2026)

The judge was selected by validation Spearman and then tested once on 30 held-out items from 10 tasks:

| Statistic | Value | Reading |
|---|---:|---|
| Spearman ρ [95% task bootstrap] | 0.826 [0.316, 0.966] | Ranks outputs like experts, with a wide interval (10 tasks) |
| Kendall τ-b | 0.698 | About 85% of pairs ordered like the experts |
| Pearson r | 0.858 | Tracks experts along a line |
| ICC(C,1) | 0.852 | High consistency, ignoring offset |
| **ICC(A,1)** | **0.727** | Lower: the level is off |
| Mean absolute error / mean bias | 0.201 / +0.181 | The judge reads about 0.18 above the experts |
| ICC(A,2), for contrast | 0.842 | Overstates agreement; not the right statistic here |

Pearson, Spearman and Kendall alone would have shown a strong judge. Only the absolute-agreement statistics showed that its raw scores run about 0.18 high. The paper therefore claims that the judge's rankings are validated, and reports levels beside a fitted expert-scale mapping with its range limit. Every statistic above was computed from scores already collected; none needed a new call.

## Compact results entry

For a task list, weekly update or chat summary, give the finding, decisive
numbers and denominator or split. Add a second sentence only for a material
limitation, consequence or next test. Include both verified links when available.

```markdown
- **result**: <Finding, decisive numbers and scope>. <Material limitation or consequence>.
- Table: [.md](verified_markdown_report_url), [gdoc](verified_google_doc_url)
```

- Keep the decisive caveat in the summary. Put full tables, 95% intervals,
  resampling units, p-values or `p-val=n/a`, bias, repeat variability,
  source conditions and methods in the reports.
- Reuse [existing reports and Google companions](../../doc-conventions/references/documents.md#trigger-rule-16).
  Preserve access restrictions. Identify missing links. On slides, show the
  conclusion and caveats. Put calculations in notes or an appendix.
- Include a [copy-ready draft](../../reply-format/references/reply-format.md#hard-rule-4) for the collaborator
  in Brando’s voice. Use one or two sentences with the finding and key caveat.
  Get authorization before sending.

<a id="canonical-example-of-a-results-summary-item-brando-10-02-2026"></a>

## Detailed report example (Brando, 10-02-2026)

Use this structure for a full report or appendix. Check all figures and equations
against their sources before reuse.

1. Give the project in bold, the hypothesis as a question and the metric.
2. Describe the baseline and measurement instrument. Report agreement by
   training, validation and test split with sample counts and intervals.
3. Give each new system its own line. Use `x [lo, hi] p-val=Z` and name the
   test, or write `p-val=n/a`. Define mean bias as judge minus human by split.
4. Compare the result with the prespecified threshold. State what the
   instrument cannot establish. Number remarks beneath the relevant item.
5. Give the next step.

Brando’s original example follows.

> 1. **vbv1 (public paper)**. Hypothesis being de-risked: when the models create the trust artifacts (tests & formal specs/unproved thms), are they "correct" i.e. the intended f-specs? Measured via Formal Spec Coverage (FSC with an AI judge, prev TE1/TC) score:
>    - **May Result**: the "unsaturated" FSC coverage reported in May was 0.102 with a ("unvalidated") Claude Sonnet 4.6. The r=0.7 codex isotonic judge that was validated to humans was not used to score unfortunately.
>      1. remark: Amy's detected sorry bug did not affect old FSC coverage: the FSC judge seems proof-invariant (shift +0.002 [-0.021, +0.027], p-val=1.00, Wilcoxon).
>    - **New Judge**: GPT-6 Sol + Claude Opus 5.5 ensemble with human's rating instructions, validated/correlated against human ratings on the test split (30 rated candidate files, 10 problems = 3x10).
>      1. Train (n=30=3x10): Spearman 0.64 [0.25, 0.91], Pearson 0.66 [0.16, 0.92], ICC(A,1) 0.64 [0.14, 0.89]. 95% task-bootstrap CIs
>      2. Val (n=15=3x5, used to select the judge): Spearman 0.87 [0.70, 1.00] (0.88 with ties preserved), Pearson 0.86 [0.77, 1.00], ICC(A,1) 0.82 [0.48, 0.92]
>      3. Test (n=30=3x10): Spearman 0.83 [0.32, 0.97], Pearson 0.86 [0.71, 0.94], ICC(A,1) 0.73 [0.39, 0.89], repeat SD 0.02; p-val=n/a (the pre-registered gate was the CI lower bound, not a test)
>    - **New Sept Results** (fixed setting: agents must attempt every proof, sorry earns zero in IC_proofs):
>      1. Claude Code (Opus 5) FSC 0.956 [0.946, 0.964],
>      2. Codex (GPT-5.6 Sol) 0.897 [0.881, 0.913];
>      3. tests-pass and theorems-proved 0.98 to 1.00; overall SCSC 0.970 vs 0.963, a tie (difference +0.007 [-0.003, +0.015], p-val=0.15, paired task bootstrap). CIs are task bootstraps (10,000 draws) over this one run.
>    - **Saturated?** Arguably yes on the judge's scale (both FSC CIs lie above the 0.8 line, one-sided p-val<0.025); but this judge has not been shown to generalize to unseen agents or at least be trustworthy/validated on frontier models (the two above being reported)
>      1. remarks: the judge has a mean bias (= judge - human) of +0.18 on the test split (means 0.65 vs 0.47) and +0.10 on the val split, so it's more lenient than our human pool.
>    - **Next step**: A fresh human rating round on 2026 agents (Claude Code + Fable 5.1, Codex + GPT-6 Astra, Qwen 3.8 Max) needed cuz the judge hasn't been shown to work on that case formally or generalize (either minimum for paper but generalize would be nicer).

A multi-item summary ends with one `TLDR:` line holding one clause per item, in Brando's words for this one: "TLDR: (1) vbv1 seems saturated by the new frontier models (Opus 5, GPT-5.6 Sol) on the formal spec/unproved thm (FSC) metric, but to be sure we need a judge that is trustworthy on such outputs (which we don't have yet); (2) vbv2 is too small to call (7 harder tasks built, 0 accepted yet), and most of its 'low coverage' was the old judge; (3) certjudge: the label-free index predicts judge-human agreement on held-out judges (Spearman 0.56), the paper's old index doesn't, and every judge can be test-stuffed."

Sources for the numbers: VeriBench `experiments/100_karpathy_recipe_tc_judge_search_human_train_val_test/results/ensembles/{train,val,test}_H2_sol_plus_H2_opus.json`, `experiments/102_rescore_vbv1_paper_fsc_with_validated_judge_rewrite_tmlr_icml/results.md`, `experiments/105_fsc_judge_proof_invariance_same_statements_with_vs_without_proofs/results.md`.

## Short form: answering a question bullet in Brando's own doc (Brando, 10-15-2026)

The detailed shape above is for a full report or appendix; compact entries follow the short format above. Inside **his own Google Doc** — "Vals AI Brando's Weekly Updates" and its successors — he instead writes a question bullet ("Expt3: what are the results from the ... experiment?") and leaves an empty `results:` sub-bullet for an agent to fill. Fill that one in the short form, which is the doc's existing house style, not the long one:

- `results: <1-2 sentences>` — the verdict and the numbers that carry it, nothing else. Lead with what actually answers his question, and if a number of his looks good but the experiment still failed, say which part passed and which part failed in the same sentence; he has asked "why did you consider it a failure then?" about exactly this.
- `Table: .md, gdoc` — a sibling bullet at the same nesting level, two words, each hyperlinked: `.md` to a **purpose-built one-page results file** in the experiment's canonical folder on GitHub, `gdoc` to a Google Doc holding the same content with its tables. One page, not a pointer into three result files: write `<TOPIC>_RESULTS_<MM-DD-YYYY>.md` next to them and link that.

Brando's own reference pair, which the format comes from (his Exp1 bullet, 10-15-2026): `result: SCSCv-6 = SCSCv-3 × RC is stricter but not more discriminative on VBV1: lowers every agent by 3-7% (RC 0.926-0.935 frontier, 0.944-0.969 single-call) and only swaps the top two single-call models, because gold tests and PBTs pass almost everywhere and only the gold theorems bite (RC_fspecs 0.78-0.91). Its job is VBV2.` followed by `Table: .md, gdoc`.

Practical notes. The doc is his, so Trigger Rule 56 still governs *when* to edit it; this rule governs *what shape* the answer takes once he asks. Google Docs `batchUpdate` indices go stale while he is typing, so always pass `writeControl.requiredRevisionId` from the read that produced the index — a rejected write is cheap, a write at a stale index in a million-character doc is not. The `gdoc` gets "Anyone with the link" at creation (Trigger Rule 68), or the link is useless to the Vals readers the doc is for. **Why:** Brando, 10-15-2026: "ideally the results bullet point format is 1-2 sentences with a link to the .md and gdoc with all the details, tables etc."

exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/verify35.py; PYTHONDONTWRITEBYTECODE=1 python3 experiments/32_main_hypothesis_pooled_verdict_start_13Dec2026/verify32_per_width.py; PYTHONDONTWRITEBYTECODE=1 python3 paper_latex_and_notes/icml2027/verify_numbers.py' in /Users/brandomiranda/the-difficulty-confound
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/tests/test_g6a_lean_identity.py experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/test_exp35.py -q' in /Users/brandomiranda/the-difficulty-confound
exec
/bin/zsh -lc "rg -n 'manual_seed|training_ids|def make|AdamW|warmup|random.default_rng|class Addition|def build' experiments/archive/06_*/expt_v1/*.py experiments/archive/11_*/expt_v1/*.py; rg --files experiments/13_* experiments/22b_* experiments/24_* experiments/25_* experiments/26_* experiments/27_* experiments/28_* experiments/29_* experiments/31_* | rg '(summary|gates|bootstrap|regrade|audit|config|results).*json"'$'"' " in /Users/brandomiranda/the-difficulty-confound
 succeeded in 208ms:
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/run.py:43:    rng = np.random.default_rng(c['split_seed'])
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/run.py:60:def training_ids(c, pools, seed, q):
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/run.py:61:    rng = np.random.default_rng(seed)
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/run.py:70:    return np.random.default_rng(seed + 1000).permutation(chosen)
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/run.py:88:            ids = training_ids(c, pools, seed, q)
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/run.py:132:    opt = torch.optim.AdamW(net.parameters(), lr=c['learning_rate'], weight_decay=c['weight_decay'])
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/run.py:160:    trains = {q: training_ids(c, pools, seed, q) for q in mixtures}
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/run.py:175:        torch.manual_seed(seed)
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/run.py:177:        advance(net, x, y, trains[0.5], c, torch.Generator().manual_seed(seed + 20000), c['warmup_steps'])
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/run.py:241:                torch.Generator().manual_seed(seed + 10000),
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/analyze.py:30:    return np.random.default_rng(c['analysis_seed']).integers(0, len(c['seeds']), (c['bootstrap_draws'], len(c['seeds'])))
experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/transformer.py:47:class AdditionTransformer(nn.Module):
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/addition.py:78:    rng = np.random.default_rng(config['split_seed'])
experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/addition.py:78:    rng = np.random.default_rng(config['split_seed'])
experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/analyze.py:40:    return np.random.default_rng(c['analysis_seed']).integers(0, len(c['seeds']), (c['bootstrap_draws'], len(c['seeds'])))
experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/verify.py:9:from run import check, dataset, training_ids, evaluate
experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/verify.py:41:            assert np.array_equal(st[f'q{q:.2f}'], training_ids(c, pools, s, q))
experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/test_laws.py:9:rng = np.random.default_rng(95)
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/test_laws.py:9:rng = np.random.default_rng(96)
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/verify.py:9:from run import check, dataset, training_ids, evaluate
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/verify.py:42:            assert np.array_equal(st[f'q{q:.2f}'], training_ids(c, pools, s, q))
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/verify.py:103:    draws = np.random.default_rng(c['analysis_seed']).integers(0, 8, (c['bootstrap_draws'], 8))
experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/run.py:45:    rng = np.random.default_rng(c['split_seed'])
experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/run.py:62:def training_ids(c, pools, seed, q):
experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/run.py:63:    rng = np.random.default_rng(seed)
experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/run.py:71:    return np.random.default_rng(seed + 1000).permutation(chosen)
experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/run.py:89:            ids = training_ids(c, pools, seed, q)
experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/run.py:134:    opt = torch.optim.AdamW(net.parameters(), lr=c['learning_rate'], weight_decay=c['weight_decay'])
experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/run.py:189:    trains = {q: training_ids(c, pools, seed, q) for q in mixtures}
experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/run.py:209:            torch.manual_seed(seed)
experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/run.py:220:                torch.Generator().manual_seed(seed + int(round(q_pre * 1000)) + 20000),
experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/run.py:305:                torch.Generator().manual_seed(seed + 10000),
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/independent_recompute/recompute_results.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c3000_g1-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c300_g0-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c3000_g0-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c300_g2-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c100_g1-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c1000_g2-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c300_g2-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c1000_g1-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c1000_g2-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c1000_g0-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c300_g0-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c0_g1-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c300_g0-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c0_g1-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c1000_g0-1.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c1000_g0-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c300_g2-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c100_g1-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c1000_g3-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c1000_g0-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c300_groups.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c3000_g0-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c300_g0-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c3000_g2-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c3000_g1-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c1000_g0-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c300_g2-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c0_g3-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c100_g0-1.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c1000_g1-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c0_g0-1.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c1000_g0-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c100_g3-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c300_g0-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c300_g0-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c3000_g1-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c3000_g2-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c300_g0-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/data_check.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c0_groups.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c300_g2-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c3000_g3-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c3000_g0-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c3000_g0-1.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c300_g0-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c0_g1-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c300_g0-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c1000_g2-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c1000_g1-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c300_g2-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c1000_g2-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c100_g1-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c300_groups.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c1000_g0-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c300_g0-1.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c300_g1-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c1000_g1-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c1000_g3-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c1000_g0-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c3000_groups.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c0_g0-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c100_g0-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c300_g3-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c1000_g0-1.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c3000_g2-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c3000_g1-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c1000_groups.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c3000_g0-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c300_g1-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c300_g1-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c3000_g0-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c300_groups.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c3000_g1-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c0_g2-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c1000_g1-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c1000_g2-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c100_g0-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c300_g3-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c0_g0-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c300_g0-1.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c300_g1-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c1000_g1-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c100_g2-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c3000_g0-1.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c3000_g3-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c3000_g0-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c300_g1-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c300_g1-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c100_g2-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c1000_g1-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c1000_groups.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c1000_g0-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c300_g1-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c1000_g2-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c1000_g1-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c0_g2-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c3000_groups.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c1000_g1-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c100_g0-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c1000_g3-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c0_g0-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c1000_g0-1.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c300_g1-2.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c1000_g0-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D3_c100_groups.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c300_g1-3.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c1000_groups.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c300_g0-1.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c300_g3-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D1_c3000_g1-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/D2_c3000_g2-4.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e3/e3_results.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e2/e2_final.json
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e2/cells.json
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/checkpoint_sha256.json
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/shards.json
experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/expt_v1/results_frozen/results.json
experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/expt_v1/results/recompute28.json
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/tasks.json
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/verify_log.json
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/analysis.json
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/gates.json
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/manifest.json
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/acceptance_log.json
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/mixes.json
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/pilot_selection.json
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/posterior16.json
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/config.json
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results_check.json
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/checkpoint_sha256.json
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/shards.json
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/tasks.json
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/verify_log.json
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/analysis.json
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/gates.json
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/manifest.json
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/acceptance_log.json
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/mixes.json
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/pilot_selection.json
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/posterior16.json
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/config.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k8_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k4_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k0_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k7_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k3_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k2_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k6_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k1_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k5_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k9_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k7_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k3_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k4_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k0_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k8_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k9_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k1_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k5_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k2_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k6_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k9_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k5_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k1_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k6_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k2_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k3_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k7_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k0_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k4_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k8_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k6_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k2_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k5_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k1_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k9_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k8_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k0_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k4_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k3_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k7_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/analysis.json
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results_check.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k9_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k1_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k5_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k2_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k6_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k7_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k3_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k4_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k0_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k8_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k2_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k6_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k1_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k5_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k9_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k8_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k4_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k0_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k7_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k3_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k8_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k0_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k4_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k3_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k7_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k6_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k2_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k5_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k1_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k9_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k3_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k7_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k0_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k4_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k8_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k9_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k5_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k1_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k6_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k2_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/structure.json
experiments/27_exp25_step_law_and_lr_edge_reanalysis_start_01Dec2026/expt_v1/results/summary27.json
experiments/22b_vision_longer_more_splits/expt_v1/results/feat/feat_cifar10_vit.json
experiments/22b_vision_longer_more_splits/expt_v1/config.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/replay_vis_real_k0_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/feat/feat_cifar10_vit.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/analysis.json
experiments/24_similarity_alignment_complexity/expt_v1/results_check.json
experiments/24_similarity_alignment_complexity/expt_v1/config.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/structure.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k3_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k7_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k0_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k4_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k8_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k6_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k2_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k5_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k1_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k9_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k8_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k0_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k4_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k3_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k7_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k5_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k2_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k6_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k9_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k5_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k1_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k6_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k2_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k0_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k8_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k9_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k1_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k3_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k4_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k7_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k9_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k8_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k4_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k0_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k7_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k3_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k2_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k6_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k1_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k5_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k1_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k6_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k2_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k9_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k5_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k8_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k9_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k1_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k5_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k2_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k6_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k7_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k3_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k4_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k0_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k8_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k2_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k6_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k1_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k5_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k9_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k8_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k4_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k0_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k7_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k3_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k8_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k0_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k4_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k3_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k7_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k6_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k2_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k5_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k1_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k9_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k3_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k7_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k0_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k4_p1_s23202.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_check_small.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/fits.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n032_t1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n032_t2_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n032_t1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n032_t1_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n032_t2_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n032_t1_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n032_t2_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n016_t1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n016_t2_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n016_t1_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n004_t2_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n008_t2_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n016_t1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n016_t2_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n004_t1_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n008_t1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n004_t1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n008_t2_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n008_t1_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n008_t2_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n004_t2_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n004_t1_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n016_t2_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n004_t1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n004_t2_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n016_t1_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n032_t1_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n032_t2_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n032_t1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n008_t2_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n004_t1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n004_t2_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n016_t1_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n016_t1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n016_t2_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n004_t1_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n016_t2_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n016_t1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n008_t1_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n016_t2_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n016_t1_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n004_t2_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n008_t2_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n004_t2_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n008_t1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n004_t1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n008_t2_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n008_t1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n008_t1_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n008_t2_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n004_t2_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n004_t1_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n016_t2_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n032_t1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n032_t2_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n032_t1_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n032_t2_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n032_t2_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n004_t2_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n008_t2_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n008_t1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n016_t2_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n008_t1_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n032_t2_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n008_t1_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n008_t2_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n004_t1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n004_t2_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n016_t1_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n008_t2_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n008_t1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n004_t1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n004_t2_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n008_t2_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n008_t2_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n008_t1_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n016_t1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n016_t2_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n004_t1_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n016_t1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n016_t2_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n032_t1_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n032_t2_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n032_t1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n032_t2_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n032_t1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n008_t2_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n016_t1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n008_t1_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n008_t2_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n004_t1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n032_t1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n032_t2_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n032_t1_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n032_t1_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n032_t2_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n032_t2_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n032_t1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n032_t2_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n004_t1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n004_t2_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n016_t1_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n008_t2_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n008_t1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n004_t2_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n004_t1_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n016_t2_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n004_t2_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n008_t2_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n008_t1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n008_t1_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n016_t1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n016_t2_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13101_hmm_n004_t1_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n016_t2_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n016_t1_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13202_hmm_n004_t2_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13404_hmm_n016_t2_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n032_t1_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n032_t2_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n032_t2_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n016_t2_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n016_t1_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n004_t2_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n004_t2_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n004_t1_0.15.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n016_t2_1.00.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/runs/13303_hmm_n008_t1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/tasks.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/verify_log.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/analysis.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/gates.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/manifest.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/acceptance_log.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/mixes.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/posterior16.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/small/run_state.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/checkpoint_sha256.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/fits.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/shards.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/tasks.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/verify_log.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/analysis.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/gates.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/manifest.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/verify_log_skampere1.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/acceptance_log.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/mixes.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/posterior16.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_check_gpu.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/config.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_pilot/runs/13909_hmm_n004_p1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_pilot/runs/13909_hmm_n016_p1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_pilot/runs/13909_hmm_n032_p1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_pilot/runs/13909_hmm_n008_p1_0.40.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_pilot/runs/13909_hmm_n032_p1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_pilot/runs/13909_hmm_n016_p1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_pilot/runs/13909_hmm_n004_p1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_pilot/runs/13909_hmm_n008_p1_0.05.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_pilot/tasks.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_pilot/acceptance_log.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_pilot/mixes.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_pilot/posterior16.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results_pilot/run_state.json
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/pilot_summary.json
experiments/24_similarity_alignment_complexity/expt_v1/results/checkpoint_sha256.json
experiments/24_similarity_alignment_complexity/expt_v1/results/shards.json
experiments/24_similarity_alignment_complexity/expt_v1/results/acceptance_log.json
experiments/24_similarity_alignment_complexity/expt_v1/results/mixes.json
experiments/24_similarity_alignment_complexity/expt_v1/results/posterior16.json
experiments/24_similarity_alignment_complexity/expt_v1/results/analysis.json
experiments/24_similarity_alignment_complexity/expt_v1/results/gates.json
experiments/24_similarity_alignment_complexity/expt_v1/results/manifest.json
experiments/24_similarity_alignment_complexity/expt_v1/results/tasks.json
experiments/24_similarity_alignment_complexity/expt_v1/results/verify_log.json
experiments/24_similarity_alignment_complexity/expt_v1/results/task2vec.json
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/checkpoint_sha256.json
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/shards.json
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/posterior16.json
experiments/25_alpha_elasticity_diagnosis/expt_v1/config.json
experiments/25_alpha_elasticity_diagnosis/expt_v1/results_check.json
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/gates.json
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/manifest.json
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/acceptance_log.json
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/mixes.json
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/verify_log.json
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/analysis.json
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/tasks.json

 succeeded in 478ms:
Verified 125 (arm, width, step) cells to 1e-9 and all peak steps.
VERIFY35 PASS
Study 03 e_low                       : 5/5 widths > 0 (min=2.30 pp at w=256)
Study 03 e_high                      : 5/5 widths > 0 (min=1.46 pp at w=256)
Study 04 e_low                       : 5/5 widths > 0 (min=0.55 pp at w=384)
Study 04 e_high                      : 5/5 widths > 0 (min=0.24 pp at w=384)
Study 05 e_low                       : 5/5 widths > 0 (min=7.04 pp at w=384)
Study 05 e_high                      : 5/5 widths > 0 (min=7.51 pp at w=384)
Study 06 e_low                       : 5/5 widths > 0 (min=7.02 pp at w=384)
Study 06 e_high                      : 5/5 widths > 0 (min=3.12 pp at w=384)
Study 06 pure_single_vs_double_low   : 5/5 widths > 0 (min=7.04 pp at w=384)
Study 06 pure_double_vs_single_high  : 5/5 widths > 0 (min=3.01 pp at w=384)
Checked 10 contrasts across 5 widths each (50 width-mean cells): all > 0.
VERIFY_PER_WIDTH PASS
PDF pages=6, References start on page=5, anonymity_checks=OK
VERIFY_NUMBERS PASS (19/19 checks OK, ZERO_ANONYMITY_HITS)

 exited 1 in 3165ms:
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/pytest/__main__.py", line 9, in <module>
    raise SystemExit(pytest.console_main())
                     ^^^^^^^^^^^^^^^^^^^^^
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/_pytest/config/__init__.py", line 223, in console_main
    code = main()
           ^^^^^^
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/_pytest/config/__init__.py", line 193, in main
    config = _prepareconfig(new_args, plugins)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/_pytest/config/__init__.py", line 361, in _prepareconfig
    config: Config = pluginmanager.hook.pytest_cmdline_parse(
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/pluggy/_hooks.py", line 512, in __call__
    return self._hookexec(self.name, self._hookimpls.copy(), kwargs, firstresult)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/pluggy/_manager.py", line 120, in _hookexec
    return self._inner_hookexec(hook_name, methods, kwargs, firstresult)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/pluggy/_callers.py", line 167, in _multicall
    raise exception
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/pluggy/_callers.py", line 139, in _multicall
    teardown.throw(exception)
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/_pytest/helpconfig.py", line 124, in pytest_cmdline_parse
    config = yield
             ^^^^^
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/pluggy/_callers.py", line 121, in _multicall
    res = hook_impl.function(*args)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/_pytest/config/__init__.py", line 1192, in pytest_cmdline_parse
    self.parse(args)
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/_pytest/config/__init__.py", line 1562, in parse
    self.hook.pytest_load_initial_conftests(
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/pluggy/_hooks.py", line 512, in __call__
    return self._hookexec(self.name, self._hookimpls.copy(), kwargs, firstresult)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/pluggy/_manager.py", line 120, in _hookexec
    return self._inner_hookexec(hook_name, methods, kwargs, firstresult)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/pluggy/_callers.py", line 167, in _multicall
    raise exception
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/pluggy/_callers.py", line 139, in _multicall
    teardown.throw(exception)
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/_pytest/warnings.py", line 128, in pytest_load_initial_conftests
    return (yield)
            ^^^^^
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/pluggy/_callers.py", line 116, in _multicall
    next(function_gen)  # first yield
    ^^^^^^^^^^^^^^^^^^
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/_pytest/capture.py", line 170, in pytest_load_initial_conftests
    capman.start_global_capturing()
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/_pytest/capture.py", line 773, in start_global_capturing
    self._global_capturing = _get_multicapture(self._method)
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/_pytest/capture.py", line 714, in _get_multicapture
    return MultiCapture(in_=FDCapture(0), out=FDCapture(1), err=FDCapture(2))
                                              ^^^^^^^^^^^^
  File "/Users/brandomiranda/uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/_pytest/capture.py", line 493, in __init__
    TemporaryFile(buffering=0),
    ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Library/Frameworks/Python.framework/Versions/3.11/lib/python3.11/tempfile.py", line 611, in TemporaryFile
    prefix, suffix, dir, output_type = _sanitize_params(prefix, suffix, dir)
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Library/Frameworks/Python.framework/Versions/3.11/lib/python3.11/tempfile.py", line 126, in _sanitize_params
    dir = gettempdir()
          ^^^^^^^^^^^^
  File "/Library/Frameworks/Python.framework/Versions/3.11/lib/python3.11/tempfile.py", line 299, in gettempdir
    return _os.fsdecode(_gettempdir())
                        ^^^^^^^^^^^^^
  File "/Library/Frameworks/Python.framework/Versions/3.11/lib/python3.11/tempfile.py", line 292, in _gettempdir
    tempdir = _get_default_tempdir()
              ^^^^^^^^^^^^^^^^^^^^^^
  File "/Library/Frameworks/Python.framework/Versions/3.11/lib/python3.11/tempfile.py", line 223, in _get_default_tempdir
    raise FileNotFoundError(_errno.ENOENT,
FileNotFoundError: [Errno 2] No usable temporary directory found in ['/var/folders/ym/nmb6wx4n4g1c61lp9hwx4h4c0000gn/T/', '/tmp', '/var/tmp', '/usr/tmp', '/Users/brandomiranda/the-difficulty-confound']

codex
The existing checks pass, but `verify35.py` checks per-width means and peak steps only; it does not verify the pooled confidence intervals or gate decisions. I’ll recompute those independently. I also found that Experiment 35 changes the minibatch seeds, so its differences from the earlier studies cannot be attributed solely to hardware.
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'
from pathlib import Path
import json,csv,hashlib, numpy as np
from scipy.stats import spearmanr
p=next(Path('experiments').glob('35_*')); s=json.loads((p/'summary35.json').read_text()); rows=list(csv.DictReader((p/'results_by_arm_width_step.csv').open())); ix=np.random.default_rng(20261225).integers(8,size=(20000,8)); ncheck=0; err=[]
def chk(label,a,b):
 global ncheck
 ncheck+=1
 if isinstance(a,(list,tuple)):
  if not np.allclose(a,b,rtol=0,atol=1e-9): err.append((label,a,b))
 elif isinstance(a,(float,int)) and not isinstance(a,bool):
  if abs(a-b)>1e-9: err.append((label,a,b))
 elif a"'!=b: err.append((label,a,b))
def ci(v):return [float(np.mean(v)),*np.percentile(np.asarray(v)[ix].mean(1),[2.5,97.5]).tolist()]
for arm in ['"'A','B']:
 raw=list(r for f in sorted((p/'raw').glob('arm'+arm+'*.csv')) for r in csv.DictReader(f.open())); seeds=sorted(set(int(r['seed']) for r in raw)); widths=[32,64,96,128,384]; steps=sorted(set(int(r['step']) for r in raw)); d={tuple(float(r[k]) for k in ['seed','width','mixture','step','cell_id']):r for r in raw}
 assert len(raw)==len(d)==8*5*len(steps)*2*4
 assert all(int(r['n'])==720 and 0<=int(r['correct'])<=720 and np.isfinite(float(r['mean_bits'])) for r in raw)
 vals=np.empty((8,5,len(steps),4)); acc=np.empty_like(vals)
 for si,seed in enumerate(seeds):
  for wi,w in enumerate(widths):
   for ti,t in enumerate(steps):
    m=[]
    for q in [.1,.9]:
     c=[d[seed,w,q,t,j] for j in [1,2,3]]
     ai=(int(c[0]['correct'])+int(c[1]['correct']))/14.4; at=int(c[2]['correct'])/7.2; bi=(float(c[0]['mean_bits'])+float(c[1]['mean_bits']))/2; bt=float(c[2]['mean_bits']);m.append([ai,at,bi,bt])
    l,h=m; vals[si,wi,ti]=[l[0]-l[1],h[1]-h[0],l[3]-l[2],h[2]-h[3]];acc[si,wi,ti]=[l[0],l[1],h[1],h[0]]
 metrics=['pure_low','pure_high','bits_low','bits_high']; peaks=[]
 for wi,w in enumerate(widths):
  passing=[]
  for ti,t in enumerate(steps):
   row=next(r for r in rows if r['arm']==arm and int(r['width'])==w and int(r['step'])==t)
   cs=[ci(vals[:,wi,ti,k]) for k in range(4)]; gate=all(c[0]>=10 and c[1]>0 for c in cs[:2]);
   if gate:passing.append(t)
   for k,name in enumerate(metrics):chk((arm,w,t,name),[float(row[name+x]) for x in ['', '_lo','_hi']],cs[k])
   for k,name in enumerate(['acc_lo_iso','acc_lo_two','acc_hi_two','acc_hi_iso']):chk((arm,w,t,name),float(row[name]),float(acc[:,wi,ti,k].mean()))
   chk((arm,w,t,'gate'),row['gate_pass']=='True',gate)
  best=int(np.argmax(vals[:,wi,:,:2].mean((0,2))));peaks.append(steps[best]);pi=s['arms'][arm]['peak_info'][str(w)]
  chk('peak',pi['peak_step'],steps[best]);chk('pass steps',pi['passing_steps'],passing);chk('peak align',pi['align_pp'],float(vals[:,wi,best,:2].mean()))
  for k,name in enumerate(metrics[:2]):chk('peak CI',pi[name],ci(vals[:,wi,best,k]))
 for ti,t in enumerate(steps):
  pool=s['arms'][arm]['pooled_by_step'][str(t)]; cs=[ci(vals[:,:,ti,k].mean(1)) for k in range(4)];pos=bool(np.all(vals[:,:,ti,:2].mean(0)>0));gate=pos and all(c[0]>=10 and c[1]>0 for c in cs[:2])
  for k,name in enumerate(metrics):chk(('pool',arm,t,name),pool[name],cs[k])
  chk('pooled_gate',pool['pooled_gate_pass'],gate);chk('pos_all',pool['positive_all_widths'],pos);chk('align',pool['align_pp'],float(vals[:,:,ti,:2].mean()))
 chk('rho',s['arms'][arm]['spearman_width_vs_peak_step'],float(spearmanr(widths,peaks).statistic))
 assert all(x>=y for x,y in zip(peaks,peaks[1:]))
 if arm=='A':chk('paired decline',s['arms'][arm]['align_3000_minus_15000'],ci(vals[:,:,steps.index(3000),:2].mean((1,2))-vals[:,:,-1,:2].mean((1,2))))
 print(arm,'raw rows',len(raw),'peaks',peaks,'final pooled',s['arms'][arm]['pooled_by_step'][str(steps[-1])])
print('INDEPENDENT CHECKS',ncheck,'mismatches',err)
for n in [31,32,34,35]:
 p=next(Path('experiments').glob(str(n)+'_*')); m=json.loads((p/'ARTIFACT_SHA256.json').read_text());print('manifest',n,'type',type(m).__name__,'entries',len(m));
 if all(isinstance(v,str) for v in m.values()):
  missing=[];bad=[]
  for name,digest in m.items():
   f=p/name
   if not f.exists():missing.append(name)
   elif hashlib.sha256(f.read_bytes()).hexdigest()"'!=digest:bad.append(name)
  print('"'hashes',n,'missing',missing,'mismatch',bad)
 else:print('format keys',list(m)[:4])
PY" in /Users/brandomiranda/the-difficulty-confound
 exited 1 in 76ms:
zsh:1: can't create temp file for here document: operation not permitted

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'from pathlib import Path
import json,csv,hashlib, numpy as np
from scipy.stats import spearmanr
p=next(Path('\\''experiments'\\'').glob('\\''35_*'\\'')); s=json.loads((p/'\\''summary35.json'\\'').read_text()); rows=list(csv.DictReader((p/'\\''results_by_arm_width_step.csv'\\'').open())); ix=np.random.default_rng(20261225).integers(8,size=(20000,8)); ncheck=0; err=[]
def chk(label,a,b):
 global ncheck
 ncheck+=1
 if isinstance(a,(list,tuple)):
  if not np.allclose(a,b,rtol=0,atol=1e-9): err.append((label,a,b))
 elif isinstance(a,(float,int)) and not isinstance(a,bool):
  if abs(a-b)>1e-9: err.append((label,a,b))
 elif a"'!=b: err.append((label,a,b))
def ci(v):return [float(np.mean(v)),*np.percentile(np.asarray(v)[ix].mean(1),[2.5,97.5]).tolist()]
for arm in ['"'\\''A'\\'','\\''B'\\'']:
 raw=list(r for f in sorted((p/'\\''raw'\\'').glob('\\''arm'\\''+arm+'\\''*.csv'\\'')) for r in csv.DictReader(f.open())); seeds=sorted(set(int(r['\\''seed'\\'']) for r in raw)); widths=[32,64,96,128,384]; steps=sorted(set(int(r['\\''step'\\'']) for r in raw)); d={tuple(float(r[k]) for k in ['\\''seed'\\'','\\''width'\\'','\\''mixture'\\'','\\''step'\\'','\\''cell_id'\\'']):r for r in raw}
 assert len(raw)==len(d)==8*5*len(steps)*2*4
 assert all(int(r['\\''n'\\''])==720 and 0<=int(r['\\''correct'\\''])<=720 and np.isfinite(float(r['\\''mean_bits'\\''])) for r in raw)
 vals=np.empty((8,5,len(steps),4)); acc=np.empty_like(vals)
 for si,seed in enumerate(seeds):
  for wi,w in enumerate(widths):
   for ti,t in enumerate(steps):
    m=[]
    for q in [.1,.9]:
     c=[d[seed,w,q,t,j] for j in [1,2,3]]
     ai=(int(c[0]['\\''correct'\\''])+int(c[1]['\\''correct'\\'']))/14.4; at=int(c[2]['\\''correct'\\''])/7.2; bi=(float(c[0]['\\''mean_bits'\\''])+float(c[1]['\\''mean_bits'\\'']))/2; bt=float(c[2]['\\''mean_bits'\\'']);m.append([ai,at,bi,bt])
    l,h=m; vals[si,wi,ti]=[l[0]-l[1],h[1]-h[0],l[3]-l[2],h[2]-h[3]];acc[si,wi,ti]=[l[0],l[1],h[1],h[0]]
 metrics=['\\''pure_low'\\'','\\''pure_high'\\'','\\''bits_low'\\'','\\''bits_high'\\'']; peaks=[]
 for wi,w in enumerate(widths):
  passing=[]
  for ti,t in enumerate(steps):
   row=next(r for r in rows if r['\\''arm'\\'']==arm and int(r['\\''width'\\''])==w and int(r['\\''step'\\''])==t)
   cs=[ci(vals[:,wi,ti,k]) for k in range(4)]; gate=all(c[0]>=10 and c[1]>0 for c in cs[:2])
   if gate:passing.append(t)
   for k,name in enumerate(metrics):chk((arm,w,t,name),[float(row[name+x]) for x in ['\\'''\\'', '\\''_lo'\\'','\\''_hi'\\'']],cs[k])
   for k,name in enumerate(['\\''acc_lo_iso'\\'','\\''acc_lo_two'\\'','\\''acc_hi_two'\\'','\\''acc_hi_iso'\\'']):chk((arm,w,t,name),float(row[name]),float(acc[:,wi,ti,k].mean()))
   chk((arm,w,t,'\\''gate'\\''),row['\\''gate_pass'\\'']=='\\''True'\\'',gate)
  best=int(np.argmax(vals[:,wi,:,:2].mean((0,2))));peaks.append(steps[best]);pi=s['\\''arms'\\''][arm]['\\''peak_info'\\''][str(w)]
  chk('\\''peak'\\'',pi['\\''peak_step'\\''],steps[best]);chk('\\''pass steps'\\'',pi['\\''passing_steps'\\''],passing);chk('\\''peak align'\\'',pi['\\''align_pp'\\''],float(vals[:,wi,best,:2].mean()))
  for k,name in enumerate(metrics[:2]):chk('\\''peak CI'\\'',pi[name],ci(vals[:,wi,best,k]))
 for ti,t in enumerate(steps):
  pool=s['\\''arms'\\''][arm]['\\''pooled_by_step'\\''][str(t)]; cs=[ci(vals[:,:,ti,k].mean(1)) for k in range(4)];pos=bool(np.all(vals[:,:,ti,:2].mean(0)>0));gate=pos and all(c[0]>=10 and c[1]>0 for c in cs[:2])
  for k,name in enumerate(metrics):chk(('\\''pool'\\'',arm,t,name),pool[name],cs[k])
  chk('\\''pooled_gate'\\'',pool['\\''pooled_gate_pass'\\''],gate);chk('\\''pos_all'\\'',pool['\\''positive_all_widths'\\''],pos);chk('\\''align'\\'',pool['\\''align_pp'\\''],float(vals[:,:,ti,:2].mean()))
 chk('\\''rho'\\'',s['\\''arms'\\''][arm]['\\''spearman_width_vs_peak_step'\\''],float(spearmanr(widths,peaks).statistic))
 assert all(x>=y for x,y in zip(peaks,peaks[1:]))
 if arm=='\\''A'\\'':chk('\\''paired decline'\\'',s['\\''arms'\\''][arm]['\\''align_3000_minus_15000'\\''],ci(vals[:,:,steps.index(3000),:2].mean((1,2))-vals[:,:,-1,:2].mean((1,2))))
 print(arm,'\\''raw rows'\\'',len(raw),'\\''peaks'\\'',peaks)
print('\\''INDEPENDENT CHECKS'\\'',ncheck,'\\''mismatches'\\'',err)
for n in [31,32,34,35]:
 p=next(Path('\\''experiments'\\'').glob(str(n)+'\\''_*'\\'')); m=json.loads((p/'\\''ARTIFACT_SHA256.json'\\'').read_text());print('\\''manifest'\\'',n,'\\''type'\\'',type(m).__name__,'\\''entries'\\'',len(m))
 if all(isinstance(v,str) for v in m.values()):
  missing=[];bad=[]
  for name,digest in m.items():
   f=p/name
   if not f.exists():missing.append(name)
   elif hashlib.sha256(f.read_bytes()).hexdigest()"'!=digest:bad.append(name)
  print('"'\\''hashes'\\'',n,'\\''missing'\\'',missing,'\\''mismatch'\\'',bad)
 else:print('\\''format keys'\\'',list(m)[:4])
'" in /Users/brandomiranda/the-difficulty-confound
exec
/bin/zsh -lc 'PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -s -p no:cacheprovider experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/tests/test_g6a_lean_identity.py -q' in /Users/brandomiranda/the-difficulty-confound
 succeeded in 1628ms:
A raw rows 4160 peaks [3000, 1500, 1000, 500, 100]
B raw rows 3840 peaks [450, 200, 150, 150, 100]
INDEPENDENT CHECKS 1353 mismatches []
manifest 31 type dict entries 194
hashes 31 missing [] mismatch []
manifest 32 type dict entries 18
hashes 32 missing [] mismatch []
manifest 34 type dict entries 31
hashes 34 missing ['traj34.log'] mismatch []
manifest 35 type dict entries 28
hashes 35 missing [] mismatch []

 succeeded in 520ms:
....
4 passed in 0.01s

exec
/bin/zsh -lc "nl -ba experiments/archive/06_*/expt_v1/run.py | sed -n '125,205p'; nl -ba experiments/archive/11_*/expt_v1/run.py | sed -n '125,150p;200,230p'; cat experiments/archive/10_*/expt_v1/config.json; rg --files experiments/22b_* experiments/28_* experiments/13_*/AT* | rg '\\.(json|csv)"'$'"'; cat experiments/31_*/lean/axioms_output_11Dec2026.txt" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 2639ms:
   125	            .numpy()
   126	            / math.log(2)
   127	        )
   128	    return np.concatenate(preds), np.concatenate(bits)
   129	
   130	
   131	def advance(net, x, y, ids, c, generator, steps, on_step=None):
   132	    opt = torch.optim.AdamW(net.parameters(), lr=c['learning_rate'], weight_decay=c['weight_decay'])
   133	    tx, ty = x[ids], y[ids]
   134	    for step in range(1, steps + 1):
   135	        batch = torch.randint(len(tx), (c['batch_size'],), generator=generator)
   136	        loss = F.cross_entropy(net(tx[batch]).reshape(-1, 10), ty[batch].reshape(-1))
   137	        if not torch.isfinite(loss):
   138	            raise FloatingPointError('Nonfinite training loss')
   139	        opt.zero_grad(set_to_none=True)
   140	        loss.backward()
   141	        opt.step()
   142	        if on_step:
   143	            on_step(step)
   144	
   145	
   146	def run_seed(seed):
   147	    os.environ['OMP_NUM_THREADS'] = '2'
   148	    os.environ['MKL_NUM_THREADS'] = '2'
   149	    c = json.loads((ROOT / 'config.json').read_text())
   150	    out = ROOT / 'results'
   151	    torch.set_num_threads(c['threads'])
   152	    torch.set_num_interop_threads(1)
   153	    torch.use_deterministic_algorithms(True)
   154	    a, b, cell_arr, stratum, answers, pools, splits = dataset(c)
   155	    xd = np.concatenate([digits_of(a, 3), digits_of(b, 3)], 1)
   156	    x = F.one_hot(torch.from_numpy(xd).long(), 10).float().reshape(-1, 60)
   157	    y = torch.from_numpy(digits_of(a + b, 4)).long()
   158	    widths = c['train_widths'] + c['heldout_widths']
   159	    mixtures = c['train_mixtures'] + c['heldout_mixtures']
   160	    trains = {q: training_ids(c, pools, seed, q) for q in mixtures}
   161	    np.savez_compressed(out / f'train_{seed}.npz', **{f'q{q:.2f}': ids for q, ids in trains.items()})
   162	    marginals = []
   163	    for q, ids in trains.items():
   164	        for column in range(6):
   165	            hist = np.bincount(xd[ids, column], minlength=10)
   166	            marginals.extend(
   167	                dict(seed=seed, mixture=q, column=column, digit=d, count=int(hist[d]), n=len(ids)) for d in range(10)
   168	            )
   169	    probes = []
   170	    metrics = {name: [] for name in ('calibration', 'test')}
   171	    cell_metrics = []
   172	    seed_cells = []
   173	    started = time.monotonic()
   174	    for width in widths:
   175	        torch.manual_seed(seed)
   176	        net = model(dict(hidden_width=width))
   177	        advance(net, x, y, trains[0.5], c, torch.Generator().manual_seed(seed + 20000), c['warmup_steps'])
   178	        initial = {n: v.clone() for n, v in net.state_dict().items()}
   179	        torch.save(initial, out / f'warm_{seed}_{width}.pt')
   180	        count = sum(p.numel() for p in net.parameters())
   181	        pred, bits = evaluate(net, x, y, splits['probe'])
   182	        np.savez_compressed(out / f'probe_{seed}_{width}.npz', item_id=splits['probe'], prediction=pred, bits=bits)
   183	        difficulty = {s: float(bits[stratum[splits['probe']] == s].mean()) for s in (1, 2)}
   184	        for s in (1, 2):
   185	            probes.append(dict(seed=seed, width=width, carry_chain=s, starting_bits=difficulty[s], n=720))
   186	        for q in mixtures:
   187	            cell_start = time.monotonic()
   188	            net.load_state_dict(initial)
   189	
   190	            def on_step(step):
   191	                if step not in c['checkpoints']:
   192	                    return
   193	                for name in metrics:
   194	                    ids = splits[name]
   195	                    prediction, loss = evaluate(net, x, y, ids)
   196	                    np.savez_compressed(
   197	                        out / f'{name}_{seed}_{width}_{q:.2f}_{step}.npz',
   198	                        item_id=ids,
   199	                        prediction=prediction,
   200	                        bits=loss,
   201	                    )
   202	                    for s in (1, 2):
   203	                        mask = stratum[ids] == s
   204	                        metrics[name].append(
   205	                            dict(
   125	            .reshape(-1, 4)
   126	            .sum(1)
   127	            .numpy()
   128	            / math.log(2)
   129	        )
   130	    return np.concatenate(preds), np.concatenate(bits)
   131	
   132	
   133	def advance(net, x, y, ids, stratum_ids, cell_ids, c, generator, steps, on_step=None):
   134	    opt = torch.optim.AdamW(net.parameters(), lr=c['learning_rate'], weight_decay=c['weight_decay'])
   135	    tx, ty = x[ids], y[ids]
   136	    s_arr = stratum_ids[ids]
   137	    c_arr = cell_ids[ids]
   138	    cum_s_bits = {1: 0.0, 2: 0.0}
   139	    cum_s_n = {1: 0, 2: 0}
   140	    cum_c_bits = {cid: 0.0 for cid in range(4)}
   141	    cum_c_n = {cid: 0 for cid in range(4)}
   142	    for step in range(1, steps + 1):
   143	        batch = torch.randint(len(tx), (c['batch_size'],), generator=generator)
   144	        logits = net(tx[batch], ty[batch])
   145	        if on_step is not None:
   146	            b_np = batch.numpy()
   147	            item_bits = (
   148	                F.cross_entropy(logits.reshape(-1, 10), ty[batch].reshape(-1), reduction='none')
   149	                .detach()
   150	                .reshape(-1, 4)
   200	    pre_metrics = {name: [] for name in ('calibration', 'test')}
   201	    metrics = {name: [] for name in ('calibration', 'test')}
   202	    cell_metrics = []
   203	    seed_cells = []
   204	    started = time.monotonic()
   205	    q_post = float(c['post_mixture'])
   206	    for width in widths:
   207	        for q_pre in mixtures:
   208	            cell_start = time.monotonic()
   209	            torch.manual_seed(seed)
   210	            net = model(dict(hidden_width=width))
   211	            count = sum(p.numel() for p in net.parameters())
   212	            advance(
   213	                net,
   214	                x,
   215	                y,
   216	                trains[q_pre],
   217	                stratum,
   218	                cell_arr,
   219	                c,
   220	                torch.Generator().manual_seed(seed + int(round(q_pre * 1000)) + 20000),
   221	                c['pretrain_steps'],
   222	            )
   223	            torch.save({n: v.clone() for n, v in net.state_dict().items()}, out / f'warm_{seed}_{width}_{q_pre:.2f}.pt')
   224	            pred_probe, bits_probe = evaluate(net, x, y, splits['probe'])
   225	            np.savez_compressed(
   226	                out / f'probe_{seed}_{width}_{q_pre:.2f}.npz',
   227	                item_id=splits['probe'],
   228	                prediction=pred_probe,
   229	                bits=bits_probe,
   230	            )
{
  "digits": 3,
  "seeds": [
    10101,
    10202,
    10303,
    10404,
    10505,
    10606,
    10707,
    10808
  ],
  "split_seed": 20261031,
  "train_widths": [
    32,
    64,
    128
  ],
  "heldout_widths": [
    96,
    384
  ],
  "train_mixtures": [
    0.1,
    0.5,
    0.9
  ],
  "heldout_mixtures": [
    0.2,
    0.8
  ],
  "post_mixture": 0.5,
  "minimum_pairs_per_answer_cell": 28,
  "train_per_answer": 40,
  "test_per_answer_cell": 4,
  "calibration_per_answer_cell": 2,
  "probe_per_answer_cell": 2,
  "pretrain_steps": 1500,
  "checkpoints": [
    100,
    300,
    1000
  ],
  "batch_size": 256,
  "learning_rate": 0.001,
  "weight_decay": 0.0001,
  "threads": 2,
  "workers": 8,
  "bootstrap_draws": 20000,
  "analysis_seed": 31102026,
  "crossover_min_gap": 0.05,
  "pure_carry_crossover_min_gap": 0.1,
  "predictive_min_relative_rmse_gain": 0.1,
  "retention_min_initial_gap": 0.15,
  "retention_min_recovery_fraction": 0.5,
  "retention_min_target_accuracy": 0.85,
  "retention_max_control_drop": 0.05,
  "max_wall_seconds": 7200,
  "ridge_lambda": 0.01,
  "difficulty_elasticity_max": 1.0
}
experiments/13_ginc_hmm_complexity_vs_alignment/AT1346_censoring_reanalysis/partB_law.json
experiments/13_ginc_hmm_complexity_vs_alignment/AT1346_censoring_reanalysis/partA_E.json
experiments/13_ginc_hmm_complexity_vs_alignment/AT1346_censoring_reanalysis/gpu_all_slice.csv
experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/ARTIFACT_SHA256.json
experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/expt_v1/results_frozen/results.json
experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/expt_v1/results/recompute28.json
experiments/22b_vision_longer_more_splits/expt_v1/data_sha256.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k8_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k4_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k0_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k7_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k3_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k2_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k6_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k1_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k5_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k9_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k7_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k3_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k4_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k0_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k8_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k9_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k1_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k5_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k2_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k6_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k9_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k5_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k1_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k6_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k2_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k3_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k7_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k0_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k4_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k8_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k6_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k2_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k5_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k1_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k9_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k8_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k0_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k4_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k3_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_real/vis_real_k7_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/analysis.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k9_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k1_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k5_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k2_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k6_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k7_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k3_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k4_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k0_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k8_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k2_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k6_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k1_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k5_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k9_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k8_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k4_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k0_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k7_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k3_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k8_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k0_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k4_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k3_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k7_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k6_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k2_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k5_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k1_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k9_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k3_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k7_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k0_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k4_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k8_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k9_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k5_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k1_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k6_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results/vis_shuf/vis_shuf_k2_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results/structure.json
experiments/22b_vision_longer_more_splits/expt_v1/results/feat/feat_cifar10_vit.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/feat/feat_cifar10_vit.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/replay_vis_real_k0_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/config.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/structure.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k9_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k1_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k5_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k2_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k6_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k7_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k3_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k4_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k0_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k8_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k2_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k6_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k1_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k5_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k9_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k4_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k8_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k3_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k4_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k7_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k0_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k6_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k7_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k2_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k3_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k5_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k8_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k1_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k0_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k9_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k3_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/analysis.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k7_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k0_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k4_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k8_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k9_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k5_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k1_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k2_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_shuf/vis_shuf_k6_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k8_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k4_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k0_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k7_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k3_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k2_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k6_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k1_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k5_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k9_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k7_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k3_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k4_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k0_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k8_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k9_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k1_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k5_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k2_p1_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k6_p1_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k9_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k5_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k1_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k6_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k2_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k3_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k7_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k0_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k4_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k8_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k6_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k2_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k5_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k1_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k9_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k8_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k0_p0_s23101.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k4_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k3_p0_s23202.json
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/vis_real/vis_real_k7_p0_s23101.json
'DifficultyInvariance.logit_eq_effDiff' depends on axioms: [propext, Classical.choice, Quot.sound]
'DifficultyInvariance.matLL_depends_only_on_effDiff' depends on axioms: [propext, Classical.choice, Quot.sound]
'DifficultyInvariance.exposure_not_identified' depends on axioms: [propext, Classical.choice, Quot.sound]
'DifficultyInvariance.sig_strictMono' depends on axioms: [propext, Classical.choice, Quot.sound]
'DifficultyInvariance.expectedScore_strictAnti' depends on axioms: [propext, Classical.choice, Quot.sound]
'DifficultyInvariance.scoreFn_strictAnti' depends on axioms: [propext, Classical.choice, Quot.sound]
'DifficultyInvariance.difficulty_order_opposite_to_score' depends on axioms: [propext, Classical.choice, Quot.sound]

exec
/bin/zsh -lc "rg -n 'summary|json|result' experiments/31_*/code/summarize_e3.py; rg --files experiments/31_*/results | rg '(summary|aggregate|e3)' | head -40; cat experiments/35_*/CKPT_exp35.md; rg --files experiments/30_* paper_latex_and_notes/icml2027 | head -40; sed -n '1,150p' README.md" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 547ms:
1:"""Turn e3_results.json into markdown tables.  Usage: python3 summarize_e3.py E3_RESULTS.json OUT.md"""
2:import sys, json
6:    r = json.load(open(src))
10:        s = r["summary"][name]
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e3/e3_tables.md
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e3/e3_results.json
# CKPT: Experiment 35 (Carry-Matched MLP & Causal Transformer Width × Budget Trajectories)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/CKPT_exp35.md>

- **12-25-2026 14:48 CST:** Froze `PROTOCOL.md` at commit `2a2939022ed729f92ecc443ab99a006a307a3669` before any measured run.
- **12-25-2026 14:49 CST:** `run35.py --check-only` and `pytest -q test_exp35.py` passed (`2 passed`).
- **12-25-2026 14:50–15:04 CST:** Ran all 16 seed jobs (8 Arm A + 8 Arm B = 160 trajectories) across 4 free SNAP `mercury2` RTX A4000 GPUs (`0, 3, 4, 5`, PyTorch `2.5.1+cu124`, `/tmp/tdc_exp35`, zero writes to `/lfs/mercury2/0`). Wall time: `13m47s`.
- **12-25-2026 15:05 CST:** Harvested all `16/16` CSVs into `raw/`, removed `/tmp/tdc_exp35` on `mercury2`, verified GPUs `0, 3, 4, 5` back at `1 MiB / 0%` via `nvidia-smi`.
- **12-25-2026 15:05 CST:** `analyze35.py` + `verify35.py` (`VERIFY35 PASS`, 125/125 cells to `1e-9`) + `pytest -q test_exp35.py` (`2 passed`) + `ARTIFACT_SHA256.json` generated and verified. All gates G1–G4 `SUPPORTED`.
paper_latex_and_notes/icml2027/icml2027.bst
paper_latex_and_notes/icml2027/_build/00_main.pdf
paper_latex_and_notes/icml2027/_build/00_main.bbl
paper_latex_and_notes/icml2027/_build/00_main.out
paper_latex_and_notes/icml2027/_build/00_main.aux
paper_latex_and_notes/icml2027/_build/00_main.fdb_latexmk
paper_latex_and_notes/icml2027/_build/00_main.fls
paper_latex_and_notes/icml2027/_build/00_main.blg
paper_latex_and_notes/icml2027/algorithmic.sty
paper_latex_and_notes/icml2027/build.sh
paper_latex_and_notes/icml2027/00_main.tex
paper_latex_and_notes/icml2027/algorithm.sty
paper_latex_and_notes/icml2027/fancyhdr.sty
paper_latex_and_notes/icml2027/verify_numbers.py
paper_latex_and_notes/icml2027/00_main_icml2027.pdf
paper_latex_and_notes/icml2027/icml2027.sty
paper_latex_and_notes/icml2027/references.bib
experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/CKPT_exp30.md
experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/README.md
# The Difficulty Confound

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/README.md>

**TLDR:** How much of apparent task difficulty comes from training exposure? We test this with controlled interventions on training data while holding the task and test items fixed. Exposure comparisons match architecture and budget; a second study varies model size to test held-out forecasts.

**Is a task hard—or has a model simply not learned it yet?**

This project investigates the hypothesis that much of what we call task difficulty in AI evaluation is explained by training data: its coverage, frequency, and relevance to the evaluated task.

Difficulty may be real, but observed failure alone does not establish that a task is intrinsically difficult. It may also reflect unfamiliarity, missing prerequisites, or a mismatch between training and evaluation distributions.

## Research question

How much does measured task difficulty change with controlled training exposure, while the skill being evaluated stays fixed?

## Core hypothesis

Targeted training can substantially reduce apparent difficulty, including on held-out examples. If so, benchmark difficulty should be interpreted relative to a model's training history and evaluation conditions.

This is a hypothesis to test, not an assumed conclusion.

## First experiment

[experiments/archive/01_fixed_width_addition_exposure/](experiments/archive/01_fixed_width_addition_exposure/) trains small neural networks from scratch to add two three-digit numbers. Every condition answers exactly the same held-out questions. Only the training distribution over carry-chain lengths changes.

- Same 29,480-parameter network, initial parameters within each seed, 16,000 distinct training pairs, 3,000 updates, and 256 examples per update.
- Eight paired seeds and four conditions: scarce long carries, balanced coverage, abundant long carries, and shuffled training labels.
- Four thousand fixed test pairs, with swapped operands excluded from training too.
- Exact integer answers, with an independent addition implementation checked exhaustively.
- A prospective criterion for whether exposure recovers most of the initial accuracy gap, without materially hurting no-carry performance.

**Result:** Length-three-carry accuracy rose from 9.60% to 94.89% with balanced training, recovering 94.34% [92.74, 95.86] of the predefined gap across eight seeds. The stricter criterion did not pass: no-carry accuracy fell 6.08 points, exceeding the allowed five-point decline. [Full results](experiments/archive/01_fixed_width_addition_exposure/RESULTS_addition_exposure.md).

**Status:** all 32 runs completed and verified. [Live results](experiments/archive/01_fixed_width_addition_exposure/results.md) · [Locked protocol](experiments/archive/01_fixed_width_addition_exposure/PROTOCOL.md).

## Held-out predictive-law experiment

[experiments/archive/02_heldout_exposure_difficulty_laws/](experiments/archive/02_heldout_exposure_difficulty_laws/) completed 200 training trajectories across eight seeds, five network widths, and five exposure mixtures. The same exact addition task and questions are retained; two widths and two mixtures are withheld from law fitting. The baseline adapts the additive form from the alignment-scaling project with Varun.

**Primary result:** adding both log exposure and independently probed starting difficulty reduced joint held-out root mean squared error by **6.80% [-3.52, 14.80]**, missing the prospective 10% and positive-lower-bound requirements. The predeclared difficulty-only ablation improved **15.80% [10.27, 20.52]**; this secondary result needs fresh replication. Intervals are 95% paired bootstrap intervals over eight seed blocks, with 384 joint aggregate targets per law; p-val=n/a. The difficulty-only law still made 52/384 invalid negative-loss forecasts. [Full results and all ablations](experiments/archive/02_heldout_exposure_difficulty_laws/RESULTS_heldout_laws.md).

On 24 actual mathematics observations from Varun's alignment-law repository, a training-breadth proxy worsened joint held-out error by 1.14% (relative reduction **-1.14% [-9.58, 0.57]**, descriptive 95% interval over four size blocks; p-val=n/a). Independently measured starting difficulty was unavailable there. [Companion report, authorized observations, and predictions](experiments/archive/02_heldout_exposure_difficulty_laws/RESULTS_actual_math.md).

## Answer-matched ranking-reversal experiment

[experiments/archive/03_answer_matched_alignment/](experiments/archive/03_answer_matched_alignment/) completed 200 trajectories with eight fresh seeds, five widths and five exposure mixtures. Every intervention has 4,680 pairs with exactly the same answer histogram, and both evaluation carry strata have 936 questions with matching answer histograms.

**Primary result:** the difficulty ranking reverses at every width. No-carry questions lead by **25.30 [23.14, 27.26] percentage points** when they receive 90% of intervention exposure; two-carry questions lead by **24.58 [22.88, 26.19] points** when they receive 90%. Both pass the frozen 10-point and uncertainty criteria. The alignment contrast is **24.94 [23.27, 26.40] points**, versus a residual carry main effect of **0.36 [-0.60, 1.40] points**, for this particular 9:1 intervention and accuracy scale. Intervals resample eight paired seed blocks, averaging widths within seed, conditional on the fixed test set; p-val=n/a.

**Predictive counterevidence:** adding independently probed starting difficulty to the positive log-linear law raises joint held-out root mean squared error from **0.4727 [0.3212, 0.5990] to 292.7941 [0.3588, 507.0797] bits/answer**, over 192 targets per law. Relative error reduction is **-61835.64% [-140226.76, 27.71]**; the frozen predictive gate fails. One seed dominates the extrapolation failure; no seed or forecast was removed. Merely adding exposure also worsens joint prediction by **9.58% [7.86, 14.25]**. All intervals use the same eight paired seed blocks; p-val=n/a.

[Complete results, plot and failure diagnosis](experiments/archive/03_answer_matched_alignment/RESULTS_matched_alignment.md). Training changes observed difficulty without changing the addition task, evaluation items or their formal description complexity. Answer matching still leaves substantial input-digit differences; this establishes a training-distribution effect in controlled addition, not that complexity is irrelevant or that data dominates across language models.

## Extrapolation-repair and feature-value experiment

[experiments/archive/04_monotone_ridge_heldout_addition/](experiments/archive/04_monotone_ridge_heldout_addition/) completed 200 fresh trajectories and 40 shared warm starts across eight new seeds (`3101`–`3808`), unseen evaluation splits disjoint from Experiment 03, held-out mixtures `.2/.8`, and held-out widths `96/384`. It freezes a constrained monotone ridge law (`stable_difficulty`, with nonpositive slopes on log parameters, updates, and exposure, and starting-difficulty elasticity in `[0,1]`) and separates the extrapolation-repair gate (`stable_difficulty` vs `legacy_difficulty`) from the incremental feature-value gate (`stable_difficulty` vs `stable_base`).

**Extrapolation repair:** **SUPPORTED**. `stable_difficulty` lowers joint held-out root mean squared error from **1,935,297,769,746.72 [619.43, 3,352,033,360,529.69] to 0.4835 [0.3760, 0.5780] bits/answer** (**100.00% [99.90, 100.00]** reduction; 0/192 invalid predictions), improving at both width 96 (`3.2963 → 0.6801`) and width 384 (`2.737e12 → 0.0718`).

**Feature value under shared warmup:** **NOT_ESTABLISHED**. Relative to `stable_base` (**0.5010 [0.3894, 0.5972]** bits/answer), `stable_difficulty` reduces joint RMSE by **3.48% [1.12, 6.24]** (improving at both held-out widths: 3.45% at width 96 and 6.04% at width 384), which is statistically positive but below the predeclared 10% practical threshold because all warm starts share the same balanced (`q=0.50`) warmup history. The secondary answer-matched ranking reversal is replicated (**SUPPORTED**: **24.07 [22.80, 25.46]** and **24.48 [22.77, 26.06]** percentage points). [Complete results and diagnostics](experiments/archive/04_monotone_ridge_heldout_addition/RESULTS_stable.md).

## Heterogeneous pretraining-history and no-harm retention experiment

[experiments/archive/05_pretraining_history_and_retention/](experiments/archive/05_pretraining_history_and_retention/) tests why starting difficulty added only 3.48% in Experiment 04 and whether targeted post-training can close a pretraining-induced carry gap without hurting no-carry retention. Across eight fresh seeds (`4101`–`4808`), five widths (fit `32/64/128`, held-out `96/384`), and five pretraining histories ($q_{\text{pre}} \in \{0.1, 0.5, 0.9\}$ fit; $\{0.2, 0.8\}$ held-out), 200 checkpoints are pretrained for 1,500 updates, probed on an independent 936-item set, and then post-trained for 1,000 updates on balanced coverage ($q_{\text{post}}=0.50$).

**Incremental feature value under heterogeneous history:** **SUPPORTED**. Adding probed starting difficulty (`stable_difficulty` vs `stable_base`) reduces joint held-out post-training RMSE from **0.1902 [0.1425, 0.2323] to 0.1004 [0.0688, 0.1268] bits/answer** across 192 held-out targets—a **47.20% [42.88, 53.08] reduction** with 0/192 invalid predictions, improving at both held-out widths (`0.2690 → 0.1420` at width 96; `0.0061 → 0.0046` at width 384) and even outperforming an oracle law given true pretraining mixture fractions (`stable_oracle_history`, **0.1580 [0.1083, 0.1991]** bits/answer) by **36.43% [32.50, 39.58]**.

**Targeted remediation and strict no-harm retention:** **SUPPORTED**. On checkpoints pretrained with scarce two-carry exposure ($q_{\text{pre}}=0.10$), initial accuracy is **95.55% [93.93, 96.89]** on no-carry vs **56.54% [54.54, 58.38]** on two-carry (initial gap **39.01 [36.31, 41.57]** percentage points). Balanced post-training raises two-carry accuracy to **90.70% [88.79, 92.43]** (**+34.16 [+31.50, +36.96]** points, recovering **87.55% [83.60, 90.72]** of the initial gap) while control no-carry accuracy changes by **+1.09 [+0.33, +1.89] percentage points** (`95.55% → 96.64%`), passing the strict $\ge -5.00$-point retention gate at every width. [Complete results and plot](experiments/archive/05_pretraining_history_and_retention/RESULTS_history_retention.md).

## Compositional carry-marginal matched experiment

[experiments/archive/06_compositional_carry_marginal_matched/](experiments/archive/06_compositional_carry_marginal_matched/) tests whether the difficulty ranking reversal in Experiments 03–05 was driven by per-column carry frequencies or input-digit marginal shifts rather than compositional exposure. Across eight fresh seeds (`6101`–`6808`), five widths, and five mixtures, it contrasts an **Isolated Single-Carry Regime ($S_{\text{iso}}$: 50% `(1,0)` + 50% `(0,1)`)** against a **Paired Zero/Double-Carry Regime ($S_{\text{comp}}$: 50% `(0,0)` + 50% `(1,1)`)** across 180 exact-matched answers (7,200 training pairs/mixture). Every mixture $q \in \{0.1, 0.2, 0.5, 0.8, 0.9\}$ holds exact per-column carry rates fixed at **50.00% ones (`3600/7200`), 50.00% tens (`3600/7200`), and 0.00% hundreds**, cutting input-digit Total Variation (TV) distance by more than $11\times$ (from mean `0.443` in Expts 03–04 to mean `0.0398`, range `0.0049`–`0.0972`).

**Pure compositional ranking reversal (`(1,0)+(0,1)` vs `(1,1)`):** **SUPPORTED**. When training favors isolated single carries ($q=0.10$), single-carry accuracy exceeds cascading two-carry accuracy by **22.35 [20.60, 24.00] percentage points** (`93.70%` vs `71.35%`); when training favors paired two-carry chains ($q=0.90$), cascading two-carry accuracy exceeds single-carry accuracy by **17.74 [14.62, 21.12] percentage points** (`92.13%` vs `74.39%`), reversing at all five widths. Full regime accuracy ($S_{\text{iso}}$ vs $S_{\text{comp}}$) also reverses (**SUPPORTED**: **22.39 [20.78, 23.93]** and **18.07 [14.78, 21.61]** points). Because all trajectories in Experiment 06 again share a balanced (`q=0.50`) warmup, starting difficulty reduces joint RMSE by only **1.94% [-3.10, 6.50]** (**NOT_ESTABLISHED**), confirming the contrast with Experiment 05. [Complete results and plot](experiments/archive/06_compositional_carry_marginal_matched/RESULTS_compositional.md).

## Prequential MDL and heterogeneous carry-marginal matched experiment

[experiments/archive/07_prequential_mdl_and_length_transfer/](experiments/archive/07_prequential_mdl_and_length_transfer/) unifies Experiment 05's heterogeneous pretraining histories ($q_{\text{pre}} \in \{0.1, 0.2, 0.5, 0.8, 0.9\}$) with Experiment 06's $50\%/50\%$ per-column carry-marginal matched design (input-digit TV `0.0398`), while recording exact **prequential (online) MDL code length** ([Voita and Titov, 2020](https://aclanthology.org/2020.emnlp-main.14/)) along the 1,000-step balanced adaptation trajectory across eight fresh seeds (`7101`–`7808`) and five widths.

**Conditional loss and prequential MDL predictive laws:** **SUPPORTED**. Adding probed starting difficulty (`stable_difficulty` vs `stable_base`) reduces joint held-out conditional loss RMSE by **36.22% [32.45, 40.51]** (`0.1470 → 0.0938` bits/answer, vs `1.94%` under shared warmup in Expt 06), outperforming `stable_oracle_history` (`0.1191`) by **21.26% [16.50, 25.17]**, and reduces joint held-out prequential online MDL RMSE by **56.93% [55.01, 58.67]** (`0.1823 → 0.0785` bits/item).

**Prequential online MDL reversal and pure compositional remediation:** **SUPPORTED** (Gates 2a and 3) / **NOT_ESTABLISHED** (Gate 4). Online adaptation code length reverses across all five widths between $q_{\text{pre}}=0.10$ (`0.4423 [0.4043, 0.4824]` bits/item) and $q_{\text{pre}}=0.90$ (`0.1773 [0.1525, 0.2016]` bits/item), and pre-intervention accuracy reverses by **46.06 [44.04, 48.26]** and **42.05 [39.95, 43.83] percentage points**. Balanced post-training recovers **104.29% [101.45, 107.53]** of the initial gap while single-carry control accuracy rises by **+5.13 [+4.13, +6.38] percentage points** (`79.11% → 84.24%`), though pooled 5-width target accuracy reaches **81.09% [79.51, 82.88]** (`96.91%–99.43%` at widths $\ge 96$, `27.80%` at bottleneck width 32), missing the frozen pooled 85% target line, so the remediation gate as a whole is `NOT_ESTABLISHED`. [Complete results and plot](experiments/archive/07_prequential_mdl_and_length_transfer/RESULTS_mdl_history.md).

## Reinforcement learning with verifiable reward (RLVR) utility-law experiment

[experiments/archive/08_rlvr_verifiable_reward_utility_laws/](experiments/archive/08_rlvr_verifiable_reward_utility_laws/) replaces supervised post-training with **Reinforcement Learning with Verifiable 0/1 Exact-Sum Rewards (RLVR / leave-one-out GRPO, group size $G=16$ rollouts per prompt)** across 200 pretrained checkpoints (`8101`–`8808`), directly testing the RL environment utility bridge (`rl-4-code-verification`).

**Post-RLVR loss forecast and RL improvement utility reversal:** **SUPPORTED**. Adding probed starting difficulty reduces joint held-out post-RLVR conditional loss RMSE by **39.87% [36.20, 50.17]** (`0.7809 → 0.4696` bits/answer, 0 invalid forecasts). Furthermore, realized RL improvement utility $U = \text{Acc}_T - \text{Acc}_0$ reverses across pretraining histories at all five widths: under $q_{\text{pre}}=0.10$, RLVR yields **+29.07 [26.32, 32.33] percentage points** more gain on $S_{\text{comp}}$ (`+35.52 pp`) than on $S_{\text{iso}}$ (`+6.45 pp`); under $q_{\text{pre}}=0.90$, RLVR yields **+32.70 [30.18, 35.20] percentage points** more gain on $S_{\text{iso}}$ (`+39.16 pp`) than on $S_{\text{comp}}$ (`+6.46 pp`).

**Pure 0/1 RLVR remediation and natural no-harm retention:** **SUPPORTED**. Pure 0/1 reward optimization recovers **78.23% [72.58, 84.23]** of the initial pure compositional gap (`+35.49 pp` on cascading two-carry `(1,1)`), while single-carry control accuracy *improves* by **+6.45 [+4.69, +7.91] percentage points** (`77.81% → 84.26%`), because group-relative RL assigns zero advantage ($\hat{A}_{b,g}=0$) whenever all $G=16$ rollouts on an already-mastered item succeed.

**Additive RL utility law vs ceiling saturation:** **NOT_ESTABLISHED** pooled (**-15.78% [-35.91, 3.15]**). At interpolated held-out width 96, adding $\log \rho_{m_0}$, headroom $H_{m_0}$, and $\log D_{m_0}$ reduces RL utility RMSE by **48.56% [41.65, 57.30]** (`14.59 → 7.50` pp, beating oracle history `8.53` pp by **12.01%**). However, at extrapolated near-ceiling width 384 (where $\text{Acc}_0$ is already $78\%\text{–}99.8\%$), the *additive linear* utility formula from `rl-4-code-verification` overshoots remaining headroom $1 - \text{Acc}_0$ (`19.71 → 27.38` pp), diagnosing the exact need for a headroom-bounded RL utility law. [Complete results and plot](experiments/archive/08_rlvr_verifiable_reward_utility_laws/RESULTS_rlvr_utility.md).

## Headroom-bounded RL utility-law experiment

[experiments/archive/09_headroom_bounded_rlvr_utility_law/](experiments/archive/09_headroom_bounded_rlvr_utility_law/) replaces Experiment 08's additive RL utility law with a **headroom-bounded fractional-recovery law**, $`\widehat U = (1-\text{Acc}_0)(1-e^{-r_\theta})`$, which cannot forecast more improvement than the remaining headroom. It also RL-trains each of 200 fresh starting checkpoints (`9101`–`9808`) at four rollout group sizes $G \in \{4, 8, 16, 64\}$ under a fixed budget of 4,096 rollouts per update (800 trajectories).

**Structural repair:** **SUPPORTED**. Bounding by headroom reduces joint held-out RL utility RMSE by **73.72% [70.43, 77.26]** (`17.62 → 4.63` pp; 128 → 0 impossible forecasts). At near-ceiling width 384, error falls from `20.63` to `0.41` pp, the binomial noise level of the observed outcome.

**Probe features and signal density:** **NOT_ESTABLISHED**. Inside the bound, starting-checkpoint probe features improve forecasts by **8.10% [2.52, 14.39]**, below the 10% gate (an exploratory refit on Experiment 08 had suggested 16.53%). Larger groups raised probe signal density but lowered realized utility at fixed budget (`19.08` pp at $G=4$ vs `14.89` pp at $G=64$), and knowing $\rho(G)$ adds only **0.96% [0.44, 1.54]** beyond knowing $G$. Experiment 08's utility reversal (`29.86` / `34.49` pp) and RLVR remediation (**77.66%** recovery, **+5.92 pp** control) replicate. [Complete results](experiments/archive/09_headroom_bounded_rlvr_utility_law/RESULTS_headroom_bounded.md).

## Autoregressive transformer replication experiment

[experiments/archive/10_autoregressive_transformer_replication/](experiments/archive/10_autoregressive_transformer_replication/) replicates the heterogeneous pretraining and remediation design on **autoregressive causal transformers** (2 layers, 4 attention heads, digit-by-digit causal generation; 200 checkpoints $\times$ 5 widths).

**All five prospective gates not established under near-ceiling accuracy:** Under the frozen criteria, all 5 prospective gates are **NOT_ESTABLISHED**: pooled pure compositional reversal is **2.84 [2.01, 3.86] pp** and **0.87 [0.62, 1.17] pp** against a 10-point line, pooled remediation recovers **95.10% [86.82, 100.41]** of an initial **2.84 [2.01, 3.86] pp** gap against a 15-point minimum gap (**+0.02 [-0.10, +0.17] pp** control change), and pooled loss (**0.05% [0.03, 2.84]**) and prequential MDL (**3.77% [1.21, 6.93]**) reductions stay below 10%. Descriptive full-stratum eight-seed means at width 32 show a reversal (**11.76 pp** at $q_{\text{pre}}=0.10$ and **2.38 pp** at $q_{\text{pre}}=0.90$) and remediation (**93.19%** recovery, **+0.23 pp** retention); corresponding pure-compositional values are **8.65 pp**, **2.29 pp**, and **94.52%** recovery, with positive point estimates at other widths too (not gate decisions). After 1,500 pretraining steps at widths 64–384, target accuracy is **98.32%–99.18% full-stratum** and **98.35%–99.10% pure**, with **100%** control accuracy, leaving little residual headroom to forecast. [Erratum and contrast receipts](experiments/archive/10_autoregressive_transformer_replication/HOW_TO_READ_RESULTS.md). [Complete results](experiments/archive/10_autoregressive_transformer_replication/RESULTS_transformer_history.md).

## Calibrated transformer pretraining-horizon experiment

[experiments/archive/11_transformer_calibrated_pretraining_horizon/](experiments/archive/11_transformer_calibrated_pretraining_horizon/) calibrates the pretraining horizon of causal autoregressive transformers from 1,500 to 300 updates ($T_{\text{pre}} = 300$) across 200 checkpoints $\times$ 5 widths ($d_{\text{model}} \in \{32, 64, 96, 128, 384\}$), directly capturing the active learning transition before ceiling saturation.

**Pure compositional reversal and prequential MDL law vs failed online-code reversal, remediation, and loss gates:** **SUPPORTED** (Gates 3 and 2b) / **NOT_ESTABLISHED** (Gates 1, 2a, and 4). The pure compositional pre-intervention ranking reversal is **SUPPORTED** across all five model widths (Gate 3: single-carry leads by **15.67 [12.13, 19.10] pp** at $q_{\text{pre}}=0.10$ vs cascading two-carry leading by **15.70 [12.89, 18.17] pp** at $q_{\text{pre}}=0.90$). Adding probed starting difficulty reduces joint held-out prequential adaptation MDL RMSE by **18.84% [5.88, 34.16]** (`0.1626 → 0.1320` bits/item; Gate 2b **SUPPORTED**), confirming that starting difficulty predicts online learning costs on transformers. However, the online-code reversal itself is **NOT_ESTABLISHED** on these transformers (Gate 2a: pure two-carry costs **0.0666 [0.0606, 0.0715]** extra bits/item after $q_{\text{pre}}=0.10$, but the reverse gap after $q_{\text{pre}}=0.90$ is **-0.0006 [-0.0075, 0.0056]** bits/item, so online-code reversal holds for the feedforward MLPs in Expt 07 rather than these transformers). Balanced post-training raises two-carry accuracy from $68.32\%$ to **$99.90\%$** (**+31.58 pp** gain, recovering **201.55% [181.21, 234.28]** of the gap) with **+15.94 [+14.18, +17.80] pp** control gain (`83.99% → 99.93%`, passing $\ge -5.0$ pp), but the remediation gate is **NOT_ESTABLISHED** (Gate 4) because the 95% lower bound of the initial gap (**12.13 pp**, from **15.67 [12.13, 19.10] pp**) falls short of the frozen 15.0-point minimum. Conditional loss prediction (**0.99% [-11.40, 5.66]**; Gate 1) is also **NOT_ESTABLISHED** because 1,000 steps of balanced adaptation drove test loss to 0.02 bits across all widths. [Complete results](experiments/archive/11_transformer_calibrated_pretraining_horizon/RESULTS_transformer_calibrated.md).

## Proposed approach

1. **Define a narrow skill.** Specify what the task is intended to measure and which additional abilities it requires.
2. **Construct task families.** Vary proposed difficulty factors while keeping the target skill and evaluation criteria consistent.
3. **Manipulate training exposure.** Vary the amount, diversity, and relevance of training examples under controlled conditions.
4. **Evaluate generalization.** Test on held-out examples and distinguish gains on familiar templates from transfer to new structures.
5. **Measure the remaining difficulty.** Identify which performance gaps shrink with exposure and which persist.

Holding a skill fixed is itself an empirical challenge. We will examine whether harder variants introduce new prerequisites or change what the task measures.

## Key comparisons

- Targeted training versus unrelated training with matched training budgets.
- More examples versus more diverse examples.
- Familiar task structures versus held-out structures.
- Performance before and after training across proposed difficulty levels.
- Single-skill tasks versus tasks requiring several skills together.

## What would support the hypothesis?

- Targeted exposure substantially reduces performance gaps between proposed difficulty levels.
- Improvements transfer beyond memorized examples.
- Task difficulty rankings change with training history.
- Exposure explains a substantial share of performance variation under the tested conditions.

## What would challenge the hypothesis?

- Difficulty gaps persist despite substantial, relevant training.
- Improvements remain confined to familiar examples or templates.
- Proposed difficulty factors predict held-out performance consistently across training conditions.

## Scope and limitations

This project does not assume that all difficulty reduces to data. Reasoning demands, computational resources, task composition, and evaluation conditions may also matter.

Claims will be limited to the models, task families, and training interventions tested. Controlled experiments can establish effects of exposure in those settings; they cannot, by themselves, reveal the training histories of unrelated models.

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'from pathlib import Path
import json
patterns=['\\''13_*/expt_v1/results/gpu/gates.json'\\'','\\''13_*/AT*/partA_E.json'\\'','\\''22b_*/expt_v1/results_farmshare/analysis.json'\\'','\\''24_*/expt_v1/results/gates.json'\\'','\\''25_*/expt_v1/results/gates.json'\\'','\\''26_*/expt_v1/results/gates.json'\\'','\\''27_*/expt_v1/results/summary27.json'\\'','\\''29_*/expt_v1/results/gates.json'\\'']
for pat in patterns:
 for p in Path('\\''experiments'\\'').glob(pat):
  d=json.loads(p.read_text());print(str(p));print(json.dumps(d,indent=1)[:16000])
'" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 534ms:
experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/gates.json
{
 "forecasts_sha256": "688630687ece6505ea1754f7dec4f56919ab81eb031001e485b0e063a6fcc148",
 "gates": {
  "G1": {
   "verdict": "SUPPORTED",
   "per_size": {
    "S": "SUPPORTED",
    "M": "SUPPORTED",
    "L": "SUPPORTED"
   }
  },
  "G2": {
   "verdict": "NOT_ESTABLISHED",
   "per_size": {
    "S": "NOT_ESTABLISHED",
    "M": "NOT_ESTABLISHED",
    "L": "NOT_ESTABLISHED"
   }
  },
  "G3a": {
   "verdict": "NOT_ESTABLISHED",
   "per_size": {
    "S": "NOT_ESTABLISHED",
    "M": "NOT_ESTABLISHED",
    "L": "NOT_ESTABLISHED"
   }
  },
  "G3b": {
   "verdict": "NOT_ESTABLISHED",
   "per_size": {
    "S": "NOT_ESTABLISHED",
    "M": "NOT_ESTABLISHED",
    "L": "NOT_ESTABLISHED"
   }
  },
  "G4": {
   "verdict": "NOT_ESTABLISHED",
   "per_size": {
    "S": "NOT_ESTABLISHED",
    "M": "NOT_ESTABLISHED",
    "L": "NOT_ESTABLISHED"
   }
  },
  "G5": {
   "verdict": "SUPPORTED",
   "per_size": {
    "S": "SUPPORTED",
    "M": "SUPPORTED",
    "L": "SUPPORTED"
   }
  },
  "G6": {
   "verdict": "SUPPORTED"
  }
 },
 "detail": {
  "pooled": {
   "G1": {
    "M_K": 7.569690842345815,
    "ci95_seed": [
     7.161632558313035,
     8.394354206955924
    ],
    "ci95_two_stage": [
     6.482751234908252,
     8.630382030773086
    ],
    "per_seed": [
     7.161632558313035,
     7.214979513020757,
     8.394354206955924
    ],
    "censoring_all": {
     "ok": 176,
     "left": 0,
     "right": 184
    },
    "threshold": 2.0,
    "every_seed": true,
    "verdict": "SUPPORTED"
   },
   "G2": {
    "K_law": "N_K_coef",
    "reduction": 0.13993931439653462,
    "ci95": [
     0.12839575178306983,
     0.14989359184745388
    ],
    "per_seed": [
     0.12839575178306983,
     0.142069513592198,
     0.14989359184745388
    ],
    "rmse_K_law": 0.5804803198693557,
    "rmse_align_eff": 0.6749294899604196,
    "heldout_level_rmse_K_law": 0.5809341461653609,
    "heldout_level_rmse_align_eff": 0.576098171906404,
    "invalid_K_law": 0,
    "every_seed": true,
    "verdict": "NOT_ESTABLISHED"
   },
   "G3a": {
    "kappa": {
     "estimate": 0.2966262405932869,
     "ci95": [
      0.28968357110877074,
      0.30445691330266716
     ],
     "per_seed": [
      0.28968357110877074,
      0.29573823736842275,
      0.30445691330266716
     ]
    },
    "gamma1": {
     "estimate": -0.019374280269662616,
     "ci95": [
      -0.023876794392817858,
      -0.014268040398008261
     ],
     "per_seed": [
      -0.014268040398008261,
      -0.01997800601816173,
      -0.023876794392817858
     ]
    },
    "rmse_coef": 0.5804803198693557,
    "rmse_exp": 0.6285976377035952,
    "every_seed": true,
    "verdict": "NOT_ESTABLISHED"
   },
   "G3b": {
    "gamma1": {
     "estimate": -0.019374280269662616,
     "ci95": [
      -0.023876794392817858,
      -0.014268040398008261
     ],
     "per_seed": [
      -0.014268040398008261,
      -0.01997800601816173,
      -0.023876794392817858
     ]
    },
    "exp_vs_coef_reduction": -0.08289224662270889,
    "ci95": [
     -0.09285165887255009,
     -0.07668280042676345
    ],
    "per_seed": [
     -0.07668280042676345,
     -0.07924174293311226,
     -0.09285165887255009
    ],
    "threshold": 0.05,
    "every_seed": false,
    "verdict": "NOT_ESTABLISHED"
   },
   "G4": {
    "E_bits": 0.5747238699583074,
    "ci95_bits": [
     0.5665523523091713,
     0.5864445752825802
    ],
    "E_states": 0.5440884603173108,
    "ci95_states": [
     0.5363525219152802,
     0.5551843984661459
    ],
    "bits_per_state_slope": 1.0563059352942903,
    "E_states_refit_K_n": 0.5440729201349809,
    "ci95_states_refit": [
     0.5363333113218364,
     0.5551908751988992
    ],
    "e_alpha": [
     0.22289558988536634,
     0.24035561456569,
     0.25929092686079663
    ],
    "e_K_bits": [
     0.3934245246302158,
     0.42163367641426114,
     0.4421405496603945
    ],
    "per_seed_E_bits": [
     0.5665523523091714,
     0.5700579152257685,
     0.5864445752825802
    ],
    "per_seed_E_states": [
     0.5363525219152803,
     0.5396712223026073,
     0.5551843984661459
    ],
    "E_mf": 1.189485741807287,
    "E_mf_eps": 0.04,
    "E_mf_censored_pairs_per_seed": [
     27,
     26,
     26
    ],
    "per_seed_E_mf": [
     1.2108152892300215,
     1.2213428848388457,
     1.1442566880921639
    ],
    "every_seed": false,
    "verdict": "NOT_ESTABLISHED"
   },
   "G5": {
    "r_alpha_early": {
     "r_alpha": 0.9270508782395314,
     "ci95": [
      0.9262583091482228,
      0.9276458900004978
     ],
     "per_seed": [
      0.9272484355698736,
      0.9276458900004978,
      0.9262583091482228
     ]
    },
    "r_alpha_late": {
     "r_alpha": 0.4373768542517666,
     "ci95": [
      0.4282524050304742,
      0.452749116421401
     ],
     "per_seed": [
      0.4311290413034246,
      0.4282524050304742,
      0.452749116421401
     ]
    },
    "every_seed": true,
    "verdict": "SUPPORTED",
    "named_failure": null
   }
  },
  "S": {
   "G1": {
    "M_K": 23.62132624625988,
    "ci95_seed": [
     22.741391341256193,
     24.940508983645895
    ],
    "ci95_two_stage": [
     21.215202598486172,
     26.52092269008396
    ],
    "per_seed": [
     22.741391341256193,
     23.237558159655034,
     24.940508983645895
    ],
    "censoring_all": {
     "ok": 49,
     "left": 0,
     "right": 71
    },
    "threshold": 2.0,
    "every_seed": true,
    "verdict": "SUPPORTED"
   },
   "G2": {
    "K_law": "M_K_coef",
    "reduction": 0.230151990701417,
    "ci95": [
     0.20346953650637478,
     0.24811127968731095
    ],
    "per_seed": [
     0.20346953650637478,
     0.24811127968731095,
     0.24115732371683196
    ],
    "rmse_K_law": 0.704947544094012,
    "rmse_align_eff": 0.9156970409474688,
    "heldout_level_rmse_K_law": 0.5722537106282886,
    "heldout_level_rmse_align_eff": 0.5663191040383145,
    "invalid_K_law": 0,
    "every_seed": true,
    "verdict": "NOT_ESTABLISHED"
   },
   "G3a": {
    "kappa": {
     "estimate": 0.5415006366708978,
     "ci95": [
      0.5118258918560498,
      0.5645622333273783
     ],
     "per_seed": [
      0.5118258918560498,
      0.5481137848292653,
      0.5645622333273783
     ]
    },
    "gamma1": {
     "estimate": 0.010271145135686945,
     "ci95": [
      0.008016387638848502,
      0.012886554350429512
     ],
     "per_seed": [
      0.012886554350429512,
      0.008016387638848502,
      0.009910493417782818
     ]
    },
    "rmse_coef": 0.704947544094012,
    "rmse_exp": 0.8319745436158017,
    "every_seed": true,
    "verdict": "NOT_ESTABLISHED"
   },
   "G3b": {
    "gamma1": {
     "estimate": 0.010271145135686945,
     "ci95": [
      0.008016387638848502,
      0.012886554350429512
     ],
     "per_seed": [
      0.012886554350429512,
      0.008016387638848502,
      0.009910493417782818
     ]
    },
    "exp_vs_coef_reduction": -0.18019354856401826,
    "ci95": [
     -0.20964012538239962,
     -0.14480688734937908
    ],
    "per_seed": [
     -0.14480688734937908,
     -0.18900393879403632,
     -0.20964012538239962
    ],
    "threshold": 0.05,
    "every_seed": false,
    "verdict": "NOT_ESTABLISHED"
   },
   "G4": {
    "E_bits": 0.7993438831575184,
    "ci95_bits": [
     0.7699926031731689,
     0.836314730655757
    ],
    "E_states": 0.7567351999539969,
    "ci95_states": [
     0.7289484773733156,
     0.7917353322669317
    ],
    "bits_per_state_slope": 1.0563059352942903,
    "E_states_refit_K_n": 0.7568959449847884,
    "ci95_states_refit": [
     0.7291179869156226,
     0.791883701339565
    ],
    "e_alpha": [
     0.5616929073674001,
     0.6023174113095601,
     0.6612982798761515
    ],
    "e_K_bits": [
     0.7105416768423325,
     0.7822379186856953,
     0.7907289631950228
    ],
    "per_seed_E_bits": [
     0.7905136681968881,
     0.7699926031731689,
     0.836314730655757
    ],
    "per_seed_E_states": [
     0.7483756758184346,
     0.7289484773733156,
     0.7917353322669317
    ],
    "E_mf": 1.1756139406042239,
    "E_mf_eps": 0.04,
    "E_mf_censored_pairs_per_seed": [
     13,
     12,
     12
    ],
    "per_seed_E_mf": [
     1.204838605640749,
     1.2748166382996196,
     1.0777056137681233
    ],
    "every_seed": false,
    "verdict": "NOT_ESTABLISHED"
   },
   "G5": {
    "r_alpha_early": {
     "r_alpha": 0.8936783142344492,
     "ci95": [
      0.8908085707652744,
      0.8975712086095218
     ],
     "per_seed": [
      0.8975712086095218,
      0.8926551633285518,
      0.8908085707652744
     ]
    },
    "r_alpha_late": {
     "r_alpha": 0.45078800930462665,
     "ci95": [
      0.43359957444510155,
      0.47928384187165235
     ],
     "per_seed": [
      0.43948061159712615,
      0.43359957444510155,
      0.47928384187165235
     ]
    },
    "every_seed": true,
    "verdict": "SUPPORTED",
    "named_failure": null
   }
  },
  "M": {
   "G1": {
    "M_K": 7.091038318649033,
    "ci95_seed": [
     6.014940837291421,
     9.377449449305994
    ],
    "ci95_two_stage": [
     4.982383525641379,
     9.92597849548061
    ],
    "per_seed": [
     6.321401934325435,
     6.014940837291421,
     9.377449449305994
    ],
    "censoring_all": {
     "ok": 61,
     "left": 0,
     "right": 59
    },
    "threshold": 2.0,
    "every_seed": true,
    "verdict": "SUPPORTED"
   },
   "G2": {
    "K_law": "M_K_coef",
    "reduction": 0.11466404704100608,
    "ci95": [
     0.09963412265397975,
     0.12989497002110495
    ],
    "per_seed": [
     0.1158596099457847,
     0.12989497002110517,
     0.09963412265397964
    ],
    "rmse_K_law": 0.746859547977652,
    "rmse_align_eff": 0.843588860795134,
    "heldout_level_rmse_K_law": 0.5614584693171151,
    "heldout_level_rmse_align_eff": 0.5603958481811275,
    "invalid_K_law": 0,
    "every_seed": false,
    "verdict": "NOT_ESTABLISHED"
   },
   "G3a": {
    "kappa": {
     "estimate": 0.23874934349914192,
     "ci95": [
      0.188399902694943,
      0.27932705929555474
     ],
     "per_seed": [
      0.2485210685069281,
      0.27932705929555474,
      0.188399902694943
     ]
    },
    "gamma1": {
     "estimate": -0.026695591999112325,
     "ci95": [
      -0.04694498907798902,
      -0.010436508379098937
     ],
     "per_seed": [
      -0.010436508379098937,
      -0.022705278540249032,
      -0.04694498907798901
     ]
    },
    "rmse_coef": 0.746859547977652,
    "rmse_exp": 0.7400121596912953,
    "every_seed": false,
    "verdict": "NOT_ESTABLISHED"
   },
   "G3b": {
    "gamma1": {
     "estimate": -0.026695591999112325,
     "ci95": [
      -0.04694498907798902,
      -0.010436508379098937
     ],
     "per_seed": [
      -0.010436508379098937,
      -0.022705278540249032,
      -0.04694498907798901
     ]
    },
    "exp_vs_coef_reduction": 0.009168240942889483,
    "ci95": [
     -0.00025215607506456905,
     0.017101368446411525
    ],
    "per_seed": [
     -0.00025215607506456905,
     0.017101368446411302,
     0.011258729745401874
    ],
    "threshold": 0.05,
    "every_seed": false,
    "verdict": "NOT_ESTABLISHED"
   },
   "G4": {
    "E_bits": 0.4656740679808428,
    "ci95_bits": [
     0.4362681361686738,
     0.5056644433402276
    ],
    "E_states": 0.4408515113105982,
    "ci95_states": [
     0.4130130500943631,
     0.47871021684579274
    ],
    "bits_per_state_slope": 1.0563059352942903,
    "E_states_refit_K_n": 0.4409506997451285,
    "ci95_states_refit": [
     0.4131165857314906,
     0.47874742578476487
    ],
    "e_alpha": [
     0.2574697052276296,
     0.24819735022410433,
     0.2539796695654261
    ],
    "e_K_bits": [
     0.5091710691123195,
     0.5689101028642258,
     0.5532029755624821
    ],
    "per_seed_E_bits": [
     0.5056644433402276,
     0.4362681361686739,
     0.45910756229607463
    ],
    "per_seed_E_states": [
     0.47871021684579274,
     0.4130130500943632,
     0.4346350303978608
    ],
    "E_mf": 1.0085627869059655,
    "E_mf_eps": 0.02,
    "E_mf_censored_pairs_per_seed": [
     20,
     20,
     19
    ],
    "per_seed_E_mf": [
     1.2288332605878345,
     0.8396659319377197,
     1.0044533065373429
    ],
    "every_seed": false,
    "verdict": "NOT_ESTABLISHED"
   },
   "G5": {
    "r_alpha_early": {
     "r_alpha": 0.9354472690355861,
     "ci95": [
      0.9289801773753282,
      0.9414581489950512
     ],
     "per_seed": [
      0.9359034807363786,
      0.9289801773753282,
      0.9414581489950511
     ]
    },
    "r_alpha_late": {
     "r_alpha": 0.4398014613326362,
     "ci95": [
      0.4179686250404255,
      0.45538352929588194
     ],
     "per_seed": [
      0.45538352929588194,
      0.4179686250404254,
      0.4460522296616011
     ]
    },
    "every_seed": true,
    "verdict": "SUPPORTED",
    "named_failure": null
   }
  },
  "L": {
   "G1": {
    "M_K": 2.589526249335838,
    "ci95_seed": [
     2.529133930764702,
     2.6870976987866126
    ],
    "ci95_two_stage": [
     2.3501616139500663,
     2.873000538383704
    ],
    "per_seed": [
     2.5550868568869505,
     2.6870976987866126,
     2.529133930764702
    ],
    "censoring_all": {
     "ok": 66,
     "left": 0,
     "right": 54
    },
    "threshold": 2.0,
    "every_seed": true,
    "verdict": "SUPPORTED"
   },
   "G2": {
    "K_law": "M_K_exp",
    "reduction": 0.08568113594237226,
    "ci95": [
     0.07588230643300597,
     0.10446939207699879
    ],
    "per_seed": [
     0.07588230643300597,
     0.07633883619655579,
     0.10446939207699879
    ],
    "rmse_K_law": 0.5579357390087467,
    "rmse_align_eff": 0.6102200894474612,
    "heldout_level_rmse_K_law": 0.506350343729071,
    "heldout_level_rmse_align_eff": 0.5017982820703479,
    "invalid_K_law": 0,
    "every_seed": false,
    "verdict": "NOT_ESTABLISHED"
   },
   "G3a": {
    "kappa": {
     "estimate": 0.0372912780944424,
     "ci95": [
      -0.017230424480172542,
      0.08427686356916349
     ],
     "per_seed": [
      0.04482739519433627,
      -0.017230424480172542,
      0.08427686356916349
     ]
    },
    "gamma1": {
     "estimate": -0.03560815841332137,
     "ci95": [
      -0.042969071362798615,
      -0.02107552682679022
     ],
     "per_seed": [
      -0.04296907136279861,
      -0.0427798770503753,
      -0.02107552682679022
     ]
    },
    "rmse_coef": 0.555635946118313,
    "rmse_exp": 0.5579357390087467,
    "every_seed": false,
    "verdict": "NOT_ESTABLISHED"
   },
   "G3b": {
    "gamma1": {
     "estimate": -0.03560815841332137,
     "ci95": [
      -0.042969071362798615,
      -0.02107552682679022
     ],
     "per_seed": [
      -0.04296907136279861,
      -0.0427798770503753,
      -0.02107552682679022
     ]
    },
    "exp_vs_coef_reduction": -0.004139028272918788,
    "ci95": [
     -0.018012913754444027,
     0.01648058710206124
    ],
    "per_seed": [
     -0.018012913754444027,
     0.01648058710206113,
     -0.009299561419193303
    ],
    "threshold": 0.05,
    "every_seed": false,
    "verdict": "NOT_ESTABLISHED"
   },
   "G4": {
    "E_bits": 0.36052265964121877,
    "ci95_bits": [
     0.32320296188219777,
     0.38875241457698195
    ],
    "E_states": 0.3413051537391731,
    "ci95_states": [
     0.30597476647913785,
     0.3680301336834525
    ],
    "bits_per_state_slope": 1.0563059352942903,
    "E_states_refit_K_n": 0.3413940298374244,
    "ci95_states_refit": [
     0.30612619694161874,
     0.3680676582165534
    ],
    "e_alpha": [
     0.09555173526923269,
     0.10016407262817467,
     0.11498868965721273
    ],
    "e_K_bits": [
     0.2956400359476277,
     0.27038779488765957,
     0.29578900437785527
    ],
    "per_seed_E_bits": [
     0.3232029618821977,
     0.370445983591052,
     0.388752414576982
    ],
    "per_seed_E_states": [
     0.3059747664791378,
     0.3506995191576241,
     0.3680301336834525
    ],
    "E_mf": 1.1473442628433526,
    "E_mf_eps": 0.02,
    "E_mf_censored_pairs_per_seed": [
     19,
     16,
     19
    ],
    "per_seed_E_mf": [
     1.141949647892946,
     1.156037592228172,
     1.1449749316468474
    ],
    "every_s
experiments/13_ginc_hmm_complexity_vs_alignment/AT1346_censoring_reanalysis/partA_E.json
{
 "0.02|S|n": {
  "n_cells": 120,
  "right": 71,
  "left": 0,
  "B": 300,
  "ea": 1.462878705242977,
  "ea_ci": [
   1.4272022184077429,
   1.5012776778213042
  ],
  "eK": 1.3158130019314982,
  "eK_ci": [
   1.2819630898233416,
   1.3555030920837114
  ],
  "E": 1.1117679359419608,
  "E_ci": [
   1.0798799367568912,
   1.1444076853769087
  ],
  "E_boot_median": 1.1117679344295555,
  "frac_eK_le0": 0.0,
  "inter_ea": 1.6857280131957668,
  "inter_eK": 1.57425200892997,
  "inter_E": 1.0708120451067855,
  "inter_E_ci": [
   1.0426352796384102,
   1.0985238861803313
  ],
  "inter_coef": -0.24430601347814113,
  "inter_coef_ci": [
   -0.3423634092957093,
   -0.1694143099793
  ]
 },
 "0.02|M|n": {
  "n_cells": 120,
  "right": 59,
  "left": 0,
  "B": 300,
  "ea": 1.046415767978709,
  "ea_ci": [
   0.9949877457410665,
   1.105403734177668
  ],
  "eK": 0.9727939377730335,
  "eK_ci": [
   0.9392119028465109,
   1.0068064297441282
  ],
  "E": 1.0756808069489148,
  "E_ci": [
   1.0063007308621212,
   1.1550902618937136
  ],
  "E_boot_median": 1.0770440823160474,
  "frac_eK_le0": 0.0,
  "inter_ea": 1.2127012188508803,
  "inter_eK": 1.161264864437679,
  "inter_E": 1.0442933873127285,
  "inter_E_ci": [
   0.9882707233274992,
   1.1103149630239804
  ],
  "inter_coef": -0.22686643032510204,
  "inter_coef_ci": [
   -0.3017597445749637,
   -0.15122963541728893
  ]
 },
 "0.02|L|n": {
  "n_cells": 120,
  "right": 54,
  "left": 0,
  "B": 300,
  "ea": 0.47631584324499165,
  "ea_ci": [
   0.46240365686656115,
   0.4905843706872722
  ],
  "eK": 0.43828031973074,
  "eK_ci": [
   0.4070651452794209,
   0.4685226563658687
  ],
  "E": 1.0867835533605958,
  "E_ci": [
   0.9879229695855483,
   1.1981832533726462
  ],
  "E_boot_median": 1.0867835546092341,
  "frac_eK_le0": 0.0,
  "inter_ea": 0.6008087842569839,
  "inter_eK": 0.5721665712862969,
  "inter_E": 1.0500592212269515,
  "inter_E_ci": [
   0.9707133649557746,
   1.1437447305391275
  ],
  "inter_coef": -0.1451680055202482,
  "inter_coef_ci": [
   -0.19230145791873207,
   -0.09238749188879135
  ]
 },
 "0.02|pooled|n": {
  "n_cells": 360,
  "right": 184,
  "left": 0,
  "B": 300,
  "ea": 1.036670438940315,
  "ea_ci": [
   1.0228766953244208,
   1.0509417433594157
  ],
  "eK": 0.9533777094796573,
  "eK_ci": [
   0.9323310263208832,
   0.9729128644908279
  ],
  "E": 1.087365929193077,
  "E_ci": [
   1.0575818661987524,
   1.119329618409419
  ],
  "E_boot_median": 1.088186460638319,
  "frac_eK_le0": 0.0,
  "inter_ea": 1.2515036623293931,
  "inter_eK": 1.1937891852444633,
  "inter_E": 1.0483456189738485,
  "inter_E_ci": [
   1.0273598836495248,
   1.072660597119051
  ],
  "inter_coef": -0.26619534938390854,
  "inter_coef_ci": [
   -0.30909100940513895,
   -0.2290113827901956
  ]
 },
 "0.02|pooled|Kb": {
  "n_cells": 360,
  "right": 184,
  "left": 0,
  "B": 300,
  "ea": 1.0367116896301618,
  "ea_ci": [
   1.022728943136374,
   1.0513715846714335
  ],
  "eK": 0.9021093893869052,
  "eK_ci": [
   0.8834027831173983,
   0.9203297736058323
  ],
  "E": 1.1492084018045035,
  "E_ci": [
   1.11910270911852,
   1.1843466474817068
  ],
  "E_boot_median": 1.1492084140337329,
  "frac_eK_le0": 0.0,
  "inter_ea": 1.250683696626775,
  "inter_eK": 1.1284806640783234,
  "inter_E": 1.108289877211374,
  "inter_E_ci": [
   1.0857786272447083,
   1.1330546619224235
  ],
  "inter_coef": -0.25099347656399573,
  "inter_coef_ci": [
   -0.28710242399981306,
   -0.21228797372836936
  ]
 },
 "0.05|S|n": {
  "n_cells": 120,
  "right": 25,
  "left": 0,
  "B": 300,
  "ea": 0.9913214870121357,
  "ea_ci": [
   0.9717990397261164,
   1.005957089122086
  ],
  "eK": 0.9524070717524051,
  "eK_ci": [
   0.9289952355923158,
   0.9769632667212955
  ],
  "E": 1.0408590154503252,
  "E_ci": [
   1.0111677042453728,
   1.0674780832323914
  ],
  "E_boot_median": 1.0408768191117894,
  "frac_eK_le0": 0.0,
  "inter_ea": 1.0894149691989838,
  "inter_eK": 1.0605157234297358,
  "inter_E": 1.0272501813323307,
  "inter_E_ci": [
   1.0000878876727906,
   1.0520043068170184
  ],
  "inter_coef": -0.46882862082885596,
  "inter_coef_ci": [
   -0.4957115243467165,
   -0.44229620405826897
  ]
 },
 "0.05|M|n": {
  "n_cells": 120,
  "right": 15,
  "left": 0,
  "B": 300,
  "ea": 0.6628449791542507,
  "ea_ci": [
   0.6293213057028947,
   0.6939347278880073
  ],
  "eK": 0.6458491654366066,
  "eK_ci": [
   0.6171075668946902,
   0.6704976011655708
  ],
  "E": 1.0263154535566437,
  "E_ci": [
   0.9525716734036955,
   1.1070843675330335
  ],
  "E_boot_median": 1.030045850736098,
  "frac_eK_le0": 0.0,
  "inter_ea": 0.6801399523552317,
  "inter_eK": 0.6652804439024544,
  "inter_E": 1.0223357060754907,
  "inter_E_ci": [
   0.9515065448350863,
   1.100107906988815
  ],
  "inter_coef": -0.36070712786789383,
  "inter_coef_ci": [
   -0.39967725874275073,
   -0.32070178260642945
  ]
 },
 "0.05|L|n": {
  "n_cells": 120,
  "right": 7,
  "left": 0,
  "B": 300,
  "ea": 0.37174920640159825,
  "ea_ci": [
   0.3579648882635264,
   0.38451120673097067
  ],
  "eK": 0.36953439962141804,
  "eK_ci": [
   0.34568703564977027,
   0.3922425399422427
  ],
  "E": 1.0059935063757237,
  "E_ci": [
   0.9334131963587144,
   1.0822015767989823
  ],
  "E_boot_median": 1.0059935099016393,
  "frac_eK_le0": 0.0,
  "inter_ea": 0.3801707125728986,
  "inter_eK": 0.37941882675823074,
  "inter_E": 1.0019816776650015,
  "inter_E_ci": [
   0.9311849692205748,
   1.0759285817849908
  ],
  "inter_coef": -0.1920506104766483,
  "inter_coef_ci": [
   -0.20898127534720393,
   -0.17624996439147564
  ]
 },
 "0.05|pooled|n": {
  "n_cells": 360,
  "right": 47,
  "left": 0,
  "B": 300,
  "ea": 0.6786413101897084,
  "ea_ci": [
   0.6579456087085247,
   0.6983379741226284
  ],
  "eK": 0.6607881255865065,
  "eK_ci": [
   0.6368804826654564,
   0.6801457184018169
  ],
  "E": 1.0270180166862952,
  "E_ci": [
   0.9863679406847926,
   1.0731783121625
  ],
  "E_boot_median": 1.0292121206960152,
  "frac_eK_le0": 0.0,
  "inter_ea": 0.7071236851896398,
  "inter_eK": 0.6935526570190196,
  "inter_E": 1.0195674085208617,
  "inter_E_ci": [
   0.9807555906950368,
   1.0638827951669265
  ],
  "inter_coef": -0.3325604193795738,
  "inter_coef_ci": [
   -0.3571931689386339,
   -0.3072344794154966
  ]
 },
 "0.05|pooled|Kb": {
  "n_cells": 360,
  "right": 47,
  "left": 0,
  "B": 300,
  "ea": 0.678623584282362,
  "ea_ci": [
   0.6598088937229161,
   0.6986221663336873
  ],
  "eK": 0.625439974676141,
  "eK_ci": [
   0.6085759273844077,
   0.6426060068149555
  ],
  "E": 1.0850339149392554,
  "E_ci": [
   1.0381678017072782,
   1.1289706502426287
  ],
  "E_boot_median": 1.0834242514547927,
  "frac_eK_le0": 0.0,
  "inter_ea": 0.7069932924833529,
  "inter_eK": 0.6562984126638053,
  "inter_E": 1.0772436422842857,
  "inter_E_ci": [
   1.0326174696931687,
   1.119219343853024
  ],
  "inter_coef": -0.31465320714476347,
  "inter_coef_ci": [
   -0.3371192342625924,
   -0.29447398299139876
  ]
 },
 "0.1|S|n": {
  "n_cells": 120,
  "right": 6,
  "left": 0,
  "B": 300,
  "ea": 0.6940680663048807,
  "ea_ci": [
   0.6738337256450028,
   0.714857666733489
  ],
  "eK": 0.7112508228414445,
  "eK_ci": [
   0.7019357209026815,
   0.7212975006189047
  ],
  "E": 0.9758414950327667,
  "E_ci": [
   0.9458089685549744,
   1.0038010992067632
  ],
  "E_boot_median": 0.9758414693081917,
  "frac_eK_le0": 0.0,
  "inter_ea": 0.6919177191415156,
  "inter_eK": 0.7087501208203459,
  "inter_E": 0.976250583690416,
  "inter_E_ci": [
   0.9460694589848642,
   1.0044646210398962
  ],
  "inter_coef": -0.3344798774311061,
  "inter_coef_ci": [
   -0.3467071961923922,
   -0.32303983427486227
  ]
 },
 "0.1|M|n": {
  "n_cells": 120,
  "right": 0,
  "left": 0,
  "B": 300,
  "ea": 0.3915466030305711,
  "ea_ci": [
   0.362529836411042,
   0.4220750176655648
  ],
  "eK": 0.3831851824093922,
  "eK_ci": [
   0.3698244802020691,
   0.3966071313417501
  ],
  "E": 1.0218208349514037,
  "E_ci": [
   0.9529041911367889,
   1.0928934773152301
  ],
  "E_boot_median": 1.0234163034648147,
  "frac_eK_le0": 0.0,
  "inter_ea": 0.39154659688328897,
  "inter_eK": 0.3831851860677108,
  "inter_E": 1.0218208091533598,
  "inter_E_ci": [
   0.952904197610541,
   1.0928934746090015
  ],
  "inter_coef": -0.22493684946720088,
  "inter_coef_ci": [
   -0.26469314360876883,
   -0.18558611199539743
  ]
 },
 "0.1|L|n": {
  "n_cells": 120,
  "right": 0,
  "left": 0,
  "B": 300,
  "ea": 0.2249714270680505,
  "ea_ci": [
   0.20250055416312412,
   0.24461051246165996
  ],
  "eK": 0.24620028791983944,
  "eK_ci": [
   0.2361438845395164,
   0.2559229057278232
  ],
  "E": 0.9137740210169825,
  "E_ci": [
   0.8011001428870611,
   1.0287774764386364
  ],
  "E_boot_median": 0.913519467907746,
  "frac_eK_le0": 0.0,
  "inter_ea": 0.22497142665250092,
  "inter_eK": 0.24620028952381023,
  "inter_E": 0.9137740133759824,
  "inter_E_ci": [
   0.8011001397300855,
   1.02877746825092
  ],
  "inter_coef": -0.24344462544434825,
  "inter_coef_ci": [
   -0.2587752044724755,
   -0.22811404855555428
  ]
 },
 "0.1|pooled|n": {
  "n_cells": 360,
  "right": 6,
  "left": 0,
  "B": 300,
  "ea": 0.4359877347327173,
  "ea_ci": [
   0.41354319036529136,
   0.4591231101321193
  ],
  "eK": 0.44586197087657614,
  "eK_ci": [
   0.4391314075086947,
   0.4526006776468969
  ],
  "E": 0.9778536031578431,
  "E_ci": [
   0.9267521491698064,
   1.031911643273155
  ],
  "E_boot_median": 0.9774300147418786,
  "frac_eK_le0": 0.0,
  "inter_ea": 0.43568188042078215,
  "inter_eK": 0.44550628060085773,
  "inter_E": 0.9779477852325105,
  "inter_E_ci": [
   0.9268183613369786,
   1.0320254526379267
  ],
  "inter_coef": -0.2669521620204293,
  "inter_coef_ci": [
   -0.2888033660062901,
   -0.24619890359953056
  ]
 },
 "0.1|pooled|Kb": {
  "n_cells": 360,
  "right": 6,
  "left": 0,
  "B": 300,
  "ea": 0.4359878851965517,
  "ea_ci": [
   0.4132661337634891,
   0.45807476852033596
  ],
  "eK": 0.4219828379611917,
  "eK_ci": [
   0.4157228703783786,
   0.4282880297937281
  ],
  "E": 1.0331886654514797,
  "E_ci": [
   0.9739203012058918,
   1.0859427451744144
  ],
  "E_boot_median": 1.0312842628042078,
  "frac_eK_le0": 0.0,
  "inter_ea": 0.4356817582142376,
  "inter_eK": 0.42164616802246924,
  "inter_E": 1.0332876028675788,
  "inter_E_ci": [
   0.9739800641615675,
   1.086065450695629
  ],
  "inter_coef": -0.2526930613483801,
  "inter_coef_ci": [
   -0.273233144699261,
   -0.233182232608695
  ]
 }
}
experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/analysis.json
{
 "by_arm": {
  "vision": {
   "P1_shuffled_p0_transfer": {
    "ci95": [
     -0.015141271173284771,
     0.010266986434923577
    ],
    "ci95_unit": [
     -0.01756320358679933,
     0.014521755738290695
    ],
    "mean": -0.002077369930889167,
    "n": 200,
    "n_splits": 10
   },
   "P2_P3_real_p0": {
    "n": 200,
    "n_splits": 10,
    "r2_complexity": 0.009574549226384033,
    "r2_diff": 0.2138305241910892,
    "r2_diff_ci95": [
     0.14126636700577092,
     0.294450526399176
    ],
    "r2_diff_ci95_unit": [
     0.13414809189245255,
     0.2875345117516057
    ],
    "r2_structure": 0.22340507341747323,
    "rho": 0.4878907461460518,
    "rho_ci95": [
     0.37746811049156137,
     0.5945440635566533
    ],
    "rho_ci95_unit": [
     0.36487508477722785,
     0.5948685469682625
    ]
   },
   "descriptive": {
    "class_level_rho": {
     "ci95": [
      0.3195960333787683,
      0.6431667162427064
     ],
     "n": 100,
     "rho": 0.4962856285628563
    },
    "per_split_mean_transfer_real": {
     "0": 0.4549669435107613,
     "1": 0.4945686918935529,
     "2": 0.46340594875471564,
     "3": 0.49796521925478243,
     "4": 0.5229876541789065,
     "5": 0.5246408890162461,
     "6": 0.47956585111367633,
     "7": 0.5092603815106358,
     "8": 0.5296007085643432,
     "9": 0.4345340974479834
    },
    "per_split_mean_transfer_shuffled": {
     "0": -0.0024043170730720766,
     "1": -0.03016206275998387,
     "2": 0.01836122239629413,
     "3": -0.017088183778760112,
     "4": -0.036631934375946446,
     "5": -0.011961423440686469,
     "6": 0.025728772975891462,
     "7": 0.00942350133930267,
     "8": 0.021973392158250952,
     "9": 0.001987333249818107
    },
    "rho_splits_0_4": {
     "n": 100,
     "rho": 0.4839078425099563
    },
    "rho_splits_5_9": {
     "n": 100,
     "rho": 0.48694561624408783
    },
    "seed_reliability_real": {
     "n": 200,
     "rho_between_seeds": 0.9608732306862975,
     "spearman_brown_mean_of_2": 0.9800462525055695
    },
    "seed_reliability_shuffled": {
     "n": 200,
     "rho_between_seeds": 0.7809946333647675,
     "spearman_brown_mean_of_2": 0.8770319895790625
    }
   },
   "p_dial": {
    "real/p=0": {
     "heldout_acc": 0.36107500000000003,
     "indist_acc": 0.6837000000000001,
     "transfer": {
      "ci95": [
       0.4714010812006722,
       0.5095609188464212
      ],
      "ci95_unit": [
       0.4443419963640088,
       0.5390059734601111
      ],
      "mean": 0.49114963852456045,
      "n": 200,
      "n_splits": 10
     }
    },
    "real/p=1": {
     "heldout_acc": 0.684975,
     "indist_acc": 0.6394875,
     "transfer": {
      "ci95": [
       1.0502183193198362,
       1.1035721815735922
      ],
      "ci95_unit": [
       1.042868096820455,
       1.1125406973570133
      ],
      "mean": 1.0776189697884162,
      "n": 200,
      "n_splits": 10
     }
    },
    "shuffled/p=0": {
     "heldout_acc": 0.049025,
     "indist_acc": 0.55671875,
     "transfer": {
      "ci95": [
       -0.014870835050727175,
       0.010257714579648646
      ],
      "ci95_unit": [
       -0.017450231723869024,
       0.014807649789467183
      ],
      "mean": -0.002077369930889167,
      "n": 200,
      "n_splits": 10
     }
    },
    "shuffled/p=1": {
     "heldout_acc": 0.526775,
     "indist_acc": 0.4781375,
     "transfer": {
      "ci95": [
       1.0681070311050578,
       1.159326281242435
      ],
      "ci95_unit": [
       1.063579080716352,
       1.1658818121988104
      ],
      "mean": 1.114307405512838,
      "n": 200,
      "n_splits": 10
     }
    }
   },
   "pooled_real_shuffled_p0": {
    "n": 400,
    "n_splits": 10,
    "r2_complexity": 0.004493787325607329,
    "r2_diff": 0.5018827120292131,
    "r2_diff_ci95": [
     0.4594001223531861,
     0.54527389508113
    ],
    "r2_diff_ci95_unit": [
     0.45144884905605476,
     0.5477866077048741
    ],
    "r2_structure": 0.5063764993548204,
    "rho": 0.8041324591589912,
    "rho_ci95": [
     0.7756402462053892,
     0.8290687337991501
    ],
    "rho_ci95_unit": [
     0.7681897958516402,
     0.8332392263315868
    ]
   },
   "real_minus_shuffled_p0": 0.49322700845544964,
   "real_p0_transfer": {
    "ci95": [
     0.47157052183376535,
     0.5094523846205398
    ],
    "ci95_unit": [
     0.4440627069091304,
     0.5386843987786933
    ],
    "mean": 0.49114963852456045,
    "n": 200,
    "n_splits": 10
   },
   "secondary_real_p0": {
    "gzip_bits": {
     "n": 200,
     "n_splits": 10,
     "r2_complexity": 0.009574549226384033,
     "r2_diff": 0.0,
     "r2_diff_ci95": [
      0.0,
      0.0
     ],
     "r2_diff_ci95_unit": [
      0.0,
      0.0
     ],
     "r2_structure": 0.009574549226384033,
     "rho": 0.05981330566114592,
     "rho_ci95": [
      -0.004913301305032148,
      0.12432781551334167
     ],
     "rho_ci95_unit": [
      -0.09463048736114023,
      0.20879416982471818
     ]
    },
    "margin": {
     "n": 200,
     "n_splits": 10,
     "r2_complexity": 0.009574549226384033,
     "r2_diff": 0.2138305241910892,
     "r2_diff_ci95": [
      0.14024519230275778,
      0.2935065879088093
     ],
     "r2_diff_ci95_unit": [
      0.13408033346486012,
      0.2895071664375967
     ],
     "r2_structure": 0.22340507341747323,
     "rho": 0.4878907461460518,
     "rho_ci95": [
      0.3761501471274289,
      0.5939538943883729
     ],
     "rho_ci95_unit": [
      0.36478349081030054,
      0.5962877839308671
     ]
    },
    "nc_share": {
     "n": 200,
     "n_splits": 10,
     "r2_complexity": 0.009574549226384033,
     "r2_diff": 0.1717998147904515,
     "r2_diff_ci95": [
      0.12769352847557136,
      0.2198589616455653
     ],
     "r2_diff_ci95_unit": [
      0.09375225957012454,
      0.2530948300162905
     ],
     "r2_structure": 0.18137436401683554,
     "rho": 0.5248338721103889,
     "rho_ci95": [
      0.4455607997915141,
      0.5955894908686606
     ],
     "rho_ci95_unit": [
      0.4147096988336365,
      0.6217979681154974
     ]
    },
    "pad": {
     "n": 200,
     "n_splits": 10,
     "r2_complexity": 0.009574549226384033,
     "r2_diff": 0.11851065836269625,
     "r2_diff_ci95": [
      0.07644760318654159,
      0.16715343243550215
     ],
     "r2_diff_ci95_unit": [
      0.03381796297606705,
      0.21226269522857752
     ],
     "r2_structure": 0.1280852075890803,
     "rho": -0.28777975894174973,
     "rho_ci95": [
      -0.3930003748987664,
      -0.19156549361713365
     ],
     "rho_ci95_unit": [
      -0.42170532767916985,
      -0.14345848767438285
     ]
    },
    "pixel_margin": {
     "n": 200,
     "n_splits": 10,
     "r2_complexity": 0.009574549226384033,
     "r2_diff": 0.19555013629710635,
     "r2_diff_ci95": [
      0.12370999025843482,
      0.26321814000881105
     ],
     "r2_diff_ci95_unit": [
      0.11623183871777132,
      0.27244062281184966
     ],
     "r2_structure": 0.2051246855234904,
     "rho": 0.4810858183673093,
     "rho_ci95": [
      0.38160228182100303,
      0.5734118597491514
     ],
     "rho_ci95_unit": [
      0.3652750258713596,
      0.5823254200607968
     ]
    }
   },
   "verdicts": {
    "P1": "SUPPORTED",
    "P2": "NOT_SUPPORTED",
    "P3": "SUPPORTED"
   }
  }
 },
 "n_runs": 80,
 "qc": {
  "vis_real": {
   "best_epoch_at_last_eval_share": 0.025,
   "indist_test_acc_mean": 0.66159375,
   "indist_test_acc_min": 0.62575,
   "train_sec_median": 1482.2
  },
  "vis_shuf": {
   "best_epoch_at_last_eval_share": 0.05,
   "indist_test_acc_mean": 0.517428125,
   "indist_test_acc_min": 0.4555,
   "train_sec_median": 1452.9
  }
 },
 "qc_budget": {
  "budget_long_enough": true,
  "max_allowed": 0.05,
  "vis_real_best_epoch_last_share": 0.025
 },
 "runs_by_phase": {
  "vis_real": 40,
  "vis_shuf": 40
 },
 "structure_present": true,
 "units": [
  {
   "acc": 0.71,
   "arm": "vision",
   "h": 0,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 1.0381257295141562
  },
  {
   "acc": 0.1,
   "arm": "vision",
   "h": 1,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.07861018200253471
  },
  {
   "acc": 0.665,
   "arm": "vision",
   "h": 2,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.967375637902661
  },
  {
   "acc": 0.075,
   "arm": "vision",
   "h": 3,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.03933756432375639
  },
  {
   "acc": 0.16,
   "arm": "vision",
   "h": 4,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.17304260380068542
  },
  {
   "acc": 0.575,
   "arm": "vision",
   "h": 5,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.8257733956661336
  },
  {
   "acc": 0.29500000000000004,
   "arm": "vision",
   "h": 6,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.3853392690958697
  },
  {
   "acc": 0.32,
   "arm": "vision",
   "h": 8,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.4246768334196261
  },
  {
   "acc": 0.245,
   "arm": "vision",
   "h": 9,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.30669197472477605
  },
  {
   "acc": 0.28500000000000003,
   "arm": "vision",
   "h": 12,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.36963764449807013
  },
  {
   "acc": 0.335,
   "arm": "vision",
   "h": 15,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.4483498855141419
  },
  {
   "acc": 0.155,
   "arm": "vision",
   "h": 22,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.1651825134096459
  },
  {
   "acc": 0.58,
   "arm": "vision",
   "h": 23,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.8336520422414525
  },
  {
   "acc": 0.22999999999999998,
   "arm": "vision",
   "h": 26,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.28307459118309863
  },
  {
   "acc": 0.20500000000000002,
   "arm": "vision",
   "h": 27,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.24380197350432034
  },
  {
   "acc": 0.03,
   "arm": "vision",
   "h": 34,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": -0.031449639656297726
  },
  {
   "acc": 0.305,
   "arm": "vision",
   "h": 36,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.4011058403386473
  },
  {
   "acc": 0.115,
   "arm": "vision",
   "h": 41,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.10221828745207238
  },
  {
   "acc": 0.775,
   "arm": "vision",
   "h": 47,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 1.1403532950583686
  },
  {
   "acc": 0.625,
   "arm": "vision",
   "h": 54,
   "indist": 0.68575,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.9044392462215067
  },
  {
   "acc": 0.94,
   "arm": "vision",
   "h": 0,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 1.5273872190278013
  },
  {
   "acc": 0.69,
   "arm": "vision",
   "h": 1,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 1.0983604263907512
  },
  {
   "acc": 0.76,
   "arm": "vision",
   "h": 2,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 1.2185138469490764
  },
  {
   "acc": 0.37,
   "arm": "vision",
   "h": 3,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 0.5492814578045604
  },
  {
   "acc": 0.45499999999999996,
   "arm": "vision",
   "h": 4,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 0.6950865807081527
  },
  {
   "acc": 0.6799999999999999,
   "arm": "vision",
   "h": 5,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 1.0811782958065588
  },
  {
   "acc": 0.76,
   "arm": "vision",
   "h": 6,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 1.2184733491054027
  },
  {
   "acc": 0.725,
   "arm": "vision",
   "h": 8,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 1.1584776345135877
  },
  {
   "acc": 0.665,
   "arm": "vision",
   "h": 9,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 1.055465846695781
  },
  {
   "acc": 0.735,
   "arm": "vision",
   "h": 12,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 1.1755382715667584
  },
  {
   "acc": 0.64,
   "arm": "vision",
   "h": 15,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 1.0125105202352997
  },
  {
   "acc": 0.52,
   "arm": "vision",
   "h": 22,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 0.8065476913651971
  },
  {
   "acc": 0.89,
   "arm": "vision",
   "h": 23,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 1.4415980596378608
  },
  {
   "acc": 0.565,
   "arm": "vision",
   "h": 26,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 0.8838065322285522
  },
  {
   "acc": 0.485,
   "arm": "vision",
   "h": 27,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 0.7465114789297083
  },
  {
   "acc": 0.625,
   "arm": "vision",
   "h": 34,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 0.9867373243590112
  },
  {
   "acc": 0.71,
   "arm": "vision",
   "h": 36,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 1.1326841897154623
  },
  {
   "acc": 0.8,
   "arm": "vision",
   "h": 41,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 1.2871411246766615
  },
  {
   "acc": 0.9,
   "arm": "vision",
   "h": 47,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 1.4587194434565425
  },
  {
   "acc": 0.835,
   "arm": "vision",
   "h": 54,
   "indist": 0.6326875000000001,
   "k": 0,
   "map": "real",
   "n_seeds": 2,
   "p": 1.0,
   "transfer": 1.3472583327994982
  },
  {
   "acc": 0.41500000000000004,
   "arm": "vision",
   "h": 7,
   "indist": 0.682375,
   "k": 1,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.5767694289523443
  },
  {
   "acc": 0.25,
   "arm": "vision",
   "h": 10,
   "indist": 0.682375,
   "k": 1,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.3170775919411738
  },
  {
   "acc": 0.745,
   "arm": "vision",
   "h": 11,
   "indist": 0.682375,
   "k": 1,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 1.0994354149821208
  },
  {
   "acc": 0.405,
   "arm": "vision",
   "h": 13,
   "indist": 0.682375,
   "k": 1,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.5610862295796722
  },
  {
   "acc": 0.6799999999999999,
   "arm": "vision",
   "h": 17,
   "indist": 0.682375,
   "k": 1,
   "map": "real",
   "n_seeds": 2,
   "p": 0.0,
   "transfer": 0.9959191092961837
  },
  {
   "acc": 0.42000000000000004,
   "arm": "vision",
   "h": 19,
   "indist": 0.682375,
   "k":
experiments/24_similarity_alignment_complexity/expt_v1/results/gates.json
{
 "eps_star": 0.1,
 "verdicts": {
  "G1": "NOT_ESTABLISHED",
  "G2": "NOT_ESTABLISHED",
  "G3": "NOT_ESTABLISHED",
  "G4": "SUPPORTED",
  "G5": "NOT_ESTABLISHED"
 },
 "detail": {
  "G1": {
   "e_alpha": {
    "copy20": 0.1878532846131582,
    "copy50": 0.5140069569336068,
    "family": 0.5638387079828171,
    "disjoint": 0.5217383720462915
   },
   "monotone": false,
   "delta": 0.3338850874331333,
   "ci95": [
    0.30710512530508044,
    0.36145840939097773
   ],
   "per_seed": [
    0.344825480387318,
    0.3445290031064545,
    0.31248769428687395
   ],
   "every_seed": true,
   "verdict": "NOT_ESTABLISHED"
  },
  "G2": {
   "E_disjoint": 0.8721482045987764,
   "ci95_disjoint": [
    0.7959640992835636,
    0.9841034745200318
   ],
   "E_copy20": 0.9252765913370401,
   "ci95_copy20": [
    0.7079606527984932,
    1.253366841774474
   ],
   "E": {
    "copy20": 0.9252765913370401,
    "copy50": 1.104993032262685,
    "family": 0.9767871436867299,
    "disjoint": 0.8721482045987764
   },
   "per_seed": [
    [
     0.8414904098442817,
     0.8803802549040703
    ],
    [
     0.8712311565775315,
     0.87647367282357
    ],
    [
     0.9062116540531859,
     1.0206755390359095
    ]
   ],
   "every_seed": false,
   "verdict": "NOT_ESTABLISHED",
   "named": null
  },
  "G3": {
   "reduction": -0.29449751339770924,
   "ci95": [
    -0.3579367454002349,
    -0.24287330396255258
   ],
   "rmse_alpha_only": 0.40960899905299286,
   "rmse_similarity": 0.5302378307394239,
   "per_seed": [
    -0.3106960959992495,
    -0.3075642529796796,
    -0.2678761033293775
   ],
   "threshold": 0.1,
   "every_seed": false,
   "verdict": "NOT_ESTABLISHED"
  },
  "G4": {
   "e_K": {
    "copy20": 0.20302392427512628,
    "copy50": 0.46516760008982044,
    "family": 0.5772380519410772,
    "disjoint": 0.5982221476753625
   },
   "ci95": {
    "copy20": [
     0.1495373276528936,
     0.25827900307994484
    ],
    "copy50": [
     0.3947814105498846,
     0.5371016178068858
    ],
    "family": [
     0.5333222648622108,
     0.6254225346816801
    ],
    "disjoint": [
     0.5276088931817647,
     0.6564887472342041
    ]
   },
   "per_seed": [
    {
     "copy20": 0.208998312893777,
     "copy50": 0.46348575272179865,
     "family": 0.5609974494900061,
     "disjoint": 0.6284367144066694
    },
    {
     "copy20": 0.1996023560139156,
     "copy50": 0.48004103934493797,
     "family": 0.5607470039058803,
     "disjoint": 0.5962541734926814
    },
    {
     "copy20": 0.20047087523870488,
     "copy50": 0.45159789735159334,
     "family": 0.6091659320525628,
     "disjoint": 0.5706210139974547
    }
   ],
   "every_seed": true,
   "verdict": "SUPPORTED"
  },
  "G5": {
   "A": 0.1355438420551305,
   "ci95_A": [
    0.1126717513078385,
    0.1649630829246543
   ],
   "B": -0.02630149211718022,
   "ci95_B": [
    -0.05258882163039154,
    -0.004608804762142849
   ],
   "delta": {
    "copy20": 0.04978062906948716,
    "copy50": 0.16757936828935754,
    "family": 0.18927152880654685,
    "disjoint": 0.16184533417231073
   },
   "per_seed": [
    [
     0.12392776078974192,
     -0.044847238093170164
    ],
    [
     0.1664202303079787,
     -0.025557010872814145
    ],
    [
     0.11654608706502075,
     -0.01069954057097948
    ]
   ],
   "every_seed": false,
   "verdict": "NOT_ESTABLISHED"
  },
  "bootstrap": {
   "draws": 20000,
   "degenerate": 0
  }
 }
}
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/gates.json
{
 "eps_star": 0.1,
 "verdicts": {
  "G1": "NOT_ESTABLISHED",
  "G2": "SUPPORTED",
  "G3": "SUPPORTED",
  "G4": "SUPPORTED",
  "G5": "SUPPORTED"
 },
 "detail": {
  "G1": {
   "claim": "one learning rate for every alpha biases e_alpha down: tuned minus reference > 0",
   "value": -0.018710823407813104,
   "ci95": [
    -0.05006142973557415,
    0.015090229123515098
   ],
   "per_seed": [
    -0.03108569964444602,
    -0.03303975124523367,
    -0.0049425339872096186
   ],
   "every_seed": false,
   "verdict": "NOT_ESTABLISHED"
  },
  "G2": {
   "claim": "target-only learning is not purely token-limited: e_alpha(masked) < 1",
   "value": 0.4379507100091895,
   "ci95": [
    0.3906627658544415,
    0.45781924738278174
   ],
   "per_seed": [
    0.44664366063980515,
    0.4303170684643406,
    0.4338091719569588
   ],
   "every_seed": true,
   "verdict": "SUPPORTED",
   "named": null
  },
  "G3": {
   "claim": "disjoint HMM distractors substitute for target data: e_alpha(masked) - e_alpha(hmm) > 0",
   "value": 0.07310334232813687,
   "ci95": [
    0.02445909669499352,
    0.1043134567542911
   ],
   "per_seed": [
    0.09177951297339859,
    0.084250346031288,
    0.05276182670617591
   ],
   "every_seed": true,
   "verdict": "SUPPORTED",
   "named": null
  },
  "G4": {
   "claim": "the substitution is sequential structure: e_alpha(iid) - e_alpha(hmm) > 0",
   "value": 0.08821600132004703,
   "ci95": [
    0.04271741928679823,
    0.13075905029732582
   ],
   "per_seed": [
    0.09109660679780535,
    0.10981836194009803,
    0.054730036687733186
   ],
   "every_seed": true,
   "verdict": "SUPPORTED"
  },
  "G5": {
   "claim": "the bill has a share-independent part: e_alpha below alpha 0.2 exceeds e_alpha above",
   "value": 0.43816145371934,
   "ci95": [
    0.370399778271951,
    0.5654087145420681
   ],
   "per_seed": [
    0.5103998535725082,
    0.47863847772478857,
    0.4443353652012084
   ],
   "every_seed": true,
   "verdict": "SUPPORTED"
  },
  "intervals": {
   "e_alpha|hmm|tuned": [
    0.3294156905996176,
    0.4019095655373992
   ],
   "e_K|hmm|tuned": [
    0.5129285460213546,
    0.7557250980874285
   ],
   "E|hmm|tuned": [
    0.49778750507734776,
    0.7014545822176234
   ],
   "e_alpha|iid|tuned": [
    0.4270620253189635,
    0.47262184884437025
   ],
   "e_K|iid|tuned": [
    0.46205722223032086,
    0.9029082252431873
   ],
   "E|iid|tuned": [
    0.4966558147388618,
    1.0196910298497102
   ],
   "e_alpha|masked|tuned": [
    0.3906627658544415,
    0.45781924738278174
   ],
   "e_K|masked|tuned": [
    0.23118523290709098,
    0.6301805431795531
   ],
   "E|masked|tuned": [
    0.6802566923231435,
    1.9115679383228188
   ],
   "e_alpha|hmm|x4": [
    0.36961494566478265,
    0.3988464713759987
   ],
   "e_K|hmm|x4": [
    0.5170897839168705,
    0.6287832224802551
   ],
   "E|hmm|x4": [
    0.6093759511781591,
    0.7414163387204606
   ],
   "e_alpha_high|hmm|tuned": [
    0.010094788052524981,
    0.16483427554682753
   ],
   "e_alpha_low|hmm|tuned": [
    0.510543807179548,
    0.5922731330035645
   ]
  },
  "bootstrap": {
   "draws": 20000,
   "degenerate": 0
  }
 }
}
experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/gates.json
{
 "eps_star": 0.1,
 "verdicts": {
  "G1": "SUPPORTED",
  "G2": "SUPPORTED",
  "G3": "SUPPORTED",
  "G4": "SUPPORTED",
  "G5": "SUPPORTED"
 },
 "detail": {
  "G1": {
   "claim": "all-target data bill scales up with batch size: e_B(alpha=1) > 0.25",
   "value": 0.6190673911749283,
   "ci95": [
    0.5759676862949751,
    0.6734518644908815
   ],
   "per_seed": [
    0.578304398237764,
    0.6405339464727283,
    0.6383634723414178
   ],
   "verdict": "SUPPORTED"
  },
  "G2": {
   "claim": "disjoint-HMM target-share elasticity rises at small batch: e_alpha(hmm, B=16) - e_alpha(hmm, B=128) >= 0.10",
   "value": 0.3104040163450075,
   "ci95": [
    0.18889389190388273,
    0.44509982423205263
   ],
   "per_seed": [
    0.2561455795905209,
    0.38488842211774327,
    0.28832964613048506
   ],
   "verdict": "SUPPORTED"
  },
  "G3": {
   "claim": "zero-shot critical-batch step law T0(128)*(B/128)+T1/alpha beats fixed-token-floor null on held-out B in {16, 64}",
   "value": 0.2987432113029317,
   "ci95": [
    0.04858767863653113,
    0.4389416589835651
   ],
   "per_seed": [
    0.19842724965605696,
    0.37410608698904035,
    0.40475111149794984
   ],
   "verdict": "SUPPORTED"
  },
  "G4": {
   "claim": "pure-batch masked target-share elasticity rises at small batch: e_alpha(masked, B=16) - e_alpha(masked, B=128) >= 0.10",
   "value": 0.23301034112600988,
   "ci95": [
    0.0843659128701355,
    0.2901359815313419
   ],
   "per_seed": [
    0.2965068352370299,
    0.1541136645082557,
    0.2419875205818689
   ],
   "verdict": "SUPPORTED"
  },
  "G5": {
   "claim": "extended validation-tuned LR [0.25x..32x] at B=128 raises e_alpha(hmm) over fixed 4x by >= 0.05",
   "value": 0.1499888881592124,
   "ci95": [
    0.08407144869566274,
    0.23133513846717668
   ],
   "per_seed": [
    0.12656595545724958,
    0.19203957417068707,
    0.0959071076836791
   ],
   "verdict": "SUPPORTED"
  },
  "intervals": {
   "e_B|alpha1": [
    0.5759676862949751,
    0.6734518644908815
   ],
   "e_K|alpha1": [
    0.03669141943811048,
    0.18825435389625952
   ],
   "e_alpha|hmm|B16": [
    0.4777812784880075,
    0.6873023365891465
   ],
   "e_K|hmm|B16": [
    0.42068960642569597,
    0.7347968771400993
   ],
   "E|hmm|B16": [
    0.7337713195478843,
    1.5263739830503529
   ],
   "e_alpha|hmm|B64": [
    0.2877291259888186,
    0.40556414276007624
   ],
   "e_K|hmm|B64": [
    0.15285825881170878,
    0.5095788077798658
   ],
   "E|hmm|B64": [
    0.6611961321729357,
    2.3954856374281395
   ],
   "e_alpha|hmm|B128": [
    0.17895055864176274,
    0.4492435810246172
   ],
   "e_K|hmm|B128": [
    0.11427125177334804,
    0.5194838282905262
   ],
   "E|hmm|B128": [
    0.3829463839390294,
    3.777544079733581
   ],
   "e_alpha|masked|B16": [
    0.5915439595889385,
    0.8246121625305697
   ],
   "e_K|masked|B16": [
    0.3717011699561377,
    0.790680041447967
   ],
   "E|masked|B16": [
    0.74814580940433,
    2.1467122291433003
   ],
   "e_alpha|masked|B64": [
    0.41693190447507544,
    0.6958921418533328
   ],
   "e_K|masked|B64": [
    0.04914608156147143,
    0.5675458011354428
   ],
   "E|masked|B64": [
    0.7401870493576295,
    14.15966684918548
   ],
   "e_alpha|masked|B128": [
    0.3684955864677304,
    0.5541621422188232
   ],
   "e_K|masked|B128": [
    -0.24257297350023974,
    0.18296427641284635
   ],
   "E|masked|B128": [
    2.083318025435595,
    1e+300
   ],
   "G3_rmse_step": [
    0.4480853553284451,
    0.8194246259200338
   ],
   "G3_rmse_tok": [
    0.7586957328618029,
    0.8927737529960975
   ],
   "e_alpha|hmm|B128_val_tuned": [
    0.2540714941877513,
    0.3257256832822797
   ],
   "e_alpha|hmm|B128_x4": [
    0.07269107508268687,
    0.22335214494120392
   ]
  },
  "bootstrap": {
   "draws": 20000,
   "degenerate": 0
  }
 }
}
experiments/27_exp25_step_law_and_lr_edge_reanalysis_start_01Dec2026/expt_v1/results/summary27.json
{
 "status": "EXPLORATORY",
 "date": "12-01-2026",
 "harness": "no LLM, python on skampere1",
 "source_runs": 2880,
 "bootstrap": {
  "draws": 20000,
  "degenerate": 0,
  "seed": 27120126
 },
 "point": {
  "geo|hmm|T0_M": 12.541030454285941,
  "geo|hmm|T1_M": 0.9170784938937312,
  "geo|hmm|f0": 0.931856808603279,
  "geo|hmm|S0_steps": 802.6259490743003,
  "geo|hmm|Bcrit_docs": 9.360159649263949,
  "geo|hmm|rms_ln": 0.02185294254951474,
  "nl_tobit|hmm|f0": 0.9318568111829332,
  "nl_tobit|hmm|Bcrit_docs": 9.360159269010543,
  "geo_interior|hmm|f0": 0.9391939758040622,
  "delta_f0_interior_minus_full|hmm": 0.007337167200783146,
  "e_alpha_interior|hmm": 0.33603699231210804,
  "extrap002|hmm|rmse_two_term": 0.32604876610637273,
  "extrap002|hmm|rmse_power": 0.5805996637400808,
  "extrap002|hmm|reduction": 0.4384275664128937,
  "geo|iid|T0_M": 11.963985632497737,
  "geo|iid|T1_M": 1.3817471897369331,
  "geo|iid|f0": 0.8964652441239591,
  "geo|iid|S0_steps": 765.6950804798552,
  "geo|iid|Bcrit_docs": 14.783003400297748,
  "geo|iid|rms_ln": 0.036088300922081755,
  "nl_tobit|iid|f0": 0.8964652411718792,
  "nl_tobit|iid|Bcrit_docs": 14.783003870485357,
  "geo_interior|iid|f0": 0.9162189977755917,
  "delta_f0_interior_minus_full|iid": 0.019753753651632566,
  "e_alpha_interior|iid": 0.40508341107571155,
  "extrap002|iid|rmse_two_term": 0.38252029270027443,
  "extrap002|iid|rmse_power": 0.5509598277092793,
  "extrap002|iid|reduction": 0.3057201751157147,
  "geo|masked|T0_M": 12.608602827423917,
  "geo|masked|T1_M": 1.330383282029318,
  "geo|masked|f0": 0.9045566677818073,
  "geo|masked|S0_steps": 806.9505809551307,
  "geo|masked|Bcrit_docs": 13.50578350595446,
  "geo|masked|rms_ln": 0.0352076700159827,
  "nl_tobit|masked|f0": 0.9045566660152958,
  "nl_tobit|masked|Bcrit_docs": 13.505783782301535,
  "geo_interior|masked|f0": 0.9239274981182853,
  "delta_f0_interior_minus_full|masked": 0.019370830336478018,
  "e_alpha_interior|masked": 0.39026400699547636,
  "extrap002|masked|rmse_two_term": 0.32008293417947636,
  "extrap002|masked|rmse_power": 0.5536980157977196,
  "extrap002|masked|reduction": 0.42191785947015015,
  "geo|hmm|S|T0_M": 8.445472122523652,
  "geo|hmm|S|T1_M": 0.967283982306552,
  "geo|hmm|S|f0": 0.8972369015478702,
  "geo|hmm|S|Bcrit_docs": 14.660204656295923,
  "geo|hmm|M|T0_M": 18.11972264068572,
  "geo|hmm|M|T1_M": 0.8268689793457249,
  "geo|hmm|M|f0": 0.9563579035254283,
  "geo|hmm|M|Bcrit_docs": 5.841106481321252,
  "nl_tobit_fixed|hmm|x0.5|f0": 0.9164575238757718,
  "nl_tobit_fixed|hmm|x1|f0": 0.9370614431639217,
  "nl_tobit_fixed|hmm|x2|f0": 0.9378897963495948,
  "nl_tobit_fixed|hmm|x4|f0": 0.9236125486168654,
  "nl_tobit_fixed|hmm|x8|f0": 0.8875178964629424,
  "nl_tobit_nonedge_cells|hmm|f0": 0.8984311149157316,
  "nl_tobit_nonedge_cells|hmm|n_runs": 81.0,
  "loso_cv|hmm|nl_f0": 0.9302318477780364,
  "loso_cv|hmm|delta_nl_f0_minus_insample": -0.0016249634048968176,
  "loso_cv|hmm|e_alpha": 0.37205705253294574,
  "geo|iid|S|T0_M": 7.434452507316432,
  "geo|iid|S|T1_M": 1.528905813378387,
  "geo|iid|S|f0": 0.8294271233307261,
  "geo|iid|S|Bcrit_docs": 26.323383452895865,
  "geo|iid|M|T0_M": 18.19956589073142,
  "geo|iid|M|T1_M": 1.1724963154913752,
  "geo|iid|M|f0": 0.9394748838296245,
  "geo|iid|M|Bcrit_docs": 8.246324625760867,
  "nl_tobit_fixed|iid|x0.5|f0": 0.8900382928488749,
  "nl_tobit_fixed|iid|x1|f0": 0.918535639390572,
  "nl_tobit_fixed|iid|x2|f0": 0.9133681060210044,
  "nl_tobit_fixed|iid|x4|f0": 0.8390484668256343,
  "nl_tobit_fixed|iid|x8|f0": 0.6316244797971852,
  "nl_tobit_nonedge_cells|iid|f0": 0.8795177660516543,
  "nl_tobit_nonedge_cells|iid|n_runs": 117.0,
  "loso_cv|iid|nl_f0": 0.8900108697410168,
  "loso_cv|iid|delta_nl_f0_minus_insample": -0.00645437143086236,
  "loso_cv|iid|e_alpha": 0.4664384301172922,
  "geo|masked|S|T0_M": 7.9488328669767485,
  "geo|masked|S|T1_M": 1.2326331453851112,
  "geo|masked|S|f0": 0.8657476764902792,
  "geo|masked|S|Bcrit_docs": 19.849082909363396,
  "geo|masked|M|T0_M": 19.61662133980794,
  "geo|masked|M|T1_M": 1.383144602381698,
  "geo|masked|M|f0": 0.9341352372121974,
  "geo|masked|M|Bcrit_docs": 9.025127520078374,
  "nl_tobit_fixed|masked|x0.5|f0": 0.8420414176416486,
  "nl_tobit_fixed|masked|x1|f0": 0.8857105482293359,
  "nl_tobit_fixed|masked|x2|f0": 0.9234714682522255,
  "nl_tobit_fixed|masked|x4|f0": 0.9111216610594828,
  "nl_tobit_fixed|masked|x8|f0": 0.7542067981322019,
  "nl_tobit_nonedge_cells|masked|f0": 0.9177927849235031,
  "nl_tobit_nonedge_cells|masked|n_runs": 81.0,
  "loso_cv|masked|nl_f0": 0.9009285314315375,
  "loso_cv|masked|delta_nl_f0_minus_insample": -0.0036281345837583245,
  "loso_cv|masked|e_alpha": 0.44528866629003566
 },
 "ci95": {
  "geo|hmm|T0_M": [
   10.399468371310563,
   13.43820352697767
  ],
  "geo|hmm|T1_M": [
   0.7825348636604809,
   0.9700885791641882
  ],
  "geo|hmm|f0": [
   0.9193390669796186,
   0.9421598132556902
  ],
  "geo|hmm|S0_steps": [
   665.565975763876,
   860.0450257265709
  ],
  "geo|hmm|Bcrit_docs": [
   7.858055288612101,
   11.230458703913323
  ],
  "geo|hmm|rms_ln": [
   0.014179163060686666,
   0.06326331238127882
  ],
  "nl_tobit|hmm|f0": [
   0.9193390632672482,
   0.9421598153708609
  ],
  "nl_tobit|hmm|Bcrit_docs": [
   7.858054983607575,
   11.23045926613794
  ],
  "geo_interior|hmm|f0": [
   0.9306924695089569,
   0.9487736553893756
  ],
  "delta_f0_interior_minus_full|hmm": [
   0.0017459429742675558,
   0.01794353490730416
  ],
  "e_alpha_interior|hmm": [
   0.30508484269417635,
   0.3615108980835889
  ],
  "extrap002|hmm|rmse_two_term": [
   0.21194601169260213,
   0.43928996334252646
  ],
  "extrap002|hmm|rmse_power": [
   0.48409159945109626,
   0.7241736387871704
  ],
  "extrap002|hmm|reduction": [
   0.3240925467744368,
   0.6160335620891195
  ],
  "geo|iid|T0_M": [
   9.965817627699431,
   13.00020211815364
  ],
  "geo|iid|T1_M": [
   1.0922814268658463,
   1.6031325671901537
  ],
  "geo|iid|f0": [
   0.8867210224179164,
   0.9076237317939121
  ],
  "geo|iid|S0_steps": [
   637.8123281727636,
   832.0129355618329
  ],
  "geo|iid|Bcrit_docs": [
   13.02760374831635,
   16.352052972612285
  ],
  "geo|iid|rms_ln": [
   0.01747819015094677,
   0.0779499488295687
  ],
  "nl_tobit|iid|f0": [
   0.8867210187286861,
   0.9076237305565967
  ],
  "nl_tobit|iid|Bcrit_docs": [
   13.027603940571831,
   16.352053573193466
  ],
  "geo_interior|iid|f0": [
   0.8980050720605485,
   0.9311952138411393
  ],
  "delta_f0_interior_minus_full|iid": [
   0.0077073110863687955,
   0.032365469717132944
  ],
  "e_alpha_interior|iid": [
   0.36220646995549094,
   0.44836499041443445
  ],
  "extrap002|iid|rmse_two_term": [
   0.2407553437144065,
   0.5065142847386402
  ],
  "extrap002|iid|rmse_power": [
   0.4762619905492102,
   0.7609471258610152
  ],
  "extrap002|iid|reduction": [
   0.1540846516162554,
   0.5270383125057381
  ],
  "geo|masked|T0_M": [
   10.7288637067998,
   13.632696586321439
  ],
  "geo|masked|T1_M": [
   1.0341688346080664,
   1.5012256530681194
  ],
  "geo|masked|f0": [
   0.8961125201766433,
   0.9241187233767244
  ],
  "geo|masked|S0_steps": [
   686.6472772351872,
   872.4925815245721
  ],
  "geo|masked|Bcrit_docs": [
   10.510341541710956,
   14.839205030600843
  ],
  "geo|masked|rms_ln": [
   0.018663160741200894,
   0.07180783946934068
  ],
  "nl_tobit|masked|f0": [
   0.8961125180524967,
   0.9241187210997949
  ],
  "nl_tobit|masked|Bcrit_docs": [
   10.510341882985587,
   14.839205369187152
  ],
  "geo_interior|masked|f0": [
   0.9108976880580355,
   0.9391281919429058
  ],
  "delta_f0_interior_minus_full|masked": [
   0.0042357776741263065,
   0.03171345551051985
  ],
  "e_alpha_interior|masked": [
   0.3493196924933174,
   0.422652001732345
  ],
  "extrap002|masked|rmse_two_term": [
   0.11342523889719872,
   0.5213325736247993
  ],
  "extrap002|masked|rmse_power": [
   0.41383838645412224,
   0.7012939345343348
  ],
  "extrap002|masked|reduction": [
   0.26451928013400927,
   0.7755331469904717
  ],
  "loso_cv|hmm|nl_f0": [
   0.9132224058928797,
   0.9458532056918014
  ],
  "loso_cv|hmm|delta_nl_f0_minus_insample": [
   -0.009255427090671398,
   0.006786316281762295
  ],
  "loso_cv|iid|nl_f0": [
   0.8838747495484243,
   0.9078810590941404
  ],
  "loso_cv|iid|delta_nl_f0_minus_insample": [
   -0.01570326143750589,
   0.009058353349303716
  ],
  "loso_cv|masked|nl_f0": [
   0.8861989364605531,
   0.9167644162108658
  ],
  "loso_cv|masked|delta_nl_f0_minus_insample": [
   -0.0219744073044007,
   0.0018317818963856647
  ]
 },
 "per_seed": [
  {
   "geo|hmm|T0_M": 12.345838955301893,
   "geo|hmm|T1_M": 0.8701899424670783,
   "geo|hmm|f0": 0.9341564739909144,
   "geo|hmm|S0_steps": 790.1336931393212,
   "geo|hmm|Bcrit_docs": 9.022012439904076,
   "geo|hmm|rms_ln": 0.05086477327788306,
   "nl_tobit|hmm|f0": 0.9341564737359184,
   "nl_tobit|hmm|Bcrit_docs": 9.022012477306863,
   "geo_interior|hmm|f0": 0.9404117474640116,
   "delta_f0_interior_minus_full|hmm": 0.006255273473097178,
   "e_alpha_interior|hmm": 0.3281137209107701,
   "extrap002|hmm|rmse_two_term": 0.31550764645505536,
   "extrap002|hmm|rmse_power": 0.6190479380644551,
   "extrap002|hmm|reduction": 0.49033406452893347,
   "geo|iid|T0_M": 11.64567303516279,
   "geo|iid|T1_M": 1.3068803697848195,
   "geo|iid|f0": 0.8991024913060295,
   "geo|iid|S0_steps": 745.3230742504186,
   "geo|iid|Bcrit_docs": 14.364192333699547,
   "geo|iid|rms_ln": 0.052485463719200695,
   "nl_tobit|iid|f0": 0.8991024940254384,
   "nl_tobit|iid|Bcrit_docs": 14.36419190310741,
   "geo_interior|iid|f0": 0.9150110849132763,
   "delta_f0_interior_minus_full|iid": 0.015908593607246835,
   "e_alpha_interior|iid": 0.40577380614747705,
   "extrap002|iid|rmse_two_term": 0.4377378674118043,
   "extrap002|iid|rmse_power": 0.650004344998058,
   "extrap002|iid|reduction": 0.3265616287332478,
   "geo|masked|T0_M": 12.57630801117057,
   "geo|masked|T1_M": 1.387096759957308,
   "geo|masked|f0": 0.9006619959320089,
   "geo|masked|S0_steps": 804.8837127149164,
   "geo|masked|Bcrit_docs": 14.117687410075582,
   "geo|masked|rms_ln": 0.0395650084348789,
   "nl_tobit|masked|f0": 0.9006619963092108,
   "nl_tobit|masked|Bcrit_docs": 14.11768735055594,
   "geo_interior|masked|f0": 0.9201328129641805,
   "delta_f0_interior_minus_full|masked": 0.019470817032171572,
   "e_alpha_interior|masked": 0.3998660043270999,
   "extrap002|masked|rmse_two_term": 0.3607241982133869,
   "extrap002|masked|rmse_power": 0.6154124438835742,
   "extrap002|masked|reduction": 0.4138496843888487
  },
  {
   "geo|hmm|T0_M": 12.4525927414668,
   "geo|hmm|T1_M": 0.8323022440495313,
   "geo|hmm|f0": 0.9373497310323539,
   "geo|hmm|S0_steps": 796.9659354538752,
   "geo|hmm|Bcrit_docs": 8.555221346280952,
   "geo|hmm|rms_ln": 0.03335814474482688,
   "nl_tobit|hmm|f0": 0.9373497335035036,
   "nl_tobit|hmm|Bcrit_docs": 8.55522098627831,
   "geo_interior|hmm|f0": 0.9474698103792147,
   "delta_f0_interior_minus_full|hmm": 0.010120079346860877,
   "e_alpha_interior|hmm": 0.3119598651470552,
   "extrap002|hmm|rmse_two_term": 0.3269726560572981,
   "extrap002|hmm|rmse_power": 0.6055245624948401,
   "extrap002|hmm|reduction": 0.46001751818270076,
   "geo|iid|T0_M": 11.7268818158551,
   "geo|iid|T1_M": 1.3712004767667736,
   "geo|iid|f0": 0.8953128827462652,
   "geo|iid|S0_steps": 750.5204362147264,
   "geo|iid|Bcrit_docs": 14.966780068410618,
   "geo|iid|rms_ln": 0.028776273545329977,
   "nl_tobit|iid|f0": 0.8953128812992048,
   "nl_tobit|iid|Bcrit_docs": 14.966780299482423,
   "geo_interior|iid|f0": 0.917157267988746,
   "delta_f0_interior_minus_full|iid": 0.02184438524248078,
   "e_alpha_interior|iid": 0.4046985559584166,
   "extrap002|iid|rmse_two_term": 0.423849012426984,
   "extrap002|iid|rmse_power": 0.6406756733228701,
   "extrap002|iid|reduction": 0.33843435910608677,
   "geo|masked|T0_M": 12.805528717170835,
   "geo|masked|T1_M": 1.297851288583345,
   "geo|masked|f0": 0.9079758690431782,
   "geo|masked|S0_steps": 819.5538378989335,
   "geo|masked|Bcrit_docs": 12.972909483691407,
   "geo|masked|rms_ln": 0.03933288709400765,
   "nl_tobit|masked|f0": 0.9079758672599443,
   "nl_tobit|masked|Bcrit_docs": 12.972909760557437,
   "geo_interior|masked|f0": 0.925656489557663,
   "delta_f0_interior_minus_full|masked": 0.017680620514484824,
   "e_alpha_interior|masked": 0.38593382369562784,
   "extrap002|masked|rmse_two_term": 0.27346442521245556,
   "extrap002|masked|rmse_power": 0.5116803512745354,
   "extrap002|masked|reduction": 0.4655561337634171
  },
  {
   "geo|hmm|T0_M": 11.999905253313552,
   "geo|hmm|T1_M": 0.9549805907381562,
   "geo|hmm|f0": 0.9262841369477107,
   "geo|hmm|S0_steps": 767.9939362120673,
   "geo|hmm|Bcrit_docs": 10.186540062950112,
   "geo|hmm|rms_ln": 0.02192739542233002,
   "nl_tobit|hmm|f0": 0.926284136292024,
   "nl_tobit|hmm|Bcrit_docs": 10.186540160767931,
   "geo_interior|hmm|f0": 0.9331749340349326,
   "delta_f0_interior_minus_full|hmm": 0.006890797087221845,
   "e_alpha_interior|hmm": 0.35507263299578407,
   "extrap002|hmm|rmse_two_term": 0.32706270955378147,
   "extrap002|hmm|rmse_power": 0.5963536658739031,
   "extrap002|hmm|reduction": 0.4515625068314115,
   "geo|iid|T0_M": 11.68554040044845,
   "geo|iid|T1_M": 1.2324993539785551,
   "geo|iid|f0": 0.904590837510298,
   "geo|iid|S0_steps": 747.8745856287009,
   "geo|iid|Bcrit_docs": 13.500438311197039,
   "geo|iid|rms_ln": 0.021812020132646975,
   "nl_tobit|iid|f0": 0.9045908304853877,
   "nl_tobit|iid|Bcrit_docs": 13.500439410067234,
   "geo_interior|iid|f0": 0.9224969794691471,
   "delta_f0_interior_minus_full|iid": 0.017906141958849098,
   "e_alpha_interior|iid": 0.3882724939763717,
   "extrap002|iid|rmse_two_term": 0.37496562725276217,
   "extrap002|iid|rmse_power": 0.5388441690197714,
   "extrap002|iid|reduction": 0.30412974880126453,
   "geo|masked|T0_M": 12.341963511182506,
   "geo|masked|T1_M": 1.2737729831233624,
   "geo|masked|f0": 0.9064484698528018,
   "geo|masked|S0_steps": 789.8856647156804,
   "geo|masked|Bcrit_docs": 13.210454049071236,
   "geo|masked|rms_ln": 0.03733052795675728,
   "nl_tobit|masked|f0": 0.9064484701864449,
   "nl_tobit|masked|Bcrit_docs": 13.210453997094874,
   "geo_interior|masked|f0": 0.9250717547355245,
   "delta_f0_interior_minus_full|masked": 0.01862328488272269,
   "e_alpha_interior|masked": 0.3863983850614045,
   "extrap002|masked|rmse_two_term": 0.309530495005322,
   "extrap002|masked|rmse_power": 0.5456901061096536,
   "extrap002|masked|reduction": 0.4327723894207395
  }
 ],
 "independent_fit": {
  "agree": true,
  "worst_relative": 8.100717707912741e-07,
  "disagreements": []
 },
 "audit_exp25": {
  "exp25_sha_files_verified": 6,
  "total_lr_cells": 64,
  "edge_lr_cells": 33,
  "cells_per_arm": {
   "none": 4,
   "hmm": 20,
   "iid": 20,
   "masked": 20
  },
  "prose_discrepancy_line85": "RESULTS_alpha_elasticity.md line 85 (report25.py line 338) states 'count of the 16 (size, n, alpha) cells per arm; alpha = 1 has 4', whereas each non-target condition actually has 20 (size, K, alpha<1) settings (2 sizes x 2 levels x 5 shares < 1; counts listed sum to 20, total 4 + 20*3 = 64).",
  "prose_discrepancy_line80": "RESULTS_alpha_elasticity.md line 80 (report25.py line 321) writes in a sentence about `masked` that 'T0 / 16,384 tokens per step approx 803 steps' using hmm's T0 = 12.54M (93.1%), whereas masked has T0 = 12.61M (90.4%, 807 steps)."
 },
 "wall_seconds": 943.94
}
experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/gates.json
{
 "eps_star": 0.1,
 "verdicts": {
  "G1": "SUPPORTED",
  "G2": "SUPPORTED",
  "G3": "NOT_ESTABLISHED",
  "G4": "NOT_SUPPORTED",
  "G5": "SUPPORTED"
 },
 "detail": {
  "G1": {
   "claim": "all-target data bill scales up with batch size under cosine decay: e_B(cosine, alpha=1) > 0.25",
   "value": 0.5901001913185733,
   "ci95": [
    0.5534406280540546,
    0.6525461898459457
   ],
   "per_replicate": [
    0.6575082203046907,
    0.5784228440592305,
    0.5511256815544877
   ],
   "verdict": "SUPPORTED"
  },
  "G2": {
   "claim": "target-share elasticity rises at small batch under cosine decay: e_alpha(cosine, B=16) - e_alpha(cosine, B=128) >= 0.10",
   "value": 0.10774657246651698,
   "ci95": [
    0.058142194107334566,
    0.1618813006180812
   ],
   "per_replicate": [
    0.18656695361271514,
    0.06553182921536871,
    0.0834372919566857
   ],
   "verdict": "SUPPORTED"
  },
  "G3": {
   "claim": "B=128 dilution elasticity is schedule-invariant within (-0.15, +0.15): e_alpha(cosine, 128) - e_alpha(constant, 128)",
   "value": 0.10570203211159623,
   "ci95": [
    0.04558569018337144,
    0.16063274389184318
   ],
   "per_replicate": [
    0.07031747210029621,
    0.11742921279909663,
    0.13386011121743796
   ],
   "verdict": "NOT_ESTABLISHED"
  },
  "G4": {
   "claim": "B=16 dilution elasticity is schedule-invariant within (-0.15, +0.15): e_alpha(cosine, 16) - e_alpha(constant, 16)",
   "value": -0.23352300568474416,
   "ci95": [
    -0.27494598093641287,
    -0.16514706237674381
   ],
   "per_replicate": [
    -0.16483101854614868,
    -0.27494597020550493,
    -0.20744779983269335
   ],
   "verdict": "NOT_SUPPORTED"
  },
  "G5": {
   "claim": "zero-shot critical-batch step law under cosine decay beats token-floor law on held-out B=16 by >= 0.20",
   "value": 0.4278679816098192,
   "ci95": [
    0.3888666830452674,
    0.49762083413226543
   ],
   "per_replicate": [
    0.4821558525243379,
    0.46112990082649563,
    0.39670233561464463
   ],
   "verdict": "SUPPORTED"
  },
  "intervals": {
   "e_B|alpha1|constant": [
    0.6195780588686711,
    0.6639136748576946
   ],
   "e_K|alpha1|constant": [
    0.2880431718170558,
    0.4873563052823549
   ],
   "e_alpha|constant|B16": [
    0.7143861419518013,
    0.7726414866301172
   ],
   "e_K|constant|B16": [
    0.6590159269903346,
    1.1477928507923247
   ],
   "E|constant|B16": [
    0.6223998881493803,
    1.1499470462005237
   ],
   "e_alpha|constant|B128": [
    0.274163925231561,
    0.3406571201095795
   ],
   "e_K|constant|B128": [
    0.3034142667254797,
    0.4963152716913557
   ],
   "E|constant|B128": [
    0.5669320558212937,
    1.1231831266855672
   ],
   "delta_B|constant": [
    0.41908932284965283,
    0.4566832878404135
   ],
   "rmse_step|constant": [
    0.3798284735549159,
    0.5744040612904258
   ],
   "rmse_tok|constant": [
    0.9121255748230037,
    1.1479259771064259
   ],
   "R_step_vs_tok|constant": [
    0.37782617903416615,
    0.6670946715432075
   ],
   "e_B|alpha1|cosine": [
    0.5534406280540546,
    0.6525461898459457
   ],
   "e_K|alpha1|cosine": [
    0.6954268105931941,
    1.1245635735218538
   ],
   "e_alpha|cosine|B16": [
    0.48071169472443803,
    0.5770539192146682
   ],
   "e_K|cosine|B16": [
    0.5201401741512867,
    1.1714426308686587
   ],
   "E|cosine|B16": [
    0.44807002134446233,
    1.0415005733750917
   ],
   "e_alpha|cosine|B128": [
    0.38053679659307743,
    0.44110420059461614
   ],
   "e_K|cosine|B128": [
    0.645071868571939,
    1.0107354459302924
   ],
   "E|cosine|B128": [
    0.4211866511752404,
    0.6090247170115333
   ],
   "delta_B|cosine": [
    0.058142194107334566,
    0.1618813006180812
   ],
   "rmse_step|cosine": [
    0.5316236224348291,
    0.667228519611385
   ],
   "rmse_tok|cosine": [
    1.0429544321636812,
    1.0965480365311662
   ],
   "R_step_vs_tok|cosine": [
    0.3888666830452674,
    0.49762083413226543
   ],
   "mean_lnT_cosine_minus_constant": [
    -1.1953035225640063,
    -1.1226456675063285
   ]
  },
  "bootstrap": {
   "draws": 20000,
   "degenerate": 0
  }
 }
}

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'from pathlib import Path
import json
for pat in ['\\''13_*/expt_v1/results/gpu/gates.json'\\'','\\''13_*/AT*/partA_E.json'\\'','\\''22b_*/expt_v1/results_farmshare/analysis.json'\\'','\\''24_*/expt_v1/results/gates.json'\\'','\\''25_*/expt_v1/results/gates.json'\\'','\\''26_*/expt_v1/results/gates.json'\\'','\\''27_*/expt_v1/results/summary27.json'\\'']:
 p=next(Path('\\''experiments'\\'').glob(pat));d=json.loads(p.read_text());print('\\''\\nFILE'\\'',p)
 if pat.startswith('\\''13_*/expt'\\''):print('\\''G1'\\'',d['\\''detail'\\'']['\\''pooled'\\'']['\\''G1'\\'']); print('\\''G6'\\'',d['\\''detail'\\''].get('\\''G6'\\''))
 elif '\\''partA'\\'' in pat:
  print([(k,v) for k,v in d.items() if '\\''pool'\\'' in k.lower()])
 elif pat.startswith('\\''27_'\\''):print('\\''f0'\\'',{k:v for k,v in d.get('\\''point'\\'',d.get('\\''points'\\'',{})).items() if '\\''f0'\\'' in k})
 else:
  def prune(x):
   if isinstance(x,dict):return {k:prune(v) for k,v in x.items() if not any(t in k for t in ['\\''per_seed'\\'','\\''per_replicate'\\'','\\''per_split'\\'','\\''per_task'\\'','\\''per_item'\\'','\\''bootstrap_values'\\'','\\''intervals'\\'','\\''predictions'\\'','\\''observations'\\''])}
   if isinstance(x,list) and len(x)>10:return ['\\''list length '\\''+str(len(x))]
   return x
  print(json.dumps(prune(d),separators=('\\'','\\'','\\'':'\\''))[:12500])
'" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 1053ms:

FILE experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/gates.json
G1 {'M_K': 7.569690842345815, 'ci95_seed': [7.161632558313035, 8.394354206955924], 'ci95_two_stage': [6.482751234908252, 8.630382030773086], 'per_seed': [7.161632558313035, 7.214979513020757, 8.394354206955924], 'censoring_all': {'ok': 176, 'left': 0, 'right': 184}, 'threshold': 2.0, 'every_seed': True, 'verdict': 'SUPPORTED'}
G6 None

FILE experiments/13_ginc_hmm_complexity_vs_alignment/AT1346_censoring_reanalysis/partA_E.json
[('0.02|pooled|n', {'n_cells': 360, 'right': 184, 'left': 0, 'B': 300, 'ea': 1.036670438940315, 'ea_ci': [1.0228766953244208, 1.0509417433594157], 'eK': 0.9533777094796573, 'eK_ci': [0.9323310263208832, 0.9729128644908279], 'E': 1.087365929193077, 'E_ci': [1.0575818661987524, 1.119329618409419], 'E_boot_median': 1.088186460638319, 'frac_eK_le0': 0.0, 'inter_ea': 1.2515036623293931, 'inter_eK': 1.1937891852444633, 'inter_E': 1.0483456189738485, 'inter_E_ci': [1.0273598836495248, 1.072660597119051], 'inter_coef': -0.26619534938390854, 'inter_coef_ci': [-0.30909100940513895, -0.2290113827901956]}), ('0.02|pooled|Kb', {'n_cells': 360, 'right': 184, 'left': 0, 'B': 300, 'ea': 1.0367116896301618, 'ea_ci': [1.022728943136374, 1.0513715846714335], 'eK': 0.9021093893869052, 'eK_ci': [0.8834027831173983, 0.9203297736058323], 'E': 1.1492084018045035, 'E_ci': [1.11910270911852, 1.1843466474817068], 'E_boot_median': 1.1492084140337329, 'frac_eK_le0': 0.0, 'inter_ea': 1.250683696626775, 'inter_eK': 1.1284806640783234, 'inter_E': 1.108289877211374, 'inter_E_ci': [1.0857786272447083, 1.1330546619224235], 'inter_coef': -0.25099347656399573, 'inter_coef_ci': [-0.28710242399981306, -0.21228797372836936]}), ('0.05|pooled|n', {'n_cells': 360, 'right': 47, 'left': 0, 'B': 300, 'ea': 0.6786413101897084, 'ea_ci': [0.6579456087085247, 0.6983379741226284], 'eK': 0.6607881255865065, 'eK_ci': [0.6368804826654564, 0.6801457184018169], 'E': 1.0270180166862952, 'E_ci': [0.9863679406847926, 1.0731783121625], 'E_boot_median': 1.0292121206960152, 'frac_eK_le0': 0.0, 'inter_ea': 0.7071236851896398, 'inter_eK': 0.6935526570190196, 'inter_E': 1.0195674085208617, 'inter_E_ci': [0.9807555906950368, 1.0638827951669265], 'inter_coef': -0.3325604193795738, 'inter_coef_ci': [-0.3571931689386339, -0.3072344794154966]}), ('0.05|pooled|Kb', {'n_cells': 360, 'right': 47, 'left': 0, 'B': 300, 'ea': 0.678623584282362, 'ea_ci': [0.6598088937229161, 0.6986221663336873], 'eK': 0.625439974676141, 'eK_ci': [0.6085759273844077, 0.6426060068149555], 'E': 1.0850339149392554, 'E_ci': [1.0381678017072782, 1.1289706502426287], 'E_boot_median': 1.0834242514547927, 'frac_eK_le0': 0.0, 'inter_ea': 0.7069932924833529, 'inter_eK': 0.6562984126638053, 'inter_E': 1.0772436422842857, 'inter_E_ci': [1.0326174696931687, 1.119219343853024], 'inter_coef': -0.31465320714476347, 'inter_coef_ci': [-0.3371192342625924, -0.29447398299139876]}), ('0.1|pooled|n', {'n_cells': 360, 'right': 6, 'left': 0, 'B': 300, 'ea': 0.4359877347327173, 'ea_ci': [0.41354319036529136, 0.4591231101321193], 'eK': 0.44586197087657614, 'eK_ci': [0.4391314075086947, 0.4526006776468969], 'E': 0.9778536031578431, 'E_ci': [0.9267521491698064, 1.031911643273155], 'E_boot_median': 0.9774300147418786, 'frac_eK_le0': 0.0, 'inter_ea': 0.43568188042078215, 'inter_eK': 0.44550628060085773, 'inter_E': 0.9779477852325105, 'inter_E_ci': [0.9268183613369786, 1.0320254526379267], 'inter_coef': -0.2669521620204293, 'inter_coef_ci': [-0.2888033660062901, -0.24619890359953056]}), ('0.1|pooled|Kb', {'n_cells': 360, 'right': 6, 'left': 0, 'B': 300, 'ea': 0.4359878851965517, 'ea_ci': [0.4132661337634891, 0.45807476852033596], 'eK': 0.4219828379611917, 'eK_ci': [0.4157228703783786, 0.4282880297937281], 'E': 1.0331886654514797, 'E_ci': [0.9739203012058918, 1.0859427451744144], 'E_boot_median': 1.0312842628042078, 'frac_eK_le0': 0.0, 'inter_ea': 0.4356817582142376, 'inter_eK': 0.42164616802246924, 'inter_E': 1.0332876028675788, 'inter_E_ci': [0.9739800641615675, 1.086065450695629], 'inter_coef': -0.2526930613483801, 'inter_coef_ci': [-0.273233144699261, -0.233182232608695]})]

FILE experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/analysis.json
{"by_arm":{"vision":{"P1_shuffled_p0_transfer":{"ci95":[-0.015141271173284771,0.010266986434923577],"ci95_unit":[-0.01756320358679933,0.014521755738290695],"mean":-0.002077369930889167,"n":200,"n_splits":10},"P2_P3_real_p0":{"n":200,"n_splits":10,"r2_complexity":0.009574549226384033,"r2_diff":0.2138305241910892,"r2_diff_ci95":[0.14126636700577092,0.294450526399176],"r2_diff_ci95_unit":[0.13414809189245255,0.2875345117516057],"r2_structure":0.22340507341747323,"rho":0.4878907461460518,"rho_ci95":[0.37746811049156137,0.5945440635566533],"rho_ci95_unit":[0.36487508477722785,0.5948685469682625]},"descriptive":{"class_level_rho":{"ci95":[0.3195960333787683,0.6431667162427064],"n":100,"rho":0.4962856285628563},"rho_splits_0_4":{"n":100,"rho":0.4839078425099563},"rho_splits_5_9":{"n":100,"rho":0.48694561624408783},"seed_reliability_real":{"n":200,"rho_between_seeds":0.9608732306862975,"spearman_brown_mean_of_2":0.9800462525055695},"seed_reliability_shuffled":{"n":200,"rho_between_seeds":0.7809946333647675,"spearman_brown_mean_of_2":0.8770319895790625}},"p_dial":{"real/p=0":{"heldout_acc":0.36107500000000003,"indist_acc":0.6837000000000001,"transfer":{"ci95":[0.4714010812006722,0.5095609188464212],"ci95_unit":[0.4443419963640088,0.5390059734601111],"mean":0.49114963852456045,"n":200,"n_splits":10}},"real/p=1":{"heldout_acc":0.684975,"indist_acc":0.6394875,"transfer":{"ci95":[1.0502183193198362,1.1035721815735922],"ci95_unit":[1.042868096820455,1.1125406973570133],"mean":1.0776189697884162,"n":200,"n_splits":10}},"shuffled/p=0":{"heldout_acc":0.049025,"indist_acc":0.55671875,"transfer":{"ci95":[-0.014870835050727175,0.010257714579648646],"ci95_unit":[-0.017450231723869024,0.014807649789467183],"mean":-0.002077369930889167,"n":200,"n_splits":10}},"shuffled/p=1":{"heldout_acc":0.526775,"indist_acc":0.4781375,"transfer":{"ci95":[1.0681070311050578,1.159326281242435],"ci95_unit":[1.063579080716352,1.1658818121988104],"mean":1.114307405512838,"n":200,"n_splits":10}}},"pooled_real_shuffled_p0":{"n":400,"n_splits":10,"r2_complexity":0.004493787325607329,"r2_diff":0.5018827120292131,"r2_diff_ci95":[0.4594001223531861,0.54527389508113],"r2_diff_ci95_unit":[0.45144884905605476,0.5477866077048741],"r2_structure":0.5063764993548204,"rho":0.8041324591589912,"rho_ci95":[0.7756402462053892,0.8290687337991501],"rho_ci95_unit":[0.7681897958516402,0.8332392263315868]},"real_minus_shuffled_p0":0.49322700845544964,"real_p0_transfer":{"ci95":[0.47157052183376535,0.5094523846205398],"ci95_unit":[0.4440627069091304,0.5386843987786933],"mean":0.49114963852456045,"n":200,"n_splits":10},"secondary_real_p0":{"gzip_bits":{"n":200,"n_splits":10,"r2_complexity":0.009574549226384033,"r2_diff":0.0,"r2_diff_ci95":[0.0,0.0],"r2_diff_ci95_unit":[0.0,0.0],"r2_structure":0.009574549226384033,"rho":0.05981330566114592,"rho_ci95":[-0.004913301305032148,0.12432781551334167],"rho_ci95_unit":[-0.09463048736114023,0.20879416982471818]},"margin":{"n":200,"n_splits":10,"r2_complexity":0.009574549226384033,"r2_diff":0.2138305241910892,"r2_diff_ci95":[0.14024519230275778,0.2935065879088093],"r2_diff_ci95_unit":[0.13408033346486012,0.2895071664375967],"r2_structure":0.22340507341747323,"rho":0.4878907461460518,"rho_ci95":[0.3761501471274289,0.5939538943883729],"rho_ci95_unit":[0.36478349081030054,0.5962877839308671]},"nc_share":{"n":200,"n_splits":10,"r2_complexity":0.009574549226384033,"r2_diff":0.1717998147904515,"r2_diff_ci95":[0.12769352847557136,0.2198589616455653],"r2_diff_ci95_unit":[0.09375225957012454,0.2530948300162905],"r2_structure":0.18137436401683554,"rho":0.5248338721103889,"rho_ci95":[0.4455607997915141,0.5955894908686606],"rho_ci95_unit":[0.4147096988336365,0.6217979681154974]},"pad":{"n":200,"n_splits":10,"r2_complexity":0.009574549226384033,"r2_diff":0.11851065836269625,"r2_diff_ci95":[0.07644760318654159,0.16715343243550215],"r2_diff_ci95_unit":[0.03381796297606705,0.21226269522857752],"r2_structure":0.1280852075890803,"rho":-0.28777975894174973,"rho_ci95":[-0.3930003748987664,-0.19156549361713365],"rho_ci95_unit":[-0.42170532767916985,-0.14345848767438285]},"pixel_margin":{"n":200,"n_splits":10,"r2_complexity":0.009574549226384033,"r2_diff":0.19555013629710635,"r2_diff_ci95":[0.12370999025843482,0.26321814000881105],"r2_diff_ci95_unit":[0.11623183871777132,0.27244062281184966],"r2_structure":0.2051246855234904,"rho":0.4810858183673093,"rho_ci95":[0.38160228182100303,0.5734118597491514],"rho_ci95_unit":[0.3652750258713596,0.5823254200607968]}},"verdicts":{"P1":"SUPPORTED","P2":"NOT_SUPPORTED","P3":"SUPPORTED"}}},"n_runs":80,"qc":{"vis_real":{"best_epoch_at_last_eval_share":0.025,"indist_test_acc_mean":0.66159375,"indist_test_acc_min":0.62575,"train_sec_median":1482.2},"vis_shuf":{"best_epoch_at_last_eval_share":0.05,"indist_test_acc_mean":0.517428125,"indist_test_acc_min":0.4555,"train_sec_median":1452.9}},"qc_budget":{"budget_long_enough":true,"max_allowed":0.05,"vis_real_best_epoch_last_share":0.025},"runs_by_phase":{"vis_real":40,"vis_shuf":40},"structure_present":true,"units":["list length 800"]}

FILE experiments/24_similarity_alignment_complexity/expt_v1/results/gates.json
{"eps_star":0.1,"verdicts":{"G1":"NOT_ESTABLISHED","G2":"NOT_ESTABLISHED","G3":"NOT_ESTABLISHED","G4":"SUPPORTED","G5":"NOT_ESTABLISHED"},"detail":{"G1":{"e_alpha":{"copy20":0.1878532846131582,"copy50":0.5140069569336068,"family":0.5638387079828171,"disjoint":0.5217383720462915},"monotone":false,"delta":0.3338850874331333,"ci95":[0.30710512530508044,0.36145840939097773],"every_seed":true,"verdict":"NOT_ESTABLISHED"},"G2":{"E_disjoint":0.8721482045987764,"ci95_disjoint":[0.7959640992835636,0.9841034745200318],"E_copy20":0.9252765913370401,"ci95_copy20":[0.7079606527984932,1.253366841774474],"E":{"copy20":0.9252765913370401,"copy50":1.104993032262685,"family":0.9767871436867299,"disjoint":0.8721482045987764},"every_seed":false,"verdict":"NOT_ESTABLISHED","named":null},"G3":{"reduction":-0.29449751339770924,"ci95":[-0.3579367454002349,-0.24287330396255258],"rmse_alpha_only":0.40960899905299286,"rmse_similarity":0.5302378307394239,"threshold":0.1,"every_seed":false,"verdict":"NOT_ESTABLISHED"},"G4":{"e_K":{"copy20":0.20302392427512628,"copy50":0.46516760008982044,"family":0.5772380519410772,"disjoint":0.5982221476753625},"ci95":{"copy20":[0.1495373276528936,0.25827900307994484],"copy50":[0.3947814105498846,0.5371016178068858],"family":[0.5333222648622108,0.6254225346816801],"disjoint":[0.5276088931817647,0.6564887472342041]},"every_seed":true,"verdict":"SUPPORTED"},"G5":{"A":0.1355438420551305,"ci95_A":[0.1126717513078385,0.1649630829246543],"B":-0.02630149211718022,"ci95_B":[-0.05258882163039154,-0.004608804762142849],"delta":{"copy20":0.04978062906948716,"copy50":0.16757936828935754,"family":0.18927152880654685,"disjoint":0.16184533417231073},"every_seed":false,"verdict":"NOT_ESTABLISHED"},"bootstrap":{"draws":20000,"degenerate":0}}}

FILE experiments/25_alpha_elasticity_diagnosis/expt_v1/results/gates.json
{"eps_star":0.1,"verdicts":{"G1":"NOT_ESTABLISHED","G2":"SUPPORTED","G3":"SUPPORTED","G4":"SUPPORTED","G5":"SUPPORTED"},"detail":{"G1":{"claim":"one learning rate for every alpha biases e_alpha down: tuned minus reference > 0","value":-0.018710823407813104,"ci95":[-0.05006142973557415,0.015090229123515098],"every_seed":false,"verdict":"NOT_ESTABLISHED"},"G2":{"claim":"target-only learning is not purely token-limited: e_alpha(masked) < 1","value":0.4379507100091895,"ci95":[0.3906627658544415,0.45781924738278174],"every_seed":true,"verdict":"SUPPORTED","named":null},"G3":{"claim":"disjoint HMM distractors substitute for target data: e_alpha(masked) - e_alpha(hmm) > 0","value":0.07310334232813687,"ci95":[0.02445909669499352,0.1043134567542911],"every_seed":true,"verdict":"SUPPORTED","named":null},"G4":{"claim":"the substitution is sequential structure: e_alpha(iid) - e_alpha(hmm) > 0","value":0.08821600132004703,"ci95":[0.04271741928679823,0.13075905029732582],"every_seed":true,"verdict":"SUPPORTED"},"G5":{"claim":"the bill has a share-independent part: e_alpha below alpha 0.2 exceeds e_alpha above","value":0.43816145371934,"ci95":[0.370399778271951,0.5654087145420681],"every_seed":true,"verdict":"SUPPORTED"},"bootstrap":{"draws":20000,"degenerate":0}}}

FILE experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/gates.json
{"eps_star":0.1,"verdicts":{"G1":"SUPPORTED","G2":"SUPPORTED","G3":"SUPPORTED","G4":"SUPPORTED","G5":"SUPPORTED"},"detail":{"G1":{"claim":"all-target data bill scales up with batch size: e_B(alpha=1) > 0.25","value":0.6190673911749283,"ci95":[0.5759676862949751,0.6734518644908815],"verdict":"SUPPORTED"},"G2":{"claim":"disjoint-HMM target-share elasticity rises at small batch: e_alpha(hmm, B=16) - e_alpha(hmm, B=128) >= 0.10","value":0.3104040163450075,"ci95":[0.18889389190388273,0.44509982423205263],"verdict":"SUPPORTED"},"G3":{"claim":"zero-shot critical-batch step law T0(128)*(B/128)+T1/alpha beats fixed-token-floor null on held-out B in {16, 64}","value":0.2987432113029317,"ci95":[0.04858767863653113,0.4389416589835651],"verdict":"SUPPORTED"},"G4":{"claim":"pure-batch masked target-share elasticity rises at small batch: e_alpha(masked, B=16) - e_alpha(masked, B=128) >= 0.10","value":0.23301034112600988,"ci95":[0.0843659128701355,0.2901359815313419],"verdict":"SUPPORTED"},"G5":{"claim":"extended validation-tuned LR [0.25x..32x] at B=128 raises e_alpha(hmm) over fixed 4x by >= 0.05","value":0.1499888881592124,"ci95":[0.08407144869566274,0.23133513846717668],"verdict":"SUPPORTED"},"bootstrap":{"draws":20000,"degenerate":0}}}

FILE experiments/27_exp25_step_law_and_lr_edge_reanalysis_start_01Dec2026/expt_v1/results/summary27.json
f0 {'geo|hmm|f0': 0.931856808603279, 'nl_tobit|hmm|f0': 0.9318568111829332, 'geo_interior|hmm|f0': 0.9391939758040622, 'delta_f0_interior_minus_full|hmm': 0.007337167200783146, 'geo|iid|f0': 0.8964652441239591, 'nl_tobit|iid|f0': 0.8964652411718792, 'geo_interior|iid|f0': 0.9162189977755917, 'delta_f0_interior_minus_full|iid': 0.019753753651632566, 'geo|masked|f0': 0.9045566677818073, 'nl_tobit|masked|f0': 0.9045566660152958, 'geo_interior|masked|f0': 0.9239274981182853, 'delta_f0_interior_minus_full|masked': 0.019370830336478018, 'geo|hmm|S|f0': 0.8972369015478702, 'geo|hmm|M|f0': 0.9563579035254283, 'nl_tobit_fixed|hmm|x0.5|f0': 0.9164575238757718, 'nl_tobit_fixed|hmm|x1|f0': 0.9370614431639217, 'nl_tobit_fixed|hmm|x2|f0': 0.9378897963495948, 'nl_tobit_fixed|hmm|x4|f0': 0.9236125486168654, 'nl_tobit_fixed|hmm|x8|f0': 0.8875178964629424, 'nl_tobit_nonedge_cells|hmm|f0': 0.8984311149157316, 'loso_cv|hmm|nl_f0': 0.9302318477780364, 'loso_cv|hmm|delta_nl_f0_minus_insample': -0.0016249634048968176, 'geo|iid|S|f0': 0.8294271233307261, 'geo|iid|M|f0': 0.9394748838296245, 'nl_tobit_fixed|iid|x0.5|f0': 0.8900382928488749, 'nl_tobit_fixed|iid|x1|f0': 0.918535639390572, 'nl_tobit_fixed|iid|x2|f0': 0.9133681060210044, 'nl_tobit_fixed|iid|x4|f0': 0.8390484668256343, 'nl_tobit_fixed|iid|x8|f0': 0.6316244797971852, 'nl_tobit_nonedge_cells|iid|f0': 0.8795177660516543, 'loso_cv|iid|nl_f0': 0.8900108697410168, 'loso_cv|iid|delta_nl_f0_minus_insample': -0.00645437143086236, 'geo|masked|S|f0': 0.8657476764902792, 'geo|masked|M|f0': 0.9341352372121974, 'nl_tobit_fixed|masked|x0.5|f0': 0.8420414176416486, 'nl_tobit_fixed|masked|x1|f0': 0.8857105482293359, 'nl_tobit_fixed|masked|x2|f0': 0.9234714682522255, 'nl_tobit_fixed|masked|x4|f0': 0.9111216610594828, 'nl_tobit_fixed|masked|x8|f0': 0.7542067981322019, 'nl_tobit_nonedge_cells|masked|f0': 0.9177927849235031, 'loso_cv|masked|nl_f0': 0.9009285314315375, 'loso_cv|masked|delta_nl_f0_minus_insample': -0.0036281345837583245}

exec
/bin/zsh -lc "head -65 paper_latex_and_notes/icml2027/icml2027.sty; cat experiments/22b_*/expt_v1/config.json; cat experiments/31_*/lean/axioms_output_11Dec2026.txt; rg -n 'sorry|axiom|theorem|scoreFn|weight' experiments/31_*/lean/DifficultyInvariance.lean; rg --files experiments/31_*/results | rg 'summary|e3.*json' | head -35; rg -n 'bootstrap|resampl|B =' experiments/13_*/AT*/*.py experiments/22b_*/expt_v1/*.py" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 618ms:
% File: icml2027.sty (LaTeX style file for ICML-2027, version of 2027-10-30)

% This file contains the LaTeX formatting parameters for a two-column
% conference proceedings that is 8.5 inches wide by 11 inches high.
%
% Modified by Hanze Dong, Alberto Bietti, and Felix Berkenkamp, 2025
% - Revert to times for better compatibility
% - Updated years, volume, location
% - Added preprint version
% - Based on the suggestion from Johan Larsson:
%   1. Added an end-of-document safety check to ensure the affiliations or notice footnote is printed:
%      (1) Introduces a flag \newif\ificml@noticeprinted and sets it false by default.
%      (2) At end of document, emits a package warning if \printAffiliationsAndNotice{...} was never called.
%   2. \printAffiliationsAndNotice now sets the flag when called: Begins with \global\icml@noticeprintedtrue.
% - Migrated to more recent version of fancyhdr for running title in header
%
% Modified by Johan Larsson, 2025
% - Use newtx instead of times, aligning serif, sans-serif, typerwriter,
%   and math fonts.
% - Use caption package to setup captions instead of manually defining themanually defining them.
% - Formatted icml2027.sty and example_paper.tex
% - Use title case for section title to 2.9
% - Replace subfigure package with subcaption in example, since it is
%   designed to work together with the caption package (which is now required).
% - Remove unused label in example
%
% Modified by Tegan Maharaj and Felix Berkenkamp 2025: changed years, volume, location
%
% Modified by Jonathan Scarlett 2024: changed years, volume, location
%
% Modified by Sivan Sabato 2023: changed years and volume number.
% Modified by Jonathan Scarlett 2023: added page numbers to every page
%
% Modified by Csaba Szepesvari 2022: changed years, PMLR ref. Turned off checking marginparwidth
%     as marginparwidth only controls the space available for margin notes and margin notes
%     will NEVER be used anyways in submitted versions, so there is no reason one should
%     check whether marginparwidth has been tampered with.
%     Also removed pdfview=FitH from hypersetup as it did not do its job; the default choice is a bit better
%     but of course the double-column format is not supported by this hyperlink preview functionality
%     in a completely satisfactory fashion.
% Modified by Gang Niu 2022: Changed color to xcolor
%
% Modified by Iain Murray 2018: changed years, location. Remove affiliation notes when anonymous.
%     Move times dependency from .tex to .sty so fewer people delete it.
%
% Modified by Daniel Roy 2017: changed byline to use footnotes for affiliations, and removed emails
%
% Modified by Percy Liang 12/2/2013: changed the year, location from the previous template for ICML 2014

% Modified by Fei Sha 9/2/2013: changed the year, location form the previous template for ICML 2013
%
% Modified by Fei Sha 4/24/2013: (1) remove the extra whitespace after the
%     first author's email address (in %the camera-ready version) (2) change the
%     Proceeding ... of ICML 2010 to 2014 so PDF's metadata will show up %
%     correctly
%
% Modified by Sanjoy Dasgupta, 2013: changed years, location
%
% Modified by Francesco Figari, 2012: changed years, location
%
% Modified by Christoph Sawade and Tobias Scheffer, 2011: added line
% numbers, changed years
%
% Modified by Hal Daume III, 2010: changed years, added hyperlinks
%
{
  "vision": {"patch": 4, "dim": 192, "depth": 6, "heads": 3, "mlp": 768, "drop": 0.0,
             "epochs": 300, "warmup_epochs": 15, "batch": 256, "lr": 0.001, "wd": 0.05, "label_smoothing": 0.1,
             "eval_every": 5, "val_per_class": 25, "crop_pad": 4},
  "text": {"vocab": 20000, "min_df": 2, "max_len": 256, "dim": 256, "depth": 4, "heads": 4, "mlp": 1024, "drop": 0.1,
           "epochs": 30, "warmup_epochs": 1, "batch": 64, "lr": 0.0005, "wd": 0.05, "label_smoothing": 0.0,
           "eval_every": 1, "val_frac": 0.1},
  "feat": {"seed": 22777, "epochs": 60, "warmup_epochs": 5},
  "grid": {
    "vis_real": {"arm": "vision", "map": "real", "splits": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], "p": [0.0, 1.0], "seeds": [23101, 23202]},
    "vis_shuf": {"arm": "vision", "map": "shuffled", "splits": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], "p": [0.0, 1.0], "seeds": [23101, 23202]}
  },
  "pilot": {"seed": 22909, "vision": {"epochs": 2, "warmup_epochs": 1, "depth": 2, "eval_every": 1, "n_train": 1024, "n_val": 256, "n_test": 1000},
            "text": {"epochs": 2, "warmup_epochs": 1, "depth": 1, "max_len": 64, "eval_every": 1, "n_train": 400, "n_val": 100, "n_test": 400},
            "feat": {"epochs": 1, "depth": 1, "n_train": 1024}},
  "cifar_mean": [0.5071, 0.4865, 0.4409], "cifar_std": [0.2673, 0.2564, 0.2762],
  "analysis": {"seed": 29102227, "bootstrap": 20000, "primary_p": 0.0,
               "P1_band": 0.05, "P2_rho": 0.6, "qc_best_epoch_last_max": 0.05}
}
'DifficultyInvariance.logit_eq_effDiff' depends on axioms: [propext, Classical.choice, Quot.sound]
'DifficultyInvariance.matLL_depends_only_on_effDiff' depends on axioms: [propext, Classical.choice, Quot.sound]
'DifficultyInvariance.exposure_not_identified' depends on axioms: [propext, Classical.choice, Quot.sound]
'DifficultyInvariance.sig_strictMono' depends on axioms: [propext, Classical.choice, Quot.sound]
'DifficultyInvariance.expectedScore_strictAnti' depends on axioms: [propext, Classical.choice, Quot.sound]
'DifficultyInvariance.scoreFn_strictAnti' depends on axioms: [propext, Classical.choice, Quot.sound]
'DifficultyInvariance.difficulty_order_opposite_to_score' depends on axioms: [propext, Classical.choice, Quot.sound]
9:2. Rasch score order: for fixed ability nodes and weights, the expected score `σ(θ - b)` is strictly decreasing in `b`;
24:theorem logit_eq_effDiff (a θ c γ x : ℝ) (ha : a ≠ 0) :
44:theorem matLL_depends_only_on_effDiff {T : Type*} (Y : I → J → ℝ) (θ : I → ℝ) (a c c' : J → ℝ) (γ γ' : ℝ)
53:theorem exposure_not_identified {T : Type*} (Y : I → J → ℝ) (θ : I → ℝ) (a c : J → ℝ) (γ γ' : ℝ)
69:theorem sig_strictMono : StrictMono sig := by
77:theorem expectedScore_strictAnti (θ : ℝ) : StrictAnti (fun b : ℝ => sig (θ - b)) := by
83:/-- The M-step score function of the Rasch fit: posterior-weighted expected score plus the ridge from the
85:noncomputable def scoreFn (N θ : Q → ℝ) (τ2 : ℝ) (b : ℝ) : ℝ := ∑ q, N q * sig (θ q - b) - b / τ2
87:theorem scoreFn_strictAnti (N θ : Q → ℝ) (hN : ∀ q, 0 ≤ N q) (τ2 : ℝ) (hτ : 0 < τ2) :
88:    StrictAnti (scoreFn N θ τ2) := by
90:  unfold scoreFn
99:`scoreFn b = s` with `s_j < s_k`, then `b_k < b_j`. -/
100:theorem difficulty_order_opposite_to_score (N θ : Q → ℝ) (hN : ∀ q, 0 ≤ N q) (τ2 : ℝ) (hτ : 0 < τ2)
101:    {bj bk sj sk : ℝ} (hj : scoreFn N θ τ2 bj = sj) (hk : scoreFn N θ τ2 bk = sk) (hs : sj < sk) :
105:  have := (scoreFn_strictAnti N θ hN τ2 hτ).antitone hle
113:#print axioms DifficultyInvariance.logit_eq_effDiff
114:#print axioms DifficultyInvariance.matLL_depends_only_on_effDiff
115:#print axioms DifficultyInvariance.exposure_not_identified
116:#print axioms DifficultyInvariance.sig_strictMono
117:#print axioms DifficultyInvariance.expectedScore_strictAnti
118:#print axioms DifficultyInvariance.scoreFn_strictAnti
119:#print axioms DifficultyInvariance.difficulty_order_opposite_to_score
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e3/e3_results.json
experiments/22b_vision_longer_more_splits/expt_v1/report.py:33:    print('\n## Pre-registered predictions (p = 0; 95% intervals resample whole splits)\n')
experiments/22b_vision_longer_more_splits/expt_v1/analyze.py:70:    """Bootstrap index sets (B, n) that resample whole splits with replacement (the split-level / cluster bootstrap:
experiments/22b_vision_longer_more_splits/expt_v1/analyze.py:99:    """Spearman rho(transfer, measure) and R^2(measure) - R^2(complexity), with the split-level bootstrap (ci95) and
experiments/22b_vision_longer_more_splits/expt_v1/analyze.py:147:        ib = boot(len(hs), np.random.default_rng(A['seed']), A['bootstrap'])
experiments/22b_vision_longer_more_splits/expt_v1/analyze.py:176:    B = A['bootstrap']
experiments/13_ginc_hmm_complexity_vs_alignment/AT1346_censoring_reanalysis/analyze.py:60:# target-level bootstrap: resample the 2 targets per complexity level with replacement (all sizes, seeds, alphas, T of a target travel together)
experiments/13_ginc_hmm_complexity_vs_alignment/AT1346_censoring_reanalysis/lawB.py:1:"""AT-1346 part B: held-out error, separable vs alpha x K interaction law, and law-implied E per eps*; target-level bootstrap."""
experiments/13_ginc_hmm_complexity_vs_alignment/AT1346_censoring_reanalysis/lawB.py:44:            # target-level bootstrap on OOF errors
experiments/13_ginc_hmm_complexity_vs_alignment/AT1346_censoring_reanalysis/lawB.py:54:# --- refit coefficients + law-implied E at eps*, target-level bootstrap (variant drop)

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'from pathlib import Path
import json,csv
p=next(Path('\\''experiments'\\'').glob('\\''34_*'\\''));extra=json.loads((p/'\\''extra34.json'\\'').read_text()); rows={(int(r['\\''width'\\'']),int(r['\\''step'\\''])):r for r in csv.DictReader((p/'\\''results_by_width_step.csv'\\'').open())};ds=[];pts=[]
for w,d in extra['\\''peak_by_width'\\''].items():
 r=rows[int(w),d['\\''peak_step'\\'']]
 for side in ['\\''low'\\'','\\''high'\\'']:
  pts.append(abs(d[side][0]-float(r['\\''e_'\\''+side])))
  ds.extend(abs(d[side][i]-float(r['\\''e_'\\''+side+suffix])) for i,suffix in [(1,'\\''_lo'\\''),(2,'\\''_hi'\\'')])
print('\\''Exp34 peak max point diff'\\'',max(pts),'\\''max CI diff'\\'',max(ds))
print('\\''Exp34 summary'\\'',json.dumps(json.loads((p/'\\''summary34.json'\\'').read_text()),separators=('\\'','\\'','\\'':'\\''))[:6000])
for pat in ['\\''28_*/expt_v1/results/recompute28.json'\\'','\\''31_*/results/e3/summary.json'\\'']:
 fs=list(Path('\\''experiments'\\'').glob(pat))
 for f in fs: print(f, f.read_text()[:14000])
'" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 364ms:
Exp34 peak max point diff 0.0 max CI diff 0.2804487179487225
Exp34 summary {"reading":"MIXED / BOUNDARY","big_width":256,"big_passes_before_300":false,"big_never_passes":true,"small_width":32,"small_passes_3000":true,"small_fails_30000":true,"per_width":{"32":{"passing_steps":[450,650,1000,1500,2000,3000,4500,6500,10000,15000],"first_pass":450,"last_pass":15000,"peak_step":2000,"peak_align":68.92361111111111,"at_3000":[66.15918803418803,67.49465811965813],"at_30000":[8.90758547008547,8.039529914529913],"pass_30000":false},"64":{"passing_steps":[200,300,450,650,1000,1500,2000,3000,4500,6500],"first_pass":200,"last_pass":6500,"peak_step":1000,"peak_align":63.79540598290598,"at_3000":[34.14797008547009,32.425213675213676],"at_30000":[8.627136752136753,7.518696581196581],"pass_30000":false},"96":{"passing_steps":[150,200,300,450,650,1000,1500,2000,3000],"first_pass":150,"last_pass":3000,"peak_step":650,"peak_align":51.82959401709402,"at_3000":[15.304487179487179,13.247863247863247],"at_30000":[5.675747863247864,4.033119658119656],"pass_30000":false},"128":{"passing_steps":[75,100,150,200,300,450,650,1000,1500,2000],"first_pass":75,"last_pass":2000,"peak_step":450,"peak_align":39.289529914529915,"at_3000":[8.60042735042735,8.266559829059828],"at_30000":[2.97809829059829,3.0048076923076916],"pass_30000":false},"256":{"passing_steps":[],"first_pass":null,"last_pass":null,"peak_step":100,"peak_align":8.814102564102566,"at_3000":[2.2970085470085455,1.4556623931623949],"at_30000":[1.0950854700854689,0.3605769230769218],"pass_30000":false}},"repro":true}
experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/expt_v1/results/recompute28.json {
  "checks": [],
  "integrity": {
    "E": {
      "run_id": "qwen2.5-0.5b__L1_gradeschool1__T610x32x2048__lr5e-06__s0",
      "done_sha256": "f9fa8b895ccd63dccc1629b3c0b0e9d1d64120a3c79e5b4c58c2a314ce857007",
      "metrics_sha256": "f9fa8b895ccd63dccc1629b3c0b0e9d1d64120a3c79e5b4c58c2a314ce857007",
      "match": true
    },
    "H": {
      "run_id": "qwen2.5-0.5b__L3_olympiad1__T610x32x2048__lr5e-06__s0",
      "done_sha256": "24610f8a9f1dc9c094a2141b258809683757590dece307cca1c0f4ea9579b710",
      "metrics_sha256": "24610f8a9f1dc9c094a2141b258809683757590dece307cca1c0f4ea9579b710",
      "match": true
    },
    "M": {
      "run_id": "qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5__T610x32x2048__lr5e-06__s0",
      "done_sha256": "1e327a628fba4a163aabfc9ec85104d534471becbd6ff5bfe655e5b363d7ae02",
      "metrics_sha256": "1e327a628fba4a163aabfc9ec85104d534471becbd6ff5bfe655e5b363d7ae02",
      "match": true
    },
    "N": {
      "run_id": "qwen2.5-0.5b__web1__T610x32x2048__lr5e-06__s0",
      "done_sha256": "90acc49a1342e2f6a3583a17f88d1eafef9352e7c63e953b5367556d2141f194",
      "metrics_sha256": "90acc49a1342e2f6a3583a17f88d1eafef9352e7c63e953b5367556d2141f194",
      "match": true
    },
    "Hrep": {
      "run_id": "qwen2.5-0.5b__L3_olympiad1[cap-L3_olympiad-2.5M]__T610x32x2048__lr5e-06__s0",
      "done_sha256": "6b9c54b2f20057986f3d5225477d11f2a62e523d7d577627a7a633005973be7e",
      "metrics_sha256": "6b9c54b2f20057986f3d5225477d11f2a62e523d7d577627a7a633005973be7e",
      "match": true
    },
    "base": {
      "run_id": "qwen2.5-0.5b__base",
      "done_sha256": "8891d07199b833dd41e7f06cb03e63143390cb806cb9471d0d85c37c552da693",
      "metrics_sha256": "8891d07199b833dd41e7f06cb03e63143390cb806cb9471d0d85c37c552da693",
      "match": true
    }
  },
  "spec": {
    "E": {
      "max_steps": 610,
      "lr": 5e-06,
      "seed": 0,
      "tokens": 39976960,
      "realized_shares": {
        "L1_gradeschool": 1.0
      },
      "data_manifest_sha256": "168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997",
      "torch": "2.6.0+cu124",
      "gpu": "NVIDIA H100 80GB HBM3",
      "gen": null,
      "unique_docs": {
        "L1_gradeschool": 134422
      },
      "epochs_completed": {
        "L1_gradeschool": 0
      },
      "train_seconds": 1150.5,
      "wall_seconds": 2476.0,
      "tokens_per_second": 34747
    },
    "H": {
      "max_steps": 610,
      "lr": 5e-06,
      "seed": 0,
      "tokens": 39976960,
      "realized_shares": {
        "L3_olympiad": 1.0
      },
      "data_manifest_sha256": "168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997",
      "torch": "2.6.0+cu124",
      "gpu": "NVIDIA H100 80GB HBM3",
      "gen": null,
      "unique_docs": {
        "L3_olympiad": 173428
      },
      "epochs_completed": {
        "L3_olympiad": 0
      },
      "train_seconds": 1132.6,
      "wall_seconds": 2566.2,
      "tokens_per_second": 35295
    },
    "M": {
      "max_steps": 610,
      "lr": 5e-06,
      "seed": 0,
      "tokens": 39976960,
      "realized_shares": {
        "L1_gradeschool": 0.49999812393242377,
        "L3_olympiad": 0.5000018760675763
      },
      "data_manifest_sha256": "168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997",
      "torch": "2.6.0+cu124",
      "gpu": "NVIDIA H100 80GB HBM3",
      "gen": null,
      "unique_docs": {
        "L1_gradeschool": 134422,
        "L3_olympiad": 173428
      },
      "epochs_completed": {
        "L1_gradeschool": 0,
        "L3_olympiad": 0
      },
      "train_seconds": 1136.1,
      "wall_seconds": 2486.9,
      "tokens_per_second": 35189
    },
    "N": {
      "max_steps": 610,
      "lr": 5e-06,
      "seed": 0,
      "tokens": 39976960,
      "realized_shares": {
        "web": 1.0
      },
      "data_manifest_sha256": "168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997",
      "torch": "2.6.0+cu124",
      "gpu": "NVIDIA H100 80GB HBM3",
      "gen": null,
      "unique_docs": {
        "web": 149000
      },
      "epochs_completed": {
        "web": 0
      },
      "train_seconds": 1165.2,
      "wall_seconds": 2647.2,
      "tokens_per_second": 34310
    },
    "Hrep": {
      "max_steps": 610,
      "lr": 5e-06,
      "seed": 0,
      "tokens": 39976960,
      "realized_shares": {
        "L3_olympiad": 1.0
      },
      "data_manifest_sha256": "168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997",
      "torch": "2.6.0+cu124",
      "gpu": "NVIDIA H100 80GB HBM3",
      "gen": null,
      "unique_docs": {
        "L3_olympiad": 2850
      },
      "epochs_completed": {
        "L3_olympiad": 15
      },
      "train_seconds": 1139.2,
      "wall_seconds": 2570.4,
      "tokens_per_second": 35091
    },
    "one_data_manifest": [
      "168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997"
    ],
    "base": {
      "torch": "2.6.0+cu124",
      "gpu": "NVIDIA H100 80GB HBM3",
      "gen": null
    }
  },
  "gates_recomputed": {
    "A1_easy_not_subsumed": {
      "estimate_pts": -1.288855193328281,
      "ci95": [
        -4.169825625473845,
        1.5921152388172877
      ],
      "n_items": 1319,
      "frozen_estimate_pts": -1.288855193328281,
      "frozen_ci95": [
        -4.245640636846093,
        1.5921152388172821
      ],
      "point_match_1e-9": true,
      "ci_abs_diff_vs_frozen": 0.07581501137224844,
      "visible": false
    },
    "A2_hard_end_needs_hard_data": {
      "estimate_pts": 2.2900763358778624,
      "ci95": [
        -2.2900763358778624,
        6.870229007633588
      ],
      "n_items": 262,
      "frozen_estimate_pts": 2.2900763358778624,
      "frozen_ci95": [
        -2.2900763358778624,
        6.870229007633588
      ],
      "point_match_1e-9": true,
      "ci_abs_diff_vs_frozen": 0.0,
      "visible": false
    },
    "A3a_more_hard_training_forgets": {
      "estimate_pts": -0.7581501137225166,
      "ci95": [
        -3.4116755117513273,
        1.8953752843062888
      ],
      "n_items": 1319,
      "compared_step": 40,
      "frozen_estimate_pts": -0.7581501137225166,
      "frozen_ci95": [
        -3.4116755117513273,
        1.821455648218324
      ],
      "point_match_1e-9": true,
      "ci_abs_diff_vs_frozen": 0.07391963608796481,
      "visible": false
    },
    "A3b_repeated_hard_slice_forgets": {
      "estimate_pts": 10.614101592115238,
      "ci95": [
        7.733131159969675,
        13.495072024260802
      ],
      "n_items": 1319,
      "frozen_estimate_pts": 10.614101592115238,
      "frozen_ci95": [
        7.657316148597426,
        13.495072024260802
      ],
      "point_match_1e-9": true,
      "ci_abs_diff_vs_frozen": 0.07581501137224933,
      "visible": true
    }
  },
  "descriptive": {
    "E_minus_N_gsm8k": {
      "estimate_pts": 19.18119787717968,
      "ci95": [
        16.148597422289615,
        22.1379833206975
      ],
      "n_items": 1319
    },
    "E_minus_N_math45": {
      "estimate_pts": 3.435114503816795,
      "ci95": [
        -0.7633587786259541,
        7.6335877862595405
      ],
      "n_items": 262
    },
    "H_minus_N_gsm8k": {
      "estimate_pts": 20.470053070507962,
      "ci95": [
        17.513267626990142,
        23.502653525398028
      ],
      "n_items": 1319
    },
    "H_minus_N_math45": {
      "estimate_pts": 5.725190839694657,
      "ci95": [
        1.5267175572519083,
        10.305343511450381
      ],
      "n_items": 262
    },
    "M_minus_E_gsm8k": {
      "estimate_pts": 1.5163002274450332,
      "ci95": [
        -0.9855951478392688,
        4.018195602729341
      ],
      "n_items": 1319
    },
    "M_minus_E_math45": {
      "estimate_pts": 2.2900763358778624,
      "ci95": [
        -2.2900763358778637,
        6.87022900763359
      ],
      "n_items": 262
    },
    "M_minus_H_gsm8k": {
      "estimate_pts": 0.2274450341167522,
      "ci95": [
        -2.653525398028811,
        3.1842304776345753
      ],
      "n_items": 1319
    },
    "M_minus_H_math45": {
      "estimate_pts": 0.0,
      "ci95": [
        -3.8167938931297716,
        3.8167938931297716
      ],
      "n_items": 262
    },
    "Hrep_minus_N_gsm8k": {
      "estimate_pts": 9.855951478392724,
      "ci95": [
        6.974981046247159,
        12.736921910538287
      ],
      "n_items": 1319
    },
    "Hrep_minus_N_math45": {
      "estimate_pts": 1.9083969465648851,
      "ci95": [
        -2.2900763358778624,
        6.106870229007633
      ],
      "n_items": 262
    },
    "E_minus_base_gsm8k": {
      "estimate_pts": 14.40485216072782,
      "ci95": [
        11.523881728582259,
        17.28582259287339
      ],
      "n_items": 1319
    },
    "E_minus_base_math45": {
      "estimate_pts": 1.1450381679389319,
      "ci95": [
        -3.435114503816793,
        5.725190839694655
      ],
      "n_items": 262
    },
    "H_minus_base_gsm8k": {
      "estimate_pts": 15.693707354056102,
      "ci95": [
        12.73692191053829,
        18.574677786201672
      ],
      "n_items": 1319
    },
    "H_minus_base_math45": {
      "estimate_pts": 3.435114503816794,
      "ci95": [
        -1.5267175572519083,
        8.396946564885496
      ],
      "n_items": 262
    },
    "M_minus_base_gsm8k": {
      "estimate_pts": 15.921152388172855,
      "ci95": [
        13.191811978771796,
        18.726307808946167
      ],
      "n_items": 1319
    },
    "M_minus_base_math45": {
      "estimate_pts": 3.435114503816794,
      "ci95": [
        -1.1450381679389319,
        8.015267175572522
      ],
      "n_items": 262
    },
    "N_minus_base_gsm8k": {
      "estimate_pts": -4.776345716451861,
      "ci95": [
        -7.505686125852917,
        -2.1228203184230465
      ],
      "n_items": 1319
    },
    "N_minus_base_math45": {
      "estimate_pts": -2.290076335877863,
      "ci95": [
        -6.106870229007634,
        1.5267175572519083
      ],
      "n_items": 262
    },
    "Hrep_minus_base_gsm8k": {
      "estimate_pts": 5.079605761940864,
      "ci95": [
        2.0470053070507976,
        7.960576194086433
      ],
      "n_items": 1319
    },
    "Hrep_minus_base_math45": {
      "estimate_pts": -0.38167938931297773,
      "ci95": [
        -4.580152671755726,
        3.8167938931297716
      ],
      "n_items": 262
    }
  },
  "trajectory": {
    "E": {
      "40": {
        "gsm8k": 40.94010614101592,
        "math500_L45": 12.977099236641221,
        "math500_all": 24.4,
        "hellaswag": 0.4885
      },
      "160": {
        "gsm8k": 43.97270659590599,
        "math500_L45": 14.122137404580155,
        "math500_all": 27.800000000000004,
        "hellaswag": 0.4945
      },
      "610": {
        "gsm8k": 43.13874147081122,
        "math500_L45": 9.541984732824428,
        "math500_all": 24.0,
        "hellaswag": 0.493
      }
    },
    "H": {
      "40": {
        "gsm8k": 43.669446550416986,
        "math500_L45": 11.83206106870229,
        "math500_all": 26.400000000000002,
        "hellaswag": 0.486
      },
      "160": {
        "gsm8k": 43.59363153904473,
        "math500_L45": 12.213740458015266,
        "math500_all": 26.0,
        "hellaswag": 0.4895
      },
      "610": {
        "gsm8k": 44.4275966641395,
        "math500_L45": 11.83206106870229,
        "math500_all": 25.4,
        "hellaswag": 0.481
      }
    },
    "M": {
      "40": {
        "gsm8k": 42.30477634571645,
        "math500_L45": 14.885496183206106,
        "math500_all": 27.400000000000002,
        "hellaswag": 0.4905
      },
      "160": {
        "gsm8k": 44.655041698256255,
        "math500_L45": 15.267175572519085,
        "math500_all": 27.200000000000003,
        "hellaswag": 0.4935
      },
      "610": {
        "gsm8k": 44.655041698256255,
        "math500_L45": 11.83206106870229,
        "math500_all": 24.6,
        "hellaswag": 0.4875
      }
    },
    "N": {
      "40": {
        "gsm8k": 28.354814253222138,
        "math500_L45": 6.870229007633588,
        "math500_all": 16.8,
        "hellaswag": 0.486
      },
      "160": {
        "gsm8k": 25.85291887793783,
        "math500_L45": 8.015267175572518,
        "math500_all": 16.8,
        "hellaswag": 0.4865
      },
      "610": {
        "gsm8k": 23.957543593631538,
        "math500_L45": 6.106870229007633,
        "math500_all": 14.799999999999999,
        "hellaswag": 0.49
      }
    },
    "Hrep": {
      "40": {
        "gsm8k": 44.88248673237301,
        "math500_L45": 16.793893129770993,
        "math500_all": 28.4,
        "hellaswag": 0.485
      },
      "160": {
        "gsm8k": 45.33737680060652,
        "math500_L45": 13.740458015267176,
        "math500_all": 26.400000000000002,
        "hellaswag": 0.4915
      },
      "610": {
        "gsm8k": 33.81349507202426,
        "math500_L45": 8.015267175572518,
        "math500_all": 16.8,
        "hellaswag": 0.4845
      }
    },
    "base": {
      "0": {
        "gsm8k": 28.7338893100834,
        "math500_L45": 8.396946564885496,
        "math500_all": 20.0,
        "hellaswag": 0.487
      }
    },
    "E_minus_H_gsm8k_by_step": {
      "40": -2.7293404094010656,
      "160": 0.3790750568612611,
      "610": -1.288855193328281
    }
  },
  "regrade": {
    "E|40|gsm8k": {
      "n": 1319,
      "acc_stored_mathverify": 40.94010614101592,
      "acc_fallback": 30.022744503411676,
      "acc_simple_grader": 41.015921152388174,
      "agree_simple_vs_mathverify": 0.9977255496588324,
      "boxed_rate": 0.9143290371493555,
      "mean_generation_chars": 752.2789992418499
    },
    "E|40|math500": {
      "n": 500,
      "acc_stored_mathverify": 24.4,
      "acc_fallback": 21.6,
      "acc_simple_grader": 22.0,
      "agree_simple_vs_mathverify": 0.968,
      "boxed_rate": 0.728,
      "mean_generation_chars": 1188.438
    },
    "E|160|gsm8k": {
      "n": 1319,
      "acc_stored_mathverify": 43.97270659590599,
      "acc_fallback": 32.069749810462476,
      "acc_simple_grader": 44.124336618650496,
      "agree_simple_

exec
/bin/zsh -lc 'PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -s -p no:cacheprovider experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/test_exp35.py -q' in /Users/brandomiranda/the-difficulty-confound
exec
/bin/zsh -lc "rg -n 'add_argument|def build|def registry|plan|tier|enumerate' experiments/gpu/common/runs.py | head -65; sed -n '1,125p' experiments/gpu/common/runs.py; sed -n '1,110p' experiments/13_*/AT*/analyze.py; rg -n '0.386|0.329|0.492|0.493' experiments/13_*/expt_v1/results/gpu/gates.json; cat experiments/31_*/results/e3/e3_results.json | head -70" in /Users/brandomiranda/the-difficulty-confound
 exited 2 in 1416ms:

==================================== ERRORS ====================================
_ ERROR collecting experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/test_exp35.py _
../uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/matplotlib/__init__.py:545: in _get_config_or_cache_dir
    tmpdir = tempfile.mkdtemp(prefix="matplotlib-")
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/Library/Frameworks/Python.framework/Versions/3.11/lib/python3.11/tempfile.py:357: in mkdtemp
    prefix, suffix, dir, output_type = _sanitize_params(prefix, suffix, dir)
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/Library/Frameworks/Python.framework/Versions/3.11/lib/python3.11/tempfile.py:126: in _sanitize_params
    dir = gettempdir()
          ^^^^^^^^^^^^
/Library/Frameworks/Python.framework/Versions/3.11/lib/python3.11/tempfile.py:299: in gettempdir
    return _os.fsdecode(_gettempdir())
                        ^^^^^^^^^^^^^
/Library/Frameworks/Python.framework/Versions/3.11/lib/python3.11/tempfile.py:292: in _gettempdir
    tempdir = _get_default_tempdir()
              ^^^^^^^^^^^^^^^^^^^^^^
/Library/Frameworks/Python.framework/Versions/3.11/lib/python3.11/tempfile.py:223: in _get_default_tempdir
    raise FileNotFoundError(_errno.ENOENT,
E   FileNotFoundError: [Errno 2] No usable temporary directory found in ['/var/folders/ym/nmb6wx4n4g1c61lp9hwx4h4c0000gn/T/', '/tmp', '/var/tmp', '/usr/tmp', '/Users/brandomiranda/the-difficulty-confound']

The above exception was the direct cause of the following exception:
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/test_exp35.py:8: in <module>
    import analyze35
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/analyze35.py:11: in <module>
    import matplotlib
../uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/matplotlib/__init__.py:1010: in <module>
    rcParams._update_raw(_rc_params_in_file(matplotlib_fname()))
                                            ^^^^^^^^^^^^^^^^^^
../uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/matplotlib/__init__.py:636: in matplotlib_fname
    for fname in gen_candidates():
../uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/matplotlib/__init__.py:633: in gen_candidates
    yield os.path.join(get_configdir(), 'matplotlibrc')
                       ^^^^^^^^^^^^^^^
../uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/matplotlib/__init__.py:340: in wrapper
    ret = func(**kwargs)
          ^^^^^^^^^^^^^^
../uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/matplotlib/__init__.py:579: in get_configdir
    return _get_config_or_cache_dir(_get_xdg_config_dir)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../uv_envs/no-gold-ref-judge/lib/python3.11/site-packages/matplotlib/__init__.py:547: in _get_config_or_cache_dir
    raise OSError(
E   OSError: Matplotlib requires access to a writable cache directory, but there was an issue with the default path (/Users/brandomiranda/.matplotlib), and a temporary directory could not be created; set the MPLCONFIGDIR environment variable to a writable directory
=========================== short test summary info ============================
ERROR experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/test_exp35.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.57s

 succeeded in 377ms:
1:"""One shared run registry for the three GPU plans (g1, g2, g3).
8:    python runs.py list   --tier main --plans g1,g2,g3 [--secondary]
9:    python runs.py show   --tier main --plans g1 --index 3
10:    python runs.py status --tier main --plans g1,g2,g3 --out-root $OUT
11:    python runs.py cost   --tier main --plans g1,g2,g3 [--secondary]
38:def load_plan(name: str) -> dict:
42:def parse_plans(text: str | None) -> list[str]:
43:    plans = ALL_PLANS if not text or text == "all" else [p.strip() for p in text.split(",") if p.strip()]
44:    for p in plans:
46:            raise SystemExit(f"unknown plan {p!r}; choose from {ALL_PLANS}")
47:    return plans
74:def expand(tier: str, plans: list[str], secondary: bool = False, allow_unset_lr: bool = False,
76:    """Every run the given plans need in this tier, merged by run id, sorted by id.
77:    `seeds` restricts the tier's seeds (a seed-0 first look reuses exactly the ids of the full tier)."""
79:    if tier not in suite["tiers"]:
80:        raise SystemExit(f"unknown tier {tier!r}; choose from {list(suite['tiers'])}")
81:    t = suite["tiers"][tier]
84:    def add(model: str, arm_name: str, arm: dict, plan: str, lr: float, seed: int) -> None:
91:                "run_id": rid, "kind": "train", "tier": tier, "model": model,
101:        spec["used_by"].append(f"{plan}:{arm_name}")
106:        base_id = f"{model}__base" + ("_smoke" if tier == "smoke" else "")
108:            "run_id": base_id, "kind": "base", "tier": "any", "model": model, "hf": suite["models"][model]["hf"],
112:            "gen": t.get("gen"), "used_by": [f"{p}:base" for p in plans],
114:        for plan in plans:
115:            cfg = load_plan(plan)
116:            pt = cfg["tiers"].get(tier, {})
121:                        add(model, arm_name, cfg["arms"][arm_name], plan, float(lr), seed)
135:                    add(model, arm_name, cfg["arms"][arm_name], plan, lr, seed)
150:    of 0.10 h per 0.5B model per checkpoint with HF generate (pilot: 0.33 h measured on H100), or the tier's
165:    for i, s in enumerate(expand(a.tier, parse_plans(a.plans), a.secondary, allow_unset_lr=True, seeds=parse_seeds(a.seeds))):
170:    runs = expand(a.tier, parse_plans(a.plans), a.secondary, seeds=parse_seeds(a.seeds))
177:    print(len(expand(a.tier, parse_plans(a.plans), a.secondary, allow_unset_lr=True, seeds=parse_seeds(a.seeds))))
181:    runs = expand(a.tier, parse_plans(a.plans), a.secondary, allow_unset_lr=True, seeds=parse_seeds(a.seeds))
191:    runs = expand(a.tier, parse_plans(a.plans), a.secondary, allow_unset_lr=True, seeds=parse_seeds(a.seeds))
206:    t = suite["tiers"]["pilot"]
236:        p.add_argument("--tier", required=True)
237:        p.add_argument("--plans", default="all")
238:        p.add_argument("--secondary", action="store_true", help="include g3's within-family distractor arms")
239:        p.add_argument("--seeds", default=os.environ.get("SEEDS", "all"), help="e.g. 0 for a seed-0 first look")
241:            p.add_argument("--index", type=int, required=True)
243:            p.add_argument("--out-root", default=os.environ.get("OUT", "runs_out"))
245:            p.add_argument("--mfu", type=float, default=0.35)
248:    p.add_argument("--out-root", default=os.environ.get("OUT", "runs_out"))
249:    p.add_argument("--write", action="store_true")
"""One shared run registry for the three GPU plans (g1, g2, g3).

A run is (model, mixture, budget, learning rate, seed). Its id depends only on
those, so g1's hard-only arm, g2's hard-only arm and g3's (L3, alpha = 1) cell
are the same run and are trained once. Each model also has one "base" run:
the untrained model evaluated at step 0.

    python runs.py list   --tier main --plans g1,g2,g3 [--secondary]
    python runs.py show   --tier main --plans g1 --index 3
    python runs.py status --tier main --plans g1,g2,g3 --out-root $OUT
    python runs.py cost   --tier main --plans g1,g2,g3 [--secondary]
    python runs.py select-lr --out-root $OUT [--write]
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
from pathlib import Path

GPU_DIR = Path(__file__).resolve().parent.parent
COMMON = GPU_DIR / "common"
PLAN_DIRS = {
    "g1": GPU_DIR / "g1_hard_to_easy_putnam_style_vs_gsm8k",
    "g2": GPU_DIR / "g2_cross_domain_math_vs_poetry",
    "g3": GPU_DIR / "g3_llm_complexity_vs_alignment_elasticity",
}
ALL_PLANS = ["g1", "g2", "g3"]


def load_suite() -> dict:
    return json.loads((COMMON / "suite.json").read_text())


def load_plan(name: str) -> dict:
    return json.loads((PLAN_DIRS[name] / "config.json").read_text())


def parse_plans(text: str | None) -> list[str]:
    plans = ALL_PLANS if not text or text == "all" else [p.strip() for p in text.split(",") if p.strip()]
    for p in plans:
        if p not in PLAN_DIRS:
            raise SystemExit(f"unknown plan {p!r}; choose from {ALL_PLANS}")
    return plans


def parse_seeds(text: str | None) -> list[int] | None:
    return None if not text or text == "all" else [int(x) for x in text.split(",")]


def mix_tag(mixture: dict, caps: dict | None, transform: str | None = None) -> str:
    parts = [f"{pool}{frac:g}" for pool, frac in sorted(mixture.items()) if frac > 0]
    tag = "+".join(parts)
    for pool, cap in sorted((caps or {}).items()):
        tag += f"[cap-{pool}-{cap / 1e6:g}M]"
    if transform:  # documents rewritten at load time (train.py TRANSFORMS), e.g. answer_only for the format-only arm
        tag += f"[{transform}]"
    return tag


def model_lr(suite: dict, model: str) -> float | None:
    lr = suite["selected_lr"].get(model)
    if lr is not None:
        return float(lr)
    base = suite["selected_lr"].get("qwen2.5-0.5b")
    if model != "qwen2.5-0.5b" and base is not None:
        return float(base) * 0.5  # suite["lr_scale_rule"]
    return None


def expand(tier: str, plans: list[str], secondary: bool = False, allow_unset_lr: bool = False,
           seeds: list[int] | None = None) -> list[dict]:
    """Every run the given plans need in this tier, merged by run id, sorted by id.
    `seeds` restricts the tier's seeds (a seed-0 first look reuses exactly the ids of the full tier)."""
    suite = load_suite()
    if tier not in suite["tiers"]:
        raise SystemExit(f"unknown tier {tier!r}; choose from {list(suite['tiers'])}")
    t = suite["tiers"][tier]
    runs: dict[str, dict] = {}

    def add(model: str, arm_name: str, arm: dict, plan: str, lr: float, seed: int) -> None:
        tag = mix_tag(arm["mixture"], arm.get("caps"), arm.get("transform"))
        budget = f"T{t['max_steps']}x{t['seqs_per_step']}x{t['seq_len']}"
        rid = f"{model}__{tag}__{budget}__lr{lr:g}__s{seed}"
        spec = runs.get(rid)
        if spec is None:
            spec = runs[rid] = {
                "run_id": rid, "kind": "train", "tier": tier, "model": model,
                "hf": suite["models"][model]["hf"], "micro_batch": suite["models"][model]["micro_batch"],
                "mixture": {k: float(v) for k, v in arm["mixture"].items() if v > 0},
                "caps": {k: int(v) for k, v in (arm.get("caps") or {}).items()}, "transform": arm.get("transform"),
                "lr": lr, "seed": seed, "seq_len": t["seq_len"], "seqs_per_step": t["seqs_per_step"],
                "max_steps": t["max_steps"], "ckpt_steps": t["ckpt_steps"], "gen_steps": [],
                "gen_max_new_tokens": t.get("gen_max_new_tokens", 768), "eval_limit": t.get("eval_limit"),
                "device": t.get("device", "cuda"), "optim": suite["optim"], "format": suite["format"],
                "gen": t.get("gen"), "used_by": [],
            }
        spec["used_by"].append(f"{plan}:{arm_name}")
        if arm.get("gen"):
            spec["gen_steps"] = sorted(set(spec["gen_steps"]) | set(t["gen_steps"]))

    for model in t["models"]:
        base_id = f"{model}__base" + ("_smoke" if tier == "smoke" else "")
        runs[base_id] = {
            "run_id": base_id, "kind": "base", "tier": "any", "model": model, "hf": suite["models"][model]["hf"],
            "micro_batch": suite["models"][model]["micro_batch"], "seed": 0, "seq_len": t["seq_len"],
            "ckpt_steps": [0], "gen_steps": [0], "gen_max_new_tokens": t.get("gen_max_new_tokens", 768),
            "eval_limit": t.get("eval_limit"), "device": t.get("device", "cuda"), "format": suite["format"],
            "gen": t.get("gen"), "used_by": [f"{p}:base" for p in plans],
        }
        for plan in plans:
            cfg = load_plan(plan)
            pt = cfg["tiers"].get(tier, {})
            names = list(pt.get("arms", [])) + (list(pt.get("secondary", [])) if secondary else [])
            for seed in [x for x in t["seeds"] if seeds is None or x in seeds]:
                for arm_name in pt.get("sweep", []):
                    for lr in t["lr_sweep"]:
                        add(model, arm_name, cfg["arms"][arm_name], plan, float(lr), seed)
                for arm_name in names:
                    if "lr" in t:
                        lr = float(t["lr"])
                    elif "lr_default" in t:
"""AT-1346 CPU re-analysis of Laolu's 360 saved Exp 13-GPU runs (gpu_all_slice.csv = token-weighted 'all' slice of gpu_metrics.csv)."""
import pandas as pd, numpy as np, json, sys
from scipy.optimize import minimize
from scipy.stats import norm
rng=np.random.default_rng(1346)
g=pd.read_csv('gpu_all_slice.csv')
g['lvl']=g.K.astype(int); g['tid']=g.target_id
Kbits={8:568,16:None}
km=pd.read_csv('../at1342/gpu_metrics.csv',usecols=['K','K_bits']).drop_duplicates().set_index('K').K_bits.to_dict()
g['Kb']=g.K.map(km)
EPS=[0.02,0.05,0.10]; SIZES=['S','M','L']
# ---------- T* per cell with censoring status
def tstar(T,y,eps):
    o=np.argsort(T);T=np.array(T,float)[o];y=np.array(y,float)[o]
    if y[0]<=eps: return T[0],'left'
    for i in range(1,len(T)):
        if y[i]<=eps:
            f=(np.log(y[i-1])-np.log(eps))/(np.log(y[i-1])-np.log(y[i]))
            return float(np.exp(np.log(T[i-1])+f*(np.log(T[i])-np.log(T[i-1])))),'ok'
    return T[-1],'right'
def cells(df):
    rows=[]
    for (s,t,K,a,sz),x in df.groupby(['seed','tid','K','alpha','size']):
        for e in EPS:
            ts,st=tstar(x['T'],x.learn.clip(lower=1e-6),e); rows.append((s,t,K,x.Kb.iloc[0],a,sz,e,ts,st))
    return pd.DataFrame(rows,columns=['seed','tid','n','Kb','alpha','size','eps','Tstar','st'])
C=cells(g)
cen=C.groupby(['eps','size']).st.value_counts().unstack(fill_value=0)
print('CENSORING (cells=120 per size per eps)\n',cen.to_string())
# ---------- Tobit
def tobit(y,st,X):
    X=np.asarray(X,float);y=np.asarray(y,float)
    ex=(st=='ok');rc=(st=='right');lc=(st=='left')
    b0=np.linalg.lstsq(X,y,rcond=None)[0]; s0=np.log(max(np.std(y-X@b0),.05))
    def nll(p):
        b=p[:-1];ls=p[-1];s=np.exp(ls);m=X@b
        ll=np.zeros(len(y))
        ll[ex]=norm.logpdf(y[ex],m[ex],s)
        ll[rc]=norm.logsf(y[rc],m[rc],s)
        ll[lc]=norm.logcdf(y[lc],m[lc],s)
        return -ll.sum()
    r=minimize(nll,np.r_[b0,s0],method='BFGS')
    return r.x[:-1],r
def design(q,unit,inter,sizefe):
    x=np.log(q.n if unit=='n' else q.Kb); x=x-np.log(32 if unit=='n' else 1) if False else x
    a=np.log(q.alpha)
    cols=[np.ones(len(q)),a,x]
    if inter: cols.append(a*x)
    if sizefe:
        for s in ['M','L']: cols.append((q['size']==s).astype(float))
    return np.column_stack(cols)
def elast(b,q,unit,inter):
    # centred elasticities at geometric-mean alpha (over 4 levels) and geometric-mean complexity
    am=np.mean(np.log([.05,.15,.4,1.])); xm=np.log(q.n if unit=='n' else q.Kb).mean()
    ea=-(b[1]+(b[3]*xm if inter else 0)); eK=b[2]+(b[3]*am if inter else 0)
    return ea,eK
def fitE(q,unit='n',inter=False,sizefe=False):
    X=design(q,unit,inter,sizefe); b,r=tobit(np.log(q.Tstar),q.st.values,X); ea,eK=elast(b,q,unit,inter)
    return dict(ea=ea,eK=eK,E=ea/eK if eK>0 else np.nan,b=b)
# target-level bootstrap: resample the 2 targets per complexity level with replacement (all sizes, seeds, alphas, T of a target travel together)
tl=g.drop_duplicates('tid')[['tid','K']]; byl={k:list(v.tid) for k,v in tl.groupby('K')}
def boot_sample():
    pick=[]
    for k,ts in byl.items(): pick+=list(rng.choice(ts,size=len(ts),replace=True))
    return pick
def take(df,pick):
    G={t:x for t,x in df.groupby('tid')}
    return pd.concat([G[t] for t in pick])
B=int(sys.argv[1]) if len(sys.argv)>1 else 300
def job(args):
    e,sz,unit,seed=args
    rng=np.random.default_rng(seed)
    q=C[(C.eps==e)&((C['size']==sz) if sz!='pooled' else True)]
    pt=fitE(q,unit,False,sz=='pooled'); pi=fitE(q,unit,True,sz=='pooled')
    bs=[];bsi=[]
    G={t:x for t,x in q.groupby('tid')}
    for _ in range(B):
        pick=[]
        for k,ts in byl.items(): pick+=list(rng.choice(ts,size=len(ts),replace=True))
        qq=pd.concat([G[t] for t in pick])
        f=fitE(qq,unit,False,sz=='pooled'); fi=fitE(qq,unit,True,sz=='pooled')
        bs.append((f['ea'],f['eK'],f['E'])); bsi.append((fi['ea'],fi['eK'],fi['E'],fi['b'][3]))
    bs=np.array(bs);bsi=np.array(bsi)
    def ci(v): v=v[np.isfinite(v)]; return [float(np.percentile(v,2.5)),float(np.percentile(v,97.5))] if len(v)>10 else [None,None]
    return f'{e}|{sz}|{unit}',dict(n_cells=len(q),right=int((q.st=='right').sum()),left=int((q.st=='left').sum()),B=B,
      ea=pt['ea'],ea_ci=ci(bs[:,0]),eK=pt['eK'],eK_ci=ci(bs[:,1]),E=pt['E'],E_ci=ci(bs[:,2]),E_boot_median=float(np.nanmedian(bs[:,2])),frac_eK_le0=float(np.mean(bs[:,1]<=0)),
      inter_ea=pi['ea'],inter_eK=pi['eK'],inter_E=pi['E'],inter_E_ci=ci(bsi[:,2]),inter_coef=float(pi['b'][3]),inter_coef_ci=ci(bsi[:,3]))
if __name__=='__main__':
    from multiprocessing import Pool
    jobs=[(e,sz,u,1000*i+7) for i,(e,sz,u) in enumerate([(e,sz,u) for e in EPS for sz in SIZES+['pooled'] for u in (['n','Kb'] if sz=='pooled' else ['n'])])]
    with Pool(4) as p: res=dict(p.map(job,jobs))
    json.dump(res,open('partA_E.json','w'),indent=1)
    print('done')
826:   0.3298409547921379,
827:   0.49331783025096365
830:   0.4933178302509636,
832:   0.3298409547921379
{
 "summary": {
  "parquet_sha256": "a05b82039576b994143f4fc2660dd2f2765099e0442315a18a84c3a945cd4aca",
  "n_matrices": 26,
  "models": 65,
  "tasks_kept": [
   "arc_challenge",
   "arc_easy",
   "bbeh",
   "bbh",
   "bigcodebench",
   "boolq",
   "chembench",
   "commonsense_qa",
   "drop",
   "finance_fundamentals",
   "gsm8k",
   "gsm_symbolic",
   "hellaswag",
   "ifeval",
   "math",
   "medqa",
   "mmlu",
   "mmlu_pro",
   "musr",
   "paws",
   "piqa",
   "pre_flight",
   "race_h",
   "squad",
   "truthfulqa",
   "winogrande"
  ],
  "main": {
   "n_testable": 26,
   "holm_significant": 2,
   "n_unadjusted_p_le_0.05": 9,
   "threshold_one_third": 9,
   "G7_pass": false,
   "median_T": 0.02153178374257367
  },
  "merged": {
   "n_testable": 26,
   "holm_significant": 3,
   "n_unadjusted_p_le_0.05": 9,
   "threshold_one_third": 9,
   "G7_pass": false,
   "median_T": 0.01918183854464618
  }
 },
 "main": [
  {
   "matrix": "arc_challenge",
   "n_items_kept": 1170,
   "n_items_dropped": 0,
   "eligible_families": [
    "Qwen (Alibaba)",
    "Yi (01.AI)"
   ],
   "testable": true,
   "families": [
    "Qwen (Alibaba)",
    "Yi (01.AI)"
   ],
   "T_obs": 0.019909540711392934,
   "T_obs_sd_over_draws": 0.016499964468191235,
   "p": 0.02854857257137143,
   "null_mean": -0.010278297225050945,
   "null_q95": 0.018185093019150167,
   "n_perm": 20000,

exec
/bin/zsh -lc "rg --files experiments/31_*/results | rg '(summary|e1_tables|e2_tables|combined|aggreg)' ; rg -n '0.467|0.300|0.432|0.502|0.265|0.335|0.604|0.409|95.4|88.0|0.720|0.919' experiments/31_*/results.md; rg --files experiments/gpu | rg '(regrad|result|interaction).*json"'$'"' | head -35; sed -n '1,110p' experiments/31_*/code/summarize_e1.py" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 347ms:
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/results/e1/e1_tables.md
5:- **Within the two main arithmetic datasets, item difficulty does not carry over between training mixtures.** D1 (archive 03) and D2 (archive 06), lowest (0.10) versus highest (0.90) mixture at step 3000: a difficulty fitted on the other mixture predicts held-out answers worse than a difficulty fitted on the same mixture by **0.467 nats of cross-entropy (95% interval 0.432 to 0.502) in D1 and 0.300 (0.265 to 0.335) in D2** (other-mixture minus same-mixture, so positive means worse; threshold 0.05). Brier (equals RPS) gap 0.125 and 0.082, TVD gap 0.154 and 0.103 (TVD is the mean over five-model seed blocks; over each full 20-model test split it is 0.176 and 0.129, see the QA section). The cross-mixture Spearman correlation of item accuracy is **-0.72 in D1 and -0.34 in D2**, against within-mixture ceilings of 0.92 and 0.83. G2a, G2b, G3a, G4a, G4b and G5 behave as predicted; G3b missed (below).
16:| H2 | G2a: r_x <= 0.5 c, upper limit below | pass (r_x -0.720, c 0.919) | pass (-0.343, 0.831) | fail (0.593, 0.665) | Confirmed in D1, D2 |
19:| H3 | G3b: group x item within stratum / item within stratum < 0.25 | **fail** 0.604 | **fail** 0.409 | pass 0.133 | **Missed in D1, D2** |
20:| H4 | G4a: CE gap >= 0.05, interval above 0 | pass 0.467 | pass 0.300 | fail 0.010 | Confirmed in D1, D2 |
42:| D1 | 3000 (primary) | 0.467 [0.432, 0.502] | 0.125 | 0.154 | True | 0.954 [0.946, 0.961] | True | -0.720 (-0.611) | 0.919 | True | True | 0.760 | 0.850 |
45:| D2 | 3000 (primary) | 0.300 [0.265, 0.335] | 0.082 | 0.103 | True | 0.880 [0.846, 0.913] | True | -0.343 (-0.258) | 0.831 | True | True | 0.653 | 0.733 |
57:| D1 | 3000 | 64.456 [54.657, 74.255] | True | 0.604 [0.569, 0.639] | False | -0.000 [-0.000, -0.000] | True |
60:| D2 | 3000 | 68.434 [47.953, 88.915] | True | 0.409 [0.342, 0.477] | False | 0.001 [0.000, 0.001] | True |
174:| asym_mu0.3_1.0_g1.0 | 200/200 | 0.000±0.000 | 0.000±0.000 | 0.000±0.000 | 1.000±0.000 | 0.095±0.021 | 0.095±0.021 | 0.000±0.000 | 0.265±0.031 | 0.735±0.031 | 0.132 | 0.189 |  | 0.033 |
223:| D1 3000 | -0.7193 (executor -0.7197) | 0.9182 (0.9192) | 793.99 / 0.604315 (identical) | 0.4675 (0.4672) | identical |
224:| D2 3000 | -0.3412 (-0.3434) | 0.8279 (0.8308) | 73.4377 / 0.409329 (identical) | 0.3000 (0.2999) | identical |
254:| D1 step 3000 | 0.467150 [0.431813, 0.502488] | 0.124606 | 0.153945 | 0.176382 |
255:| D2 step 3000 | 0.299906 [0.265065, 0.334747] | 0.081604 | 0.103372 | 0.129450 |
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_pilot/runs/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr1e-05__s0/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_pilot/runs/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr1e-05__s0/spec.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_pilot/runs/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr1e-05__s0/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_pilot/runs/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr1e-05__s0/spec.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_pilot/runs/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s0/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_pilot/runs/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s0/spec.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_pilot/runs/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s0/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_pilot/runs/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s0/spec.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_pilot/runs/runs/qwen2.5-0.5b__base/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_pilot/runs/runs/qwen2.5-0.5b__base/spec.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_pilot/runs/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s0/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_pilot/runs/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s0/spec.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_pilot/runs/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s0/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_pilot/runs/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s0/spec.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_pilot/pilot_report.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s2/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s2/spec.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s0/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s0/spec.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s0/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s0/spec.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s2/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s2/spec.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s0/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s0/spec.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s1/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s1/spec.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s2/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s2/spec.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s1/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s1/spec.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s0/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s0/spec.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__base/summary.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/runs/runs/qwen2.5-0.5b__base/spec.json
"""Turn the saved E1 results into markdown tables.  Usage: python3 summarize_e1.py E1DIR OUT.md"""
import sys, os, json, glob


def f(x, n=3):
    return "n/a" if x is None else (f"{x:.{n}f}" if isinstance(x, (int, float)) else str(x))


def ci(d):
    return f"{f(d['est'])} [{f(d['lo'])}, {f(d['hi'])}]" if d and d.get("lo") is not None else "n/a"


def main(out, md):
    R = {}
    for p in glob.glob(os.path.join(out, "results", "*.json")):
        R[os.path.basename(p)[:-5]] = json.load(open(p))
    L = []
    L.append("## E1 pair gates (lowest vs highest mixture, group 0 vs 4), every archived checkpoint\n")
    L.append("Gap = other-mixture minus same-mixture cross-fit CE (nats; positive = a difficulty fitted on the other mixture predicts worse). 95% jackknife intervals over 8 seed blocks.\n")
    L.append("| set | step | CE gap [CI] | Brier gap | TVD gap (5-model-block mean) | G4a | ratio (G4b) [CI] | G4b | cross-group Spearman (Pearson) | within-group ceiling | G2a | G2b | MH>5% | LR>5% |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    keys = sorted((k for k in R if k.endswith("_g0-4")), key=lambda k: (k[:2], int(k.split("_c")[1].split("_")[0])))
    for k in keys:
        r = R[k]
        g4, g2, b = r["G4"], r["G2"], r["b_agreement"]
        a, bb = g4["G4a"], g4["G4b"]
        L.append(f"| {r['dataset']} | {r['ckpt']}{' (primary)' if r['primary'] else ''} | {ci(a.get('ce_gap_other_minus_same'))} | {f(a.get('brier_gap'))} | {f(a.get('tvd_gap'))} | {a.get('pass')} | {ci(bb.get('jack'))} | {bb.get('pass')} | {f(b['spearman_cross'])} ({f(b['pearson_cross'])}) | {f(g2['G2a'].get('ceiling_c'))} | {g2['G2a'].get('pass')} | {g2.get('G2b_pass')} | {f(r['DIF'].get('mh_prop_p05'))} | {f(r['DIF'].get('lr_prop_p05'))} |")
    L.append("\n## E1 group gates (all five mixtures), every archived checkpoint\n")
    L.append("| set | step | G3a diff of SS(group x stratum) minus 2 x SS(stratum) [CI] | G3a | G3b ratio [CI] | G3b | G5 CE(1PL) minus CE(stratum-1PL) [CI] | H1 order ok (all mixtures) |")
    L.append("|---|---|---|---|---|---|---|---|")
    keys = sorted((k for k in R if k.endswith("_groups")), key=lambda k: (k[:2], int(k.split("_c")[1].split("_")[0])))
    for k in keys:
        r = R[k]
        g3, g5 = r["G3"], r["G5"]
        h1 = all(v.get("order_ok") for v in r["H1"].values())
        L.append(f"| {r['dataset']} | {r['ckpt']} | {ci(g3['G3a'].get('diff'))} | {g3['G3a'].get('pass')} | {ci(g3['G3b'].get('jack'))} | {g3['G3b'].get('pass')} | {ci(g5.get('ce_1pl_minus_ce_stratum1pl'))} | {h1} |")
    L.append("\n## E1 primary-pair Andersen-type likelihood-ratio test\n")
    for k in keys:
        pass
    for k in sorted(R):
        if "Andersen_type" in R[k]:
            a = R[k]["Andersen_type"]
            L.append(f"- {R[k]['dataset']} step {R[k]['ckpt']}: LR {f(a['LR'],1)}, permutation p {f(a['p_perm'],4)}")
    open(md, "w").write("\n".join(L) + "\n")
    print(len(R), "result files ->", md)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'from pathlib import Path
import json,csv,re
p=next(Path('\\''experiments'\\'').glob('\\''35_*'\\'')); s=json.loads((p/'\\''summary35.json'\\'').read_text())
for arm in '\\''AB'\\'':
 print(arm)
 for w,d in s['\\''arms'\\''][arm]['\\''peak_info'\\''].items():print(w,d['\\''peak_step'\\''],format(d['\\''align_pp'\\''],'\\''.2f'\\''),[[format(x,'\\''.2f'\\'') for x in d[k]] for k in ['\\''pure_low'\\'','\\''pure_high'\\'']],d['\\''passing_steps'\\''])
# verify array partition without touching registry
import importlib.util
f=Path('\\''experiments/gpu/common/runs.py'\\'');sp=importlib.util.spec_from_file_location('\\''runs_audit'\\'',f);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
runs=m.expand('\\''main'\\'',['\\''g1'\\'','\\''g2'\\'','\\''g3'\\''])
a={10,11,13,14,37,38,40,41,43,44,45,47,48};b=set(range(9))|set(range(15,36));rem=set(range(len(runs)))-a-b
print('\\''REGISTRY'\\'',len(runs),'\\''array sizes'\\'',len(a),len(b),'\\''overlap'\\'',a&b,'\\''unlaunched'\\'',[(i,runs[i]['\\''run_id'\\''],runs[i]['\\''used_by'\\'']) for i in sorted(rem)])
print('\\''array1'\\'',[(i,runs[i]['\\''seed'\\''],runs[i]['\\''used_by'\\'']) for i in sorted(a)])
print('\\''array2 plans'\\'',sorted(set(t for i in b for t in runs[i]['\\''used_by'\\''])))
'" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 230ms:
A
32 3000 48.34 [['52.58', '42.50', '61.84'], ['44.10', '37.02', '49.61']] [750, 1000, 1500, 2000, 3000, 5000]
64 1500 55.32 [['53.98', '49.76', '57.58'], ['56.65', '50.57', '61.88']] [200, 300, 500, 750, 1000, 1500, 2000, 3000]
96 1000 55.52 [['52.89', '47.66', '58.60'], ['58.15', '53.51', '63.02']] [100, 200, 300, 500, 750, 1000, 1500, 2000]
128 500 50.20 [['45.67', '42.51', '48.62'], ['54.73', '50.79', '58.03']] [100, 200, 300, 500, 750, 1000, 1500, 2000]
384 100 24.26 [['25.08', '21.56', '28.54'], ['23.45', '20.91', '25.83']] [50, 100, 200, 300]
B
32 450 45.36 [['48.46', '37.65', '59.47'], ['42.27', '30.13', '54.03']] [450, 600]
64 200 52.85 [['54.10', '48.53', '59.25'], ['51.61', '42.60', '61.90']] [150, 200, 300]
96 150 57.62 [['60.77', '56.17', '65.27'], ['54.47', '45.58', '63.06']] [150, 200]
128 150 57.55 [['53.42', '44.71', '61.30'], ['61.68', '53.53', '69.38']] [100, 150, 200]
384 100 57.32 [['46.44', '39.73', '54.13'], ['68.20', '59.42', '76.43']] [50, 100, 150]
REGISTRY 49 array sizes 13 30 overlap set() unlaunched [(9, 'qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5__T610x32x2048__lr5e-06__s0', ['g1:M']), (12, 'qwen2.5-0.5b__L1_gradeschool1__T610x32x2048__lr5e-06__s0', ['g1:E', 'g2:E', 'g3:L1_a1']), (36, 'qwen2.5-0.5b__L3_olympiad1[cap-L3_olympiad-2.5M]__T610x32x2048__lr5e-06__s0', ['g1:Hrep']), (39, 'qwen2.5-0.5b__L3_olympiad1__T610x32x2048__lr5e-06__s0', ['g1:H', 'g2:H', 'g3:L3_a1']), (42, 'qwen2.5-0.5b__base', ['g1:base', 'g2:base', 'g3:base']), (46, 'qwen2.5-0.5b__web1__T610x32x2048__lr5e-06__s0', ['g1:N', 'g2:N'])]
array1 [(10, 1, ['g1:M']), (11, 2, ['g1:M']), (13, 1, ['g1:E', 'g2:E', 'g3:L1_a1']), (14, 2, ['g1:E', 'g2:E', 'g3:L1_a1']), (37, 1, ['g1:Hrep']), (38, 2, ['g1:Hrep']), (40, 1, ['g1:H', 'g2:H', 'g3:L3_a1']), (41, 2, ['g1:H', 'g2:H', 'g3:L3_a1']), (43, 0, ['g2:P']), (44, 1, ['g2:P']), (45, 2, ['g2:P']), (47, 1, ['g1:N', 'g2:N']), (48, 2, ['g1:N', 'g2:N'])]
array2 plans ['g3:L1_a0.03', 'g3:L1_a0.1', 'g3:L1_a0.3', 'g3:L2_a0.03', 'g3:L2_a0.1', 'g3:L2_a0.3', 'g3:L2_a1', 'g3:L3_a0.03', 'g3:L3_a0.1', 'g3:L3_a0.3']

codex
The independent recomputation matches Experiment 35’s reported means, intervals, peak steps, and gates; all 28 manifest hashes also match. The main concerns are in the paper’s interpretation and verification claims: its abstract says peak reversal shrinks with width despite the transformer results, and its blanket bootstrap description conflicts with the source methods.
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'from pathlib import Path
import json,csv,re,math
base=Path('\\''experiments'\\''); values=[]
def walk(x,src,key='\\'''\\''):
 if isinstance(x,dict):
  for k,v in x.items():walk(v,src,key+'\\''/'\\''+str(k))
 elif isinstance(x,list):
  for i,v in enumerate(x):walk(v,src,key+'\\''/'\\''+str(i))
 elif isinstance(x,(float,int)) and not isinstance(x,bool) and math.isfinite(x):values.append((float(x),src,key))
patterns=['\\''archive/0*/expt_v1/results/*summary.json'\\'','\\''archive/0*/expt_v1/results/gates.json'\\'','\\''archive/0*/expt_v1/results/*comparisons.csv'\\'','\\''archive/01*/expt_v1/results/*.json'\\'','\\''archive/1*/expt_v1/results/*summary.json'\\'','\\''archive/1*/expt_v1/results/gates.json'\\'','\\''32_*/results/*.json'\\'','\\''34_*/extra34.json'\\'','\\''34_*/results_by_width_step.csv'\\'','\\''34_*/mac_replay/*.json'\\'','\\''35_*/summary35.json'\\'','\\''13_*/expt_v1/results/gpu/gates.json'\\'','\\''13_*/AT*/partA_E.json'\\'','\\''22b_*/expt_v1/results_farmshare/analysis.json'\\'','\\''24_*/expt_v1/results/gates.json'\\'','\\''25_*/expt_v1/results/gates.json'\\'','\\''25_*/expt_v1/results/analysis.json'\\'','\\''26_*/expt_v1/results/gates.json'\\'','\\''27_*/expt_v1/results/summary27.json'\\'','\\''29_*/expt_v1/results/gates.json'\\'','\\''31_*/results/e1/D1_c3000_g0-4.json'\\'','\\''31_*/results/e1/D2_c3000_g0-4.json'\\'','\\''31_*/results/e1/D1_c3000_groups.json'\\'','\\''31_*/results/e1/D2_c3000_groups.json'\\'','\\''28_*/expt_v1/results/recompute28.json'\\'','\\''gpu/g1*/results_3seed/*regrad*.json'\\'']
files=set(f for pat in patterns for f in base.glob(pat))
for f in files:
 if f.suffix=='\\''.json'\\'':walk(json.loads(f.read_text()),str(f))
 else:
  for i,r in enumerate(csv.DictReader(f.open())):
   for k,v in r.items():
    try:walk(float(v),str(f),str(i)+'\\''/'\\''+k)
    except (ValueError,TypeError):pass
look={}
for v,src,key in values:
 for scale in [1,100]:
  for dec in [1,2,3,4,5,6,7,8,9]:
   token=[REDACTED_SECRET]'\\''.'\\''+str(dec)+'\\''f'\\'');look.setdefault(token,[]).append((src,key,scale))
print('\\''Numeric source records'\\'',len(values),'\\''files'\\'',len(files))
for f in [Path('\\''paper_latex_and_notes/tmlr/04_ranking_reversals.tex'\\''),Path('\\''paper_latex_and_notes/tmlr/08_limitations.tex'\\''),Path('\\''paper_latex_and_notes/icml2027/00_main.tex'\\'')]:
 miss=[]
 for i,line in enumerate(f.read_text().splitlines(),1):
  if line.startswith('\\''%'\\''):continue
  for token in re.findall(r'\\''(?<"'![A-Za-z0-9])[-+]?'"\\d+\\.\\d+'\\'',line):
   if token.lstrip('\\''+'\\'') not in look and '\\''-'\\''+token.lstrip('\\''+-'\\'') not in look:miss.append((i,token))
 print(f,'\\''unmatched decimal tokens'\\'',miss)
'" in /Users/brandomiranda/the-difficulty-confound
exec
/bin/zsh -lc "rg --files experiments/archive/01_* | rg 'json"'$'"'; rg --files experiments/gpu/g1*/results_3seed | rg -v '/runs/' | head -25; sed -n '1,100p' experiments/31_*/results/e1/D1_c3000_g0-4.json; git rev-parse HEAD; git diff --check; cmp -s AGENTS.md CLAUDE.md" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 2177ms:
Numeric source records 22930 files 97
paper_latex_and_notes/tmlr/04_ranking_reversals.tex unmatched decimal tokens [(18, '0.06875'), (37, '0.6469'), (99, '93.62'), (99, '91.51'), (99, '71.35'), (99, '69.31'), (101, '92.13'), (101, '94.07'), (101, '77.38'), (101, '74.49'), (101, '71.23'), (101, '77.84')]
paper_latex_and_notes/tmlr/08_limitations.tex unmatched decimal tokens [(78, '7.62939453125')]
paper_latex_and_notes/icml2027/00_main.tex unmatched decimal tokens [(178, '-2.98')]

 succeeded in 11668ms:
experiments/archive/01_fixed_width_addition_exposure/expt_v1/completion.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_101_balanced.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/summary.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/heartbeat.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_101_shuffled_labels.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_202_rich_long_carry.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_606_balanced.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_303_rich_long_carry.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/dispatch.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/cells.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_606_scarce_long_carry.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_808_balanced.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_707_rich_long_carry.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/runtime.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_808_rich_long_carry.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_303_balanced.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_404_balanced.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/config.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_505_shuffled_labels.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_707_scarce_long_carry.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/job_status.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_808_shuffled_labels.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_202_shuffled_labels.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_101_scarce_long_carry.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_404_scarce_long_carry.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_505_scarce_long_carry.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_101_rich_long_carry.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_303_shuffled_labels.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/summary_remote.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/verification.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_505_rich_long_carry.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_707_shuffled_labels.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_808_scarce_long_carry.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/artifact_manifest.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_404_rich_long_carry.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_606_shuffled_labels.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_505_balanced.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_202_balanced.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_707_balanced.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_404_shuffled_labels.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_606_rich_long_carry.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_303_scarce_long_carry.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/remote_artifact_manifest.json
experiments/archive/01_fixed_width_addition_exposure/expt_v1/results/learning_202_scarce_long_carry.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/sacct_g1s3.txt
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/report_as_run.md
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/gate.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/jobs_g1s3.txt
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/README_regrade.md
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/report_as_run.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/g1s3_report.out
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/README.md
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/inventory_g1s3.txt
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/gate_check.py
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/slurm_logs/g1s3_48737606_8.err
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/slurm_logs/g1s3_48737606_9.err
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/slurm_logs/g1s3_report_48737607.out
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/slurm_logs/g1s3_48737606_8.out
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/slurm_logs/g1s3_48737606_9.out
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/slurm_logs/g1s3_48737606_2.out
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/slurm_logs/g1s3_48737606_3.out
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/slurm_logs/g1s3_48737606_15.out
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/slurm_logs/g1s3_48737606_1.out
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/slurm_logs/g1s3_48737606_0.out
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/slurm_logs/g1s3_48737606_14.out
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/slurm_logs/g1s3_48737606_10.out
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/slurm_logs/g1s3_48737606_4.out
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/slurm_logs/g1s3_48737606_5.out
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/slurm_logs/g1s3_48737606_11.out
{"dataset": "D1", "ckpt": 3000, "group1": "0.10", "group2": "0.90", "primary": true, "G2": {"G2a": {"r_x": -0.7196757354052088, "r_w1": 0.9169344024932422, "r_w2": 0.9213803658197179, "ceiling_c": 0.9191546960125417, "r_x_pearson": -0.46316525108645146, "D": -1.1792530834114796, "D_jack": {"est": -1.1792530834114796, "se": 0.014215754205878322, "lo": -1.2128680005613817, "hi": -1.1456381662615776}, "r_x_jack": {"est": -0.7196757354052088, "se": 0.012450668790083023, "lo": -0.7491168887747885, "hi": -0.690234582035629}, "pass": true, "testable": true}, "G2b": {"0": {"r_x": 0.27543151018912526, "r_w1": 0.49665795472398927, "r_w2": 0.7338116411013524, "ceiling_c": 0.6036997505565591, "ratio": 0.45623923139806033, "r_x_jack": {"est": 0.27543151018912526, "se": 0.023595077162581336, "lo": 0.21963801851228237, "hi": 0.33122500186596815}, "ratio_jack": {"est": 0.45623923139806033, "se": 0.05291533616336476, "lo": 0.33111434422498337, "hi": 0.5813641185711373}, "pass": true}, "1": {"r_x": 0.2789577049331299, "r_w1": 0.7334218151892824, "r_w2": 0.4886114196610473, "ceiling_c": 0.598630331949541, "ratio": 0.4659932683742518, "r_x_jack": {"est": 0.2789577049331299, "se": 0.017879618953673543, "lo": 0.2366791243460354, "hi": 0.3212362855202243}, "ratio_jack": {"est": 0.4659932683742518, "se": 0.04158101772701751, "lo": 0.3676697854510368, "hi": 0.5643167512974668}, "pass": true}}, "G2b_pass": true}, "G4": {"mean_metrics_same_other_stratum": {"same": [0.1834433248655094, 0.0550907874168746, 0.0816180997062313], "other": [0.6505937040251979, 0.17969697203970406, 0.23556344751526676], "stratum": [0.2050443952212928, 0.06435846742668251, 0.08679223120293271]}, "G4a": {"ce_gap_other_minus_same": {"est": 0.4671503791596884, "se": 0.014944340251676349, "lo": 0.4318126297765203, "hi": 0.5024881285428565}, "brier_gap": 0.12460618462282946, "tvd_gap": 0.15394534780903546, "per_block_ce_gap": [0.5077933304155814, 0.44776046997264063, 0.4665302892792228, 0.519816203065923, 0.38195078454345294, 0.4700558246792709, 0.4857353404650604, 0.45756079085635515], "sign_flip_p_two_sided": 0.0078125, "pass": true}, "G4b": {"ratio": 0.9537599211743348, "jack": {"est": 0.9537599211743348, "se": 0.0031571665711223966, "lo": 0.9462944085339408, "hi": 0.9612254338147289}, "pass": true, "ce_other_minus_stratum": 0.44554930880390503, "testable": true}}, "b_agreement": {"spearman_cross": -0.7196757354052088, "pearson_cross": -0.6113505597221869, "spearman_within_g1": 0.9169344024932422, "pearson_within_g1": 0.9116431198778702, "spearman_within_g2": 0.9213803658197179, "pearson_within_g2": 0.913967752444852}, "DIF": {"mh_prop_p05": 0.7596153846153846, "lr_prop_p05": 0.8504273504273504, "mh_holm": 430, "lr_holm": 831, "n_purified_out": 1146}, "Andersen_type": {"LR": 36470.76696718235, "p_perm": 0.0078125}, "secs": 285.7}git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-ug5Oc1vQ' (errno=Operation not permitted)
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-ieBHXsVG' (errno=Operation not permitted)
2a2939022ed729f92ecc443ab99a006a307a3669
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-8zDu9pPA' (errno=Operation not permitted)
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-FD1Fe0uf' (errno=Operation not permitted)

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import ast, math, numpy as np
from pathlib import Path
p=next(Path('\\''experiments'\\'').glob('\\''35_*'\\''))
tree=ast.parse((p/'\\''run35.py'\\'').read_text())
names={'\\''digits_of'\\'','\\''carry_cells'\\'','\\''build_dataset'\\'','\\''training_ids'\\'','\\''check_invariants'\\''}
nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names or isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in {'\\''ARM_A'\\'','\\''ARM_B'\\''} for t in n.targets)]
ns={'\\''np'\\'':np};exec(compile(ast.Module(body=nodes,type_ignores=[]),'\\''run35-selected'\\'','\\''exec'\\''),ns);ns['\\''check_invariants'\\'']()
for arm in ['\\''A'\\'','\\''B'\\'']:
 cfg=ns['\\''ARM_'\\''+arm];a,b,c,s,c0,c1,c2,ans,pools,sp=ns['\\''build_dataset'\\''](cfg)
 for seed in cfg['\\''seeds'\\'']:
  for q in [.1,.5,.9]:
   ids=ns['\\''training_ids'\\''](cfg,pools,seed,q)
   assert len(ids)==len(set(ids))==7200 and not np.intersect1d(ids,sp['\\''test'\\'']).size
   assert c0[ids].sum()==c1[ids].sum()==3600
   assert np.all(np.bincount((a+b)[ids],minlength=1000)[ans]==40)
 print('\\''All seeds/mixtures dataset invariants'\\'',arm,'\\''PASS'\\'')
tree=ast.parse((p/'\\''analyze35.py'\\'').read_text());ns={'\\''np'\\'':np,'\\''math'\\'':math};exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='\\''spearman_rank'\\''],type_ignores=[]),'\\''rank-selected'\\'','\\''exec'\\''),ns)
print('\\''nonmonotonic vector rho'\\'',ns['\\''spearman_rank'\\'']([32,64,96,128,384],[300,200,100,150,50]))
'" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 6492ms:
CHECK_ONLY Arm A: OK (answers=180, test=2880, train=7200, c0=3600, c1=3600, c2=0, overlap=0)
CHECK_ONLY Arm B: OK (answers=180, test=2880, train=7200, c0=3600, c1=3600, c2=0, overlap=0)
All seeds/mixtures dataset invariants A PASS
All seeds/mixtures dataset invariants B PASS
nonmonotonic vector rho -0.9

exec
/bin/zsh -lc "rg --files experiments/archive/06_*/expt_v1/results | rg '(csv|json)"'$'"'; rg -n '93.62|71.35|92.13|0.6469|7.62939453125' experiments/archive/{03_*,06_*,09_*} --glob '*.md' --glob '*.json' --glob '*.csv' | head -25; rg --files experiments/gpu/g1*/results_3seed | rg 'regrad|report' | tail -18; rg -n 'pre-register|prereg|explor|freeze|post.hoc|written' experiments/13_*/AT*/README* experiments/27_*/PROTOCOL.md experiments/31_*/PROTOCOL.md experiments/34_*/PROTOCOL.md | head -35; nl -ba paper_latex_and_notes/icml2027/00_main.tex | tail -10" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 224ms:
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/prediction_metrics.csv
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/cell_test_metrics.csv
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/forecasts.csv
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/runtime.json
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/intervention_summary.json
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/calibration_metrics.csv
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/scored_forecasts.csv
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/prediction_summary.json
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/verification.json
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/frozen_forecasts.json
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/test_metrics.csv
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/input_digit_marginals.csv
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/probe_features.csv
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/cells.json
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/answer_counts.csv
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/intervention_seed_width.csv
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/prediction_comparisons.csv
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/input_marginal_total_variation.csv
experiments/archive/06_compositional_carry_marginal_matched/RESULTS_compositional.md:44:| 0.1 | Ones carry `(1,0)` | 93.62 [91.51, 95.60] |
experiments/archive/06_compositional_carry_marginal_matched/RESULTS_compositional.md:46:| 0.1 | Composed two-carry `(1,1)` | 71.35 [69.31, 73.66] |
experiments/archive/06_compositional_carry_marginal_matched/RESULTS_compositional.md:54:| 0.9 | Composed two-carry `(1,1)` | 92.13 [90.07, 94.07] |
experiments/archive/09_headroom_bounded_rlvr_utility_law/exploratory/results/exploratory_summary.json:224:        "lo": 3.7359629937627403,
experiments/archive/09_headroom_bounded_rlvr_utility_law/exploratory/results/exploratory_summary.json:444:        "lo": 2.4592913751351864,
experiments/archive/03_answer_matched_alignment/RESULTS_matched_alignment.md:95:Input marginal audit: total variation distance (half the absolute differences summed over ten digits) between endpoint training distributions, averaged across eight seeds, is 0.6459, 0.5786, 0.0668, 0.6469, 0.5853, 0.1336 for the six input positions (little-endian digits of the first operand, then the second). Zero would mean identical digit marginals; these values quantify the remaining mismatch. [All seed/position distances](expt_v1/results/input_marginal_distances.csv).
experiments/archive/09_headroom_bounded_rlvr_utility_law/exploratory/results/exploratory_forecasts.csv:67:8101,96,0.2,1000,2,logit_signal_difficulty,0.5243055555555556,0.3044645739970513,0.3583333333333333,-0.05386875933628199,False,False
experiments/archive/09_headroom_bounded_rlvr_utility_law/exploratory/results/exploratory_forecasts.csv:284:8202,96,0.2,100,2,twosided_base,0.7333333333333333,0.06432193162134071,0.11458333333333337,-0.050261401711992656,False,False
experiments/archive/09_headroom_bounded_rlvr_utility_law/exploratory/results/exploratory_forecasts.csv:532:8303,96,0.2,100,1,gain_base,0.9770833333333333,0.00424741475031814,-0.022222222222222143,0.026469636972540282,False,False
experiments/archive/09_headroom_bounded_rlvr_utility_law/exploratory/results/exploratory_forecasts.csv:567:8303,96,0.2,300,2,gain_rho,0.5402777777777777,0.1345615625485464,0.2465277777777778,-0.11196621522923139,False,False
experiments/archive/09_headroom_bounded_rlvr_utility_law/exploratory/results/exploratory_forecasts.csv:879:8404,96,0.8,100,2,twosided_signal_difficulty,0.9215277777777777,0.017544824066605298,-0.033333333333333326,0.050878157399938624,False,False
experiments/archive/09_headroom_bounded_rlvr_utility_law/exploratory/results/exploratory_forecasts.csv:1125:8505,96,0.8,100,1,utility_signal_difficulty,0.4486111111111111,0.12038061088191476,0.2131944444444444,-0.09281383356252965,False,False
experiments/archive/09_headroom_bounded_rlvr_utility_law/exploratory/results/exploratory_forecasts.csv:1201:8505,384,0.2,100,2,utility_base,0.9666666666666667,0.1165241845634673,0.023611111111111138,0.09291307345235617,True,False
experiments/archive/09_headroom_bounded_rlvr_utility_law/exploratory/results/exploratory_forecasts.csv:1287:8505,384,0.8,300,1,logit_base,0.9777777777777777,0.017079754251471235,0.015972222222222276,0.0011075320292489588,False,False
experiments/archive/09_headroom_bounded_rlvr_utility_law/exploratory/results/exploratory_forecasts.csv:1352:8606,96,0.2,300,1,twosided_signal_difficulty,0.9527777777777777,0.006019383024063768,0.004166666666666763,0.0018527163573970051,False,False
experiments/archive/09_headroom_bounded_rlvr_utility_law/exploratory/results/exploratory_forecasts.csv:1353:8606,96,0.2,300,1,logit_base,0.9527777777777777,0.03138134935628345,0.004166666666666763,0.027214682689616687,False,False
experiments/archive/09_headroom_bounded_rlvr_utility_law/exploratory/results/exploratory_forecasts.csv:1500:8606,384,0.2,1000,1,gain_base,0.9993055555555556,0.000684683046282001,-0.001388888888888884,0.002073571935170885,False,False
experiments/archive/09_headroom_bounded_rlvr_utility_law/exploratory/results/exploratory_forecasts.csv:1649:8707,96,0.2,1000,2,twosided_signal_difficulty,0.6229166666666667,0.22244067422277253,0.2965277777777777,-0.0740871035550052,False,False
experiments/archive/09_headroom_bounded_rlvr_utility_law/exploratory/results/exploratory_forecasts.csv:1735:8707,384,0.2,100,2,gain_difficulty,0.9520833333333333,0.03571235736296774,0.03333333333333344,0.0023790240296343024,False,False
experiments/archive/09_headroom_bounded_rlvr_utility_law/exploratory/results/exploratory_forecasts.csv:1835:8707,384,0.8,1000,1,twosided_base,0.9784722222222222,0.0119825371635995,0.01666666666666672,-0.0046841295030672185,False,False
experiments/archive/06_compositional_carry_marginal_matched/ARTIFACT_SHA256.json:64:  "expt_v1/results/calibration_6101_96_0.10_300.npz": "0487c7beeb1aaba83950fed48ff9df71835b604b379fb68f7de76966619389a0",
experiments/archive/06_compositional_carry_marginal_matched/ARTIFACT_SHA256.json:325:  "expt_v1/results/calibration_6505_32_0.50_300.npz": "3228aa123fd9df9c1b7a092913451f247a80f49dc527b90048151a581b32cc7b",
experiments/archive/06_compositional_carry_marginal_matched/ARTIFACT_SHA256.json:669:  "expt_v1/results/model_6303_32_0.20.pt": "6fcdebcab9077081dce035f50279bf7abc77d5a6a5c8556c2619fe0a89306262",
experiments/archive/06_compositional_carry_marginal_matched/ARTIFACT_SHA256.json:1004:  "expt_v1/results/test_6202_96_0.80_300.npz": "bea964f6f3a07c7be18b9c8393262d3c42963f5fbd14482d741127edae66f2aa",
experiments/archive/06_compositional_carry_marginal_matched/ARTIFACT_SHA256.json:1245:  "expt_v1/results/test_6606_128_0.80_3000.npz": "cedde35006c750bd1affb6e8b5e12f5f783ba939624568756fcfa1b8bce776b1",
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s0/regrade_pilot/DONE
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s0/regrade_pilot/gsm8k.jsonl
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s1/regrade_pilot/gsm8k.jsonl
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s1/regrade_pilot/DONE
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s1/regrade_pilot/gsm8k.jsonl
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s1/regrade_pilot/DONE
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s1/regrade_pilot/math500.jsonl
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s1/regrade_pilot/math500.jsonl
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s1/regrade_pilot/metrics.jsonl
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s1/regrade_pilot/metrics.jsonl
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s2/regrade_pilot/metrics.jsonl
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s2/regrade_pilot/math500.jsonl
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s2/regrade_pilot/DONE
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s2/regrade_pilot/gsm8k.jsonl
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s1/regrade_pilot/metrics.jsonl
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s1/regrade_pilot/math500.jsonl
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s1/regrade_pilot/DONE
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s1/regrade_pilot/gsm8k.jsonl
experiments/27_exp25_step_law_and_lr_edge_reanalysis_start_01Dec2026/PROTOCOL.md:5:**As of:** 12-01-2026 (written before any code of Experiment 27).
experiments/27_exp25_step_law_and_lr_edge_reanalysis_start_01Dec2026/PROTOCOL.md:12:In [Experiment 25](../25_alpha_elasticity_diagnosis/RESULTS_alpha_elasticity.md), Section "An exploratory reading" fitted $T^\star(\alpha) \approx T_0 + T_1 / \alpha$ to point-estimate geometric means at tuned learning rates and reported that $T_0 / (T_0 + T_1)$ was 93% (`hmm`) and 90% (`iid`, `masked`), without confidence intervals, censoring-aware individual-run fits, out-of-sample $\alpha$ forecasts, or sensitivity checks for the `33/64` tuned learning-rate settings that landed on the `0.5x` or `8x` grid boundary (nor for in-sample learning-rate selection on the same 3 seeds).
experiments/27_exp25_step_law_and_lr_edge_reanalysis_start_01Dec2026/PROTOCOL.md:14:This CPU-only secondary analysis locks four exploratory checks before writing `analyze27.py`:
experiments/27_exp25_step_law_and_lr_edge_reanalysis_start_01Dec2026/PROTOCOL.md:39:**TLDR-end:** [the-difficulty-confound: Exp 27 exploratory protocol] Exploratory CPU reanalysis protocol locked before coding: `20,000`-draw two-stage bootstrap CIs, censoring-aware nonlinear Tobit, interior-LR / grid-edge / leave-one-seed-out sensitivity checks, and $\alpha = 0.02$ extrapolation backtests on Experiment 25's 2,880 runs.
experiments/13_ginc_hmm_complexity_vs_alignment/AT1346_censoring_reanalysis/README.md:63:4. My laws omit the identification-floor offset and complexity-dependent exponent of Laolu's frozen law; I did not refit his exact nonlinear laws or reproduce his forecasts.csv. Results are exploratory, not pre-registered gates.
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/PROTOCOL.md:10:- Independent recompute: NOT written by the executor; a second agent in a separate run, from this file and the saved matrices only (Step 6). Result QA: Vals Codex Astra ultra, a separate task. [Updated 11 Dec 2026 after the QA: done, Codex CLI gpt-6-astra ultra, see QA_astra_ultra_11Dec2026.md and Amendment 4.]
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/PROTOCOL.md:12:## Disclosure of what was read before this freeze
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/PROTOCOL.md:16:## Step 0 freeze additions (decisions the plan left open; frozen with the plan)
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/PROTOCOL.md:20:- Item metadata facts read before the freeze (no accuracy): D1 `carry` takes values 0 and 2 (936 test items each, 117 answers x 8 per stratum); D2 and D3 `carry` takes values 1 and 2 (1,440 each) and `cell` takes values 0,1,2,3 (720 each); all items have a <= b and no item pair (a,b),(b,a) occurs among test items, so item halves need no twin rule.
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/PROTOCOL.md:65:### G. Family table (65 WILD models, written from the model names alone)
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/PROTOCOL.md:141:Status: plan v2, written 7 Dec 2026 and revised 11 Dec 2026 after the QA in section 6 (Gemini 4 Carbon high through agy). Nothing here has been run. The run is a separate task, CPU only first. [Updated 11 Dec 2026: the run (experiment 31) and its Astra ultra QA are done; see results.md.] Folder number: Experiment 29 is already used on the repository (cosine decay versus constant alpha), so the run takes the next free number on main (31 expected, 30 is planned for another track) and says which.
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/PROTOCOL.md:209:Scope limits written into the protocol: synthetic 3-digit addition and WILD only; results do not show that most difficulty across language-model benchmarks is exposure. Claims limited to the models and items tested (the repo's own rule).
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/PROTOCOL.md:220:### Amendment 1 (11 Dec 2026, written before any E1, E2-result or E3 analysis; applies to E1, E2 and E3)
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/PROTOCOL.md:221:- Data check (the only item-level step so far, run after the freeze commit and before any gate): for all three datasets every file has the item order of `heldout_items.npz`; correctness (prediction equals a + b) reproduces the repository's `test_metrics.csv` stratum counts exactly (D1, D2; D3 for steps 100, 300 and 1000), the cell counts of `cell_test_metrics.csv` exactly (D2, D3, all steps including step 0), the mean bits of the test metrics, and the `accuracy_summary.csv` accuracies of D1 to 1e-16. D3 has no stratum-level repository metrics at step 0 (cell counts are checked instead). No twin item pairs, a <= b everywhere, S_iso equals carry == 1 in D2 and D3. Stratum sizes: D1 936/936 (carry 0/2), D2 and D3 1,440/1,440 (carry 1/2).
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/PROTOCOL.md:232:### Amendment 3 (11 Dec 2026, written after E1 and E3 were analysed; changes no gate, threshold or contrast)
experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/PROTOCOL.md:239:- TVD in E1 is computed inside each five-model seed block and then averaged; the written definition (section 4.3) is over the full 20-model test split. Both are in results.md. CE, Brier and all gate decisions are unaffected.
   193	
   194	\newpage
   195	\appendix
   196	\onecolumn
   197	
   198	\section{Complete Pre-Registered Gate Ledger and Reproducibility}
   199	\label{app:ledger}
   200	All experiments follow pre-registered protocols with frozen train/validation/test splits, SHA-256 artifact manifests, independent plain-Python verifiers, and equal-prominence reporting of \textsc{not\_established} and \textsc{not\_supported} outcomes. Exact rational arithmetic tests (\texttt{test\_g6a\_lean\_identity.py}) accompany the Lean~4 formalization of Proposition~\ref{prop:nonident} (\texttt{DifficultyInvariance.lean}, zero \texttt{sorry}, standard axioms \texttt{propext}, \texttt{Classical.choice}, \texttt{Quot.sound}).
   201	
   202	\end{document}

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'from pathlib import Path
import json
for pat in ['\\''archive/06_*/expt_v1/config.json'\\'','\\''archive/06_*/expt_v1/results/intervention_summary.json'\\'','\\''archive/03_*/expt_v1/results/alignment_summary.json'\\'']:
 for p in Path('\\''experiments'\\'').glob(pat):
  d=json.loads(p.read_text());print(p, str(d)[:7500])
p=next(Path('\\''experiments'\\'').glob('\\''31_*/results/e3/e3_results.json'\\''));s=json.loads(p.read_text());print('\\''e3summary'\\'',s['\\''summary'\\'']);print('\\''families'\\'',set(tuple(x.get('\\''eligible_families'\\'',[])) for x in s['\\''main'\\'']))
'" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 198ms:
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/config.json {'digits': 3, 'seeds': [6101, 6202, 6303, 6404, 6505, 6606, 6707, 6808], 'split_seed': 20261026, 'train_widths': [32, 64, 128], 'heldout_widths': [96, 384], 'train_mixtures': [0.1, 0.5, 0.9], 'heldout_mixtures': [0.2, 0.8], 'minimum_pairs_per_answer_cell': 28, 'train_per_answer': 40, 'test_per_answer_cell': 4, 'calibration_per_answer_cell': 2, 'probe_per_answer_cell': 2, 'warmup_steps': 500, 'checkpoints': [300, 1000, 3000], 'batch_size': 256, 'learning_rate': 0.001, 'weight_decay': 0.0001, 'threads': 2, 'workers': 8, 'bootstrap_draws': 20000, 'analysis_seed': 26102026, 'crossover_min_gap': 0.05, 'pure_carry_crossover_min_gap': 0.1, 'predictive_min_relative_rmse_gain': 0.1, 'max_wall_seconds': 5400, 'ridge_lambda': 0.01, 'difficulty_elasticity_max': 1.0}
experiments/archive/06_compositional_carry_marginal_matched/expt_v1/results/intervention_summary.json {'status': 'SUPPORTED', 'pure_compositional_status': 'SUPPORTED', 'n_seed_blocks': 8, 'n_widths': 5, 'test_items_per_stratum': 1440, 'test_items_per_cell': 720, 'interval': '95% percentile bootstrap of complete seed blocks; fixed test set', 'p_value': None, 'threshold': 0.05, 'pure_threshold': 0.1, 'statistics': {'e_low': {'estimate': 0.22388888888888892, 'lo': 0.20784722222222224, 'hi': 0.23925347222222224}, 'e_high': {'estimate': 0.1806597222222222, 'lo': 0.14784592013888892, 'hi': 0.21611328124999984}, 'alignment': {'estimate': 0.20227430555555556, 'lo': 0.18050347222222224, 'hi': 0.22473090277777785}, 'structure': {'estimate': 0.02161458333333334, 'lo': 0.007342013888888905, 'hi': 0.03686631944444445}, 'balanced_gap': {'estimate': 0.014895833333333336, 'lo': 0.00840277777777778, 'hi': 0.021267361111111112}, 'pure_single_vs_double_low': {'estimate': 0.22350694444444447, 'lo': 0.20595442708333336, 'hi': 0.2399657118055555}, 'pure_double_vs_single_high': {'estimate': 0.17744791666666668, 'lo': 0.14616319444444445, 'hi': 0.2112326388888889}, 'pure_alignment': {'estimate': 0.20047743055555556, 'lo': 0.17748263888888888, 'hi': 0.22315104166666666}, 'pure_structure': {'estimate': 0.0230295138888889, 'lo': 0.010207682291666676, 'hi': 0.03513888888888889}, 'alignment_minus_abs_structure': {'estimate': 0.1806597222222222, 'lo': 0.14784592013888892, 'hi': 0.21611328124999987}}, 'by_width': {'32': {'e_low': 0.5077256944444444, 'e_high': 0.4418402777777778, 'alignment': 0.47478298611111114, 'structure': 0.03294270833333335, 'balanced_gap': 0.03411458333333334, 'pure_single_vs_double_low': 0.5151909722222223, 'pure_double_vs_single_high': 0.4272569444444444, 'pure_alignment': 0.4712239583333333, 'pure_structure': 0.043967013888888906}, '64': {'e_low': 0.28046875000000004, 'e_high': 0.30494791666666665, 'alignment': 0.29270833333333335, 'structure': -0.012239583333333321, 'balanced_gap': 0.03298611111111113, 'pure_single_vs_double_low': 0.2836805555555556, 'pure_double_vs_single_high': 0.30833333333333335, 'pure_alignment': 0.2960069444444445, 'pure_structure': -0.012326388888888876}, '128': {'e_low': 0.08975694444444446, 'e_high': 0.044965277777777785, 'alignment': 0.06736111111111112, 'structure': 0.022395833333333337, 'balanced_gap': 0.0009548611111111077, 'pure_single_vs_double_low': 0.08203125000000001, 'pure_double_vs_single_high': 0.0427951388888889, 'pure_alignment': 0.06241319444444446, 'pure_structure': 0.019618055555555555}, '96': {'e_low': 0.17126736111111113, 'e_high': 0.0802951388888889, 'alignment': 0.12578125, 'structure': 0.045486111111111116, 'balanced_gap': 0.0033854166666666685, 'pure_single_vs_double_low': 0.1662326388888889, 'pure_double_vs_single_high': 0.0787326388888889, 'pure_alignment': 0.12248263888888891, 'pure_structure': 0.043750000000000004}, '384': {'e_low': 0.07022569444444444, 'e_high': 0.03125, 'alignment': 0.05073784722222222, 'structure': 0.019487847222222222, 'balanced_gap': 0.0030381944444444337, 'pure_single_vs_double_low': 0.07039930555555557, 'pure_double_vs_single_high': 0.030121527777777782, 'pure_alignment': 0.050260416666666675, 'pure_structure': 0.020138888888888894}}}
e3summary {'parquet_sha256': 'a05b82039576b994143f4fc2660dd2f2765099e0442315a18a84c3a945cd4aca', 'n_matrices': 26, 'models': 65, 'tasks_kept': ['arc_challenge', 'arc_easy', 'bbeh', 'bbh', 'bigcodebench', 'boolq', 'chembench', 'commonsense_qa', 'drop', 'finance_fundamentals', 'gsm8k', 'gsm_symbolic', 'hellaswag', 'ifeval', 'math', 'medqa', 'mmlu', 'mmlu_pro', 'musr', 'paws', 'piqa', 'pre_flight', 'race_h', 'squad', 'truthfulqa', 'winogrande'], 'main': {'n_testable': 26, 'holm_significant': 2, 'n_unadjusted_p_le_0.05': 9, 'threshold_one_third': 9, 'G7_pass': False, 'median_T': 0.02153178374257367}, 'merged': {'n_testable': 26, 'holm_significant': 3, 'n_unadjusted_p_le_0.05': 9, 'threshold_one_third': 9, 'G7_pass': False, 'median_T': 0.01918183854464618}}
families {('Qwen (Alibaba)', 'Yi (01.AI)')}

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'from pathlib import Path
import csv,json,numpy as np
p=next(Path('\\''experiments'\\'').glob('\\''35_*'\\''))
rr=list(csv.DictReader((p/'\\''results_by_arm_width_step.csv'\\'').open()))
bad=[(r['\\''arm'\\''],r['\\''width'\\''],r['\\''step'\\''],r['\\''align'\\''],r['\\''pure_low'\\''],r['\\''pure_high'\\'']) for r in rr if float(r['\\''align'\\''])>=10 and r['\\''gate_pass'\\'']=='\\''False'\\'']
print('\\''Mean above10 but fails gate'\\'',bad)
p=next(Path('\\''experiments'\\'').glob('\\''archive/06_*/expt_v1'\\''))
r=list(csv.DictReader((p/'\\''results/cell_test_metrics.csv'\\'').open()));print('\\''06columns'\\'',r[0].keys()); cfg=json.loads((p/'\\''config.json'\\'').read_text()); ix=np.random.default_rng(cfg['\\''analysis_seed'\\'']).integers(8,size=(20000,8))
for q in [.1,.9]:
 for c in [1,2,3]:
  sub=[x for x in r if float(x['\\''mixture'\\''])==q and int(x['\\''step'\\''])==3000 and int(x['\\''cell'\\''])==c]
  a=np.array([np.mean([float(x['\\''accuracy'\\'']) for x in sub if int(x['\\''seed'\\''])==s]) for s in cfg['\\''seeds'\\'']])*100
  print(q,c,a.mean(),np.percentile(a[ix].mean(1),[2.5,97.5]))
'" in /Users/brandomiranda/the-difficulty-confound
 exited 1 in 80ms:
Traceback (most recent call last):
  File "<string>", line 11, in <module>
  File "<string>", line 11, in <listcomp>
KeyError: 'step'
Mean above10 but fails gate [('A', '32', '500', '11.54079861111111', '14.409722222222221', '8.671875'), ('A', '32', '10000', '13.307291666666664', '17.708333333333332', '8.906249999999998'), ('A', '96', '3000', '11.124131944444446', '15.052083333333336', '7.196180555555557'), ('A', '128', '50', '12.369791666666666', '15.347222222222221', '9.39236111111111'), ('A', '384', '500', '10.37326388888889', '12.109375', '8.63715277777778'), ('B', '32', '300', '14.683159722222221', '20.89409722222222', '8.472222222222221'), ('B', '32', '900', '17.039930555555557', '24.65277777777778', '9.427083333333332'), ('B', '32', '1200', '11.176215277777779', '18.159722222222225', '4.192708333333334'), ('B', '96', '100', '15.99826388888889', '22.62152777777778', '9.375'), ('B', '96', '300', '13.355034722222225', '5.998263888888893', '20.711805555555557'), ('B', '384', '200', '11.167534722222221', '9.262152777777777', '13.072916666666666')]
06columns dict_keys(['seed', 'width', 'mixture', 'steps', 'cell_id', 'mean_bits', 'correct', 'n'])

exec
/bin/zsh -lc "rg --files experiments/gpu/g1*/results_3seed | rg 'regrade/["'^/]*json$|regrade.*report.*json$'"'; head -4 experiments/archive/03_*/expt_v1/results/input_marginal_distances.csv; rg -n '7.62939453125|7.629394|12.25|12.2' experiments/archive/09_*/*.md experiments/archive/09_*/expt_v1/results/verification.json experiments/34_*/mac_replay/*.json" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 1ms:
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/g1s3_regrade_report.json
experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/regrade/gate_regrade.json
seed,column,total_variation
2101,0,0.6431623931623932
2101,1,0.5764957264957264
2101,2,0.06858974358974361
experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/mac_replay/mac_summary34.json:128:    1.2820512820512802,
experiments/archive/09_headroom_bounded_rlvr_utility_law/expt_v1/results/verification.json:29:  "unchanged_reference_sha256": "766123242a12da2ee6973f03ade252880983720ed9c65db88932c01decef2289",
experiments/archive/09_headroom_bounded_rlvr_utility_law/expt_v1/results/verification.json:32:  "item_rows": 11232000,
experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/mac_replay/repro_check_mac.json:4: "max_bits_diff": 12.246005058288574,
experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/mac_replay/repro_check_mac.json:129:   "max_bits_diff": 1.6312026977539062,
experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/mac_replay/repro_check_mac.json:786:   "max_bits_diff": 12.246005058288574,
experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/mac_replay/repro_check_mac.json:1128:   "max_bits_diff": 0.009321212768554688,
experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/mac_replay/repro_check_mac.json:1236:   "max_bits_diff": 0.40472841262817383,

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'from pathlib import Path
import csv,json,numpy as np
p=next(Path('\\''experiments'\\'').glob('\\''archive/06_*/expt_v1'\\''));r=list(csv.DictReader((p/'\\''results/cell_test_metrics.csv'\\'').open()));cfg=json.loads((p/'\\''config.json'\\'').read_text());ix=np.random.default_rng(cfg['\\''analysis_seed'\\'']).integers(8,size=(20000,8))
for q in [.1,.9]:
 for c in [1,2,3]:
  sub=[x for x in r if float(x['\\''mixture'\\''])==q and int(x['\\''steps'\\''])==3000 and int(x['\\''cell_id'\\''])==c]
  a=np.array([np.mean([int(x['\\''correct'\\''])/int(x['\\''n'\\'']) for x in sub if int(x['\\''seed'\\''])==s]) for s in cfg['\\''seeds'\\'']])*100
  print('\\''Study06'\\'',q,c,[round(a.mean(),2),*np.round(np.percentile(a[ix].mean(1),[2.5,97.5]),2)])
f=next(Path('\\''experiments'\\'').glob('\\''archive/03_*/expt_v1/results/input_marginal_distances.csv'\\''));r=list(csv.DictReader(f.open()));print('\\''TV03'\\'',[float(np.mean([float(x['\\''total_variation'\\'']) for x in r if int(x['\\''column'\\''])==c])) for c in range(6)])
p=next(Path('\\''experiments'\\'').glob('\\''gpu/g1*/results_3seed/regrade/g1s3_regrade_report.json'\\''));d=json.loads(p.read_text())
def walk(x,path='\\'''\\''):
 if isinstance(x,dict):
  for k,v in x.items():walk(v,path+'\\''/'\\''+k)
 elif isinstance(x,list):
  if len(x)<=3 and all(isinstance(v,(int,float)) for v in x):print(path,x)
  else:
   for i,v in enumerate(x):walk(v,path+'\\''/'\\''+str(i))
 elif isinstance(x,(int,float)) and not isinstance(x,bool):print(path,x)
print('\\''REGRADING'\\'');walk(d)
'" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 86ms:
Study06 0.1 1 [np.float64(93.62), np.float64(91.51), np.float64(95.6)]
Study06 0.1 2 [np.float64(93.78), np.float64(91.93), np.float64(95.55)]
Study06 0.1 3 [np.float64(71.35), np.float64(69.31), np.float64(73.66)]
Study06 0.9 1 [np.float64(74.28), np.float64(70.55), np.float64(77.38)]
Study06 0.9 2 [np.float64(74.49), np.float64(71.23), np.float64(77.84)]
Study06 0.9 3 [np.float64(92.13), np.float64(90.07), np.float64(94.07)]
TV03 [0.6458600427350427, 0.5786324786324786, 0.06682692307692306, 0.6469284188034188, 0.5852831196581196, 0.13362713675213675]
REGRADING
/n_done 16
/n_runs 16
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s0/gsm8k 42.08
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s0/math500 27.2
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s0/math500_L45 12.6
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s0/hellaswag 49.55
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s0/L1_heldout_bpb 0.1344
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s0/L3_heldout_bpb 0.3793
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s0/train_seconds 284.2
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s0/wall_seconds 450.4
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s1/gsm8k 42.53
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s1/math500 26.6
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s1/math500_L45 12.21
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s1/hellaswag 49.2
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s1/L1_heldout_bpb 0.1344
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s1/L3_heldout_bpb 0.3793
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s1/train_seconds 283.0
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s1/wall_seconds 452.8
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s2/gsm8k 43.97
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s2/math500 26.4
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s2/math500_L45 12.98
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s2/hellaswag 49.45
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s2/L1_heldout_bpb 0.1344
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s2/L3_heldout_bpb 0.3795
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s2/train_seconds 283.5
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr5e-06__s2/wall_seconds 457.0
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s0/gsm8k 43.44
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s0/math500 22.0
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s0/math500_L45 10.31
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s0/hellaswag 48.65
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s0/L1_heldout_bpb 0.1365
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s0/L3_heldout_bpb 0.3981
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s0/train_seconds 283.2
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s0/wall_seconds 444.7
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s1/gsm8k 40.71
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s1/math500 21.6
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s1/math500_L45 9.16
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s1/hellaswag 49.25
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s1/L1_heldout_bpb 0.137
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s1/L3_heldout_bpb 0.3994
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s1/train_seconds 282.9
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s1/wall_seconds 447.2
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s2/gsm8k 38.89
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s2/math500 22.6
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s2/math500_L45 6.87
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s2/hellaswag 50.05
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s2/L1_heldout_bpb 0.1372
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s2/L3_heldout_bpb 0.3995
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s2/train_seconds 282.8
/runs/qwen2.5-0.5b__L1_gradeschool1__T152x32x2048__lr2e-05__s2/wall_seconds 446.6
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s0/gsm8k 44.12
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s0/math500 26.2
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s0/math500_L45 12.98
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s0/hellaswag 49.0
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s0/L1_heldout_bpb 0.2126
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s0/L3_heldout_bpb 0.3468
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s0/train_seconds 282.2
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s0/wall_seconds 488.9
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s1/gsm8k 43.44
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s1/math500 27.2
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s1/math500_L45 15.65
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s1/hellaswag 48.95
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s1/L1_heldout_bpb 0.2125
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s1/L3_heldout_bpb 0.3469
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s1/train_seconds 282.3
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s1/wall_seconds 493.4
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s2/gsm8k 43.82
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s2/math500 26.8
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s2/math500_L45 13.36
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s2/hellaswag 49.0
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s2/L1_heldout_bpb 0.212
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s2/L3_heldout_bpb 0.3469
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s2/train_seconds 282.7
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr5e-06__s2/wall_seconds 491.3
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s0/gsm8k 38.59
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s0/math500 20.6
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s0/math500_L45 9.16
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s0/hellaswag 47.8
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s0/L1_heldout_bpb 0.2275
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s0/L3_heldout_bpb 0.3507
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s0/train_seconds 282.3
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s0/wall_seconds 498.1
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s1/gsm8k 38.51
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s1/math500 24.4
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s1/math500_L45 10.69
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s1/hellaswag 49.7
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s1/L1_heldout_bpb 0.2331
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s1/L3_heldout_bpb 0.351
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s1/train_seconds 282.1
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s1/wall_seconds 494.3
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s2/gsm8k 40.33
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s2/math500 20.6
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s2/math500_L45 9.54
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s2/hellaswag 48.25
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s2/L1_heldout_bpb 0.2316
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s2/L3_heldout_bpb 0.3512
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s2/train_seconds 282.3
/runs/qwen2.5-0.5b__L3_olympiad1__T152x32x2048__lr2e-05__s2/wall_seconds 500.1
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s0/gsm8k 8.64
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s0/math500 8.6
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s0/math500_L45 4.96
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s0/hellaswag 48.85
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s0/L1_heldout_bpb 0.238
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s0/L3_heldout_bpb 0.3777
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s0/train_seconds 287.4
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s0/wall_seconds 367.2
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s0/dropped_by_transform/L1_gradeschool 0
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s0/dropped_by_transform/L3_olympiad 31264
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s1/gsm8k 8.34
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s1/math500 7.4
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s1/math500_L45 3.05
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s1/hellaswag 49.3
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s1/L1_heldout_bpb 0.237
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s1/L3_heldout_bpb 0.3773
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s1/train_seconds 286.5
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s1/wall_seconds 366.7
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s1/dropped_by_transform/L1_gradeschool 0
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s1/dropped_by_transform/L3_olympiad 31264
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s2/gsm8k 8.72
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s2/math500 7.8
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s2/math500_L45 3.82
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s2/hellaswag 49.3
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s2/L1_heldout_bpb 0.24
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s2/L3_heldout_bpb 0.3789
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s2/train_seconds 286.6
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s2/wall_seconds 367.7
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s2/dropped_by_transform/L1_gradeschool 0
/runs/qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5[answer_only]__T152x32x2048__lr5e-06__s2/dropped_by_transform/L3_olympiad 31264
/runs/qwen2.5-0.5b__base/gsm8k 28.73
/runs/qwen2.5-0.5b__base/math500 20.0
/runs/qwen2.5-0.5b__base/math500_L45 8.4
/runs/qwen2.5-0.5b__base/hellaswag 48.7
/runs/qwen2.5-0.5b__base/L1_heldout_bpb 0.1948
/runs/qwen2.5-0.5b__base/L3_heldout_bpb 0.3659
/runs/qwen2.5-0.5b__base/wall_seconds 159.3
/gpu_hours 1.924
/readout/gsm8k_E_minus_H@5e-06/per_seed [-2.05, -0.91, 0.15]
/readout/gsm8k_E_minus_H@5e-06/mean -0.94
/readout/gsm8k_E_minus_H@5e-06/ci95_items [-2.98, 1.09]
/readout/gsm8k_E_minus_H@5e-06/n_items 1319
/readout/gsm8k_E_minus_H@5e-06/n_seeds 3
/readout/gsm8k_E_minus_H@5e-06/ci95_seeds_t [-3.67, 1.8]
/readout/math500L45_H_minus_E@5e-06/per_seed [0.38, 3.44, 0.38]
/readout/math500L45_H_minus_E@5e-06/mean 1.4
/readout/math500L45_H_minus_E@5e-06/ci95_items [-1.78, 4.58]
/readout/math500L45_H_minus_E@5e-06/n_items 262
/readout/math500L45_H_minus_E@5e-06/n_seeds 3
/readout/math500L45_H_minus_E@5e-06/ci95_seeds_t [-2.98, 5.78]
/readout/gsm8k_E_minus_H@2e-05/per_seed [4.85, 2.2, -1.44]
/readout/gsm8k_E_minus_H@2e-05/mean 1.87
/readout/gsm8k_E_minus_H@2e-05/ci95_items [0.03, 3.69]
/readout/gsm8k_E_minus_H@2e-05/n_items 1319
/readout/gsm8k_E_minus_H@2e-05/n_seeds 3
/readout/gsm8k_E_minus_H@2e-05/ci95_seeds_t [-5.98, 9.72]
/readout/math500L45_H_minus_E@2e-05/per_seed [-1.15, 1.53, 2.67]
/readout/math500L45_H_minus_E@2e-05/mean 1.02
/readout/math500L45_H_minus_E@2e-05/ci95_items [-1.91, 4.07]
/readout/math500L45_H_minus_E@2e-05/n_items 262
/readout/math500L45_H_minus_E@2e-05/n_seeds 3
/readout/math500L45_H_minus_E@2e-05/ci95_seeds_t [-3.85, 5.88]
/readout/gsm8k_E@5e-06_minus_F/per_seed [33.43, 34.19, 35.25]
/readout/gsm8k_E@5e-06_minus_F/mean 34.29
/readout/gsm8k_E@5e-06_minus_F/ci95_items [31.72, 36.85]
/readout/gsm8k_E@5e-06_minus_F/n_items 1319
/readout/gsm8k_E@5e-06_minus_F/n_seeds 3
/readout/gsm8k_E@5e-06_minus_F/ci95_seeds_t [32.02, 36.56]
/readout/math500_L45_E@5e-06_minus_F/per_seed [7.63, 9.16, 9.16]
/readout/math500_L45_E@5e-06_minus_F/mean 8.65
/readout/math500_L45_E@5e-06_minus_F/ci95_items [4.83, 12.34]
/readout/math500_L45_E@5e-06_minus_F/n_items 262
/readout/math500_L45_E@5e-06_minus_F/n_seeds 3
/readout/math500_L45_E@5e-06_minus_F/ci95_seeds_t [6.46, 10.84]
/readout/gsm8k_E@5e-06_minus_base/per_seed [13.34, 13.8, 15.24]
/readout/gsm8k_E@5e-06_minus_base/mean 14.13
/readout/gsm8k_E@5e-06_minus_base/ci95_items [11.68, 16.55]
/readout/gsm8k_E@5e-06_minus_base/n_items 1319
/readout/gsm8k_E@5e-06_minus_base/n_seeds 3
/readout/gsm8k_E@5e-06_minus_base/ci95_seeds_t [11.67, 16.58]
/readout/gsm8k_E@2e-05_minus_F/per_seed [34.8, 32.37, 30.17]
/readout/gsm8k_E@2e-05_minus_F/mean 32.45
/readout/gsm8k_E@2e-05_minus_F/ci95_items [29.87, 34.93]
/readout/gsm8k_E@2e-05_minus_F/n_items 1319
/readout/gsm8k_E@2e-05_minus_F/n_seeds 3
/readout/gsm8k_E@2e-05_minus_F/ci95_seeds_t [26.7, 38.2]
/readout/math500_L45_E@2e-05_minus_F/per_seed [5.34, 6.11, 3.05]
/readout/math500_L45_E@2e-05_minus_F/mean 4.83
/readout/math500_L45_E@2e-05_minus_F/ci95_items [1.65, 7.89]
/readout/math500_L45_E@2e-05_minus_F/n_items 262
/readout/math500_L45_E@2e-05_minus_F/n_seeds 3
/readout/math500_L45_E@2e-05_minus_F/ci95_seeds_t [0.89, 8.78]
/readout/gsm8k_E@2e-05_minus_base/per_seed [14.71, 11.98, 10.16]
/readout/gsm8k_E@2e-05_minus_base/mean 12.28
/readout/gsm8k_E@2e-05_minus_base/ci95_items [9.91, 14.63]
/readout/gsm8k_E@2e-05_minus_base/n_items 1319
/readout/gsm8k_E@2e-05_minus_base/n_seeds 3
/readout/gsm8k_E@2e-05_minus_base/ci95_seeds_t [6.59, 17.97]
/readout/gsm8k_H@5e-06_minus_F/per_seed [35.48, 35.1, 35.1]
/readout/gsm8k_H@5e-06_minus_F/mean 35.23
/readout/gsm8k_H@5e-06_minus_F/ci95_items [32.55, 37.86]
/readout/gsm8k_H@5e-06_minus_F/n_items 1319
/readout/gsm8k_H@5e-06_minus_F/n_seeds 3
/readout/gsm8k_H@5e-06_minus_F/ci95_seeds_t [34.69, 35.77]
/readout/math500_L45_H@5e-06_minus_F/per_seed [8.02, 12.6, 9.54]
/readout/math500_L45_H@5e-06_minus_F/mean 10.05
/readout/math500_L45_H@5e-06_minus_F/ci95_items [5.98, 14.12]
/readout/math500_L45_H@5e-06_minus_F/n_items 262
/readout/math500_L45_H@5e-06_minus_F/n_seeds 3
/readout/math500_L45_H@5e-06_minus_F/ci95_seeds_t [4.26, 15.84]
/readout/gsm8k_H@5e-06_minus_base/per_seed [15.39, 14.71, 15.09]
/readout/gsm8k_H@5e-06_minus_base/mean 15.06
/readout/gsm8k_H@5e-06_minus_base/ci95_items [12.56, 17.56]
/readout/gsm8k_H@5e-06_minus_base/n_items 1319
/readout/gsm8k_H@5e-06_minus_base/n_seeds 3
/readout/gsm8k_H@5e-06_minus_base/ci95_seeds_t [14.21, 15.91]
/readout/gsm8k_H@2e-05_minus_F/per_seed [29.95, 30.17, 31.61]
/readout/gsm8k_H@2e-05_minus_F/mean 30.58
/readout/gsm8k_H@2e-05_minus_F/ci95_items [28.13, 32.95]
/readout/gsm8k_H@2e-05_minus_F/n_items 1319
/readout/gsm8k_H@2e-05_minus_F/n_seeds 3
/readout/gsm8k_H@2e-05_minus_F/ci95_seeds_t [28.33, 32.83]
/readout/math500_L45_H@2e-05_minus_F/per_seed [4.2, 7.63, 5.73]
/readout/math500_L45_H@2e-05_minus_F/mean 5.85
/readout/math500_L45_H@2e-05_minus_F/ci95_items [2.29, 9.41]
/readout/math500_L45_H@2e-05_minus_F/n_items 262
/readout/math500_L45_H@2e-05_minus_F/n_seeds 3
/readout/math500_L45_H@2e-05_minus_F/ci95_seeds_t [1.58, 10.13]
/readout/gsm8k_H@2e-05_minus_base/per_seed [9.86, 9.78, 11.6]
/readout/gsm8k_H@2e-05_minus_base/mean 10.41
/readout/gsm8k_H@2e-05_minus_base/ci95_items [8.04, 12.81]
/readout/gsm8k_H@2e-05_minus_base/n_items 1319
/readout/gsm8k_H@2e-05_minus_base/n_seeds 3
/readout/gsm8k_H@2e-05_minus_base/ci95_seeds_t [7.85, 12.97]
/readout/gsm8k_F_minus_base/per_seed [-20.09, -20.39, -20.02]
/readout/gsm8k_F_minus_base/mean -20.17
/readout/gsm8k_F_minus_base/ci95_items [-22.87, -17.46]
/readout/gsm8k_F_minus_base/n_items 1319
/readout/gsm8k_F_minus_base/n_seeds 3
/readout/gsm8k_F_minus_base/ci95_seeds_t [-20.67, -19.67]
/readout/math500L45_F_minus_base/per_seed [-3.44, -5.34, -4.58]
/readout/math500L45_F_minus_base/mean -4.45
/readout/math500L45_F_minus_base/ci95_items [-8.02, -1.02]
/readout/math500L45_F_minus_base/n_items 262
/readout/math500L45_F_minus_base/n_seeds 3
/readout/math500L45_F_minus_base/ci95_seeds_t [-6.84, -2.07]
/readout/gsm8k_interaction_lr/mean 2.81
/readout/gsm8k_interaction_lr/ci95_items [0.66, 5.03]
/verdicts/format_share_of_H_gain -1.339

exec
/bin/zsh -lc "rg -n '7.62939453125|7.62939|7.63e-05|7.6294' paper_latex_and_notes experiments/archive/09_* --glob '*.md' --glob '*.json' --glob '*.txt' --glob '*.log' | head -15; nl -ba experiments/archive/06_*/expt_v1/run.py | sed -n '228,245p'; nl -ba experiments/13_*/AT*/README.md | sed -n '20,70p'; rg -n 'family|power' experiments/31_*/results.md | tail -15" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 0ms:
   228	                                    cell_id=cid,
   229	                                    mean_bits=float(loss[cmask].mean()),
   230	                                    correct=int(np.sum(prediction[cmask] == (a + b)[ids[cmask]])),
   231	                                    n=int(cmask.sum()),
   232	                                )
   233	                            )
   234	
   235	            advance(
   236	                net,
   237	                x,
   238	                y,
   239	                trains[q],
   240	                c,
   241	                torch.Generator().manual_seed(seed + 10000),
   242	                max(c['checkpoints']),
   243	                on_step,
   244	            )
   245	            torch.save(net.state_dict(), out / f'model_{seed}_{width}_{q:.2f}.pt')
    20	
    21	E (point [95% target-level bootstrap]), K = n states; pooled = size fixed effects:
    22	| eps* | S | M | L | pooled | pooled, K in bits |
    23	|---|---|---|---|---|---|
    24	| 0.02 | 1.11 [1.08, 1.14] | 1.08 [1.01, 1.16] | 1.09 [0.99, 1.20] | 1.09 [1.06, 1.12] | 1.15 [1.12, 1.18] |
    25	| 0.05 | 1.04 [1.01, 1.07] | 1.03 [0.95, 1.11] | 1.01 [0.93, 1.08] | 1.03 [0.99, 1.07] | 1.09 [1.04, 1.13] |
    26	| 0.10 | 0.98 [0.95, 1.00] | 1.02 [0.95, 1.09] | 0.91 [0.80, 1.03] | 0.98 [0.93, 1.03] | 1.03 [0.97, 1.09] |
    27	
    28	Pooled e_alpha / e_K: eps* 0.02: 1.04 / 0.95; 0.05: 0.68 / 0.66; 0.10: 0.44 / 0.45 (every e_K CI is above 0, in no bootstrap draw was e_K <= 0). With an alpha x n interaction term in the T* regression, the alpha-elasticity grows with complexity (interaction coefficient -0.27 [-0.31, -0.23] pooled at eps* 0.02, similar at 0.05 and 0.10), and E at the centre point stays 1.05 / 1.02 / 0.98.
    29	
    30	Reading: once censored runs are kept, **E is about 1 at every eps* (0.98 to 1.09 pooled), not 0.58**. Alignment and complexity cost about the same data at the chosen targets; neither dial clearly dominates. It is a censoring-aware version of the earlier model-free estimate, not the frozen law's E (below).
    31	
    32	## B. Interaction law vs separable law, held out
    33	Separable law (the shape of Laolu's M_K_coef law without its identification-floor offset, since the learning term already has the floor removed): ln L = c + kappa ln n + b ln alpha - gamma ln T (size intercepts when pooled). Interaction law adds delta ln n ln alpha (alignment cost depends on complexity). Also a variant with a complexity-dependent learning rate (adds gamma1 ln n ln T, columns 'rate') and one with both extras (columns 'both'). Fit by OLS on ln(learning term) over runs/checkpoints whose learning term is above the 0.015-bit resolution floor (1,571 of 1,800 rows kept; 229 dropped = 12.7%); "clip" variant keeps all 1,800 with values clipped at 0.015 (below).
    34	
    35	Held-out RMSE in log2 units (factor 2^RMSE), pooled, rows above the floor:
    36	| held out | separable | rate variant | **interaction** | both |
    37	|---|---|---|---|---|
    38	| one target at a time (10 folds) | 0.904 | 0.898 | **0.862** | 0.860 |
    39	| one complexity level at a time (5 folds) | 0.935 | 0.926 | **0.895** | 0.891 |
    40	| of which level n=32 (the level the original protocol held out) | 0.823 | 0.821 | 0.829 | 0.827 |
    41	| of which n=128 / n=8 | 0.869 / 1.269 | 0.858 / 1.249 | 0.857 / 1.151 | 0.848 / 1.144 |
    42	| one alpha at a time (4 folds) | 0.975 | 0.988 | **0.940** | 0.956 |
    43	
    44	Relative RMSE reduction of the interaction law over separable (point [95% target-level bootstrap of the held-out errors]): target 4.6% [3.8, 5.3]; level 4.2% [3.5, 4.9]; alpha 3.5% [2.9, 4.1]. Per size, target-held-out: S 2.2% [1.5, 2.9], M 4.9% [3.9, 5.8], L 14.0% [12.1, 15.6]; level-held-out: S 0.8% [0.1, 1.5], M 4.5% [3.5, 5.3], L 14.6% [13.1, 16.1]. Clip variant, pooled: 5.3% / 6.1% / 6.1% (target / level / alpha), 1,800 rows.
    45	So the interaction law fits held-out data a little better (about 4-5% pooled, 12-15% at L, about 1% at S for a held-out level), and it does not beat the separable law at the held-out level n=32 (0.829 vs 0.823). Neither law is good in absolute terms: held-out error is about 0.9 log2 units, a factor of 1.9 on the learning term.
    46	
    47	Coefficients (refit on all rows, 95% target bootstrap, 1,000 resamples), pooled: separable kappa 0.393 [0.374, 0.411], b -0.333 [-0.347, -0.319], gamma 0.828; interaction + rate variant delta -0.156 [-0.172, -0.141], gamma1 -0.020 (x*t coefficient +0.020 [0.015, 0.025]). delta is negative at every size (S -0.100, M -0.145, L -0.213; all CIs exclude 0).
    48	
    49	Law-implied E (elasticity ratio at the centre of the grid), pooled:
    50	- separable: 0.85 [0.82, 0.88], the same at every eps* (e_alpha 0.40, e_K 0.47); per size S 0.87, M 0.86, L 0.77.
    51	- interaction + rate variant: eps* 0.02: 0.77 [0.74, 0.79]; 0.05: 0.81 [0.78, 0.84]; 0.10: 0.85 [0.82, 0.88]; per size at 0.02: S 0.91, M 0.69, L 0.60.
    52	Laolu's frozen value (his M_K_both law, with an identification-floor offset and a complexity-dependent exponent): 0.575 [0.567, 0.586]. My laws, which have no offset term and fit the learning term in log space, give 0.77-0.85.
    53	
    54	## What the two parts say together
    55	- The law-based E is below 1 (0.58 frozen; 0.77-0.85 here); the T*-based E with censoring kept is about 1 (0.98-1.09). They differ because a power law fit over all five checkpoints is dominated by early, high-loss rows and by the plateau near the resolution floor, while T* at a fixed eps* looks only at the crossing. So E < 1 is a property of the law fit, not of the crossing times.
    56	- Interaction (alignment cost rises with complexity) is real in every size and every eps* (T* regression delta -0.15 to -0.47; law delta -0.10 to -0.21), and it is what a separable law cannot represent; it buys 4-5% held-out error pooled, more at L.
    57	- E is not established as different from 1. Its interval straddles 1 at eps* 0.05 [0.99, 1.07] and 0.10 [0.93, 1.03]. At 0.02 it is 1.09 [1.06, 1.12], slightly above 1, but that interval is the optimistic one (limits 1-2).
    58	
    59	## Limits (all disclosed)
    60	1. Only 10 targets (2 per complexity level). The bootstrap resamples targets within level (all sizes, seeds, alphas travel together); with 2 per level it understates uncertainty, so read the intervals as a lower bound. Bootstrap of held-out errors does not refit.
    61	2. Five checkpoints spaced 4x apart; T* is a log-log interpolation. At eps* 0.02, 51% of runs are censored (S 59%, S's n=128 runs all censored), so those e values lean on the Tobit's normal-error extrapolation.
    62	3. Single Tobit sigma; heteroskedasticity by size not modelled (per-size fits shown).
    63	4. My laws omit the identification-floor offset and complexity-dependent exponent of Laolu's frozen law; I did not refit his exact nonlinear laws or reproduce his forecasts.csv. Results are exploratory, not pre-registered gates.
    64	5. Data are Laolu's saved metrics only (on SNAP, copied earlier); not independently regenerated.
    65	
    66	TLDR-end: [Exp 13-GPU: censoring re-analysis] E≈1 with censoring kept; interaction law +4–5% held out; G4 (E established) still not established.
8:- **Real LLMs (E3, 65 models, 26 benchmark matrices): G7 fails.** 2 of 26 matrices are significant after Holm correction (3 of 26 with one model per lineage), 9 of 26 at unadjusted 0.05; the pass line is 9 significant after Holm. Median T (within-family minus between-family Spearman agreement) is 0.022. Only two families (Qwen, Yi) are eligible, so the power is limited and this does not show that real LLM families agree on item difficulty.
9:- **Simulation (E2, partial: 25,025 of 86,000 replicates; 54 of 226 cells complete)** calibrates the gates: with no exposure effect (8,000 replicates in 8 cells, plus QA cells) G2a, G2b, G3a, G4a and G4b reject in at most 0.5% of replicates in every cell; real ability differences between groups (impact cells, no exposure effect) do not trigger them either. A gap of 0.07 to 0.08 nats (gamma 0.5) is detected in at least 97.5% of runs at every size (20 to 160 models per group). Mantel-Haenszel is conservative (Holm any-flag 0% to 2.5%), LR-DIF is anticonservative (5.2% to 19%; some settings are near nominal); the Andersen-type test has size 7% (SE 1.8%) and power 100% at gamma 1, n 40.
76:T is within-family minus between-family Spearman agreement of item accuracy (positive: models of one family agree with each other more than with the other family); null from 20,000 label permutations inside ability terciles; T averages exact 3-versus-3 statistics over 200 random six-model Qwen subsets; the implemented null fixes one six-Qwen plus six-Yi subset for all 20,000 permutations (deviates from Amendment 1, see the QA section). Items per matrix are after the protocol's cap of 2,000. Power limit: only two families have at least 6 models, so there is one family pair; this is not repaired by adding families after seeing results. The release-date split and the Rasch-tree check were not run (no release-date table; no R on this machine).
147:Columns are shares of replicates in which each gate passes (the gate finds non-invariance for G2a, G2b, G3a, G4a, G4b, the Holm columns and G7; it finds the invariant picture for G3b and G5), with the Monte Carlo standard error. "MH p<.05" and "LR p<.05" are the mean shares of items flagged. CE gap = other-group minus same-group cross-fit cross-entropy in nats, mean over replicates. Cell names: null = gamma 0 (no exposure effect); ref = reference power cells at gamma 0.5, 1, 2 with n models per group; impact = real ability differences, no exposure effect; itemdif = item-level DIF (eta 0.5); cluster = correlated item blocks (rho); common_z, unbal4, asym = QA cells; andersen = cells with the Andersen-type test; g7 = G7 cells (listed with the family sizes). E2 saved CE but not Brier or TVD summaries, and E3 computes rank statistics only, so those two metrics are not available there. The E2 G5 column evaluates the first simulated group (exposure mean about +1), not the balanced-history control of E1.
211:- A pure per-type shift (gamma 1; symmetric reference cells; the asymmetric and common-exposure QA cells have lower power, below) is found by G3a and G4a in 100% of runs and by G2a in 52% to 100% (n 20: 52%, n 40: 87%, n 80 and 160: at least 99%); G2b is 0% there by design (a shift per type leaves within-stratum order unchanged), and G5 passes in at most 1% (it detects the shift).
213:- With weakly different group exposures (asymmetric means 0.3 and 1.0, gamma 1) power is low: G4a 9.5%, G2a and G3a 0%. D3 at step 1000 cannot be told apart from invariance on that evidence alone, but its observed gap (0.010, upper limit 0.013) is far below the 0.07 to 0.08 nats that gamma 0.5 gives, which is detected in at least 97.5% of runs.
214:- G7 (the family permutation test) has size 5.5% to 6.5% and power 100% when item-level correlation rho is 0.4 or more, for the four family-size patterns tried (6x5 families, 15x5, 8x6, mixed).
227:The small differences in the Spearman values come from float round-off: the second agent's item means broke ties that are exact ties; with integer counts (`independent_recompute/tiecheck.py`) the values agree with the executor's to 6 digits. The second agent's G4a used its own Rasch EM and its own random item halves. Limits: the same model family wrote both analyses (separate runs, separate code, no shared files); the independent recompute covers G2a, G2b, G3a, G3b and G4a of the three primary settings, not G4b, G5, DIF, E2 or E3.
233:- G7 has one family pair (Qwen, Yi); no release-date split; no Rasch tree; H8 (GPU) not run; G6b not evaluated.
258:Checked by me against the code or data before editing: F01 (gates.py applies the absolute value inside each seed block), F05 (e1_checkpoints.py: D2 and D3 strata are S_iso versus S_comp), F06, F16, F17, F18, F19, F20. The other findings are accepted from the reviewer's recomputation and were not re-derived here. Both models are from the same lab family as the executor, so this is a second reading, not a human audit.

exec
/bin/zsh -lc "rg -n '7\\.62939453125|7\\.62939|7\\.6294e|7\\.63e-05' --glob '*.md' --glob '*.json' --glob '*.log' --glob '*.txt' --glob '*.csv' --glob '*.py' | head -20; cat experiments/archive/09_*/expt_v1/results/verification.json; rg -n '20000|2000|bootstrap|ci95_items|ci95_seeds' experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/regrade*.py experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/*report*.py; cat experiments/34_*/repro_check.json | head -14; git show --format=fuller --no-patch 2a293902" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 2540ms:
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/qa/qa_codex_vals_readonly.md:3142:    78	Under PyTorch 2.7.0, \texttt{verify.py} stopped at a maximum bit difference of $7.62939453125\times 10^{-5}$.
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/qa/qa_codex_vals_readonly.md:4254:Under PyTorch 2.7.0, \texttt{verify.py} stopped at a maximum bit difference of $7.62939453125\times 10^{-5}$.
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/qa/qa_codex_vals_readonly.md:10555:paper_latex_and_notes/tmlr/08_limitations.tex unmatched decimal tokens [(78, '7.62939453125')]
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/qa/qa_codex_vals_readonly.md:10666:/bin/zsh -lc "rg --files experiments/archive/06_*/expt_v1/results | rg '(csv|json)"'$'"'; rg -n '93.62|71.35|92.13|0.6469|7.62939453125' experiments/archive/{03_*,06_*,09_*} --glob '*.md' --glob '*.json' --glob '*.csv' | head -25; rg --files experiments/gpu/g1*/results_3seed | rg 'regrad|report' | tail -18; rg -n 'pre-register|prereg|explor|freeze|post.hoc|written' experiments/13_*/AT*/README* experiments/27_*/PROTOCOL.md experiments/31_*/PROTOCOL.md experiments/34_*/PROTOCOL.md | head -35; nl -ba paper_latex_and_notes/icml2027/00_main.tex | tail -10" in /Users/brandomiranda/the-difficulty-confound
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/qa/qa_codex_vals_readonly.md:10794:/bin/zsh -lc "rg --files experiments/gpu/g1*/results_3seed | rg 'regrade/["'^/]*json$|regrade.*report.*json$'"'; head -4 experiments/archive/03_*/expt_v1/results/input_marginal_distances.csv; rg -n '7.62939453125|7.629394|12.25|12.2' experiments/archive/09_*/*.md experiments/archive/09_*/expt_v1/results/verification.json experiments/34_*/mac_replay/*.json" in /Users/brandomiranda/the-difficulty-confound
experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/qa/qa_codex_vals_readonly.md:11090:/bin/zsh -lc "rg -n '7.62939453125|7.62939|7.63e-05|7.6294' paper_latex_and_notes experiments/archive/09_* --glob '*.md' --glob '*.json' --glob '*.txt' --glob '*.log' | head -15; nl -ba experiments/archive/06_*/expt_v1/run.py | sed -n '228,245p'; nl -ba experiments/13_*/AT*/README.md | sed -n '20,70p'; rg -n 'family|power' experiments/31_*/results.md | tail -15" in /Users/brandomiranda/the-difficulty-confound
experiments/25_alpha_elasticity_diagnosis/expt_v1/results/metrics.csv:29991:25303,S,hmm_n032_t1,32,iid,0.05,2,3159552,1048576,64,middle,17.62939377758901,4.440892098500626e-16,17.62939377758901,20.48889526536262,2.859501487773608,2.8595014877736085,49152,0.0587624989799494
{
  "oracle_pairs": 500500,
  "eligible_answers": 180,
  "train_size": 7200,
  "test": 2880,
  "calibration": 1440,
  "probe": 1440,
  "split_overlap": 0,
  "exact_answer_matching": true,
  "ones_carry_rate": 0.5,
  "tens_carry_rate": 0.5,
  "hundreds_carry_rate": 0.0,
  "post_mixture": 0.5,
  "group_sizes": [
    4,
    8,
    16,
    64
  ],
  "prompts_per_update": {
    "4": 1024,
    "8": 512,
    "16": 256,
    "64": 64
  },
  "verifiable_exact_sum_reward": true,
  "status": "PASS",
  "source_hashes_match": true,
  "unchanged_reference_sha256": "766123242a12da2ee6973f03ade252880983720ed9c65db88932c01decef2289",
  "completed_cells": 200,
  "aggregate_rows": 10400,
  "item_rows": 11232000,
  "final_models_replayed": 800,
  "warm_models_replayed": 200,
  "max_replay_bits_difference": 0.0,
  "frozen_forecasts_reproduced": true,
  "independent_fit_max_objective_gap": 4.745266679595517e-12
}
zsh:1: no matches found: experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/regrade*.py
{
 "cells_checked": 240,
 "pred_mismatch_total": 0,
 "max_bits_diff": 0.0,
 "item_ids_equal": true,
 "torch": "2.15.0+cpu",
 "numpy": "2.5.5",
 "elapsed_s": 1209.420696258545,
 "steps": [
  10,
  20,
  30,
  50,
  75,
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-KfJZTNjv' (errno=Operation not permitted)
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-lfnAQCPG' (errno=Operation not permitted)
commit 2a2939022ed729f92ecc443ab99a006a307a3669
Author:     Brando Miranda <brandojazz@gmail.com>
AuthorDate: Fri Dec 25 14:48:57 2026 -0600
Commit:     Brando Miranda <brandojazz@gmail.com>
CommitDate: Fri Dec 25 14:48:57 2026 -0600

    Freeze Experiment 35 protocol (carry-matched MLP and transformer width x budget trajectories)

web search: 
web search: site.icml.cc Conferences 2027 CallForPapers review criteria
web search: 
web search: https://icml.cc/Conferences/2027/ReviewerInstructions
codex
The paper’s real-LLM intervals are item-bootstrap intervals conditional on three seeds. For the reported `+1.87 pp` result, the saved seed-level interval is `[-5.98, +9.72]`, so the paper needs to distinguish those uncertainty sources. Experiment 30’s array indices do partition the remaining 43 runs correctly; I have not checked the live remote queue.
exec
/bin/zsh -lc "cat /Users/brandomiranda/.agents/skills/qa-tiers/references/qa-correctness.md | head -110; nl -ba paper_latex_and_notes/icml2027/00_main.tex | sed -n '38,75p'; nl -ba experiments/35_*/results.md | sed -n '46,52p'; rg -n 'ci95_items|ci95_seeds_t|gsm8k_interaction_lr' experiments/gpu/g1*/results_3seed/regrade/g1s3_regrade_report.json | tail -8" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 83ms:
# Workflow: QA — Proportionate Review

**TLDR:** Verify every change yourself. Start model review only on explicit
opt-in under [Hard Rule 3](qa-tiers.md#hard-rule-3).
Keep unrequested light or mid QA out of replies.

- **QA or light QA means one pass** by the opposite model family. Report `1 model, 1 stage`.
- **Med or mid QA means two passes.** Step up or run a fresh ultra-critical
  pass at the top tier.
- **Super, deep or final:** follow [Rule 10](qa-tiers.md#trigger-rule-10)
  and its trigger phrases for the three-stage chain.
- **High or mega QA.** Follow [Rule 97](../../mega-qa/references/four-reviewer-gate.md#trigger-rule-97)
  for four independent reviewers on explicit request.

Resolve verified findings. Hooks and project files cannot opt in.

## Hard Rule: CLI-only, no API keys

Use verified subscriptions, preferably `codex` or `claude` / `clauded`.
For other eligible clients, verify host, model, tools, data access and billing
under Rule 48. Do not use the deprecated Gemini client.

- Never use provider keys for review or buy credits. Use existing approved
  balances only under the [verified budget](../../worker-dispatch/references/reliable-agent-dispatch.md#2-budget-for-finishing-including-review-and-publication)
  with no new charges. Preserve all model, family and attempt limits.
- Verify each fresh invocation. Follow [sign-in recovery](../../worker-dispatch/references/reliable-agent-dispatch.md#authentication-recovery)
  on authentication errors. Ask only for an actual human-only step.

## Review fallback and acceptance

Once review is authorized, classify the change before calling a model.
Apply these requirements to Hard Rule 8, Tier 2 and each Rule 10 stage.
[Worker recovery](../../worker-dispatch/references/reliable-agent-dispatch.md) preserves measured models,
reviewer requirements, master defaults and attempt counts.

| Change being reviewed | Eligible acceptance review |
|---|---|
| Ordinary behavior changes, routine scripts, or shared workflow guidance without the critical effects below | Prefer the strongest opposite-company model; one suitable smaller reasoning model from that company may substitute when it cannot run. |
| Security/authentication, permissions or spending controls, evaluation/scoring integrity, substantive scientific claims/results, uncertain correctness, or shared rules controlling review, permissions, spending or publication | A strongest-model reviewer is required. A smaller critic may inform the work but cannot approve it or fill a required stage. |
| Benchmark reference data (gold answers, labels, theorem statements, oracle outputs) | Trigger Rule 43: **both Claude and Codex at their strongest tier** must check each accepted change. A same-company fallback cannot waive this requirement. |

Every explicitly requested Rule 10 acceptance stage retains its strongest-model floor; use the critical fallback path even for an otherwise ordinary change. Trigger Rule 97 does not use this fallback to drop a provider: a missing seat stays missing and is not a pass.

Classify by consequences, not file extension: editing a security rule in Markdown is critical. If the boundary is uncertain, use the critical requirements. Mixed ordinary and critical changes inherit the critical requirements unless their review and acceptance can actually be separated. An explicit user-required reviewer/model/effort or other stricter project gate remains required; do not silently replace it. Reassess the classification when findings or fixes change the risk. A smaller review becomes advisory for newly critical scope; obtain the required acceptance review within the remaining original attempt budget, or leave acceptance pending.

**Keep plain and light QA independent.** Unless Brando names a reviewer, use the
opposite model family even during recovery. If no eligible opposite-family reviewer
can run, report the missing pass. A same-family review cannot fill it.

**Limit each required stage to three invocations.** Stop at the first eligible review.

1. **Primary.** Use the requested reviewer. Otherwise start opposite the
   builder with `gpt-6-astra` / `ultra` or `claude-fable-5-1` / `max`.
   Use the builder’s strongest model for an explicit self-review stage.
   Verify the response and its coverage.
2. **One additional attempt at that company.** Save partial edits and findings.
   Record the error and its scope. Fix a recoverable command, context or tool
   error and retry once. For ordinary changes only, an eligible smaller model
   on the same subscription may use this slot instead. Verify its exact identity,
   reasoning effort, tools and context. Use an actual review attempt for ambiguous
   quota errors. Skip this slot on confirmed account exhaustion, missing login
   or provider outage.
3. **One strongest eligible substitute.** Use a fresh context on another verified
   subscription, preferably opposite the builder. For critical work, go here
   directly after an unrecoverable failure if the required model and provider
   permit it. Third providers need verified capability and funding. An advisory
   critic counts against this budget and cannot satisfy critical acceptance.

**Stop on unmet requirements.** Without eligible acceptance, keep verification
and independent edits moving, hold publication and report the missing gate.
Resume attempts only on a relevant change such as a reset or repaired login,
or on explicit request. A defect report completes a review. Resolve it within
the requested stages. Never search for a passing verdict.

**Record evidence.** Report builder and reviewer identities, actual efforts,
acceptance or advisory roles, risk class, exact revision, fallback reasons,
failure scope, tests, coverage and pending gates. Check actual settings against
requirements. Unverified settings cannot meet a mandatory gate. A fresh review
at one company does not establish cross-company independence.

**Reconcile findings.** Give the reviewer the requirements, source, exact base
and diff, and test evidence before revealing the builder’s defense or earlier
reviews. Request counterexamples. Preserve the original revision. Mark each
finding fixed, rejected with evidence or unresolved. Verify fixes deterministically.
Allow brief clarification within the round. Never add an unrequested round or
let a later pass erase an unresolved issue.

## QA Tiers

**Use Tier 0 or 1 for routine checks.** Default to light QA when asked for QA.
Only an explicit tier request adds passes. Keep Rule 43 for benchmark references.

### Tier 0 — trivial

Use for typo fixes, comment-only edits, one-line formatting fixes, or no-op file moves. Review the diff and stop.

### Tier 1 — lightweight deterministic QA

Use for routine prose polish, paper wording edits, README/doc edits, markdown-only logs, and small config-doc updates that do not change behavior or shared policy.

Required checks:
- Self-review the diff against the user's request.
- Run `git diff --check`.
- Run the relevant deterministic check: LaTeX compile/render for `.tex`, link/path grep for docs, targeted grep for banned/risky phrases, or formatting/lint checks if available.

Do not dispatch a fallback model reviewer for Tier 1 just because another reviewer stalled. If a previous model QA stalls during routine writing polish, kill it, record that it was skipped, and finish with deterministic checks.

### Tier 2 — Default QA or light QA (one pass) and med or mid QA (two passes)

Apply the requested tier to the work in scope. Check uncertain claims against the
    38	
    39	\printAffiliationsAndNotice{}
    40	
    41	\begin{abstract}
    42	Benchmark scores are routinely interpreted as measurements of intrinsic task difficulty, yet every evaluation score confounds intrinsic task demand with the learner's training history, shared cross-task structure, and optimization budget. We investigate this confound across a pre-registered multi-track empirical program spanning over 5,500 verified training runs, retaining all failed and boundary gates with equal prominence. First, on exact three-digit addition with fixed test items and checker, changing only the training mixture reverses observed item difficulty even after exact answer matching ($25.30\,[23.14, 27.26]$ and $24.58\,[22.88, 26.19]$ percentage points, pp) and 50\%/50\% per-column carry-marginal matching ($22.35\,[20.60, 24.00]$ and $17.74\,[14.62, 21.12]$ pp), breaking Rasch Item Response Theory (IRT) invariance (cross-mixture cross-entropy gaps $0.467$ and $0.300$ nats; formal non-identifiability machine-checked in Lean~4). Crucially, dense width-by-budget trajectories reveal that this 10-point reversal is a finite-window, finite-capacity phenomenon whose peak shifts earlier with width and shrinks at large capacity, unifying earlier transformer saturation and calibration findings. Second, crossing exact computable complexity $K$ with target share $\alpha$ across small transformers (3M--85M) and real-data vision/text tasks (CIFAR-100 Vision Transformer, 20 Newsgroups) shows that intrinsic complexity is real ($M_K = 7.57$, censoring-aware elasticity ratio $E = e_\alpha / e_K \approx 1.09$), shared structure governs transfer ($0.491$ real vs $-0.002$ shuffled hierarchy; $\Delta R^2 = +0.214$ over gzip complexity), and dilution obeys a step-plus-token law $T^\star \approx S_0 L B + T_1 / \alpha$ ($90$--$93\%$ optimizer step floor at $\alpha = 1$; $29.9\%$--$42.8\%$ held-out batch-size RMSE reduction across constant and cosine schedules). Third, on pretrained language models (\texttt{Qwen2.5-0.5B}, 40M tokens), we report our real-model hard-to-easy, cross-domain, and elasticity tests transparently alongside their unresolved boundaries.
    43	\end{abstract}
    44	
    45	\section{Introduction}
    46	\label{sec:intro}
    47	
    48	When a neural network scores poorly on a benchmark, the failure is frequently attributed to intrinsic task difficulty. Yet a benchmark score is a joint function of the task's structural demand and what the model practiced during training. Calling a benchmark ``hard'' without specifying the learner, training distribution, and optimization budget conflates intrinsic complexity with exposure mismatch.
    49	
    50	Prior literature approaches pieces of this problem from separate angles. Algorithmic information theory defines task complexity via shortest description length independent of a learner \citep{kolmogorov1968three,grunwald2008algorithmic}, while prequential coding measures online label compression along a fixed learning stream \citep{rissanen1978modeling,voita2020information}. Learner-relative difficulty frameworks such as Dataset Cartography \citep{swayamdipta2020cartography} and $\mathcal{V}$-usable information \citep{ethayarajh2022understanding} condition on a model family, and neural scaling laws \citep{kaplan2020scaling,hoffmann2022chinchilla} predict average loss from scale and compute without tracking item-level training history. Psychometric Item Response Theory (IRT; \citealt{rasch1960probabilistic}) assumes item difficulty is invariant across test-takers' training backgrounds. None of these frameworks jointly tests (i) whether changing only training history reverses item difficulty and breaks IRT invariance on fixed items, (ii) where capacity and budget bound that reversal, (iii) how exact complexity $K$, shared structure, and target share $\alpha$ trade off in token cost, and (iv) how these effects manifest in pretrained large language models (LLMs).
    51	
    52	We address these four questions through a pre-registered, replay-verified empirical program. Every study freezes its protocol, splits, and numerical pass/fail gates before reading held-out outcomes, uses cluster-level resampling (seed-block or two-stage bootstrap, $20{,}000$ draws), and reports \textsc{not\_established} and \textsc{not\_supported} outcomes with the same prominence as \textsc{supported} gates. Our main contributions are:
    53	\begin{itemize}
    54	\setlength\itemsep{1pt}
    55	\item \textbf{Controlled reversals, IRT breakdown, and finite-window boundaries (Section~\ref{sec:track_a}):} On exact three-digit addition, exposure reverses accuracy, online minimum description length (MDL), and verifiable-reward gains after answer and per-column carry-marginal matching, and breaks Rasch IRT invariance ($0.467$ / $0.300$ nats cross-mixture gap; non-identifiability proved in Lean~4). Dense width-by-budget trajectories expose an essential boundary: the 10-point reversal lives in a finite training window that shifts earlier with width and attenuates at large widths, explaining both feedforward width shrinkage and transformer saturation.
    56	\item \textbf{Complexity, shared structure, and the step-plus-token dilution law (Section~\ref{sec:track_b}):} Crossing exact complexity $K$ with target share $\alpha$ shows complexity multiplies data cost ($7.57\times$ on 3M--85M hidden Markov model transformers; $E \approx 1.09$), real-data transfer tracks shared hierarchy rather than compression complexity (CIFAR-100 ViT: $0.491$ real vs $-0.002$ shuffled; $\Delta R^2 = +0.214$), and distractor dilution is governed by an optimizer step floor $T^\star \approx S_0 L B + T_1 / \alpha$ ($5/5$ prospective batch-size gates supported; $42.8\%$ cosine-schedule held-out RMSE cut alongside honest schedule-equivalence misses).
    57	\item \textbf{Pretrained LLM evaluation and honest boundaries (Section~\ref{sec:track_d}):} We report controlled fine-tuning tests on \texttt{Qwen2.5-0.5B} (hard-to-easy math transfer, cross-domain math-to-poetry transfer, and LLM complexity-vs-alignment elasticity) alongside a 65-LLM WILD IRT family test (which fails its pre-registered gate at $2/26$ Holm-significant matrices).
    58	\end{itemize}
    59	
    60	\section{Formal Framework and Pre-Registered Methodology}
    61	\label{sec:framework}
    62	
    63	We decompose observed excess loss $\varepsilon(x; \mathcal{M}, \mathcal{D}, B, T)$ on a fixed test item $x$ into three interacting axes: (1) \emph{intrinsic structural complexity} $K$ in a fixed description language (minimal deterministic finite automaton states, shortest domain-specific-language program, or hidden Markov model state count with exact Bayes floor), (2) \emph{training-evaluation alignment} $\alpha \in (0, 1]$ (target share of training tokens) modulated by non-target \emph{shared structure}, and (3) \emph{optimization budget} $(B, T)$ (batch size $B$, total tokens $T = S L B$ over $S$ updates of sequence length $L$).
    64	
    65	\begin{proposition}[Exposure--Complexity Non-Identifiability; Lean~4 Verified]
    66	\label{prop:nonident}
    67	Consider a response matrix $Y \in \{0,1\}^{I \times J}$ with item discrimination $a_j \neq 0$, intrinsic complexity $c_j$, model ability $\theta_i$, and shared group exposure $E(t_j)$ on item type $t_j$ under logit $\eta_{ij} = a_j(\theta_i - c_j) + \gamma E(t_j)$. Then the Bernoulli matrix log-likelihood depends on $(c, \gamma)$ solely through the effective difficulty $b^{\mathrm{eff}}_j = c_j - \gamma E(t_j)/a_j$. For any $\gamma' \in \mathbb{R}$, setting $c'_j = c_j - (\gamma - \gamma') E(t_j)/a_j$ yields an identical matrix likelihood.
    68	\end{proposition}
    69	
    70	Proposition~\ref{prop:nonident} and the companion Rasch M-step monotonicity lemma (difficulty strictly reverses posterior-weighted score order) are machine-checked in Lean~4 (\texttt{DifficultyInvariance.lean}, zero \texttt{sorry}, standard axioms only) and verified with exact rational arithmetic tests. Crucially, while a single training distribution cannot separate $c_j$ from $\gamma E(t_j)$, intervening on $E(t_j)$ across training histories breaks IRT invariance whenever $\gamma \neq 0$.
    71	
    72	\paragraph{Experimental hygiene.}
    73	Every study freezes its protocol, held-out splits (\texttt{train}/\texttt{validation}/\texttt{test}, zero overlap), functional forms, and numerical gates prior to reading test outcomes. Uncertainty uses $20{,}000$-draw cluster bootstrap over independent seed blocks (never treating items within a seed as independent). Independent plain-Python verifiers replay saved checkpoints or recompute all headline metrics to $10^{-9}$, pinned by SHA-256 manifests.
    74	
    75	\section{Controlled Reversals, IRT Breakdown, and Finite-Window Boundaries}
    46	## Caveats
    47	
    48	- Runs executed on CUDA (`torch 2.5.1+cu124`, RTX A4000), whereas Studies 06 and 11 originally ran on CPU/separate CUDA hosts, causing small ~0.2–0.5 pp float/batch-seed parity differences at reference steps (`22.19/17.44` vs `22.35/17.74` pp in Study 06; `15.24/15.18` vs `15.67/15.70` pp in Study 11); all qualitative and gate verdicts agree.
    49	- Scope remains exact 3-digit addition on small MLPs and 2-layer causal transformers; real-LLM behavior is tested separately in Experiment 30 (`experiments/gpu/`).
    50	- Peak steps are read on a fixed discrete checkpoint grid with pointwise 8-seed block intervals.
    51	
    52	**TLDR-end:** [the-difficulty-confound: Exp 35] All four pre-registered gates (G1–G4) SUPPORTED (`VERIFY35 PASS`, 125/125 cells to `1e-9`): on causal transformers, peak pure reversal amplitude does not shrink with width (`57.32 pp` at `d_model=384`, step `100`), only its finite training window shifts earlier (`rho = -0.975`), unifying Study 11 (`step 300`) and Study 10 (`step 1500`); carry-matched MLPs show the same strict window shift (`rho = -1.000`) with width `384` clearing 10 pp at steps `50–300`.
590:   "ci95_items": [
596:   "ci95_seeds_t": [
611:   "ci95_items": [
617:   "ci95_seeds_t": [
632:   "ci95_items": [
638:   "ci95_seeds_t": [
646:  "gsm8k_interaction_lr": {
648:   "ci95_items": [

web search: 
web search: 'Originality' in https://icml.cc/Conferences/2027/ReviewerInstructions
codex
**(A) Verdict: FAIL for sign-off — 0 Critical, 6 Major, 6 Minor.** Experiment 35’s numerical results pass; the manuscript’s claims and verification coverage need correction. Audited the working tree above `2a293902`, read-only; **1 model, 1 stage**.

Independent recomputation matched **1,353 numerical/boolean comparisons** across Experiment 35’s **8,000 raw rows**, including confidence intervals and gate outcomes. All **270 available manifest entries** across Experiments 31/32/34/35 matched; Experiment 34’s external `traj34.log` remains unavailable. Experiment 31’s four tests and Experiment 32’s 50 width-sign checks passed.

| Major | Location | Finding |
|---|---|---|
| M1 | [ICML main:42](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_main.tex:42), also line 55 | **Headline contradicts Experiment 35.** It says peak reversal shrinks at large capacity. Transformer peak means are **45.36, 52.85, 57.62, 57.55, 57.32 pp**. Separate the feedforward attenuation finding from the transformer window shift. |
| M2 | [ICML main:73](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_main.tex:73), lines 140 and 178 | **Uncertainty is misdescribed.** The Tobit interval uses **300 target-bootstrap draws**, not 20,000 seed draws; Experiment 31 uses jackknife intervals. The real-LLM **+1.87 [0.03, 3.69] pp** interval resamples items conditional on three seeds; its saved seed-level interval is **[-5.98, 9.72]**. Label these distinctions explicitly. |
| M3 | [ICML main:52](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_main.tex:52), lines 73 and 198–200 | **Universal preregistration/completeness claims are unsupported.** Exploratory reanalyses are presented under “every study” prospective language; Experiment 34’s protocol was committed with completed results. The appendix titled “Complete … Gate Ledger” contains no ledger. Preserve the prospective/exploratory distinctions and actually include the ledger. |
| M4 | [ICML main:70](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_main.tex:70) | **The mathematical implication is too strong.** Nonzero γ does not guarantee broken IRT invariance: an exposure change giving every item the same effective-difficulty shift can be absorbed into ability. The Lean non-identifiability result does not establish this unrestricted implication. |
| M5 | [ICML main:186](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_main.tex:186) | **The failed WILD gate is explained away without evidence.** “Failed due to low power” is stronger than the receipts establish: **2/26** Holm-significant matrices versus **9 required**, with one eligible family pair. Limited power is a caveat, not an established cause of failure. |
| M6 | [verify35.py:35](/Users/brandomiranda/the-difficulty-confound/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/verify35.py:35); [verify_numbers.py:35](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/verify_numbers.py:35) | **Verification coverage is overstated.** `verify35.py` checks per-width means and peak steps, but not pooled intervals or G1–G4 as promised. The paper verifier hardcodes **47.20%** despite loading its source JSON and checks substrings anywhere in the manuscript. Its **19/19 PASS** does not certify the paper’s numerical claims. |

The six minor findings:

1. **Reference-parity attribution:** [run35.py:299](/Users/brandomiranda/the-difficulty-confound/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/run35.py:299) changes minibatch seeds relative to Studies 06/11. The hardware explanation in [mega-report fragment:12](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/mega_tech_report/results/35_width_budget_carry_and_transformer.tex:12) is therefore insufficient; the promised `repro_check35.json` is absent.
2. **Monotonicity implementation:** [analyze35.py:217](/Users/brandomiranda/the-difficulty-confound/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/analyze35.py:217) checks only Spearman ≤ −0.80. A nonmonotone sequence can pass. Current observed sequences are monotone, so verdicts remain unchanged.
3. **Misleading figure threshold:** [analyze35.py:265](/Users/brandomiranda/the-difficulty-confound/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/analyze35.py:265) labels a mean-lead threshold as the gate. **11 plotted cells** exceed mean 10 pp while failing the actual two-lead gate.
4. **Erratum checker contradicts itself:** [check_seed_diff34.py:6](/Users/brandomiranda/the-difficulty-confound/experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/check_seed_diff34.py:6) promises `<0.15 pp`; line 50 accepts `≤0.50`. Actual maximum is **0.2804487 pp**.
5. **Ambiguous TMLR attribution:** [ranking section:81](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/tmlr/04_ranking_reversals.tex:81) follows Experiment 35 with “21 checkpoints” and Study 03 seed-reuse caveats belonging to Experiment 34. Experiment 35 has **13/12 checkpoints**.
6. **Unverified historical number:** [limitations:78](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/tmlr/08_limitations.tex:78) reports `7.62939453125×10⁻⁵` replay error. I could not locate its receipt in the paper or Study 09 JSON/log/document sources; the committed verification JSON records **0.0** for its original run. These may describe different runs, but provenance is missing.

Experiment 30’s arrays correctly partition **13 + 30 = 43** remaining runs without overlap. Remote queue/runtime claims were not independently verified. Full Experiment 35 pytest collection was blocked by Matplotlib’s writable-cache requirement; dataset invariants were checked separately without writes.

**(B) ICML 2027 readiness:** **Not submission-ready; my current recommendation would be weak reject.** There is substantial, credible controlled evidence, particularly the width–budget trajectories and step-plus-token law. But the paper overstates methodological uniformity, contains a false theoretical implication, and packages unfinished real-LLM studies as contributions. The recorded main-tier completion is **6/49**.

**Award-paper assessment: not currently competitive.** The project needs a sharply distinguished central insight with convincing significance beyond its controlled settings. Experiment count and Lean checking do not establish that distinction. The step-plus-token law is the strongest candidate, but its broader reach remains unresolved—central considerations under [ICML’s soundness, significance, and originality criteria](https://icml.cc/Conferences/2027/ReviewerInstructions).

**TLDR-end:** [the-difficulty-confound: read-only QA audit] Experiment 35’s numbers hold; manuscript sign-off fails on 6 Major and 6 Minor findings.
tokens used
232,111
**(A) Verdict: FAIL for sign-off — 0 Critical, 6 Major, 6 Minor.** Experiment 35’s numerical results pass; the manuscript’s claims and verification coverage need correction. Audited the working tree above `2a293902`, read-only; **1 model, 1 stage**.

Independent recomputation matched **1,353 numerical/boolean comparisons** across Experiment 35’s **8,000 raw rows**, including confidence intervals and gate outcomes. All **270 available manifest entries** across Experiments 31/32/34/35 matched; Experiment 34’s external `traj34.log` remains unavailable. Experiment 31’s four tests and Experiment 32’s 50 width-sign checks passed.

| Major | Location | Finding |
|---|---|---|
| M1 | [ICML main:42](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_main.tex:42), also line 55 | **Headline contradicts Experiment 35.** It says peak reversal shrinks at large capacity. Transformer peak means are **45.36, 52.85, 57.62, 57.55, 57.32 pp**. Separate the feedforward attenuation finding from the transformer window shift. |
| M2 | [ICML main:73](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_main.tex:73), lines 140 and 178 | **Uncertainty is misdescribed.** The Tobit interval uses **300 target-bootstrap draws**, not 20,000 seed draws; Experiment 31 uses jackknife intervals. The real-LLM **+1.87 [0.03, 3.69] pp** interval resamples items conditional on three seeds; its saved seed-level interval is **[-5.98, 9.72]**. Label these distinctions explicitly. |
| M3 | [ICML main:52](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_main.tex:52), lines 73 and 198–200 | **Universal preregistration/completeness claims are unsupported.** Exploratory reanalyses are presented under “every study” prospective language; Experiment 34’s protocol was committed with completed results. The appendix titled “Complete … Gate Ledger” contains no ledger. Preserve the prospective/exploratory distinctions and actually include the ledger. |
| M4 | [ICML main:70](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_main.tex:70) | **The mathematical implication is too strong.** Nonzero γ does not guarantee broken IRT invariance: an exposure change giving every item the same effective-difficulty shift can be absorbed into ability. The Lean non-identifiability result does not establish this unrestricted implication. |
| M5 | [ICML main:186](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_main.tex:186) | **The failed WILD gate is explained away without evidence.** “Failed due to low power” is stronger than the receipts establish: **2/26** Holm-significant matrices versus **9 required**, with one eligible family pair. Limited power is a caveat, not an established cause of failure. |
| M6 | [verify35.py:35](/Users/brandomiranda/the-difficulty-confound/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/verify35.py:35); [verify_numbers.py:35](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/verify_numbers.py:35) | **Verification coverage is overstated.** `verify35.py` checks per-width means and peak steps, but not pooled intervals or G1–G4 as promised. The paper verifier hardcodes **47.20%** despite loading its source JSON and checks substrings anywhere in the manuscript. Its **19/19 PASS** does not certify the paper’s numerical claims. |

The six minor findings:

1. **Reference-parity attribution:** [run35.py:299](/Users/brandomiranda/the-difficulty-confound/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/run35.py:299) changes minibatch seeds relative to Studies 06/11. The hardware explanation in [mega-report fragment:12](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/mega_tech_report/results/35_width_budget_carry_and_transformer.tex:12) is therefore insufficient; the promised `repro_check35.json` is absent.
2. **Monotonicity implementation:** [analyze35.py:217](/Users/brandomiranda/the-difficulty-confound/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/analyze35.py:217) checks only Spearman ≤ −0.80. A nonmonotone sequence can pass. Current observed sequences are monotone, so verdicts remain unchanged.
3. **Misleading figure threshold:** [analyze35.py:265](/Users/brandomiranda/the-difficulty-confound/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/analyze35.py:265) labels a mean-lead threshold as the gate. **11 plotted cells** exceed mean 10 pp while failing the actual two-lead gate.
4. **Erratum checker contradicts itself:** [check_seed_diff34.py:6](/Users/brandomiranda/the-difficulty-confound/experiments/34_width_vs_budget_reversal_trajectory_start_20Dec2026/check_seed_diff34.py:6) promises `<0.15 pp`; line 50 accepts `≤0.50`. Actual maximum is **0.2804487 pp**.
5. **Ambiguous TMLR attribution:** [ranking section:81](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/tmlr/04_ranking_reversals.tex:81) follows Experiment 35 with “21 checkpoints” and Study 03 seed-reuse caveats belonging to Experiment 34. Experiment 35 has **13/12 checkpoints**.
6. **Unverified historical number:** [limitations:78](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/tmlr/08_limitations.tex:78) reports `7.62939453125×10⁻⁵` replay error. I could not locate its receipt in the paper or Study 09 JSON/log/document sources; the committed verification JSON records **0.0** for its original run. These may describe different runs, but provenance is missing.

Experiment 30’s arrays correctly partition **13 + 30 = 43** remaining runs without overlap. Remote queue/runtime claims were not independently verified. Full Experiment 35 pytest collection was blocked by Matplotlib’s writable-cache requirement; dataset invariants were checked separately without writes.

**(B) ICML 2027 readiness:** **Not submission-ready; my current recommendation would be weak reject.** There is substantial, credible controlled evidence, particularly the width–budget trajectories and step-plus-token law. But the paper overstates methodological uniformity, contains a false theoretical implication, and packages unfinished real-LLM studies as contributions. The recorded main-tier completion is **6/49**.

**Award-paper assessment: not currently competitive.** The project needs a sharply distinguished central insight with convincing significance beyond its controlled settings. Experiment count and Lean checking do not establish that distinction. The step-plus-token law is the strongest candidate, but its broader reach remains unresolved—central considerations under [ICML’s soundness, significance, and originality criteria](https://icml.cc/Conferences/2027/ReviewerInstructions).

**TLDR-end:** [the-difficulty-confound: read-only QA audit] Experiment 35’s numbers hold; manuscript sign-off fails on 6 Major and 6 Minor findings.
