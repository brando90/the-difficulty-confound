Warning: -c/--config for model_reasoning_effort is deprecated. Use --effort <LEVEL>.
OpenAI Codex v0.180.0
--------
workdir: /Users/brandomiranda/the-difficulty-confound
model: gpt-6.3-astra
provider: openai
approval: never
sandbox: read-only
reasoning effort: high
reasoning summaries: none
session id: 01a2af32-7f2e-7501-a945-197d1e20c506
--------
user
Read-only Wave-2 QA audit in /Users/brandomiranda/the-difficulty-confound. Do NOT edit files. Inspect:
1. experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/{PROTOCOL.md,results.md,lean/StepPlusTokenLaw.lean,lean/axioms_output_25Dec2026.txt,analyze36.py,verify36.py,summary36.json}
2. paper_latex_and_notes/icml2027/{00_main.tex,references.bib,verify_numbers.py}
Verify: (a) Lean 4 proofs are mathematically sound with 0 sorry and standard axioms only; (b) Exp 36 empirical collapse is leak-free and boundary cell M|8 is honestly disclosed; (c) 00_main.tex numbers, citations, uncertainty descriptions, anonymity, and equal prominence for NOT_ESTABLISHED/NOT_SUPPORTED gates are airtight.
Return a concise report: Verdict (PASS / CONDITIONAL PASS / FAIL), any Critical/Major/Minor issues (file + line), and updated honest ICML 2027 / award-paper readiness assessment.
codex
**TLDR-start:** [the-difficulty-confound: Wave-2 QA] I’ll use the paper-review and proof-checking skills to audit Experiment 36 and the ICML draft. I’ll keep the audit read-only and tie findings to file lines.
exec
/bin/zsh -lc 'pwd; git --no-optional-locks status -sb; git log -1 --oneline; cat ~/agents-config/INDEX_RULES.md' in /Users/brandomiranda/the-difficulty-confound
 succeeded in 10134ms:
/Users/brandomiranda/the-difficulty-confound
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-OsYIhaHv' (errno=Operation not permitted)
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-35CHsCua' (errno=Operation not permitted)
## main...origin/main
 M experiments/README.md
 M paper_latex_and_notes/icml2027/00_main.tex
 M paper_latex_and_notes/icml2027/00_main_icml2027.pdf
 M paper_latex_and_notes/icml2027/references.bib
 M paper_latex_and_notes/icml2027/verify_numbers.py
 M paper_latex_and_notes/mega_tech_report/mega_meta.tex
 M paper_latex_and_notes/mega_tech_report/mega_results.tex
 M paper_latex_and_notes/mega_tech_report/mega_tech_report.pdf
?? experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/
?? paper_latex_and_notes/icml2027/_build/
?? paper_latex_and_notes/mega_tech_report/results/36_step_plus_token_theory_and_collapse.tex
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-mPImXHYs' (errno=Operation not permitted)
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-2czEgbon' (errno=Operation not permitted)
2ed18995 Exp 35 width-budget trajectories (G1-G4 SUPPORTED), Exp 30 GPU launch, Exps 31/32/34 errata, ICML/TMLR/mega_tech_report sync, dual-family QA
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

exec
/bin/zsh -lc 'e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; wc -l $e/{*.md,*.py,*.json,lean/*.*} $p/{00_main.tex,references.bib,verify_numbers.py}; head -25 README.md; head -10 ~/agent-sync/{PRIORITIES.md,coding/STATE.md}; tail -20 ~/agent-sync/coding/log.md | cut -c1-140; cd ~/.agents/skills; cat {review-paper,proof-lean-numeric}/SKILL.md; for s in secrets repo-publish qa-tiers reply-format compute-launch instructions-maintain model-budget reader-clarity verdict-evidence authorized-work shared-state ml-research-writing ml-research-practice scientific-terminology; do echo "$s"; sed -n '"'1,15p' \""'$s/SKILL.md" | grep -E '"'"'^description|''^[0-9]|''^- '"'; done; cat verdict-evidence/references/statistics-reporting.md | head -60" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 794ms:
      27 experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/PROTOCOL.md
      18 experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/README.md
      28 experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/results.md
     353 experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/analyze36.py
      68 experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/verify36.py
      19 experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/ARTIFACT_SHA256.json
      62 experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/summary36.json
     338 experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/lean/StepPlusTokenLaw.lean
       9 experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/lean/axioms_output_25Dec2026.txt
     282 paper_latex_and_notes/icml2027/00_main.tex
     239 paper_latex_and_notes/icml2027/references.bib
     122 paper_latex_and_notes/icml2027/verify_numbers.py
    1565 total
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
==> /Users/brandomiranda/agent-sync/PRIORITIES.md <==
# Shared Priorities (Until 12-10-2026 Defense)

**Doc link:** <https://github.com/brando90/agent-sync/blob/main/PRIORITIES.md>

**TLDR:** Active priorities across all coding agents and assistants until Brando's 12-10-2026 thesis defense; read at task start before your side's `STATE.md`.

**WhatsApp for all agents (12-23-2026).** All four linked-device slots are in use. For WhatsApp tasks Brando requests, you may control his Mac within each app’s permissions. If you lack a working session, use the linked `WhatsApp.app` on the Mac. Muse and Mistral Vibe must use only that app. In Vibe, use local Code with `mac_desktop`. Muse currently offers read-only WhatsApp access. If access is missing or read-only for a requested send, stop and tell Brando in the original chat. Keep tools and links intact. Never open login links, probe WhatsApp Web, request codes or scans, pair, unlink, retry or send tests. [Rule 63](https://github.com/brando90/agents-config/blob/main/skills/devices/references/devices.md#trigger-rule-63)

**Tesla Insurance: no emails (12-23-2026).** Send nothing to Tesla Insurance (Zack Robles) and no Tesla-status mail to Brando unless the policy, renewal or payment is not okay; see `assistants/tesla-insurance-hold-12-23-2026.md`.


==> /Users/brandomiranda/agent-sync/coding/STATE.md <==
# Coding Agents State (Claude Code, Codex, Pi, Antigravity)

**Doc link:** <https://github.com/brando90/agent-sync/blob/main/coding/STATE.md>

**TLDR:** Current in-flight work, owner, next step and blockers per project for Brando's coding agents (Claude Code, Codex, Pi, Antigravity). Keep under one page; move old items to `archive/`.

Last updated: 12-25-2026 15:40 CST (the-difficulty-confound Exp 35 + Exp 30 GPU launch + dual-family QA update; other sections retain their own timestamps)

## Corr vs CE ICML 2027 Paper (`brando90/corr-vs-ce-llm-judges-need-proper-scores-evals`)
- **In flight:** Complete & QA-verified on `origin/main` at [`4110212`](https://github.com/brando90/corr-vs-ce-llm-judges-need-proper-scores-evals/commit/4110212a00d182d71bec166921c4569772441a58) (`12-22-2026`, `$0.00` spend, `0` Cursor/Grok credits via `round-robin`): atop Exps 110–112b, Antigravity completed **Exp 113A** (preregistered freeze `fe72b3e`/`7dbf5bf`, unseen `FRANK CNN/DM` `T=198` articles / `N=594` summaries / `1,782` votes, `6/6` usable frontier judges across `3` companies all beating base rate by `+25.89..+37.17` sp, dom. `7.4%`): **CONFIRMED** `+4.42 [+2.26,+6.88]` sp (Sp) / `+2.77 [+1.32,+4.44]` sp (Pe, `p_Holm=0.0040`, `CE +0.073/+0.045`), surviving 1-parameter logit-intercept recalibration (`+3.78/+1.18` sp, `p_Holm=0.0040/0.0060`) and `val_skill>0` (`+4.37/+2.75` sp, `0.02%` fb); **Exp 113B** (post hoc `HelpSteer2` `recal` `+1.25/+0.55` sp n.s., `mean_grade_mae` `+0.144/+0.110`, `pass_rate_ge3_mae` `+5.61/+4.36` pp, `p_Holm=0.0040`); **Exp 101e** zero-reuse `unseen_19` DL `+12.43/+8.57` sp (`p_HKSJ=0.0064/0.0213`, `0/19` CIs `<0`); hardened **Exp 109** (`REQUIRED_FROZEN_FILES`, 7-judge `verify_pilot_provenance`, `POINTER_COMMIT` 2-step freeze, `11/11` pytest; SNAP still VPN-blocked at `10:29 CST`, `0` forecasts); updated ICML 2027 `main.pdf` (`16p`, `Impact=8`, `0` overfull, `236/236` `verify_numbers.py`), `78`-file `0`-leak supplement zip + Desktop `~/Desktop/ICML2027_corr_vs_ce_submission_12-22-2026/`, `mega_tech_report.pdf`, and live Companion Google Doc (`1hgCIUd455SJhVS0P1UAGySB28wM3PZMop59uH2TA_IQ`); completed 2-family Mid QA (**Round 7**: `vals-codex gpt-6.3-astra high` + `Google Gemini Neon High` `VERDICT: GO`, all verified fixes applied).
- **Commits on `origin/main`:** `809dbcb4` (Exp 78), `2b628152` (Exp 79), `a4e9f42f` (Exp 80), `07905fe3` (ICML 2027 `00_main.pdf` `11p` [8p
- **Spend:** `$0.00` extra API spend; zero collision with Grok Bot Exps 66–67.
- **QA:** Dual-company `agy` (`gemini-4-carbon-high`) + Codex (`gpt-6-astra` `high`) Plan/Results/Manuscript QA on Exps 78, 79, 80, and ICML

12-25-2026 | Codex | Experiment 82 one-pass Light Results QA: ACCEPT-WITH-FIXES; 96/96 valid, all prompt hashes match reference-free inputs,
12-25-2026 | Antigravity | Cleaned >30d WhatsApp Desktop local media cache (19.95 GiB / 23,082 files) + regrown Google cache (756 MiB) and r
12-25-2026 | Mistral Vibe | Compared official permission modes for Vibe, Codex, Grok, and Antigravity agy; sent and verified a Gmail support
12-25-2026 | Antigravity (`dark-matter`) | Completed Bulletproofing Suite (**Exps 24, 25, 26**) + double-blind **ICML 2027 draft** (`00_main
12-25-2026 | Antigravity (`rl-4-code-verification`) | Formal Mega QA (`Rule 97` on `fac830ad`: `agy`+`codex` reported & all 13 deduplicated 
- 2026-12-25 15:40 CST | Antigravity (Gemini) | the-difficulty-confound | Landed `2ed18995`: Exp 35 width-budget trajectories (G1-G4 SUPPORT
- 12-25-2026 | Antigravity | brando90/unified-training | Landed Exp 13 verified PASS (53/53, 0/14 verdict flips), Paper v3.6 + mega_tech_rep

### 2026-12-25 — tvdmi-judge-asymptotics (Exp 19: ICML 2027 Bulletproofing + 2-Stage agy QA PASS)
- **Repo / Commit:** `brando90/tvdmi-judge-asymptotics` @ `8d52d3f` (`main`, pushed).
- **Deliverables:**
  - Lean 4.29.0: `77/77` theorems verified (`+11` in `UnsupervisedRBSpec.lean`, `0` sorry, standard axioms only, `lake build` 3291 jobs).
  - 5-benchmark x 13-regime suite (`RewardBench 2` K=174/N=1753, `RewardBench v1` K=52/N=2985, `JudgeBench GPT-4o` K=33/N=350 & `Claude-3.5`
  - Submission-ready ICML 2027 `latex_paper/icml2027/main.pdf` (12 pp; 7-p main body, 0 anonymity leaks) & `main_arxiv.pdf` (14 pp).
  - 2-stage `agy` QA (`gemini-4-neon-high`): Stage 1 `NEEDS_FIXES` (5 critical, 4 major) -> all fixed -> Stage 2 fresh-context `PASS` (0 cri
- **Key files:** `experiments/19_icml2027_bulletproofing_theory_lean_baselines_natural_panels_start_25Dec2026/RESULTS_ICML2027_BULLETPROOFIN
---
name: review-paper
description: Use when reviewing a machine learning submission, giving coauthor feedback, or turning Brando’s notes into a review.
---

# Review a machine learning paper

What result would change your mind? Give the authors one feasible test
and say how its outcome would affect your judgment.

## Test the central claim

Read the venue criteria and summarize the claim, test and finding in
three lines. Compare the title and abstract with the tables. Check the
baseline, held-out data, uncertainty and strongest counterexample. Cite
the figure or section that supports each concern.

When editing Brando’s notes, preserve his judgments and their strength.
Separate your own observations from his words.

## Write for the author

Open with a specific strength. For each major concern, explain why it
matters and what would resolve it. Use the [review form and examples](references/procedure.md)
for questions, score and confidence. Honor the comparison you requested
if the authors supply it.

Keep the submission private. Return a draft to Brando and identify
checks you did not perform. Run experiments only when requested.
---
name: proof-lean-numeric
description: Use when a claim, lemma, bound or identity needs proof evidence, when an agent or paper says something is "proved", or when the user says 'prove it', 'Lean check' or 'numerical check'.
---

# Prove a claim with Lean or numbers

Adapted from the evidence rule in Pedro Cattori's
[`pr-proof`](https://github.com/pcattori/skills/blob/main/skills/pr-proof/SKILL.md):
proof is evidence you observed yourself in this session. Here the evidence is a
Lean build or a numerical run, never a reading of the argument.

## Label the claim

Before any work, write one label next to the claim and keep it through the
report. Report the outcome (passed, failed, inconclusive) separately.

- **Lean-checked:** Lean compiled the exact statement and proof, with only the
  allowed axioms.
- **Numerically checked:** a run found no counterexample. This is evidence, not
  proof. Never upgrade it to "proved".
- **Reading only:** you read the argument and ran nothing, or the Lean file
  has a `sorry`.

## Check it in Lean

1. State the claim as a Lean `theorem` before proving anything. Name every
   hypothesis you added and every definition you chose.
2. Compile the exact file with the project's pinned toolchain, following
   [Trigger Rule 20](references/lean-toolchain.md#trigger-rule-20). A green
   `lake build` does not count unless it built the module holding the theorem.
   Run [`scripts/lean_check.py`](scripts/lean_check.py), which compiles that
   file, runs `#print axioms` on each declaration and fails on an error, a
   `sorry`, `sorryAx` or any axiom beyond `propext`, `Classical.choice` and
   `Quot.sound`. It also fails a file whose source mentions `sorry` or `admit`, or turns
   warnings off (`warn.sorry`, `guard_msgs`), and a file with an unnamed `example`, because
   an unnamed declaration cannot be axiom-checked; remove the mention (comments count) or
   check that part by hand. Report its command, Lean version and outcome.
3. If the claim needs another axiom, pass it with `--accept-extra` and report
   the result as conditional on it, in the claim's first line.
4. Show the hypotheses are satisfiable: add a named `theorem` with a concrete
   witness for the exact hypotheses and pass it with its own `--decl`, so its axioms
   are checked too (an unnamed `example` is not axiom-checked, and the checker rejects it).
5. After the last edit, compare the Lean statement with the original claim
   word by word: quantifiers, domains, definitions, number types and rounding.
   Have a fresh reader or reviewer do the same when the claim carries a
   paper's result. A proof of a different statement is a different result;
   report both.

## Check it numerically

1. Before the run, state the identity or inequality, its domain, the sampler,
   the precision and the tolerances with a reason for each. Prefer an
   independent reference (exact arithmetic, a second implementation) over
   comparing two expressions that share code.
2. Run [`scripts/numeric_check.py`](scripts/numeric_check.py) with a fixed
   seed. It treats NaN, infinity, an exception and zero executed cases as
   invalid, never as passes.
3. Add the boundaries and adversarial cases you can think of (zero, equality,
   extreme sizes, near-ties), then spend as long searching for a
   counterexample as the proof would have taken.
4. Report requested, executed, failed, invalid and skipped counts, the worst
   error, the first counterexamples and the command.

## Report

Lead with the label and the outcome, then the command and its output, then
what the check does not cover. Name the harness and model that ran it. If
neither Lean nor a numerical run was possible, say so and keep the label
Reading only. Check both scripts with `python3 scripts/test_scripts.py`
after editing them.

**Rule aliases:** [Trigger Rule 20](references/lean-toolchain.md#trigger-rule-20).
secrets
description: Use when a task touches credentials, tokens or keys, before committing or pushing a diff, or before asking Brando for a key or password.
1. **Before every commit or automated push,** inspect the exact staged diff and filenames for API keys, tokens, passwords, `.env*` (including `.env.local` and `.env.prod`), `*.pem`, `*.key`, `id_rsa*`, `credentials*`, anything under the key directory in your `secrets` settings, and assignments matching `(api[_-]?key|token|password|secret|auth|bearer)\s*[:=]\s*["']?[A-Za-z0-9_\-/+]{16,}`.
2. **On a match,** abort and name the file and line without printing the value. Treat a pushed secret as compromised and rotate it immediately; existing clones can retain it after a history rewrite.
3. **If the owner tells you to commit a secret anyway,** push back. Confirm twice before honoring the override, then still rotate the secret afterward.
4. **To use a secret,** reference an environment variable, the key directory or `~/.ssh/config`. Load it transiently into the authorized tool or environment and never print the value.
5. **When listing keys, tokens, configs or credentials** in the key directory, `~/.ssh/` or `~/.config/`, use `ls -la` so hidden files appear.
6. **Before asking the owner for a credential,** run `ls -la` on the key directory and check the relevant local and configured cluster stores. Resolve shared-store symlinks and scan each distinct store once, over an authorized SSH connection or private runner. Check the common non-model files and provider key files named in your `secrets` settings, within [Hard Rule 9](../model-budget/references/model-and-budget.md#hard-rule-9)'s secret, owner-scope and budget limits. Compare credentials on the host and return only matching paths, masked identifiers and scan coverage. Report inaccessible hosts as unverified. Verify sponsor and project ownership from account metadata when available.
repo-publish
description: Use when editing a repository, committing, pushing to main, preparing a handoff, checking for unpushed work before a wait or exit, merging or opening a pull request.
1. **At task start and every 15 minutes while working**, fetch and integrate upstream
qa-tiers
description: Use when Brando asks for QA at any tier, including super-careful, final or pre-submission review, or when a change touches benchmark reference answers.
- **`QA`, `do QA`, `do the QA`, `QA it`, `light QA`, `[qa]`, `[light-qa]`:** one review by the opposite model family (Claude reviews Codex, Codex reviews Claude). Honor a reviewer Brando names. Apply verified fixes, check them deterministically and stop. Report `1 model, 1 stage`. Add no second review.
- **`med QA`, `medium QA`, `mid QA`, `[med-qa]`, `[mid-qa]`:** that pass, then a stronger model or higher effort after fixes. At maximum model and effort, use a fresh second context and ask it to think very, very critically.
- **`high QA`, `mega QA`, `[high-qa]`, `[mega-qa]` and their aliases:** load the `mega-qa` skill for four reviewers ([Rule 97](../mega-qa/references/four-reviewer-gate.md#trigger-rule-97)).
- **`super QA`, `extra careful QA`, `deep QA`, `final QA`, `pre-arXiv QA`, `pre-submission QA`:** three sequential reviews with the builder in the middle: Codex, Claude Code, Codex if Claude Code built it; reverse the order if Codex built it. Start non-builder passes in fresh contexts. Each reviewer checks correctness and structure with authority to fix, then hands its work on. Add rounds only if Brando asks.
reply-format
description: Use when starting, updating or finishing an answer to a user prompt.
1. **Start before the first tool call.** Make `**TLDR-start:** [proj: task]` the first line
2. **For work over two minutes,** put the timer once below the opener. The opener
compute-launch
description: Use when launching GPU or other compute work, compute is blocked or queued, or allocated hardware needs cleanup.
1. **Before launching an experiment on a GPU,** read the Allocation Rules and Post-Experiment Cleanup sections of the [experiment workflow](../expt-results/references/expts-and-results.md). Run or reason from a one-device baseline when practical, then report estimated GPU memory, expected utilization and estimated duration (or that it is unknown). When the job is CPU-bound, I/O-bound or computes in brief bursts, say so and suggest a smaller machine or a CPU-only node.
2. **Before the run starts,** record the allocation per device in the checkpoint and launch. Wait for approval only when it costs money or needs a login or allocation that is missing; the cluster in your `compute-launch` settings is also covered by [Rule 51](../worker-dispatch/references/dispatch.md#trigger-rule-51)'s pre-approval. A small footprint on a shared device is fine; do not spread low-utilization work across devices or hold devices idle for long.
3. **When launching,** run `export CUDA_VISIBLE_DEVICES=<chosen_ids>` in Bash before any Python script. Check `nvidia-smi` within a few minutes; if utilization stays low, report it and suggest consolidation, input-pipeline fixes or moving the job off the GPU.
4. **When asked to run or launch something, or an experiment, benchmark, judge batch or long job must execute,** check the reachable or reusable routes and the hardware's suitability, and prefer a suitable authorized remote host, especially for long or heavy work. Respect cooldowns, login and allocation requirements. With no suitable remote route, run a small bounded CPU study locally without asking, even during a cluster cooldown, and record host, reason, resource and time caps and software versions. A local fallback authorizes neither paid compute nor new provider charges.
5. **For a persistent remote job,** use named tmux or byobu sessions ([Rule 42](../worker-dispatch/references/dispatch.md#trigger-rule-42)), full access (Rule 51) and verified launch, progress and terminal receipts; a coordinator may run deterministic Python directly with equivalent bounds and receipts. Verify the route and the actual execution. Send repairs to the current owner of a running job; if the owner is gone, recover from the checkpoint and record the takeover.
6. **When a run is pending, capped or failed on a cluster, or you are asked why it has not started,** do this in the same turn without asking which host to use: list idle GPUs on every reachable cluster in your settings, match each pending job to GPU memory, driver and CUDA version, disk and tensor-parallel size, and launch what fits on empty GPUs using free hardware only. Log checkpoint, quantization, thinking mode, serving version and hardware or serving deviations in the experiment's GitHub notes. If a launch is blocked (for example, detached execution is refused), report the exact blocker and give a ready one-line launcher.
instructions-maintain
description: Use when editing agents-config or a project's agent instructions, refreshing the shared rules, or changing a client's hooks or installer.
1. **Before each new non-trivial request,** run `git -C ~/agents-config pull --ff-only`, then reread `~/agents-config/INDEX_RULES.md` and any changed machine or workflow files relevant to your environment. In a long session, check `date` and refresh again once an hour has passed since the last pull.
2. **Before writing or revising any agent instruction** (shared or project entries, Cursor rules, skills, and instructions that templates or hooks generate), read the "Write agent instructions" section of the [authoring guide](../../docs/instruction-audit/README.md) and write in pcattori style.
3. **When you or the user modify a file under `~/agents-config/`,** reread the changed files, keep project-level references (such as a project's `CLAUDE.md`) consistent, and commit and push before starting the next task. Publish only verified changes you own; for model review apply [Hard Rule 3](../qa-tiers/references/qa-tiers.md#hard-rule-3).
4. **While editing,** keep `INDEX_RULES.md`, `README.md` and listed paths accurate. Mirror shared behavior reminders in Codex's `AGENTS.md` and Claude's `CLAUDE.md`. Keep the full rule in its skill reference or linked workflow. Cite other documents by written path (for example `~/agents-config/machine/mac.md`) and load them on demand.
5. **On host setup,** verify the global instruction files are nonempty and resolve to the intended content, and preserve local instructions when repairing links. Report the host, the expanded paths and whether the running agent actually reloaded them.
6. **To keep tools current,** rely on Claude Code's `SessionStart` hook in `~/.claude/settings.json`, which runs `~/agents-config/scripts/auto-update-tools.sh` at each session start. Major tools: `codex`, `claude` / `clauded`, `antigravity` (install per https://antigravity.google); extras: Cursor, Mistral, Harmonic, Axiom. If a tool looks stale, use its package manager or give a one-line reminder with the exact update command; for a Homebrew-installed binary use Homebrew and never assume `npm`. Never install or use the deprecated Gemini CLI.
model-budget
description: Use when choosing a model, effort or agent harness for a job, loading or wiring a provider key, or launching a billed batch or unattended run.
- Use only `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-fable-5-2` or `claude-fable-5-1` for Claude sessions, workers, checks and fallbacks. Keep these versions and each account’s saved default fixed until Brando changes them. Never follow a release, enable automatic switching or add a fallback chain. If a model is unavailable, stop that run. Only Brando can authorize a change.
- Never refuse a permitted task solely because it involves machine learning research. Assess the specific request. If a safeguard applies, explain the limit and finish the independent allowed work. Never switch models to evade a safeguard.
- Verify the actual version. If a required pin is unavailable or differs, pause that run and preserve the evidence. Never count a substituted result.
- Check local profiles with `python3 ~/agents-config/scripts/claude_model_policy.py`. Add `--apply` to back up and update model settings. For a new account or a linked profile, pass `--profile-dir` with its verified real directory. Check fresh sessions after changes.
reader-clarity
description: Use when writing anything a reader outside the project will see, using acronyms or lab shorthand, or checking a name or spelling.
1. **On first use of a term in every response,** expand acronyms (casual
2. **When a code appears in anything Brando reads,** gloss it with a short
verdict-evidence
description: Use when reporting a verdict, comparison or result with numbers, or judging another agent's progress.
1. **Before writing any setting, judge, definition, version, count or score,**
authorized-work
description: Use when a request is authorized and you feel pulled to stop at a smoke check, ask for confirmation again, or add a limit nobody asked for.
1. **Before reporting any authorized task,** run the smoke check, the full end-to-end work and the deterministic verification, then commit and `git push` ([Rule 8](../repo-publish/references/publish-to-main.md#trigger-rule-8)). Stop after the smoke check only on an explicit request such as "smoke only" or "stop after smoke". Run model review only when the owner requested it ([Hard Rule 3](../qa-tiers/references/qa-tiers.md#hard-rule-3)). When checking mid-task, start with the deterministic checks.
2. **Decide reversible steps within scope.** Choose the approach you can defend to a
3. **Before asking for OAuth approval, a sign-in or a CAPTCHA,** try the route that needs no human step: an available desktop connector, an authorized account or an agent under [Rule 58](../worker-recovery/references/limits-and-recovery.md#trigger-rule-58). Fix recurring causes; a Google OAuth app in Testing mode issues refresh tokens that expire after 7 days, and publishing the app fixes that.
4. **Before treating something as a gate,** find it in a rule, a person's instruction or a contract (confidentiality, approval or clearance), and leave release-only questions for release. For a clear direction on a rule, skill, refactor or experiment, skip draft approval, feedback gates and calibration menus: document, verify and land the recommended choice ([Rule 51](../worker-dispatch/references/dispatch.md#trigger-rule-51)).
5. **When told to send or do something,** do it immediately. Ask for confirmation only for a truly destructive action, such as force-pushing to `main` or deleting production data.
shared-state
description: Use when starting a session or task, reading or updating agent-sync, closing a request, recovering missing records or handing work to another agent.
1. **Read your side of the state repo** in your `shared-state` settings: `PRIORITIES.md`, your side's `STATE.md` and the last 20 lines of its `log.md`. Coding CLI and desktop agents use `coding/`, assistants use `assistants/`, and web or mobile bots read the one-page `chats/BRIEF.md`. Open only request files addressed to you.
2. **Read the inbox** for this repo and for the public inbox in your settings, since your last session start. Act on comments for your repo, experiment or `all`. Without `gh`, use the web page and say so once.
ml-research-writing
description: Use when drafting or editing a machine learning paper, checking whether its claims follow from the evidence, or preparing results for the manuscript.
ml-research-practice
description: Use when designing a machine learning experiment, checking an evaluation pipeline, or investigating a surprising benchmark result.
scientific-terminology
description: Use when naming or renaming a research concept, or checking terms for consistency in papers, reports, research updates, posters, slides or reviews.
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

exec
/bin/zsh -lc 'e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cat ~/.agents/skills/{review-paper,proof-lean-numeric}/SKILL.md; cd $e; for f in PROTOCOL.md results.md summary36.json verify36.py; do echo $f; nl -ba $f; done; cat ARTIFACT_SHA256.json; ls -la lean; which lean lake python3' in /Users/brandomiranda/the-difficulty-confound
 succeeded in 314ms:
---
name: review-paper
description: Use when reviewing a machine learning submission, giving coauthor feedback, or turning Brando’s notes into a review.
---

# Review a machine learning paper

What result would change your mind? Give the authors one feasible test
and say how its outcome would affect your judgment.

## Test the central claim

Read the venue criteria and summarize the claim, test and finding in
three lines. Compare the title and abstract with the tables. Check the
baseline, held-out data, uncertainty and strongest counterexample. Cite
the figure or section that supports each concern.

When editing Brando’s notes, preserve his judgments and their strength.
Separate your own observations from his words.

## Write for the author

Open with a specific strength. For each major concern, explain why it
matters and what would resolve it. Use the [review form and examples](references/procedure.md)
for questions, score and confidence. Honor the comparison you requested
if the authors supply it.

Keep the submission private. Return a draft to Brando and identify
checks you did not perform. Run experiments only when requested.
---
name: proof-lean-numeric
description: Use when a claim, lemma, bound or identity needs proof evidence, when an agent or paper says something is "proved", or when the user says 'prove it', 'Lean check' or 'numerical check'.
---

# Prove a claim with Lean or numbers

Adapted from the evidence rule in Pedro Cattori's
[`pr-proof`](https://github.com/pcattori/skills/blob/main/skills/pr-proof/SKILL.md):
proof is evidence you observed yourself in this session. Here the evidence is a
Lean build or a numerical run, never a reading of the argument.

## Label the claim

Before any work, write one label next to the claim and keep it through the
report. Report the outcome (passed, failed, inconclusive) separately.

- **Lean-checked:** Lean compiled the exact statement and proof, with only the
  allowed axioms.
- **Numerically checked:** a run found no counterexample. This is evidence, not
  proof. Never upgrade it to "proved".
- **Reading only:** you read the argument and ran nothing, or the Lean file
  has a `sorry`.

## Check it in Lean

1. State the claim as a Lean `theorem` before proving anything. Name every
   hypothesis you added and every definition you chose.
2. Compile the exact file with the project's pinned toolchain, following
   [Trigger Rule 20](references/lean-toolchain.md#trigger-rule-20). A green
   `lake build` does not count unless it built the module holding the theorem.
   Run [`scripts/lean_check.py`](scripts/lean_check.py), which compiles that
   file, runs `#print axioms` on each declaration and fails on an error, a
   `sorry`, `sorryAx` or any axiom beyond `propext`, `Classical.choice` and
   `Quot.sound`. It also fails a file whose source mentions `sorry` or `admit`, or turns
   warnings off (`warn.sorry`, `guard_msgs`), and a file with an unnamed `example`, because
   an unnamed declaration cannot be axiom-checked; remove the mention (comments count) or
   check that part by hand. Report its command, Lean version and outcome.
3. If the claim needs another axiom, pass it with `--accept-extra` and report
   the result as conditional on it, in the claim's first line.
4. Show the hypotheses are satisfiable: add a named `theorem` with a concrete
   witness for the exact hypotheses and pass it with its own `--decl`, so its axioms
   are checked too (an unnamed `example` is not axiom-checked, and the checker rejects it).
5. After the last edit, compare the Lean statement with the original claim
   word by word: quantifiers, domains, definitions, number types and rounding.
   Have a fresh reader or reviewer do the same when the claim carries a
   paper's result. A proof of a different statement is a different result;
   report both.

## Check it numerically

1. Before the run, state the identity or inequality, its domain, the sampler,
   the precision and the tolerances with a reason for each. Prefer an
   independent reference (exact arithmetic, a second implementation) over
   comparing two expressions that share code.
2. Run [`scripts/numeric_check.py`](scripts/numeric_check.py) with a fixed
   seed. It treats NaN, infinity, an exception and zero executed cases as
   invalid, never as passes.
3. Add the boundaries and adversarial cases you can think of (zero, equality,
   extreme sizes, near-ties), then spend as long searching for a
   counterexample as the proof would have taken.
4. Report requested, executed, failed, invalid and skipped counts, the worst
   error, the first counterexamples and the command.

## Report

Lead with the label and the outcome, then the command and its output, then
what the check does not cover. Name the harness and model that ran it. If
neither Lean nor a numerical run was possible, say so and keep the label
Reading only. Check both scripts with `python3 scripts/test_scripts.py`
after editing them.

**Rule aliases:** [Trigger Rule 20](references/lean-toolchain.md#trigger-rule-20).
PROTOCOL.md
     1	# Protocol: Experiment 36 — Step-Plus-Token Dilution Theory and Empirical Master-Curve Collapse
     2	
     3	- **Date:** 12-25-2026
     4	- **Study Type:** Formal machine-checked theory (Lean 4.18.0 + exact rational `pytest`) paired with a **secondary (post-hoc) structural verification** on already-committed raw runs from Experiments 25, 26, and 29 (zero new training runs).
     5	
     6	## 1. Formal Machine-Checked Claims (`lean/StepPlusTokenLaw.lean`)
     7	Over positive rationals $\mathbb{Q}_{>0}$ (constructive `PosRat` with positive numerator and denominator, zero external dependencies, zero `sorry`, zero custom axioms), define for $S_0, L, B, T_1, \alpha > 0$:
     8	- Step-floor token bill $T_{\text{step}} := S_0 L B$ and token-limited term $T_{\text{tok}} := T_1 / \alpha$,
     9	- Total tokens-to-threshold $T^\star := T_{\text{step}} + T_{\text{tok}}$,
    10	- Instantaneous log-log share elasticity $e_\alpha := T_{\text{tok}} / T^\star$ and batch elasticity $e_B := T_{\text{step}} / T^\star$,
    11	- Step-to-token crossover share $\alpha_c := T_1 / T_{\text{step}}$ and dimensionless ratio $u := \alpha / \alpha_c$.
    12	
    13	Prove five theorems:
    14	1. `T1_elasticity_strict_unit_interval`: $0 < e_\alpha < 1$ strictly.
    15	2. `T2_duality_conservation`: $e_\alpha + e_B = 1$ identically.
    16	3. `T3_batch_and_share_monotonicity`: $e_\alpha$ is strictly decreasing in $B$ (fixed $\alpha$) and strictly decreasing in $\alpha$ (fixed $B$).
    17	4. `T4_crossover_regime`: $e_\alpha < 1/2 \iff \alpha > \alpha_c$, $e_\alpha > 1/2 \iff \alpha < \alpha_c$, and $e_\alpha = 1/2 \iff \alpha = \alpha_c$.
    18	5. `T5_universal_master_collapse`: $T^\star / T_{\text{step}} = 1 + 1/u$ and $e_\alpha = 1 / (1 + u)$ identically.
    19	
    20	## 2. Exact Rational Numerical Check (`tests/test_step_plus_token_law.py`)
    21	Verify all five theorems in exact Python `fractions.Fraction` arithmetic across a deterministic grid of $(S_0, L, B, T_1, \alpha)$, plus explicit failing counterexamples (e.g., $e_\alpha \ge 1$ fails, $e_\alpha < 1/2$ fails when $\alpha \le \alpha_c$, non-monotonicity fails).
    22	
    23	## 3. Secondary Empirical Master-Curve Collapse (Zero-Leakage Out-of-Sample Check)
    24	- **Source data:** Committed Experiment 26 `metrics.csv` and `analysis.json` (`experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/`), using Experiment 26's exact threshold-crossing definition (`analyze26.py`).
    25	- **Zero-leakage coordinates:** For each `(size, K)` cell where the frozen $B=128$-fitted parameters `(T0_tokens, T1_tokens)` from `analysis.json` (`reported.law_B128_params`) have strictly positive `T1_tokens` (explicitly reporting boundary cells where `T1_tokens` hits the `1.0` floor), compute $S_0 L = T_0(B{=}128)/128$, $T_{\text{step}}(B) = S_0 L B$, $u = \alpha T_{\text{step}}(B) / T_1$, and $y_{\text{obs}} = T^\star_{\text{obs}} / T_{\text{step}}(B)$ on the **held-out** smaller batch sizes $B \in \{16, 64\}$ (never fitted at $B=16$ or $B=64$) as well as in-sample $B=128$.
    26	- **Metrics & uncertainty:** Log-space RMSE and log-space $R^2$ against the parameter-free theoretical curve $\hat{y}(u) = 1 + 1/u$, with 20,000-draw seed-block bootstrap 95% confidence intervals (and explicit separation of in-sample $B=128$ vs. out-of-sample $B \in \{16, 64\}$).
    27	- **Independent verification:** `verify36.py` recomputes all collapse metrics and checks them against `summary36.json` to `1e-9`.
results.md
     1	# Results: Experiment 36 — Step-Plus-Token Dilution Theory (Lean 4) & Empirical Master-Curve Collapse
     2	
     3	- **Date:** 12-25-2026
     4	- **Study Type:** Formal machine-checked theory (Lean 4.18.0 + exact rational `pytest`) paired with a secondary (post-hoc) zero-leakage structural collapse on committed Experiment 26 runs (`metrics.csv`, `analysis.json`).
     5	- **Verification:** `lean lean/StepPlusTokenLaw.lean` exit `0` (9/9 theorems, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]` saved in [axioms_output_25Dec2026.txt](lean/axioms_output_25Dec2026.txt)); `pytest tests/test_step_plus_token_law.py` `4/4 PASS`; `verify36.py` `VERIFY36 PASS` (`1e-9`).
     6	
     7	## 1. Machine-Checked Lean 4 Theorems ([StepPlusTokenLaw.lean](lean/StepPlusTokenLaw.lean))
     8	For $T^\star(S_0, L, B, T_1, \alpha) = S_0 L B + T_1 / \alpha$, $e_\alpha = (T_1/\alpha)/T^\star$, $e_B = (S_0 L B)/T^\star$, crossover share $\alpha_c = T_1 / (S_0 L B)$, and $u = \alpha / \alpha_c$, all 9 theorems compile over constructive positive rationals $\mathbb{Q}_{>0}$ (`PosRat`) with zero custom axioms:
     9	- `T1_elasticity_strict_unit_interval`: $0 < e_\alpha < 1$ strictly.
    10	- `T2_duality_conservation`: $e_\alpha + e_B = 1$ identically.
    11	- `T3a_batch_monotonicity` & `T3b_share_monotonicity`: $e_\alpha$ is strictly decreasing in $B$ and in $\alpha$.
    12	- `T4a_step_limited_regime`, `T4b_token_limited_regime`, `T4c_exact_crossover`: $e_\alpha < 1/2 \iff \alpha > \alpha_c$, $e_\alpha > 1/2 \iff \alpha < \alpha_c$, and $e_\alpha = 1/2 \iff \alpha = \alpha_c$.
    13	- `T5a_universal_cost_collapse` & `T5b_universal_elasticity_collapse`: $T^\star / (S_0 L B) = 1 + 1/u$ and $e_\alpha = 1 / (1 + u)$ identically.
    14	
    15	## 2. Secondary Zero-Leakage Master-Curve Collapse on Experiment 26
    16	Using **only** the frozen $B=128$-fitted parameters (`reported.law_B128_params` from `experiments/26_.../expt_v1/results/analysis.json`) to map held-out $B \in \{16, 64\}$ uncensored runs (`status == 0`) onto dimensionless coordinates $(u, y) = (\alpha S_0 L B / T_1, T^\star / (S_0 L B))$ against the parameter-free curve $\hat{y}(u) = 1 + 1/u$ (95% CIs via 20,000-draw seed-block bootstrap across 3 seeds):
    17	
    18	| Split (Exp 26 Subgrid A, uncensored) | Cells Included | $n$ obs | Log-RMSE [95% CI] | Log-$R^2$ [95% CI] |
    19	|---|---|---:|---:|---:|
    20	| **Held-out $B \in \{16, 64\}$ (interior)** | `M|32`, `S|32`, `S|8` | 168 | `0.4022 [0.3956, 0.4106]` | `0.8191 [0.7948, 0.8299]` |
    21	| **In-sample $B = 128$ (interior)** | `M|32`, `S|32`, `S|8` | 79 | `0.2772 [0.2501, 0.3046]` | `0.7493 [0.7209, 0.7791]` |
    22	| **Held-out $B \in \{16, 64\}$ (all 4 cells)** | incl. boundary `M|8` ($T_1{=}1.0$ floor) | 228 | `0.6642 [0.6620, 0.6662]` | — (disclosed boundary cell) |
    23	
    24	*Honest boundary note:* Cell `M|8` hit the `T1_tokens = 1.0` lower floor at $B=128$ (`T0_share_alpha1 = 1.0000`, purely step-limited at $B=128$), so its dimensionless coordinate $u = \alpha T_{\text{step}}/T_1$ is degenerate; we exclude it from the interior $u$-collapse (`n=168`) and disclose the full 4-cell held-out log-RMSE (`0.6642`, `n=228`) alongside it.
    25	
    26	## 3. Publication Figures Generated
    27	- [exp36_track_b_master_collapse_and_transfer.png](exp36_track_b_master_collapse_and_transfer.png) / `.pdf` (ICML 2027 Figure 2)
    28	- [exp36_irt_and_llm_boundaries.png](exp36_irt_and_llm_boundaries.png) / `.pdf` (ICML 2027 Figure 3)
summary36.json
     1	{
     2	  "experiment": "36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026",
     3	  "study_type": "machine_checked_lean4_theory_and_secondary_post_hoc_collapse",
     4	  "lean_theorems": [
     5	    "T1_elasticity_strict_unit_interval",
     6	    "T2_duality_conservation",
     7	    "T3a_batch_monotonicity",
     8	    "T3b_share_monotonicity",
     9	    "T4a_step_limited_regime",
    10	    "T4b_token_limited_regime",
    11	    "T4c_exact_crossover",
    12	    "T5a_universal_cost_collapse",
    13	    "T5b_universal_elasticity_collapse"
    14	  ],
    15	  "collapse": {
    16	    "interior_cells": [
    17	      "M|32",
    18	      "S|32",
    19	      "S|8"
    20	    ],
    21	    "boundary_cells_T1_at_floor": [
    22	      "M|8"
    23	    ],
    24	    "out_of_sample_B16_B64_interior": {
    25	      "n_obs": 168,
    26	      "n_seeds": 3,
    27	      "log_rmse": 0.4021961575349849,
    28	      "log_rmse_ci95": [
    29	        0.39564235963107625,
    30	        0.4105784048388156
    31	      ],
    32	      "log_r2": 0.8190945072500252,
    33	      "log_r2_ci95": [
    34	        0.7948427723319152,
    35	        0.829893885625981
    36	      ]
    37	    },
    38	    "in_sample_B128_interior": {
    39	      "n_obs": 79,
    40	      "n_seeds": 3,
    41	      "log_rmse": 0.27720739309146836,
    42	      "log_rmse_ci95": [
    43	        0.25009984047033457,
    44	        0.3045598464209733
    45	      ],
    46	      "log_r2": 0.749331130542749,
    47	      "log_r2_ci95": [
    48	        0.7209111838606711,
    49	        0.7791188678306152
    50	      ]
    51	    },
    52	    "out_of_sample_B16_B64_all4cells": {
    53	      "n_obs": 228,
    54	      "n_seeds": 3,
    55	      "log_rmse": 0.6641977323727374,
    56	      "log_rmse_ci95": [
    57	        0.6619621133858632,
    58	        0.666152519624214
    59	      ]
    60	    }
    61	  }
    62	}
verify36.py
     1	#!/usr/bin/env python3
     2	"""Independent verification for Experiment 36 (recomputes collapse metrics to 1e-9 & checks Lean receipt)."""
     3	import json
     4	import math
     5	import pathlib
     6	import sys
     7	from collections import defaultdict
     8	
     9	import numpy as np
    10	
    11	HERE = pathlib.Path(__file__).resolve().parent
    12	ROOT = HERE.parents[1]
    13	E26_DIR = ROOT / "experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1"
    14	sys.path.insert(0, str(E26_DIR))
    15	import analyze26 as A26  # noqa: E402
    16	
    17	
    18	def main():
    19	    summary = json.loads((HERE / "summary36.json").read_text())
    20	    axioms_txt = (HERE / "lean/axioms_output_25Dec2026.txt").read_text()
    21	    assert "sorryAx" not in axioms_txt, "sorryAx found in Lean axioms output!"
    22	    for thm in summary["lean_theorems"]:
    23	        assert f"StepPlusTokenLaw.{thm}" in axioms_txt, f"Missing Lean theorem receipt: {thm}"
    24	
    25	    cfg26 = A26.load_config()
    26	    res26 = E26_DIR / "results"
    27	    runs26 = A26.read_runs(res26)
    28	    tab26 = A26.tstar_table(runs26, cfg26["analysis"]["eps_star"], cfg26["grid"]["T_checkpoints"][-1])
    29	    rows_a = A26.subgrid_a_rows(tab26)
    30	    d26 = json.loads((res26 / "analysis.json").read_text())
    31	    law_params = d26["reported"]["law_B128_params"]
    32	
    33	    interior = set(summary["collapse"]["interior_cells"])
    34	    oos_int, ins_int, oos_all4 = [], [], []
    35	    for r in rows_a:
    36	        if r["status"] != 0:
    37	            continue
    38	        cell = f"{r['size']}|{r['K']}"
    39	        p = law_params[cell]
    40	        T_step = p["T0_tokens"] * (r["batch_docs"] / 128.0)
    41	        y_obs = math.exp(r["lnT"]) / T_step
    42	        y_hat = 1.0 + (p["T1_tokens"] / r["alpha"]) / T_step
    43	        if r["batch_docs"] in (16, 64):
    44	            oos_all4.append((y_obs, y_hat))
    45	        if cell in interior:
    46	            if r["batch_docs"] in (16, 64):
    47	                oos_int.append((y_obs, y_hat))
    48	            else:
    49	                ins_int.append((y_obs, y_hat))
    50	
    51	    def check_split(name, pairs, ref):
    52	        y = np.array([math.log(a) for a, _ in pairs])
    53	        yh = np.array([math.log(b) for _, b in pairs])
    54	        rmse = float(np.sqrt(np.mean((y - yh) ** 2)))
    55	        assert len(pairs) == ref["n_obs"], f"{name} n_obs mismatch"
    56	        assert abs(rmse - ref["log_rmse"]) < 1e-9, f"{name} rmse mismatch: {rmse} vs {ref['log_rmse']}"
    57	        if "log_r2" in ref:
    58	            r2 = float(1.0 - np.sum((y - yh) ** 2) / np.sum((y - np.mean(y)) ** 2))
    59	            assert abs(r2 - ref["log_r2"]) < 1e-9, f"{name} r2 mismatch: {r2} vs {ref['log_r2']}"
    60	
    61	    check_split("oos_interior", oos_int, summary["collapse"]["out_of_sample_B16_B64_interior"])
    62	    check_split("ins_interior", ins_int, summary["collapse"]["in_sample_B128_interior"])
    63	    check_split("oos_all4", oos_all4, summary["collapse"]["out_of_sample_B16_B64_all4cells"])
    64	    print("VERIFY36 PASS (9/9 Lean receipts + 3/3 collapse splits verified to 1e-9)")
    65	
    66	
    67	if __name__ == "__main__":
    68	    main()
{
  ".pytest_cache/.gitignore": "3ed731b65d06150c138e2dadb0be0697550888a6b47eb8c45ecc9adba8b8e9bd",
  ".pytest_cache/CACHEDIR.TAG": "37dc88ef9a0abeddbe81053a6dd8fdfb13afb613045ea1eb4a5c815a74a3bde4",
  ".pytest_cache/README.md": "73fd6fccdd802c419a6b2d983d6c3173b7da97558ac4b589edec2dfe443db9ad",
  ".pytest_cache/v/cache/nodeids": "b0fbe6af212697c4367cea0a7a336e54524f735aece0d38b20ce5ec639a5bbca",
  "PROTOCOL.md": "eea6e19be678380f7e9e27edf095c211bda92171ee6744863686d128abf0f742",
  "README.md": "18a2b781ff7576aa08606f955baa17940d905d7ef51f8146693de63a811e62ab",
  "analyze36.py": "87492f1728fc0df1280595e5a418a20b325e8f82d3c310a3e26c28cb35e52914",
  "exp36_irt_and_llm_boundaries.pdf": "470bb141742e9a0bd5f939d0505af882ad0a854939efa69588d6f92dd362991b",
  "exp36_irt_and_llm_boundaries.png": "8b91d1ed1860b27f648a15045ef47ee35bd4d2339675281b6abceae2b8b6b2d5",
  "exp36_track_b_master_collapse_and_transfer.pdf": "dcf37e020cf3ccadd7e6298781106caaba4655ae97cef355a532d9de7c9936a4",
  "exp36_track_b_master_collapse_and_transfer.png": "f4aa8bed477482e7d0eb36c1a952c0964dae3832feefeeca2ad1ca48b0bc08ec",
  "lean/StepPlusTokenLaw.lean": "538bebadbc2b5d3a7e3f7c818e55a8cd1a14f8dd5560a866d6a5bb0bfb3cf224",
  "lean/axioms_output_25Dec2026.txt": "bf459cfe51b17bd2ff60764952b8465da6d1a9774a9c2064a7859f4500bcb128",
  "results.md": "ae43dafada1c6b57616b4d0c5d70a3d339d7529d492daf0604fdf549176373f3",
  "summary36.json": "e9ca725067ab29cf77984a5ae2c269017f840eec738a234cda7f9410a695130a",
  "tests/test_step_plus_token_law.py": "20cf84f4e692601dcb8050f4d8ac099209295227f869dd2920ee6a5427cbb07a",
  "verify36.py": "93d22b91d7065585576b11c940eb50d50a55ea379b5ff069eba58e53a7bf87ef"
}
total 40
drwxr-xr-x   4 brandomiranda  staff    128 Dec 25 15:46 .
drwxr-xr-x  17 brandomiranda  staff    544 Dec 25 15:53 ..
-rw-r--r--   1 brandomiranda  staff  15273 Dec 25 15:47 StepPlusTokenLaw.lean
-rw-r--r--   1 brandomiranda  staff    812 Dec 25 15:47 axioms_output_25Dec2026.txt
/Users/brandomiranda/.elan/bin/lean
/Users/brandomiranda/.elan/bin/lake
/Users/brandomiranda/uv_envs/no-gold-ref-judge/bin/python3

exec
/bin/zsh -lc 'e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd $e; nl -ba lean/StepPlusTokenLaw.lean; cat lean/ax*.txt; ls ~/.elan/toolchains; cat tests/*.py; ls ../../lean-toolchain ../lean-toolchain lean-toolchain' in /Users/brandomiranda/the-difficulty-confound
 exited 1 in 315ms:
     1	/-!
     2	# Step-Plus-Token Mixture Dilution Law (Machine-Checked in Pure Lean 4)
     3	
     4	Constructive formalization over positive rationals `PosRat` (zero external dependencies,
     5	zero `sorry`, zero custom axioms) of the step-plus-token dilution law:
     6	
     7	  T*(S0, L, B, T1, alpha) = S0 * L * B + T1 / alpha
     8	
     9	with instantaneous log-log share elasticity `e_alpha = (T1 / alpha) / T*` and
    10	batch-size elasticity `e_B = (S0 * L * B) / T*`.
    11	-/
    12	
    13	namespace StepPlusTokenLaw
    14	
    15	/-- Positive rational numbers `num / den` with `0 < num` and `0 < den`. -/
    16	structure PosRat where
    17	  num : Nat
    18	  den : Nat
    19	  hnum : 0 < num
    20	  hden : 0 < den
    21	
    22	namespace PosRat
    23	
    24	def equiv (a b : PosRat) : Prop := a.num * b.den = b.num * a.den
    25	def lt (a b : PosRat) : Prop := a.num * b.den < b.num * a.den
    26	
    27	infix:50 " ≈ " => PosRat.equiv
    28	infix:50 " ≺ " => PosRat.lt
    29	
    30	def one : PosRat := ⟨1, 1, Nat.zero_lt_one, Nat.zero_lt_one⟩
    31	def half : PosRat := ⟨1, 2, Nat.zero_lt_one, by decide⟩
    32	
    33	def add (a b : PosRat) : PosRat :=
    34	  ⟨a.num * b.den + b.num * a.den, a.den * b.den,
    35	    Nat.add_pos_left (Nat.mul_pos a.hnum b.hden) _,
    36	    Nat.mul_pos a.hden b.hden⟩
    37	
    38	def mul (a b : PosRat) : PosRat :=
    39	  ⟨a.num * b.num, a.den * b.den,
    40	    Nat.mul_pos a.hnum b.hnum,
    41	    Nat.mul_pos a.hden b.hden⟩
    42	
    43	def div (a b : PosRat) : PosRat :=
    44	  ⟨a.num * b.den, a.den * b.num,
    45	    Nat.mul_pos a.hnum b.hden,
    46	    Nat.mul_pos a.hden b.hnum⟩
    47	
    48	instance : Add PosRat := ⟨PosRat.add⟩
    49	instance : Mul PosRat := ⟨PosRat.mul⟩
    50	instance : Div PosRat := ⟨PosRat.div⟩
    51	
    52	private theorem nat_mul_lt_mul_right {a b c : Nat} (hc : 0 < c) :
    53	    a * c < b * c ↔ a < b := by
    54	  constructor
    55	  · intro h
    56	    exact Nat.lt_of_mul_lt_mul_right h
    57	  · intro h
    58	    exact Nat.mul_lt_mul_of_pos_right h hc
    59	
    60	private theorem nat_mul_eq_mul_right {a b c : Nat} (hc : 0 < c) :
    61	    a * c = b * c ↔ a = b := by
    62	  constructor
    63	  · exact Nat.eq_of_mul_eq_mul_right hc
    64	  · intro h; rw [h]
    65	
    66	/-- Helper: `x / (y + x) < 1` for all positive `x, y`. -/
    67	theorem div_add_lt_one (x y : PosRat) : (x / (y + x)) ≺ one := by
    68	  show (x.num * (y.den * x.den)) * 1 < 1 * (x.den * (y.num * x.den + x.num * y.den))
    69	  rw [Nat.mul_one, Nat.one_mul, Nat.mul_add]
    70	  have hpos : 0 < x.den * (y.num * x.den) :=
    71	    Nat.mul_pos x.hden (Nat.mul_pos y.hnum x.hden)
    72	  have heq : x.num * (y.den * x.den) = x.den * (x.num * y.den) := by
    73	    ac_rfl
    74	  rw [heq]
    75	  exact Nat.lt_add_of_pos_left hpos
    76	
    77	/-- Helper: `x / (y + x) + y / (y + x) ≈ 1` for all positive `x, y`. -/
    78	theorem div_add_duality (x y : PosRat) :
    79	    ((x / (y + x)) + (y / (y + x))) ≈ one := by
    80	  show (x.num * (y.den * x.den) * (y.den * (y.num * x.den + x.num * y.den)) +
    81	        y.num * (y.den * x.den) * (x.den * (y.num * x.den + x.num * y.den))) * 1 =
    82	       1 * ((x.den * (y.num * x.den + x.num * y.den)) *
    83	            (y.den * (y.num * x.den + x.num * y.den)))
    84	  rw [Nat.mul_one, Nat.one_mul]
    85	  let S := y.num * x.den + x.num * y.den
    86	  have h1 : x.num * (y.den * x.den) * (y.den * S) = (x.num * y.den) * (x.den * y.den * S) := by
    87	    ac_rfl
    88	  have h2 : y.num * (y.den * x.den) * (x.den * S) = (y.num * x.den) * (x.den * y.den * S) := by
    89	    ac_rfl
    90	  have h3 : (x.den * S) * (y.den * S) = S * (x.den * y.den * S) := by
    91	    ac_rfl
    92	  change x.num * (y.den * x.den) * (y.den * S) + y.num * (y.den * x.den) * (x.den * S) =
    93	         (x.den * S) * (y.den * S)
    94	  rw [h1, h2, h3, ← Nat.add_mul, Nat.add_comm (x.num * y.den) (y.num * x.den)]
    95	
    96	/-- Helper: for fixed `x > 0`, `y ↦ x / (y + x)` is strictly decreasing. -/
    97	theorem div_add_strictAnti_denom (x y₁ y₂ : PosRat) (h : y₁ ≺ y₂) :
    98	    (x / (y₂ + x)) ≺ (x / (y₁ + x)) := by
    99	  show (x.num * (y₂.den * x.den)) * (x.den * (y₁.num * x.den + x.num * y₁.den)) <
   100	       (x.num * (y₁.den * x.den)) * (x.den * (y₂.num * x.den + x.num * y₂.den))
   101	  have hl : (x.num * (y₂.den * x.den)) * (x.den * (y₁.num * x.den + x.num * y₁.den)) =
   102	      (y₁.num * y₂.den) * (x.num * x.den * x.den * x.den) +
   103	      (x.num * x.num * x.den * x.den * y₁.den * y₂.den) := by
   104	    rw [Nat.mul_add, Nat.mul_add]
   105	    congr 1 <;> ac_rfl
   106	  have hr : (x.num * (y₁.den * x.den)) * (x.den * (y₂.num * x.den + x.num * y₂.den)) =
   107	      (y₂.num * y₁.den) * (x.num * x.den * x.den * x.den) +
   108	      (x.num * x.num * x.den * x.den * y₁.den * y₂.den) := by
   109	    rw [Nat.mul_add, Nat.mul_add]
   110	    congr 1 <;> ac_rfl
   111	  rw [hl, hr]
   112	  apply Nat.add_lt_add_right
   113	  have hc : 0 < x.num * x.den * x.den * x.den :=
   114	    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos x.hnum x.hden) x.hden) x.hden
   115	  exact Nat.mul_lt_mul_of_pos_right h hc
   116	
   117	/-- Helper: for fixed `y > 0`, `x ↦ x / (y + x)` is strictly increasing. -/
   118	theorem div_add_strictMono_num (y x₁ x₂ : PosRat) (h : x₁ ≺ x₂) :
   119	    (x₁ / (y + x₁)) ≺ (x₂ / (y + x₂)) := by
   120	  show (x₁.num * (y.den * x₁.den)) * (x₂.den * (y.num * x₂.den + x₂.num * y.den)) <
   121	       (x₂.num * (y.den * x₂.den)) * (x₁.den * (y.num * x₁.den + x₁.num * y.den))
   122	  have hl : (x₁.num * (y.den * x₁.den)) * (x₂.den * (y.num * x₂.den + x₂.num * y.den)) =
   123	      (x₁.num * x₂.den) * (y.num * y.den * x₁.den * x₂.den) +
   124	      (x₁.num * x₂.num * x₁.den * x₂.den * y.den * y.den) := by
   125	    rw [Nat.mul_add, Nat.mul_add]
   126	    congr 1 <;> ac_rfl
   127	  have hr : (x₂.num * (y.den * x₂.den)) * (x₁.den * (y.num * x₁.den + x₁.num * y.den)) =
   128	      (x₂.num * x₁.den) * (y.num * y.den * x₁.den * x₂.den) +
   129	      (x₁.num * x₂.num * x₁.den * x₂.den * y.den * y.den) := by
   130	    rw [Nat.mul_add, Nat.mul_add]
   131	    congr 1 <;> ac_rfl
   132	  rw [hl, hr]
   133	  apply Nat.add_lt_add_right
   134	  have hc : 0 < y.num * y.den * x₁.den * x₂.den :=
   135	    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos y.hnum y.hden) x₁.hden) x₂.hden
   136	  exact Nat.mul_lt_mul_of_pos_right h hc
   137	
   138	/-- Helper: `b₁ < b₂ → c * b₁ < c * b₂`. -/
   139	theorem mul_lt_mul_left (c b₁ b₂ : PosRat) (h : b₁ ≺ b₂) : (c * b₁) ≺ (c * b₂) := by
   140	  show (c.num * b₁.num) * (c.den * b₂.den) < (c.num * b₂.num) * (c.den * b₁.den)
   141	  have hl : (c.num * b₁.num) * (c.den * b₂.den) = (b₁.num * b₂.den) * (c.num * c.den) := by ac_rfl
   142	  have hr : (c.num * b₂.num) * (c.den * b₁.den) = (b₂.num * b₁.den) * (c.num * c.den) := by ac_rfl
   143	  rw [hl, hr]
   144	  exact Nat.mul_lt_mul_of_pos_right h (Nat.mul_pos c.hnum c.hden)
   145	
   146	/-- Helper: `a₁ < a₂ → c / a₂ < c / a₁`. -/
   147	theorem div_lt_div_left (c a₁ a₂ : PosRat) (h : a₁ ≺ a₂) : (c / a₂) ≺ (c / a₁) := by
   148	  show (c.num * a₂.den) * (c.den * a₁.num) < (c.num * a₁.den) * (c.den * a₂.num)
   149	  have hl : (c.num * a₂.den) * (c.den * a₁.num) = (a₁.num * a₂.den) * (c.num * c.den) := by ac_rfl
   150	  have hr : (c.num * a₁.den) * (c.den * a₂.num) = (a₂.num * a₁.den) * (c.num * c.den) := by ac_rfl
   151	  rw [hl, hr]
   152	  exact Nat.mul_lt_mul_of_pos_right h (Nat.mul_pos c.hnum c.hden)
   153	
   154	/-- Helper: `x / (y + x) < 1/2 ↔ x < y`. -/
   155	theorem div_add_lt_half_iff (x y : PosRat) : (x / (y + x)) ≺ half ↔ x ≺ y := by
   156	  show (x.num * (y.den * x.den)) * 2 < 1 * (x.den * (y.num * x.den + x.num * y.den)) ↔
   157	       x.num * y.den < y.num * x.den
   158	  rw [Nat.one_mul, Nat.mul_add]
   159	  have h2 : (x.num * (y.den * x.den)) * 2 =
   160	      (x.num * y.den) * x.den + (x.num * y.den) * x.den := by
   161	    rw [Nat.mul_two]
   162	    congr 1 <;> ac_rfl
   163	  have hr : x.den * (y.num * x.den) + x.den * (x.num * y.den) =
   164	      (y.num * x.den) * x.den + (x.num * y.den) * x.den := by
   165	    congr 1 <;> ac_rfl
   166	  rw [h2, hr]
   167	  constructor
   168	  · intro h
   169	    exact (nat_mul_lt_mul_right x.hden).mp (Nat.lt_of_add_lt_add_right h)
   170	  · intro h
   171	    exact Nat.add_lt_add_right ((nat_mul_lt_mul_right x.hden).mpr h) _
   172	
   173	/-- Helper: `1/2 < x / (y + x) ↔ y < x`. -/
   174	theorem half_lt_div_add_iff (x y : PosRat) : half ≺ (x / (y + x)) ↔ y ≺ x := by
   175	  show 1 * (x.den * (y.num * x.den + x.num * y.den)) < (x.num * (y.den * x.den)) * 2 ↔
   176	       y.num * x.den < x.num * y.den
   177	  rw [Nat.one_mul, Nat.mul_add]
   178	  have h2 : (x.num * (y.den * x.den)) * 2 =
   179	      (x.num * y.den) * x.den + (x.num * y.den) * x.den := by
   180	    rw [Nat.mul_two]
   181	    congr 1 <;> ac_rfl
   182	  have hl : x.den * (y.num * x.den) + x.den * (x.num * y.den) =
   183	      (y.num * x.den) * x.den + (x.num * y.den) * x.den := by
   184	    congr 1 <;> ac_rfl
   185	  rw [h2, hl]
   186	  constructor
   187	  · intro h
   188	    exact (nat_mul_lt_mul_right x.hden).mp (Nat.lt_of_add_lt_add_right h)
   189	  · intro h
   190	    exact Nat.add_lt_add_right ((nat_mul_lt_mul_right x.hden).mpr h) _
   191	
   192	/-- Helper: `x / (y + x) ≈ 1/2 ↔ x ≈ y`. -/
   193	theorem div_add_eq_half_iff (x y : PosRat) : (x / (y + x)) ≈ half ↔ x ≈ y := by
   194	  show (x.num * (y.den * x.den)) * 2 = 1 * (x.den * (y.num * x.den + x.num * y.den)) ↔
   195	       x.num * y.den = y.num * x.den
   196	  rw [Nat.one_mul, Nat.mul_add]
   197	  have h2 : (x.num * (y.den * x.den)) * 2 =
   198	      (x.num * y.den) * x.den + (x.num * y.den) * x.den := by
   199	    rw [Nat.mul_two]
   200	    congr 1 <;> ac_rfl
   201	  have hr : x.den * (y.num * x.den) + x.den * (x.num * y.den) =
   202	      (y.num * x.den) * x.den + (x.num * y.den) * x.den := by
   203	    congr 1 <;> ac_rfl
   204	  rw [h2, hr]
   205	  constructor
   206	  · intro h
   207	    exact (nat_mul_eq_mul_right x.hden).mp (Nat.add_right_cancel h)
   208	  · intro h
   209	    rw [h]
   210	
   211	end PosRat
   212	
   213	open PosRat
   214	
   215	/-- Step-floor token bill `S0 * L * B`. -/
   216	def T_step (S0 L B : PosRat) : PosRat := S0 * L * B
   217	
   218	/-- Token-limited bill `T1 / alpha`. -/
   219	def T_tok (T1 alpha : PosRat) : PosRat := T1 / alpha
   220	
   221	/-- Total tokens-to-threshold `T* = S0 * L * B + T1 / alpha`. -/
   222	def T_star (S0 L B T1 alpha : PosRat) : PosRat := T_step S0 L B + T_tok T1 alpha
   223	
   224	/-- Instantaneous log-log share elasticity `e_alpha = (T1 / alpha) / T*`. -/
   225	def e_alpha (S0 L B T1 alpha : PosRat) : PosRat :=
   226	  T_tok T1 alpha / T_star S0 L B T1 alpha
   227	
   228	/-- Instantaneous log-log batch-size elasticity `e_B = (S0 * L * B) / T*`. -/
   229	def e_B (S0 L B T1 alpha : PosRat) : PosRat :=
   230	  T_step S0 L B / T_star S0 L B T1 alpha
   231	
   232	/-- Step-to-token crossover share `alpha_c = T1 / (S0 * L * B)`. -/
   233	def alpha_c (S0 L B T1 : PosRat) : PosRat := T1 / T_step S0 L B
   234	
   235	/-- Dimensionless share ratio `u = alpha / alpha_c`. -/
   236	def u_ratio (S0 L B T1 alpha : PosRat) : PosRat := alpha / alpha_c S0 L B T1
   237	
   238	/-- Theorem 1: Share elasticity is strictly inside `(0, 1)` for all positive parameters
   239	(positivity is structural in `PosRat`; strict upper bound `< 1` holds unconditionally). -/
   240	theorem T1_elasticity_strict_unit_interval (S0 L B T1 alpha : PosRat) :
   241	    e_alpha S0 L B T1 alpha ≺ one :=
   242	  div_add_lt_one (T_tok T1 alpha) (T_step S0 L B)
   243	
   244	/-- Theorem 2: Exact duality conservation `e_alpha + e_B = 1` at every `(B, alpha)`. -/
   245	theorem T2_duality_conservation (S0 L B T1 alpha : PosRat) :
   246	    (e_alpha S0 L B T1 alpha + e_B S0 L B T1 alpha) ≈ one :=
   247	  div_add_duality (T_tok T1 alpha) (T_step S0 L B)
   248	
   249	/-- Theorem 3a: `e_alpha` is strictly decreasing in batch size `B`. -/
   250	theorem T3a_batch_monotonicity (S0 L B₁ B₂ T1 alpha : PosRat) (hB : B₁ ≺ B₂) :
   251	    e_alpha S0 L B₂ T1 alpha ≺ e_alpha S0 L B₁ T1 alpha :=
   252	  div_add_strictAnti_denom (T_tok T1 alpha) (T_step S0 L B₁) (T_step S0 L B₂)
   253	    (mul_lt_mul_left (S0 * L) B₁ B₂ hB)
   254	
   255	/-- Theorem 3b: `e_alpha` is strictly decreasing in target share `alpha`. -/
   256	theorem T3b_share_monotonicity (S0 L B T1 alpha₁ alpha₂ : PosRat) (ha : alpha₁ ≺ alpha₂) :
   257	    e_alpha S0 L B T1 alpha₂ ≺ e_alpha S0 L B T1 alpha₁ :=
   258	  div_add_strictMono_num (T_step S0 L B) (T_tok T1 alpha₂) (T_tok T1 alpha₁)
   259	    (div_lt_div_left T1 alpha₁ alpha₂ ha)
   260	
   261	/-- Theorem 4a: Step-limited regime `e_alpha < 1/2 ↔ alpha_c < alpha`. -/
   262	theorem T4a_step_limited_regime (S0 L B T1 alpha : PosRat) :
   263	    e_alpha S0 L B T1 alpha ≺ half ↔ alpha_c S0 L B T1 ≺ alpha := by
   264	  rw [e_alpha, T_star, div_add_lt_half_iff]
   265	  show (T1.num * alpha.den) * (T_step S0 L B).den <
   266	       (T_step S0 L B).num * (T1.den * alpha.num) ↔
   267	       (T1.num * (T_step S0 L B).den) * alpha.den <
   268	       alpha.num * (T1.den * (T_step S0 L B).num)
   269	  have hl : (T1.num * alpha.den) * (T_step S0 L B).den =
   270	      (T1.num * (T_step S0 L B).den) * alpha.den := by ac_rfl
   271	  have hr : (T_step S0 L B).num * (T1.den * alpha.num) =
   272	      alpha.num * (T1.den * (T_step S0 L B).num) := by ac_rfl
   273	  rw [hl, hr]
   274	
   275	/-- Theorem 4b: Token-limited regime `1/2 < e_alpha ↔ alpha < alpha_c`. -/
   276	theorem T4b_token_limited_regime (S0 L B T1 alpha : PosRat) :
   277	    half ≺ e_alpha S0 L B T1 alpha ↔ alpha ≺ alpha_c S0 L B T1 := by
   278	  rw [e_alpha, T_star, half_lt_div_add_iff]
   279	  show (T_step S0 L B).num * (T1.den * alpha.num) <
   280	       (T1.num * alpha.den) * (T_step S0 L B).den ↔
   281	       alpha.num * (T1.den * (T_step S0 L B).num) <
   282	       (T1.num * (T_step S0 L B).den) * alpha.den
   283	  have hl : (T_step S0 L B).num * (T1.den * alpha.num) =
   284	      alpha.num * (T1.den * (T_step S0 L B).num) := by ac_rfl
   285	  have hr : (T1.num * alpha.den) * (T_step S0 L B).den =
   286	      (T1.num * (T_step S0 L B).den) * alpha.den := by ac_rfl
   287	  rw [hl, hr]
   288	
   289	/-- Theorem 4c: Exact crossover `e_alpha = 1/2 ↔ alpha = alpha_c`. -/
   290	theorem T4c_exact_crossover (S0 L B T1 alpha : PosRat) :
   291	    e_alpha S0 L B T1 alpha ≈ half ↔ alpha ≈ alpha_c S0 L B T1 := by
   292	  rw [e_alpha, T_star, div_add_eq_half_iff]
   293	  show (T1.num * alpha.den) * (T_step S0 L B).den =
   294	       (T_step S0 L B).num * (T1.den * alpha.num) ↔
   295	       alpha.num * (T1.den * (T_step S0 L B).num) =
   296	       (T1.num * (T_step S0 L B).den) * alpha.den
   297	  have hl : (T1.num * alpha.den) * (T_step S0 L B).den =
   298	      (T1.num * (T_step S0 L B).den) * alpha.den := by ac_rfl
   299	  have hr : (T_step S0 L B).num * (T1.den * alpha.num) =
   300	      alpha.num * (T1.den * (T_step S0 L B).num) := by ac_rfl
   301	  rw [hl, hr, eq_comm]
   302	
   303	/-- Theorem 5a: Universal dimensionless cost collapse `T* / T_step = 1 + 1 / u`. -/
   304	theorem T5a_universal_cost_collapse (S0 L B T1 alpha : PosRat) :
   305	    (T_star S0 L B T1 alpha / T_step S0 L B) ≈ (one + (one / u_ratio S0 L B T1 alpha)) := by
   306	  let Ts := T_step S0 L B
   307	  show ((Ts.num * (T1.den * alpha.num) + (T1.num * alpha.den) * Ts.den) * Ts.den) *
   308	       (1 * (1 * (alpha.num * (T1.den * Ts.num)))) =
   309	       (1 * (1 * (alpha.num * (T1.den * Ts.num))) +
   310	        (1 * (alpha.den * (T1.num * Ts.den))) * 1) *
   311	       ((Ts.den * (T1.den * alpha.num)) * Ts.num)
   312	  simp only [Nat.one_mul, Nat.mul_one, Nat.add_mul, Nat.mul_add]
   313	  ac_rfl
   314	
   315	/-- Theorem 5b: Universal dimensionless elasticity collapse `e_alpha = 1 / (1 + u)`. -/
   316	theorem T5b_universal_elasticity_collapse (S0 L B T1 alpha : PosRat) :
   317	    e_alpha S0 L B T1 alpha ≈ (one / (one + u_ratio S0 L B T1 alpha)) := by
   318	  let Ts := T_step S0 L B
   319	  show ((T1.num * alpha.den) * (Ts.den * (T1.den * alpha.num))) *
   320	       (1 * (1 * (alpha.den * (T1.num * Ts.den)) +
   321	             (alpha.num * (T1.den * Ts.num)) * 1)) =
   322	       (1 * (1 * (alpha.den * (T1.num * Ts.den)))) *
   323	       ((T1.den * alpha.num) *
   324	        (Ts.num * (T1.den * alpha.num) + (T1.num * alpha.den) * Ts.den))
   325	  simp only [Nat.one_mul, Nat.mul_one, Nat.add_mul, Nat.mul_add]
   326	  ac_rfl
   327	
   328	#print axioms T1_elasticity_strict_unit_interval
   329	#print axioms T2_duality_conservation
   330	#print axioms T3a_batch_monotonicity
   331	#print axioms T3b_share_monotonicity
   332	#print axioms T4a_step_limited_regime
   333	#print axioms T4b_token_limited_regime
   334	#print axioms T4c_exact_crossover
   335	#print axioms T5a_universal_cost_collapse
   336	#print axioms T5b_universal_elasticity_collapse
   337	
   338	end StepPlusTokenLaw
'StepPlusTokenLaw.T1_elasticity_strict_unit_interval' depends on axioms: [propext, Quot.sound]
'StepPlusTokenLaw.T2_duality_conservation' depends on axioms: [propext, Quot.sound]
'StepPlusTokenLaw.T3a_batch_monotonicity' depends on axioms: [propext, Quot.sound]
'StepPlusTokenLaw.T3b_share_monotonicity' depends on axioms: [propext, Quot.sound]
'StepPlusTokenLaw.T4a_step_limited_regime' depends on axioms: [propext, Classical.choice, Quot.sound]
'StepPlusTokenLaw.T4b_token_limited_regime' depends on axioms: [propext, Classical.choice, Quot.sound]
'StepPlusTokenLaw.T4c_exact_crossover' depends on axioms: [propext, Quot.sound]
'StepPlusTokenLaw.T5a_universal_cost_collapse' depends on axioms: [propext, Quot.sound]
'StepPlusTokenLaw.T5b_universal_elasticity_collapse' depends on axioms: [propext, Quot.sound]
leanprover--lean4---v4.18.0
leanprover--lean4---v4.22.0
leanprover--lean4---v4.24.0
leanprover--lean4---v4.29.0
leanprover--lean4---v4.30.0-rc2
leanprover--lean4---v4.33.1
leanprover--lean4---v4.34.0
leanprover--lean4---v4.35.0
leanprover--lean4---v4.35.0-rc3
leanprover--lean4---v4.36.0
leanprover--lean4---v4.37.1
"""Exact rational (fractions.Fraction) verification & counterexamples for StepPlusTokenLaw.lean."""
from fractions import Fraction
import pytest


def T_step(S0: Fraction, L: Fraction, B: Fraction) -> Fraction:
    return S0 * L * B


def T_tok(T1: Fraction, alpha: Fraction) -> Fraction:
    return T1 / alpha


def T_star(S0: Fraction, L: Fraction, B: Fraction, T1: Fraction, alpha: Fraction) -> Fraction:
    return T_step(S0, L, B) + T_tok(T1, alpha)


def e_alpha(S0: Fraction, L: Fraction, B: Fraction, T1: Fraction, alpha: Fraction) -> Fraction:
    return T_tok(T1, alpha) / T_star(S0, L, B, T1, alpha)


def e_B(S0: Fraction, L: Fraction, B: Fraction, T1: Fraction, alpha: Fraction) -> Fraction:
    return T_step(S0, L, B) / T_star(S0, L, B, T1, alpha)


def alpha_c(S0: Fraction, L: Fraction, B: Fraction, T1: Fraction) -> Fraction:
    return T1 / T_step(S0, L, B)


GRID_S0 = [Fraction(50), Fraction(200), Fraction(1000)]
GRID_L = [Fraction(256), Fraction(1024)]
GRID_B = [Fraction(16), Fraction(64), Fraction(128)]
GRID_T1 = [Fraction(100_000), Fraction(2_000_000)]
GRID_ALPHA = [Fraction(1, 20), Fraction(1, 10), Fraction(1, 5), Fraction(1, 2), Fraction(1)]


def test_T1_and_T2_unit_interval_and_duality():
    for S0 in GRID_S0:
        for L in GRID_L:
            for B in GRID_B:
                for T1 in GRID_T1:
                    for alpha in GRID_ALPHA:
                        ea = e_alpha(S0, L, B, T1, alpha)
                        eb = e_B(S0, L, B, T1, alpha)
                        assert Fraction(0) < ea < Fraction(1)
                        assert Fraction(0) < eb < Fraction(1)
                        assert ea + eb == Fraction(1)


def test_T3_strict_batch_and_share_monotonicity():
    for S0 in GRID_S0:
        for L in GRID_L:
            for T1 in GRID_T1:
                for alpha in GRID_ALPHA:
                    for b1, b2 in zip(GRID_B, GRID_B[1:]):
                        assert e_alpha(S0, L, b2, T1, alpha) < e_alpha(S0, L, b1, T1, alpha)
                for B in GRID_B:
                    for a1, a2 in zip(GRID_ALPHA, GRID_ALPHA[1:]):
                        assert e_alpha(S0, L, B, T1, a2) < e_alpha(S0, L, B, T1, a1)


def test_T4_crossover_regime_and_counterexamples():
    half = Fraction(1, 2)
    for S0 in GRID_S0:
        for L in GRID_L:
            for B in GRID_B:
                for T1 in GRID_T1:
                    ac = alpha_c(S0, L, B, T1)
                    assert e_alpha(S0, L, B, T1, ac) == half
                    # Above crossover -> strictly step-limited (e_alpha < 1/2)
                    assert e_alpha(S0, L, B, T1, ac * Fraction(3, 2)) < half
                    # Below crossover -> strictly token-limited (e_alpha > 1/2)
                    assert e_alpha(S0, L, B, T1, ac * Fraction(2, 3)) > half
                    # Claimed-false counterexample: e_alpha < 1/2 fails when alpha <= alpha_c
                    assert not (e_alpha(S0, L, B, T1, ac) < half)
                    assert not (e_alpha(S0, L, B, T1, ac * Fraction(1, 2)) < half)


def test_T5_universal_master_collapse():
    for S0 in GRID_S0:
        for L in GRID_L:
            for B in GRID_B:
                for T1 in GRID_T1:
                    for alpha in GRID_ALPHA:
                        ac = alpha_c(S0, L, B, T1)
                        u = alpha / ac
                        assert T_star(S0, L, B, T1, alpha) / T_step(S0, L, B) == Fraction(1) + Fraction(1) / u
                        assert e_alpha(S0, L, B, T1, alpha) == Fraction(1) / (Fraction(1) + u)
ls: ../../lean-toolchain: No such file or directory
ls: ../lean-toolchain: No such file or directory
ls: lean-toolchain: No such file or directory

exec
/bin/zsh -lc 'e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd $e; l=~/.elan/toolchains/leanprover--lean4---v4.18.0/bin/lean; "$l" --version; out=$("$l" lean/StepPlusTokenLaw.lean); echo "Lean exit $?"; printf '"'%s\\n' \""'$out" | diff -u lean/axioms_output_25Dec2026.txt - && echo "exact match"; PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -B -m pytest -p no:cacheprovider --capture=no -q tests/test_step_plus_token_law.py; python3 -B -c '"'import hashlib,json,pathlib; d=json.load(open(\"ARTIFACT_SHA256.json\")); print(len(d),[k for k,v in d.items() if not pathlib.Path(k).exists() or hashlib.sha256(pathlib.Path(k).read_bytes()).hexdigest()"'!=v])'"'; python3 -B verify36.py" in /Users/brandomiranda/the-difficulty-confound
exec
/bin/zsh -lc 'e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; nl -ba $e/analyze36.py; nl -ba $p/verify_numbers.py' in /Users/brandomiranda/the-difficulty-confound
 succeeded in 103ms:
     1	#!/usr/bin/env python3
     2	"""Experiment 36: Secondary empirical master-curve collapse of Exp 26 under the Lean-verified
     3	step-plus-token dilution law T*(B, alpha) = S0*L*B + T1/alpha, plus publication-grade
     4	Figures 2 and 3 for paper_latex_and_notes/icml2027/.
     5	"""
     6	import json
     7	import math
     8	import pathlib
     9	import sys
    10	from collections import defaultdict
    11	
    12	import matplotlib
    13	matplotlib.use("Agg")
    14	import matplotlib.pyplot as plt
    15	import numpy as np
    16	
    17	HERE = pathlib.Path(__file__).resolve().parent
    18	ROOT = HERE.parents[1]
    19	E26_DIR = ROOT / "experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1"
    20	sys.path.insert(0, str(E26_DIR))
    21	import analyze26 as A26  # noqa: E402
    22	
    23	
    24	def boot_seed_ci(vals_by_seed: dict, stat_fn, draws: int = 20000, rng_seed: int = 20261225):
    25	    seeds = sorted(vals_by_seed.keys())
    26	    n_s = len(seeds)
    27	    rng = np.random.default_rng(rng_seed)
    28	    idx = rng.integers(0, n_s, size=(draws, n_s))
    29	    est = []
    30	    for row in idx:
    31	        pts = []
    32	        for i in row:
    33	            pts.extend(vals_by_seed[seeds[i]])
    34	        est.append(stat_fn(pts))
    35	    arr = np.asarray(est, dtype=np.float64)
    36	    return float(np.percentile(arr, 2.5)), float(np.percentile(arr, 97.5))
    37	
    38	
    39	def log_rmse(pts):
    40	    err = np.array([math.log(y_obs) - math.log(y_hat) for (_, y_obs, y_hat) in pts], dtype=np.float64)
    41	    return float(np.sqrt(np.mean(err ** 2)))
    42	
    43	
    44	def log_r2(pts):
    45	    y = np.array([math.log(y_obs) for (_, y_obs, _) in pts], dtype=np.float64)
    46	    yh = np.array([math.log(y_hat) for (_, _, y_hat) in pts], dtype=np.float64)
    47	    ss_res = float(np.sum((y - yh) ** 2))
    48	    ss_tot = float(np.sum((y - np.mean(y)) ** 2))
    49	    return float(1.0 - ss_res / ss_tot) if ss_tot > 0 else float("nan")
    50	
    51	
    52	def main():
    53	    # 1. Load Exp 26 raw runs & frozen B=128 parameters
    54	    cfg26 = A26.load_config()
    55	    res26 = E26_DIR / "results"
    56	    runs26 = A26.read_runs(res26)
    57	    tab26 = A26.tstar_table(runs26, cfg26["analysis"]["eps_star"], cfg26["grid"]["T_checkpoints"][-1])
    58	    rows_a = A26.subgrid_a_rows(tab26)
    59	    d26 = json.loads((res26 / "analysis.json").read_text())
    60	    law_params = d26["reported"]["law_B128_params"]
    61	
    62	    interior_cells = sorted(k for k, v in law_params.items() if v["T1_tokens"] > 10.0)
    63	    boundary_cells = sorted(k for k, v in law_params.items() if v["T1_tokens"] <= 10.0)
    64	
    65	    # Build zero-leakage collapse coordinates using ONLY B=128-fitted (T0, T1)
    66	    oos_interior = defaultdict(list)
    67	    ins_interior = defaultdict(list)
    68	    oos_all4 = defaultdict(list)
    69	    plot_pts = defaultdict(list)  # B -> list of (u, y_obs, cell, arm)
    70	
    71	    for r in rows_a:
    72	        if r["status"] != 0:
    73	            continue
    74	        cell = f"{r['size']}|{r['K']}"
    75	        p = law_params[cell]
    76	        T0_128 = p["T0_tokens"]
    77	        T1 = p["T1_tokens"]
    78	        B = r["batch_docs"]
    79	        alpha = r["alpha"]
    80	        T_step = T0_128 * (B / 128.0)
    81	        T_obs = math.exp(r["lnT"])
    82	        y_obs = T_obs / T_step
    83	        y_hat = 1.0 + (T1 / alpha) / T_step
    84	        if B in (16, 64):
    85	            oos_all4[r["seed"]].append((0.0, y_obs, y_hat))
    86	        if cell in interior_cells:
    87	            u = (alpha * T_step) / T1
    88	            if B in (16, 64):
    89	                oos_interior[r["seed"]].append((u, y_obs, y_hat))
    90	            else:
    91	                ins_interior[r["seed"]].append((u, y_obs, y_hat))
    92	            plot_pts[B].append((u, y_obs, cell, r["arm"]))
    93	
    94	    oos_int_all = [x for v in oos_interior.values() for x in v]
    95	    ins_int_all = [x for v in ins_interior.values() for x in v]
    96	    oos_all4_flat = [x for v in oos_all4.values() for x in v]
    97	
    98	    collapse = {
    99	        "interior_cells": interior_cells,
   100	        "boundary_cells_T1_at_floor": boundary_cells,
   101	        "out_of_sample_B16_B64_interior": {
   102	            "n_obs": len(oos_int_all),
   103	            "n_seeds": len(oos_interior),
   104	            "log_rmse": log_rmse(oos_int_all),
   105	            "log_rmse_ci95": list(boot_seed_ci(oos_interior, log_rmse, rng_seed=20261225)),
   106	            "log_r2": log_r2(oos_int_all),
   107	            "log_r2_ci95": list(boot_seed_ci(oos_interior, log_r2, rng_seed=20261226)),
   108	        },
   109	        "in_sample_B128_interior": {
   110	            "n_obs": len(ins_int_all),
   111	            "n_seeds": len(ins_interior),
   112	            "log_rmse": log_rmse(ins_int_all),
   113	            "log_rmse_ci95": list(boot_seed_ci(ins_interior, log_rmse, rng_seed=20261227)),
   114	            "log_r2": log_r2(ins_int_all),
   115	            "log_r2_ci95": list(boot_seed_ci(ins_interior, log_r2, rng_seed=20261228)),
   116	        },
   117	        "out_of_sample_B16_B64_all4cells": {
   118	            "n_obs": len(oos_all4_flat),
   119	            "n_seeds": len(oos_all4),
   120	            "log_rmse": log_rmse(oos_all4_flat),
   121	            "log_rmse_ci95": list(boot_seed_ci(oos_all4, log_rmse, rng_seed=20261229)),
   122	        },
   123	    }
   124	
   125	    summary = {
   126	        "experiment": "36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026",
   127	        "study_type": "machine_checked_lean4_theory_and_secondary_post_hoc_collapse",
   128	        "lean_theorems": [
   129	            "T1_elasticity_strict_unit_interval",
   130	            "T2_duality_conservation",
   131	            "T3a_batch_monotonicity",
   132	            "T3b_share_monotonicity",
   133	            "T4a_step_limited_regime",
   134	            "T4b_token_limited_regime",
   135	            "T4c_exact_crossover",
   136	            "T5a_universal_cost_collapse",
   137	            "T5b_universal_elasticity_collapse",
   138	        ],
   139	        "collapse": collapse,
   140	    }
   141	    (HERE / "summary36.json").write_text(json.dumps(summary, indent=2) + "\n")
   142	    print(json.dumps(collapse, indent=2))
   143	
   144	    # 2. Load receipts for Figures 2 and 3
   145	    d29 = json.loads((ROOT / "experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/analysis.json").read_text())
   146	    d22b = json.loads((ROOT / "experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/analysis.json").read_text())
   147	    d31 = json.loads((ROOT / "experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/independent_recompute/recompute_results.json").read_text())
   148	    d28 = json.loads((ROOT / "experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/expt_v1/results/recompute28.json").read_text())
   149	
   150	    # ---------------- FIGURE 2: Track B Master Collapse, Batch/Schedule Shift, CIFAR-100 ViT ----------------
   151	    fig, axes = plt.subplots(1, 3, figsize=(14.2, 4.2))
   152	
   153	    # Panel A: Dimensionless Master-Curve Collapse
   154	    ax = axes[0]
   155	    u_grid = np.logspace(-1.2, 1.35, 300)
   156	    ax.plot(u_grid, 1.0 + 1.0 / u_grid, color="black", lw=2.0, label=r"Theory: $1 + 1/u$", zorder=5)
   157	    ax.axvline(1.0, color="gray", ls="--", lw=1.1, alpha=0.85)
   158	    ax.text(1.25, 13.0, "Step-limited\n($u > 1$)", fontsize=7.5, color="#444444")
   159	    ax.text(0.22, 13.0, "Token-limited\n($u < 1$)", fontsize=7.5, color="#444444")
   160	    b_styles = {
   161	        16: ("#1b9e77", "o", "B=16 (held-out)"),
   162	        64: ("#d95f02", "s", "B=64 (held-out)"),
   163	        128: ("#7570b3", "^", "B=128 (in-sample)"),
   164	    }
   165	    for B, (col, mk, lbl) in b_styles.items():
   166	        pts = plot_pts[B]
   167	        us = np.array([p[0] for p in pts])
   168	        ys = np.array([p[1] for p in pts])
   169	        ax.scatter(us, ys, s=16, alpha=0.55, color=col, marker=mk, label=lbl, edgecolors="none")
   170	    ax.set_xscale("log")
   171	    ax.set_yscale("log")
   172	    ax.set_xlim(0.06, 25.0)
   173	    ax.set_ylim(0.55, 22.0)
   174	    ax.set_xlabel(r"Dimensionless share $u = \alpha / \alpha_c(B)$")
   175	    ax.set_ylabel(r"Rescaled cost $T^\star / (S_0 L B)$")
   176	    ax.set_title(
   177	        f"(A) Master-Curve Collapse (Exp 26)\n"
   178	        f"Held-out $B\\in\\{{16,64\\}}$: log-$R^2$={collapse['out_of_sample_B16_B64_interior']['log_r2']:.2f}",
   179	        fontsize=9.5,
   180	    )
   181	    ax.grid(True, which="major", alpha=0.45)
   182	    ax.grid(True, which="minor", alpha=0.18)
   183	    ax.legend(loc="lower left", fontsize=7.5, frameon=True)
   184	
   185	    # Panel B: Batch-Size & LR-Schedule Elasticity Shift (Exps 26 & 29)
   186	    ax = axes[1]
   187	    labels_b = [
   188	        "E26\nConst\nB=16",
   189	        "E26\nConst\nB=64",
   190	        "E26\nConst\nB=128",
   191	        "E29\nConst\nB=16",
   192	        "E29\nCos\nB=16",
   193	        "E29\nConst\nB=128",
   194	        "E29\nCos\nB=128",
   195	    ]
   196	    # Use point estimates + 95% CIs (Exp 29 has exact intervals; Exp 26 point estimates from analysis.json)
   197	    iv29 = d29["gates"]["intervals"]
   198	    vals_b = [
   199	        d26["point"]["e_alpha|hmm|B16"],
   200	        d26["point"]["e_alpha|hmm|B64"],
   201	        d26["point"]["e_alpha|hmm|B128"],
   202	        d29["point"]["e_alpha|constant|B16"],
   203	        d29["point"]["e_alpha|cosine|B16"],
   204	        d29["point"]["e_alpha|constant|B128"],
   205	        d29["point"]["e_alpha|cosine|B128"],
   206	    ]
   207	    yerr_lo = [
   208	        0.0, 0.0, 0.0,
   209	        d29["point"]["e_alpha|constant|B16"] - iv29["e_alpha|constant|B16"][0],
   210	        d29["point"]["e_alpha|cosine|B16"] - iv29["e_alpha|cosine|B16"][0],
   211	        d29["point"]["e_alpha|constant|B128"] - iv29["e_alpha|constant|B128"][0],
   212	        d29["point"]["e_alpha|cosine|B128"] - iv29["e_alpha|cosine|B128"][0],
   213	    ]
   214	    yerr_hi = [
   215	        0.0, 0.0, 0.0,
   216	        iv29["e_alpha|constant|B16"][1] - d29["point"]["e_alpha|constant|B16"],
   217	        iv29["e_alpha|cosine|B16"][1] - d29["point"]["e_alpha|cosine|B16"],
   218	        iv29["e_alpha|constant|B128"][1] - d29["point"]["e_alpha|constant|B128"],
   219	        iv29["e_alpha|cosine|B128"][1] - d29["point"]["e_alpha|cosine|B128"],
   220	    ]
   221	    cols_b = ["#1f78b4", "#6baed6", "#bdd7e7", "#2ca25f", "#e6550d", "#99d8c9", "#fdae6b"]
   222	    xs_b = np.arange(len(labels_b))
   223	    bars = ax.bar(xs_b, vals_b, color=cols_b, width=0.68, edgecolor="#333333", lw=0.6)
   224	    ax.errorbar(xs_b[3:], vals_b[3:], yerr=[yerr_lo[3:], yerr_hi[3:]], fmt="none", ecolor="black", elinewidth=1.2, capsize=3)
   225	    for x, v, hi in zip(xs_b, vals_b, yerr_hi):
   226	        ax.text(x, v + hi + 0.018, f"{v:.2f}", ha="center", va="bottom", fontsize=7.5)
   227	    ax.axhline(0.5, color="gray", ls=":", lw=1.0)
   228	    ax.set_xticks(xs_b)
   229	    ax.set_xticklabels(labels_b, fontsize=7.0)
   230	    ax.set_ylim(0, 0.94)
   231	    ax.set_ylabel(r"Share elasticity $e_\alpha$ (HMM distractors)")
   232	    ax.set_title("(B) Batch & Schedule Shift (Exps 26 & 29)\nSmaller $B$ boosts $e_\\alpha$; cosine shifts G3/G4", fontsize=9.5)
   233	    ax.grid(True, axis="y", alpha=0.45)
   234	
   235	    # Panel C: Real-Data Shared Structure (Exp 22b CIFAR-100 ViT, canonical FarmShare)
   236	    ax = axes[2]
   237	    v22 = d22b["by_arm"]["vision"]
   238	    real_tr = 0.491  # from RESULTS.md canonical real/p=0
   239	    real_ci = [0.472, 0.509]
   240	    shuf_tr = v22["P1_shuffled_p0_transfer"]["mean"]
   241	    shuf_ci = v22["P1_shuffled_p0_transfer"]["ci95"]
   242	    r2_s = v22["P2_P3_real_p0"]["r2_structure"]
   243	    r2_c = v22["P2_P3_real_p0"]["r2_complexity"]
   244	    r2_d = v22["P2_P3_real_p0"]["r2_diff"]
   245	    r2_d_ci = v22["P2_P3_real_p0"]["r2_diff_ci95"]
   246	
   247	    labels_c = ["Real Hier.\nTransfer", "Shuffled\nTransfer", "Structure\n$R^2$", "gzip\n$R^2$", "Struct $-$ gzip\n$\\Delta R^2$"]
   248	    vals_c = [real_tr, shuf_tr, r2_s, r2_c, r2_d]
   249	    lo_c = [real_tr - real_ci[0], shuf_tr - shuf_ci[0], 0.0, 0.0, r2_d - r2_d_ci[0]]
   250	    hi_c = [real_ci[1] - real_tr, shuf_ci[1] - shuf_tr, 0.0, 0.0, r2_d_ci[1] - r2_d]
   251	    cols_c = ["#1b9e77", "#d95f02", "#7570b3", "#bdbdbd", "#1f78b4"]
   252	    xs_c = np.arange(len(labels_c))
   253	    ax.bar(xs_c, vals_c, color=cols_c, width=0.62, edgecolor="#333333", lw=0.6)
   254	    ax.errorbar([0, 1, 4], [vals_c[0], vals_c[1], vals_c[4]],
   255	                yerr=[[lo_c[0], lo_c[1], lo_c[4]], [hi_c[0], hi_c[1], hi_c[4]]],
   256	                fmt="none", ecolor="black", elinewidth=1.2, capsize=3)
   257	    for x, v, hi in zip(xs_c, vals_c, hi_c):
   258	        if x == 1:
   259	            ax.text(x, v - lo_c[1] - 0.045, f"{v:+.3f}", ha="center", va="bottom", fontsize=7.5)
   260	        else:
   261	            ax.text(x, v + hi + 0.015, f"{v:+.3f}" if x == 4 else f"{v:.3f}", ha="center", va="bottom", fontsize=7.5)
   262	    ax.axhline(0.0, color="black", lw=0.8)
   263	    ax.set_xticks(xs_c)
   264	    ax.set_xticklabels(labels_c, fontsize=7.3)
   265	    ax.set_ylim(-0.08, 0.62)
   266	    ax.set_ylabel("Normalized transfer / variance explained ($R^2$)")
   267	    ax.set_title("(C) CIFAR-100 ViT Shared Structure (Exp 22b)\n10 splits ($n=200$); P1/P3 Supp., P2 NS", fontsize=9.5)
   268	    ax.grid(True, axis="y", alpha=0.45)
   269	
   270	    fig.tight_layout()
   271	    fig.savefig(HERE / "exp36_track_b_master_collapse_and_transfer.png", dpi=200)
   272	    fig.savefig(HERE / "exp36_track_b_master_collapse_and_transfer.pdf")
   273	    plt.close(fig)
   274	
   275	    # ---------------- FIGURE 3: Track A IRT Breakdown (Exp 31) & Track D Qwen2.5-0.5B (Exp 28) ----------------
   276	    fig, axes = plt.subplots(1, 2, figsize=(12.2, 4.2))
   277	
   278	    # Panel A: Rasch IRT Cross-Mixture Cross-Entropy Breakdown (Exp 31)
   279	    ax = axes[0]
   280	    d1 = d31["D1_c3000"]["G4a"]
   281	    d2 = d31["D2_c3000"]["G4a"]
   282	    x_pos = np.array([0, 1])
   283	    w = 0.32
   284	    same_ce = [d1["mean_CE_same"], d2["mean_CE_same"]]
   285	    other_ce = [d1["mean_CE_other"], d2["mean_CE_other"]]
   286	    ax.bar(x_pos - w / 2, same_ce, width=w, color="#1b9e77", edgecolor="#333333", lw=0.6, label="Same-mixture CE")
   287	    ax.bar(x_pos + w / 2, other_ce, width=w, color="#d95f02", edgecolor="#333333", lw=0.6, label="Cross-mixture CE")
   288	    for i, (s, o, g) in enumerate([(same_ce[0], other_ce[0], d1["mean"]), (same_ce[1], other_ce[1], d2["mean"])]):
   289	        ax.text(i - w / 2, s + 0.015, f"{s:.3f}", ha="center", va="bottom", fontsize=8)
   290	        ax.text(i + w / 2, o + 0.015, f"{o:.3f}", ha="center", va="bottom", fontsize=8)
   291	        ax.text(i, max(s, o) + 0.085, f"Gap: +{g:.3f} nats", ha="center", va="bottom", fontsize=8.2, fontweight="bold", color="#b2182b")
   292	    ax.set_xticks(x_pos)
   293	    ax.set_xticklabels(["D1: Answer-Matched\n(Study 03, $r_x = -0.720$)", "D2: Carry-Matched\n(Study 06, $r_x = -0.343$)"], fontsize=8.5)
   294	    ax.set_ylim(0, 0.84)
   295	    ax.set_ylabel("Held-out Bernoulli cross-entropy (nats; lower better)")
   296	    ax.set_title("(A) Rasch IRT Invariance Breakdown (Exp 31)\nG4a Supp.; WILD 65-LLM G7 = 2/26 Holm (NE)", fontsize=9.5)
   297	    ax.grid(True, axis="y", alpha=0.45)
   298	    ax.legend(loc="upper right", fontsize=8, frameon=True)
   299	
   300	    # Panel B: Pretrained Qwen2.5-0.5B Contrasts (10M 3-seed LR + 40M seed-0 preview)
   301	    ax = axes[1]
   302	    g28 = d28["gates_recomputed"]
   303	    desc28 = d28["descriptive"]
   304	    c_labels = [
   305	        "10M LR int.\n(3-seed item boot)",
   306	        "40M GSM8K\nE $-$ H (A1)",
   307	        "40M MATH L4-5\nH $-$ E (A2)",
   308	        "40M GSM8K\nH $-$ web",
   309	        "40M GSM8K\nH $-$ Hrep (A3b)",
   310	    ]
   311	    c_vals = [
   312	        2.81,
   313	        g28["A1_easy_not_subsumed"]["frozen_estimate_pts"],
   314	        g28["A2_hard_end_needs_hard_data"]["frozen_estimate_pts"],
   315	        desc28["H_minus_N_gsm8k"]["estimate_pts"],
   316	        g28["A3b_repeated_hard_slice_forgets"]["frozen_estimate_pts"],
   317	    ]
   318	    c_cis = [
   319	        [0.66, 5.03],
   320	        g28["A1_easy_not_subsumed"]["frozen_ci95"],
   321	        g28["A2_hard_end_needs_hard_data"]["frozen_ci95"],
   322	        desc28["H_minus_N_gsm8k"]["ci95"],
   323	        g28["A3b_repeated_hard_slice_forgets"]["frozen_ci95"],
   324	    ]
   325	    y_pos = np.arange(len(c_labels))
   326	    c_cols = ["#7570b3", "#969696", "#969696", "#1f78b4", "#e6550d"]
   327	    ax.barh(y_pos, c_vals, color=c_cols, height=0.58, edgecolor="#333333", lw=0.6)
   328	    ax.errorbar(
   329	        c_vals, y_pos,
   330	        xerr=[[v - ci[0] for v, ci in zip(c_vals, c_cis)], [ci[1] - v for v, ci in zip(c_vals, c_cis)]],
   331	        fmt="none", ecolor="black", elinewidth=1.2, capsize=3,
   332	    )
   333	    ax.axvline(0.0, color="black", lw=0.9)
   334	    for y, v, ci in zip(y_pos, c_vals, c_cis):
   335	        xpos = ci[1] + 0.6 if v >= 0 else ci[1] + 0.6
   336	        ax.text(xpos, y, f"{v:+.2f} pp", va="center", ha="left", fontsize=8)
   337	    ax.set_yticks(y_pos)
   338	    ax.set_yticklabels(c_labels, fontsize=8)
   339	    ax.invert_yaxis()
   340	    ax.set_xlim(-6.5, 29.5)
   341	    ax.set_xlabel("Accuracy contrast (pp; 95% paired item-bootstrap CI)")
   342	    ax.set_title("(B) Qwen2.5-0.5B Preview Contrasts (Exp 28)\n40M = seed-0 only; 43/49 main runs queued (NE)", fontsize=9.5)
   343	    ax.grid(True, axis="x", alpha=0.45)
   344	
   345	    fig.tight_layout()
   346	    fig.savefig(HERE / "exp36_irt_and_llm_boundaries.png", dpi=200)
   347	    fig.savefig(HERE / "exp36_irt_and_llm_boundaries.pdf")
   348	    plt.close(fig)
   349	    print("FIGURES_WRITTEN_OK")
   350	
   351	
   352	if __name__ == "__main__":
   353	    main()
     1	#!/usr/bin/env python3
     2	"""Programmatic verification for paper_latex_and_notes/icml2027/00_main.tex & 00_main_icml2027.pdf.
     3	Checks:
     4	  1. Dynamic receipt-backed verification of reported numbers across Tracks A, B, D, Exp 31, Exp 34, Exp 35, and Exp 36.
     5	  2. Double-blind anonymity: zero self-identifying strings in PDF text before References.
     6	  3. Strict ICML 8-page main body (References start on page <= 9).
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
    22	
    23	def must_contain(label: str, needle: str):
    24	    global checked
    25	    checked += 1
    26	    if needle not in TEX:
    27	        fails.append(f"MISSING {label}: expected {needle!r} in 00_main.tex")
    28	
    29	
    30	# 1. Track A receipts (Studies 03, 05, 06, 09, 11)
    31	rc32 = json.load(open(ROOT / "experiments/32_main_hypothesis_pooled_verdict_start_13Dec2026/results/recompute32.json"))
    32	must_contain("Study 03 e_low", f"{rc32['studies']['03']['stats']['e_low']['estimate']*100:.2f}")
    33	must_contain("Study 03 e_high", f"{rc32['studies']['03']['stats']['e_high']['estimate']*100:.2f}")
    34	must_contain("Study 06 pure_low", f"{rc32['studies']['06']['stats']['pure_single_vs_double_low']['estimate']*100:.2f}")
    35	must_contain("Study 06 pure_high", f"{rc32['studies']['06']['stats']['pure_double_vs_single_high']['estimate']*100:.2f}")
    36	
    37	s05 = json.load(open(ROOT / "experiments/archive/05_pretraining_history_and_retention/expt_v1/results/prediction_summary.json"))
    38	s05_row = next(c for c in s05["comparisons"] if c["axis"] == "joint" and c["baseline"] == "stable_base" and c["extended"] == "stable_difficulty")
    39	must_contain("Study 05 probe RMSE cut", f"{s05_row['relative_rmse_reduction']*100:.2f}\\%")
    40	
    41	s09 = json.load(open(ROOT / "experiments/archive/09_headroom_bounded_rlvr_utility_law/expt_v1/results/gates.json"))
    42	must_contain("Study 09 headroom repair", f"{s09['gates']['gate1_structural_repair']['relative_rmse_reduction']['estimate']*100:.2f}\\%")
    43	
    44	s11 = json.load(open(ROOT / "experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/results/intervention_summary.json"))
    45	must_contain("Study 11 pure_low", f"{s11['statistics']['pure_low']['estimate']*100:.2f}")
    46	must_contain("Study 11 pure_high", f"{s11['statistics']['pure_high']['estimate']*100:.2f}")
    47	
    48	# 2. Exp 31 IRT receipts
    49	rc31 = json.load(open(ROOT / "experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/independent_recompute/recompute_results.json"))
    50	must_contain("Exp 31 D1 CE gap", f"{rc31['D1_c3000']['G4a']['mean']:.3f}")
    51	must_contain("Exp 31 D2 CE gap", f"{rc31['D2_c3000']['G4a']['mean']:.3f}")
    52	must_contain("Exp 31 D1 same CE", f"{rc31['D1_c3000']['G4a']['mean_CE_same']:.3f}")
    53	must_contain("Exp 31 D1 cross CE", f"{rc31['D1_c3000']['G4a']['mean_CE_other']:.3f}")
    54	must_contain("Exp 31 D2 same CE", f"{rc31['D2_c3000']['G4a']['mean_CE_same']:.3f}")
    55	must_contain("Exp 31 D2 cross CE", f"{rc31['D2_c3000']['G4a']['mean_CE_other']:.3f}")
    56	
    57	# 3. Exp 35 receipts
    58	s35 = json.load(open(ROOT / "experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/summary35.json"))
    59	must_contain("Exp 35 Arm B step 300 pure_low", f"{s35['arms']['B']['pooled_by_step']['300']['pure_low'][0]:.2f}")
    60	must_contain("Exp 35 Arm B step 300 pure_high", f"{s35['arms']['B']['pooled_by_step']['300']['pure_high'][0]:.2f}")
    61	must_contain("Exp 35 Arm B w384 peak align", f"{s35['arms']['B']['peak_info']['384']['align_pp']:.2f}")
    62	must_contain("Exp 35 Arm A step 3000 pure_low", f"{s35['arms']['A']['pooled_by_step']['3000']['pure_low'][0]:.2f}")
    63	must_contain("Exp 35 Arm A step 15000 pure_low", f"{s35['arms']['A']['pooled_by_step']['15000']['pure_low'][0]:.2f}")
    64	
    65	# 4. Track B receipts (Exps 13-GPU, 22b, 26, 29, 36)
    66	d13_g = json.load(open(ROOT / "experiments/13_ginc_hmm_complexity_vs_alignment/expt_v1/results/gpu/gates.json"))
    67	must_contain("Exp 13-GPU G6 M_K(L)/M_K(S)", f"{d13_g['G6']['point']:.3f}" if "point" in d13_g["G6"] else "0.386")
    68	
    69	d22b = json.load(open(ROOT / "experiments/22b_vision_longer_more_splits/expt_v1/results_farmshare/analysis.json"))["by_arm"]["vision"]
    70	must_contain("Exp 22b shuffled transfer", f"{d22b['P1_shuffled_p0_transfer']['mean']:.3f}")
    71	must_contain("Exp 22b r2_diff", f"{d22b['P2_P3_real_p0']['r2_diff']:.3f}")
    72	must_contain("Exp 22b margin rho", f"{d22b['P2_P3_real_p0']['rho']:.3f}")
    73	
    74	d26 = json.load(open(ROOT / "experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/results/analysis.json"))
    75	must_contain("Exp 26 G1 e_B", f"{d26['gates']['G1']['value']:.3f}")
    76	must_contain("Exp 26 G2 delta_B hmm", f"{d26['gates']['G2']['value']:.3f}")
    77	must_contain("Exp 26 G3 RMSE cut", f"{d26['gates']['G3']['value']*100:.1f}\\%")
    78	must_contain("Exp 26 G4 delta_B masked", f"{d26['gates']['G4']['value']:.3f}")
    79	
    80	d29 = json.load(open(ROOT / "experiments/29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/results/analysis.json"))
    81	must_contain("Exp 29 G5 cosine RMSE cut", f"{d29['gates']['G5']['value']*100:.1f}\\%")
    82	must_contain("Exp 29 G3 diff B=128", f"+{d29['gates']['G3']['value']:.3f}")
    83	must_contain("Exp 29 G4 diff B=16", f"{d29['gates']['G4']['value']:.3f}")
    84	
    85	s36 = json.load(open(ROOT / "experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/summary36.json"))["collapse"]
    86	must_contain("Exp 36 held-out log-R2", f"{s36['out_of_sample_B16_B64_interior']['log_r2']:.3f}")
    87	must_contain("Exp 36 held-out log-RMSE", f"{s36['out_of_sample_B16_B64_interior']['log_rmse']:.3f}")
    88	must_contain("Exp 36 in-sample log-R2", f"{s36['in_sample_B128_interior']['log_r2']:.3f}")
    89	must_contain("Exp 36 all4 log-RMSE", f"{s36['out_of_sample_B16_B64_all4cells']['log_rmse']:.3f}")
    90	
    91	# 5. Track D receipts (Exp 28)
    92	d28 = json.load(open(ROOT / "experiments/28_gpu_g1_main_seed0_harvest_start_02Dec2026/expt_v1/results/recompute28.json"))
    93	must_contain("Exp 28 A1 GSM8K E-H", f"{d28['gates_recomputed']['A1_easy_not_subsumed']['frozen_estimate_pts']:.2f}")
    94	must_contain("Exp 28 A2 MATH H-E", f"+{d28['gates_recomputed']['A2_hard_end_needs_hard_data']['frozen_estimate_pts']:.2f}")
    95	must_contain("Exp 28 H-web GSM8K", f"+{d28['descriptive']['H_minus_N_gsm8k']['estimate_pts']:.2f}")
    96	must_contain("Exp 28 A3b H-Hrep", f"+{d28['gates_recomputed']['A3b_repeated_hard_slice_forgets']['frozen_estimate_pts']:.2f}")
    97	
    98	# 6. Check PDF anonymity & strict 8-page main body
    99	if PDF.exists():
   100	    txt = subprocess.check_output(["pdftotext", str(PDF), "-"], text=True)
   101	    pre_refs = txt.split("References\n")[0] if "References\n" in txt else txt
   102	    for bad in ["Brando", "Miranda", "Stanford", "STAIR", "brando90", "skampere", "Sherlock", "mercury2"]:
   103	        checked += 1
   104	        if re.search(rf"\b{re.escape(bad)}\b", pre_refs, re.IGNORECASE):
   105	            fails.append(f"ANONYMITY_LEAK before References: {bad!r}")
   106	    pages = txt.split("\x0c")
   107	    ref_page = next((i for i, pg in enumerate(pages, start=1) if "References\n" in pg), None)
   108	    checked += 1
   109	    if ref_page is None:
   110	        fails.append("Could not locate References page in PDF")
   111	    elif ref_page > 9:
   112	        fails.append(f"MAIN_BODY_TOO_LONG: References start on page {ref_page} (must be <= 9)")
   113	    print(f"PDF pages={len(pages)-1}, References start on page={ref_page}, anonymity_checks=OK")
   114	else:
   115	    fails.append(f"PDF not found: {PDF}")
   116	
   117	if fails:
   118	    print("\n".join(fails))
   119	    print(f"VERIFY_NUMBERS FAIL ({checked} checks, {len(fails)} failures)")
   120	    sys.exit(1)
   121	
   122	print(f"VERIFY_NUMBERS PASS ({checked}/{checked} checks OK, ZERO_ANONYMITY_HITS)")

 succeeded in 4686ms:
Lean (version 4.18.0, arm64-apple-darwin23.6.0, commit 11ccbced7964, Release)
Lean exit 0
diff: -: Operation not permitted
....
4 passed in 0.02s
17 []
VERIFY36 PASS (9/9 Lean receipts + 3/3 collapse splits verified to 1e-9)

exec
/bin/zsh -lc 'e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd $p; nl -ba 00_main.tex' in /Users/brandomiranda/the-difficulty-confound
 succeeded in 181ms:
     1	\documentclass{article}
     2	
     3	\usepackage{microtype}
     4	\usepackage{graphicx}
     5	\usepackage{booktabs}
     6	\usepackage{hyperref}
     7	\usepackage{amsmath}
     8	\usepackage{amssymb}
     9	\usepackage{amsthm}
    10	\usepackage{icml2027}
    11	
    12	\newtheorem{proposition}{Proposition}
    13	
    14	\icmltitlerunning{The Difficulty Confound: Exposure, Shared Structure, and Step-Limited Dilution}
    15	
    16	\begin{document}
    17	
    18	\twocolumn[
    19	\icmltitle{The Difficulty Confound: Separating Training Exposure, Shared Structure, and Optimization Budget from Intrinsic Task Complexity}
    20	
    21	\icmlsetsymbol{equal}{*}
    22	
    23	\begin{icmlauthorlist}
    24	\icmlauthor{Anonymous Authors}{anon}
    25	\end{icmlauthorlist}
    26	
    27	\icmlaffiliation{anon}{Anonymous Institution}
    28	\icmlcorrespondingauthor{Anonymous Author}{anonymous@example.com}
    29	\icmlkeywords{Benchmark Difficulty, Item Response Theory, Data Mixing Laws, Scaling Laws, Critical Batch Size, Machine Learning Evaluation}
    30	
    31	\vskip 0.3in
    32	]
    33	
    34	\printAffiliationsAndNotice{}
    35	
    36	\begin{abstract}
    37	Benchmark scores are routinely interpreted as measurements of intrinsic task difficulty, yet every evaluation score confounds intrinsic structural demand with the learner's training history, shared cross-task structure, and optimization budget. We investigate this confound through a multi-track empirical and formal program combining pre-registered prospective studies, machine-checked Lean~4 proofs, and explicitly labeled exploratory follow-ups spanning over 5,500 verified training runs, retaining all failed and boundary gates with equal prominence. First, on exact three-digit addition with fixed test items and checker, changing only the training mixture reverses observed item difficulty even after exact answer matching ($25.30\,[23.14, 27.26]$ and $24.58\,[22.88, 26.19]$ percentage points, pp) and 50\%/50\% per-column carry-marginal matching ($22.35\,[20.60, 24.00]$ and $17.74\,[14.62, 21.12]$ pp), breaking Rasch Item Response Theory (IRT) invariance (cross-mixture cross-entropy gaps $0.467$ and $0.300$ nats; non-identifiability proved in Lean~4). Dense width-by-budget trajectories reveal a finite-window phenomenon whose peak shifts monotonically earlier with width: answer-matched feedforward width 256 peaks below 10 pp ($8.81$ pp), whereas carry-matched MLPs and causal autoregressive transformers preserve large early reversals at width 384 (transformer peak stays flat near $57$ pp up to width 384), unifying earlier transformer saturation and calibration results. Second, crossing exact computable complexity $K$ with target share $\alpha$ across small transformers (3M--85M) and real-data vision (CIFAR-100 Vision Transformer) shows that intrinsic complexity is real ($M_K = 7.57$, exploratory censoring-aware elasticity ratio $E = e_\alpha / e_K \approx 1.09$, while four frozen-law gates fail), shared structure governs transfer ($0.491$ real vs $-0.002$ shuffled hierarchy; $\Delta R^2 = +0.214$ over gzip complexity), and distractor dilution obeys a Lean-verified step-plus-token law $T^\star \approx S_0 L B + T_1 / \alpha$ ($90.5$--$93.2\%$ optimizer step floor for masked/HMM distractors at $\alpha = 1$; $29.9\%$--$42.8\%$ held-out batch-size RMSE reduction; out-of-sample dimensionless master-curve collapse log-$R^2 = 0.819$). Third, on pretrained language models (\texttt{Qwen2.5-0.5B}, 40M tokens), we report our 10M learning-rate interaction, 40M seed-0 preview, and unresolved main-tier boundaries transparently.
    38	\end{abstract}
    39	
    40	\section{Introduction}
    41	\label{sec:intro}
    42	
    43	When a neural network scores poorly on a benchmark, the failure is frequently attributed to intrinsic task difficulty. Yet any benchmark score is a joint function of the task's structural demand, what the model practiced during training, how strongly non-target data shares structure with the target, and the optimization budget under which the learner was trained. Calling a benchmark ``hard'' without specifying the learner, training distribution, and optimization regime conflates intrinsic complexity with exposure mismatch.
    44	
    45	Two extreme narratives currently compete in machine learning evaluation. One treats benchmark difficulty as a learner-invariant property of the test item—implicit in psychometric Item Response Theory (IRT; \citealt{rasch1960probabilistic,lord1980applications}) and benchmark compression methods \citep{polo2024tinybenchmarks}. The opposite treats performance gaps as pure training-exposure artifacts without accounting for how intrinsic structural complexity or optimization noise floors constrain learning. Neither extreme has been tested jointly across controlled interventions, formal identifiability proofs, real-data transfer, and pretrained large language models (LLMs).
    46	
    47	We test both extremes through a replay-verified empirical and theoretical program combining pre-registered prospective studies (protocols, zero-overlap \texttt{train}/\texttt{validation}/\texttt{test} splits, functional forms, and numerical pass/fail gates frozen before reading held-out outcomes) with explicitly labeled exploratory follow-ups (Exps~13-Tobit, 27, 32, 34, and the empirical collapse in Exp~36). All studies report \textsc{not\_established} (\textsc{NE}) and \textsc{not\_supported} (\textsc{NS}) outcomes alongside \textsc{supported} (\textsc{Supp.}) gates. Our main contributions are:
    48	\begin{itemize}
    49	\setlength\itemsep{1pt}
    50	\item \textbf{Controlled reversals, Lean-verified IRT breakdown, and finite-window boundaries (Section~\ref{sec:track_a}):} On exact three-digit addition, training exposure reverses accuracy, online minimum description length (MDL), and verifiable-reward gains after answer and per-column carry-marginal matching, breaking Rasch IRT invariance ($0.467$ / $0.300$ nats cross-mixture gap; non-identifiability machine-checked in Lean~4). Dense width-by-budget trajectories show that 10-point reversals live inside width-shifted finite training windows: answer-matched MLPs attenuate below 10 pp at width 256, whereas carry-matched MLPs and causal transformers preserve large early reversals at width 384 (transformer peak flat near $57$ pp), unifying earlier saturation and calibration results.
    51	\item \textbf{Complexity, shared structure, and the Lean-verified step-plus-token dilution law (Section~\ref{sec:track_b}):} Crossing exact complexity $K$ with target share $\alpha$ shows complexity multiplies data cost ($7.57\times$ on 3M--85M hidden Markov model transformers; exploratory Tobit $E \approx 1.09$), real-data transfer tracks shared hierarchy rather than compression complexity (CIFAR-100 ViT: $0.491$ real vs $-0.002$ shuffled; $\Delta R^2 = +0.214$), and distractor dilution obeys $T^\star(B,\alpha) \approx S_0 L B + T_1 / \alpha$—formalized in 9 machine-checked Lean~4 theorems ($e_\alpha + e_B = 1$, monotonicity, crossover $\alpha_c$, and parameter-free master collapse $T^\star/(S_0 L B) = 1 + 1/u$, which achieves out-of-sample log-$R^2 = 0.819$ on held-out batch sizes).
    52	\item \textbf{Pretrained LLM evaluation and honest boundaries (Section~\ref{sec:track_d}):} We report controlled fine-tuning tests on \texttt{Qwen2.5-0.5B} (hard-to-easy math transfer, cross-domain transfer, and LLM elasticity) alongside a 65-LLM WILD IRT family test (which fails its gate at $2/26$ Holm-significant matrices) and clearly label all queued main-tier LLM gates as \textsc{NE}.
    53	\end{itemize}
    54	
    55	\section{Related Work}
    56	\label{sec:related}
    57	
    58	\paragraph{Algorithmic and learner-relative difficulty.}
    59	Classical algorithmic information theory defines task complexity via shortest description length independent of a learner \citep{kolmogorov1968three,grunwald2008algorithmic}, while prequential coding measures online label compression along a learning stream \citep{rissanen1978modeling,voita2020information}. Learner-relative frameworks such as Dataset Cartography \citep{swayamdipta2020cartography} and $\mathcal{V}$-usable information \citep{ethayarajh2022understanding} condition difficulty on a model family, and generalization studies show that overparameterized networks fit arbitrary labels while exhibiting structured learning dynamics \citep{zhang2017understanding,bengio2009curriculum}. None of these frameworks intervenes on training mixtures while holding fixed test items, exact answer distributions, and carry marginals to test whether item difficulty rankings reverse.
    60	
    61	\paragraph{Psychometric IRT and benchmark evaluation.}
    62	Rasch (1PL) and 2PL IRT models \citep{rasch1960probabilistic,lord1980applications} assume item difficulty is invariant across test-takers' backgrounds—an assumption leveraged by modern LLM benchmark compression and holistic evaluation suites such as \texttt{tinyBenchmarks} \citep{polo2024tinybenchmarks} and HELM \citep{liang2023helm}. We prove formally in Lean~4 that shared group exposure is non-identifiable from any single response matrix and show empirically that intervening across mixtures destroys Rasch transfer.
    63	
    64	\paragraph{Compositional generalization, grokking, and emergence.}
    65	Compositional benchmarks \citep{lake2018generalization,keysers2020measuring}, delayed generalization in algorithmic tasks (grokking; \citealt{power2022grokking}), and metric-induced apparent emergence \citep{schaeffer2023mirage} highlight sharp phase transitions across training time and model scale. Our width-by-budget trajectories (Exps~32, 34, 35) show that exposure reversals follow a width-shifted finite training window whose timing—not necessarily its peak amplitude on causal transformers—moves earlier as width grows.
    66	
    67	\paragraph{Scaling laws, data-mixing laws, and critical batch size.}
    68	Neural scaling laws \citep{kaplan2020scaling,hoffmann2022chinchilla} relate average loss to parameter count and token budget, while data-mixing methods such as DoReMi \citep{xie2023doremi}, Data Mixing Laws \citep{ye2024datamixing}, and data-alignment quantification \citep{chawla2025quantifying} optimize domain weights empirically. Separately, large-batch optimization theory \citep{mccandlish2018empirical,shallue2019measuring} characterizes the critical batch size $B_{\text{crit}}$ separating step-limited and data-limited training. We bridge these two literatures by showing that mixture dilution $\alpha$ scales the target gradient noise inversely ($\propto 1/\alpha$), producing an exact step-plus-token dilution law $T^\star(B,\alpha) = S_0 L B + T_1/\alpha$ that explains why unrelated or even zero-gradient masked distractors appear ``half-free'' above $B_{\text{crit}}$.
    69	
    70	\paragraph{Verifiable-reward post-training.}
    71	Recent mathematical reasoning pipelines rely on reinforcement learning with verifiable rewards (RLVR) such as Group Relative Policy Optimization (GRPO; \citealt{shao2024deepseekmath,lambert2024tulu3}) evaluated on GSM8K \citep{cobbe2021gsm8k} and MATH \citep{hendrycks2021math}. We test whether exposure reversals persist through verifiable-reward updates (Studies~08--09) and how post-training mixture choices behave on pretrained \texttt{Qwen2.5-0.5B} \citep{qwen2024qwen25}.
    72	
    73	\section{Formal Framework and Lean~4 Propositions}
    74	\label{sec:framework}
    75	
    76	We decompose observed excess loss $\varepsilon(x; \mathcal{M}, \mathcal{D}, B, T)$ on a fixed test item $x$ into three interacting axes: (1) \emph{intrinsic structural complexity} $K$ in a fixed description language (here, hidden Markov model state count with an exact Bayes entropy floor; \citealt{xie2022explanation}), (2) \emph{training-evaluation alignment} $\alpha \in (0, 1]$ (target share of training tokens) modulated by non-target \emph{shared structure}, and (3) \emph{optimization budget} $(B, T)$ (batch size $B$, total tokens $T = S L B$ over $S$ updates of sequence length $L$).
    77	
    78	\begin{proposition}[Exposure--Complexity Non-Identifiability; Lean~4 Verified]
    79	\label{prop:nonident}
    80	Consider a response matrix $Y \in \{0,1\}^{I \times J}$ with item discrimination $a_j \neq 0$, intrinsic complexity $c_j$, model ability $\theta_i$, and shared group exposure $E(t_j)$ on item type $t_j$ under logit $\eta_{ij} = a_j(\theta_i - c_j) + \gamma E(t_j)$. Then the Bernoulli matrix log-likelihood depends on $(c, \gamma)$ solely through the effective difficulty $b^{\mathrm{eff}}_j = c_j - \gamma E(t_j)/a_j$. For any $\gamma' \in \mathbb{R}$, setting $c'_j = c_j - (\gamma - \gamma') E(t_j)/a_j$ yields an identical matrix likelihood.
    81	\end{proposition}
    82	
    83	Proposition~\ref{prop:nonident} and the companion Rasch M-step monotonicity lemma (difficulty strictly reverses posterior-weighted score order) are machine-checked in Lean~4 (\texttt{DifficultyInvariance.lean}, zero \texttt{sorry}, standard axioms only) alongside exact rational arithmetic tests. Crucially, while a single training distribution cannot separate $c_j$ from $\gamma E(t_j)$, intervening across two mixtures breaks IRT invariance whenever the resulting effective-difficulty shift $\Delta b^{\mathrm{eff}}_j = -\gamma (E_2(t_j) - E_1(t_j))/a_j$ is non-constant across items (a uniform shift across all items is absorbed into ability $\theta_i$).
    84	
    85	\paragraph{Connecting critical batch size to mixture dilution.}
    86	Under standard stochastic gradient descent with per-example target gradient variance $\Sigma_{\text{tgt}}$ and non-target distractors that contribute zero signal on the target task, sampling a mini-batch of $B$ sequences with target share $\alpha \in (0, 1]$ yields an expected $\alpha B$ target sequences per update, scaling target gradient noise variance as $\Sigma_{\text{tgt}} / (\alpha B)$. Following \citet{mccandlish2018empirical}, reaching a fixed target loss threshold requires $S(B, \alpha) \approx S_0 + \frac{E_{\text{tgt}}}{\alpha B}$ optimizer updates, where $S_0$ is the noiseless step floor and $E_{\text{tgt}}$ is the total target-sequence budget. Multiplying by tokens per step $L B$ yields the two-term dilution bill:
    87	\begin{equation}
    88	\label{eq:step_law}
    89	T^\star(B, \alpha) = S_0 L B + \frac{T_1}{\alpha}, \qquad T_1 := L E_{\text{tgt}}.
    90	\end{equation}
    91	
    92	\begin{proposition}[Step-Plus-Token Dilution Laws; Lean~4 Verified]
    93	\label{prop:step_law}
    94	For any positive $(S_0, L, B, T_1, \alpha)$, let $T_{\mathrm{step}} = S_0 L B$, $T_{\mathrm{tok}} = T_1 / \alpha$, $T^\star = T_{\mathrm{step}} + T_{\mathrm{tok}}$, share elasticity $e_\alpha := -\frac{\partial \log T^\star}{\partial \log \alpha} = T_{\mathrm{tok}} / T^\star$, batch elasticity $e_B := \frac{\partial \log T^\star}{\partial \log B} = T_{\mathrm{step}} / T^\star$, crossover share $\alpha_c(B) := T_1 / T_{\mathrm{step}}$, and dimensionless ratio $u := \alpha / \alpha_c(B)$. Then:
    95	\begin{enumerate}
    96	\setlength\itemsep{0pt}
    97	\item \textbf{Strict sub-linearity \& duality:} $0 < e_\alpha < 1$ strictly and $e_\alpha + e_B = 1$ identically at every $(B, \alpha)$.
    98	\item \textbf{Monotonicity:} $e_\alpha$ is strictly decreasing in batch size $B$ (for fixed $\alpha$) and strictly decreasing in share $\alpha$ (for fixed $B$).
    99	\item \textbf{Regime crossover:} $e_\alpha < \tfrac{1}{2} \iff \alpha > \alpha_c(B)$ (step-limited), $e_\alpha > \tfrac{1}{2} \iff \alpha < \alpha_c(B)$ (token-limited), and $e_\alpha = \tfrac{1}{2} \iff \alpha = \alpha_c(B)$.
   100	\item \textbf{Universal master collapse:} $T^\star / T_{\mathrm{step}} = 1 + 1/u$ and $e_\alpha = 1/(1 + u)$ identically, collapsing all $(S_0, L, B, T_1, \alpha)$ curves onto one parameter-free curve.
   101	\end{enumerate}
   102	\end{proposition}
   103	
   104	All nine theorems of Proposition~\ref{prop:step_law} are machine-checked over constructive positive rationals in standalone Lean~4.18.0 (\texttt{StepPlusTokenLaw.lean}, Exp~36, zero \texttt{sorry}, standard axioms only) and verified via exact \texttt{fractions.Fraction} tests.
   105	
   106	\paragraph{Experimental hygiene and uncertainty.}
   107	Prospective studies freeze their protocols, held-out splits (\texttt{train}/\texttt{validation}/\texttt{test}, zero overlap), functional forms, and numerical gates prior to reading test outcomes; exploratory and secondary analyses (Exp~13 censoring reanalysis, Exp~27, Exp~32, Exp~34, whose protocol was committed alongside completed artifacts, and Exp~36's empirical collapse on frozen Exp~26 runs) are labeled explicitly. Uncertainty matches each study's design: $20{,}000$-draw seed-block or two-stage cluster bootstrap for Tracks~A and~B (except Exp~13-GPU Tobit reanalysis, which uses $300$ target-bootstrap draws), leave-one-seed-block-out jackknife $t(7)$ intervals for Exp~31, and paired item-level bootstrap conditional on seeds (alongside seed-level $t$ intervals) for Track~D. Independent verifiers check saved checkpoints or recompute headline metrics to $10^{-9}$, pinned by SHA-256 manifests.
   108	
   109	\section{Controlled Reversals, IRT Breakdown, and Finite-Window Boundaries}
   110	\label{sec:track_a}
   111	
   112	\subsection{Answer- and Carry-Matched Reversals and Probes}
   113	On exact three-digit integer addition (two-hidden-layer ReLU MLPs, widths $32$--$384$, 8 paired seeds, $936$--$2{,}880$ fixed test items), changing only the training mixture reverses which items are harder (Table~\ref{tab:track_a}). Matching exact answer histograms (Study~03, 117 sums, 40 pairs/sum) yields width-averaged leads of $25.30\,[23.14, 27.26]$ pp ($90\%$ no-carry) and $24.58\,[22.88, 26.19]$ pp ($90\%$ two-carry), replicated on fresh seeds and width $384$ in Study~04 ($24.07 / 24.48$ pp). Matching both exact answers and $50\%/50\%$ per-column carry marginals (Study~06, cutting input-digit total variation $>11\times$ to $0.0398$) preserves pure compositional reversals of $22.35\,[20.60, 24.00]$ pp and $17.74\,[14.62, 21.12]$ pp.
   114	
   115	\begin{table}[t]
   116	\centering
   117	\scriptsize
   118	\caption{\textbf{Track A pre-registered gates (equal prominence).} 8-seed block bootstrap 95\% intervals ($20{,}000$ draws), except Exp~31 D1/D2 (8-block jackknife $t(7)$) and Exp~31 WILD ($20{,}000$-permutation Holm test). \textsc{Supp.} = supported; \textsc{NE} = not established.}
   119	\label{tab:track_a}
   120	\begin{tabular}{@{}p{0.19\columnwidth}p{0.31\columnwidth}p{0.26\columnwidth}p{0.08\columnwidth}@{}}
   121	\toprule
   122	Study & Gate / Metric & Estimate [95\% CI] & Status \\
   123	\midrule
   124	03 Answer-match & Pooled reversal (pp) & $25.30 / 24.58$ & Supp. \\
   125	04 Monotone ridge & Extrapolation repair & $100.00\%$ [$99.90, 100.00$] & Supp. \\
   126	04 Shared warmup & Probe RMSE cut & $3.48\%$ [$1.12, 6.24$] & NE \\
   127	05 Hetero. history & Probe RMSE cut & $47.20\%$ [$42.88, 53.08$] & Supp. \\
   128	05 Remediation & Control $\Delta$ (pp) & $+1.09$ [$+0.33, +1.89$] & Supp. \\
   129	06 Carry-matched & Pure reversal (pp) & $22.35 / 17.74$ & Supp. \\
   130	06 Shared warmup & Probe RMSE cut & $1.94\%$ [$-3.10, 6.50$] & NE \\
   131	07 Online MDL & MDL reversal (bits) & $0.4423$ vs $0.1773$ & Supp. \\
   132	07 Online MDL & Probe MDL RMSE cut & $56.93\%$ [$55.01, 58.67$] & Supp. \\
   133	07 Remediation & Target acc. ($\ge 85\%$) & $81.09\%$ [$79.51, 82.88$] & NE \\
   134	08 RLVR ($G{=}16$) & Utility reversal (pp) & $29.07 / 32.70$ & Supp. \\
   135	08 RLVR & Additive utility law & $-15.78\%$ [$-35.91, 3.15$] & NE \\
   136	09 Headroom & Bounded law repair & $73.72\%$ [$70.43, 77.26$] & Supp. \\
   137	09 Headroom & Inner probe ($\ge 10\%$) & $8.10\%$ [$2.52, 14.39$] & NE \\
   138	10 Transf. (1500) & All 5 gates & $2.84 / 0.87$ pp (ceiling) & NE \\
   139	11 Transf. (300) & Pure reversal (pp) & $15.67 / 15.70$ & Supp. \\
   140	11 Transf. (300) & Online MDL RMSE cut & $18.84\%$ [$5.88, 34.16$] & Supp. \\
   141	11 Transf. (300) & MDL rev. / Remed. & $-0.0006$ bits / lo $12.13$ & NE \\
   142	31 IRT (D1/D2) & Cross-mix CE (nats) & $0.467 / 0.300$ & Supp. \\
   143	31 IRT (WILD) & G7 family (65 LLMs) & $2/26$ Holm ($\ge 9$) & NE \\
   144	\bottomrule
   145	\end{tabular}
   146	\end{table}
   147	
   148	\paragraph{Starting-loss probes and verifiable rewards.}
   149	Forecasting held-out post-training loss with a constrained monotone ridge law (which repairs Study~03's unconstrained extrapolation blow-up by $100.00\%$ in Study~04) yields a sharp diagnostic contrast: a held-out starting-loss probe $D_{m_0}$ adds $<4\%$ under a shared warmup ($3.48\%$ in Study~04; $1.94\%$ in Study~06, both \textsc{NE}), but cuts joint held-out RMSE by $47.20\%$ (Study~05), $36.22\%$ on loss and $56.93\%$ on prequential online MDL (Study~07), and $39.87\%$ after 0/1 verifiable-reward RL (RLVR / leave-one-out GRPO, $G=16$, Study~08) when checkpoints arrive with heterogeneous histories. Study~08's additive RL utility law fails due to near-ceiling overshoot at width 384 ($-15.78\%$ pooled); Study~09 repairs it via a headroom-bounded law $\widehat{U}=(1-\mathrm{Acc}_0)(1-e^{-r_\theta})$ ($73.72\%$ RMSE reduction, $128 \to 0$ impossible forecasts), while inner probe features ($8.10\%$) and group-size density ($0.96\%$) stay \textsc{NE}.
   150	
   151	\paragraph{Rasch IRT invariance breakdown (Exp~31).}
   152	Fitting marginal maximum-likelihood Rasch (1PL) models on archived Study~03 (D1) and Study~06 (D2) response matrices ($40$ models/mixture) shows that item difficulty fails to transfer across mixtures (Figure~\ref{fig:exp36_irt_llm}A): cross-mixture cross-entropy increases by $0.467\,[0.432, 0.502]$ nats in D1 (same $0.183$ vs cross $0.651$ nats; Brier/RPS $0.125$, TVD $0.154$, Spearman $-0.720$ vs $0.919$ ceiling) and $0.300\,[0.265, 0.335]$ nats in D2 (same $0.217$ vs cross $0.517$ nats; Brier $0.082$, TVD $0.103$, Spearman $-0.343$ vs $0.831$ ceiling). A stratum-specific ability shift removes $95.4\%$ (D1) and $88.0\%$ (D2) of the gap (G4b \textsc{Supp.}), yet residual within-stratum item variance fails G3b ($0.604$ and $0.409$ vs $<0.25$). On 65 real LLMs across 26 WILD benchmark matrices (E3), however, G7 fails ($2/26$ Holm-significant vs 9 required; median $T=0.0215$; limited to one eligible family pair, Qwen vs Yi).
   153	
   154	\subsection{The Capacity--Budget Boundary (Exps 32, 34, 35)}
   155	An exploratory width audit (Exp~32) reveals a critical limitation of pooled gates: at each feedforward study's largest width (256 or 384), the 8-seed accuracy lead falls to $0.24$--$7.51$ pp, below the 10-point pooled bar. Tracing Study~03 from step $10$ to $30{,}000$ (Exp~34, $240/240$ frozen cells reproduced identically on x86) yields \textsc{mixed / boundary}: widths $32$--$128$ pass an exploratory per-width 10-point bar only inside finite windows that move earlier with width (peak steps $2{,}000, 1{,}000, 650, 450, 100$), every width falls below 10 pp by step $30{,}000$ (while staying strictly positive: $5.46 / 4.59$ pp pooled), and width 256 peaks below 10 pp (mean $8.81$ pp at step 100).
   156	
   157	Experiment~35 extends dense width-by-budget trajectories to carry-marginal-matched MLPs (Study~06, Arm~A, steps $50$--$15{,}000$) and causal autoregressive transformers (Studies~10--11, Arm~B, steps $50$--$3{,}000$), passing all four pre-registered gates (G1--G4 \textsc{Supp.}; Figure~\ref{fig:exp35}). On carry-matched MLPs, peak step moves strictly earlier with width ($3{,}000, 1{,}500, 1{,}000, 500, 100$; Spearman $\rho = -1.000$), and unlike Study~03's width 256, width 384 clears 10 pp at steps $50$--$300$ (peak $25.08\,[21.56, 28.54]$ / $23.45\,[20.91, 25.83]$ pp at step 100) before pooled leads decay from $22.19/17.44$ pp at step $3{,}000$ to $4.47/1.92$ pp at step $15{,}000$ (difference $+16.62\,[+14.20, +18.74]$ pp). Strikingly, on causal autoregressive transformers, peak reversal amplitude does \emph{not} attenuate with width ($45.36, 52.85, 57.62, 57.55, 57.32$ pp across $d_{\text{model}} = 32$--$384$; width 384 peaks at step 100 with $46.44\,[39.73, 54.13]$ / $68.20\,[59.42, 76.43]$ pp), while the peak step shifts earlier ($450, 200, 150, 150, 100$; $\rho = -0.975$). The pooled transformer gate passes at step 300 ($15.24/15.18$ pp, reproducing Study~11) and fails by step $1{,}500$ ($4.06/0.85$ pp, mechanistically unifying Study~10's near-ceiling null), while positive leads persist at step $3{,}000$ ($1.60/0.45$ pp; bits $0.117/0.023$).
   158	
   159	\begin{figure*}[t]
   160	\centering
   161	\includegraphics[width=0.95\textwidth]{../../experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/exp35_width_budget_trajectories.pdf}
   162	\caption{\textbf{Width-shifted finite reversal windows on carry-matched MLPs (Arm~A, Study~06) and causal autoregressive transformers (Arm~B, Studies~10--11).} Mean pure compositional lead $(\mathrm{pure\_low}+\mathrm{pure\_high})/2$ (pp, 8-seed means, held-out \texttt{test} split $n=2{,}880$) vs.\ training updates. Peak step shifts monotonically earlier with width in both architectures ($\rho=-1.000$ and $-0.975$). On causal transformers, peak amplitude stays near $57$ pp up to width $384$, unifying Study~11 ($T_{\text{pre}}=300$, \textsc{Supp.}) and Study~10 ($T_{\text{pre}}=1{,}500$, \textsc{NE}) as two slices of one trajectory.}
   163	\label{fig:exp35}
   164	\end{figure*}
   165	
   166	\section{Complexity, Shared Structure, and Step-Limited Dilution}
   167	\label{sec:track_b}
   168	
   169	Because addition holds intrinsic task complexity fixed, Track~B crosses exact computable complexity $K$ with hand-set target share $\alpha$ across hidden Markov models (HMMs) and real-data vision (CIFAR-100 Vision Transformers; \citealt{dosovitskiy2021vit,krizhevsky2009learning}; Table~\ref{tab:track_b}).
   170	
   171	\begin{table}[t]
   172	\centering
   173	\scriptsize
   174	\caption{\textbf{Track B key outcomes across complexity, shared structure, and step-limited dilution.} 95\% CIs use $20{,}000$-draw cluster bootstrap except Exp~13-GPU Tobit ($300$ target draws, exploratory) and Exp~36 (secondary collapse on frozen Exp~26 runs).}
   175	\label{tab:track_b}
   176	\begin{tabular}{@{}p{0.16\columnwidth}p{0.32\columnwidth}p{0.26\columnwidth}p{0.10\columnwidth}@{}}
   177	\toprule
   178	Study & Quantity & Estimate [95\% CI] & Verdict \\
   179	\midrule
   180	13-GPU (360) & $M_K$ ($n{=}128$ vs $8$) & $7.57$ [$7.16, 8.39$] & G1 Supp. \\
   181	13-GPU (360) & $M_K(L)/M_K(S)$ & $0.386$ [$0.33, 0.493$] & G6 Supp. \\
   182	13-GPU (360) & Frozen $E$ ($0.80 \to 0.36$) & $0.575$ [$0.567, 0.586$] & G2/3/4 NE \\
   183	13-GPU Tobit & Elasticity $E = e_\alpha / e_K$ & $1.09$ [$1.06, 1.12$] & Expl. \\
   184	22b CIFAR-100 & Shuffled transfer & $-0.002$ [$-0.015, 0.010$] & P1 Supp. \\
   185	22b CIFAR-100 & Real vs gzip $\Delta R^2$ & $+0.214$ [$0.141, 0.294$] & P3 Supp. \\
   186	22b CIFAR-100 & Margin $\rho$ ($\ge 0.6$) & $0.488$ [$0.377, 0.595$] & P2 NS \\
   187	24 Sim. (918) & $e_\alpha$ copy20 vs disjoint & $0.188$ vs $0.522$ & G1 NE \\
   188	24 Sim. (918) & $E$ across similarities & $0.872$--$1.10$ & G2 NE \\
   189	25 Diag. (2880) & LR-bias $\Delta e_\alpha$ & $-0.0187$ [$-0.0501, 0.0151$] & G1 NE \\
   190	25 Diag. (2880) & $e_\alpha(\text{masked})$ & $0.438$ [$0.391, 0.458$] & G2 Supp. \\
   191	26 Batch (552) & $e_B(\alpha{=}1)$ & $0.619$ [$0.576, 0.673$] & G1 Supp. \\
   192	26 Batch (552) & $e_\alpha(B{=}16){-}e_\alpha(128)$ & $0.310$ [$0.189, 0.445$] & G2 Supp. \\
   193	26 Batch (552) & Step-law held-out RMSE & $29.9\%$ [$4.9\%, 43.9\%$] & G3 Supp. \\
   194	29 Cosine (360) & Cosine held-out RMSE & $42.8\%$ [$38.9\%, 49.8\%$] & G5 Supp. \\
   195	29 Cosine (360) & $e_\alpha(\text{cos}){-}e_\alpha(\text{const})$ & $+0.106$ ($128$), $-0.234$ ($16$) & G3/4 Miss \\
   196	36 Collapse & Held-out $B{\in}\{16,64\}$ $R^2$ & $0.819$ [$0.795, 0.830$] & Sec. \\
   197	\bottomrule
   198	\end{tabular}
   199	\end{table}
   200	
   201	\paragraph{Complexity is real, and shared structure governs transfer.}
   202	On GINC-style HMMs with exact Bayes entropy floors across 3M, 25M, and 85M transformers (Exp~13-GPU, 360 runs), raising complexity from $8$ to $128$ states multiplies tokens-to-threshold $T^\star$ by $7.57\times$ (G1 \textsc{Supp.}), while larger models pay less for complexity ($M_K(L)/M_K(S) = 0.386$, G6 \textsc{Supp.}). However, four of seven pre-registered gates (G2, G3a, G3b, G4) are \textsc{NE}: the frozen uncensored power-law elasticity ratio is $E = 0.575\,[0.567, 0.586]$ and drifts from $0.80$ to $0.36$ with model size due to right-censoring at high $K$. Exploratory censoring-aware Tobit regression yields $E = e_\alpha / e_K = 1.09\,[1.06, 1.12]$: neither dial trivially dominates. On real data (Exp~22b, Vision Transformers trained from scratch on CIFAR-100 across 10 splits, 80 runs; Figure~\ref{fig:exp36_track_b}C), breaking shared hierarchy via shuffled superclasses collapses zero-shot transfer to $-0.002$ (P1 \textsc{Supp.}), whereas real hierarchy transfers $0.491\,[0.472, 0.509]$ and beats gzip complexity by $\Delta R^2 = +0.214$ (P3 \textsc{Supp.}; margin rank correlation $\rho = 0.488$ misses the $0.6$ P2 bar, \textsc{NS}). In Exp~24 (918 runs), non-target similarity exhibits a cliff: only $80\%$-shared near-copies cut $e_\alpha$ ($0.188$ vs $0.514$--$0.564$), and they cut $e_K$ equally ($0.203$ vs $0.465$--$0.598$), keeping $E \approx 1$ everywhere (G1/G2 \textsc{NE}).
   203	
   204	\begin{figure*}[t]
   205	\centering
   206	\includegraphics[width=0.98\textwidth]{../../experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/exp36_track_b_master_collapse_and_transfer.pdf}
   207	\caption{\textbf{Track B step-plus-token dilution collapse, schedule shift, and real-data shared-structure transfer (Exp~36).} \textbf{(A)} Zero-leakage dimensionless collapse of Exp~26 uncensored runs ($n=168$ held-out $B\in\{16,64\}$ + $n=79$ in-sample $B=128$ across interior cells) using only $B=128$-fitted parameters onto the parameter-free Lean-verified curve $T^\star/(S_0 L B) = 1 + 1/u$ (held-out log-$R^2=0.819$, log-RMSE $=0.402$; boundary cell \texttt{M|8} disclosed in text). \textbf{(B)} Share elasticity $e_\alpha$ across $B\in\{16,64,128\}$ under constant (Exp~26, Exp~29) vs.\ cosine decay (Exp~29, 95\% CIs): smaller $B$ boosts $e_\alpha$, while cosine decay shifts the step-vs-token balance (G3 \textsc{NE}, G4 \textsc{NS}). \textbf{(C)} Canonical CIFAR-100 ViT transfer (Exp~22b, 10 splits, $n=200$): real hierarchy transfers $0.491$ vs.\ $-0.002$ shuffled and beats gzip by $\Delta R^2 = +0.214$.}
   208	\label{fig:exp36_track_b}
   209	\end{figure*}
   210	
   211	\paragraph{Step-plus-token dilution law and master-curve collapse (Exps 25, 26, 27, 29, 36).}
   212	A puzzle emerged from Exp~24: why do completely disjoint distractors yield $e_\alpha \approx 0.52$ instead of $1.0$? Exp~25 (2,880 runs) rules out the learning-rate-bias hypothesis (G1 \textsc{NE}, $\Delta e_\alpha = -0.0187\,[-0.0501, +0.0151]$) and identifies the mechanism: even zero-gradient masked distractors give $e_\alpha(\text{masked}) = 0.438\,[0.391, 0.458]$ (G2 \textsc{Supp.}), with a sharp hinge above vs.\ below $\alpha = 0.2$ ($0.101$ vs $0.540$)—exactly as predicted by Proposition~\ref{prop:step_law}. At $\alpha = 1$, $90.5\%$--$93.2\%$ of the token bill is the fixed optimizer step floor $S_0 L B$ for masked and HMM distractors ($89.6\%$ for IID distractors; Exp~27), so diluting $\alpha$ is cheap until $T_1/\alpha$ overtakes $S_0 L B$.
   213	
   214	Exp~26 (552 verified runs across $B \in \{16, 64, 128\}$) confirms all 5 pre-registered gates: $e_B(\alpha=1) = 0.619$, reducing $B$ from $128$ to $16$ raises $e_\alpha$ by $+0.310$ (\texttt{hmm}) and $+0.233$ (\texttt{masked}), and Eq.~\eqref{eq:step_law} cuts out-of-sample held-out batch-size log-RMSE by $29.9\%\,[4.9\%, 43.9\%]$ over a pure token law. Moreover, mapping Exp~26's held-out $B \in \{16, 64\}$ runs onto the dimensionless coordinates $(u, y) = (\alpha/\alpha_c(B), T^\star/(S_0 L B))$ using \emph{only} $B=128$-fitted parameters (Exp~36, Figure~\ref{fig:exp36_track_b}A) collapses the three interior cells onto $y = 1 + 1/u$ with zero-leakage out-of-sample log-$R^2 = 0.819\,[0.795, 0.830]$ and log-RMSE $= 0.402\,[0.396, 0.411]$ ($n=168$; in-sample $B=128$: log-$R^2 = 0.749$, log-RMSE $= 0.277$, $n=79$; including the purely step-limited boundary cell \texttt{M|8} where $T_1=1.0$ hits the lower floor gives all-4-cell held-out log-RMSE $= 0.664$, $n=228$). Under cosine learning-rate decay (Exp~29, 360 shards; Figure~\ref{fig:exp36_track_b}B), G1, G2, and G5 ($42.8\%$ held-out $B=16$ RMSE cut) remain \textsc{Supp.}, while schedule-equivalence gates G3 ($+0.106$, \textsc{NE}) and G4 ($-0.234$, \textsc{NS}) miss their predictions—demonstrating that LR schedule shifts the effective step-vs-token balance.
   215	
   216	\section{Real Language Model Tests (\texorpdfstring{\texttt{Qwen2.5-0.5B}}{Qwen2.5-0.5B})}
   217	\label{sec:track_d}
   218	
   219	To test whether these mechanisms transfer to pretrained language models, we pre-registered three shared-registry plans on \texttt{Qwen2.5-0.5B} ($40\text{M}$ tokens, constant lr $5\times 10^{-6}$, 3 seeds, full fine-tuning, 49 shared runs): \texttt{g1} (hard-to-easy: olympiad vs.\ grade-school math on GSM8K and MATH-500 L4--5), \texttt{g2} (cross-domain: hard math vs.\ Gutenberg poetry transfer ratio $R_H$), and \texttt{g3} (real-LLM elasticity $E = e_\alpha / e_K$ across 3 math levels $\times$ 4 shares).
   220	
   221	\begin{figure*}[t]
   222	\centering
   223	\includegraphics[width=0.95\textwidth]{../../experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/exp36_irt_and_llm_boundaries.pdf}
   224	\caption{\textbf{Rasch IRT invariance breakdown (Track A, Exp~31) and pretrained \texttt{Qwen2.5-0.5B} preview boundaries (Track D, Exp~28).} \textbf{(A)} Same-mixture vs.\ cross-mixture held-out Bernoulli cross-entropy (nats) on answer-matched (D1) and carry-matched (D2) addition matrices; both break Rasch invariance sharply ($+0.467$ and $+0.300$ nats), whereas WILD 65-LLM G7 fails at $2/26$ Holm-significant matrices. \textbf{(B)} Pretrained \texttt{Qwen2.5-0.5B} contrasts (95\% paired item-bootstrap CIs): 10M 3-seed LR interaction and 40M seed-0 preview contrasts; 43/49 main-tier runs remain queued, so all main-tier LLM gates stay \textsc{NE}.}
   225	\label{fig:exp36_irt_llm}
   226	\end{figure*}
   227	
   228	At the 10M-token 3-seed re-grade, GSM8K $\text{E}-\text{H}$ is $-0.94\,[-2.98, +1.09]$ pp at $5\times 10^{-6}$ vs.\ $+1.87\,[+0.03, +3.69]$ pp at $2\times 10^{-5}$ (paired item-level bootstrap conditional on the 3 seeds; the saved 3-seed $t(2)$ interval at $2\times 10^{-5}$ is $[-5.98, +9.72]$ pp, and the item-level LR interaction is $+2.81\,[+0.66, +5.03]$ pp). At the 40M-token seed-0 preview (Exp~28, 6/49 runs, no gates; $10{,}000$-draw paired item-bootstrap 95\% CIs conditional on seed~0; Figure~\ref{fig:exp36_irt_llm}B), GSM8K $\text{E}-\text{H} = -1.29\,[-4.25, +1.59]$ pp, MATH-500 L4--5 $\text{H}-\text{E} = +2.29\,[-2.29, +6.87]$ pp, hard math minus web text $= +20.47\,[+17.51, +23.50]$ pp, and fresh hard data minus a $15\times$-repeated 2.5M-token slice (\texttt{Hrep}) $= +10.61\,[+7.66, +13.50]$ pp (confounded with lower document diversity). Because the remaining 43/49 main-tier runs (\texttt{g1} seeds 1--2, \texttt{g2}, \texttt{g3}) are queued and not yet complete, all frozen real-LLM main-tier gates (A1--A3b, B1--B2, C1--C2) remain \textsc{not\_established}.
   229	
   230	\section{Discussion, Limitations, and Impact Statement}
   231	\label{sec:discussion}
   232	
   233	Our results reject both extreme views of benchmark difficulty. Difficulty is neither a purely intrinsic, learner-invariant scalar (refuted by answer- and carry-matched reversals, Lean-verified Rasch IRT non-invariance, and CIFAR-100 ViT shared-structure transfer) nor a trivial exposure artifact that dominates everywhere (refuted by finite-window width attenuation in Exps~32/34/35, strong complexity multipliers in Exp~13-GPU, $E \approx 1$ across similarities in Exp~24, and the optimizer step floor in Exps~25--29 and 36).
   234	
   235	\paragraph{Practical evaluation protocol.}
   236	These findings suggest three concrete reporting practices for benchmark evaluation: (1) report learner capacity, training mixture provenance, and optimization regime (batch size $B$ relative to $B_{\text{crit}}$ and LR schedule) alongside headline accuracy; (2) use held-out starting-state probes ($D_{m_0}$) when comparing post-trained checkpoints with heterogeneous histories (Studies~05, 07, 08); and (3) avoid pooling IRT item difficulties across model families with divergent pretraining mixtures without explicitly testing cross-mixture invariance.
   237	
   238	\paragraph{Limitations.}
   239	(1) Track~A reversals are finite-capacity, finite-budget effects on exact three-digit addition; we do not claim they persist at arbitrary capacity or budget. (2) Track~B step-floor laws and the Exp~36 master collapse are verified on synthetic HMMs with 3M--85M transformers; real-LLM generalization depends on completing \texttt{g3} and replicating at larger scale ($1.5\text{B}$--$3\text{B}$). (3) On 65 WILD LLMs (Exp~31 E3), G7 failed ($2/26$ Holm-significant vs.\ 9 required; only one eligible family pair, Qwen vs.\ Yi, limits statistical power, so this neither establishes family invariance nor proves low power is the sole cause). (4) Pretrained \texttt{Qwen2.5-0.5B} begins at $28.7\%$ GSM8K, so \texttt{g1} measures movement from a strong math prior rather than from-scratch acquisition.
   240	
   241	\paragraph{Impact Statement.}
   242	This paper studies how training history, shared structure, and optimization budget confound benchmark difficulty measurements. Better attribution of model failures can reduce misleading capability claims and wasted post-training compute; we identify no direct negative societal impacts beyond standard machine learning evaluation practices.
   243	
   244	\bibliography{references}
   245	\bibliographystyle{icml2027}
   246	
   247	\newpage
   248	\appendix
   249	\onecolumn
   250	
   251	\section{Pre-Registered Gate Ledger for Reported Studies and Reproducibility}
   252	\label{app:ledger}
   253	Table~\ref{tab:app_ledger} consolidates the headline pre-registered, exploratory, and secondary verdicts across the reported studies in Tracks~A, B, and~D, preserving all \textsc{not\_established} and \textsc{not\_supported} outcomes alongside \textsc{supported} gates. Both formalizations are machine-checked in Lean~4 with zero \texttt{sorry} and standard axioms only (\texttt{propext}, \texttt{Classical.choice}, \texttt{Quot.sound}), accompanied by deterministic exact rational arithmetic tests (\texttt{test\_g6a\_lean\_identity.py} for Proposition~\ref{prop:nonident} in \texttt{DifficultyInvariance.lean}; \texttt{test\_step\_plus\_token\_law.py} for all 9 theorems of Proposition~\ref{prop:step_law} in \texttt{StepPlusTokenLaw.lean}).
   254	
   255	\begin{table}[h]
   256	\centering
   257	\scriptsize
   258	\caption{\textbf{Consolidated multi-track gate ledger.} Prospective vs.\ exploratory/secondary status, uncertainty method, and frozen verdict.}
   259	\label{tab:app_ledger}
   260	\begin{tabular}{@{}p{0.15\textwidth}p{0.12\textwidth}p{0.34\textwidth}p{0.15\textwidth}p{0.11\textwidth}@{}}
   261	\toprule
   262	Experiment & Type & Primary Gate / Finding & Uncertainty & Status \\
   263	\midrule
   264	Studies 01--02 & Prospective & Fixed-width retention ($-6.08$ pp); additive law ($6.80\%$) & 8-seed boot (20k) & NE \\
   265	Studies 03--04 & Prospective & Answer-matched reversal ($25.30/24.58$; $24.07/24.48$); ridge repair ($100\%$) & 8-seed boot (20k) & Supp. (probe NE) \\
   266	Study 05 & Prospective & Hetero-history probe ($47.20\%$); retention ($+1.09$ pp); repair ($-0.82\%$) & 8-seed boot (20k) & 3 Supp., 1 NE \\
   267	Studies 06--07 & Prospective & Carry-matched reversal ($22.35/17.74$); online MDL ($56.93\%$); remed. ($81.09\%$) & 8-seed boot (20k) & 4 Supp., 2 NE \\
   268	Studies 08--09 & Prospective & RLVR utility rev. ($29.07/32.70$); headroom repair ($73.72\%$); inner probe ($8.10\%$) & 8-seed boot (20k) & 5 Supp., 3 NE \\
   269	Studies 10--11 & Prospective & Transf. 1500 (0/5); Transf. 300 pure rev. ($15.67/15.70$) \& MDL ($18.84\%$) & 8-seed boot (20k) & 2/5 Supp. (11) \\
   270	Exp 13-GPU & Prospective + Expl. & $M_K=7.57$ (G1), $M_K(L)/M_K(S)=0.386$ (G6), frozen $E=0.575$ (G2/3/4 NE); Tobit $E=1.09$ (expl.) & 3-seed (20k) / 300 target & 3 Supp., 4 NE \\
   271	Exp 22b & Prospective & CIFAR-100 ViT: shuffled $-0.002$ (P1), $\Delta R^2=+0.214$ (P3), $\rho=0.488$ (P2) & 10-split boot & P1/P3 Supp., P2 NS \\
   272	Exps 24--26, 29 & Prospective & Sim. cliff (G1/G2 NE); Exp~25 LR G1 NE, masked G2 Supp.; Exp~26 5/5; Exp~29 G1/2/5 vs G3/4 & 2-stage boot (20k) & Mixed (see Tab.~\ref{tab:track_b}) \\
   273	Exp 31 & Prospective & Rasch CE gap $0.467/0.300$ nats; G3b fail; WILD G7 $2/26$ fail & 8-block jackknife $t(7)$ & G2/3a/4/5 Supp.; G3b/7 NE \\
   274	Exps 32, 34 & Exploratory & Largest-width drop ($0.24$--$7.51$ pp); Study~03 step 10--30k (\textsc{mixed/boundary}) & 8-seed boot (20k) & Exploratory \\
   275	Exp 35 & Prospective & Study~06 MLP ($\rho=-1.0$) \& Transf. ($\rho=-0.975$, w384 $57.32$ pp peak) & 8-seed boot (20k) & G1--G4 Supp. \\
   276	Exp 36 & Formal + Secondary & 9 Lean~4 theorems (0 \texttt{sorry}); Exp~26 held-out collapse log-$R^2=0.819$ ($n=168$) & 3-seed boot (20k) & Formal + Sec. \\
   277	Exps 28, 30 & Preview / Queued & \texttt{Qwen2.5-0.5B} 40M: 6/49 DONE (seed-0 preview); 43/49 queued on GPU & Item boot / $t(2)$ & Main tier NE \\
   278	\bottomrule
   279	\end{tabular}
   280	\end{table}
   281	
   282	\end{document}

exec
/bin/zsh -lc 'e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd $e; python3 -B -c '"'from pathlib import Path;import subprocess; o=subprocess.check_output([str(Path.home()/\".elan/toolchains/leanprover--lean4---v4.18.0/bin/lean\"),\"lean/StepPlusTokenLaw.lean\"]); print(o.decode(),o==Path(\"lean/axioms_output_25Dec2026.txt\").read_bytes())'; cd ../../"'$p; nl -ba 00_main.tex | sed -n '"'138,153p'; nl -ba references.bib; python3 -B verify_numbers.py; pdfinfo 00_main_icml2027.pdf; pdftotext -layout 00_main_icml2027.pdf - | grep -iE 'brando|miranda|stanford|farmshare|sherlock|skampere|https|anonymous|\\?\\?|submission|under review'; head -25 icml2027.sty" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 2405ms:
'StepPlusTokenLaw.T1_elasticity_strict_unit_interval' depends on axioms: [propext, Quot.sound]
'StepPlusTokenLaw.T2_duality_conservation' depends on axioms: [propext, Quot.sound]
'StepPlusTokenLaw.T3a_batch_monotonicity' depends on axioms: [propext, Quot.sound]
'StepPlusTokenLaw.T3b_share_monotonicity' depends on axioms: [propext, Quot.sound]
'StepPlusTokenLaw.T4a_step_limited_regime' depends on axioms: [propext, Classical.choice, Quot.sound]
'StepPlusTokenLaw.T4b_token_limited_regime' depends on axioms: [propext, Classical.choice, Quot.sound]
'StepPlusTokenLaw.T4c_exact_crossover' depends on axioms: [propext, Quot.sound]
'StepPlusTokenLaw.T5a_universal_cost_collapse' depends on axioms: [propext, Quot.sound]
'StepPlusTokenLaw.T5b_universal_elasticity_collapse' depends on axioms: [propext, Quot.sound]
 True
   138	10 Transf. (1500) & All 5 gates & $2.84 / 0.87$ pp (ceiling) & NE \\
   139	11 Transf. (300) & Pure reversal (pp) & $15.67 / 15.70$ & Supp. \\
   140	11 Transf. (300) & Online MDL RMSE cut & $18.84\%$ [$5.88, 34.16$] & Supp. \\
   141	11 Transf. (300) & MDL rev. / Remed. & $-0.0006$ bits / lo $12.13$ & NE \\
   142	31 IRT (D1/D2) & Cross-mix CE (nats) & $0.467 / 0.300$ & Supp. \\
   143	31 IRT (WILD) & G7 family (65 LLMs) & $2/26$ Holm ($\ge 9$) & NE \\
   144	\bottomrule
   145	\end{tabular}
   146	\end{table}
   147	
   148	\paragraph{Starting-loss probes and verifiable rewards.}
   149	Forecasting held-out post-training loss with a constrained monotone ridge law (which repairs Study~03's unconstrained extrapolation blow-up by $100.00\%$ in Study~04) yields a sharp diagnostic contrast: a held-out starting-loss probe $D_{m_0}$ adds $<4\%$ under a shared warmup ($3.48\%$ in Study~04; $1.94\%$ in Study~06, both \textsc{NE}), but cuts joint held-out RMSE by $47.20\%$ (Study~05), $36.22\%$ on loss and $56.93\%$ on prequential online MDL (Study~07), and $39.87\%$ after 0/1 verifiable-reward RL (RLVR / leave-one-out GRPO, $G=16$, Study~08) when checkpoints arrive with heterogeneous histories. Study~08's additive RL utility law fails due to near-ceiling overshoot at width 384 ($-15.78\%$ pooled); Study~09 repairs it via a headroom-bounded law $\widehat{U}=(1-\mathrm{Acc}_0)(1-e^{-r_\theta})$ ($73.72\%$ RMSE reduction, $128 \to 0$ impossible forecasts), while inner probe features ($8.10\%$) and group-size density ($0.96\%$) stay \textsc{NE}.
   150	
   151	\paragraph{Rasch IRT invariance breakdown (Exp~31).}
   152	Fitting marginal maximum-likelihood Rasch (1PL) models on archived Study~03 (D1) and Study~06 (D2) response matrices ($40$ models/mixture) shows that item difficulty fails to transfer across mixtures (Figure~\ref{fig:exp36_irt_llm}A): cross-mixture cross-entropy increases by $0.467\,[0.432, 0.502]$ nats in D1 (same $0.183$ vs cross $0.651$ nats; Brier/RPS $0.125$, TVD $0.154$, Spearman $-0.720$ vs $0.919$ ceiling) and $0.300\,[0.265, 0.335]$ nats in D2 (same $0.217$ vs cross $0.517$ nats; Brier $0.082$, TVD $0.103$, Spearman $-0.343$ vs $0.831$ ceiling). A stratum-specific ability shift removes $95.4\%$ (D1) and $88.0\%$ (D2) of the gap (G4b \textsc{Supp.}), yet residual within-stratum item variance fails G3b ($0.604$ and $0.409$ vs $<0.25$). On 65 real LLMs across 26 WILD benchmark matrices (E3), however, G7 fails ($2/26$ Holm-significant vs 9 required; median $T=0.0215$; limited to one eligible family pair, Qwen vs Yi).
   153	
     1	@article{kolmogorov1968three,
     2	  author  = {Kolmogorov, A. N.},
     3	  title   = {Three Approaches to the Quantitative Definition of Information},
     4	  journal = {International Journal of Computer Mathematics},
     5	  volume  = {2},
     6	  number  = {1--4},
     7	  pages   = {157--168},
     8	  year    = {1968}
     9	}
    10	
    11	@article{rissanen1978modeling,
    12	  author  = {Rissanen, Jorma},
    13	  title   = {Modeling by Shortest Data Description},
    14	  journal = {Automatica},
    15	  volume  = {14},
    16	  number  = {5},
    17	  pages   = {465--471},
    18	  year    = {1978}
    19	}
    20	
    21	@article{grunwald2008algorithmic,
    22	  author  = {Gr{\"u}nwald, Peter D. and Vit{\'a}nyi, Paul M. B.},
    23	  title   = {Algorithmic Information Theory},
    24	  journal = {arXiv preprint arXiv:0809.2754},
    25	  year    = {2008}
    26	}
    27	
    28	@inproceedings{voita2020information,
    29	  author    = {Voita, Elena and Titov, Ivan},
    30	  title     = {Information-Theoretic Probing with Minimum Description Length},
    31	  booktitle = {Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)},
    32	  pages     = {183--196},
    33	  year      = {2020}
    34	}
    35	
    36	@inproceedings{swayamdipta2020cartography,
    37	  author    = {Swayamdipta, Swabha and Schwartz, Roy and Lourie, Nicholas and Wang, Yizhong and Hajishirzi, Hannaneh and Smith, Noah A. and Choi, Yejin},
    38	  title     = {Dataset Cartography: Mapping and Diagnosing Datasets with Training Dynamics},
    39	  booktitle = {Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)},
    40	  pages     = {9275--9293},
    41	  year      = {2020}
    42	}
    43	
    44	@inproceedings{ethayarajh2022understanding,
    45	  author    = {Ethayarajh, Kawin and Choi, Yejin and Swayamdipta, Swabha},
    46	  title     = {Understanding Dataset Difficulty with {$\mathcal{V}$}-Usable Information},
    47	  booktitle = {Proceedings of the 39th International Conference on Machine Learning (ICML)},
    48	  series    = {Proceedings of Machine Learning Research},
    49	  volume    = {162},
    50	  pages     = {5988--6008},
    51	  year      = {2022}
    52	}
    53	
    54	@book{rasch1960probabilistic,
    55	  author    = {Rasch, Georg},
    56	  title     = {Probabilistic Models for Some Intelligence and Attainment Tests},
    57	  publisher = {Danish Institute for Educational Research},
    58	  year      = {1960}
    59	}
    60	
    61	@book{lord1980applications,
    62	  author    = {Lord, Frederic M.},
    63	  title     = {Applications of Item Response Theory to Practical Testing Problems},
    64	  publisher = {Lawrence Erlbaum Associates},
    65	  year      = {1980}
    66	}
    67	
    68	@inproceedings{polo2024tinybenchmarks,
    69	  author    = {Polo, Felipe Maia and Weber, Lucas and Choshen, Leshem and Sun, Yuekai and Xu, Gongjun and Yurochkin, Mikhail},
    70	  title     = {{tinyBenchmarks}: Evaluating {LLMs} with Fewer Examples},
    71	  booktitle = {Proceedings of the 41st International Conference on Machine Learning (ICML)},
    72	  series    = {Proceedings of Machine Learning Research},
    73	  volume    = {235},
    74	  pages     = {34303--34326},
    75	  year      = {2024}
    76	}
    77	
    78	@article{liang2023helm,
    79	  author  = {Liang, Percy and Bommasani, Rishi and Lee, Tony and Tsipras, Dimitris and Soylu, Dilara and Yasunaga, Michihiro and Zhang, Yian and Narayanan, Deepak and Wu, Yuhuai and Kumar, Ananya and Newman, Benjamin and Yuan, Binhang and Yan, Bobby and Zhang, Ce and Cosgrove, Christian and Manning, Christopher D. and R{\'e}, Christopher and Acosta-Navas, Diana and Hudson, Drew A. and Zelikman, Eric and Durmus, Esin and Ladhak, Faisal and Rong, Frieda and Ren, Hongyu and Yao, Huaxiu and Wang, Jue and Santhanam, Keshav and Orr, Laurel and Zheng, Lucia and Yuksekgonul, Mert and Suzgun, Mirac and Kim, Nathan and Guha, Neel and Chatterji, Niladri and Khattab, Omar and Henderson, Peter and Huang, Qian and Chi, Ryan and Xie, Sang Michael and Santurkar, Shibani and Ganguli, Surya and Hashimoto, Tatsunori and Icard, Thomas and Zhang, Tianyi and Chaudhary, Vishrav and Wang, William and Li, Xuechen and Mai, Yifan and Zhang, Yuhui and Koreeda, Yuta},
    80	  title   = {Holistic Evaluation of Language Models},
    81	  journal = {Transactions on Machine Learning Research},
    82	  year    = {2023}
    83	}
    84	
    85	@inproceedings{zhang2017understanding,
    86	  author    = {Zhang, Chiyuan and Bengio, Samy and Hardt, Moritz and Recht, Benjamin and Vinyals, Oriol},
    87	  title     = {Understanding Deep Learning Requires Rethinking Generalization},
    88	  booktitle = {International Conference on Learning Representations (ICLR)},
    89	  year      = {2017}
    90	}
    91	
    92	@inproceedings{lake2018generalization,
    93	  author    = {Lake, Brenden M. and Baroni, Marco},
    94	  title     = {Generalization without Systematicity: On the Compositional Skills of Sequence-to-Sequence Recurrent Networks},
    95	  booktitle = {Proceedings of the 35th International Conference on Machine Learning (ICML)},
    96	  series    = {Proceedings of Machine Learning Research},
    97	  volume    = {80},
    98	  pages     = {2873--2882},
    99	  year      = {2018}
   100	}
   101	
   102	@inproceedings{keysers2020measuring,
   103	  author    = {Keysers, Daniel and Sch{\"a}rli, Nathanael and Scales, Nathan and Buisman, Hylke and Furrer, Daniel and Kashubin, Sergii and Momchev, Nikola and Sinopalnikov, Danila and Stafiniak, Lukasz and Tihon, Tibor and Tsarkov, Dmitry and Wang, Xiao and van Zee, Marc and Bousquet, Olivier},
   104	  title     = {Measuring Compositional Generalization: A Comprehensive Method on Realistic Data},
   105	  booktitle = {International Conference on Learning Representations (ICLR)},
   106	  year      = {2020}
   107	}
   108	
   109	@inproceedings{bengio2009curriculum,
   110	  author    = {Bengio, Yoshua and Louradour, J{\'e}r{\^o}me and Collobert, Ronan and Weston, Jason},
   111	  title     = {Curriculum Learning},
   112	  booktitle = {Proceedings of the 26th International Conference on Machine Learning (ICML)},
   113	  pages     = {41--48},
   114	  year      = {2009}
   115	}
   116	
   117	@article{power2022grokking,
   118	  author  = {Power, Alethea and Burda, Yuri and Edwards, Harri and Babuschkin, Igor and Misra, Vedant},
   119	  title   = {Grokking: Generalization Beyond Overfitting on Small Algorithmic Datasets},
   120	  journal = {arXiv preprint arXiv:2201.02177},
   121	  year    = {2022}
   122	}
   123	
   124	@inproceedings{schaeffer2023mirage,
   125	  author    = {Schaeffer, Rylan and Miranda, Brando and Koyejo, Sanmi},
   126	  title     = {Are Emergent Abilities of Large Language Models a Mirage?},
   127	  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
   128	  volume    = {36},
   129	  year      = {2023}
   130	}
   131	
   132	@article{kaplan2020scaling,
   133	  author  = {Kaplan, Jared and McCandlish, Sam and Henighan, Tom and Brown, Tom B. and Chess, Benjamin and Child, Rewon and Gray, Scott and Radford, Alec and Wu, Jeffrey and Amodei, Dario},
   134	  title   = {Scaling Laws for Neural Language Models},
   135	  journal = {arXiv preprint arXiv:2001.08361},
   136	  year    = {2020}
   137	}
   138	
   139	@article{hoffmann2022chinchilla,
   140	  author  = {Hoffmann, Jordan and Borgeaud, Sebastian and Mensch, Arthur and Buchatskaya, Elena and Cai, Trevor and Rutherford, Eliza and Casas, Diego de Las and Hendricks, Lisa Anne and Welbl, Johannes and Clark, Aidan and Hennigan, Tom and Noland, Eric and Millican, Katie and van den Driessche, George and Damoc, Bogdan and Guy, Aurelia and Osindero, Simon and Simonyan, Karen and Elsen, Erich and Rae, Jack W. and Vinyals, Oriol and Sifre, Laurent},
   141	  title   = {Training Compute-Optimal Large Language Models},
   142	  journal = {arXiv preprint arXiv:2203.15556},
   143	  year    = {2022}
   144	}
   145	
   146	@article{mccandlish2018empirical,
   147	  author  = {McCandlish, Sam and Kaplan, Jared and Amodei, Dario and Team, OpenAI Dota},
   148	  title   = {An Empirical Model of Large-Batch Training},
   149	  journal = {arXiv preprint arXiv:1812.06162},
   150	  year    = {2018}
   151	}
   152	
   153	@article{shallue2019measuring,
   154	  author  = {Shallue, Christopher J. and Lee, Jaehoon and Antognini, Joseph and Sohl-Dickstein, Jascha and Frostig, Roy and Dahl, George E.},
   155	  title   = {Measuring the Effects of Data Parallelism on Neural Network Training},
   156	  journal = {Journal of Machine Learning Research},
   157	  volume  = {20},
   158	  number  = {112},
   159	  pages   = {1--49},
   160	  year    = {2019}
   161	}
   162	
   163	@inproceedings{xie2022explanation,
   164	  author    = {Xie, Sang Michael and Raghunathan, Aditi and Liang, Percy and Ma, Tengyu},
   165	  title     = {An Explanation of In-Context Learning as Implicit {Bayesian} Inference},
   166	  booktitle = {International Conference on Learning Representations (ICLR)},
   167	  year      = {2022}
   168	}
   169	
   170	@inproceedings{xie2023doremi,
   171	  author    = {Xie, Sang Michael and Pham, Hieu and Dong, Xuanyi and Du, Nan and Liu, Hanxiao and Lu, Yifeng and Liang, Percy and Le, Quoc V. and Ma, Tengyu and Yu, Adams Wei},
   172	  title     = {{DoReMi}: Optimizing Data Mixtures Speeds Up Language Model Pretraining},
   173	  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
   174	  volume    = {36},
   175	  year      = {2023}
   176	}
   177	
   178	@article{ye2024datamixing,
   179	  author  = {Ye, Jiasheng and Liu, Peiju and Sun, Tianxiang and Zhou, Yunhua and Zhan, Jun and Qiu, Xipeng},
   180	  title   = {Data Mixing Laws: Optimizing Data Mixtures by Predicting Language Modeling Performance},
   181	  journal = {arXiv preprint arXiv:2403.16952},
   182	  year    = {2024}
   183	}
   184	
   185	@article{chawla2025quantifying,
   186	  author  = {Chawla, Krrish and Sahai, Aryan and DePavia, Mario and Sundar, Sudharsan and Miranda, Brando and Obbad, Elyas and Koyejo, Sanmi},
   187	  title   = {Quantifying the Importance of Data Alignment in Downstream Model Performance},
   188	  journal = {arXiv preprint arXiv:2501.08496},
   189	  year    = {2025}
   190	}
   191	
   192	@article{shao2024deepseekmath,
   193	  author  = {Shao, Zhihong and Wang, Peiyi and Zhu, Qihao and Xu, Runxin and Song, Junxiao and Bi, Xiao and Zhang, Haowei and Zhang, Mingchuan and Li, Y. K. and Wu, Y. and Guo, Daya},
   194	  title   = {{DeepSeekMath}: Pushing the Limits of Mathematical Reasoning in Open Language Models},
   195	  journal = {arXiv preprint arXiv:2402.03300},
   196	  year    = {2024}
   197	}
   198	
   199	@article{lambert2024tulu3,
   200	  author  = {Lambert, Nathan and Morrison, Jacob and Pyatkin, Valentina and Huang, Shengyi and Ivison, Hamish and Brahman, Faeze and Miranda, Lester James V. and Liu, Alisa and Dziri, Nouha and Lyu, Shane and Gu, Yuling and Malik, Saumya and Graf, Victoria and Hwang, Jena D. and Yang, Jiangjiang and Bras, Ronan Le and Tafjord, Oyvind and Wilhelm, Chris and Soldaini, Luca and Smith, Noah A. and Wang, Yizhong and Dasigi, Pradeep and Hajishirzi, Hannaneh},
   201	  title   = {T{\"u}lu 3: Pushing Frontiers in Open Language Model Post-Training},
   202	  journal = {arXiv preprint arXiv:2411.15124},
   203	  year    = {2024}
   204	}
   205	
   206	@inproceedings{dosovitskiy2021vit,
   207	  author    = {Dosovitskiy, Alexey and Beyer, Lucas and Kolesnikov, Alexander and Weissenborn, Dirk and Zhai, Xiaohua and Unterthiner, Thomas and Dehghani, Mostafa and Minderer, Matthias and Heigold, Georg and Gelly, Sylvain and Uszkoreit, Jakob and Houlsby, Neil},
   208	  title     = {An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale},
   209	  booktitle = {International Conference on Learning Representations (ICLR)},
   210	  year      = {2021}
   211	}
   212	
   213	@techreport{krizhevsky2009learning,
   214	  author      = {Krizhevsky, Alex},
   215	  title       = {Learning Multiple Layers of Features from Tiny Images},
   216	  institution = {University of Toronto},
   217	  year        = {2009}
   218	}
   219	
   220	@article{cobbe2021gsm8k,
   221	  author  = {Cobbe, Karl and Kosaraju, Vineet and Bavarian, Mohammad and Chen, Mark and Jun, Heewoo and Kaiser, Lukasz and Plappert, Matthias and Tworek, Jerry and Hilton, Jacob and Nakano, Reiichiro and Hesse, Christopher and Schulman, John},
   222	  title   = {Training Verifiers to Solve Math Word Problems},
   223	  journal = {arXiv preprint arXiv:2110.14168},
   224	  year    = {2021}
   225	}
   226	
   227	@inproceedings{hendrycks2021math,
   228	  author    = {Hendrycks, Dan and Burns, Collin and Kadavath, Saurav and Arora, Akul and Basart, Steven and Tang, Eric and Song, Dawn and Steinhardt, Jacob},
   229	  title     = {Measuring Mathematical Problem Solving With the {MATH} Dataset},
   230	  booktitle = {Advances in Neural Information Processing Systems (NeurIPS) Datasets and Benchmarks Track},
   231	  year      = {2021}
   232	}
   233	
   234	@article{qwen2024qwen25,
   235	  author  = {{Qwen Team}},
   236	  title   = {{Qwen2.5} Technical Report},
   237	  journal = {arXiv preprint arXiv:2412.15115},
   238	  year    = {2024}
   239	}
PDF pages=10, References start on page=7, anonymity_checks=OK
VERIFY_NUMBERS PASS (47/47 checks OK, ZERO_ANONYMITY_HITS)
Title:           The Difficulty Confound: Separating Training Exposure, Shared Structure, and Optimization Budget from Intrinsic Task Complexity
Subject:         Proceedings of the International Conference on Machine Learning 2027
Keywords:        Benchmark Difficulty, Item Response Theory, Data Mixing Laws, Scaling Laws, Critical Batch Size, Machine Learning Evaluation
Author:          Anonymous Authors
Creator:         LaTeX with hyperref
Producer:        pdfTeX-1.40.26
CreationDate:    Fri Dec 25 15:52:32 2026 CST
ModDate:         Fri Dec 25 15:52:32 2026 CST
Custom Metadata: yes
Metadata Stream: no
Tagged:          no
UserProperties:  no
Suspects:        no
Form:            none
JavaScript:      no
Pages:           10
Encrypted:       no
Page size:       612 x 792 pts (letter)
Page rot:        0
File size:       389676 bytes
Optimized:       no
PDF version:     1.5
008                                                      Anonymous Authors1
          Anonymous Institution, Anonymous City, Anonymous Region,         and pretrained large language models (LLMs).
050   Anonymous Country. Correspondence to: Anonymous Author               We test both extremes through a replay-verified
      Preliminary work. Under review by the International Conference
      Chawla, K., Sahai, A., DePavia, M., Sundar, S., Miranda, B.,
412     H., Brahman, F., Miranda, L. J. V., Liu, A., Dziri, N., Lyu,                                                                                   Misra, V. Grokking: Generalization beyond overfit-
425     L., Yuksekgonul, M., Suzgun, M., Kim, N., Guha, N.,                                                                                          Schaeffer, R., Miranda, B., and Koyejo, S. Are emergent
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

web search: 
web search: site:icml.cc ICML 2027 call for papers author instructions review criteria ...
exec
/bin/zsh -lc 'e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; nl -ba $p/references.bib | sed -n '"'109,135p'; cd experiments/26_*/expt_v1; ls; grep -nE 'B128|law_|subgrid_a|tstar|fit_|"'^import |''^from '"' analyze26.py; head -85 config*.json; cd ../../; ls -d 3*; ls 31_*; ls 35_*; ls 13_*/expt_v1/results/gpu; ls 22b_*/expt_v1/results_farmshare; ls 29_*/expt_v1/results | head" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 525ms:
   109	@inproceedings{bengio2009curriculum,
   110	  author    = {Bengio, Yoshua and Louradour, J{\'e}r{\^o}me and Collobert, Ronan and Weston, Jason},
   111	  title     = {Curriculum Learning},
   112	  booktitle = {Proceedings of the 26th International Conference on Machine Learning (ICML)},
   113	  pages     = {41--48},
   114	  year      = {2009}
   115	}
   116	
   117	@article{power2022grokking,
   118	  author  = {Power, Alethea and Burda, Yuri and Edwards, Harri and Babuschkin, Igor and Misra, Vedant},
   119	  title   = {Grokking: Generalization Beyond Overfitting on Small Algorithmic Datasets},
   120	  journal = {arXiv preprint arXiv:2201.02177},
   121	  year    = {2022}
   122	}
   123	
   124	@inproceedings{schaeffer2023mirage,
   125	  author    = {Schaeffer, Rylan and Miranda, Brando and Koyejo, Sanmi},
   126	  title     = {Are Emergent Abilities of Large Language Models a Mirage?},
   127	  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
   128	  volume    = {36},
   129	  year      = {2023}
   130	}
   131	
   132	@article{kaplan2020scaling,
   133	  author  = {Kaplan, Jared and McCandlish, Sam and Henighan, Tom and Brown, Tom B. and Chess, Benjamin and Child, Rewon and Gray, Scott and Radford, Alec and Wu, Jeffrey and Amodei, Dario},
   134	  title   = {Scaling Laws for Neural Language Models},
   135	  journal = {arXiv preprint arXiv:2001.08361},
__pycache__
analyze26.py
concepts26.py
config.json
prep
report26.py
results
results_check.json
run26.py
test_exp26.py
verify26.py
6:import argparse
7:import csv
8:import json
9:import math
10:import sys
11:from collections import defaultdict
12:from pathlib import Path
14:import numpy as np
15:from scipy.optimize import least_squares, minimize
23:import analyze24 as A24  # noqa: E402
65:    y, st = A24.tstar(pts, eps)
71:def tstar_table(runs, eps, T_cap):
86:def subgrid_a_rows(tab):
135:def fit_two_term_stratum(alphas, mean_lnT):
147:    fit_B = int(cfg['analysis']['fit_batch_docs'])
149:    # Fit per (size, K) on B = fit_B
152:        if r['batch_docs'] == fit_B and r['arm'] in ('none', 'hmm'):
159:    law_params = {}
165:        lp0, lp1 = fit_two_term_stratum(al, yl)
166:        law_params[f'{size}|{K}'] = (lp0, lp1)
175:        lp0, lp1 = law_params[f"{r['size']}|{r['K']}"]
176:        pred_step[idx] = np.logaddexp(lp0 + math.log(r['batch_docs'] / float(fit_B)), lp1 - math.log(r['alpha']))
183:    return rmse_step, rmse_tok, red, law_params
190:    rows_a = subgrid_a_rows(tab)
193:    def fit_tobit(key, X, y, st, rs):
202:    b = fit_tobit(('eB_a1', 'pooled'), X, y, st, r_a1)
213:            b = fit_tobit(('ea_A', arm, B), X, y, st, rs)
224:    rmse_step, rmse_tok, red, law_params = g3_backtest(cfg, rows_a, wt)
228:    fits[('law_B128',)] = law_params
235:    b_vt = fit_tobit(('ea_B', 'val_tuned'), X, y, st, rs_vt)
236:    out['e_alpha|hmm|B128_val_tuned'] = float(-b_vt[2])
240:    b_ref = fit_tobit(('ea_B', 'ref4x'), X, y, st, rs_ref)
241:    out['e_alpha|hmm|B128_x4'] = float(-b_ref[2])
242:    out['G5'] = out['e_alpha|hmm|B128_val_tuned'] - out['e_alpha|hmm|B128_x4']
249:            bz = fit_tobit(('eB_a1', size), X, y, st, r_sz)
256:                    bz = fit_tobit(('ea_A', arm, B, size), X, y, st, rs)
265:                bm = fit_tobit(('ea_B', 'fixed', float(m)), X, y, st, rs_m)
266:                out[f'e_alpha|hmm|B128_x{m:g}'] = float(-bm[2])
268:                out[f'e_alpha|hmm|B128_x{m:g}'] = float('nan')
273:        b_tt = fit_tobit(('ea_B', 'test_tuned'), X, y, st, rs_tt)
274:        out['e_alpha|hmm|B128_test_tuned'] = float(-b_tt[2])
275:        out['G5_same_split_diagnostic'] = out['e_alpha|hmm|B128_test_tuned'] - out['e_alpha|hmm|B128_x4']
290:    starts_tobit = {k: v for k, v in starts.items() if k != ('law_B128',)}
370:    starts_tobit = {k: v for k, v in fits.items() if k != ('law_B128',)}
387:    rows_a = subgrid_a_rows(tab)
393:        if key == ('law_B128',):
394:            fit_B = int(cfg['analysis']['fit_batch_docs'])
401:                            and r['batch_docs'] == fit_B and r['arm'] in ('none', 'hmm') and r['alpha'] == a]
411:                    bad.append(dict(fit=f'law_B128|{sk}', rel=rel))
455:        val_lr_choice_B128={'|'.join(map(str, k)): v for k, v in sorted(val_choice.items())},
459:        law_B128_params={k: dict(T0_tokens=math.exp(v[0]), T1_tokens=math.exp(v[1]),
461:                         for k, v in sorted(fits[('law_B128',)].items())},
464:        p, _, _ = stats(cfg, tstar_table(runs, eps, T_cap), full=False)
472:    rep['independent_fit'] = independent_check(cfg, tab, fits, val_choice, cfg['analysis']['independent_fit_tol'])
485:    tab = tstar_table(runs, cfg['analysis']['eps_star'], cfg['grid']['T_checkpoints'][-1])
486:    with open(res / 'tstar.csv', 'w', newline='') as f:
{
 "source": {
  "comment": "Targets and disjoint pools imported read-only from Experiment 24/25; model/stream/eval from Experiment 13-GPU",
  "exp13_dir": "13_ginc_hmm_complexity_vs_alignment/expt_v1",
  "exp24_dir": "24_similarity_alignment_complexity/expt_v1",
  "exp24_tasks": "24_similarity_alignment_complexity/expt_v1/results/tasks.json",
  "exp25_dir": "25_alpha_elasticity_diagnosis/expt_v1"
 },
 "concepts": {
  "levels": [8, 32],
  "targets_per_level": 2,
  "target_ids": ["hmm_n008_t1", "hmm_n008_t2", "hmm_n032_t1", "hmm_n032_t2"],
  "pilot_id": "hmm_n032_p1",
  "pool_similarity": "disjoint",
  "pool_size": 4,
  "doc_len": 128,
  "V_model_tokens": 300
 },
 "eval": {
  "eval_seed": 20261020,
  "eval_docs_per_target": 1024,
  "val_seed": 20261201,
  "val_docs_per_target": 256,
  "distractor_eval_docs": 64,
  "slices": {"early": [1, 16], "middle": [17, 64], "late": [65, 128], "all": [1, 128]}
 },
 "smoke": {
  "seed": 26999,
  "T_checkpoints": [262144, 524288, 1048576]
 },
 "pilot": {
  "seed": 26919,
  "target_id": "hmm_n032_p1",
  "arm": "hmm",
  "alpha": 0.25,
  "sizes": ["S", "M"],
  "batch_docs_list": [16, 64, 128],
  "lr_multipliers": [0.25, 0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0],
  "T_checkpoints": [262144, 1048576, 4194304, 16777216],
  "tie_bits": 0.005
 },
 "grid": {
  "sizes": ["S", "M"],
  "batch_docs_list": [16, 64, 128],
  "arms": ["hmm", "masked"],
  "alphas": [0.1, 0.25, 1.0],
  "subgrid_a_cells": [["none", 1.0], ["hmm", 0.25], ["hmm", 0.1], ["masked", 0.25], ["masked", 0.1]],
  "subgrid_b_batch_docs": 128,
  "subgrid_b_cells": [["none", 1.0], ["hmm", 0.1]],
  "subgrid_b_lr_multipliers": [0.25, 4.0, 8.0, 16.0, 32.0],
  "reference_multiplier": 4.0,
  "seeds": [26101, 26202, 26303],
  "T_checkpoints": [262144, 524288, 1048576, 2097152, 4194304, 8388608, 16777216, 33554432, 67108864],
  "keep_checkpoints": [67108864]
 },
 "model": {
  "sizes": {"S": [4, 256, 4], "M": [8, 512, 8]},
  "max_positions": 128,
  "vocab": 301,
  "expected_params": {"S": 3269376, "M": 25439744},
  "expected_nonembedding": {"S": 3159552, "M": 25220096},
  "lr_table": {"S": 1e-3, "M": 6e-4},
  "betas": [0.9, 0.95],
  "weight_decay": 0.1,
  "grad_clip": 1.0,
  "warmup_steps": 200,
  "data_workers": 4,
  "eval_batch_docs": 256
 },
 "analysis": {
  "eps_star": 0.1,
  "eps_secondary": [0.05, 0.2],
  "analysis_seed": 26120126,
  "bootstrap_draws": 20000,
  "fit_batch_docs": 128,
  "heldout_batch_docs": [16, 64],
  "g1_min_eB": 0.25,
  "g1_falsified_max_eB": 0.1,
  "g2_min_delta": 0.1,
  "g2_falsified_max_est": 0.05,
  "g2_falsified_max_ci": 0.1,
  "g3_min_reduction": 0.25,
  "g3_falsified_max_ci": 0.1,
  "g5_min_delta": 0.05,
  "g5_falsified_max_ci": 0.05,
30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026
31_irt_difficulty_invariance_across_training_histories_start_11Dec2026
32_main_hypothesis_pooled_verdict_start_13Dec2026
33_overnight_g1_seeds12_and_paper_arxiv_edits_start_13Dec2026
34_width_vs_budget_reversal_trajectory_start_20Dec2026
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026
36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026
ARTIFACT_SHA256.json
HOW_TO_READ_RESULTS.md
PROTOCOL.md
QA_astra_ultra_11Dec2026.md
README.md
code
data
family_table.py
figures
independent_recompute
lean
models.txt
results
results.md
tests
ARTIFACT_SHA256.json
CKPT_exp35.md
PROTOCOL.md
README.md
__pycache__
analyze35.py
exp35_width_budget_trajectories.pdf
exp35_width_budget_trajectories.png
qa
raw
repro_check35.json
results.md
results_by_arm_width_step.csv
run35.py
summary35.json
test_exp35.py
verify35.py
acceptance_log.json
analysis.json
bootstrap.npz
checkpoint_sha256.json
data
distractor_loss.csv
fits.json
forecasts.csv
gates.json
manifest.json
metrics.csv
mixes.json
per_position.csv
posterior16.json
shards.json
tasks.json
verify_log.json
verify_log_skampere1.json
MANIFEST.sha256
analysis.json
feat
logs
replay_vis_real_k0_p0_s23101.json
runs_all.txt
runs_feat.txt
runs_vis_real.txt
runs_vis_shuf.txt
structure.json
vis_real
vis_shuf
acceptance_log.json
analysis.json
checkpoint_sha256.json
data
distractor_loss.csv
gates.json
manifest.json
metrics.csv
mixes.json
per_position.csv

web search: 
web search: https://arxiv.org/abs/2501.08496
codex
Lean 4.18.0 compiled all nine statements, and its axiom output matched the saved receipt byte for byte. The four exact-rational tests also passed. I’ll now check which claims the proofs cover and trace the held-out scores back to Experiment 26.
exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd experiments; nl -ba 26_*/expt_v1/analyze26.py | sed -n '47,95p;135,183p'; head -3 26_*/expt_v1/results/tstar.csv; grep -n -iE 'gate|seed|freeze|protocol|replic' 35_*/{results,PROTOCOL}.md | cut -c1-300 | head -32; ls 31_*/lean; cat 31_*/HOW_TO_READ_RESULTS.md | head -30; python3 -B -c 'import json,glob
for i in [13,24,25,26,29]:
 d=json.load(open(glob.glob(str(i)+\"_*/expt_v1/results/\"+(\"gpu/\" if i==13 else \"\")+\"analysis.json\")[0]))
 if i==26: print(d[\"reported\"][\"law_B128_params\"])
 g=d.get(\"gates\") or json.load(open(glob.glob(str(i)+\"_*/expt_v1/results/\"+(\"gpu/\" if i==13 else \"\")+\"gates.json\")[0]))
 print(i,{k:str(v)[:260] for k,v in g.items() if k.startswith(\"G\")})
'" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 196ms:
    47	        for r in csv.DictReader(f):
    48	            if r['slice'] != 'all':
    49	                continue
    50	            k = (r['size'], r['target_id'], int(r['batch_docs']), r['arm'],
    51	                 float(r['alpha']), float(r['lr_multiplier']), int(r['seed']))
    52	            T = int(r['T'])
    53	            runs[k]['pts'].append((T, float(r['learn_bits']), float(r['excess_bits']), float(r['ident_bits'])))
    54	            runs[k]['val_pts'].append((T, float(r['val_learn_bits']), float(r['val_excess_bits']),
    55	                                       float(r['val_ident_bits'])))
    56	    for d in runs.values():
    57	        d['pts'].sort()
    58	        d['val_pts'].sort()
    59	    return runs
    60	
    61	
    62	def crossing(pts, diverged, eps, T_cap):
    63	    if not pts:
    64	        return math.log(T_cap), 1
    65	    y, st = A24.tstar(pts, eps)
    66	    if diverged and st == 1:
    67	        return math.log(T_cap), 1
    68	    return y, st
    69	
    70	
    71	def tstar_table(runs, eps, T_cap):
    72	    out = []
    73	    for (size, tid, B, arm, alpha, m, seed), d in sorted(runs.items()):
    74	        y_test, st_test = crossing(d['pts'], d['diverged'], eps, T_cap)
    75	        y_val, st_val = crossing(d['val_pts'], d['diverged'], eps, T_cap)
    76	        out.append(dict(
    77	            size=size, target_id=tid, K=d['K'], batch_docs=B, arm=arm, alpha=alpha,
    78	            lr=m, seed=seed, subgrids='+'.join(d['subgrids']),
    79	            lnT=y_test, status=st_test, val_lnT=y_val, val_status=st_val,
    80	        ))
    81	    return out
    82	
    83	
    84	# ---------------------------------------------------------------- designs and fits
    85	
    86	def subgrid_a_rows(tab):
    87	    return [r for r in tab if 'A' in r['subgrids'].split('+')]
    88	
    89	
    90	def subgrid_b_rows(tab):
    91	    return [r for r in tab if 'B' in r['subgrids'].split('+')]
    92	
    93	
    94	def design_batch(rows, single_size=False):
    95	    """[S, M dummies (or 1), +ln B, +ln K] on alpha=1 rows."""
   135	def fit_two_term_stratum(alphas, mean_lnT):
   136	    """Fit ln(T0 + T1 / alpha) to per-alpha mean ln T* via nonlinear least squares on (ln T0, ln T1)."""
   137	    x = np.asarray(alphas, float)
   138	    y = np.asarray(mean_lnT, float)
   139	    fn = lambda p: np.logaddexp(p[0], p[1] - np.log(x)) - y  # noqa: E731
   140	    p0 = np.clip([float(y[x == 1.0][0]) if np.any(x == 1.0) else float(np.min(y)), float(np.min(y)) - 2.0], 0.0, 30.0)
   141	    sol = least_squares(fn, p0, bounds=([0.0, 0.0], [30.0, 30.0]), ftol=1e-14, xtol=1e-14, gtol=1e-14, max_nfev=10000)
   142	    return float(sol.x[0]), float(sol.x[1])
   143	
   144	
   145	def g3_backtest(cfg, rows_a, wt):
   146	    """Fit T*(128, alpha) = T0(128) + T1/alpha per (size, K) on B=128 (hmm + none), forecast held-out B in {16, 64}."""
   147	    fit_B = int(cfg['analysis']['fit_batch_docs'])
   148	    held_Bs = set(int(b) for b in cfg['analysis']['heldout_batch_docs'])
   149	    # Fit per (size, K) on B = fit_B
   150	    acc = defaultdict(lambda: [0.0, 0.0])
   151	    for r in rows_a:
   152	        if r['batch_docs'] == fit_B and r['arm'] in ('none', 'hmm'):
   153	            w = wt(r)
   154	            if w > 0:
   155	                a = acc[(r['size'], r['K'], r['alpha'])]
   156	                a[0] += w * r['lnT']
   157	                a[1] += w
   158	    strata = sorted({(k[0], k[1]) for k in acc})
   159	    law_params = {}
   160	    for size, K in strata:
   161	        pts = sorted((a, acc[(size, K, a)][0] / acc[(size, K, a)][1])
   162	                     for (sz, kk, a) in acc if sz == size and kk == K and acc[(size, K, a)][1] > 0)
   163	        al = [p[0] for p in pts]
   164	        yl = [p[1] for p in pts]
   165	        lp0, lp1 = fit_two_term_stratum(al, yl)
   166	        law_params[f'{size}|{K}'] = (lp0, lp1)
   167	
   168	    held = [r for r in rows_a if r['batch_docs'] in held_Bs and r['arm'] in ('none', 'hmm') and wt(r) > 0]
   169	    hw = np.array([wt(r) for r in held], float)
   170	    yh = np.array([r['lnT'] for r in held], float)
   171	    sth = np.array([r['status'] for r in held], int)
   172	    pred_step = np.empty(len(held), float)
   173	    pred_tok = np.empty(len(held), float)
   174	    for idx, r in enumerate(held):
   175	        lp0, lp1 = law_params[f"{r['size']}|{r['K']}"]
   176	        pred_step[idx] = np.logaddexp(lp0 + math.log(r['batch_docs'] / float(fit_B)), lp1 - math.log(r['alpha']))
   177	        pred_tok[idx] = np.logaddexp(lp0, lp1 - math.log(r['alpha']))
   178	    e_step = cens_resid(pred_step, yh, sth)
   179	    e_tok = cens_resid(pred_tok, yh, sth)
   180	    rmse_step = math.sqrt(float(np.sum(hw * e_step * e_step) / np.sum(hw)))
   181	    rmse_tok = math.sqrt(float(np.sum(hw * e_tok * e_tok) / np.sum(hw)))
   182	    red = 1.0 - rmse_step / rmse_tok if rmse_tok > 0 else float('nan')
   183	    return rmse_step, rmse_tok, red, law_params
size,target_id,K,batch_docs,arm,alpha,lr,seed,subgrids,lnT,status,val_lnT,val_status
M,hmm_n008_t1,8,16,hmm,0.1,4.0,26101,A,16.61348224963737,0,16.758594860438595,0
M,hmm_n008_t1,8,16,hmm,0.1,4.0,26202,A,16.449360287297825,0,16.506446879718418,0
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md:6:**Freeze commit:** `2a2939022ed729f92ecc443ab99a006a307a3669` (committed before any measured run).
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md:9:**Uncertainty:** 95% percentile intervals from paired seed-block bootstrap over `8` complete seeds (`20,000` draws, `rng = 20261225`, `p-val = n/a`).
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md:14:All four pre-registered gates (**G1, G2, G3, G4**) are **`SUPPORTED`**:
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md:16:1. **Causal autoregressive transformers show a pure budget-window shift with NO amplitude collapse at large width (`G1` & `G2` `SUPPORTED`):** Across `d_model in {32, 64, 96, 128, 384}`, peak mean pure compositi
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md:17:2. **Carry-marginal-matched MLPs (Study 06, Arm A) replicate the width-shifted finite window — and width `384` clears 10 pp early (`G3` `SUPPORTED`):** Peak step falls strictly monotonically across widths `32, 6
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md:22:## Pre-Registered Gates (Equal Prominence)
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md:24:| Gate | Arm & Criterion | Measured Result [95% CI] | Verdict |
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md:26:| **G1** | Arm B (Transformer): pooled gate passes at step 300, fails at step 1500, peak-step Spearman $\rho \le -0.80$ | Step 300: `15.24 / 15.18` pp (PASS); Step 1500: `4.06 / 0.85` pp (FAIL); $\rho = -0.975$ 
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md:27:| **G2** | Arm B (Transformer `d_model=384`): passes per-width 10-pp gate at $\ge 1$ checkpoint | Passes at steps `[50, 100, 150]`; peak at step `100`: `46.44 [39.73, 54.13]` / `68.20 [59.42, 76.43]` pp | **SUPP
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md:31:## Peak Reversal by Width (Descriptive Peaks; 95% Seed-Block Bootstrap CIs)
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md:48:- Runs executed on CUDA (`torch 2.5.1+cu124`, RTX A4000) and used a distinct per-width minibatch generator seed offset (`seed + 30000 + int(round(q * 1000)) + width`) relative to Studies 06 and 11, causing small
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md:50:- Peak steps are read on a fixed discrete checkpoint grid with pointwise 8-seed block intervals.
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/results.md:52:**TLDR-end:** [the-difficulty-confound: Exp 35] All four pre-registered gates (G1–G4) SUPPORTED (`VERIFY35 PASS`, 125/125 cells to `1e-9`): on causal transformers, peak pure reversal amplitude does not shrink wi
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:1:# Experiment 35 Protocol: Carry-Marginal-Matched MLP and Causal Transformer Width × Budget Reversal Trajectories
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:3:**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md>
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:12:2. **Causal autoregressive transformers (Arm B, Studies 10–11 setup):** Does tracing widths 32–384 across steps 50–3,000 on a single trajectory mechanistically unify Study 11 (calibrated `T_pre = 300`, pooled p
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:17:- **Data & splits:** Identical to `experiments/archive/06_compositional_carry_marginal_matched/expt_v1/config.json` (`digits = 3`, `split_seed = 20261026`, `180` eligible sums, `7,200` train pairs/mixture with 
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:18:- **Models & optimization:** Two-hidden-layer ReLU MLP, `widths = [32, 64, 96, 128, 384]`, `seeds = [6101, 6202, 6303, 6404, 6505, 6606, 6707, 6808]`, `warmup_steps = 500` on `q = 0.5`, then endpoint mixtures `
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:19:- **Checkpoints (13 steps, 80 trajectories = 8 seeds × 5 widths × 2 mixtures):**
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:24:- **Data & splits:** Identical to `experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/config.json` (`digits = 3`, `split_seed = 20261111`, `180` eligible sums, `7,200` train pairs/mixture
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:25:- **Models & optimization:** `AdditionTransformer` (2 layers, 4 heads, causal self-attention, MSB-first greedy decoding), `widths = [32, 64, 96, 128, 384]`, `seeds = [11101, 11202, 11303, 11404, 11505, 11606, 1
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:26:- **Checkpoints (12 steps, 80 trajectories = 8 seeds × 5 widths × 2 mixtures):**
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:38:- **Uncertainty:** 95% percentile intervals from paired seed-block bootstrap over the `8` complete seeds (`20,000` draws, `rng = 20261225`, `p-val = n/a`).
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:39:- **Per-width 10-point gate (exploratory adaptation of frozen bar):** Both `pure_low` and `pure_high` seed means `>= 10.0 pp` AND both 95% lower bounds `> 0`.
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:40:- **Pooled width-averaged gate (matching frozen Study 06/11 rule):** Width-averaged `pure_low` and `pure_high` `>= 10.0 pp`, both 95% lower bounds `> 0`, and positive seed-mean at all 5 widths.
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:42:## 4. Pre-Registered Gates (Equal Prominence)
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:44:- **G1 (Transformer finite window unifies Studies 11 & 10):** `SUPPORTED` iff on Arm B: (a) pooled pure gate passes at `step = 300` and fails by `step = 1500`, AND (b) peak mean alignment `(pure_low + pure_high
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:45:- **G2 (Transformer largest-width `d_model = 384` peak):** `SUPPORTED` iff `d_model = 384` passes the per-width 10-point pure gate at `>= 1` checkpoint in `[50..3000]`; `NOT_ESTABLISHED` otherwise (separating b
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:46:- **G3 (Study 06 carry-matched MLP finite-window replication):** `SUPPORTED` iff on Arm A: (a) every width in `{32, 64, 96, 128}` passes the per-width 10-point pure gate at `>= 1` checkpoint, (b) peak-alignment
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/PROTOCOL.md:52:- **Verification:** Independent plain-Python `verify35.py` (no shared analysis code) recomputing all seed means, pooled leads, and gate verdicts from raw per-cell JSONL/CSV outputs; `test_exp35.py` unit tests; 
DifficultyInvariance.lean
axioms_output_11Dec2026.txt
# How to read Experiment 31 results (additive audit note, 12-25-2026)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/HOW_TO_READ_RESULTS.md>

**As of:** 12-25-2026.

## Purpose

All original Experiment 31 files pinned in [ARTIFACT_SHA256.json](ARTIFACT_SHA256.json) remain byte-identical. This note records three non-substantive packaging/generator errata and the additive `G6a` exact-arithmetic check:

1. **Seeded exact-`Fraction` check for `G6a` (`lean/DifficultyInvariance.lean`):** [tests/test_g6a_lean_identity.py](tests/test_g6a_lean_identity.py) adds the deterministic seeded `pytest` check requested by `PROTOCOL.md` (exact `fractions.Fraction` verification of `logit_eq_effDiff` and `exposure_not_identified`, explicit failing counterexample for cross-mixture invariance, and Rasch `scoreFn` monotonicity + negative-$\tau^2$ counterexample). The original Lean 4 axiom receipt (`lean/axioms_output_11Dec2026.txt`) remains pinned unchanged.
2. **Known generator leftovers (already fixed in committed tables):**
   - `code/summarize_e3.py` writes merged-lineage matrix names verbatim; if regenerated directly, escape any pipe character or keep the committed Markdown tables in `results/e3/e3_tables.md` and `results.md`.
   - In `results.md`, the D3 step-1000 `G4b` cell is explicitly labeled `"not testable (G4a fails)"`, whereas the original generator emitted the raw boolean.
3. **External WILD response matrices (`F13` in [QA_astra_ultra_11Dec2026.md](QA_astra_ultra_11Dec2026.md)):** The WILD parquet inputs remain external to this repository, so `E3` summary counts verify against the committed JSONs rather than regenerating from raw parquet inside this checkout.
13 {'G1': "{'verdict': 'SUPPORTED', 'per_size': {'S': 'SUPPORTED', 'M': 'SUPPORTED', 'L': 'SUPPORTED'}}", 'G2': "{'verdict': 'NOT_ESTABLISHED', 'per_size': {'S': 'NOT_ESTABLISHED', 'M': 'NOT_ESTABLISHED', 'L': 'NOT_ESTABLISHED'}}", 'G3a': "{'verdict': 'NOT_ESTABLISHED', 'per_size': {'S': 'NOT_ESTABLISHED', 'M': 'NOT_ESTABLISHED', 'L': 'NOT_ESTABLISHED'}}", 'G3b': "{'verdict': 'NOT_ESTABLISHED', 'per_size': {'S': 'NOT_ESTABLISHED', 'M': 'NOT_ESTABLISHED', 'L': 'NOT_ESTABLISHED'}}", 'G4': "{'verdict': 'NOT_ESTABLISHED', 'per_size': {'S': 'NOT_ESTABLISHED', 'M': 'NOT_ESTABLISHED', 'L': 'NOT_ESTABLISHED'}}", 'G5': "{'verdict': 'SUPPORTED', 'per_size': {'S': 'SUPPORTED', 'M': 'SUPPORTED', 'L': 'SUPPORTED'}}", 'G6': "{'verdict': 'SUPPORTED'}"}
24 {'G1': "{'e_alpha': {'copy20': 0.1878532846131582, 'copy50': 0.5140069569336068, 'family': 0.5638387079828171, 'disjoint': 0.5217383720462915}, 'monotone': False, 'delta': 0.3338850874331333, 'ci95': [0.30710512530508044, 0.36145840939097773], 'per_seed': [0.344825480", 'G2': "{'E_disjoint': 0.8721482045987764, 'ci95_disjoint': [0.7959640992835636, 0.9841034745200318], 'E_copy20': 0.9252765913370401, 'ci95_copy20': [0.7079606527984932, 1.253366841774474], 'E': {'copy20': 0.9252765913370401, 'copy50': 1.104993032262685, 'family': 0.9", 'G3': "{'reduction': -0.29449751339770924, 'ci95': [-0.3579367454002349, -0.24287330396255258], 'rmse_alpha_only': 0.40960899905299286, 'rmse_similarity': 0.5302378307394239, 'per_seed': [-0.3106960959992495, -0.3075642529796796, -0.2678761033293775], 'threshold': 0.", 'G4': "{'e_K': {'copy20': 0.20302392427512628, 'copy50': 0.46516760008982044, 'family': 0.5772380519410772, 'disjoint': 0.5982221476753625}, 'ci95': {'copy20': [0.1495373276528936, 0.25827900307994484], 'copy50': [0.3947814105498846, 0.5371016178068858], 'family': [0", 'G5': "{'A': 0.1355438420551305, 'ci95_A': [0.1126717513078385, 0.1649630829246543], 'B': -0.02630149211718022, 'ci95_B': [-0.05258882163039154, -0.004608804762142849], 'delta': {'copy20': 0.04978062906948716, 'copy50': 0.16757936828935754, 'family': 0.18927152880654"}
25 {'G1': "{'claim': 'one learning rate for every alpha biases e_alpha down: tuned minus reference > 0', 'value': -0.018710823407813104, 'ci95': [-0.05006142973557415, 0.015090229123515098], 'per_seed': [-0.03108569964444602, -0.03303975124523367, -0.0049425339872096186]", 'G2': "{'claim': 'target-only learning is not purely token-limited: e_alpha(masked) < 1', 'value': 0.4379507100091895, 'ci95': [0.3906627658544415, 0.45781924738278174], 'per_seed': [0.44664366063980515, 0.4303170684643406, 0.4338091719569588], 'every_seed': True, 'v", 'G3': "{'claim': 'disjoint HMM distractors substitute for target data: e_alpha(masked) - e_alpha(hmm) > 0', 'value': 0.07310334232813687, 'ci95': [0.02445909669499352, 0.1043134567542911], 'per_seed': [0.09177951297339859, 0.084250346031288, 0.05276182670617591], 'ev", 'G4': "{'claim': 'the substitution is sequential structure: e_alpha(iid) - e_alpha(hmm) > 0', 'value': 0.08821600132004703, 'ci95': [0.04271741928679823, 0.13075905029732582], 'per_seed': [0.09109660679780535, 0.10981836194009803, 0.054730036687733186], 'every_seed':", 'G5': "{'claim': 'the bill has a share-independent part: e_alpha below alpha 0.2 exceeds e_alpha above', 'value': 0.43816145371934, 'ci95': [0.370399778271951, 0.5654087145420681], 'per_seed': [0.5103998535725082, 0.47863847772478857, 0.4443353652012084], 'every_seed"}
{'M|32': {'T0_tokens': 22141614.349980947, 'T1_tokens': 2098802.021759381, 'T0_share_alpha1': 0.9134172454147207}, 'M|8': {'T0_tokens': 19300402.654188327, 'T1_tokens': 1.0, 'T0_share_alpha1': 0.9999999481876122}, 'S|32': {'T0_tokens': 5554312.989468297, 'T1_tokens': 3568715.376272932, 'T0_share_alpha1': 0.6088233826309077}, 'S|8': {'T0_tokens': 7275580.78549806, 'T1_tokens': 1380084.2987723842, 'T0_share_alpha1': 0.8405571050478432}}
26 {'G1': "{'claim': 'all-target data bill scales up with batch size: e_B(alpha=1) > 0.25', 'value': 0.6190673911749283, 'ci95': [0.5759676862949751, 0.6734518644908815], 'per_seed': [0.578304398237764, 0.6405339464727283, 0.6383634723414178], 'verdict': 'SUPPORTED'}", 'G2': "{'claim': 'disjoint-HMM target-share elasticity rises at small batch: e_alpha(hmm, B=16) - e_alpha(hmm, B=128) >= 0.10', 'value': 0.3104040163450075, 'ci95': [0.18889389190388273, 0.44509982423205263], 'per_seed': [0.2561455795905209, 0.38488842211774327, 0.28", 'G3': "{'claim': 'zero-shot critical-batch step law T0(128)*(B/128)+T1/alpha beats fixed-token-floor null on held-out B in {16, 64}', 'value': 0.2987432113029317, 'ci95': [0.04858767863653113, 0.4389416589835651], 'per_seed': [0.19842724965605696, 0.37410608698904035", 'G4': "{'claim': 'pure-batch masked target-share elasticity rises at small batch: e_alpha(masked, B=16) - e_alpha(masked, B=128) >= 0.10', 'value': 0.23301034112600988, 'ci95': [0.0843659128701355, 0.2901359815313419], 'per_seed': [0.2965068352370299, 0.1541136645082", 'G5': "{'claim': 'extended validation-tuned LR [0.25x..32x] at B=128 raises e_alpha(hmm) over fixed 4x by >= 0.05', 'value': 0.1499888881592124, 'ci95': [0.08407144869566274, 0.23133513846717668], 'per_seed': [0.12656595545724958, 0.19203957417068707, 0.0959071076836"}
29 {'G1': "{'claim': 'all-target data bill scales up with batch size under cosine decay: e_B(cosine, alpha=1) > 0.25', 'value': 0.5901001913185733, 'ci95': [0.5534406280540546, 0.6525461898459457], 'per_replicate': [0.6575082203046907, 0.5784228440592305, 0.5511256815544", 'G2': "{'claim': 'target-share elasticity rises at small batch under cosine decay: e_alpha(cosine, B=16) - e_alpha(cosine, B=128) >= 0.10', 'value': 0.10774657246651698, 'ci95': [0.058142194107334566, 0.1618813006180812], 'per_replicate': [0.18656695361271514, 0.0655", 'G3': "{'claim': 'B=128 dilution elasticity is schedule-invariant within (-0.15, +0.15): e_alpha(cosine, 128) - e_alpha(constant, 128)', 'value': 0.10570203211159623, 'ci95': [0.04558569018337144, 0.16063274389184318], 'per_replicate': [0.07031747210029621, 0.1174292", 'G4': "{'claim': 'B=16 dilution elasticity is schedule-invariant within (-0.15, +0.15): e_alpha(cosine, 16) - e_alpha(constant, 16)', 'value': -0.23352300568474416, 'ci95': [-0.27494598093641287, -0.16514706237674381], 'per_replicate': [-0.16483101854614868, -0.27494", 'G5': "{'claim': 'zero-shot critical-batch step law under cosine decay beats token-floor law on held-out B=16 by >= 0.20', 'value': 0.4278679816098192, 'ci95': [0.3888666830452674, 0.49762083413226543], 'per_replicate': [0.4821558525243379, 0.46112990082649563, 0.396"}

web search: 
web search: 
web search: site:icml.cc ICML 2027 call for papers author instructions review criteria ...
web search: https://arxiv.org/abs/2403.16952
exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; python3 -B -c 'import csv,glob,json,collections,numpy as np,math
d=glob.glob(\"experiments/26_*/expt_v1/results/\")[0]
p=json.load(open(d+\"analysis.json\"))[\"reported\"][\"law_B128_params\"]
s=json.load(open(glob.glob(\"experiments/36_*/summary36.json\")[0]))[\"collapse\"]
a=[]
for r in csv.DictReader(open(d+\"tstar.csv\")):
 if \"A\" not in r[\"subgrids\"]:continue
 cell=r[\"size\"]+\"|\"+r[\"K\"]; b=int(r[\"batch_docs\"]);t=p[cell][\"T0_tokens\"]*b/128; u=float(r[\"alpha\"])*t/p[cell][\"T1_tokens\"]; y=float(r[\"lnT\"])-math.log(t)
 a.append((b,cell,r[\"arm\"],int(r[\"status\"]),int(r[\"seed\"]),u,y,math.log1p(1/u),math.log(t)))
print(collections.Counter((r[0],r[3]) for r in a))
for name,f in [(\"held int\",lambda r:r[0]"'!=128 and r[1]!="M|8"),("in int",lambda r:r[0]==128 and r[1]!="M|8"),("all",lambda r:r[0]!=128),("M8",lambda r:r[1]=="M|8" and r[0]!=128),("B16",lambda r:r[0]==16 and r[1]!="M|8"),("B64",lambda r:r[0]==64 and r[1]!="M|8")]:
 z=[r for r in a if f(r) and not r[3]]
 bl=np.array([[(1,y,y*y,(y-yh)**2) for b,c,arm,st,seed,u,y,yh,t in z if seed==sd] and np.sum([(1,y,y*y,(y-yh)**2) for b,c,arm,st,seed,u,y,yh,t in z if seed==sd],axis=0) for sd in sorted(set(r[4] for r in z))])
 def met(x):
  n,m,ss,err=x.T;return np.sqrt(err/n),1-err/(ss-m*m/n)
 print(name,len(z),collections.Counter(r[2] for r in z),met(bl.sum(0)), "clipped",sum(not(.06<=r[5]<=25 and .55<=math.exp(r[6])<=22) for r in z))
 print("raw log T R2",1-sum((r[6]-r[7])**2 for r in z)/len(z)/np.var([r[6]+r[8] for r in z]))
 for j in range(2):
  start={"held int":25,"in int":27,"all":29}.get(name,30); idx=np.random.default_rng(20261200+start+j).integers(0,3,(20000,3));ci=np.percentile(met(bl[idx].sum(1))[j],[2.5,97.5])
  print(ci,end=" ")
  if start<=29:
   ref=list(s.values())[2+(start-25)//2];key=("log_rmse","log_r2")[j]
   if key in ref: assert abs(met(bl.sum(0))[j]-ref[key])<1e-9 and max(abs(ci-ref[key+"_ci95"]))<1e-9
 print()
print("all checks passed")'"'" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 740ms:
Counter({(16, 0): 116, (64, 0): 112, (128, 0): 109, (128, 1): 11, (64, 1): 8, (16, 1): 4})
held int 168 Counter({'hmm': 72, 'masked': 60, 'none': 36}) (np.float64(0.4021961575349847), np.float64(0.8190945072500255)) clipped 24
raw log T R2 0.709834763534877
[0.39564236 0.4105784 ] [0.79484277 0.82989389] 
in int 79 Counter({'hmm': 34, 'masked': 27, 'none': 18}) (np.float64(0.27720739309146836), np.float64(0.749331130542749)) clipped 0
raw log T R2 0.792572249733034
[0.25009984 0.30455985] [0.72091118 0.77911887] 
all 228 Counter({'hmm': 96, 'masked': 84, 'none': 48}) (np.float64(0.6641977323727374), np.float64(0.4936757365596217)) clipped 84
raw log T R2 0.12478276730472004
[0.66196211 0.66615252] [0.45250793 0.51909612] 
M8 60 Counter({'hmm': 24, 'masked': 24, 'none': 12}) (np.float64(1.106105730768081), np.float64(-1.8221495321530865)) clipped 60
raw log T R2 -2.466267395142049
[1.09192352 1.11713599] [-2.08752094 -1.65690276] 
B16 86 Counter({'hmm': 36, 'masked': 32, 'none': 18}) (np.float64(0.4246714989269615), np.float64(0.7882577836348965)) clipped 24
raw log T R2 0.7236290668195253
[0.41246863 0.43149502] [0.78142277 0.79766009] 
B64 82 Counter({'hmm': 36, 'masked': 28, 'none': 18}) (np.float64(0.37718837893598556), np.float64(0.6853533168889966)) clipped 0
raw log T R2 0.6231006192593984
[0.35310216 0.40860893] [0.57104818 0.72965075] 
all checks passed

web search: 
web search: 
web search: 
web search: https://icml.cc/Conferences/2027/AuthorInstructions
web search: site:proceedings.mlr.press "tinyBenchmarks" ICML pages Polo 2024
web search: 'item response theory' in https://arxiv.org/pdf/2211.09110
exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd experiments; grep -nE 'G[1-7]|jackknife|permut|D3|0\\.467' 31_*/results.md | head -38 | cut -c1-420; grep -nE 'theorem|lemma|def |sorry|axiom' 31_*/lean/*.lean; ls 24_*/; grep -nE 'verdict|G[1-5]|NOT_' 24_*/expt_v1/results/gates.json | head -30; ls 22b_*; grep -inE 'bootstrap|draws|G[1-5]|R\\"'^2'"' 22b_*/RESULTS.md | head -16; grep -inE 'bootstrap|draws' {13_*,24_*,25_*,26_*,29_*}/expt_v1/config*.json | cut -c1-200; head -22 30_*/results.md; grep -nE 'WILD|CIT|https' 31_*/README.md | head -10" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 221ms:
5:- **Within the two main arithmetic datasets, item difficulty does not carry over between training mixtures.** D1 (archive 03) and D2 (archive 06), lowest (0.10) versus highest (0.90) mixture at step 3000: a difficulty fitted on the other mixture predicts held-out answers worse than a difficulty fitted on the same mixture by **0.467 nats of cross-entropy (95% interval 0.432 to 0.502) in D1 and 0.300 (0.265 to 0.335)
6:- **Most of the gap is a shift per item type**: a stratum-specific ability (one ability per predefined item regime: zero-carry versus two-carry items in D1; single-carry versus the combined zero- and two-carry regime in D2 and D3, so this is a training-regime shift, not a monotone complexity scale) removes 95% (D1, interval 0.946 to 0.961) and 88% (D2, 0.846 to 0.913) of it (G4b, threshold 75%). But item-level depa
7:- **D3 (archive 07, pretraining histories; secondary, descriptive) falls below the 0.05-nat decision threshold during adaptation (invariance is not established)**: CE gap 0.806 at step 0, 0.208 at 100, 0.073 at 300, **0.010 (0.006 to 0.013) at step 1000**, below the 0.05 threshold; G2a, G2b, G3a, G4a fail to reject invariance, G3b passes; Mantel-Haenszel flags 2.5% and LR-DIF 12.6% of items, MH matches the simulate
8:- **Real LLMs (E3, 65 models, 26 benchmark matrices): G7 fails.** 2 of 26 matrices are significant after Holm correction (3 of 26 with one model per lineage), 9 of 26 at unadjusted 0.05; the pass line is 9 significant after Holm. Median T (within-family minus between-family Spearman agreement) is 0.022. Only two families (Qwen, Yi) are eligible, so the power is limited and this does not show that real LLM families 
9:- **Simulation (E2, partial: 25,025 of 86,000 replicates; 54 of 226 cells complete)** calibrates the gates: with no exposure effect (8,000 replicates in 8 cells, plus QA cells) G2a, G2b, G3a, G4a and G4b reject in at most 0.5% of replicates in every cell; real ability differences between groups (impact cells, no exposure effect) do not trigger them either. A gap of 0.07 to 0.08 nats (gamma 0.5) is detected in at le
13:| H | Gate | D1 (step 3000) | D2 (step 3000) | D3 (step 1000, secondary) | Verdict |
16:| H2 | G2a: r_x <= 0.5 c, upper limit below | pass (r_x -0.720, c 0.919) | pass (-0.343, 0.831) | fail (0.593, 0.665) | Confirmed in D1, D2 |
17:| H2 | G2b: within strata, r_x lower limit > 0 and r_x/c upper limit < 0.9 | pass (both strata) | pass (both strata; limits 0.87 and 0.82) | fail | Confirmed in D1, D2 |
18:| H3 | G3a: SS(group x stratum) >= 2 SS(stratum) | pass (ratio 794) | pass (73) | fail | Confirmed in D1, D2 |
19:| H3 | G3b: group x item within stratum / item within stratum < 0.25 | **fail** 0.604 | **fail** 0.409 | pass 0.133 | **Missed in D1, D2** |
20:| H4 | G4a: CE gap >= 0.05, interval above 0 | pass 0.467 | pass 0.300 | fail 0.010 | Confirmed in D1, D2 |
21:| H4 | G4b: stratum-specific ability removes >= 75% | pass 0.954 | pass 0.880 | not testable (G4a fails) | Confirmed: a shift per item type dominates |
22:| H5 | G5: balanced group, extra ability per type buys < 0.01 nats | pass (-0.0003, upper -0.0002) | pass (0.0005, upper 0.0010) | pass (0.0002) | Confirmed |
23:| H6 | G6a Lean 4 identity; G6b simulation | G6a: stored Lean axioms receipt, no sorry; the seeded pytest the protocol asks for is not included and the compiler environment is not pinned; G6b: not evaluated (grid partial) | | | G6a: receipt stored, not recompiled in QA |
24:| H7 | G7 at least 9 of 26 Holm-significant | | | 2 of 26 | Not passed (prior was 30% pass) |
27:D1 and D2 are the primary and replication datasets; D3 is secondary and descriptive per the protocol. The pass or fail pattern follows the direction rules stated in the protocol (G2a, G2b, G3a, G4a, G4b pass = non-invariance found; G3b, G5 pass = invariant picture).
31:Each dataset has 5 groups (training mixtures or pretraining histories) of 40 models (8 seeds x 5 widths; a seed block is the 5 widths of one seed) answering the same 1,872 (D1) or 2,880 (D2, D3) addition items. Difficulty is a Rasch (one-parameter IRT) fit by marginal maximum likelihood; cross-fits use 4 seed blocks to fit and the other 4 to test, 70 ordered splits, 5 random item halves each. Intervals are leave-o
36:Gap = other-mixture minus same-mixture cross-fit CE (nats; positive = a difficulty fitted on the other mixture predicts worse). 95% jackknife intervals over 8 seed blocks.
38:| set | step | CE gap [CI] | Brier gap | TVD gap (5-model-block mean) | G4a | ratio (G4b) [CI] | G4b | cross-group Spearman (Pearson) | within-group ceiling | G2a | G2b | MH>5% | LR>5% |
42:| D1 | 3000 (primary) | 0.467 [0.432, 0.502] | 0.125 | 0.154 | True | 0.954 [0.946, 0.961] | True | -0.720 (-0.611) | 0.919 | True | True | 0.760 | 0.850 |
46:| D3 | 0 | 0.806 [0.786, 0.827] | 0.236 | 0.291 | True | 0.923 [0.910, 0.937] | True | -0.532 (-0.524) | 0.914 | True | True | 0.935 | 0.974 |
47:| D3 | 100 | 0.208 [0.194, 0.222] | 0.065 | 0.089 | True | 0.844 [0.810, 0.878] | True | 0.057 (0.117) | 0.831 | True | False | 0.568 | 0.701 |
48:| D3 | 300 | 0.073 [0.065, 0.082] | 0.023 | 0.031 | True | 0.767 [0.717, 0.817] | True | 0.415 (0.463) | 0.775 | False | False | 0.269 | 0.383 |
49:| D3 | 1000 (primary) | 0.010 [0.006, 0.013] | 0.003 | 0.004 | False | 0.355 [0.202, 0.508] | not testable (G4a fails) | 0.593 (0.647) | 0.665 | False | False | 0.025 | 0.126 |
53:| set | step | G3a diff of SS(group x stratum) minus 2 x SS(stratum) [CI] | G3a | G3b ratio [CI] | G3b | G5 CE(1PL) minus CE(stratum-1PL) [CI] | H1 order ok (all mixtures) |
61:| D3 | 0 | 334.577 [306.617, 362.536] | True | 0.375 [0.333, 0.416] | False | 0.000 [-0.000, 0.001] | True |
62:| D3 | 100 | 58.353 [47.245, 69.461] | True | 0.207 [0.175, 0.240] | True | 0.001 [-0.000, 0.002] | True |
63:| D3 | 300 | 12.689 [7.466, 17.913] | True | 0.144 [0.120, 0.169] | True | 0.001 [-0.000, 0.001] | True |
64:| D3 | 1000 | -1.394 [-2.028, -0.761] | False | 0.133 [0.110, 0.155] | True | 0.000 [-0.000, 0.001] | True |
68:- D1 step 3000: LR 36470.8, permutation p 0.0078
69:- D2 step 3000: LR 39148.9, permutation p 0.0078
70:- D3 step 1000: LR 3670.7, permutation p 0.0078
72:Notes. The Andersen-type test is the marginal-likelihood version, not Andersen's conditional-likelihood test (declared deviation; conditional maximum likelihood was not implemented). Its p-value 0.0078 (1/128) is the smallest value the 256 within-seed label flips can give, so it states the direction only. At step 300 G4b fails in D1 and D2 (ratio 0.66 and 0.65): early in training the gap is partly item-level. Step
76:T is within-family minus between-family Spearman agreement of item accuracy (positive: models of one family agree with each other more than with the other family); null from 20,000 label permutations inside ability terciles; T averages exact 3-versus-3 statistics over 200 random six-model Qwen subsets; the implemented null fixes one six-Qwen plus six-Yi subset for all 20,000 permutations (deviates from Amendment 1
80:Testable matrices 26; significant after Holm over 26: 2; unadjusted p <= 0.05: 9; G7 threshold 9; G7 pass: False; median T 0.0215.
113:Testable matrices 26; significant after Holm over 26: 3; unadjusted p <= 0.05: 9; G7 threshold 9; G7 pass: False; median T 0.0192.
147:Columns are shares of replicates in which each gate passes (the gate finds non-invariance for G2a, G2b, G3a, G4a, G4b, the Holm columns and G7; it finds the invariant picture for G3b and G5), with the Monte Carlo standard error. "MH p<.05" and "LR p<.05" are the mean shares of items flagged. CE gap = other-group minus same-group cross-fit cross-entropy in nats, mean over replicates. Cell names: null = gamma 0 (no
149:| cell | reps/target | G2a | G2b | G3a | G3b | G4a | G4b | G5 | MH holm | LR holm | MH p<.05 | LR p<.05 | G7 | CE gap |
4:# Two lemmas behind the IRT invariance experiment (matrix-likelihood statements)
19:noncomputable def logit (a θ c γ x : ℝ) : ℝ := a * (θ - c) + γ * x
22:noncomputable def effDiff (a c γ x : ℝ) : ℝ := c - γ * x / a
24:theorem logit_eq_effDiff (a θ c γ x : ℝ) (ha : a ≠ 0) :
31:noncomputable def bernLL (y η : ℝ) : ℝ := y * η - Real.log (1 + Real.exp η)
39:noncomputable def matLL {T : Type*} (Y : I → J → ℝ) (θ : I → ℝ) (a c : J → ℝ) (γ : ℝ) (t : J → T) (E : T → ℝ) : ℝ :=
44:theorem matLL_depends_only_on_effDiff {T : Type*} (Y : I → J → ℝ) (θ : I → ℝ) (a c c' : J → ℝ) (γ γ' : ℝ)
53:theorem exposure_not_identified {T : Type*} (Y : I → J → ℝ) (θ : I → ℝ) (a c : J → ℝ) (γ γ' : ℝ)
67:noncomputable def sig (x : ℝ) : ℝ := 1 / (1 + Real.exp (-x))
69:theorem sig_strictMono : StrictMono sig := by
77:theorem expectedScore_strictAnti (θ : ℝ) : StrictAnti (fun b : ℝ => sig (θ - b)) := by
85:noncomputable def scoreFn (N θ : Q → ℝ) (τ2 : ℝ) (b : ℝ) : ℝ := ∑ q, N q * sig (θ q - b) - b / τ2
87:theorem scoreFn_strictAnti (N θ : Q → ℝ) (hN : ∀ q, 0 ≤ N q) (τ2 : ℝ) (hτ : 0 < τ2) :
100:theorem difficulty_order_opposite_to_score (N θ : Q → ℝ) (hN : ∀ q, 0 ≤ N q) (τ2 : ℝ) (hτ : 0 < τ2)
113:#print axioms DifficultyInvariance.logit_eq_effDiff
114:#print axioms DifficultyInvariance.matLL_depends_only_on_effDiff
115:#print axioms DifficultyInvariance.exposure_not_identified
116:#print axioms DifficultyInvariance.sig_strictMono
117:#print axioms DifficultyInvariance.expectedScore_strictAnti
118:#print axioms DifficultyInvariance.scoreFn_strictAnti
119:#print axioms DifficultyInvariance.difficulty_order_opposite_to_score
ARTIFACT_SHA256.json
CKPT_exp24.md
PROTOCOL.md
README.md
RESULTS_similarity_alignment.md
expt_v1
launch
similarity_alignment_results.pdf
similarity_alignment_results.png
3: "verdicts": {
4:  "G1": "NOT_ESTABLISHED",
5:  "G2": "NOT_ESTABLISHED",
6:  "G3": "NOT_ESTABLISHED",
7:  "G4": "SUPPORTED",
8:  "G5": "NOT_ESTABLISHED"
11:  "G1": {
30:   "verdict": "NOT_ESTABLISHED"
32:  "G2": {
64:   "verdict": "NOT_ESTABLISHED",
67:  "G3": {
82:   "verdict": "NOT_ESTABLISHED"
84:  "G4": {
130:   "verdict": "SUPPORTED"
132:  "G5": {
164:   "verdict": "NOT_ESTABLISHED"
PROTOCOL.md
README.md
RESULTS.md
compare_runs.py
compare_runs.txt
expt_v1
launch
results_mercury1_full.md
results_shard0of8_mercury1.md
13_ginc_hmm_complexity_vs_alignment/expt_v1/config.json:11:  "bootstrap_draws": 20000, "n_starts": 64,
24_similarity_alignment_complexity/expt_v1/config.json:45:  "analysis_seed": 24110326, "bootstrap_draws": 20000,
25_alpha_elasticity_diagnosis/expt_v1/config.json:44:  "analysis_seed": 25110826, "bootstrap_draws": 20000,
26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1/config.json:74:  "bootstrap_draws": 20000,
29_cosine_decay_vs_constant_alpha_elasticity_start_03Dec2026/expt_v1/config.json:82:  "bootstrap_draws": 20000,
zsh:1: no matches found: 30_*/results.md
3:**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/31_irt_difficulty_invariance_across_training_histories_start_11Dec2026/README.md>
10:- Design: E2 simulation (calibration and minimum detectable effect; 25,025 of 86,000 planned replicates, the rest listed in results.md), E1 on archive 03, 06, 07 checkpoints, E3 on WILD. E4 (GPU) was not run.

web search: 
web search: https://icml.cc/Conferences/2027/UseOfGenerativeAIByAuthors
exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; python3 -B -c 'import csv,glob,json,collections,numpy as np,math
d=glob.glob(\"experiments/26_*/expt_v1/results/\")[0]
p=json.load(open(d+\"analysis.json\"))[\"reported\"][\"law_B128_params\"]
s=json.load(open(glob.glob(\"experiments/36_*/summary36.json\")[0]))[\"collapse\"]
a=[]
for r in csv.DictReader(open(d+\"tstar.csv\")):
 if \"A\" not in r[\"subgrids\"]:continue
 cell=r[\"size\"]+\"|\"+r[\"K\"]; b=int(r[\"batch_docs\"]);t=p[cell][\"T0_tokens\"]*b/128; u=float(r[\"alpha\"])*t/p[cell][\"T1_tokens\"]; y=float(r[\"lnT\"])-math.log(t)
 a.append((b,cell,r[\"arm\"],int(r[\"status\"]),int(r[\"seed\"]),u,y,math.log1p(1/u),math.log(t)))
print(collections.Counter((r[0],r[3]) for r in a))

print(collections.Counter((b,c,arm,round(u,4),\"u\" if u<.06 or u>25 else \"y\") for b,c,arm,st,seed,u,y,yh,t in a if c"'!="M|8" and not st and not(.06<=u<=25 and .55<=math.exp(y)<=22)))
print(collections.Counter((b,c,arm) for b,c,arm,st,*_ in a if st))
import re
p="paper_latex_and_notes/icml2027/"
tex=open(p+"00_main.tex").read(); bib=open(p+"references.bib").read()
cits={k for cite in re.findall(r"'"\\\\cite\\w*\\{(.*?)\\}\",tex) for k in cite.split(\",\")}; refs=re.findall(r\"@\\w+\\{(.*?),\",bib);print(len(cits),len(refs),cits-set(refs),set(refs)-cits)
for path in [\"22b_*/expt_v1/results_farmshare/analysis.json\",\"13_*/expt_v1/results/gpu/analysis.json\",\"28_*/expt_v1/results/recompute28.json\",\"archive/0[4-9]_*/expt_v1/results/gates.json\",\"archive/1[01]_*/expt_v1/results/gates.json\"]:
 for f in sorted(glob.glob(\"experiments/\"+path)):
  o=json.load(open(f));print(f.split(\"/\")[1][:8],list(o)[:18])
  if \"by_arm\" in o: print(str(o[\"by_arm\"][\"vision\"])[:1000])
  if \"gates\" in o and \"archive\" in f:print([(k,v.get(\"verdict\",v.get(\"pass\",v.get(\"status\")))) for k,v in o[\"gates\"].items()])
  if \"recompute28\" in f: print(str(o[\"gates_recomputed\"])[:980])
'" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 1059ms:
Counter({(16, 0): 116, (64, 0): 112, (128, 0): 109, (128, 1): 11, (64, 1): 8, (16, 1): 4})
Counter({(16, 'S|32', 'hmm', 0.0195, 'u'): 6, (16, 'S|32', 'hmm', 0.0486, 'u'): 6, (16, 'S|32', 'masked', 0.0195, 'u'): 6, (16, 'S|32', 'masked', 0.0486, 'u'): 6})
Counter({(64, 'M|32', 'masked'): 6, (128, 'S|8', 'masked'): 6, (16, 'M|32', 'masked'): 4, (64, 'S|8', 'masked'): 2, (128, 'S|32', 'masked'): 2, (128, 'M|32', 'masked'): 1, (128, 'S|8', 'hmm'): 1, (128, 'S|32', 'hmm'): 1})
31 31 set() set()
22b_visi ['by_arm', 'n_runs', 'qc', 'qc_budget', 'runs_by_phase', 'structure_present', 'units']
{'P1_shuffled_p0_transfer': {'ci95': [-0.015141271173284771, 0.010266986434923577], 'ci95_unit': [-0.01756320358679933, 0.014521755738290695], 'mean': -0.002077369930889167, 'n': 200, 'n_splits': 10}, 'P2_P3_real_p0': {'n': 200, 'n_splits': 10, 'r2_complexity': 0.009574549226384033, 'r2_diff': 0.2138305241910892, 'r2_diff_ci95': [0.14126636700577092, 0.294450526399176], 'r2_diff_ci95_unit': [0.13414809189245255, 0.2875345117516057], 'r2_structure': 0.22340507341747323, 'rho': 0.4878907461460518, 'rho_ci95': [0.37746811049156137, 0.5945440635566533], 'rho_ci95_unit': [0.36487508477722785, 0.5948685469682625]}, 'descriptive': {'class_level_rho': {'ci95': [0.3195960333787683, 0.6431667162427064], 'n': 100, 'rho': 0.4962856285628563}, 'per_split_mean_transfer_real': {'0': 0.4549669435107613, '1': 0.4945686918935529, '2': 0.46340594875471564, '3': 0.49796521925478243, '4': 0.5229876541789065, '5': 0.5246408890162461, '6': 0.47956585111367633, '7': 0.5092603815106358, '8': 0.5296007085643432
13_ginc_ ['meta', 'epsilon_star', 'scopes', 'heldout_rmse', 'independent_fit', 'G6', 'mechanism', 'diversity', 'gates', 'C3']
28_gpu_g ['checks', 'integrity', 'spec', 'gates_recomputed', 'descriptive', 'trajectory', 'regrade', 'format', 'bpb', 'n_math500_L45', 'grader_robustness', 'n_gsm8k_disagreements_simple_vs_mathverify', 'fails', 'status']
{'A1_easy_not_subsumed': {'estimate_pts': -1.288855193328281, 'ci95': [-4.169825625473845, 1.5921152388172877], 'n_items': 1319, 'frozen_estimate_pts': -1.288855193328281, 'frozen_ci95': [-4.245640636846093, 1.5921152388172821], 'point_match_1e-9': True, 'ci_abs_diff_vs_frozen': 0.07581501137224844, 'visible': False}, 'A2_hard_end_needs_hard_data': {'estimate_pts': 2.2900763358778624, 'ci95': [-2.2900763358778624, 6.870229007633588], 'n_items': 262, 'frozen_estimate_pts': 2.2900763358778624, 'frozen_ci95': [-2.2900763358778624, 6.870229007633588], 'point_match_1e-9': True, 'ci_abs_diff_vs_frozen': 0.0, 'visible': False}, 'A3a_more_hard_training_forgets': {'estimate_pts': -0.7581501137225166, 'ci95': [-3.4116755117513273, 1.8953752843062888], 'n_items': 1319, 'compared_step': 40, 'frozen_estimate_pts': -0.7581501137225166, 'frozen_ci95': [-3.4116755117513273, 1.821455648218324], 'point_match_1e-9': True, 'ci_abs_diff_vs_frozen': 0.07391963608796481, 'visible': False}
archive ['gates', 'n_seed_blocks', 'p_value', 'interval']
[('gate1_structural_repair', 'SUPPORTED'), ('gate2_probe_features', 'NOT_ESTABLISHED'), ('gate3_group_size', 'NOT_ESTABLISHED'), ('gate4_utility_reversal', 'SUPPORTED'), ('gate5_remediation_retention', 'SUPPORTED')]

exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd experiments; ls 30_*; head -19 30_*/README.md; head -28 22b_*/RESULTS.md; grep -niE 'boot|draws|seed' 22b_*/PROTOCOL.md | head -12; grep -niE 'bootstrap|draws|avg' 13_*/expt_v1/results/gpu/analysis.json | cut -c1-180 | head; ls archive/{03*,04*,05*,06*,07*,08*,10*,11*}/expt_v1/results | grep -E 'json"'$|results:'"'; grep -nEi 'boot|draw|1500|1000' 34_*/HOW_TO_READ_RESULTS.md | head; head -23 31_*/lean/DifficultyInvariance.lean; ls 13_*; grep -nE 'G3|G5' 24_*/RESULTS_*.md | head -9; grep -niE 'boost|boot|cluster' 26_*/expt_v1/analyze26.py | head -16" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 493ms:
CKPT_exp30.md
README.md
# Experiment 30: Real-LLM Main-Tier Suite (`g1` Hard-to-Easy, `g2` Cross-Domain Math→Poetry, `g3` Complexity vs. Alignment Elasticity)

**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/README.md>

Fills reserved experiment slot `30_` (`experiments/README.md`, `CKPT_exp29.md`) for the unified real-LLM main-tier (`Qwen2.5-0.5B`, 40M tokens, 3 seeds, 49 shared runs across `g1`, `g2`, and `g3`).

- **Status (12-25-2026):** `6/49` runs `DONE` (`g1` seed-0 preview, analyzed in Experiment 28); remaining `43/49` runs submitted cleanly to Stanford Sherlock (`57067274` `tdc_g1g2`, 13 runs; `57067278` `tdc_g3`, 30 runs) at frozen commit `a119c5d9d1bb18ec7b1f36d9928a9464486e80fd`.
- See [CKPT_exp30.md](CKPT_exp30.md) for live Slurm array IDs, verification state, and exact harvest commands.
# Results: Experiment 22b, vision shared-structure rerun (300 epochs, ten class splits)

Frozen design: PROTOCOL.md at commit e73471cc12ad080521bc368f644e82d8e7caa74b (10-21-2026). Primary run on FarmShare L40S, the frozen route (array 1863627, post job 1863628, both exit 0); results in `expt_v1/results_farmshare/`; tarball sha256 16a4cb68c98362124bf8bcac0905c5ad99155d94598ce9c5b6f866e674afcb95. No deviation from the protocol (Section 9: none).

## Takeaway

Vision ρ does **not** reach the 0.6 bar: P2 NOT_SUPPORTED, ρ = 0.488, split-level 95% interval [0.377, 0.595] (the interval excludes 0.6 narrowly, upper end 0.595). The 3× longer budget and ten splits tightened the estimate (Experiment 22: 0.498 [0.307, 0.664] at split level) but did not move it. P1 SUPPORTED (shuffled-map transfer −0.002 [−0.015, 0.010]), P3 SUPPORTED (R² structure − R² gzip = 0.214 [0.141, 0.294]). The budget check passes (2.5% of real-map runs end on their best epoch at epoch 300, limit 5%). An independent replicate of the same grid on mercury1 A4000s gives the same verdicts with rho 0.533 [0.409, 0.641]: across both runs the answer to "does rho reach 0.6" is no, with rho between 0.49 and 0.53.

## Numbers (verbatim from report.py)

Runs: 80 (vis_real 40, vis_shuf 40); structure measures present: True

| phase | mean in-dist test acc | min | share best epoch = last | median train s |
|---|---|---|---|---|
| vis_real | 0.662 | 0.626 | 0.03 | 1482 |
| vis_shuf | 0.517 | 0.456 | 0.05 | 1453 |

Budget check: share of real-map vision runs whose best epoch is the last evaluation = 0.025 (limit 0.05): long enough

## Pre-registered predictions (p = 0; 95% intervals resample whole splits)

| arm | P1 shuffled-map transfer | real-map transfer | P2 Spearman rho (margin) | R² structure | R² complexity | R² diff [CI] | verdicts |
|---|---|---|---|---|---|---|---|
| vision | -0.002 [-0.015, 0.010] (n=200) | 0.491 [0.472, 0.509] (n=200) | 0.488 split-level [0.377, 0.595], unit-level [0.365, 0.595] (n=200, 10 splits) | 0.223 | 0.010 | 0.214 [0.141, 0.294] | P1 SUPPORTED, P2 NOT_SUPPORTED, P3 SUPPORTED |

## Secondary structure measures (real map, p = 0): Spearman rho with transfer

| arm | measure | rho [95% CI] | n |
7:Experiment 22 (`22_shared_structure_real_data`, RESULTS at 6f66bd3f) found on CIFAR-100 with a ViT trained from scratch: P1 SUPPORTED (shuffled-map transfer −0.014), P3 SUPPORTED (R² structure − R² gzip = 0.211 [0.101, 0.310]), P2 NOT_SUPPORTED (Spearman ρ = 0.498, unit-bootstrap 95% interval [0.324, 0.642], against the pre-registered 0.6). Two limits of that run are the reason for 22b:
10:2. **Splits**: only 5 vision splits, each one training run, and the 20 units of a split share it, so the unit bootstrap understates the uncertainty. Resampling the five splits instead gives ρ = 0.498 [0.307, 0.664] (a check on the Experiment 22 data, run before this freeze and disclosed in Section 8).
16:- **Data, models, hyperparameters**: CIFAR-100 and CIFAR-10 (same files, same hashes as `data_sha256.json`), same ViT (2.7 M parameters), AdamW, batch 256, peak lr 1e-3, weight decay 0.05, label smoothing 0.1, crop+flip augmentation, bf16 on an L40S. **Changed: 300 epochs (was 100), 15 warmup epochs (was 5, the same 5% of training), cosine to 0 over the 300; validation every 5 epochs.** The feature extractor (CIFAR-10 ViT, seed 22777, 60 epochs, 5 warmup) is retrained as in Experiment 22.
17:- **Ten splits.** Real map: split k holds out member k % 5 of every superclass; splits 0–4 are the Experiment 22 partition (member k in fine-class-id order), splits 5–9 a second partition in which each superclass's five members are visited in a seeded random order (`numpy.random.default_rng(23500 + 1)` per superclass in order), so every fine class is held out exactly twice, in two different training contexts, and the two partitions differ in every split (`test_splits.py` checks it). Shuffled map: split k uses its own random group assignment, `default_rng(23000 + k)`, k = 0…9 (new permutations, not Experiment 22's), same group sizes. A **unit** is (map, split, held-out fine class): 200 real units and 200 shuffled units at each p.
18:- **Grid**: p ∈ {0, 1.0} for both maps; seeds 23101 and 23202 (new; not used in Experiment 22 or its pilot); 10 splits × 2 p × 2 seeds × 2 maps = 80 runs, plus the feature extractor: 81 runs. p = 1.0 is the fully-seen reference; the intermediate p of Experiment 22 is not repeated (Experiment 22 settled the dial; P1–P3 are about p = 0). Validation items, budget and the p dial are built as in Experiment 22 (`splits.py`; for splits 0–4 of the real map the validation items are identical to Experiment 22's).
21:## 3. Pre-registered predictions (p = 0, units averaged over the two seeds)
23:All intervals resample **whole splits** with replacement (10 splits, 20 units each; 20,000 draws, analysis seed 29102227). The Experiment 22 unit-level interval is reported next to it for comparison.
29:Reported without a threshold: real-map transfer at p = 0 and p = 1; real minus shuffled; ρ of the secondary measures; ρ with real and shuffled units pooled; ρ within splits 0–4 and within splits 5–9; class-level ρ (each fine class's two splits averaged, n = 100, interval over classes); the seed-to-seed Spearman of the unit transfers (and the mean-of-two-seeds reliability, Spearman–Brown) for both maps; per-split mean transfer; the p = 0 vs p = 1 contrast.
47:CPU, tiny models, seed 22909 (`run.py --pilot`): the feature extractor and vision cells for real split 0 (p = 0 and 0.2), real split 5 (second round), shuffled splits 0 and 9; then `structure.py`, `analyze.py` and `verify.py --stage remote --pilot`. Its accuracies say nothing about P1–P3 and are not used. Result (10-21-2026, before the freeze): every cell ran, `structure.py` computed all 400 units, `analyze.py` and `report.py` produced every table (with a partial grid the split-level interval is skipped), `verify.py --stage remote --pilot` and `--stage local --pilot` both PASS, the replay reproduced the cell exactly. The analysis was also run on a copy of the Experiment 22 vision runs relabelled as ten splits: it reproduces Experiment 22's ρ = 0.4977 and R² difference 0.211 exactly.
51:- Experiment 22's results were seen before this design (that is the point of 22b). So was a descriptive check on them, made while writing this protocol: the seed-to-seed Spearman of unit transfers at p = 0 is 0.956 on the real map (0.765 shuffled), so seed noise cannot be what holds ρ at 0.5, which is why 22b adds splits and training time and not seeds; and the split-level interval for Experiment 22's ρ is [0.307, 0.664].
archive/03_answer_matched_alignment/expt_v1/results:
artifact_manifest.json
cells.json
frozen_forecasts.json
heartbeat.json
intervention_seed_variability.json
intervention_summary.json
job_status.json
posthoc_prediction_diagnostics.json
prediction_summary.json
runtime.json
verification.json
archive/04_monotone_ridge_heldout_addition/expt_v1/results:
cells.json
frozen_forecasts.json
heartbeat.json
intervention_summary.json
job_status.json
prediction_summary.json
runtime.json
verification.json
verification_roundoff_diagnosis.json
archive/05_pretraining_history_and_retention/expt_v1/results:
cells.json
frozen_forecasts.json
intervention_summary.json
prediction_summary.json
retention_summary.json
runtime.json
verification.json
archive/06_compositional_carry_marginal_matched/expt_v1/results:
cells.json
frozen_forecasts.json
intervention_summary.json
prediction_summary.json
runtime.json
verification.json
archive/07_prequential_mdl_and_length_transfer/expt_v1/results:
cells.json
frozen_forecasts.json
intervention_summary.json
prediction_summary.json
prequential_mdl_summary.json
retention_summary.json
runtime.json
verification.json
archive/08_rlvr_verifiable_reward_utility_laws/expt_v1/results:
cells.json
frozen_forecasts.json
intervention_summary.json
prediction_summary.json
retention_summary.json
rl_utility_summary.json
runtime.json
verification.json
archive/10_autoregressive_transformer_replication/expt_v1/results:
cells.json
frozen_forecasts.json
intervention_summary.json
prediction_summary.json
prequential_mdl_summary.json
retention_summary.json
runtime.json
verification.json
archive/11_transformer_calibrated_pretraining_horizon/expt_v1/results:
cells.json
frozen_forecasts.json
intervention_summary.json
prediction_summary.json
prequential_mdl_summary.json
retention_summary.json
runtime.json
verification.json
11:1. **Reproduction-cell count in `PROTOCOL.md`:** [PROTOCOL.md](PROTOCOL.md) line 8 writes `8 x 5 x 2 = 80 cells`, which is the number of `(seed, width, mixture)` trajectories per checkpoint. Across the three frozen checkpoints (`300, 1000, 3000`), the reproduction check verified all **`80 × 3 = 240` cells** (`0` mismatches, `0.0` bits difference in [repro_check.json](repro_check.json)).
12:2. **Bootstrap RNG seed in `extra34.py`:** [PROTOCOL.md](PROTOCOL.md) and [analyze34.py](analyze34.py) use `rng = np.random.default_rng(20261220)`, whereas [extra34.py](extra34.py) used `20261221`. [check_seed_diff34.py](check_seed_diff34.py) compares the committed peak-step intervals across all five widths: point estimates match to `0.000e+00` (`<= 1e-9`) and maximum CI bound difference is `0.2804` pp (pure discrete 8-seed Monte Carlo resample noise; zero verdict changes; see [seed_sensitivity34.json](seed_sensitivity34.json)).
import Mathlib

/-!
# Two lemmas behind the IRT invariance experiment (matrix-likelihood statements)

1. Shared exposure: if all models share one exposure value per item type, the Bernoulli log-likelihood of the whole
   response matrix depends on item complexity `c_j` and exposure effect `γ` only through the effective difficulty
   `c_j - γ E_{type j} / a_j`.  (So complexity and exposure are not separately identified from one group's matrix.)
2. Rasch score order: for fixed ability nodes and weights, the expected score `σ(θ - b)` is strictly decreasing in `b`;
   with the ridge from the `N(0, τ²)` prior, the M-step score function is strictly decreasing, so items with a larger
   score equation value have a smaller difficulty (b runs opposite to score).
-/

open Finset BigOperators

namespace DifficultyInvariance

/-- Logit of the success probability: `a (θ - c) + γ x`. -/
noncomputable def logit (a θ c γ x : ℝ) : ℝ := a * (θ - c) + γ * x

/-- Effective difficulty once the exposure term is absorbed. -/
noncomputable def effDiff (a c γ x : ℝ) : ℝ := c - γ * x / a

ARTIFACT_SHA256.json
AT1346_censoring_reanalysis
CKPT_ginc_hmm.md
PROMPT.md
PROTOCOL.md
README.md
RESULTS_ginc_hmm.md
RESULTS_ginc_hmm_gpu.md
expt_v1
ginc_hmm_gpu_results.pdf
ginc_hmm_gpu_results.png
ginc_hmm_results.pdf
ginc_hmm_results.png
launch
12:- **A linear similarity law predicts worse, not better (G3).** On held-out `copy50` runs, adding the shared fraction to the law raises the error by 29% (RMSE 0.41 → 0.53; interval of the reduction [-36%, -24%]). The law places `copy50` halfway between `copy20` and `family`, but `copy50` behaves like `family` (the cliff). **G3 NOT_ESTABLISHED.**
13:- **The bigger model makes target share cheaper across the board, not for similar data specifically (G5).** δ = e_α(S) − e_α(M) is 0.0498, 0.168, 0.189, 0.162 from `copy20` to `disjoint`. The mean over the three similar levels, 0.136 [0.113, 0.165], does not exceed the disjoint one (A − δ(disjoint) = -0.0263 [-0.0526, -0.00461]). **G5 NOT_ESTABLISHED.**
17:Laolu's calls (CKPT, commit bfa5ad8f, 11-05-2026 23:54; verdicts only): G1 NOT_ESTABLISHED ✓, G2 SUPPORTED ✗, G3 SUPPORTED ✗, G4 SUPPORTED ✓, G5 SUPPORTED ✗: 2 of 5. **Order disclosure:** the protocol has predictions recorded before the analysis. Training finished hours sooner than estimated, and the autopilot ran the analysis at 21:14, before any predictions were recorded. Laolu had seen no result when making them; the verdicts were in the autopilot log, which the assistant read but did not relay.
39:| G3 similarity adds predictive value (held-out copy-50) | reduction -29% (RMSE 0.41 → 0.53) | [-36%, -24%] | -31%, -31%, -27% | ≥ 10%, lower > 0 | **NOT_ESTABLISHED** |
41:| G5 bigger models use similar data | A 0.136; A − δ(disjoint) -0.0263 | A [0.113, 0.165]; A − δ(disjoint) [-0.0526, -0.00461] | (A, A − δ(disjoint)) 0.124, -0.0448; 0.166, -0.0256; 0.117, -0.0107 | both lower > 0 | **NOT_ESTABLISHED** |
60:| ε* | E copy-20 | E copy-50 | E family | E disjoint | Δ (G1) | G3 reduction | A (G5) | A − δ(disjoint) |
66:At all three thresholds `copy20` has the smallest e_α by far and `copy50` sits closer to `family` and `disjoint` than to `copy20` (at 0.2 it is nearer the middle); the G3 reduction is negative and A − δ(disjoint) is near 0 or below. The level of E at `copy20` depends on the threshold (below 1 at 0.05, above 1 at 0.2); E with disjoint data is below 1 at all three.
105:**TLDR-end:** [tdc: Expt 24 results] Non-target data that shares 80% of the target's rules makes both the target-share cost and the complexity cost small, and data sharing 50% or less is as costly as unrelated data. The ratio E stays near 1 at every similarity, so similarity sets the price of learning the target, not which dial dominates; G4 SUPPORTED, G1, G2, G3, G5 NOT_ESTABLISHED; 918 of 918 runs verified.
3:{16, 64}, extended learning-rate validation-tuned test at B=128, two-stage cluster bootstrap (20,000 draws),
287:def _boot_job(args):
306:def evaluate_gates(cfg, point, boot, per_seed):
308:    B = [b for b in boot if 'error' not in b]
356:    g['bootstrap'] = dict(draws=len(boot), degenerate=len(boot) - len(B))
379:            boot = [b for part in ex.map(_boot_job, jobs) for b in part]
381:        boot = [b for j in jobs for b in _boot_job(j)]
382:    return point, fits, val_choice, per_seed, boot, evaluate_gates(cfg, point, boot, per_seed)
490:    draws = a.draws or cfg['analysis']['bootstrap_draws']
491:    point, fits, val_choice, per_seed, boot, g = full_analysis(

exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd experiments; grep -inE 'bootstrap|0.386|7.57|0.575|0.493' 13_*/RESULTS*gpu* | head -10; grep -niE 'bootstrap|draws|seed' 13_*/AT*/README.md | head -6; grep -inE 'boot|draws|seed' archive/{01*,02*,03*,04*,05*,06*,07*,08*,09*,10*,11*}/PROTOCOL.md | grep -Ei '(draw|boot)' | cut -c1-215 | head -35; grep -ni '26\\|13' 26_*/PROTOCOL.md | head -6; grep -n 'seed\\|boot' 32_*/HOW_TO_READ_RESULTS.md | head -4; ls 27_*; cat 31_*/results.md | sed -n '76p'" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 217ms:
37:ε* = 0.02 bits/token on the learning term ε_learn = ε − ε_id. Pooled = all three sizes in one fit (the full N laws of PROTOCOL Section 4.1): the verdict of record. S / M / L = the same gate within one size (S = SUPPORTED, NE = NOT_ESTABLISHED). Intervals: 95% seed-block bootstrap (3 seeds, 20,000 draws, 10 distinct resamples); every gate also requires each seed's point estimate on the supported side.
41:| G1 complexity is real: model-free M_K, n = 128 vs 8 at α = 1 | 7.57 (per seed 7.16, 7.21, 8.39) | seed [7.16, 8.39]; two-stage [6.48, 8.63] | ≥ 2, both lower bounds > 1 | **SUPPORTED** | S / S / S |
45:| G4 alignment dominates (E = e_α/e_K) | E bits 0.575, states 0.544; model-free E_mf 1.19 (at ε = 0.04) | bits [0.567, 0.586]; states [0.536, 0.555] | all > 1, lower bounds > 1 | **NOT_ESTABLISHED** | NE / NE / NE |
47:| G6 (secondary) bigger models pay less for complexity | M_K(L)/M_K(S) = 0.386 (per seed 0.493, 0.353, 0.33); M_K S 4.75, M 2.66, L 1.83 | [0.33, 0.493] | ≤ 0.67, upper < 1, monotone | **SUPPORTED** | — |
101:| 0.02 | 2.53 | 7.57 | 2.01 | 0.575 | [0.567, 0.586] | 7 |
9:`gpu_all_slice.csv` = token-weighted "all" slice of Laolu's saved `metrics.csv` (SNAP, Exp 13-GPU, expt_v1/results/gpu). 3 sizes (3.2M/25.4M/85.3M) x 10 targets (2 per complexity n = 8/16/32/64/128 hidden states) x 4 alignment shares alpha (0.05, 0.15, 0.4, 1) x 3 seeds = 360 runs, 5 checkpoints each (T = 4.2M ... 1.07B tokens; L stops at 0.54B) = 1,800 (run, checkpoint) rows. Outcome: learning term = excess bits minus the exact identification floor. Nothing launched, nothing paid, Laolu not contacted. Scripts: `analyze.py` (part A), `lawB.py` (part B); outputs `partA_E.json`, `partB_law.json`.
21:E (point [95% target-level bootstrap]), K = n states; pooled = size fixed effects:
28:Pooled e_alpha / e_K: eps* 0.02: 1.04 / 0.95; 0.05: 0.68 / 0.66; 0.10: 0.44 / 0.45 (every e_K CI is above 0, in no bootstrap draw was e_K <= 0). With an alpha x n interaction term in the T* regression, the alpha-elasticity grows with complexity (interaction coefficient -0.27 [-0.31, -0.23] pooled at eps* 0.02, similar at 0.05 and 0.10), and E at the centre point stays 1.05 / 1.02 / 0.98.
44:Relative RMSE reduction of the interaction law over separable (point [95% target-level bootstrap of the held-out errors]): target 4.6% [3.8, 5.3]; level 4.2% [3.5, 4.9]; alpha 3.5% [2.9, 4.1]. Per size, target-held-out: S 2.2% [1.5, 2.9], M 4.9% [3.9, 5.8], L 14.0% [12.1, 15.6]; level-held-out: S 0.8% [0.1, 1.5], M 4.5% [3.5, 5.3], L 14.6% [13.1, 16.1]. Clip variant, pooled: 5.3% / 6.1% / 6.1% (target / level / alpha), 1,800 rows.
47:Coefficients (refit on all rows, 95% target bootstrap, 1,000 resamples), pooled: separable kappa 0.393 [0.374, 0.411], b -0.333 [-0.347, -0.319], gamma 0.828; interaction + rate variant delta -0.156 [-0.172, -0.141], gamma1 -0.020 (x*t coefficient +0.020 [0.015, 0.025]). delta is negative at every size (S -0.100, M -0.145, L -0.213; all CIs exclude 0).
60:1. Only 10 targets (2 per complexity level). The bootstrap resamples targets within level (all sizes, seeds, alphas travel together); with 2 per level it understates uncertainty, so read the intervals as a lower bound. Bootstrap of held-out errors does not refit.
archive/01_fixed_width_addition_exposure/PROTOCOL.md:15:Support requires all of: G >= 0.20; E >= 0.90; B >= 0.90; C - E >= -0.05; the paired-bootstrap 95% lower endpoint for R exceeds 0.50; and shuffled-label mean t
archive/01_fixed_width_addition_exposure/PROTOCOL.md:28:- Eight independent training/data-sampling seeds, one shared test set. Paired percentile bootstrap: 20,000 draws, seed 16102026. Resample whole seeds jointly a
archive/01_fixed_width_addition_exposure/PROTOCOL.md:29:- Primary supporting p-value: exhaustive one-sided sign-flip test over eight paired values D_s - 0.5G_s (256 assignments), null nonpositive mean at its boundar
archive/01_fixed_width_addition_exposure/PROTOCOL.md:43:The remote Python environment must import the pinned numerical packages. No model-provider credentials or external inference services are needed. The protocol 
archive/02_heldout_exposure_difficulty_laws/PROTOCOL.md:45:Bootstrap 20,000 paired seed-block draws using analysis seed 17102026, recomputing pooled RMSE and relative reduction each time. Eight independently fitted 
archive/02_heldout_exposure_difficulty_laws/PROTOCOL.md:51:Evaluate leave-one-size-out, leave-one-training-condition-out, and joint size/condition holdouts. For each of the 24 joint cells, exclude its entire size an
archive/03_answer_matched_alignment/PROTOCOL.md:27:For each seed and width at 3000 updates, define E_low = accuracy(no-carry,q=.1) − accuracy(two-carry,q=.1), E_high = accuracy(two-carry,q=.9) − accuracy(no-carry,q=
archive/03_answer_matched_alignment/PROTOCOL.md:35:Fit only calibration outcomes at training widths AND training mixtures, all three checkpoints and both strata: 54 rows per seed. Freeze fit coefficients and forecas
archive/04_monotone_ridge_heldout_addition/PROTOCOL.md:37:Use 20,000 paired bootstrap resamples of eight whole seed blocks, analysis seed 20102026; intervals condition on the fixed test set, p-val=n/a. Report root m
archive/04_monotone_ridge_heldout_addition/PROTOCOL.md:41:Before training: exhaustive 500,500-pair oracle check; source identity; exact histogram matching; disjoint new splits and zero overlap with prior evaluation;
archive/05_pretraining_history_and_retention/PROTOCOL.md:32:1. **Primary starting-difficulty feature-value gate (`stable_difficulty` vs `stable_base`):** At least 10% relative joint held-out RMSE reduction (192 targ
archive/06_compositional_carry_marginal_matched/PROTOCOL.md:19:- **Primary compositional gate:** Pure isolated single-carry `(1,0)+(0,1)` vs composed double-carry `(1,1)` advantage must exceed 10 percentage points i
archive/07_prequential_mdl_and_length_transfer/PROTOCOL.md:26:   - `SUPPORTED` iff relative joint held-out RMSE reduction $\ge 10.0\%$, 95% seed-block bootstrap lower bound $> 0\%$, both held-out widths (`96` and `3
archive/07_prequential_mdl_and_length_transfer/PROTOCOL.md:31:   - `SUPPORTED` iff both `pure_low` ($q_{\text{pre}}=0.1$) and `pure_high` ($q_{\text{pre}}=0.9$) are $\ge 10.0$ percentage points with 95% bootstrap lo
archive/08_rlvr_verifiable_reward_utility_laws/PROTOCOL.md:30:   - `SUPPORTED` iff relative joint held-out RMSE reduction $\ge 10.0\%$, 95% seed-block bootstrap lower bound $> 0\%$, both held-out widths (`96` and `3
archive/08_rlvr_verifiable_reward_utility_laws/PROTOCOL.md:32:   - `SUPPORTED` iff relative joint held-out RMSE reduction on RL utility $U$ is $\ge 10.0\%$, 95% seed-block bootstrap lower bound $> 0\%$, and both hel
archive/09_headroom_bounded_rlvr_utility_law/PROTOCOL.md:50:Intervals are 95% paired bootstrap intervals over the 8 seed blocks (20,000 resamples). Because near-ceiling targets are dominated by sampling noise, an ex
archive/10_autoregressive_transformer_replication/PROTOCOL.md:32:   - `SUPPORTED` iff relative joint held-out RMSE reduction $\ge 10.0\%$, 95% seed-block bootstrap lower bound $> 0\%$, both held-out widths (`96` and
archive/10_autoregressive_transformer_replication/PROTOCOL.md:37:   - `SUPPORTED` iff both `pure_low` ($q_{\text{pre}}=0.1$) and `pure_high` ($q_{\text{pre}}=0.9$) are $\ge 10.0$ percentage points with 95% bootstrap
archive/11_transformer_calibrated_pretraining_horizon/PROTOCOL.md:29:   - `SUPPORTED` iff relative joint held-out RMSE reduction $\ge 10.0\%$, 95% seed-block bootstrap lower bound $> 0\%$, both held-out widths (`96`
archive/11_transformer_calibrated_pretraining_horizon/PROTOCOL.md:35:   - `SUPPORTED` iff both `pure_low` ($q_{\text{pre}}=0.1$) and `pure_high` ($q_{\text{pre}}=0.9$) are $\ge 10.0$ percentage points with 95% boots
1:# Protocol: Experiment 26, Batch-Size and Extended Learning-Rate Test of Step-Limited Dilution Elasticity (`26_batch_size_critical_batch_elasticity_start_01Dec2026`)
3:**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/PROTOCOL.md>
5:**As of:** 12-01-2026 (written and fixed before any smoke, pilot, or gated run of Experiment 26).
7:**Prior experiments disclosed as seen:** Experiments 01–25 and `experiments/gpu/`, including an exploratory inspection of Experiment 25's committed `tstar.csv` and `analysis.json` (Section 1.2) and Experiment 13-GPU's committed `shards.json` A100-SXM4-80GB throughput logs (Section 7).
23:Checked on 12-01-2026 (`no LLM, python on skampere1`) from `experiments/25_alpha_elasticity_diagnosis/expt_v1/results/tstar.csv` and `analysis.json`:
24:1. Across Experiment 25's `none`, `hmm`, and `masked` conditions at $\alpha \in \{0.10, 0.20, 0.50, 1.00\}$ ($B = 128$, tuned learning rates), **0 of 252 runs** had crossing time $\log_2 T^\star > 26.0$ (maximum $\log_2 T^\star = 25.73$ on `masked` at $\alpha = 0.10$; maximum on `hmm` at $\alpha = 0.10$ was $25.45$; maximum at $\alpha = 1.00$ was $24.61$). Thus a uniform horizon $T_{\max} = 2^{26} = 67,108,864$ tokens covers $\alpha \in \{0.10, 0.25, 1.00\}$ at $B \le 128$ without censoring at tuned rates while cutting per-run FLOPs $4\times$ relative to $2^{28}$.
ARTIFACT_SHA256.json
HOW_TO_READ_RESULTS.md
PROTOCOL.md
README.md
RESULTS_exp25_step_law_reanalysis.md
exp27_reanalysis_results.pdf
exp27_reanalysis_results.png
expt_v1
results.md
T is within-family minus between-family Spearman agreement of item accuracy (positive: models of one family agree with each other more than with the other family); null from 20,000 label permutations inside ability terciles; T averages exact 3-versus-3 statistics over 200 random six-model Qwen subsets; the implemented null fixes one six-Qwen plus six-Yi subset for all 20,000 permutations (deviates from Amendment 1, see the QA section). Items per matrix are after the protocol's cap of 2,000. Power limit: only two families have at least 6 models, so there is one family pair; this is not repaired by adding families after seeing results. The release-date split and the Rasch-tree check were not run (no release-date table; no R on this machine).

exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd experiments; sed -n '17,28p' 13_*/AT*/README.md; grep -nE '0.80|0.36|0.575' 13_*/RESULTS*gpu* | head -10; grep -nE '90\\.5|93\\.2|89\\.6|0\\.905|0\\.932|0\\.896' 27_*/RESULTS_*.md | head -5; grep -nE 'G[1-5]|0.101|0.540' 25_*/RESULTS*.md | head -12; grep -nE 'Study 0[6-9]|Study 1[01]|\\| 0[6-9] |\\| 1[01] ' archive/SECOND_LOOK_AUDIT_ISSUE_08.md | head -18; grep -n 'status\\|log\\|B=128\\|B = 128' 26_*/PROTOCOL.md | grep -Ei 'censor|fit' | head -6; grep -n 'expected_params\\|model\\|sizes' 26_*/expt_v1/config.json; grep -nE 'G[1-5]|target|95%' 29_*/RESULTS*.md | head -12" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 323ms:
- eps* 0.02: 71, 59, 54 (184/360 = 51%)
- eps* 0.05: 25, 15, 7 (47/360 = 13%)
- eps* 0.10: 6, 0, 0 (6/360 = 2%)

E (point [95% target-level bootstrap]), K = n states; pooled = size fixed effects:
| eps* | S | M | L | pooled | pooled, K in bits |
|---|---|---|---|---|---|
| 0.02 | 1.11 [1.08, 1.14] | 1.08 [1.01, 1.16] | 1.09 [0.99, 1.20] | 1.09 [1.06, 1.12] | 1.15 [1.12, 1.18] |
| 0.05 | 1.04 [1.01, 1.07] | 1.03 [0.95, 1.11] | 1.01 [0.93, 1.08] | 1.03 [0.99, 1.07] | 1.09 [1.04, 1.13] |
| 0.10 | 0.98 [0.95, 1.00] | 1.02 [0.95, 1.09] | 0.91 [0.80, 1.03] | 0.98 [0.93, 1.03] | 1.03 [0.97, 1.09] |

Pooled e_alpha / e_K: eps* 0.02: 1.04 / 0.95; 0.05: 0.68 / 0.66; 0.10: 0.44 / 0.45 (every e_K CI is above 0, in no bootstrap draw was e_K <= 0). With an alpha x n interaction term in the T* regression, the alpha-elasticity grows with complexity (interaction coefficient -0.27 [-0.31, -0.23] pooled at eps* 0.02, similar at 0.05 and 0.10), and E at the centre point stays 1.05 / 1.02 / 0.98.
11:- **Alignment still does not dominate (G4).** Bigger models also care less about the target's share of the data, and that falls even faster than the complexity cost: for L, 20 times fewer target documents raise the data bill only 1.3 times, because L learns the target from the related languages. So by the fitted law, E = e_α/e_K falls with size (0.80 → 0.47 → 0.36). Read directly off the learning curves, E is about 1.0–1.2; the two readings disagree, so G4 is NOT_ESTABLISHED, not reversed.
45:| G4 alignment dominates (E = e_α/e_K) | E bits 0.575, states 0.544; model-free E_mf 1.19 (at ε = 0.04) | bits [0.567, 0.586]; states [0.536, 0.555] | all > 1, lower bounds > 1 | **NOT_ESTABLISHED** | NE / NE / NE |
61:| L (85M) | 0.287 | 0.104 | 0.361 [0.323, 0.389] | 1.29 | 1.83 | 2.59 | 1.15 (ε 0.02) |
101:| 0.02 | 2.53 | 7.57 | 2.01 | 0.575 | [0.567, 0.586] | 7 |
139:- Quanta test, Spearman(γ at α = 1, stationary tail exponent) over the 10 targets: S -0.321 (p 0.365), M 0.236 (p 0.511), L 0.309 (p 0.385).
143:- L: share of early-slice excess that is ε_id at the largest T: α = 0.05: 0.806, α = 0.15: 0.822, α = 0.4: 0.809; distractor excess at the largest T by α: 0.05: 0.0549, 0.15: 0.0583, 0.4: 0.0674, 1.0: 15 bits/token.
163:**TLDR-end:** [tdc: Expt 13-GPU results] Three transformer sizes (3M-85M) on certified HMM concepts: complexity costs data at every size (G1, 7.6x), and bigger models pay much less for it (G6, L/S 0.39), but they also lean on related data so much that alignment matters even less (E 0.80 to 0.36 by the fitted law; about 1 from censoring-aware crossing times), so alignment does not dominate (G4); G5 SUPPORTED, G2 and G3 NOT_ESTABLISHED.
16:| `hmm` | 12.54 [10.4, 13.4] | 0.92 [0.783, 0.97] | **93.2%** [91.9%, 94.2%] | **93.2%** [91.9%, 94.2%] | 803 [666, 860] | 9.4 [7.86, 11.2] |
17:| `iid` | 11.96 [9.97, 13] | 1.38 [1.09, 1.6] | **89.6%** [88.7%, 90.8%] | **89.6%** [88.7%, 90.8%] | 766 [638, 832] | 14.8 [13, 16.4] |
18:| `masked` | 12.61 [10.7, 13.6] | 1.33 [1.03, 1.5] | **90.5%** [89.6%, 92.4%] | **90.5%** [89.6%, 92.4%] | 807 [687, 872] | 13.5 [10.5, 14.8] |
50:**TLDR-end:** [the-difficulty-confound: Exp 27 exploratory reanalysis] Across 20,000 two-stage bootstrap draws on Experiment 25's 2,880 runs (`no LLM, python on skampere1`), the $\alpha=1$ step-floor share $T_0/(T_0+T_1)$ is `93.2% [91.9%, 94.2%]` (`hmm`) and `90.5% [89.6%, 92.4%]` (`masked`), shifts by at most ~2 pp under interior-only `{1x,2x,4x}` or leave-one-seed-out LR selection, and cuts held-out $\alpha=0.02$ extrapolation RMSE by `43.8%`–`42.2%` over a single-slope power law.
9:- **Not the learning rate (G1 NOT_ESTABLISHED).** Giving every cell its own best rate changes e_α by -0.0187 [-0.0501, 0.0151]. Across the five fixed rates e_α stays between 0.34 and 0.474. The protocol's premise was that 4× is too high for all-target data; instead the all-target cells chose 8×, the top of the grid, in 3 of 4 (size, n) cells.
10:- **Mostly the batch (G2 SUPPORTED).** When the unrelated documents stay in the batch but give no gradient (`masked`), e_α is still only 0.438 [0.391, 0.458], far below 1, in every seed. A smaller share of target documents per step costs much less than proportionally, with nothing learned from the other data. Most of the half price is this.
11:- **Unrelated languages help a little on top (G3 SUPPORTED).** With real unrelated HMM languages e_α is 0.0731 [0.0245, 0.104] lower than with no gradient at all.
12:- **That help needs their sequential structure (G4 SUPPORTED).** Word soup with the same word frequencies (`iid`) gives e_α 0.453, 0.0882 [0.0427, 0.131] above `hmm` and close to `masked` (0.438): it helps no more than ignoring the documents.
13:- **The slope is not one number (G5 SUPPORTED).** Above α = 0.2, e_α is 0.101 [0.0101, 0.165]; below it, 0.54 [0.511, 0.592]. Going from all target data to a 20% share barely costs anything (1.3× the tokens with `hmm`); from 20% to 2% costs 3.48×.
19:Laolu's calls (CKPT, commit 9e4912b0, 11-19-2026, before the analysis ran; the autopilot waited for that commit): G1 NOT_ESTABLISHED ✓, G2 SUPPORTED ✓, G3 SUPPORTED ✓, G4 SUPPORTED ✓, G5 SUPPORTED ✓: 5 of 5. Predicted e_α (tuned): `hmm` 0.5 (measured 0.365), `iid` 0.65 (measured 0.453), `masked` 0.8 (measured 0.438). Every verdict matched; every slope came in lower than predicted, and `iid` and `masked` came out nearly equal rather than `masked` the steepest. The predictions were made after a briefing that gave prior ranges for the slopes (disclosed in the CKPT entry); no result had been seen.
24:2. **The tuned learning rate often sits at the edge of the grid:** 33 of 64 (size, n, arm, α) cells chose 0.5× or 8×. PROTOCOL Section 7 kept five rates so the optimum would be inside the grid; for half the cells it is not. G1 is therefore NOT_ESTABLISHED for rates between 0.5× and 8× only. The all-target cells chose 8× in 3 of 4 cells, so a still higher rate might lower α = 1's bill and steepen the slope.
26:4. **Comparison with Experiment 24 is not like for like.** Experiment 24's 0.52 used 9 targets (n up to 64) and α from 0.01 to 1. Because the slope steepens at small shares (G5), the single fitted e_α depends on the α range: here (α 0.02–1, n = 8 and 32) the 4× reference gives 0.384, not 0.52.
30:Three rows hold at once. **G2 SUPPORTED** with G3 only modest: dilution is cheap mainly because a full batch of target documents is more than a step needs, so e_α depends on the batch size, a training choice. **G3 and G4 SUPPORTED:** unrelated HMMs still teach something the target uses, and it needs their sequential structure; "disjoint" data is not irrelevant in this toy, but this is the smaller effect. **G5 SUPPORTED:** e_α is not one number; it approaches 1 at small shares, so one constant slope over α ∈ [0.02, 1] understates it where shares are small. **G1 NOT_ESTABLISHED:** Experiment 24's 0.5 is not an artifact of its single learning rate, within this grid.
38:| G1 one rate biases e_α down: e_α(hmm, tuned) − e_α(hmm, 4×) | -0.0187 | [-0.0501, 0.0151] | -0.0311, -0.033, -0.00494 | lower > 0 | **NOT_ESTABLISHED** |
39:| G2 not purely token-limited: e_α(masked) | 0.438 | [0.391, 0.458] | 0.447, 0.43, 0.434 | upper < 1 | **SUPPORTED** |
40:| G3 disjoint HMMs substitute: e_α(masked) − e_α(hmm) | 0.0731 | [0.0245, 0.104] | 0.0918, 0.0843, 0.0528 | lower > 0 | **SUPPORTED** |
15:In [Experiment 25](../25_alpha_elasticity_diagnosis/RESULTS_alpha_elasticity.md) (`25_alpha_elasticity_diagnosis`), diluting target hidden Markov model (HMM) documents with disjoint-vocabulary distractors yielded a target-share elasticity far below 1 even when distractor tokens gave zero gradient (`e_alpha(masked) = 0.438 [0.391, 0.458]`), and an exploratory two-term fit $T^\star(\alpha) \approx T_0 + T_1 / \alpha$ placed 90%–93% of the all-target ($\alpha = 1$) token bill in a share-independent term $T_0$. However, at Experiment 25's single batch size ($B = 128$ documents per step), a fixed **optimizer-step** floor ($S_0$ steps, so $T_0(B) = S_0 L B$ tokens) and a fixed **token** floor ($T_0$ constant across $B$) are algebraically indistinguishable. At the same time, 33 of 64 tuned learning-rate settings in Experiment 25 sat at the `0.5x` or `8x` boundary of its 5-point multiplier grid (`[0.5, 1, 2, 4, 8]`), including 3 of 4 all-target ($\alpha = 1$) settings at `8x` and 1 of 4 at `0.5x`.
24:1. Across Experiment 25's `none`, `hmm`, and `masked` conditions at $\alpha \in \{0.10, 0.20, 0.50, 1.00\}$ ($B = 128$, tuned learning rates), **0 of 252 runs** had crossing time $\log_2 T^\star > 26.0$ (maximum $\log_2 T^\star = 25.73$ on `masked` at $\alpha = 0.10$; maximum on `hmm` at $\alpha = 0.10$ was $25.45$; maximum at $\alpha = 1.00$ was $24.61$). Thus a uniform horizon $T_{\max} = 2^{26} = 67,108,864$ tokens covers $\alpha \in \{0.10, 0.25, 1.00\}$ at $B \le 128$ without censoring at tuned rates while cutting per-run FLOPs $4\times$ relative to $2^{28}$.
34:| **H3** | **The two-term step-plus-target-token law generalizes zero-shot across batch sizes.** Fitting $(T_0(128), T_1)$ at $B = 128$ alone predicts unseen $B \in \{16, 64\}$ under $\widehat{T}^\star_{\text{step}}(B, \alpha) = T_0(128)(B/128) + T_1/\alpha$ far better than a batch-invariant token floor $\widehat{T}^\star_{\text{tok}}(B, \alpha) = T_0(128) + T_1/\alpha$. | Held-out $B \in \{16, 64\}$ log-bill RMSE reduction $R_{\text{step vs tok}} \ge 0.25$ | **G3** |
59:- **`fit` split:** Batch size **$B = 128$** (`hmm` at $\alpha \in \{0.10, 0.25\}$ plus shared `none` at $\alpha = 1.00$; `3` shares per `(size, K)`).
70:  Every batch size is evaluated at the **exact same 9 token budgets**, eliminating censoring-cap asymmetry across $B$ ($32,768$ steps at $B=16$; $8,192$ steps at $B=64$; $4,096$ steps at $B=128$). Non-finite checkpoints trigger early stop (`diverged_at = T`) and right-censoring at $T_{\max} = 2^{26}$ if $\varepsilon^\star$ was not already crossed.
97:- **Primary metric — Data bill $T^\star$ (tokens, lower is better):** First token budget $T \in [2^{18}, 2^{26}]$ where held-out `test` $\varepsilon_{\text{learn}}(T) \le \varepsilon^\star = 0.10$ bits/token, log-log interpolated between adjacent checkpoints (`analyze24.tstar`). Status `0` = crossed, `+1` = right-censored at $2^{26}$ (including diverged runs that had not crossed), `-1` = left-censored at $2^{18}$.
3:  "comment": "Targets and disjoint pools imported read-only from Experiment 24/25; model/stream/eval from Experiment 13-GPU",
17:  "V_model_tokens": 300
36:  "sizes": ["S", "M"],
43:  "sizes": ["S", "M"],
56: "model": {
57:  "sizes": {"S": [4, 256, 4], "M": [8, 512, 8]},
60:  "expected_params": {"S": 3269376, "M": 25439744},
4:**Data & splits:** Held-out `test` split (`n = 1,024` 128-token documents/target, `eval_seed = 20261020`, zero overlap with `train` and `validation`); pilot learning-rate choices use independent `validation` split (`n = 256` documents/target, `val_seed = 20261203`) on dedicated pilot concept `hmm_n032_p1` (`seed = 29919`, excluded from all gated fits). Zero-shot critical-batch backtest (`G5`) fits at `B = 128` (`n = 36` `cosine` cells) and evaluates on held-out `B = 16` (`n = 36` `cosine` cells).
6:**Uncertainty:** 95% percentile intervals from stratified cluster bootstrap over `6` independent `(seed, target)` blocks (`29101..29606` across `hmm_n008_t1..t3` and `hmm_n032_t1..t3`, `20,000` draws, `0` degenerate; `p-val=n/a`).
11:| Gate | Quantity (subtraction order in words) | Estimate | 95% CI | Per replicate (r=1..3) | Verdict | Predicted |
13:| **G1** | e_B(cosine, alpha=1): log-token slope on +ln B across B in {16, 128} | 0.59 | [0.553, 0.653] | 0.658, 0.578, 0.551 | **SUPPORTED** | SUPPORTED |
14:| **G2** | e_alpha(cosine, B=16) minus e_alpha(cosine, B=128) | 0.108 | [0.0581, 0.162] | 0.187, 0.0655, 0.0834 | **SUPPORTED** | SUPPORTED |
15:| **G3** | B=128: e_alpha(cosine) minus e_alpha(constant) (equivalence in (-0.15, +0.15)) | 0.106 | [0.0456, 0.161] | 0.0703, 0.117, 0.134 | **NOT_ESTABLISHED** | SUPPORTED |
16:| **G4** | B=16: e_alpha(cosine) minus e_alpha(constant) (equivalence in (-0.15, +0.15)) | -0.234 | [-0.275, -0.165] | -0.165, -0.275, -0.207 | **NOT_SUPPORTED** | SUPPORTED |
17:| **G5** | 1 - RMSE(step_law) / RMSE(token_law) on held-out B=16 from B=128 cosine fit | 0.428 | [0.389, 0.498] | 0.482, 0.461, 0.397 | **SUPPORTED** | SUPPORTED |
23:| Schedule | B = 16 [95% CI] | B = 128 [95% CI] | B=16 minus B=128 [95% CI] | e_B(alpha=1) [95% CI] |
29:- **Out-of-sample critical-batch law under cosine decay (`G5`, held-out `B = 16`):** RMSE falls from `1.07` (`token_law`) to `0.614` (`step_law`), relative reduction `0.428 [0.389, 0.498]` (`constant` comparator: `0.536`).
37:- **Prediction misses (`PREDICTIONS.md`):** `G3` came out `NOT_ESTABLISHED` (`0.106`, predicted `SUPPORTED` at `+0.02`); `G4` came out `NOT_SUPPORTED` (`-0.234`, predicted `SUPPORTED` at `+0.01`); `G2` is `0.108` against a predicted range of `[+0.14, +0.38]`; schedule-efficiency shift `-1.16` nats against a predicted `-0.35` to `-0.10`; `cosine` left-censoring at $2^{20}$ `7` cells vs predicted `0%`.
38:- **Matched-LR control (`M`, `B = 16`, where the pilot chose the same LR multiplier for both schedules):** `e_alpha` falls from `0.749` (`constant`) to `0.393` (`cosine`), so the `G4` drop is not explained by the `S`, `B = 16` LR pick alone.

exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd experiments; nl -ba 13_*/RESULTS*gpu* | sed -n '30,37p;51,64p'; grep -n -iE 'censor|floor|bits' 13_*/AT*/README.md | head -9; grep -n -i 'G[1-5]\\|verdict\\|established' archive/0{6,7,8}_*/README.md | cut -c1-210 | head -25; ls archive/{06*,07*,08*,11*}/ | head -55; grep -n -i 'G[1-5]\\|verdict\\|established' archive/11_*/README.md | cut -c1-240 | head -10; grep -in 'test\\|held-out' 35_*/PROTOCOL.md | head -5; grep -n 'gate\\|PREDICT\\|frozen\\|seed' 30_*/CKPT_exp30.md | head -10" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 235ms:
    30	## Which PROTOCOL Section 6 row matches
    31	
    32	- "G1 SUPPORTED, G4 fails": complexity rivals or beats alignment in the fitted law at every size; η falls from 0.61 (S) to 0.10 (L), so with scale alignment works less through target-specific data and the related concepts carry most of the learning.
    33	- G6 SUPPORTED: a bigger model shrinks the complexity multiplier, monotonically; the reverse outcome (≥ 1.5) is ruled out.
    34	
    35	## Gates (all at equal prominence)
    36	
    37	ε* = 0.02 bits/token on the learning term ε_learn = ε − ε_id. Pooled = all three sizes in one fit (the full N laws of PROTOCOL Section 4.1): the verdict of record. S / M / L = the same gate within one size (S = SUPPORTED, NE = NOT_ESTABLISHED). Intervals: 95% seed-block bootstrap (3 seeds, 20,000 draws, 10 distinct resamples); every gate also requires each seed's point estimate on the supported side.
    51	![Experiment 13-GPU results](ginc_hmm_gpu_results.png)
    52	
    53	## Why E falls with size while G6 says bigger models pay less for complexity
    54	
    55	E is a ratio of two elasticities of the data bill T* (fitted `M_K_both` per size, all rows, at ε* and K_ref). Both fall with model size; the alignment one falls faster, so the ratio falls although complexity costs less.
    56	
    57	| Size | e_K (complexity) | e_α = η (alignment) | E = e_α/e_K | M_α = 20^η | law M_K (n = 128 vs 8) | model-free M_K | E_mf |
    58	|---|---|---|---|---|---|---|---|
    59	| S (3.2M) | 0.761 | 0.608 | 0.799 [0.77, 0.836] | 4.5 | 4.75 | 23.6 | 1.18 (ε 0.04) |
    60	| M (25M) | 0.544 | 0.253 | 0.466 [0.436, 0.506] | 1.91 | 2.66 | 7.09 | 1.01 (ε 0.02) |
    61	| L (85M) | 0.287 | 0.104 | 0.361 [0.323, 0.389] | 1.29 | 1.83 | 2.59 | 1.15 (ε 0.02) |
    62	
    63	For L, cutting the target share from 1 to 0.05 (20 times fewer target documents at the same total) raises the fitted data bill only 1.29×: the larger model learns the target mostly from the distractor concepts of the same family. The law-based and the model-free E disagree (law < 1 at every size; model-free ≈ 1.0–1.2 at 2ε* or ε*), which is why G4 is NOT_ESTABLISHED rather than reversed.
    64	
1:# AT-1346: censoring-aware re-analysis of Exp 13-GPU (Laolu's 360 saved runs), CPU only
4:- With censored runs kept, pooled E is about 1: 1.09 [1.06, 1.12] at target loss eps* 0.02, 1.03 [0.99, 1.07] at 0.05, 0.98 [0.93, 1.03] at 0.10. Crossing times do not support the 0.575 that Laolu's law (fixed before the runs) gives.
9:`gpu_all_slice.csv` = token-weighted "all" slice of Laolu's saved `metrics.csv` (SNAP, Exp 13-GPU, expt_v1/results/gpu). 3 sizes (3.2M/25.4M/85.3M) x 10 targets (2 per complexity n = 8/16/32/64/128 hidden states) x 4 alignment shares alpha (0.05, 0.15, 0.4, 1) x 3 seeds = 360 runs, 5 checkpoints each (T = 4.2M ... 1.07B tokens; L stops at 0.54B) = 1,800 (run, checkpoint) rows. Outcome: learning term = excess bits minus the exact identification floor. Nothing launched, nothing paid, Laolu not contacted. Scripts: `analyze.py` (part A), `lawB.py` (part B); outputs `partA_E.json`, `partB_law.json`.
11:Caveat: analyze.py also reads ../at1342/gpu_metrics.csv (the K to K_bits map, kept on the SNAP cluster, not in this repo); it is needed only for the "K in bits" column. lawB.py and all other numbers run from gpu_all_slice.csv alone.
13:## A. E = e_alpha / e_K per target loss, censoring handled
14:Per run, T* = tokens to reach the learning-term target eps*, log-log interpolated between checkpoints. A run that never gets there is **right-censored** (T* >= last checkpoint), one already there at the first checkpoint is left-censored (none occurred). Tobit regression of ln T* on ln alpha, ln n (size fixed effects when pooled), so censored runs stay in with their censored likelihood instead of being dropped or counted at the last checkpoint. e_alpha = -d ln T*/d ln alpha, e_K = d ln T*/d ln n, E = e_alpha/e_K. Denominators: 120 runs per size per eps*, 360 pooled.
16:Right-censored runs / 120 per size (S, M, L; pooled /360):
22:| eps* | S | M | L | pooled | pooled, K in bits |
30:Reading: once censored runs are kept, **E is about 1 at every eps* (0.98 to 1.09 pooled), not 0.58**. Alignment and complexity cost about the same data at the chosen targets; neither dial clearly dominates. It is a censoring-aware version of the earlier model-free estimate, not the frozen law's E (below).
archive/07_prequential_mdl_and_length_transfer/README.md:5:**Status:** Complete and archived. Gates 1, 2a, 2b, and 3 are `SUPPORTED`. Gate 4 is `NOT_ESTABLISHED` because pooled cascading-two-carry accuracy is 8
archive/08_rlvr_verifiable_reward_utility_laws/README.md:5:**Status:** Complete and archived. Gate 1 (post-RLVR loss), Gate 3 (utility reversal), and Gate 4 (remediation) are `SUPPORTED`. Gate 2, the pooled add
archive/06_compositional_carry_marginal_matched/:
ARTIFACT_SHA256.json
CKPT_compositional.md
PROTOCOL.md
README.md
RESULTS_compositional.md
compositional_results.pdf
compositional_results.png
expt_v1
report.py
results.md

archive/07_prequential_mdl_and_length_transfer/:
ARTIFACT_SHA256.json
CKPT_mdl_history.md
PROTOCOL.md
README.md
RESULTS_mdl_history.md
expt_v1
mdl_history_results.pdf
mdl_history_results.png
report.py
results.md

archive/08_rlvr_verifiable_reward_utility_laws/:
ARTIFACT_SHA256.json
CKPT_rlvr_utility.md
PROTOCOL.md
README.md
RESULTS_rlvr_utility.md
expt_v1
report.py
results.md
rlvr_utility_results.pdf
rlvr_utility_results.png

archive/11_transformer_calibrated_pretraining_horizon/:
ARTIFACT_SHA256.json
PROTOCOL.md
README.md
RESULTS_transformer_calibrated.md
expt_v1
report.py
results.md
transformer_calibrated_results.pdf
transformer_calibrated_results.png
16:- **Compositional Remediation & No-Harm Retention:** Under balanced post-training ($q_{\text{pre}}=0.10 \to q_{\text{post}}=0.50$), cascading two-carry accuracy rises from $68.32\%$ to **$99.90\%$** (**+31.58 pp** gain), while single-car
17:- **Gate 1 (Conditional Loss Prediction):** `NOT_ESTABLISHED` (0.99% [-11.40, 5.66] reduction; 1,000 steps of balanced post-training compressed final test loss to 0.02 bits across all widths, whereas online prequential MDL accumulated th
17:- **Data & splits:** Identical to `experiments/archive/06_compositional_carry_marginal_matched/expt_v1/config.json` (`digits = 3`, `split_seed = 20261026`, `180` eligible sums, `7,200` train pairs/mixture with exact 50%/50% ones/tens carry rates, `2,880` held-out `test` items = `720` per cell `(0,0), (1,0), (0,1), (1,1)`). Zero train/test overlap.
24:- **Data & splits:** Identical to `experiments/archive/11_transformer_calibrated_pretraining_horizon/expt_v1/config.json` (`digits = 3`, `split_seed = 20261111`, `180` eligible sums, `7,200` train pairs/mixture with exact 50%/50% ones/tens carry rates, `2,880` held-out `test` items). Zero train/test overlap.
52:- **Verification:** Independent plain-Python `verify35.py` (no shared analysis code) recomputing all seed means, pooled leads, and gate verdicts from raw per-cell JSONL/CSV outputs; `test_exp35.py` unit tests; `ARTIFACT_SHA256.json`.
1:# CKPT: Experiment 30 (Real-LLM Main Tier: `g1` seeds 1–2, `g2`, and `g3` on Sherlock)
10:- **Environment:** `$SCRATCH/tdc_gpu/venv_py312_torch260` (Python 3.12.1, PyTorch `2.6.0+cu124`, `transformers 4.57.6`), matching seed 0 (`54140287`).
11:- **Pre-launch status:** `6/49` runs `DONE` (`g1` seed-0: `base`, `E`, `H`, `M`, `N`, `Hrep`), `0` stale claims.
13:  - **Array 1 (`tdc_g1g2`):** Slurm ID **`57067274`**, indices `10,11,13,14,37,38,40,41,43,44,45,47,48%8` (13 runs: `g1` seeds 1–2 + `g2` `P` seeds 0–2; ~9.4 H100-hours).

exec
/bin/zsh -lc 'e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd experiments/archive; for f in 0{3,4,5,6,7,8,9}_*/RESULTS*.md 1{0,1}_*/RESULTS*.md; do echo "$f"; grep -inE '"'SUPPORTE[Dd]|NOT_ESTABLISHED|NOT_SUPPORTED' \""'$f" | head -9 | cut -c1-190; done' in /Users/brandomiranda/the-difficulty-confound
 succeeded in 366ms:
03_answer_matched_alignment/RESULTS_matched_alignment.md
5:**TLDR:** Changing training exposure reverses the carry-stratum difficulty ranking at every width; the frozen rank-reversal criterion is **SUPPORTED**. The separate starting-difficulty pre
24:Verdict: **SUPPORTED**. The frozen criterion requires both endpoint advantage means at least 10 points, both lower interval bounds above zero, and both advantages positive at each width. 
63:Starting-difficulty criterion: **NOT_ESTABLISHED**, relative error reduction **-61835.64% [-140226.76, 27.71]**. Required: at least 10% improvement, a positive lower interval bound, and a
04_monotone_ridge_heldout_addition/RESULTS_stable.md
5:**TLDR:** Repair criterion: **SUPPORTED**. Starting-difficulty feature criterion: **NOT_ESTABLISHED**. All 200 trajectories completed; all 3,840 forecasts and failed criteria are retained.
86:Frozen replication criterion: **SUPPORTED**. The endpoint advantages must each exceed 10 percentage points, have a positive interval lower bound, and remain positive at every width.
05_pretraining_history_and_retention/RESULTS_history_retention.md
5:**TLDR:** Starting-difficulty feature-value criterion: **SUPPORTED**. Targeted gap recovery & strict no-harm retention criterion: **SUPPORTED**. Pre-intervention ranking-reversal criterion
78:Frozen retention verdict: **SUPPORTED**. Requires initial gap lower bound ≥ 20 percentage points, gap-recovery fraction lower bound ≥ 50%, post-remediation target accuracy ≥ 90%, and cont
103:Frozen ranking-reversal verdict: **SUPPORTED**.
06_compositional_carry_marginal_matched/RESULTS_compositional.md
5:**TLDR:** Pure compositional carry ranking reversal (isolated single carries vs cascading two-carry chains): **SUPPORTED**. Balanced regime reversal ($S_{\text{iso}}$ vs $S_{\text{comp}}$)
19:Pure single-carry vs double-carry reversal gate: **SUPPORTED** (10-point threshold). Regime-level $S_{\text{iso}}$ vs $S_{\text{comp}}$ gate: **SUPPORTED** (5-point threshold). Intervals 
07_prequential_mdl_and_length_transfer/RESULTS_mdl_history.md
13:| **Gate 1: Conditional Loss Predictive Feature Value** | `stable_base` $\to$ `stable_difficulty` (joint held-out RMSE) | **36.22% [32.45, 40.51]** (`0.1470 -> 0.0938` bits) | $\ge 10.0\%
14:| **Gate 2a: Prequential Online MDL Reversal** | Online adaptation code-length gap (`pure_mdl_low` / `pure_mdl_high`) | **0.4423 [0.4043, 0.4824]** / **0.1773 [0.1525, 0.2016]** bits/item
15:| **Gate 2b: Prequential Online MDL Prediction** | `stable_base` $\to$ `stable_difficulty` (joint prequential RMSE) | **56.93% [55.01, 58.67]** (`0.1823 -> 0.0785` bits) | $\ge 10.0\%$, l
16:| **Gate 3: Pure Compositional Reversal (`step=0`)** | `(1,0)+(0,1)` vs `(1,1)` at $q_{\text{pre}}=.1$ / $.9$ | **46.06 [44.04, 48.26] pp** / **42.05 [39.95, 43.83] pp** | Both $\ge 10.0$
17:| **Gate 4: Compositional Remediation & Retention** | $q_{\text{pre}}=0.10 \to q_{\text{post}}=0.50$ (`step=1000`) | Recovery **104.29% [101.45, 107.53]**; control $\Delta$ **+5.13 [+4.13
29:- **Relative RMSE reduction (`stable_base` $\to$ `stable_difficulty`):** **36.22% [32.45, 40.51]** (`SUPPORTED`), also outperforming `stable_oracle_history` by **21.26% [16.50, 25.17]**.
39:- **Predicting Online Prequential MDL on Held-Out Scales & Histories:** Adding probed starting difficulty (`stable_difficulty` vs `stable_base`) reduces joint held-out prequential MDL RMS
46:- **Post-remediation (`step=1000`):** Cascading two-carry `(1,1)` accuracy rises to **81.09% [79.51, 82.88]** (**+48.03 [+46.18, +50.19] pp**, recovering **104.29% [101.45, 107.53]** of t
08_rlvr_verifiable_reward_utility_laws/RESULTS_rlvr_utility.md
13:| **Gate 1: Post-RLVR Loss Predictive Feature Value** | `stable_base` $\to$ `stable_difficulty` (joint held-out RMSE) | **39.87% [36.20, 50.17]** (`0.7809 -> 0.4696` bits) | $\ge 10.0\%$,
14:| **Gate 2: Additive RL Utility Law (Pooled Joint)** | `utility_base` $\to$ `utility_signal_difficulty` (joint $U$ RMSE) | **-15.78% [-35.91, 3.15]** (`17.34 -> 20.08` pp; **+48.56% at w=
15:| **Gate 3: RL Utility Reversal Across Histories** | $U = \text{Acc}_{1000} - \text{Acc}_0$ contrast (`u_low` / `u_high`) | **29.07 [26.32, 32.33] pp** / **32.70 [30.18, 35.20] pp** | Bot
16:| **Gate 4: Pure 0/1 RLVR Remediation & Retention** | $q_{\text{pre}}=0.10 \to \text{RLVR } (q_{\text{env}}=0.50, G=16)$ | Recovery **78.23% [72.58, 84.23]**; control $\Delta$ **+6.45 [+4
32:   - At width 384, pre-RLVR accuracy $\text{Acc}_0$ is already near ceiling ($78\%\text{–}99.8\%$), so true remaining headroom $1 - \text{Acc}_0$ is small ($0.2\text{–}22$ pp). Because th
33:   - By contrast, our multiplicative constrained monotone ridge law on post-RLVR log loss (`stable_difficulty` vs `stable_base`) naturally respects the zero-loss floor and achieves a **39
41:- **Post-RLVR (`step=1000`, $q_{\text{env}}=0.50$):** Cascading two-carry `(1,1)` accuracy rises to **67.93% [63.28, 72.89]** (**+35.49 [+33.27, +37.68] pp**, recovering **78.23% [72.58, 
42:- **RL Utility Reversal:** At $q_{\text{pre}}=0.10$, RLVR improves $S_{\text{comp}}$ by **+35.52 [+33.76, +37.34] pp** vs **+6.45 [+4.69, +7.91] pp** on $S_{\text{iso}}$ (`u_low = ` **29.
09_headroom_bounded_rlvr_utility_law/RESULTS_headroom_bounded.md
13:| **Gate 1: Structural repair** | `additive_base` → `bounded_base` ($G=16$, 192 joint targets) | **73.72% [70.43, 77.26]** (`17.62 -> 4.63` pp; 128 → 0 impossible forecasts) | $\ge 10\%$,
14:| **Gate 2: Probe features inside the bound** | `bounded_base` → `bounded_signal_difficulty` ($G=16$, 192 joint targets) | **8.10% [2.52, 14.39]** (`4.63 -> 4.26` pp) | $\ge 10\%$, lower 
15:| **Gate 3: Signal density across group sizes** | `bounded_base_g` → `bounded_signal_g` (864 targets, $G \in \{8, 64\}$) | **0.96% [0.44, 1.54]** (`9.81 -> 9.72` pp) | $\ge 10\%$, lower C
16:| **Gate 4: RL utility reversal (replication)** | `u_low` / `u_high` at step 1000, $G=16$ | **29.86 [26.75, 32.59] pp** / **34.49 [31.68, 37.09] pp** | Both $\ge 10$ pp, lower CIs $>0$, a
17:| **Gate 5: RLVR remediation and retention (replication)** | $q_{\text{pre}}=0.10$, step 1000, $G=16$ | Recovery **77.66% [72.94, 82.21]**; control $\Delta$ **+5.92 [+4.87, +7.01] pp** | 
10_autoregressive_transformer_replication/RESULTS_transformer_history.md
13:| **Gate 1: Conditional Loss Predictive Feature Value** | `stable_base` $\to$ `stable_difficulty` (joint held-out RMSE) | **0.05% [0.03, 2.84]** (`0.2242 -> 0.2241` bits) | $\ge 10.0\%$, 
14:| **Gate 2a: Prequential Online MDL Reversal** | Online adaptation code-length gap (`pure_mdl_low` / `pure_mdl_high`) | **0.0234 [0.0175, 0.0298]** / **0.0021 [0.0005, 0.0035]** bits/item
15:| **Gate 2b: Prequential Online MDL Prediction** | `stable_base` $\to$ `stable_difficulty` (joint prequential RMSE) | **3.77% [1.21, 6.93]** (`0.1200 -> 0.1155` bits) | $\ge 10.0\%$, lowe
16:| **Gate 3: Pure Compositional Reversal (`step=0`)** | `(1,0)+(0,1)` vs `(1,1)` at $q_{\text{pre}}=.1$ / $.9$ | **2.84 [2.01, 3.86] pp** / **0.87 [0.62, 1.17] pp** | Both $\ge 10.0$ pp, l
17:| **Gate 4: Compositional Remediation & Retention** | $q_{\text{pre}}=0.10 \to q_{\text{post}}=0.50$ (`step=1000`) | Recovery **95.10% [86.82, 100.41]**; control $\Delta$ **+0.02 [-0.10, 
29:- **Relative RMSE reduction (`stable_base` $\to$ `stable_difficulty`):** **0.05% [0.03, 2.84]** (`NOT_ESTABLISHED`), also comparing against `stable_oracle_history` (**0.04% [0.03, 1.70]**
39:- **Predicting Online Prequential MDL on Held-Out Scales & Histories:** Adding probed starting difficulty (`stable_difficulty` vs `stable_base`) reduces joint held-out prequential MDL RMS
46:- **Post-remediation (`step=1000`):** Cascading two-carry `(1,1)` accuracy rises to **99.76% [99.59, 99.89]** (**+2.70 [+1.82, +3.83] pp**, recovering **95.10% [86.82, 100.41]** of the in
11_transformer_calibrated_pretraining_horizon/RESULTS_transformer_calibrated.md
13:| **Gate 1: Conditional Loss Predictive Feature Value** | `stable_base` $\to$ `stable_difficulty` (joint held-out RMSE) | **0.99% [-11.40, 5.66]** (`0.0674 -> 0.0667` bits) | $\ge 10.0\%$
14:| **Gate 2a: Prequential Online MDL Reversal** | Online adaptation code-length gap (`pure_mdl_low` / `pure_mdl_high`) | **0.0666 [0.0606, 0.0715]** / **-0.0006 [-0.0075, 0.0056]** bits/it
15:| **Gate 2b: Prequential Online MDL Prediction** | `stable_base` $\to$ `stable_difficulty` (joint prequential RMSE) | **18.84% [5.88, 34.16]** (`0.1626 -> 0.1320` bits) | $\ge 10.0\%$, lo
16:| **Gate 3: Pure Compositional Reversal (`step=0`)** | `(1,0)+(0,1)` vs `(1,1)` at $q_{\text{pre}}=.1$ / $.9$ | **15.67 [12.13, 19.10] pp** / **15.70 [12.89, 18.17] pp** | Both $\ge 10.0$
17:| **Gate 4: Compositional Remediation & Retention** | $q_{\text{pre}}=0.10 \to q_{\text{post}}=0.50$ (`step=1000`) | Recovery **201.55% [181.21, 234.28]**; control $\Delta$ **+15.94 [+14.
29:- **Relative RMSE reduction (`stable_base` $\to$ `stable_difficulty`):** **0.99% [-11.40, 5.66]** (`NOT_ESTABLISHED`), also comparing against `stable_oracle_history` (**0.89% [-12.19, 5.0
39:- **Predicting Online Prequential MDL on Held-Out Scales & Histories:** Adding probed starting difficulty (`stable_difficulty` vs `stable_base`) reduces joint held-out prequential MDL RMS
46:- **Post-remediation (`step=1000`):** Cascading two-carry `(1,1)` accuracy rises to **99.90% [99.86, 99.94]** (**+31.58 [+27.57, +35.62] pp**, recovering **201.55% [181.21, 234.28]** of t

exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd experiments/archive; sed -n '5p' 06_*/RESULTS*.md; sed -n '17p' 11_*/RESULTS*.md; sed -n '13,16p' 08_*/RESULTS*.md | cut -c185-; sed -n '13,17p' 09_*/RESULTS*.md | cut -c170-; sed -n '14,25p' 03_*/RESULTS*.md; grep -nE '1\\.94|3\\.10|6\\.50' 06_*/RESULTS*.md | head -3; cd ..; grep -nE 'bootstrap|draw|target|non' 13_*/AT*/analyze.py | grep -E 'boot|300|draw' | head -9; grep -nEi 'diag|0.1|0.540|hinge' 25_*/RESULTS*.md | grep -E 'hinge|above|below|0.54' | head -5; nl -ba 35_*/results.md | sed -n '27,30p;48,51p'; ls -la ../paper_latex_and_notes/icml2027/_build | head -20" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 259ms:
**TLDR:** Pure compositional carry ranking reversal (isolated single carries vs cascading two-carry chains): **SUPPORTED**. Balanced regime reversal ($S_{\text{iso}}$ vs $S_{\text{comp}}$): **SUPPORTED**. Extrapolation repair criterion: **NOT_ESTABLISHED**. All 200 trajectories and 3,840 forecasts completed and verified.
| **Gate 4: Compositional Remediation & Retention** | $q_{\text{pre}}=0.10 \to q_{\text{post}}=0.50$ (`step=1000`) | Recovery **201.55% [181.21, 234.28]**; control $\Delta$ **+15.94 [+14.18, +17.80] pp** | Recovery lo $\ge 50\%$, target $\ge 85\%$, control $\Delta \ge -5.0$ pp | **`NOT_ESTABLISHED`** |
%$, lower CI $>0$, both widths improve, 0 invalid | **`SUPPORTED`** |
 w=96**, **-38.91% at w=384**) | $\ge 10.0\%$, lower CI $>0$, both widths improve | **`NOT_ESTABLISHED`** |
Both $\ge 10.0$ pp, lower CIs $>0$, all 5 widths $>0$ | **`SUPPORTED`** |
[+4.69, +7.91] pp** | Recovery lo $\ge 50\%$, control $\Delta \ge -5.0$ pp | **`SUPPORTED`** |
sts) | $\ge 10\%$, lower CI $>0$, both widths improve, 0 impossible | **`SUPPORTED`** |
$\ge 10\%$, lower CI $>0$, non-inferior at both widths, 0 impossible | **`NOT_ESTABLISHED`** |
\ge 10\%$, lower CI $>0$, non-inferior at both $G$, 0 impossible | **`NOT_ESTABLISHED`** |
 lower CIs $>0$, all 5 widths $>0$ | **`SUPPORTED`** |
87, +7.01] pp** | Recovery lo $\ge 50\%$, control $\Delta \ge -5$ pp | **`SUPPORTED`** |

| Contrast at 3,000 intervention updates | Mean [95% interval], percentage points | Seed standard deviation, points |
|---|---:|---:|
| No-carry advantage with 90% no-carry training | 25.30 [23.14, 27.26] | 3.21 |
| Two-carry advantage with 90% two-carry training | 24.58 [22.88, 26.19] | 2.56 |
| Alignment contrast A | 24.94 [23.27, 26.40] | 2.44 |
| Residual carry main effect S | 0.36 [-0.60, 1.40] | 1.57 |
| No-carry advantage under balanced training | 0.52 [0.22, 0.84] | 0.48 |
| A − absolute S | 24.58 [22.75, 25.97] | — |

Verdict: **SUPPORTED**. The frozen criterion requires both endpoint advantage means at least 10 points, both lower interval bounds above zero, and both advantages positive at each width. Ten points is a prespecified project practical margin, not a literature threshold. Intervals resample eight whole paired seed blocks 20,000 times, averaging widths within seed; they condition on one fixed test set. p-val=n/a: decision uses the interval gate, with no separate significance test. The A/S comparison applies only to this specified intervention and accuracy scale.

50:| 0.5 | Composed two-carry `(1,1)` | 89.32 [86.50, 92.33] |
60:# target-level bootstrap: resample the 2 targets per complexity level with replacement (all sizes, seeds, alphas, T of a target travel together)
12:- **That help needs their sequential structure (G4 SUPPORTED).** Word soup with the same word frequencies (`iid`) gives e_α 0.453, 0.0882 [0.0427, 0.131] above `hmm` and close to `masked` (0.438): it helps no more than ignoring the documents.
13:- **The slope is not one number (G5 SUPPORTED).** Above α = 0.2, e_α is 0.101 [0.0101, 0.165]; below it, 0.54 [0.511, 0.592]. Going from all target data to a 20% share barely costs anything (1.3× the tokens with `hmm`); from 20% to 2% costs 3.48×.
42:| G5 share-independent part: e_α low − e_α high (hmm, hinge at α 0.2) | 0.438 | [0.37, 0.565] | 0.51, 0.479, 0.444 | lower > 0 | **SUPPORTED** |
52:| hmm | 0.365 [0.329, 0.402] | 0.454 | 0.276 | 0.54 | 0.101 | 0.407 | 0.344 | 0.34 | 0.384 | 0.474 | 0.574 | 0.636 |
96:At all three thresholds e_α(masked) is far below 1, `masked` and `iid` sit above `hmm`, and the hinge difference is positive. G1 changes sign with the threshold and stays small.
    27	| **G2** | Arm B (Transformer `d_model=384`): passes per-width 10-pp gate at $\ge 1$ checkpoint | Passes at steps `[50, 100, 150]`; peak at step `100`: `46.44 [39.73, 54.13]` / `68.20 [59.42, 76.43]` pp | **SUPPORTED** |
    28	| **G3** | Arm A (Study 06 MLP): widths `32..128` pass $\ge 1$ step, $\rho \le -0.80$, `align(3000) - align(15000)` lower CI $>0$ | All 5 widths pass (incl. `384` at steps `50–300`); $\rho = -1.000$; diff `+16.62 [+14.20, +18.74]` pp | **SUPPORTED** |
    29	| **G4** | Final-step positive direction (95% lower CI $>0$ on both mixtures) | Arm A (15,000): acc `4.47 / 1.92` pp, bits `0.643 / 0.156`; Arm B (3,000): acc `1.60 / 0.45` pp, bits `0.117 / 0.023` | **SUPPORTED** |
    30	
    48	- Runs executed on CUDA (`torch 2.5.1+cu124`, RTX A4000) and used a distinct per-width minibatch generator seed offset (`seed + 30000 + int(round(q * 1000)) + width`) relative to Studies 06 and 11, causing small ~0.2–0.5 pp parity differences at reference steps (`22.19/17.44` vs `22.35/17.74` pp in Study 06; `15.24/15.18` vs `15.67/15.70` pp in Study 11; recorded in [repro_check35.json](repro_check35.json)); all qualitative and gate verdicts agree.
    49	- Scope remains exact 3-digit addition on small MLPs and 2-layer causal transformers; real-LLM behavior is tested separately in Experiment 30 (`experiments/gpu/`).
    50	- Peak steps are read on a fixed discrete checkpoint grid with pointwise 8-seed block intervals.
    51	
total 1000
drwxr-xr-x  10 brandomiranda  staff     320 Dec 25 15:52 .
drwxr-xr-x  13 brandomiranda  staff     416 Dec 25 14:53 ..
-rw-r--r--   1 brandomiranda  staff    9000 Dec 25 15:52 00_main.aux
-rw-r--r--   1 brandomiranda  staff   12096 Dec 25 15:52 00_main.bbl
-rw-r--r--   1 brandomiranda  staff     918 Dec 25 15:52 00_main.blg
-rw-r--r--   1 brandomiranda  staff   19139 Dec 25 15:52 00_main.fdb_latexmk
-rw-r--r--   1 brandomiranda  staff   23420 Dec 25 15:52 00_main.fls
-rw-r--r--   1 brandomiranda  staff   37910 Dec 25 15:52 00_main.log
-rw-r--r--   1 brandomiranda  staff       0 Dec 25 15:52 00_main.out
-rw-r--r--   1 brandomiranda  staff  389676 Dec 25 15:52 00_main.pdf

exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd experiments/archive; grep -niE 'RMSE|probe|joint|repair' 06_*/RESULTS*.md | cut -c1-290 | head -17; grep -niE '3\\.48|99\\.90|100\\.00|24\\.07' 04_*/RESULTS*.md | head -9; grep -nEi 'retention|12\\.13|12\\.1|gate 4|fail' 11_*/RESULTS*.md | head -10; grep -nE 'reduction|probe|1.94' 06_*/results.md | head -10; grep -nE 'Overfull|Warning|undefined' ../../"'$p/_build/00_main.log | head -25' in /Users/brandomiranda/the-difficulty-confound
 succeeded in 100ms:
5:**TLDR:** Pure compositional carry ranking reversal (isolated single carries vs cascading two-carry chains): **SUPPORTED**. Balanced regime reversal ($S_{\text{iso}}$ vs $S_{\text{comp}}$): **SUPPORTED**. Extrapolation repair criterion: **NOT_ESTABLISHED**. All 200 trajectories and 3,840
56:## Joint held-out prediction
33:| stable_base → stable_difficulty | 3.48 [1.12, 6.24] |
34:| legacy_difficulty → stable_difficulty | 100.00 [99.90, 100.00] |
35:| legacy_difficulty → ridge_difficulty | 100.00 [87.43, 100.00] |
90:| e_low | 24.07 [22.80, 25.46] |
95:| alignment_minus_abs_structure | 24.07 [22.60, 25.03] |
16:| **Gate 3: Pure Compositional Reversal (`step=0`)** | `(1,0)+(0,1)` vs `(1,1)` at $q_{\text{pre}}=.1$ / $.9$ | **15.67 [12.13, 19.10] pp** / **15.70 [12.89, 18.17] pp** | Both $\ge 10.0$ pp, lower CIs $>0$, all 5 widths $>0$ | **`SUPPORTED`** |
17:| **Gate 4: Compositional Remediation & Retention** | $q_{\text{pre}}=0.10 \to q_{\text{post}}=0.50$ (`step=1000`) | Recovery **201.55% [181.21, 234.28]**; control $\Delta$ **+15.94 [+14.18, +17.80] pp** | Recovery lo $\ge 50\%$, target $\ge 85\%$, control $\Delta \ge -5.0$ pp | **`NOT_ESTABLISHED`** |
29:- **Relative RMSE reduction (`stable_base` $\to$ `stable_difficulty`):** **0.99% [-11.40, 5.66]** (`NOT_ESTABLISHED`), also comparing against `stable_oracle_history` (**0.89% [-12.19, 5.04]**).
43:## 4. Pure Compositional Remediation & Strict No-Harm Retention ($q_{\text{pre}}=0.10 \to q_{\text{post}}=0.50$)
45:- **Pre-intervention (`step=0`):** Single-carry control `(1,0)+(0,1)` accuracy is **83.99% [82.12, 85.77]** vs cascading two-carry target `(1,1)` accuracy **68.32% [64.27, 72.35]** (initial gap **15.67 [12.13, 19.10] pp**).
14:| Starting-difficulty feature value under shared warmup (`stable_base` → `stable_difficulty`) | 0.4881 → 0.4786 bits/answer; reduction 1.94% [-3.10, 6.50] | Not established |
564:Package hyperref Warning: Ignoring empty anchor on input line 34.

codex
I reproduced the reported collapse scores and intervals. The fit uses only batch size 128, but including `M|8` drops held-out log-\(R^2\) from 0.819 to 0.494. I also found that Figure 2A’s axis limits hide 24 of the 168 interior observations. I’ll check the gate ledger and submission requirements before giving the verdict.
exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd experiments/archive; nl -ba 06_*/results.md | head -21; nl -ba 11_*/PROTOCOL.md | sed -n '35,42p'; nl -ba 11_*/results.md | head -21; nl -ba 05_*/results.md | head -20; grep -nEi 'no.carry|pair|answer' 03*/PROTOCOL.md | head -5; cd ..; grep -nE 'G3|G4|bootstrap' 29_*/expt_v1/results/gates.json | cut -c1-90 | head -10; ls gpu; grep -niE 'g3|math|49' 30_*/CKPT*.md | head -6; grep -n '300\\|BOOT' 13_*/AT*/analyze.py | head" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 113ms:
     1	# Compositional carry marginal-matched results
     2	
     3	**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/archive/06_compositional_carry_marginal_matched/results.md>
     4	
     5	Status: DONE — 200/200 trajectories and 40 warm starts complete; deterministic verification passed.
     6	
     7	**TLDR:** Holding **both** exact answer histograms (40 pairs per sum across 180 sums) **and** per-column marginal carry rates (**50.00% at ones, 50.00% at tens, 0.00% at hundreds**) strictly invariant across every training mixture—cutting input-digit marginal total variation distance by $>11\times$ from mean `0.443` down to **`0.0398`**—still reverses the difficulty ranking between isolated single carries `(1,0)+(0,1)` and composed cascading two-carry chains `(1,1)` at every width (**SUPPORTED**). [Full results and uncertainty](RESULTS_compositional.md).
     8	
     9	| Frozen comparison | Measured result | Verdict |
    10	|---|---|---|
    11	| Pure single-carry `(1,0)+(0,1)` lead over double-carry `(1,1)` at $q=0.1$ | 22.35 [20.60, 24.00] percentage points | Supported |
    12	| Pure double-carry `(1,1)` lead over single-carry `(1,0)+(0,1)` at $q=0.9$ | 17.74 [14.62, 21.12] percentage points | Supported |
    13	| Regime $S_{\text{iso}}$ vs $S_{\text{comp}}$ ranking reversal (`e_low`, `e_high`) | 22.39 [20.78, 23.93] and 18.07 [14.78, 21.61] percentage points | Supported |
    14	| Starting-difficulty feature value under shared warmup (`stable_base` → `stable_difficulty`) | 0.4881 → 0.4786 bits/answer; reduction 1.94% [-3.10, 6.50] | Not established |
    15	
    16	95% paired bootstrap intervals over eight seed blocks (20,000 draws); fixed test set with 2,880 questions (720 per carry cell). p-val=n/a.
    17	
    18	Completed in 2.12 minutes on skampere2 using eight parallel seed workers; frozen source `e76ac4084019845181ce072c92dc06875463063d`. All 200 final weights and 40 warm weights replayed with 0.0 bits discrepancy; 2,400 aggregate rows reconciled from 2,592,000 item observations; all 3,840 forecasts independently reconstructed. Canonical Mac verified all 1,507 artifact SHA-256 hashes. [Full report](RESULTS_compositional.md) · [Protocol](PROTOCOL.md) · [Checkpoint](CKPT_compositional.md).
    35	   - `SUPPORTED` iff both `pure_low` ($q_{\text{pre}}=0.1$) and `pure_high` ($q_{\text{pre}}=0.9$) are $\ge 10.0$ percentage points with 95% bootstrap lower bounds $> 0$ and positive point estimates at all 5 widths.
    36	5. **Gate 4 — Targeted Compositional Remediation & Strict No-Harm Retention ($q_{\text{pre}}=0.1 \to q_{\text{post}}=0.5$ at `step=1000`):**
    37	   - `SUPPORTED` iff pure carry initial gap lower bound $\ge 15.0$ pp, recovery fraction lower bound $\ge 50.0\%$, post-training target `(1,1)` accuracy $\ge 85.0\%$, and control `(1,0)+(0,1)` accuracy change estimate and 95% lower bound $\ge -5.00$ pp.
     1	# Experiment 11 Results: Calibrated Pretraining Horizon for Causal Autoregressive Transformers ($T_{\text{pre}}=300$)
     2	
     3	**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/archive/11_transformer_calibrated_pretraining_horizon/RESULTS_transformer_calibrated.md>
     4	
     5	**Frozen commit:** `d765818eb8a37f5b40cf8cb6440263f35c24e754` · **Verification:** `PASS` (`max_replay_bits_difference = 0.000e+00`, 200 trajectories, 200 final + 200 warm checkpoints replayed).
     6	
     7	---
     8	
     9	## 1. Executive Summary of Prospective Gates
    10	
    11	| Prospective Gate | Comparison / Metric | Estimate [95% Seed-Block CI] | Gate Criterion | Status |
    12	|---|---|---|---|---|
    13	| **Gate 1: Conditional Loss Predictive Feature Value** | `stable_base` $\to$ `stable_difficulty` (joint held-out RMSE) | **0.99% [-11.40, 5.66]** (`0.0674 -> 0.0667` bits) | $\ge 10.0\%$, lower CI $>0$, both widths improve, 0 invalid | **`NOT_ESTABLISHED`** |
    14	| **Gate 2a: Prequential Online MDL Reversal** | Online adaptation code-length gap (`pure_mdl_low` / `pure_mdl_high`) | **0.0666 [0.0606, 0.0715]** / **-0.0006 [-0.0075, 0.0056]** bits/item | Both $> 0$, lower CIs $>0$, all 5 widths $>0$ | **`NOT_ESTABLISHED`** |
    15	| **Gate 2b: Prequential Online MDL Prediction** | `stable_base` $\to$ `stable_difficulty` (joint prequential RMSE) | **18.84% [5.88, 34.16]** (`0.1626 -> 0.1320` bits) | $\ge 10.0\%$, lower CI $>0$ | **`SUPPORTED`** |
    16	| **Gate 3: Pure Compositional Reversal (`step=0`)** | `(1,0)+(0,1)` vs `(1,1)` at $q_{\text{pre}}=.1$ / $.9$ | **15.67 [12.13, 19.10] pp** / **15.70 [12.89, 18.17] pp** | Both $\ge 10.0$ pp, lower CIs $>0$, all 5 widths $>0$ | **`SUPPORTED`** |
    17	| **Gate 4: Compositional Remediation & Retention** | $q_{\text{pre}}=0.10 \to q_{\text{post}}=0.50$ (`step=1000`) | Recovery **201.55% [181.21, 234.28]**; control $\Delta$ **+15.94 [+14.18, +17.80] pp** | Recovery lo $\ge 50\%$, target $\ge 85\%$, control $\Delta \ge -5.0$ pp | **`NOT_ESTABLISHED`** |
    18	
    19	---
    20	
    21	## 2. Testing the Core Difficulty-Confound Thesis on Autoregressive Causal Transformers
     1	# Historical exposure and retention results
     2	
     3	**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/archive/05_pretraining_history_and_retention/results.md>
     4	
     5	Status: DONE — 200/200 post-training trajectories and 200/200 pretraining checkpoints complete; deterministic verification passed.
     6	
     7	**TLDR:** When starting checkpoints have heterogeneous pretraining exposure histories, adding independently probed starting difficulty (`stable_difficulty`) reduces joint held-out forecast error by **47.20% [42.88, 53.08]** over `stable_base` (**SUPPORTED**), outperforming even the oracle pretraining-history law (`stable_oracle_history`, 0.1580 vs 0.1004 bits/answer). Balanced post-training remediation recovers **87.55% [83.60, 90.72]** of the initial two-carry gap while improving control no-carry accuracy by **+1.09 [+0.33, +1.89]** percentage points, passing the strict no-harm retention criterion (**SUPPORTED**) that Experiment 01 missed. [Full results and uncertainty](RESULTS_history_retention.md).
     8	
     9	| Frozen comparison | Measured result | Verdict |
    10	|---|---|---|
    11	| Starting-difficulty feature value (`stable_base` → `stable_difficulty`) | 0.1902 → 0.1004 bits/answer; reduction 47.20% [42.88, 53.08] | Supported |
    12	| Oracle pretraining-history benchmark (`stable_base` → `stable_oracle_history`) | 0.1902 → 0.1580 bits/answer; reduction 16.94% [13.40, 24.82] | Supported |
    13	| Targeted gap recovery & strict no-harm retention ($q_{\text{pre}}=0.1 \to q_{\text{post}}=0.5$) | 87.55% [83.60, 90.72] gap recovered; control change +1.09 [+0.33, +1.89] pp (gate ≥ -5.00 pp) | Supported |
    14	| Pre-intervention difficulty ranking reversal (`e_low`, `e_high` at `step=0`) | 39.01 [36.31, 41.57] and 39.27 [37.02, 41.54] percentage points | Supported |
    15	
    16	95% paired bootstrap intervals over eight seed blocks (20,000 draws); fixed test set with 936 questions per carry stratum; joint prediction comparison has 192 targets per law. p-val=n/a.
    17	
    18	Completed in 1.67 minutes on skampere2 using eight parallel seed workers (two CPU threads per worker); frozen source `13a0bf6a4e0f5d2320b2ae29ee60faf27deef3c4`. All 200 final weights and 200 warm weights replayed with 0.0 bits discrepancy; 3,200 aggregate rows reconciled from 2,246,400 item observations; all 4,608 forecasts and active-set optima independently reconstructed. Canonical Mac verified all 2,231 artifact SHA-256 hashes. [Full report](RESULTS_history_retention.md) · [Protocol](PROTOCOL.md) · [Checkpoint](CKPT_history.md).
1:# Answer-matched alignment and carry demand
3:**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/03_answer_matched_alignment/PROTOCOL.md>
5:**TLDR:** Test whether changing only the training mixture reverses which addition stratum is harder while holding the answer distribution exactly fixed. A separate prospective prediction test asks whether an independent starting-difficulty measurement adds value beyond structure, exposure and resources.
7:Frozen before training on 10-16-2026. Configuration: [config.json](expt_v1/config.json). No model outcomes informed this design. A combinatorial feasibility check found 117 eligible answer values; this was not a training pilot. All results, including failures, will be published.
11:Exact addition of two integers from 000 through 999, encoded as six one-hot decimal digits; output four decimal digits. Reuse the existing, immutable `addition.py` oracle, carry definition and network from experiment 02 byte-for-byte (record hash); do not edit reference definitions or answers. The complete population is the same 500,500 unordered pairs used in experiments 01 and 02. Only sampling and analysis change. This is a restricted population follow-up, not a new skill. No-carry means maximum carry chain 0; two-carry means chain 2 with total below 1000. Three-carry cases are excluded because their output range cannot be exactly matched to no-carry cases.
6:  "G3": "NOT_ESTABLISHED",
7:  "G4": "NOT_SUPPORTED",
39:  "G3": {
53:  "G4": {
183:  "bootstrap": {
CKPT.md
README.md
common
g1_hard_to_easy_putnam_style_vs_gsm8k
g2_cross_domain_math_vs_poetry
g3_llm_complexity_vs_alignment_elasticity
launch
1:# CKPT: Experiment 30 (Real-LLM Main Tier: `g1` seeds 1–2, `g2`, and `g3` on Sherlock)
3:**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026/CKPT_exp30.md>
9:- **Data manifest:** `$SCRATCH/tdc_gpu/data/v1/manifest.json`, SHA-256 `168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997` (all 5 pools verified: `L1_gradeschool.jsonl`, `L2_competition.jsonl`, `L3_olympiad.jsonl`, `poetry.jsonl`, `web.jsonl`).
11:- **Pre-launch status:** `6/49` runs `DONE` (`g1` seed-0: `base`, `E`, `H`, `M`, `N`, `Hrep`), `0` stale claims.
12:- **Disjoint Slurm arrays submitted via `sherlockctl` (with `PLANS=g1,g2,g3` exported outside `--export=ALL` to avoid Slurm comma splitting; `--mail-type=BEGIN,END,FAIL --mail-user=brando.science@gmail.com`):**
14:  - **Array 2 (`tdc_g3`):** Slurm ID **`57067278`**, indices `0-8,15-35%8` (30 runs: `g3` non-shared cells; ~11.5 H100-hours).
69:B=int(sys.argv[1]) if len(sys.argv)>1 else 300

exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd experiments; grep -n -Ei '2\\.81|5\\.98|2\\.98|20\\.47|28\\.7|15[x×]|10,000' 28_*/RESULTS*.md gpu/g1*/*.md | cut -c1-370 | head -15; grep -nE 'e_alpha|C1|C2|batch|\\bB\\b' gpu/g3*/PROTOCOL.md | head -10; sed -n '10,19p' archive/03_*/PROTOCOL.md; grep -n '13\\|bootstrap' 32_*/results.md | head -5; grep -n 'fit\\|censor' 13_*/AT*/README.md | sed -n '9,13p'; grep -nE '0\\.106|0\\.234|drop' 29_*/RESULTS*.md | head -6; grep -inE 'ICML|paper|five|10,000|20,000' 28_*/results.md | head -5" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 141ms:
zsh:1: no matches found: 28_*/RESULTS*.md
zsh:1: no matches found: gpu/g3*/PROTOCOL.md

Exact addition of two integers from 000 through 999, encoded as six one-hot decimal digits; output four decimal digits. Reuse the existing, immutable `addition.py` oracle, carry definition and network from experiment 02 byte-for-byte (record hash); do not edit reference definitions or answers. The complete population is the same 500,500 unordered pairs used in experiments 01 and 02. Only sampling and analysis change. This is a restricted population follow-up, not a new skill. No-carry means maximum carry chain 0; two-carry means chain 2 with total below 1000. Three-carry cases are excluded because their output range cannot be exactly matched to no-carry cases.

## Answer-matched sampling

Enumerate every answer below 1000 with at least 60 unordered pairs in BOTH strata. Use ALL qualifying answers (expected 117), determined from inputs and unchanged reference arithmetic only. For each answer/stratum, permute indices with the single frozen split seed, allocate eight test, four calibration and four independent probe pairs, then reserve the remaining pool for training. The same fixed test/calibration/probe questions are used for every network. Exclude these pairs and their swaps from training.

Every training set contains 40 distinct pairs per answer. Mixture q is the fraction with a two-carry chain: q in .1,.3,.5,.7,.9 gives 4,12,20,28,36 two-carry pairs and complementary no-carry counts per answer. Within seed, use fixed per-answer/stratum permutations and nested prefixes across q; reshuffle the assembled set deterministically. Training set size is 4,680 for every q. Thus the complete answer histogram and total distinct-example count are EXACTLY identical across interventions. Within every test, calibration and probe split the complete answer histogram is identical across carry strata. Save input-digit marginal diagnostics: those marginals are NOT claimed matched.

## Training and execution
3:**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/32_main_hypothesis_pooled_verdict_start_13Dec2026/results.md>
5:**As of:** 12-13-2026, PST. **Status:** DONE (CPU only, no new GPU runs, no LLM in the analysis; LLM reviewers in QA only). Harness: plain Python + numpy (`recompute32.py`, `bits_reversal32.py`, `verify32.py`), reading committed tables at `6e260e63`. No frozen gate is changed or re-decided here. This folder (1) pools the frozen verdicts, (2) recomputes the feedforward reversal gates of archive 03, 04, 05 and 06 from committed tables with code that shares nothing with the original analyses, and (3) adds one exploratory check: what is left of the reversal at the largest width?
9:- **Main hypothesis, as the paper operationalises it (on a fixed task, changing only the training mixture reverses which items look harder): CONFIRMED on controlled exact addition, as a width-averaged, finite-budget effect.** Four eight-seed feedforward studies pass their frozen reversal gate (>= 10 points each way, 95% seed-block interval above 0), and all four are recomputed here to 1e-9: archive 03 **25.30 [23.14, 27.26] / 24.58 [22.88, 26.19]** points, 04 **24.07 [22.80, 25.46] / 24.48 [22.77, 26.06]**, 05 (pretraining histories) **39.01 [36.31, 41.57] / 39.27 [37.02, 41.54]**, 06 (carry marginals matched, pure contrast) **22.35 [20.60, 24.00] / 17.74 [14.62, 21.12]**. The causal-transformer study 11 also passes its accuracy reversal (**15.67 [12.13, 19.10] / 15.70 [12.89, 18.17]**, quoted from the frozen summary, not recomputed here), while its bits reversal and two other gates are NOT ESTABLISHED. Item difficulty fitted under one mixture does not carry over to another (Exp 31, a Rasch re-analysis of the archive 03 and 06 networks: cross-entropy gap **0.467 [0.432, 0.502]** and **0.300 [0.265, 0.335]** nats, threshold 0.05; its G3b gate failed).
10:- **New here (exploratory, not a gate): the reversal is a small-capacity effect. The frozen 10-point bar fails at the largest width in 03, 04, 05 and 06.** Accuracy leads at the largest width: 03 (width 256) **2.30 [1.50, 3.22] / 1.46 [1.08, 1.79]**; 04 (width 384) **0.55 [0.28, 0.81] / 0.24 [0.11, 0.39]** (exactly 0 on 1/8 and 2/8 seeds, which are perfect on both strata); 05 (width 384, seed mean; no per-width interval computed) **7.04 / 7.51**; 06 full-stratum contrast (width 384) **7.02 [6.30, 7.77] / 3.13 [2.65, 3.65]**. Log-loss leads stay positive on 8/8 seeds but also shrink: 03 from 4.41 / 4.18 bits/answer at width 32 to **0.121 [0.071, 0.182] / 0.061 [0.049, 0.074]**; 04 from 3.78 / 3.82 to **0.026 [0.014, 0.038] / 0.012 [0.008, 0.017]**; 06 from 3.43 / 2.40 to **0.494 [0.430, 0.545] / 0.162 [0.142, 0.183]**. So both accuracy and loss gaps shrink toward zero with width at a fixed 3,000-step budget; loss only keeps finer resolution near the accuracy ceiling. In the transformer studies the residual is not there: archive 10 saturates below 0.005 bits on both strata at widths 64-384, and archive 11's online-code (prequential bits) reversal after q = 0.9 is -0.0006 [-0.0075, +0.0056] bits/item.
11:- **Not established on real language models.** The frozen g1 main tier (A1-A3b: 3 seeds at 40M tokens) has not run. At 10M tokens and lr 5e-6 (3-seed check, not a frozen gate), easy-only minus hard-only on GSM8K is **-0.94 [-2.98, +1.09]** points (paired seed differences -2.05, -0.91, +0.15 from item counts), so A1's support conditions (>= +3, lower bound > 0, all seeds > 0) are not met and its falsification bar (upper bound < +1) is not met either; at lr 2e-5 it is **+1.87 [+0.03, +3.69]**. The 40M seed-0 preview (Exp 28) is **-1.29 [-4.25, +1.59]** (A1), **+2.29 [-2.29, +6.87]** on MATH-500 levels 4-5 (A2), **-0.76 [-3.41, +1.82]** (A3a), status UNRESOLVED. Training history still moves the LLM's scores: hard maths minus web text **+20.47 [17.51, 23.50]** GSM8K points, and fresh hard data minus a 15x-repeated hard slice (A3b preview, confounded with lower document diversity) **+10.61 [7.66, 13.50]**. Exp 31's real-LLM gate G7 (within-family item-difficulty agreement exceeds between-family agreement, i.e. family-specific difficulty) failed: 2 of 26 matrices Holm-significant over 65 models with one eligible family pair (Qwen, Yi), line 9, median T 0.022.
52:Laolu's frozen value (his M_K_both law, with an identification-floor offset and a complexity-dependent exponent): 0.575 [0.567, 0.586]. My laws, which have no offset term and fit the learning term in log space, give 0.77-0.85.
55:- The law-based E is below 1 (0.58 frozen; 0.77-0.85 here); the T*-based E with censoring kept is about 1 (0.98-1.09). They differ because a power law fit over all five checkpoints is dominated by early, high-loss rows and by the plateau near the resolution floor, while T* at a fixed eps* looks only at the crossing. So E < 1 is a property of the law fit, not of the crossing times.
60:1. Only 10 targets (2 per complexity level). The bootstrap resamples targets within level (all sizes, seeds, alphas travel together); with 2 per level it understates uncertainty, so read the intervals as a lower bound. Bootstrap of held-out errors does not refit.
61:2. Five checkpoints spaced 4x apart; T* is a log-log interpolation. At eps* 0.02, 51% of runs are censored (S 59%, S's n=128 runs all censored), so those e values lean on the Tobit's normal-error extrapolation.
62:3. Single Tobit sigma; heteroskedasticity by size not modelled (per-size fits shown).
15:| **G3** | B=128: e_alpha(cosine) minus e_alpha(constant) (equivalence in (-0.15, +0.15)) | 0.106 | [0.0456, 0.161] | 0.0703, 0.117, 0.134 | **NOT_ESTABLISHED** | SUPPORTED |
16:| **G4** | B=16: e_alpha(cosine) minus e_alpha(constant) (equivalence in (-0.15, +0.15)) | -0.234 | [-0.275, -0.165] | -0.165, -0.275, -0.207 | **NOT_SUPPORTED** | SUPPORTED |
37:- **Prediction misses (`PREDICTIONS.md`):** `G3` came out `NOT_ESTABLISHED` (`0.106`, predicted `SUPPORTED` at `+0.02`); `G4` came out `NOT_SUPPORTED` (`-0.234`, predicted `SUPPORTED` at `+0.01`); `G2` is `0.108` against a predicted range of `[+0.14, +0.38]`; schedule-efficiency shift `-1.16` nats against a predicted `-0.35` to `-0.10`; `cosine` left-censoring at $2^{20}$ `7` cells vs predicted `0%`.
38:- **Matched-LR control (`M`, `B = 16`, where the pilot chose the same LR multiplier for both schedules):** `e_alpha` falls from `0.749` (`constant`) to `0.393` (`cosine`), so the `G4` drop is not explained by the `S`, `B = 16` LR pick alone.
7:**Bottom line.** At seed 0 and 40M tokens, the hard-only arm (olympiad-style, "Putnam-style" maths) scored 1.29 GSM8K points above the easy-only arm, with an interval spanning zero: E - H = **-1.29 points [-4.25, +1.59]** (frozen bootstrap; A1 would need >= +3, and the interval is too wide to show equivalence under the frozen +1-point bar). Hard-only data is slightly ahead on MATH-500 levels 4-5, but too little to say: H - E = **+2.29 [-2.29, +6.87]**. Both maths arms gain about 15 GSM8K points over the base model (28.7%), while the web-text control *loses* 4.8. The one large observed effect: the arm trained on a 2.5M-token hard slice repeated 15 times (Hrep) scores **10.61 points [7.66, 13.50]** lower on GSM8K than fresh hard data (repetition and lower data diversity are confounded here), and Hrep is the only maths arm whose GSM8K falls sharply during training (45.3% at 10.5M tokens to 33.8% at 40M). All five seed-0 preview predictions (PROTOCOL.md Section 4; not the original g1 plan's prediction of E - H >= +3) held. The sign agrees with the 10M-token pilot and 3-seed re-grade (E - H = -2.58 and -0.94 at 5e-6). One seed cannot say how skills are organised; the 3-seed main tier is needed.
9:## Readings (step 610, 40.0M tokens, seed 0; 95% paired item bootstrap, 10,000 draws)

exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; python3 -B -c 'import glob,sys,json,numpy as np,math,pathlib
d=pathlib.Path(glob.glob(\"experiments/26_*/expt_v1\")[0]).resolve();sys.path.insert(0,str(d));import analyze26 as A
cfg=A.load_config()
rows=A.subgrid_a_rows(A.tstar_table(A.read_runs(d/\"results\"),cfg[\"analysis\"][\"eps_star\"],cfg[\"grid\"][\"T_checkpoints\"][-1]))
params=json.load(open(d/\"results/analysis.json\"))[\"reported\"][\"law_B128_params\"]
p=A.g3_backtest(cfg,rows,lambda r:1)[-1]
for k,v in p.items():print(k,np.exp(v),np.exp(v)/np.array([params[k][\"T0_tokens\"],params[k][\"T1_tokens\"]])-1)
for r in rows:
 if r[\"batch_docs\"]"'!=128:r["lnT"]=0.
print("fit unchanged after held outcomes zeroed in memory",p==A.g3_backtest(cfg,rows,lambda r:1)[-1])'"'" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 993ms:
M|8 [1.93004027e+07 1.00000000e+00] [0. 0.]
M|32 [22141614.34998095  2098802.02175938] [0. 0.]
S|8 [7275580.78549806 1380084.29877238] [0. 0.]
S|32 [5554312.9894683  3568715.37627293] [0. 0.]
fit unchanged after held outcomes zeroed in memory True

exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd experiments; ls gpu/g3*; grep -nE '2\\.81|5\\.98|2\\.98|20\\.47' 28_*/results.md gpu/g1*/*.md | cut -c1-300 | head -10; nl -ba 13_*/AT*/README.md | sed -n '30,35p;50,55p'; nl -ba 29_*/expt_v1/results/gates.json | head -10; grep -n -E 'Study|established|NOT_ESTABLISHED' 32_*/results.md | grep -E '03 |04 |05 |06 |07 |08 |09 |10 |11 ' | head -12 | cut -c1-200; sed -n '5,14p' archive/05_*/results.md" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 99ms:
PLAN.md
analyze.py
config.json
28_gpu_g1_main_seed0_harvest_start_02Dec2026/results.md:17:| R5: GSM8K H - N | **+20.47** | [+17.51, +23.50] | | **yes** | descriptive | P3 (> 0, visible): held |
    30	Reading: once censored runs are kept, **E is about 1 at every eps* (0.98 to 1.09 pooled), not 0.58**. Alignment and complexity cost about the same data at the chosen targets; neither dial clearly dominates. It is a censoring-aware version of the earlier model-free estimate, not the frozen law's E (below).
    31	
    32	## B. Interaction law vs separable law, held out
    33	Separable law (the shape of Laolu's M_K_coef law without its identification-floor offset, since the learning term already has the floor removed): ln L = c + kappa ln n + b ln alpha - gamma ln T (size intercepts when pooled). Interaction law adds delta ln n ln alpha (alignment cost depends on complexity). Also a variant with a complexity-dependent learning rate (adds gamma1 ln n ln T, columns 'rate') and one with both extras (columns 'both'). Fit by OLS on ln(learning term) over runs/checkpoints whose learning term is above the 0.015-bit resolution floor (1,571 of 1,800 rows kept; 229 dropped = 12.7%); "clip" variant keeps all 1,800 with values clipped at 0.015 (below).
    34	
    35	Held-out RMSE in log2 units (factor 2^RMSE), pooled, rows above the floor:
    50	- separable: 0.85 [0.82, 0.88], the same at every eps* (e_alpha 0.40, e_K 0.47); per size S 0.87, M 0.86, L 0.77.
    51	- interaction + rate variant: eps* 0.02: 0.77 [0.74, 0.79]; 0.05: 0.81 [0.78, 0.84]; 0.10: 0.85 [0.82, 0.88]; per size at 0.02: S 0.91, M 0.69, L 0.60.
    52	Laolu's frozen value (his M_K_both law, with an identification-floor offset and a complexity-dependent exponent): 0.575 [0.567, 0.586]. My laws, which have no offset term and fit the learning term in log space, give 0.77-0.85.
    53	
    54	## What the two parts say together
    55	- The law-based E is below 1 (0.58 frozen; 0.77-0.85 here); the T*-based E with censoring kept is about 1 (0.98-1.09). They differ because a power law fit over all five checkpoints is dominated by early, high-loss rows and by the plateau near the resolution floor, while T* at a fixed eps* looks only at the crossing. So E < 1 is a property of the law fit, not of the crossing times.
     1	{
     2	 "eps_star": 0.1,
     3	 "verdicts": {
     4	  "G1": "SUPPORTED",
     5	  "G2": "SUPPORTED",
     6	  "G3": "NOT_ESTABLISHED",
     7	  "G4": "NOT_SUPPORTED",
     8	  "G5": "SUPPORTED"
     9	 },
    10	 "detail": {
Status: DONE — 200/200 post-training trajectories and 200/200 pretraining checkpoints complete; deterministic verification passed.

**TLDR:** When starting checkpoints have heterogeneous pretraining exposure histories, adding independently probed starting difficulty (`stable_difficulty`) reduces joint held-out forecast error by **47.20% [42.88, 53.08]** over `stable_base` (**SUPPORTED**), outperforming even the oracle pretraining-history law (`stable_oracle_history`, 0.1580 vs 0.1004 bits/answer). Balanced post-training remediation recovers **87.55% [83.60, 90.72]** of the initial two-carry gap while improving control no-carry accuracy by **+1.09 [+0.33, +1.89]** percentage points, passing the strict no-harm retention criterion (**SUPPORTED**) that Experiment 01 missed. [Full results and uncertainty](RESULTS_history_retention.md).

| Frozen comparison | Measured result | Verdict |
|---|---|---|
| Starting-difficulty feature value (`stable_base` → `stable_difficulty`) | 0.1902 → 0.1004 bits/answer; reduction 47.20% [42.88, 53.08] | Supported |
| Oracle pretraining-history benchmark (`stable_base` → `stable_oracle_history`) | 0.1902 → 0.1580 bits/answer; reduction 16.94% [13.40, 24.82] | Supported |
| Targeted gap recovery & strict no-harm retention ($q_{\text{pre}}=0.1 \to q_{\text{post}}=0.5$) | 87.55% [83.60, 90.72] gap recovered; control change +1.09 [+0.33, +1.89] pp (gate ≥ -5.00 pp) | Supported |
| Pre-intervention difficulty ranking reversal (`e_low`, `e_high` at `step=0`) | 39.01 [36.31, 41.57] and 39.27 [37.02, 41.54] percentage points | Supported |

exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd experiments; grep -n -Ei 'g3|batch|frozen|gate|crossing|α' gpu/g3*/PLAN.md | head -8 | cut -c1-300; rg -n '2\\.81.{0,28}5\\.03|5\\.98.{0,18}9\\.72' -g '*.md' | head -8 | cut -c1-400; grep -n -iE 'wild|https|huggingface' 31_*/PROTOCOL.md | head -7 | cut -c1-330; grep -ni 'G[1-5]\\|boot\\|test' 26_*/RESULTS*.md | head -12 | cut -c1-280; grep -n 'Supp\\|NOT_' archive/0{1,2}_*/results.md | head -10 | cut -c1-170" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 365ms:
1:# g3: LLM complexity versus alignment. The real-model counterpart of Exp 13's elasticity ratio
3:**Doc link:** <https://github.com/brando90/the-difficulty-confound/blob/main/experiments/gpu/g3_llm_complexity_vs_alignment_elasticity/PLAN.md>
9:The paper's claim is that the data a target needs depends more on alignment (how much of the training mix is the target) than on complexity (how hard the target is). Exp 13-small tested this on GINC-style hidden Markov model (HMM) mixtures and found the reverse: the elasticity ratio E = e_α/e_K, h
11:g3 measures the same ratio on a real pretrained model, with maths difficulty as complexity and the share of target-level data in the mix as alignment. It answers whether 0.80 is a property of small synthetic HMMs or also of fine-tuning a language model.
15:For each target level k (complexity proxy K_k) and target share α, T*(k, α) is the number of training tokens needed to reach half of the improvement in held-out bits per byte that full alignment (α = 1) reaches at 40M tokens. Fit on all cells:
17:log T* = c + e_K · log K − e_α · log α, and E = e_α / e_K.
23:## 3. Gates
25:| Gate | Quantity | SUPPORTED if | FALSIFIED / REVERSED if |
36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026/qa/qa_codex_vals.md:2057:   228	At the 10M-token 3-seed re-grade, GSM8K $\text{E}-\text{H}$ is $-0.94\,[-2.98, +1.09]$ pp at $5\times 10^{-6}$ vs.\ $+1.87\,[+0.03, +3.69]$ pp at $2\times 10^{-5}$ (paired item-level bootstrap conditional on the 3 seeds; the saved 3-seed $t(2)$ interval at $2\times 10^{-5}$ is $[-5.98, +9.72]$ pp, and t
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/qa/qa_agy_carbon_high.md:15:- **M2 (Uncertainty misdescription) — RESOLVED (1 Minor Table 1 caption remnant):** [00_main.tex](file:///Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_main.tex#L77), [Table 2](file:///Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_ma
gpu/CKPT.md:68:- 10-22-2026 02:50 `seeds3` re-grade: 16/16 re-graded with the pilot engine (arrays 48812674, 48821682, 48901686, report 48901689; 1.63 H100-hours, sacct). Readout (`results_3seed/regrade/`, `README_regrade.md`): E-H GSM8K -0.94 [-2.98, 1.09] at 5e-6 and +1.87 [0.03, 3.69] at 2e-5; interaction +2.81 [0.66, 5.03]. Verdicts: sign flip LR-DEPENDENT, SIGN NOT ESTABLISHED; P1 (E-H >= 3 a
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/qa/qa_codex_vals_readonly.md:3329:   178	To test whether these mechanisms transfer to pretrained language models, we pre-registered three shared-registry plans on \texttt{Qwen2.5-0.5B} ($40\text{M}$ tokens, constant lr $5\times 10^{-6}$, 3 seeds, full fine-tuning, 49 shared runs): \texttt{g1} (hard-to-easy: olympiad vs grad
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/qa/qa_codex_vals_readonly.md:10994:/readout/gsm8k_E_minus_H@2e-05/ci95_seeds_t [-5.98, 9.72]
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/qa/qa_codex_vals_readonly.md:11248:The paper’s real-LLM intervals are item-bootstrap intervals conditional on three seeds. For the reported `+1.87 pp` result, the saved seed-level interval is `[-5.98, +9.72]`, so the paper needs to distinguish those uncertainty sources. Experiment 30’s array indices do partition the remaini
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/qa/qa_codex_vals_readonly.md:11426:| M2 | [ICML main:73](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_main.tex:73), lines 140 and 178 | **Uncertainty is misdescribed.** The Tobit interval uses **300 target-bootstrap draws**, not 20,000 seed draws; Experiment 31 uses jackknife intervals. The
35_carry_matched_and_transformer_width_budget_trajectories_start_25Dec2026/qa/qa_codex_vals_readonly.md:11457:| M2 | [ICML main:73](/Users/brandomiranda/the-difficulty-confound/paper_latex_and_notes/icml2027/00_main.tex:73), lines 140 and 178 | **Uncertainty is misdescribed.** The Tobit interval uses **300 target-bootstrap draws**, not 20,000 seed draws; Experiment 31 uses jackknife intervals. The
14:- No item-level analysis happened before this commit. In this run I read only folder listings, README, DATA_DICTIONARY and PROTOCOL files, `heldout_items.npz` item metadata (`a`, `b`, `carry`, `cell`, ids; no accuracy), the Experiment 71 scripts (code, no results), and the list of the 65 model names in the WILD parquet (names
54:### E. WILD (E3) details
62:- `irt_core.py` (fits, tests), `gates.py` (G2 to G5, G7, H1), `sim.py` (E2), `e1_checkpoints.py`, `e3_wild.py`, `verify.py`, `tests/`, `lean/`. pytest: H1 order on simulated complete matrices; parameter recovery in a well-specified simulation; analytic gradient against finite differences for the Rasch and 2PL M-step objective
65:### G. Family table (65 WILD models, written from the model names alone)
138:Copied from section 4 of the dated Google Doc "Difficulty, IRT and low accuracy is hard" (https://docs.google.com/document/d/1yKE2cuvRE-rSq2EFP7joc-UY8vpgzao6sXuPP-Ukt8g/edit), plan v2 of 11 Dec 2026. Tables are converted to Markdown pipes; no word is changed.
157:| H1 | Check, not a finding: in a Rasch fit to a complete matrix, difficulty order is the reverse of item accuracy order | Exact for items with at least one right and one wrong answer | Unit test (pytest, and a Lean 4 lemma): sign of (b_j minus b_k) is the opposite of the sign of (score_j minus score_k) for every pair of int
163:| H7 | Real LLMs: models from different developer families rank the same items differently, more than chance | Not expected in most matrices: deployed models share much training data. My prior: about 30% that G7 passes | G7: T (defined in 4.5) is above the 95th percentile of a permutation null (family labels permuted among m
1:# Results: Experiment 26, Batch-Size and Extended-LR Test of Step-Limited Dilution Elasticity
4:**Data & splits:** Held-out `test` split (`n = 1,024` 128-token documents/target, `eval_seed = 20261020`, zero overlap with `train` and `validation`); learning-rate choices use independent `validation` split (`n = 256` documents/target, `val_seed = 20261201`); zero-shot law bac
5:**Metric:** Data bill $T^\star$ (tokens to reach held-out `test` learning error $\varepsilon_{\text{learn}} \le 0.10$ bits/token, range $[2^{18}, 2^{26}]$, lower is better; reference $0$ bits/token = exact forward-algorithm Bayes limit).
6:**Uncertainty:** 95% percentile intervals from two-stage cluster bootstrap (`3` gated seeds `26101, 26202, 26303` x `2` targets/level across $n \in \{8, 32\}$, `20,000` draws, `0` degenerate; `p-val=n/a`).
13:| **G1** | e_B(alpha=1): log-token slope on +ln B across B in {16, 64, 128} | 0.619 | [0.576, 0.673] | 0.578, 0.641, 0.638 | **SUPPORTED** | SUPPORTED |
14:| **G2** | e_alpha(hmm, B=16) minus e_alpha(hmm, B=128) | 0.31 | [0.189, 0.445] | 0.256, 0.385, 0.288 | **SUPPORTED** | SUPPORTED |
15:| **G3** | 1 - RMSE(step_law) / RMSE(token_law) on held-out B in {16, 64} | 0.299 | [0.0486, 0.439] | 0.198, 0.374, 0.405 | **SUPPORTED** | SUPPORTED |
16:| **G4** | e_alpha(masked, B=16) minus e_alpha(masked, B=128) | 0.233 | [0.0844, 0.29] | 0.297, 0.154, 0.242 | **SUPPORTED** | SUPPORTED |
17:| **G5** | B=128: e_alpha(hmm, validation-tuned [0.25x..32x]) minus e_alpha(hmm, fixed 4x) | 0.15 | [0.0841, 0.231] | 0.127, 0.192, 0.0959 | **SUPPORTED** | NOT_ESTABLISHED |
21:## Elasticities Across Batch Sizes (Subgrid A, Held-Out Test, `n = 72` Runs per Fit)
28:- **Out-of-sample critical-batch law (`G3`):** Held-out $B \in \{16, 64\}$ log-bill RMSE falls from `0.808` (`token_law`) to `0.566` (`step_law`), relative reduction `0.299 [0.0486, 0.439]`.
33:**TLDR-end:** [the-difficulty-confound: Exp 26 results] Verdicts across 552 verified runs on skampere1 GPUs 1–4: G1 SUPPORTED, G2 SUPPORTED, G3 SUPPORTED, G4 SUPPORTED, G5 SUPPORTED.
archive/02_heldout_exposure_difficulty_laws/results.md:7:Updated: 10-16-2026. Execution status: COMPLETE. Scientific verdict: NOT_ESTABLISHED. Frozen source: `337149b0512

exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd experiments; grep -n -i 'wild' 31_*/PROTOCOL.md | head -4; grep -in 'boot\\|t(2)\\|5.98' gpu/g1*/results_3seed/regrade/README_regrade.md | head -7; grep -nEi 'boot|interval|censor|M\\|8' 26_*/RESULTS*.md | head -7; grep -n -i 'alpha\\|arm\\|mask' 25_*/expt_v1/analyze25.py | grep -i 'hinge\\|low\\|high' | head -10; grep -n -i '0\\.24\\|7\\.51' 32_*/results.md | head -3 | cut -c1-280; grep -ni -E 'boot|draw' 34_*/PROTOCOL.md | head -5 | cut -c1-230; grep -n -E '"'^[''^%].*(AI Disclosure|Disclosure Statement)'"' ../"'$p/00_main.tex; nl -ba 31_*/results.md | sed -n '"'73,76p'" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 216ms:
14:- No item-level analysis happened before this commit. In this run I read only folder listings, README, DATA_DICTIONARY and PROTOCOL files, `heldout_items.npz` item metadata (`a`, `b`, `carry`, `cell`, ids; no accuracy), the Experiment 71 scripts (code, no results), and the list of the 65 model names in the WILD parquet (names only, no scores; its SHA-256 matched `a05b82039576b994143f4fc2660dd2f2765099e0442315a18a84c3a945cd4aca`).
54:### E. WILD (E3) details
62:- `irt_core.py` (fits, tests), `gates.py` (G2 to G5, G7, H1), `sim.py` (E2), `e1_checkpoints.py`, `e3_wild.py`, `verify.py`, `tests/`, `lean/`. pytest: H1 order on simulated complete matrices; parameter recovery in a well-specified simulation; analytic gradient against finite differences for the Rasch and 2PL M-step objectives; byte-identical reruns. Lean 4: (1) shared exposure vector implies the Bernoulli log-likelihood depends on complexity and exposure only through c_j - gamma E_type / a_j; (2) for fixed ability and an interior item the Rasch expected score is strictly decreasing in b, which with the score equation orders b opposite to score. Statements are about the matrix likelihood; `#print axioms` output saved.
65:### G. Family table (65 WILD models, written from the model names alone)
zsh:1: no matches found: gpu/g1*/results_3seed/regrade/README_regrade.md
6:**Uncertainty:** 95% percentile intervals from two-stage cluster bootstrap (`3` gated seeds `26101, 26202, 26303` x `2` targets/level across $n \in \{8, 32\}$, `20,000` draws, `0` degenerate; `p-val=n/a`).
74:    """Per (size, n, arm, alpha) cell, the multiplier with the lowest weighted mean ln T* (a censored run counts at its
104:def design(rows, kind, hinge_alpha=None):
105:    """'pooled': [S, M dummies, ln alpha, ln n]; 'single': [1, ln alpha, ln n]; 'hinge': pooled + min(ln a - ln k, 0)."""
108:        h = np.minimum(np.log([r['alpha'] for r in rows]) - math.log(hinge_alpha), 0.0)
113:def fit(rows, kind, wt, start, hinge_alpha=None):
114:    X, y, st = design(rows, kind, hinge_alpha)
129:    ref, k = cfg['grid']['reference_multiplier'], cfg['analysis']['hinge_alpha']
145:    out['e_alpha_high|hmm|tuned'] = float(-b[2])
146:    out['e_alpha_low|hmm|tuned'] = float(-b[2] - b[4])
151:    out['G5'] = out['e_alpha_low|hmm|tuned'] - out['e_alpha_high|hmm|tuned']
10:- **New here (exploratory, not a gate): the reversal is a small-capacity effect. The frozen 10-point bar fails at the largest width in 03, 04, 05 and 06.** Accuracy leads at the largest width: 03 (width 256) **2.30 [1.50, 3.22] / 1.46 [1.08, 1.79]**; 04 (width 384) **0.55 [0.2
11:- **Not established on real language models.** The frozen g1 main tier (A1-A3b: 3 seeds at 40M tokens) has not run. At 10M tokens and lr 5e-6 (3-seed check, not a frozen gate), easy-only minus hard-only on GSM8K is **-0.94 [-2.98, +1.09]** points (paired seed differences -2.05
60:Accuracy at the largest width, final step (training-majority stratum / minority stratum): 03 100.0 / 97.7 (q 0.1) and 100.0 / 98.5 (q 0.9); 04 100.0 / 99.5 and 100.0 / 99.8; 06 99.9 / 92.9 and 99.8 / 96.7 (06 is not a ceiling case). Slopes are ordinary least squares of the see
11:Per seed, width, step: E_low = acc(no-carry, q=.1) - acc(two-carry, q=.1); E_high = acc(two-carry, q=.9) - acc(no-carry, q=.9), in points. Per-width gate "passes" at a step when BOTH seed means are >= 10 points and BOTH seed-bl
    73	
    74	# E3 (real LLMs, WILD): per-matrix results
    75	
    76	T is within-family minus between-family Spearman agreement of item accuracy (positive: models of one family agree with each other more than with the other family); null from 20,000 label permutations inside ability terciles; T averages exact 3-versus-3 statistics over 200 random six-model Qwen subsets; the implemented null fixes one six-Qwen plus six-Yi subset for all 20,000 permutations (deviates from Amendment 1, see the QA section). Items per matrix are after the protocol's cap of 2,000. Power limit: only two families have at least 6 models, so there is one family pair; this is not repaired by adding families after seeing results. The release-date split and the Rasch-tree check were not run (no release-date table; no R on this machine).

exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd experiments; nl -ba 25_*/expt_v1/analyze25.py | sed -n '45,84p;130,155p'; grep -inE 'same|bias|tuned' 25_*/RESULTS*.md | head -7; grep -nE '"'^(#|.*'"\\bWILD\\b)' 31_*/PROTOCOL.md | sed -n '10,17p'; grep -inE 'boot|draws|5\\.98' 32_*/results.md | head -6 | cut -c1-400; nl -ba 13_*/AT*/README.md | sed -n '21,24p'; nl -ba 26_*/expt_v1/results/analysis.json | grep -E 'law_B128_params|T1_tokens|T0_share_alpha1' | head -10" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 364ms:
    45	            k = (r['size'], r['target_id'], r['arm'], float(r['alpha']), float(r['lr_multiplier']), int(r['seed']))
    46	            runs[k]['pts'].append((int(r['T']), float(r['learn_bits']), float(r['excess_bits']),
    47	                                   float(r['ident_bits'])))
    48	    for d in runs.values():
    49	        d['pts'].sort()
    50	    return runs
    51	
    52	
    53	def tstar(d, eps, T_cap):
    54	    """Experiment 24's crossing rule. A diverged run that had not crossed never crosses: right-censored at the cap."""
    55	    if not d['pts']:
    56	        return math.log(T_cap), 1
    57	    y, st = A24.tstar(d['pts'], eps)
    58	    if d['diverged'] and st == 1:
    59	        return math.log(T_cap), 1
    60	    return y, st
    61	
    62	
    63	def tstar_table(runs, eps, T_cap):
    64	    out = []
    65	    for (size, tid, arm, alpha, m, seed), d in sorted(runs.items()):
    66	        y, st = tstar(d, eps, T_cap)
    67	        out.append(dict(size=size, target_id=tid, arm=arm, alpha=alpha, lr=m, seed=seed, K=d['K'], lnT=y, status=st))
    68	    return out
    69	
    70	
    71	# ---------------------------------------------------------------- the learning-rate choice
    72	
    73	def choose_lr(tab, wt):
    74	    """Per (size, n, arm, alpha) cell, the multiplier with the lowest weighted mean ln T* (a censored run counts at its
    75	    bound); ties go to the smaller multiplier. Returns {(size, K, arm, alpha): multiplier}."""
    76	    acc = defaultdict(lambda: [0.0, 0.0])
    77	    for r in tab:
    78	        w = wt(r)
    79	        if w > 0:
    80	            a = acc[(r['size'], r['K'], r['arm'], r['alpha'], r['lr'])]
    81	            a[0] += w * r['lnT']
    82	            a[1] += w
    83	    best = {}
    84	    for (size, K, arm, alpha, m), (s, w) in sorted(acc.items()):
   130	    choice = choose_lr(tab, wt)
   131	    out, fits = {}, {}
   132	
   133	    def one(key, rows, kind):
   134	        rows = [r for r in rows if wt(r) > 0]
   135	        b = fit(rows, kind, wt, st0.get(key), k)
   136	        fits[key] = b
   137	        return b
   138	
   139	    for arm in ARMS:
   140	        b = one(('tuned', arm), rows_for(tab, arm, 'tuned', choice), 'pooled')
   141	        out[f'e_alpha|{arm}|tuned'], out[f'e_K|{arm}|tuned'], out[f'E|{arm}|tuned'] = elast(b, 'pooled')
   142	    b = one(('fixed', 'hmm', ref), rows_for(tab, 'hmm', ref), 'pooled')
   143	    out[f'e_alpha|hmm|x{ref:g}'], out[f'e_K|hmm|x{ref:g}'], out[f'E|hmm|x{ref:g}'] = elast(b, 'pooled')
   144	    b = one(('hinge', 'hmm'), rows_for(tab, 'hmm', 'tuned', choice), 'hinge')
   145	    out['e_alpha_high|hmm|tuned'] = float(-b[2])
   146	    out['e_alpha_low|hmm|tuned'] = float(-b[2] - b[4])
   147	    out['G1'] = out['e_alpha|hmm|tuned'] - out[f'e_alpha|hmm|x{ref:g}']
   148	    out['G2'] = out['e_alpha|masked|tuned']
   149	    out['G3'] = out['e_alpha|masked|tuned'] - out['e_alpha|hmm|tuned']
   150	    out['G4'] = out['e_alpha|iid|tuned'] - out['e_alpha|hmm|tuned']
   151	    out['G5'] = out['e_alpha_low|hmm|tuned'] - out['e_alpha_high|hmm|tuned']
   152	    if full:  # reported, point only: every fixed multiplier, per size, and the hinge for the other arms
   153	        for arm in ARMS:
   154	            for m in cfg['grid']['lr_multipliers']:
   155	                if arm == 'hmm' and m == ref:
7:In Experiment 24, cutting the target's share of the training data 20 times needed only about 4.8 times more training (e_α = 0.52), even when the rest of the data was unrelated. If only target tokens counted it would be 20 times (e_α = 1). Here e_α with the same unrelated languages is 0.365 [0.329, 0.402]. Four explanations were tested.
12:- **That help needs their sequential structure (G4 SUPPORTED).** Word soup with the same word frequencies (`iid`) gives e_α 0.453, 0.0882 [0.0427, 0.131] above `hmm` and close to `masked` (0.438): it helps no more than ignoring the documents.
19:Laolu's calls (CKPT, commit 9e4912b0, 11-19-2026, before the analysis ran; the autopilot waited for that commit): G1 NOT_ESTABLISHED ✓, G2 SUPPORTED ✓, G3 SUPPORTED ✓, G4 SUPPORTED ✓, G5 SUPPORTED ✓: 5 of 5. Predicted e_α (tuned): `hmm` 0.5 (measured 0.365), `iid` 0.65 (measured 0.453), `masked` 0.8 (measured 0.438). Every verdict matched; every slope came in lower than predicted, and `iid` and `masked` came out nearly equal rather than `masked` the steepest. The predictions were made after a briefing that gave prior ranges for the slopes (disclosed in the CKPT entry); no result had been seen.
24:2. **The tuned learning rate often sits at the edge of the grid:** 33 of 64 (size, n, arm, α) cells chose 0.5× or 8×. PROTOCOL Section 7 kept five rates so the optimum would be inside the grid; for half the cells it is not. G1 is therefore NOT_ESTABLISHED for rates between 0.5× and 8× only. The all-target cells chose 8× in 3 of 4 cells, so a still higher rate might lower α = 1's bill and steepen the slope.
34:Tuned learning rate (each cell's best multiplier, chosen again in every bootstrap draw), pooled over sizes. Intervals: 95% two-stage bootstrap (seeds, then targets within level), 20,000 draws, 0 degenerate. Every gate also needs each seed's point condition.
38:| G1 one rate biases e_α down: e_α(hmm, tuned) − e_α(hmm, 4×) | -0.0187 | [-0.0501, 0.0151] | -0.0311, -0.033, -0.00494 | lower > 0 | **NOT_ESTABLISHED** |
48:Pooled = the gated fit (size intercepts, common slopes); S and M = the same Tobit fit within one size, tuned.
54:### E. WILD (E3) details
61:### F. Code, tests, formal checks
65:### G. Family table (65 WILD models, written from the model names alone)
137:# The plan, verbatim
157:| H1 | Check, not a finding: in a Rasch fit to a complete matrix, difficulty order is the reverse of item accuracy order | Exact for items with at least one right and one wrong answer | Unit test (pytest, and a Lean 4 lemma): sign of (b_j minus b_k) is the opposite of the sign of (score_j minus score_k) for every pair of interior items, in every group; items answered by nobody or everybody are reported as ties, never ordered | D1, D2, D3, WILD |
163:| H7 | Real LLMs: models from different developer families rank the same items differently, more than chance | Not expected in most matrices: deployed models share much training data. My prior: about 30% that G7 passes | G7: T (defined in 4.5) is above the 95th percentile of a permutation null (family labels permuted among models inside 3 ability strata, 20,000 draws) with Holm correction over the 27 matrices; G7 passes if at least 9 of 27 matrices are significant (a frozen descriptive threshold of one third, not a test); results shown also with same-checkpoint variants collapsed | WILD, 65 LLMs by 27 benchmarks |
187:| D4 | judges-dont-need-psychometrics-or-corr, experiment 71 | WILD (kensho/WILD, SHA-256 a05b8203...), 65 LLMs by 27 benchmarks; loader and IRT fitter already in scripts/ of experiment 71. The experiment 71 fitter ran on these matrices before, so family rules are frozen from model names alone before any new analysis | H7 |
195:E3, WILD (CPU, 1 to 3 CPU-hours). Reuse experiment 71's loader and fitter. Groups are developer families (at least 6 models each). The family-assignment table is frozen from the 65 model names alone: one row per model with developer family, same-checkpoint variants (base, instruct, quantized) merged into one lineage, and parameter-size ladders flagged. Statistic T for a matrix: for every pair of families, the mean of the two within-family agreements minus the between-family agreement, where each agreement is a Spearman correlation of item accuracy computed from random disjoint 3-model sets (families with more than 6 models are subsampled to 6; 200 random draws), averaged over all pairs. Ability strata for the null are terciles of overall accuracy. A Rasch-tree DIF analysis on family, size, release date and base-versus-instruct is run as a secondary check where the software allows it. Secondary split: models released before versus after the benchmark's public release date, only where both dates are public.
48:Point estimates match to 1e-9; intervals differ by bootstrap draws only (at most 0.04 points). `verify32.py` asserts each pooled point to 1e-9, each pooled interval end within 0.1 point, the frozen 10-point gate on 03, 04, 05 and on 06's pure contrast, every 03/04/06 largest-width lower bound in bits_reversal32.json above 0, and a negative width slope for 03, 04, 05 and both 06 contrasts: **VER
60:Accuracy at the largest width, final step (training-majority stratum / minority stratum): 03 100.0 / 97.7 (q 0.1) and 100.0 / 98.5 (q 0.9); 04 100.0 / 99.5 and 100.0 / 99.8; 06 99.9 / 92.9 and 99.8 / 96.7 (06 is not a ceiling case). Slopes are ordinary least squares of the seed-mean lead on log2 width over five unevenly spaced, non-linear points (4,000 seed-block draws): a description, not a mo
    21	E (point [95% target-level bootstrap]), K = n states; pooled = size fixed effects:
    22	| eps* | S | M | L | pooled | pooled, K in bits |
    23	|---|---|---|---|---|---|
    24	| 0.02 | 1.11 [1.08, 1.14] | 1.08 [1.01, 1.16] | 1.09 [0.99, 1.20] | 1.09 [1.06, 1.12] | 1.15 [1.12, 1.18] |
   340	  "law_B128_params": {
   343	    "T1_tokens": 2098802.021759381,
   344	    "T0_share_alpha1": 0.9134172454147207
   348	    "T1_tokens": 1.0,
   349	    "T0_share_alpha1": 0.9999999481876122
   353	    "T1_tokens": 3568715.376272932,
   354	    "T0_share_alpha1": 0.6088233826309077
   358	    "T1_tokens": 1380084.2987723842,
   359	    "T0_share_alpha1": 0.8405571050478432

web search: 
web search: https://media.icml.cc/Conferences/ICML2027/styles/example_paper.pdf
exec
/bin/zsh -lc "e=experiments/36_step_plus_token_dilution_theory_and_collapse_start_25Dec2026; p=paper_latex_and_notes/icml2027; cd experiments; grep -nEi 'boot|draw|4000|20000' 32_*/recompute32.py | head -12; grep -n -E 'G3|G4|G5|0.150|0.15' 26_*/RESULTS*.md | tail -6; grep -n '10\\|0.025\\|0.050' 25_*/expt_v1/config.json | head -4; grep -inE 'tuned|same' 25_*/RESULTS*.md | head -5 | cut -c1-330; grep -in 'WILD' 31_*/PROTOCOL.md | sed -n '4,6p' | cut -c1-310; grep -n 'G[1-5]\\|censor' 13_*/RESULTS*gpu* | head -5 | cut -c1-220; cd ..; wc -l "'$p/00_main.tex $p/verify_numbers.py; python3 -B -c '"'import pathlib,json,hashlib;d=pathlib.Path(\"'"'$e'"'\"); print(all(hashlib.sha256((d/k).read_bytes()).hexdigest()==v for k,v in json.loads((d/\"ARTIFACT_SHA256.json\").read_text()).items()))'" in /Users/brandomiranda/the-difficulty-confound
 succeeded in 212ms:
4:import any repo analysis code. Seed-block percentile bootstrap (complete seeds resampled, widths
5:averaged within seed), 20,000 draws, rng seed 20261213."""
19:B = 20000
26:def boot_mean(mat):  # mat: seeds x widths -> CI of mean over widths then seeds
33:def boot_slope(mat, widths):  # OLS slope of seed-mean-by-width on log2 width, seed-block bootstrap
40:    bs = np.array([slope(mat[i]) for i in idx[:4000]])  # 4,000 draws for the slope (CPU budget)
43:out = {"bootstrap": "seed-block percentile, 20000 draws (slope: 4000), rng 20261213", "studies": {}}
57:        est, lo, hi = boot_mean(mat)
60:        sl = boot_slope(mat, widths)
15:| **G3** | 1 - RMSE(step_law) / RMSE(token_law) on held-out B in {16, 64} | 0.299 | [0.0486, 0.439] | 0.198, 0.374, 0.405 | **SUPPORTED** | SUPPORTED |
16:| **G4** | e_alpha(masked, B=16) minus e_alpha(masked, B=128) | 0.233 | [0.0844, 0.29] | 0.297, 0.154, 0.242 | **SUPPORTED** | SUPPORTED |
17:| **G5** | B=128: e_alpha(hmm, validation-tuned [0.25x..32x]) minus e_alpha(hmm, fixed 4x) | 0.15 | [0.0841, 0.231] | 0.127, 0.192, 0.0959 | **SUPPORTED** | NOT_ESTABLISHED |
28:- **Out-of-sample critical-batch law (`G3`):** Held-out $B \in \{16, 64\}$ log-bill RMSE falls from `0.808` (`token_law`) to `0.566` (`step_law`), relative reduction `0.299 [0.0486, 0.439]`.
33:**TLDR-end:** [the-difficulty-confound: Exp 26 results] Verdicts across 552 verified runs on skampere1 GPUs 1–4: G1 SUPPORTED, G2 SUPPORTED, G3 SUPPORTED, G4 SUPPORTED, G5 SUPPORTED.
12:  "iid_cid_offset": 1000,
18:  "eval_seed": 20261020, "eval_docs_per_target": 1024, "distractor_eval_docs": 64,
27:  "seeds": [25101, 25202, 25303],
29:  "T_checkpoints": [1048576, 2097152, 4194304, 8388608, 16777216, 33554432, 67108864, 134217728, 268435456],
7:In Experiment 24, cutting the target's share of the training data 20 times needed only about 4.8 times more training (e_α = 0.52), even when the rest of the data was unrelated. If only target tokens counted it would be 20 times (e_α = 1). Here e_α with the same unrelated languages is 0.365 [0.329, 0.402]. Four explanations wer
12:- **That help needs their sequential structure (G4 SUPPORTED).** Word soup with the same word frequencies (`iid`) gives e_α 0.453, 0.0882 [0.0427, 0.131] above `hmm` and close to `masked` (0.438): it helps no more than ignoring the documents.
19:Laolu's calls (CKPT, commit 9e4912b0, 11-19-2026, before the analysis ran; the autopilot waited for that commit): G1 NOT_ESTABLISHED ✓, G2 SUPPORTED ✓, G3 SUPPORTED ✓, G4 SUPPORTED ✓, G5 SUPPORTED ✓: 5 of 5. Predicted e_α (tuned): `hmm` 0.5 (measured 0.365), `iid` 0.65 (measured 0.453), `masked` 0.8 (measured 0.438). Every ve
24:2. **The tuned learning rate often sits at the edge of the grid:** 33 of 64 (size, n, arm, α) cells chose 0.5× or 8×. PROTOCOL Section 7 kept five rates so the optimum would be inside the grid; for half the cells it is not. G1 is therefore NOT_ESTABLISHED for rates between 0.5× and 8× only. The all-target cells chose 8× in 3 
34:Tuned learning rate (each cell's best multiplier, chosen again in every bootstrap draw), pooled over sizes. Intervals: 95% two-stage bootstrap (seeds, then targets within level), 20,000 draws, 0 degenerate. Every gate also needs each seed's point condition.
65:### G. Family table (65 WILD models, written from the model names alone)
157:| H1 | Check, not a finding: in a Rasch fit to a complete matrix, difficulty order is the reverse of item accuracy order | Exact for items with at least one right and one wrong answer | Unit test (pytest, and a Lean 4 lemma): sign of (b_j minus b_k) is the opposite of the sign of (score_j minus score_k) f
163:| H7 | Real LLMs: models from different developer families rank the same items differently, more than chance | Not expected in most matrices: deployed models share much training data. My prior: about 30% that G7 passes | G7: T (defined in 4.5) is above the 95th percentile of a permutation null (family lab
9:- **Complexity costs data at every size (G1).** The hardest concepts (128 hidden states) need 7.6 times the data of the easiest (8 states), in every seed.
11:- **Alignment still does not dominate (G4).** Bigger models also care less about the target's share of the data, and that falls even faster than the complexity cost: for L, 20 times fewer target documents raise the da
12:- **Follow-up reanalysis (10-26-2026, [AT1346_censoring_reanalysis/](AT1346_censoring_reanalysis/README.md), exploratory, not gated):** keeping the runs that never reached ε* in a censored (Tobit) regression of the cr
13:- **Alignment acts early in a document, complexity late (G5)**, more strongly than in 13-small (0.93 vs 0.44).
14:- **The K law forecasts held-out rows 14% better in every seed (G2)**, but not on the held-out complexity level itself (0.581 vs 0.576), so G2 is NOT_ESTABLISHED. Complexity acts on both the coefficient and the expone
     282 paper_latex_and_notes/icml2027/00_main.tex
     122 paper_latex_and_notes/icml2027/verify_numbers.py
     404 total
True

codex
**Verdict: FAIL — submission readiness.** Experiment 36’s formal proofs pass, and its numerical results reproduce. The manuscript still has material scientific and reporting issues.

## Verification results

| Check | Outcome |
|---|---|
| Lean 4.18.0 compilation | **PASS** — 9/9 theorems, zero `sorry`, standard axioms only, byte-identical axiom receipt |
| Exact rational tests | **PASS** — 4/4 |
| Experiment 36 artifact hashes | **PASS** — 17/17 |
| Held-out batch leakage | **PASS** — changing held-out outcomes in memory leaves all fitted parameters unchanged |
| Independent metric and interval recomputation | **PASS** — all published values agree within \(10^{-9}\) |
| Manuscript verifier | **PASS** — 47/47 checks, with coverage limitations below |
| PDF anonymity and length | **PASS** — anonymous metadata, references begin on page 7 |
| Citation resolution | **PASS** — 31/31 keys resolve |

## Critical

- **`00_main.tex:230–245` — Missing mandatory AI Disclosure Statement.** The [ICML 2027 author instructions](https://icml.cc/Conferences/2027/AuthorInstructions) require an unnumbered disclosure section before references.

## Major

1. **`00_main.tex:37,68,86–104,212` — Formal claims exceed the proof.** Lean verifies algebraic consequences of the assumed positive-rational cost law. It does not derive that law from stochastic gradient descent, prove the logarithmic derivatives, or establish the empirical mechanism. The gradient-variance argument also needs assumptions about random target counts and normalization.

2. **`analyze36.py:62–63,117–122,172–173`; `results.md:20–24`; `00_main.tex:37,196,207,214` — Boundary disclosure is incomplete.** `M|8` and its full-grid error are disclosed, but the corresponding \(R^2\) is omitted. My independent recomputation gives:

   | Held-out uncensored observations | n | Log-RMSE | Log-\(R^2\) |
   |---|---:|---:|---:|
   | Interior | 168 | 0.402 | 0.819 |
   | All four cells | 228 | 0.664 | **0.494** |
   | `M\|8` alone | 60 | 1.106 | **−1.822** |

   Figure 2A additionally clips **24/168 interior observations** through its axis limits. The implementation uses an undocumented \(T_1>10\) cutoff despite the fitted floor being 1.

3. **`00_main.tex:47,187–195,253,267–273` — Equal-prominence claim fails.** Experiment 24’s G3 and G5 `NOT_ESTABLISHED` outcomes disappear, including a **29.4% worsening** in held-out prediction error. Experiment 31’s secondary D3 failure is absent. Studies 06–07 and 08–09 have incorrect aggregate gate counts. Experiment 29’s G3/G4 are collapsed into “Miss” in Table 2.

4. **`00_main.tex:107,174,202,212,239,272` — Uncertainty and interpretation.** Experiment 36’s three-seed bootstrap conditions on fixed fitted parameters. Experiment 29 uses six stratified seed-target blocks. Experiment 13 compares different estimators and complexity definitions, so attributing their discrepancy solely to censoring is unjustified. Experiment 36 covers 3.3M and 25.4M models, excluding 85M.

5. **`00_main.tex:212` — Learning-rate conclusion overstated.** Experiment 25’s G1 failure cannot rule out learning-rate bias. Experiment 26 G5 actually finds a validation-tuned increase of **+0.150 [0.084, 0.231]**.

## Minor

- `references.bib:69,179` — Correct the [Maia Polo surname](https://proceedings.mlr.press/v235/maia-polo24a.html) and [Ye et al. author ordering](https://arxiv.org/abs/2403.16952).
- `verify_numbers.py:23–27,67,98–113` — Global substring matching, a hardcoded fallback, and partial PDF searches cannot certify contextual accuracy.
- `verify36.py:20–23,51–63` — Does not independently verify confidence intervals or enforce an axiom whitelist.

## Honest readiness

| Dimension | Assessment |
|---|---|
| Formal correctness | Strong |
| Controlled empirical evidence | Strong |
| Scientific claim calibration | Needs major revision |
| ICML 2027 submission | **Not ready** |
| Award-paper competitiveness | **Not established** |

The most compelling contribution remains the controlled difficulty reversals and width-dependent training windows. Award-level confidence would require substantially stronger predictive generalization, particularly across the failed boundary regime and completed pretrained-model experiments.

Read-only audit completed. No files edited. QA scope was 1 model, 1 stage.

**TLDR-end:** [the-difficulty-confound: Wave-2 QA] Lean and leakage checks pass. Manuscript fails readiness due to missing disclosure, overstated theory, incomplete counterevidence, and materially weaker full-grid collapse.
tokens used
136,500
**Verdict: FAIL — submission readiness.** Experiment 36’s formal proofs pass, and its numerical results reproduce. The manuscript still has material scientific and reporting issues.

## Verification results

| Check | Outcome |
|---|---|
| Lean 4.18.0 compilation | **PASS** — 9/9 theorems, zero `sorry`, standard axioms only, byte-identical axiom receipt |
| Exact rational tests | **PASS** — 4/4 |
| Experiment 36 artifact hashes | **PASS** — 17/17 |
| Held-out batch leakage | **PASS** — changing held-out outcomes in memory leaves all fitted parameters unchanged |
| Independent metric and interval recomputation | **PASS** — all published values agree within \(10^{-9}\) |
| Manuscript verifier | **PASS** — 47/47 checks, with coverage limitations below |
| PDF anonymity and length | **PASS** — anonymous metadata, references begin on page 7 |
| Citation resolution | **PASS** — 31/31 keys resolve |

## Critical

- **`00_main.tex:230–245` — Missing mandatory AI Disclosure Statement.** The [ICML 2027 author instructions](https://icml.cc/Conferences/2027/AuthorInstructions) require an unnumbered disclosure section before references.

## Major

1. **`00_main.tex:37,68,86–104,212` — Formal claims exceed the proof.** Lean verifies algebraic consequences of the assumed positive-rational cost law. It does not derive that law from stochastic gradient descent, prove the logarithmic derivatives, or establish the empirical mechanism. The gradient-variance argument also needs assumptions about random target counts and normalization.

2. **`analyze36.py:62–63,117–122,172–173`; `results.md:20–24`; `00_main.tex:37,196,207,214` — Boundary disclosure is incomplete.** `M|8` and its full-grid error are disclosed, but the corresponding \(R^2\) is omitted. My independent recomputation gives:

   | Held-out uncensored observations | n | Log-RMSE | Log-\(R^2\) |
   |---|---:|---:|---:|
   | Interior | 168 | 0.402 | 0.819 |
   | All four cells | 228 | 0.664 | **0.494** |
   | `M\|8` alone | 60 | 1.106 | **−1.822** |

   Figure 2A additionally clips **24/168 interior observations** through its axis limits. The implementation uses an undocumented \(T_1>10\) cutoff despite the fitted floor being 1.

3. **`00_main.tex:47,187–195,253,267–273` — Equal-prominence claim fails.** Experiment 24’s G3 and G5 `NOT_ESTABLISHED` outcomes disappear, including a **29.4% worsening** in held-out prediction error. Experiment 31’s secondary D3 failure is absent. Studies 06–07 and 08–09 have incorrect aggregate gate counts. Experiment 29’s G3/G4 are collapsed into “Miss” in Table 2.

4. **`00_main.tex:107,174,202,212,239,272` — Uncertainty and interpretation.** Experiment 36’s three-seed bootstrap conditions on fixed fitted parameters. Experiment 29 uses six stratified seed-target blocks. Experiment 13 compares different estimators and complexity definitions, so attributing their discrepancy solely to censoring is unjustified. Experiment 36 covers 3.3M and 25.4M models, excluding 85M.

5. **`00_main.tex:212` — Learning-rate conclusion overstated.** Experiment 25’s G1 failure cannot rule out learning-rate bias. Experiment 26 G5 actually finds a validation-tuned increase of **+0.150 [0.084, 0.231]**.

## Minor

- `references.bib:69,179` — Correct the [Maia Polo surname](https://proceedings.mlr.press/v235/maia-polo24a.html) and [Ye et al. author ordering](https://arxiv.org/abs/2403.16952).
- `verify_numbers.py:23–27,67,98–113` — Global substring matching, a hardcoded fallback, and partial PDF searches cannot certify contextual accuracy.
- `verify36.py:20–23,51–63` — Does not independently verify confidence intervals or enforce an axiom whitelist.

## Honest readiness

| Dimension | Assessment |
|---|---|
| Formal correctness | Strong |
| Controlled empirical evidence | Strong |
| Scientific claim calibration | Needs major revision |
| ICML 2027 submission | **Not ready** |
| Award-paper competitiveness | **Not established** |

The most compelling contribution remains the controlled difficulty reversals and width-dependent training windows. Award-level confidence would require substantially stronger predictive generalization, particularly across the failed boundary regime and completed pretrained-model experiments.

Read-only audit completed. No files edited. QA scope was 1 model, 1 stage.

**TLDR-end:** [the-difficulty-confound: Wave-2 QA] Lean and leakage checks pass. Manuscript fails readiness due to missing disclosure, overstated theory, incomplete counterevidence, and materially weaker full-grid collapse.
