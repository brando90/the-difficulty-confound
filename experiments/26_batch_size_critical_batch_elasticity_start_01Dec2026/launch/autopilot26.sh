#!/usr/bin/env bash
# Experiment 26 autopilot on skampere1 GPUs 1, 2, 3, 4 ONLY (24.0 GPU-hour hard cap).
# Leaves GPUs 0, 5, 6, 7 completely untouched at all times.
# Stages (each resumable via $STATE markers):
#   0 CPU unit tests + run26.py --check-only (train/validation/test SHA-256 disjointness)
#   1 GPU smoke: 2 jobs to 2^20 tokens, verified in float64
#   2 Disclosed calibration pilot: 48 jobs (seed 26919, hmm_n032_p1, B in {16,64,128}, LR in [0.25x..32x], T=2^24),
#     verified + frozen pilot selection -> runs/pilot/pilot_selection.json
#   3 Gated shards (deduplicated Subgrid A + Subgrid B, M first), each verified on its GPU right after training
#   4 Merge, analyze26.py (20,000 draws), verify26.py (CPU), report26.py -> RESULTS_batch_elasticity.md + ARTIFACT_SHA256.json
set -uo pipefail
unset OPENAI_API_KEY ANTHROPIC_API_KEY GEMINI_API_KEY XAI_API_KEY CUDA_VISIBLE_DEVICES

REPO=/lfs/skampere1/0/brando9/at3790/dc
EXP=$REPO/experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026
CODE=$EXP/expt_v1
OUT=$EXP/runs
STATE=$EXP/state
LOGDIR=$EXP/logs
LOG=$LOGDIR/autopilot26.log
PY=/usr/bin/python3

JOBS_PER_GPU_DEFAULT=4
MAX_JOBS_DEFAULT=16
MIN_FREE_MB_DEFAULT=16000
MAX_UTIL_DEFAULT=100
BUDGET_CAP_SECONDS_DEFAULT=86400  # 24.0 GPU-hours = 86,400 GPU-seconds

export OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 \
  MPLCONFIGDIR=$EXP/cache/mpl XDG_CACHE_HOME=$EXP/cache
mkdir -p "$STATE" "$LOGDIR" "$OUT/shards" "$OUT/claims" "$OUT/smoke" "$OUT/pilot/claims" "$EXP/cache/mpl"

say() { echo "$(date '+%m-%d-%Y %H:%M:%S') $*" | tee -a "$LOG"; }
halt() { say "HALT: $*"; echo "$(date '+%m-%d-%Y %H:%M:%S') $*" >"$STATE/HALT"; exit 1; }

[[ $(hostname -s) == skampere1 ]] || halt "run on skampere1 only"
[[ ! -f $STATE/HALT ]] || { say "HALT present: $(cat "$STATE/HALT")"; exit 1; }
[[ -s $STATE/PROTOCOL_SHA256 ]] || halt "missing state/PROTOCOL_SHA256"
[[ -s $STATE/PREDICTIONS_SHA256 ]] || halt "missing state/PREDICTIONS_SHA256"
[[ $(sha256sum "$EXP/PROTOCOL.md" | awk '{print $1}') == $(cat "$STATE/PROTOCOL_SHA256") ]] || halt "PROTOCOL.md modified after freeze"
[[ $(sha256sum "$EXP/PREDICTIONS.md" | awk '{print $1}') == $(cat "$STATE/PREDICTIONS_SHA256") ]] || halt "PREDICTIONS.md modified after freeze"

echo "$$" >"$STATE/AUTOPILOT_PID"
START_EPOCH=$(date +%s)
[[ -f $STATE/START_EPOCH ]] || echo "$START_EPOCH" >"$STATE/START_EPOCH"
START_EPOCH=$(cat "$STATE/START_EPOCH")

declare -A PID_GPU=()
reap() {
  local p
  for p in "${!PID_GPU[@]}"; do
    kill -0 "$p" 2>/dev/null || unset "PID_GPU[$p]"
  done
}
knob() {
  local v
  v=$(tr -d ' \n' 2>/dev/null <"$STATE/$1")
  [[ $v =~ ^[0-9]+$ ]] && echo "$v" || echo "$2"
}
spent_job_seconds() {
  if [[ -f $LOGDIR/status.tsv ]]; then
    awk -F'\t' '{s += $7} END {print int(s + 0)}' "$LOGDIR/status.tsv"
  else
    echo 0
  fi
}
spent_card_seconds() {
  # Conservative physical GPU-card-seconds upper bound across the 4 allowed GPUs (1..4) since START_EPOCH
  echo $(( ($(date +%s) - START_EPOCH) * 4 ))
}
gpu_free() {
  # Hard-restricted to GPUs 1, 2, 3, 4 ONLY; GPUs 0, 5, 6, 7 are unconditionally excluded.
  local s1 s2 skip per ours x minf maxu
  s1=$(nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader,nounits); sleep 1
  s2=$(nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader,nounits)
  skip=" 0 5 6 7 $(tr '\n' ' ' 2>/dev/null <"$STATE/SKIP_GPUS") "
  per=$(knob JOBS_PER_GPU "$JOBS_PER_GPU_DEFAULT")
  minf=$(knob MIN_FREE_MB "$MIN_FREE_MB_DEFAULT")
  maxu=$(knob MAX_UTIL "$MAX_UTIL_DEFAULT")
  printf '%s\n%s\n' "$s1" "$s2" | awk -F', ' '{
    g=$1;
    if (!(g in mf) || $2 < mf[g]) mf[g]=$2;
    if (!(g in mu) || $3 > mu[g]) mu[g]=$3
  } END { for (g in mf) print mu[g], mf[g], g }' | sort -n | while read -r u f g; do
    [[ " 1 2 3 4 " == *" $g "* ]] || continue
    [[ $skip == *" $g "* ]] && continue
    ours=0
    for x in ${PID_GPU[@]+"${PID_GPU[@]}"}; do [[ $x == "$g" ]] && ours=$((ours + 1)); done
    if ((f >= minf && ours < per && (ours > 0 || u <= maxu))); then echo "$g"; break; fi
  done
}
launch_on_gpu() {
  local g=$1 lg=$2
  shift 2
  [[ " 1 2 3 4 " == *" $g "* ]] || halt "attempted launch on non-allowed GPU $g"
  (unset OPENAI_API_KEY ANTHROPIC_API_KEY GEMINI_API_KEY XAI_API_KEY; export CUDA_VISIBLE_DEVICES=$g; "$@" >>"$lg" 2>&1) &
  PID_GPU[$!]=$g
}
wait_slot() {
  local g cap spent
  while true; do
    reap
    [[ -f $STATE/STOP ]] && { echo STOP; return; }
    cap=$(knob BUDGET_CAP_SECONDS "$BUDGET_CAP_SECONDS_DEFAULT")
    spent=$(spent_card_seconds)
    if ((spent >= cap)); then
      echo CAP
      return
    fi
    if ((${#PID_GPU[@]} < $(knob MAX_JOBS "$MAX_JOBS_DEFAULT"))); then
      g=$(gpu_free)
      [[ -n $g ]] && { echo "$g"; return; }
    fi
    sleep 3
  done
}
wait_all() { while true; do reap; ((${#PID_GPU[@]} == 0)) && return; sleep 3; done; }

job_script() {
  local kind=$1 id=$2 pad
  pad=$(printf '%05d' "$id")
  cat <<EOF
cd "$REPO"; s=\$(date +%s)
unset OPENAI_API_KEY ANTHROPIC_API_KEY GEMINI_API_KEY XAI_API_KEY
case $kind in
  smoke) "$PY" -u "$CODE/run26.py" --smoke $id --output "$OUT" >>"$LOGDIR/smoke_$pad.log" 2>&1 ;;
  pilot) "$PY" -u "$CODE/run26.py" --pilot-job $id --output "$OUT" >>"$LOGDIR/pilot_$pad.log" 2>&1 ;;
  shard) "$PY" -u "$CODE/run26.py" --shard $id --output "$OUT" >>"$LOGDIR/shard_$pad.log" 2>&1 ;;
esac
rc=\$?; vrc=-
if [[ \$rc == 0 ]]; then
  case $kind in
    smoke) "$PY" -u "$CODE/verify26.py" --smoke $id --output "$OUT" >>"$LOGDIR/smoke_verify_$pad.log" 2>&1; vrc=\$? ;;
    pilot) "$PY" -u "$CODE/verify26.py" --pilot-job $id --output "$OUT" >>"$LOGDIR/pilot_verify_$pad.log" 2>&1; vrc=\$? ;;
    shard) "$PY" -u "$CODE/verify26.py" --shard $id --output "$OUT" >>"$LOGDIR/shard_verify_$pad.log" 2>&1; vrc=\$? ;;
  esac
fi
printf '%s\t%s\t%s\tgpu%s\t%s\t%s\t%s\n' "\$(date '+%m-%d-%Y %H:%M:%S')" $kind $pad "\$CUDA_VISIBLE_DEVICES" \$rc \$vrc \$((\$(date +%s) - s)) >>"$LOGDIR/status.tsv"
EOF
}

# ---- Stage 0: unit tests & check-only ------------------------------------------------------------------------
if [[ ! -f $STATE/PREP_DONE ]]; then
  say "Stage 0: pytest + run26.py --check-only (CPU)"
  (cd "$CODE" && CUDA_VISIBLE_DEVICES= "$PY" -m pytest -q test_exp26.py >"$LOGDIR/pytest26.log" 2>&1) || halt "pytest26 failed"
  CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 "$PY" -u "$CODE/run26.py" --check-only --workers 8 >"$LOGDIR/check26.log" 2>&1 || halt "check-only failed"
  touch "$STATE/PREP_DONE"
  say "Stage 0 PASS: $(tail -n 1 "$LOGDIR/pytest26.log")"
fi

# ---- Stage 1: GPU smoke (2 jobs to 2^20) ---------------------------------------------------------------------
if [[ ! -f $STATE/SMOKE_DONE ]]; then
  say "Stage 1: GPU smoke (2 jobs)"
  for id in 0 1; do
    pad=$(printf '%05d' "$id")
    [[ -f $OUT/smoke/shards/$pad/VERIFIED ]] && continue
    g=$(wait_slot)
    [[ $g == STOP || $g == CAP ]] && halt "smoke stopped ($g)"
    say "smoke $id on gpu$g"
    launch_on_gpu "$g" "$LOGDIR/worker.log" bash -c "$(job_script smoke "$id")"
  done
  wait_all
  for id in 0 1; do
    [[ -f $OUT/smoke/shards/$(printf '%05d' "$id")/VERIFIED ]] || halt "smoke $id failed"
  done
  touch "$STATE/SMOKE_DONE"
  say "Stage 1 PASS: 2/2 smoke runs trained and VERIFIED"
fi

# ---- Stage 2: Disclosed calibration pilot (48 jobs to 2^24, seed 26919, hmm_n032_p1) -------------------------
if [[ ! -f $STATE/PILOT_DONE ]]; then
  NPILOT=$(CUDA_VISIBLE_DEVICES= "$PY" -c "import sys; sys.path.insert(0, '$CODE'); import concepts26 as C, run26 as R; print(R.n_pilot_jobs(C.load_config()))")
  say "Stage 2: disclosed calibration pilot ($NPILOT jobs on seed 26919)"
  for id in $(seq 0 $((NPILOT - 1))); do
    pad=$(printf '%05d' "$id")
    [[ -f $OUT/pilot/shards/$pad/VERIFIED ]] && continue
    mkdir "$OUT/pilot/claims/$pad" 2>/dev/null || continue
    g=$(wait_slot)
    if [[ $g == STOP || $g == CAP ]]; then rmdir "$OUT/pilot/claims/$pad"; halt "pilot stopped ($g)"; fi
    echo "skampere1 gpu$g $(date '+%m-%d-%Y %H:%M:%S')" >"$OUT/pilot/claims/$pad/owner"
    launch_on_gpu "$g" "$LOGDIR/worker.log" bash -c "$(job_script pilot "$id")"
    say "pilot $id on gpu$g"
  done
  wait_all
  nv=$(ls "$OUT"/pilot/shards/*/VERIFIED 2>/dev/null | wc -l)
  ((nv == NPILOT)) || halt "pilot finished with $nv/$NPILOT VERIFIED"
  CUDA_VISIBLE_DEVICES= "$PY" -u "$CODE/run26.py" --pilot-select --output "$OUT" >>"$LOG" 2>&1 || halt "pilot-select failed"
  touch "$STATE/PILOT_DONE"
  say "Stage 2 PASS: $nv/$NPILOT pilot runs VERIFIED; $(grep 'pilot_selection:' "$LOG" | tail -n 1)"
fi

# ---- Stage 3: Gated shards (M first) -------------------------------------------------------------------------
NSHARD=$(CUDA_VISIBLE_DEVICES= "$PY" -c "import json; print(json.load(open('$OUT/pilot/pilot_selection.json'))['n_gated_shards'])")
if [[ ! -f $STATE/SHARDS_DONE ]]; then
  say "Stage 3: launching $NSHARD gated shards across GPUs 1, 2, 3, 4"
  for id in $(seq 0 $((NSHARD - 1))); do
    pad=$(printf '%05d' "$id")
    [[ -f $OUT/shards/$pad/VERIFIED ]] && continue
    [[ -f $OUT/shards/$pad/DONE ]] && continue
    mkdir "$OUT/claims/$pad" 2>/dev/null || continue
    g=$(wait_slot)
    if [[ $g == STOP || $g == CAP ]]; then
      rmdir "$OUT/claims/$pad"
      say "stopping new launches ($g); waiting for active workers"
      break
    fi
    echo "skampere1 gpu$g $(date '+%m-%d-%Y %H:%M:%S')" >"$OUT/claims/$pad/owner"
    launch_on_gpu "$g" "$LOGDIR/worker.log" bash -c "$(job_script shard "$id")"
    nv=$(ls "$OUT"/shards/*/VERIFIED 2>/dev/null | wc -l)
    say "shard $id/$NSHARD on gpu$g ($nv VERIFIED so far; card_s=$(spent_card_seconds)s job_s=$(spent_job_seconds)s)"
  done
  wait_all
  nv=$(ls "$OUT"/shards/*/VERIFIED 2>/dev/null | wc -l)
  say "Stage 3 finished: $nv of $NSHARD gated shards VERIFIED (card_s=$(spent_card_seconds)s job_s=$(spent_job_seconds)s)"
  ((nv == NSHARD)) || halt "$nv of $NSHARD gated shards VERIFIED"
  touch "$STATE/SHARDS_DONE"
fi

# ---- Stage 4: Merge, analyze, verify, report (CPU) -----------------------------------------------------------
RES=$CODE/results
if [[ ! -f $RES/manifest.json ]]; then
  CUDA_VISIBLE_DEVICES= "$PY" -u "$CODE/run26.py" --merge "$OUT" --dest "$RES" >>"$LOG" 2>&1 || halt "merge failed"
fi
cd "$CODE" || halt "no code dir"
CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 "$PY" -u analyze26.py --results "$RES" --workers 8 >"$LOGDIR/analyze26.log" 2>&1 || halt "analyze26 failed"
CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 "$PY" -u verify26.py --results "$RES" --workers 8 >"$LOGDIR/verify26_merged.log" 2>&1 || halt "verify26 merged failed"
CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 "$PY" -u report26.py --results "$RES" >"$LOGDIR/report26.log" 2>&1 || halt "report26 failed"
touch "$STATE/ALL_DONE"
say "ALL_DONE: $(tr -d '\n' <"$RES/gates.json" | grep -o '"verdicts": {[^}]*}')"
