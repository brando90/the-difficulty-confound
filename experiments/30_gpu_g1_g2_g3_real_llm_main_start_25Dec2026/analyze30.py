#!/usr/bin/env python3
"""Experiment 30 interim analysis (21/49 completed Sherlock H100 runs; 28/49 queued).

Reads raw/metrics_21of49.tar.xz and raw/data_manifest.json directly in memory, verifies
all 21 DONE SHA-256 receipts and 1,247 unique metric rows (rejecting duplicate keys),
computes exact 3-seed (E, H, M, Hrep, g3 L1 3-share, g3 C1 M_K) and seed-0 (N, L1_a0.3)
monitoring summaries using the frozen bootstrap seed (BOOT_SEED = 20261018 from
experiments/gpu/common/results.py) while keeping all 9 frozen plan-level main-tier gates
strictly NOT_ESTABLISHED_PENDING_28_OF_49, writes summary30.json, and renders
exp30_interim_21of49.pdf/.png with embedded Type-1 fonts (text.usetex=True).
"""
from __future__ import annotations

import hashlib
import json
import math
import pathlib
import sys
import tarfile

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["text.usetex"] = True
matplotlib.rcParams["font.family"] = "serif"
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RAW_TAR = HERE / "raw" / "metrics_21of49.tar.xz"
MANIFEST_JSON = HERE / "raw" / "data_manifest.json"
EXPECTED_MANIFEST_SHA256 = "168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997"
ORIGINAL_PLANS_COMMIT = "7c1f2195"
PILOT_LR_DISCLOSURE_COMMIT = "688944ea"
EXECUTION_CHECKOUT_COMMIT = "a119c5d9d1bb18ec7b1f36d9928a9464486e80fd"

sys.path.insert(0, str(ROOT / "experiments" / "gpu" / "common"))
import runs as gpu_runs  # noqa: E402

CKPT_STEPS = [5, 10, 20, 40, 80, 160, 320, 610]
GEN_STEPS = [40, 160, 610]
TOKENS_PER_STEP = 32 * 2048  # 65,536
FINAL_STEP = 610
FINAL_TOKENS = FINAL_STEP * TOKENS_PER_STEP  # 39,976,960
BOOT_DRAWS = 10_000
BOOT_SEED = 20261018  # Matches frozen experiments/gpu/common/results.py
T_CRIT_DF2 = 4.302652729911275


def byte_weighted_bpb(row: dict) -> float:
    pi = np.asarray(row["per_item"], dtype=np.float64)
    by = np.asarray(row["bytes"], dtype=np.float64)
    return float((pi * by).sum() / by.sum())


def _frozen_boot_indices(n_items: int, draws: int = BOOT_DRAWS, seed: int = BOOT_SEED) -> np.ndarray:
    """Bit-exact index draw order matching experiments/gpu/common/results.py boot_ci()."""
    rng = np.random.default_rng(seed)
    return np.vstack([rng.integers(0, n_items, n_items) for _ in range(draws)])


def item_boot_ci_diff(a_mat: np.ndarray, b_mat: np.ndarray, draws: int = BOOT_DRAWS, seed: int = BOOT_SEED) -> list[float]:
    """Paired item bootstrap of seed-mean accuracy difference 100*(mean(a) - mean(b))."""
    da = a_mat.mean(axis=0)
    db = b_mat.mean(axis=0)
    diff = da - db
    idx = _frozen_boot_indices(len(diff), draws=draws, seed=seed)
    samples = 100.0 * diff[idx].mean(axis=1)
    return [float(np.percentile(samples, 2.5)), float(np.percentile(samples, 97.5))]


def item_boot_ci_bpb_diff(a_bits: np.ndarray, b_bits: np.ndarray, nbytes: np.ndarray,
                          draws: int = BOOT_DRAWS, seed: int = BOOT_SEED) -> list[float]:
    """Byte-weighted paired document bootstrap of seed-mean bpb difference (a - b)."""
    da = a_bits.mean(axis=0) - b_bits.mean(axis=0)
    idx = _frozen_boot_indices(len(nbytes), draws=draws, seed=seed)
    num = da[idx].sum(axis=1)
    den = nbytes[idx].sum(axis=1)
    samples = num / den
    return [float(np.percentile(samples, 2.5)), float(np.percentile(samples, 97.5))]


def seed_t_ci(vals: list[float]) -> list[float] | None:
    if len(vals) < 2:
        return None
    arr = np.asarray(vals, dtype=np.float64)
    m = float(arr.mean())
    sd = float(arr.std(ddof=1))
    se = sd / math.sqrt(len(arr))
    tcrit = T_CRIT_DF2 if len(arr) == 3 else 12.706204736432095
    return [m - tcrit * se, m + tcrit * se]


def t_star_loglinear(tokens: list[int], d_curve: list[float], thr: float) -> tuple[float, str]:
    if d_curve[0] >= thr:
        return float(tokens[0]), "left"
    for i in range(1, len(tokens)):
        if d_curve[i] >= thr:
            x0, x1 = math.log(tokens[i - 1]), math.log(tokens[i])
            frac = (thr - d_curve[i - 1]) / (d_curve[i] - d_curve[i - 1])
            return float(math.exp(x0 + frac * (x1 - x0))), "ok"
    return float(tokens[-1]), "right"


def verdict_dir(est: float, lo: float, hi: float, per_seed: list[float],
                thr_support: float, thr_falsify: float) -> str:
    if est >= thr_support and lo > 0.0 and all(s > 0.0 for s in per_seed):
        return "SUPPORTED"
    if hi < thr_falsify:
        return "FALSIFIED"
    return "UNRESOLVED"


def main() -> None:
    man_bytes = MANIFEST_JSON.read_bytes()
    man_sha = hashlib.sha256(man_bytes).hexdigest()
    assert man_sha == EXPECTED_MANIFEST_SHA256, f"Manifest SHA mismatch: {man_sha}"
    manifest = json.loads(man_bytes)
    tar_sha = hashlib.sha256(RAW_TAR.read_bytes()).hexdigest()

    # Load all 21 runs from tar.xz and enforce zero duplicate (step, set, kind) keys
    loaded = {}
    total_metric_rows = 0
    max_bpb_agg_discrepancy = 0.0
    with tarfile.open(RAW_TAR, "r:xz") as tf:
        for member in tf.getmembers():
            if member.name.endswith("/metrics.jsonl"):
                rid = member.name.split("/")[1]
                m_bytes = tf.extractfile(member).read()
                done_txt = tf.extractfile(f"runs/{rid}/DONE").read().decode().strip()
                want_sha = done_txt.split()[0]
                got_sha = hashlib.sha256(m_bytes).hexdigest()
                assert want_sha == got_sha, f"DONE hash mismatch on {rid}"
                spec = json.loads(tf.extractfile(f"runs/{rid}/spec.json").read())
                summ = json.loads(tf.extractfile(f"runs/{rid}/summary.json").read())
                rows = {}
                for line in m_bytes.decode().splitlines():
                    if line.strip():
                        r = json.loads(line)
                        key = (r["step"], r["set"], r["kind"])
                        assert key not in rows, f"Duplicate metric key {key} in {rid}"
                        if r["kind"] == "bpb" and "bpb" in r:
                            max_bpb_agg_discrepancy = max(
                                max_bpb_agg_discrepancy, abs(byte_weighted_bpb(r) - float(r["bpb"]))
                            )
                        rows[key] = r
                        total_metric_rows += 1
                loaded[rid] = {"spec": spec, "summary": summ, "done_sha256": got_sha, "rows": rows}

    all_specs = gpu_runs.expand("main", ["g1", "g2", "g3"], False, allow_unset_lr=True)
    assert len(all_specs) == 49
    assert len(loaded) == 21, f"Expected 21 DONE runs, got {len(loaded)}"
    assert total_metric_rows == 1247, f"Expected 1,247 unique metric rows, got {total_metric_rows}"

    plan_counts = {}
    for p in ("g1", "g2", "g3"):
        ps = gpu_runs.expand("main", [p], False, allow_unset_lr=True)
        done_ids = [s["run_id"] for s in ps if s["run_id"] in loaded]
        miss_ids = [s["run_id"] for s in ps if s["run_id"] not in loaded]
        plan_counts[p] = {
            "n_total": len(ps),
            "n_done": len(done_ids),
            "n_pending": len(miss_ids),
            "done_run_ids": done_ids,
            "pending_run_ids": miss_ids,
        }

    base_rows = loaded["qwen2.5-0.5b__base"]["rows"]
    levels = np.asarray([x if x is not None else 0 for x in base_rows[(0, "math500", "acc")]["levels"]], dtype=int)
    hard_mask = levels >= 4
    n_math45 = int(hard_mask.sum())

    base_gsm_vec = np.asarray(base_rows[(0, "gsm8k", "acc")]["correct"], dtype=np.float64)
    base_m45_vec = np.asarray(base_rows[(0, "math500", "acc")]["correct"], dtype=np.float64)[hard_mask]
    base_mall_vec = np.asarray(base_rows[(0, "math500", "acc")]["correct"], dtype=np.float64)
    base_hs_pct = 100.0 * float(base_rows[(0, "hellaswag", "mc")]["acc_norm"])
    n_hellaswag = int(base_rows[(0, "hellaswag", "mc")].get("n", 2000))
    base_bpb = {s: byte_weighted_bpb(base_rows[(0, s, "bpb")])
                for s in ("L1_heldout", "L2_heldout", "L3_heldout", "poetry_heldout", "web_heldout", "gsm8k", "math500")}
    poetry_bytes = np.asarray(base_rows[(0, "poetry_heldout", "bpb")]["bytes"], dtype=np.float64)
    base_poetry_bits = np.asarray(base_rows[(0, "poetry_heldout", "bpb")]["per_item"], dtype=np.float64) * poetry_bytes

    def arm_rids(tag: str, seeds: list[int]) -> list[str]:
        return [f"qwen2.5-0.5b__{tag}__T610x32x2048__lr5e-06__s{s}" for s in seeds]

    def compute_poetry_diff_3s(rids: list[str]) -> dict:
        p_bits = np.asarray([
            np.asarray(loaded[r]["rows"][(FINAL_STEP, "poetry_heldout", "bpb")]["per_item"], dtype=np.float64) * poetry_bytes
            for r in rids
        ])
        p_vals = [byte_weighted_bpb(loaded[r]["rows"][(FINAL_STEP, "poetry_heldout", "bpb")]) for r in rids]
        diffs = [v - base_bpb["poetry_heldout"] for v in p_vals]
        return {
            "mean": float(np.mean(diffs)),
            "per_seed": diffs,
            "item_boot_ci95": item_boot_ci_bpb_diff(p_bits, base_poetry_bits[None, :], poetry_bytes, seed=BOOT_SEED),
            "seed_t95": seed_t_ci(diffs),
        }

    # Completed 3-seed generation arms (all 4 math arms): E, H, M, Hrep
    three_seed_arms = {}
    arm_defs_3s = {
        "E": "L1_gradeschool1",
        "H": "L3_olympiad1",
        "M": "L1_gradeschool0.5+L3_olympiad0.5",
        "Hrep": "L3_olympiad1[cap-L3_olympiad-2.5M]",
    }
    gsm_mats = {}
    m45_mats = {}

    for name, tag in arm_defs_3s.items():
        rids = arm_rids(tag, [0, 1, 2])
        g_mat = np.asarray([loaded[r]["rows"][(FINAL_STEP, "gsm8k", "acc")]["correct"] for r in rids], dtype=np.float64)
        m45_mat = np.asarray([np.asarray(loaded[r]["rows"][(FINAL_STEP, "math500", "acc")]["correct"], dtype=np.float64)[hard_mask] for r in rids])
        mall_mat = np.asarray([loaded[r]["rows"][(FINAL_STEP, "math500", "acc")]["correct"] for r in rids], dtype=np.float64)
        hs_vals = [100.0 * float(loaded[r]["rows"][(FINAL_STEP, "hellaswag", "mc")]["acc_norm"]) for r in rids]

        gsm_mats[name] = g_mat
        m45_mats[name] = m45_mat

        gsm_per_seed = [100.0 * float(g_mat[i].mean()) for i in range(3)]
        m45_per_seed = [100.0 * float(m45_mat[i].mean()) for i in range(3)]
        mall_per_seed = [100.0 * float(mall_mat[i].mean()) for i in range(3)]
        traj_gsm = {str(st): 100.0 * float(np.mean([np.mean(loaded[r]["rows"][(st, "gsm8k", "acc")]["correct"]) for r in rids]))
                    for st in GEN_STEPS}

        bpbs = {}
        for sname in ("L1_heldout", "L2_heldout", "L3_heldout", "poetry_heldout", "web_heldout"):
            vals = [byte_weighted_bpb(loaded[r]["rows"][(FINAL_STEP, sname, "bpb")]) for r in rids]
            bpbs[sname] = {"mean": float(np.mean(vals)), "per_seed": vals}

        three_seed_arms[name] = {
            "n_seeds_done": 3,
            "run_ids": rids,
            "gsm8k_pct": {"mean": float(np.mean(gsm_per_seed)), "per_seed": gsm_per_seed, "seed_t95": seed_t_ci(gsm_per_seed)},
            "math500_L45_pct": {"mean": float(np.mean(m45_per_seed)), "per_seed": m45_per_seed, "seed_t95": seed_t_ci(m45_per_seed)},
            "math500_all_pct": {"mean": float(np.mean(mall_per_seed)), "per_seed": mall_per_seed, "seed_t95": seed_t_ci(mall_per_seed)},
            "hellaswag_pct": {"mean": float(np.mean(hs_vals)), "per_seed": hs_vals, "seed_t95": seed_t_ci(hs_vals)},
            "gsm8k_trajectory_pct": traj_gsm,
            "bpb_final": bpbs,
            "poetry_minus_base_bpb": compute_poetry_diff_3s(rids),
        }

    # Completed 3-seed web-diluted L1 arms poetry drift
    diluted_l1_poetry = {
        "L1_a0.10_web0.90": compute_poetry_diff_3s(arm_rids("L1_gradeschool0.1+web0.9", [0, 1, 2])),
        "L1_a0.03_web0.97": compute_poetry_diff_3s(arm_rids("L1_gradeschool0.03+web0.97", [0, 1, 2])),
    }

    def contrast_3s(a_mat: np.ndarray, b_mat: np.ndarray) -> dict:
        per_s = [100.0 * float(a_mat[i].mean() - b_mat[i].mean()) for i in range(a_mat.shape[0])]
        return {
            "estimate_pts": float(np.mean(per_s)),
            "per_seed_pts": per_s,
            "item_boot_ci95": item_boot_ci_diff(a_mat, b_mat, seed=BOOT_SEED),
            "seed_t95": seed_t_ci(per_s),
            "n_items": int(a_mat.shape[1]),
            "n_seeds": int(a_mat.shape[0]),
        }

    base_gsm_3 = np.repeat(base_gsm_vec[None, :], 3, axis=0)
    h_step40 = np.asarray([loaded[r]["rows"][(40, "gsm8k", "acc")]["correct"]
                           for r in arm_rids(arm_defs_3s["H"], [0, 1, 2])], dtype=np.float64)
    h_step160 = np.asarray([loaded[r]["rows"][(160, "gsm8k", "acc")]["correct"]
                            for r in arm_rids(arm_defs_3s["H"], [0, 1, 2])], dtype=np.float64)
    hrep_step160 = np.asarray([loaded[r]["rows"][(160, "gsm8k", "acc")]["correct"]
                               for r in arm_rids(arm_defs_3s["Hrep"], [0, 1, 2])], dtype=np.float64)

    contrasts_3seed = {
        "E_minus_base_gsm8k": contrast_3s(gsm_mats["E"], base_gsm_3),
        "H_minus_base_gsm8k": contrast_3s(gsm_mats["H"], base_gsm_3),
        "M_minus_base_gsm8k": contrast_3s(gsm_mats["M"], base_gsm_3),
        "Hrep_minus_base_gsm8k": contrast_3s(gsm_mats["Hrep"], base_gsm_3),
        "A1_E_minus_H_gsm8k": contrast_3s(gsm_mats["E"], gsm_mats["H"]),
        "A2_H_minus_E_math500_L45": contrast_3s(m45_mats["H"], m45_mats["E"]),
        "A3a_H_step160_minus_step610_gsm8k": contrast_3s(h_step160, gsm_mats["H"]),
        "A3a_H_step40_minus_step610_gsm8k": contrast_3s(h_step40, gsm_mats["H"]),
        "A3b_H_minus_Hrep_gsm8k": contrast_3s(gsm_mats["H"], gsm_mats["Hrep"]),
        "M_minus_E_gsm8k": contrast_3s(gsm_mats["M"], gsm_mats["E"]),
        "M_minus_E_math500_L45": contrast_3s(m45_mats["M"], m45_mats["E"]),
        "M_minus_H_gsm8k": contrast_3s(gsm_mats["M"], gsm_mats["H"]),
        "M_minus_H_math500_L45": contrast_3s(m45_mats["M"], m45_mats["H"]),
        "E_minus_Hrep_gsm8k": contrast_3s(gsm_mats["E"], gsm_mats["Hrep"]),
        "M_minus_Hrep_gsm8k": contrast_3s(gsm_mats["M"], gsm_mats["Hrep"]),
        "Hrep_step160_minus_step610_gsm8k": contrast_3s(hrep_step160, gsm_mats["Hrep"]),
    }

    # Remaining seed-0-only generation arm: N (web1)
    seed0_arms = {}
    for name, tag in [("N", "web1")]:
        rid = f"qwen2.5-0.5b__{tag}__T610x32x2048__lr5e-06__s0"
        rw = loaded[rid]["rows"]
        g_vec = np.asarray(rw[(FINAL_STEP, "gsm8k", "acc")]["correct"], dtype=np.float64)
        mall_vec = np.asarray(rw[(FINAL_STEP, "math500", "acc")]["correct"], dtype=np.float64)
        m45_vec = mall_vec[hard_mask]
        hs_pct = 100.0 * float(rw[(FINAL_STEP, "hellaswag", "mc")]["acc_norm"])
        traj_s0 = {str(st): 100.0 * float(np.mean(rw[(st, "gsm8k", "acc")]["correct"])) for st in GEN_STEPS}
        p_bpb = byte_weighted_bpb(rw[(FINAL_STEP, "poetry_heldout", "bpb")])
        seed0_arms[name] = {
            "n_seeds_done": 1,
            "run_id": rid,
            "gsm8k_pct": 100.0 * float(g_vec.mean()),
            "gsm8k_trajectory_pct": traj_s0,
            "math500_L45_pct": 100.0 * float(m45_vec.mean()),
            "math500_all_pct": 100.0 * float(mall_vec.mean()),
            "hellaswag_pct": hs_pct,
            "bpb_L1_heldout": byte_weighted_bpb(rw[(FINAL_STEP, "L1_heldout", "bpb")]),
            "bpb_L3_heldout": byte_weighted_bpb(rw[(FINAL_STEP, "L3_heldout", "bpb")]),
            "bpb_poetry_heldout": p_bpb,
            "poetry_minus_base_bpb": p_bpb - base_bpb["poetry_heldout"],
        }

    # g3 L1 3-seed dilution analysis (alphas 0.03, 0.10, 1.00 all 3/3 seeds DONE; alpha=0.30 has s0 DONE)
    toks = [st * TOKENS_PER_STEP for st in CKPT_STEPS]
    b0_L1 = base_bpb["L1_heldout"]
    d_a1_finals = [
        b0_L1 - byte_weighted_bpb(loaded[r]["rows"][(FINAL_STEP, "L1_heldout", "bpb")])
        for r in arm_rids("L1_gradeschool1", [0, 1, 2])
    ]
    dmax_L1 = float(np.median(d_a1_finals))
    thr_L1 = 0.5 * dmax_L1

    l1_shares_cfg = [
        (0.03, "L1_gradeschool0.03+web0.97"),
        (0.10, "L1_gradeschool0.1+web0.9"),
        (1.00, "L1_gradeschool1"),
    ]
    l1_cells = {}
    per_seed_pts = {0: [], 1: [], 2: []}
    per_seed_own_thr_pts = {0: [], 1: [], 2: []}
    pooled_pts = []

    for alpha, tag in l1_shares_cfg:
        rids = arm_rids(tag, [0, 1, 2])
        tstars = []
        cens_flags = []
        dfinals = []
        for s_idx, r in enumerate(rids):
            d_curve = [b0_L1 - byte_weighted_bpb(loaded[r]["rows"][(st, "L1_heldout", "bpb")]) for st in CKPT_STEPS]
            ts, cflag = t_star_loglinear(toks, d_curve, thr_L1)
            tstars.append(ts)
            cens_flags.append(cflag)
            dfinals.append(d_curve[-1])
            assert cflag == "ok", f"Unexpected censoring on L1 alpha={alpha} seed={s_idx}: {cflag}"
            per_seed_pts[s_idx].append((math.log(alpha), math.log(ts)))
            ts_own, cflag_own = t_star_loglinear(toks, d_curve, 0.5 * d_a1_finals[s_idx])
            assert cflag_own == "ok"
            per_seed_own_thr_pts[s_idx].append((math.log(alpha), math.log(ts_own)))
        geom_tstar = float(math.exp(np.mean([math.log(t) for t in tstars])))
        pooled_pts.append((math.log(alpha), math.log(geom_tstar)))
        l1_cells[f"{alpha:.2f}"] = {
            "alpha": alpha,
            "n_seeds_done": 3,
            "n_censored": 0,
            "D_final_bpb_mean": float(np.mean(dfinals)),
            "D_final_bpb_per_seed": dfinals,
            "fraction_of_alpha1_gain": float(np.mean(dfinals) / dmax_L1),
            "T_star_tokens_geom_mean": geom_tstar,
            "T_star_tokens_per_seed": tstars,
            "censoring_per_seed": cens_flags,
        }

    # Newly completed L1 alpha=0.30 seed-0 preview
    r_l1_03_s0 = loaded["qwen2.5-0.5b__L1_gradeschool0.3+web0.7__T610x32x2048__lr5e-06__s0"]["rows"]
    d_l1_03_s0 = [b0_L1 - byte_weighted_bpb(r_l1_03_s0[(st, "L1_heldout", "bpb")]) for st in CKPT_STEPS]
    ts_l1_03_s0, c_l1_03_s0 = t_star_loglinear(toks, d_l1_03_s0, thr_L1)
    assert c_l1_03_s0 == "ok"

    def fit_e_alpha(pairs: list[tuple[float, float]]) -> float:
        xs = np.asarray([p[0] for p in pairs], dtype=np.float64)
        ys = np.asarray([p[1] for p in pairs], dtype=np.float64)
        slope = float(np.polyfit(xs, ys, 1)[0])
        return -slope

    e_alpha_L1_per_seed = [fit_e_alpha(per_seed_pts[s]) for s in (0, 1, 2)]
    e_alpha_L1_pooled = fit_e_alpha(pooled_pts)
    e_alpha_L1_own_thr_per_seed = [fit_e_alpha(per_seed_own_thr_pts[s]) for s in (0, 1, 2)]

    # FULL 3-seed L3 alpha=1 and C1 complexity multiplier M_K = T*(L3, 1) / T*(L1, 1)
    b0_L3 = base_bpb["L3_heldout"]
    l3_rids = arm_rids("L3_olympiad1", [0, 1, 2])
    l3_curves = [
        [b0_L3 - byte_weighted_bpb(loaded[r]["rows"][(st, "L3_heldout", "bpb")]) for st in CKPT_STEPS]
        for r in l3_rids
    ]
    dmax_L3 = float(np.median([c[-1] for c in l3_curves]))
    thr_L3 = 0.5 * dmax_L3
    l3_tstars = []
    l3_cflags = []
    for s_idx in (0, 1, 2):
        ts3, cf3 = t_star_loglinear(toks, l3_curves[s_idx], thr_L3)
        assert cf3 == "ok"
        l3_tstars.append(ts3)
        l3_cflags.append(cf3)
    l3_geom_tstar = float(math.exp(np.mean([math.log(t) for t in l3_tstars])))
    mk_per_seed = [l3_tstars[s] / l1_cells["1.00"]["T_star_tokens_per_seed"][s] for s in (0, 1, 2)]
    mk_geom_mean = float(math.exp(np.mean([math.log(m) for m in mk_per_seed])))
    mk_mean = float(np.mean(mk_per_seed))

    # Complete-arm locked frozen-rule evaluation (invariant to remaining 28/49 runs; official plan status remains pending)
    a1c = contrasts_3seed["A1_E_minus_H_gsm8k"]
    a2c = contrasts_3seed["A2_H_minus_E_math500_L45"]
    a3ac = contrasts_3seed["A3a_H_step160_minus_step610_gsm8k"]
    a3bc = contrasts_3seed["A3b_H_minus_Hrep_gsm8k"]
    v_a1 = verdict_dir(a1c["estimate_pts"], *a1c["item_boot_ci95"], a1c["per_seed_pts"], 3.0, 1.0)
    v_a2 = verdict_dir(a2c["estimate_pts"], *a2c["item_boot_ci95"], a2c["per_seed_pts"], 0.0, 0.0)
    if v_a1 == "SUPPORTED" and v_a2 == "SUPPORTED":
        v_cross = "NOT A LADDER"
    elif v_a1 == "FALSIFIED" and v_a2 == "SUPPORTED":
        v_cross = "LADDER"
    elif v_a1 == "FALSIFIED" and v_a2 != "SUPPORTED":
        v_cross = "NO DIFFICULTY EFFECT"
    else:
        v_cross = "UNRESOLVED"
    v_a3a = verdict_dir(a3ac["estimate_pts"], *a3ac["item_boot_ci95"], a3ac["per_seed_pts"], 2.0, 0.0)
    v_a3b = verdict_dir(a3bc["estimate_pts"], *a3bc["item_boot_ci95"], a3bc["per_seed_pts"], 3.0, 0.0)
    v_c1 = "SUPPORTED" if all(m >= 2.0 for m in mk_per_seed) else ("FALSIFIED" if all(m <= 1.0 for m in mk_per_seed) else "UNRESOLVED")

    complete_arm_locked_preview = {
        "note": "All 3/3 seeds of the arms entering A1, A2, A_crossover, A3a, A3b, and C1 are complete, so these frozen-rule values are mathematically invariant to the remaining 28/49 runs; official plan-level gate verdicts remain NOT_ESTABLISHED_PENDING_28_OF_49 per experiments/gpu/README.md until each plan has 0 missing runs.",
        "A1_easy_not_subsumed": v_a1,
        "A2_hard_end_needs_hard_data": v_a2,
        "A_crossover": v_cross,
        "A3a_more_hard_training_forgets": v_a3a,
        "A3b_repeated_hard_slice_forgets": v_a3b,
        "C1_complexity_costs_data": v_c1,
    }

    gpus = sorted({v["summary"].get("gpu") for v in loaded.values()})
    torches = sorted({v["summary"].get("torch") for v in loaded.values()})
    peaks = [v["summary"]["peak_gpu_gb"] for v in loaded.values() if v["summary"].get("peak_gpu_gb") is not None]

    summary = {
        "experiment": "30_gpu_g1_g2_g3_real_llm_main_start_25Dec2026",
        "as_of": "12-29-2026",
        "status": "IN_FLIGHT_INTERIM_21_OF_49",
        "provenance_commits": {
            "original_plans_10_18_2026": ORIGINAL_PLANS_COMMIT,
            "pilot_lr_disclosure_10_19_2026": PILOT_LR_DISCLOSURE_COMMIT,
            "execution_checkout_11_29_2026": EXECUTION_CHECKOUT_COMMIT,
        },
        "calibration_disclosure": {
            "pilot_seed_reused_in_main": 0,
            "pilot_lr_selection_eval_sets": ["L1_heldout", "L3_heldout"],
            "bootstrap_seed": BOOT_SEED,
            "bootstrap_draws": BOOT_DRAWS,
            "stored_per_doc_bpb_rounding_max_agg_diff": max_bpb_agg_discrepancy,
        },
        "data_manifest_sha256": man_sha,
        "raw_archive_sha256": tar_sha,
        "n_total_registry": 49,
        "n_done_registry": 21,
        "n_pending_registry": 28,
        "n_failed_registry": 0,
        "total_unique_metric_rows": total_metric_rows,
        "slurm_arrays": {
            "57067274_tdc_g1g2": {"completed_indices": [10, 11, 13, 14, 37, 38, 40, 41], "pending_indices": [43, 44, 45, 47, 48]},
            "57067278_tdc_g3": {"completed_indices": [0, 1, 2, 3, 4, 5, 6], "pending_indices": [7, 8] + list(range(15, 36))},
            "54140287_seed0_reused": {"completed_indices": [9, 12, 36, 39, 42, 46]},
        },
        "hardware": {
            "cluster": "Stanford Sherlock (partition=gpu, -C GPU_MEM:80GB)",
            "gpus": gpus,
            "torch_versions": torches,
            "peak_gpu_gb_trained_min_max": [min(peaks), max(peaks)],
            "snap_80gb_audit_12_29_2026": {
                "skampere1_A100_80GB_free": "0/8",
                "skampere2_H200_140GB_free": "0/8",
                "skampere3_B200_180GB_free": "0/8",
            },
        },
        "plan_progress": plan_counts,
        "complexity_K_tokens": {k: v["median_tokens"] for k, v in manifest["complexity_K"]["levels"].items()},
        "base_model": {
            "run_id": "qwen2.5-0.5b__base",
            "gsm8k_pct": 100.0 * float(base_gsm_vec.mean()),
            "math500_L45_pct": 100.0 * float(base_m45_vec.mean()),
            "math500_all_pct": 100.0 * float(base_mall_vec.mean()),
            "hellaswag_pct": base_hs_pct,
            "n_gsm8k": int(len(base_gsm_vec)),
            "n_math500_L45": n_math45,
            "n_math500_all": int(len(base_mall_vec)),
            "n_hellaswag": n_hellaswag,
            "bpb": base_bpb,
        },
        "completed_3seed_arms": three_seed_arms,
        "diluted_l1_web_poetry_3seed": diluted_l1_poetry,
        "completed_3seed_contrasts": contrasts_3seed,
        "seed0_only_arms": seed0_arms,
        "complete_arm_locked_preview": complete_arm_locked_preview,
        "g3_L1_3seed_dilution_slice": {
            "K_L1_median_tokens": manifest["complexity_K"]["levels"]["L1"]["median_tokens"],
            "base_bpb_L1": b0_L1,
            "D_max_L1_bpb": dmax_L1,
            "half_gain_threshold_bpb": thr_L1,
            "completed_shares_3seed": [0.03, 0.10, 1.00],
            "partial_shares": {"0.30": {"seeds_done": [0], "T_star_s0_tokens": ts_l1_03_s0, "censoring": c_l1_03_s0, "D_final_s0_bpb": d_l1_03_s0[-1], "fraction_of_alpha1_gain": d_l1_03_s0[-1] / dmax_L1}},
            "cells": l1_cells,
            "e_alpha_L1_ols_pooled": e_alpha_L1_pooled,
            "e_alpha_L1_ols_per_seed": e_alpha_L1_per_seed,
            "e_alpha_L1_seed_t95": seed_t_ci(e_alpha_L1_per_seed),
            "e_alpha_L1_own_thr_sensitivity": {
                "mean": float(np.mean(e_alpha_L1_own_thr_per_seed)),
                "per_seed": e_alpha_L1_own_thr_per_seed,
                "seed_t95": seed_t_ci(e_alpha_L1_own_thr_per_seed),
            },
            "T_star_ratio_a0.03_over_a1.0": l1_cells["0.03"]["T_star_tokens_geom_mean"] / l1_cells["1.00"]["T_star_tokens_geom_mean"],
            "T_star_ratio_a0.10_over_a1.0": l1_cells["0.10"]["T_star_tokens_geom_mean"] / l1_cells["1.00"]["T_star_tokens_geom_mean"],
        },
        "g3_C1_3seed_complexity_multiplier": {
            "K_L3_median_tokens": manifest["complexity_K"]["levels"]["L3"]["median_tokens"],
            "base_bpb_L3": b0_L3,
            "D_max_L3_bpb": dmax_L3,
            "half_gain_threshold_L3_bpb": thr_L3,
            "T_star_L3_a1_geom_mean": l3_geom_tstar,
            "T_star_L3_a1_per_seed": l3_tstars,
            "censoring_per_seed": l3_cflags,
            "M_K_per_seed": mk_per_seed,
            "M_K_geom_mean": mk_geom_mean,
            "M_K_mean": mk_mean,
            "M_K_seed_t95": seed_t_ci(mk_per_seed),
        },
        "frozen_main_tier_gates": {
            "A1_easy_not_subsumed": {"status": "NOT_ESTABLISHED_PENDING_28_OF_49", "arm_data_complete": True, "missing_plan_runs": ["N:s1,s2"]},
            "A2_hard_end_needs_hard_data": {"status": "NOT_ESTABLISHED_PENDING_28_OF_49", "arm_data_complete": True, "missing_plan_runs": ["N:s1,s2"]},
            "A_crossover": {"status": "NOT_ESTABLISHED_PENDING_28_OF_49", "arm_data_complete": True, "missing_plan_runs": ["N:s1,s2"]},
            "A3a_more_hard_training_forgets": {"status": "NOT_ESTABLISHED_PENDING_28_OF_49", "arm_data_complete": True, "missing_plan_runs": ["N:s1,s2"]},
            "A3b_repeated_hard_slice_forgets": {"status": "NOT_ESTABLISHED_PENDING_28_OF_49", "arm_data_complete": True, "missing_plan_runs": ["N:s1,s2"]},
            "B1_hard_maths_buys_no_poetry": {"status": "NOT_ESTABLISHED_PENDING_28_OF_49", "arm_data_complete": False, "missing_plan_runs": ["P:s0,s1,s2", "N:s1,s2"]},
            "B2_harder_maths_no_more_general": {"status": "NOT_ESTABLISHED_PENDING_28_OF_49", "arm_data_complete": False, "missing_plan_runs": ["P:s0,s1,s2", "N:s1,s2"]},
            "C1_complexity_costs_data": {"status": "NOT_ESTABLISHED_PENDING_28_OF_49", "arm_data_complete": True, "missing_plan_runs": ["L1_a0.3:s1,s2", "L2_*:12_runs", "L3_diluted:9_runs"]},
            "C2_alignment_dominates": {"status": "NOT_ESTABLISHED_PENDING_28_OF_49", "arm_data_complete": False, "missing_plan_runs": ["L1_a0.3:s1,s2", "L2_*:12_runs", "L3_diluted:9_runs"]},
        },
    }
    (HERE / "summary30.json").write_text(json.dumps(summary, indent=2) + "\n")

    # Publication-grade 2-panel interim figure (embedded Type-1 fonts via text.usetex=True, ax.grid(True))
    fig, axes = plt.subplots(1, 2, figsize=(12.2, 4.4))

    ax = axes[0]
    labels_a = [
        "base\n(step 0)",
        r"E (100\% $L_1$)" + "\n3/3 seeds",
        r"H (100\% $L_3$)" + "\n3/3 seeds",
        "M (50/50)\n3/3 seeds",
        "Hrep (15x 2.5M)\n3/3 seeds",
        "N (web)\n1/3 seed 0",
    ]
    vals_a = [
        summary["base_model"]["gsm8k_pct"],
        three_seed_arms["E"]["gsm8k_pct"]["mean"],
        three_seed_arms["H"]["gsm8k_pct"]["mean"],
        three_seed_arms["M"]["gsm8k_pct"]["mean"],
        three_seed_arms["Hrep"]["gsm8k_pct"]["mean"],
        seed0_arms["N"]["gsm8k_pct"],
    ]
    cols_a = ["#4d4d4d", "#0072B2", "#D55E00", "#009E73", "#CC79A7", "#999999"]
    xs_a = np.arange(len(labels_a))
    bars = ax.bar(xs_a, vals_a, color=cols_a, width=0.62, edgecolor="#222222", lw=0.7)
    bars[5].set_hatch("//")
    bars[5].set_alpha(0.75)
    top_y = list(vals_a)
    for i, name in enumerate(["E", "H", "M", "Hrep"], start=1):
        pts_s = three_seed_arms[name]["gsm8k_pct"]["per_seed"]
        ax.scatter(np.full(3, i), pts_s, color="black", s=20, zorder=5, label="Individual seeds (3/3)" if i == 1 else None)
        top_y[i] = max([vals_a[i]] + pts_s)
    for x_i, v, ty in zip(xs_a, vals_a, top_y):
        ax.text(x_i, ty + 1.1, rf"{v:.1f}\%", ha="center", va="bottom", fontsize=9)
    ax.set_xticks(xs_a)
    ax.set_xticklabels(labels_a, fontsize=8.5)
    ax.set_ylim(0, 56.0)
    ax.set_ylabel(r"Held-out GSM8K test accuracy (\%, $n = 1{,}319$)", fontsize=9.5)
    ax.set_title("(A) g1 40M-Token Arms (14/16 Done; All 4 Math Arms 3/3)", fontsize=10.0)
    ax.grid(True, axis="y", alpha=0.45)
    ax.legend(loc="upper right", fontsize=8.5, frameon=True)

    ax = axes[1]
    alphas = np.array([0.03, 0.10, 1.00])
    t_means = np.array([l1_cells[f"{a:.2f}"]["T_star_tokens_geom_mean"] / 1e6 for a in alphas])
    ax.plot(alphas, t_means, "o-", color="#0072B2", lw=2.0, ms=6, label=rf"$L_1$ 3-seed geom.\ mean ($e_\alpha={e_alpha_L1_pooled:.3f}$)")
    for a in alphas:
        ps = np.array(l1_cells[f"{a:.2f}"]["T_star_tokens_per_seed"]) / 1e6
        ax.scatter(np.full(3, a), ps, color="#003f66", s=20, zorder=5)
    ax.scatter([0.30], [ts_l1_03_s0 / 1e6], color="#009E73", marker="D", s=45, zorder=6, label=rf"$L_1$ $\alpha=0.30$ seed 0 ({ts_l1_03_s0/1e6:.2f}M)")
    ax.scatter([1.00], [l3_geom_tstar / 1e6], color="#D55E00", marker="s", s=55, zorder=6, label=rf"$L_3$ $\alpha=1.0$ 3-seed ($M_K={mk_geom_mean:.2f}\times$)")
    ax.scatter(np.full(3, 1.00), np.array(l3_tstars) / 1e6, color="#8c3b00", s=16, zorder=7)
    a_grid = np.logspace(math.log10(0.025), 0.0, 100)
    t1_ref = t_means[-1] * (1.0 / a_grid)
    ax.plot(a_grid, t1_ref, "--", color="#666666", lw=1.2, label=r"Pure token dilution ($T^\star \propto 1/\alpha$, $e_\alpha=1$)")
    for a, tm in zip(alphas, t_means):
        ax.text(a, tm * 1.15, f"{tm:.2f}M", ha="center", va="bottom", fontsize=9, color="#003f66")
    ax.text(0.88, l3_geom_tstar / 1e6 * 1.15, f"{l3_geom_tstar/1e6:.2f}M", ha="right", va="bottom", fontsize=9, color="#D55E00")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(0.022, 1.35)
    ax.set_ylim(0.35, 32.0)
    ax.set_xlabel(r"Target share $\alpha$ (math + FineWeb-Edu)", fontsize=9.5)
    ax.set_ylabel(r"Tokens to half-gain $T^\star(L_k, \alpha)$ (M tokens)", fontsize=9.5)
    ax.set_title(rf"(B) g3 Dilution \& $C_1$ Complexity (14/37 Done; $M_K={mk_geom_mean:.2f}\times$)", fontsize=10.0)
    ax.grid(True, which="major", alpha=0.45)
    ax.grid(True, which="minor", alpha=0.18)
    ax.legend(loc="upper right", fontsize=7.8, frameon=True)

    fig.tight_layout()
    fig.savefig(HERE / "exp30_interim_21of49.png", dpi=200)
    fig.savefig(HERE / "exp30_interim_21of49.pdf")
    plt.close(fig)

    print(f"EXP30_INTERIM_OK: 21/49 DONE, 1247 rows (g1={plan_counts['g1']['n_done']}/16, g2={plan_counts['g2']['n_done']}/13, g3={plan_counts['g3']['n_done']}/37)")
    print(f"  complete_arm_locked_preview: {complete_arm_locked_preview}")
    print(f"  g3 C1 3-seed M_K={mk_geom_mean:.3f} per_seed={[round(x,3) for x in mk_per_seed]} t95={[round(x,3) for x in summary['g3_C1_3seed_complexity_multiplier']['M_K_seed_t95']]}")


if __name__ == "__main__":
    main()
