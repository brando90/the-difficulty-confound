#!/usr/bin/env python3
"""100% standalone independent verifier for Experiment 30 (18/49 interim Sherlock harvest).

Imports NOTHING from analyze30.py or experiments/gpu/common/.
Independently checks:
  1. Cryptographic SHA-256 of raw/data_manifest.json and raw/metrics_18of49.tar.xz.
  2. DONE SHA-256 == metrics.jsonl across all 18 runs, zero duplicate (step, set, kind) keys
     across all 1,061 unique metric rows (17*56 + 11*9 + 10), hardware homogeneity (H100 80GB,
     torch 2.6.0+cu124), exact budget (610 steps, 39,976,960 tokens, lr=5e-6), and realized shares.
  3. Complete plain-Python/NumPy recomputation of ALL summary30.json statistics:
     - plan_progress (12/16, 6/13, 11/37) against the frozen GPU suite specification;
     - base_model and seed0_only_arms (H, N) GSM8K, MATH-500 L4-5, MATH-500 all, HellaSwag,
       trajectories, bpb, and seed-0 impossibility constraints (A1, A3a);
     - all 3-seed arms (E, M, Hrep) accuracies, trajectories, bpb, and poetry_minus_base_bpb
       (mean, per-seed, 10,000-draw byte-weighted document bootstrap CI, and 3-seed t(2) CI),
       plus diluted L1+web poetry contrasts;
     - all 8 completed 3-seed contrasts (estimate, per-seed, item-bootstrap CI, AND 3-seed t(2) CI);
     - g3 L1 3-seed dilution slice (D_max, half-gain T*, retained-gain fractions, per-seed & pooled
       OLS e_alpha, 3-seed t(2) CI, unshared-threshold sensitivity, T* ratios, and seed-0 M_K preview).
  4. Strict non-gating check on the exact 9-key frozen main-tier gate dictionary.
  5. Direct consistency check of formatted cells in results.md against summary30.json, plus
     mandatory verification of every SHA-256 entry in ARTIFACT_SHA256.json.
"""
from __future__ import annotations

import hashlib
import json
import math
import pathlib
import tarfile

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RAW_TAR = HERE / "raw" / "metrics_18of49.tar.xz"
MANIFEST_PATH = HERE / "raw" / "data_manifest.json"
WANT_MANIFEST_SHA = "168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997"
BPB_SETS = ("L1_heldout", "L2_heldout", "L3_heldout", "gsm8k", "math500", "poetry_heldout", "web_heldout")
CKPTS = (5, 10, 20, 40, 80, 160, 320, 610)
GENS = (40, 160, 610)
TPS = 32 * 2048
T_DF2 = 4.302652729911275
BOOT_SEED = 20261018
BOOT_DRAWS = 10_000
EXPECTED_GATES = {
    "A1_easy_not_subsumed",
    "A2_hard_end_needs_hard_data",
    "A_crossover",
    "A3a_more_hard_training_forgets",
    "A3b_repeated_hard_slice_forgets",
    "B1_hard_maths_buys_no_poetry",
    "B2_harder_maths_no_more_general",
    "C1_complexity_costs_data",
    "C2_alignment_dominates",
}


def indep_bpb(row: dict) -> float:
    num = sum(float(p) * float(b) for p, b in zip(row["per_item"], row["bytes"]))
    den = sum(float(b) for b in row["bytes"])
    return num / den


def indep_t95(xs: list[float]) -> tuple[float, float]:
    assert len(xs) == 3
    m = sum(xs) / 3.0
    var = sum((x - m) ** 2 for x in xs) / 2.0
    se = math.sqrt(var / 3.0)
    return (m - T_DF2 * se, m + T_DF2 * se)


def indep_tstar(toks: list[int], ds: list[float], thr: float) -> tuple[float, str]:
    if ds[0] >= thr:
        return float(toks[0]), "left"
    for i in range(1, len(toks)):
        if ds[i] >= thr:
            x0, x1 = math.log(toks[i - 1]), math.log(toks[i])
            f = (thr - ds[i - 1]) / (ds[i] - ds[i - 1])
            return math.exp(x0 + f * (x1 - x0)), "ok"
    return float(toks[-1]), "right"


def indep_ols_e_alpha(xy: list[tuple[float, float]]) -> float:
    mx = sum(p[0] for p in xy) / len(xy)
    my = sum(p[1] for p in xy) / len(xy)
    return -sum((p[0] - mx) * (p[1] - my) for p in xy) / sum((p[0] - mx) ** 2 for p in xy)


def indep_boot_idx(n_items: int) -> np.ndarray:
    rng = np.random.default_rng(BOOT_SEED)
    return np.vstack([rng.integers(0, n_items, n_items) for _ in range(BOOT_DRAWS)])


def load_raw_archive() -> tuple[str, str, dict, int]:
    man_sha = hashlib.sha256(MANIFEST_PATH.read_bytes()).hexdigest()
    assert man_sha == WANT_MANIFEST_SHA
    tar_sha = hashlib.sha256(RAW_TAR.read_bytes()).hexdigest()
    runs = {}
    total_rows = 0
    with tarfile.open(RAW_TAR, "r:xz") as tf:
        in_tar_man = tf.extractfile("data_manifest.json").read()
        assert hashlib.sha256(in_tar_man).hexdigest() == WANT_MANIFEST_SHA
        for m in tf.getmembers():
            if m.name.endswith("/metrics.jsonl"):
                rid = m.name.split("/")[1]
                mb = tf.extractfile(m).read()
                done_sha = tf.extractfile(f"runs/{rid}/DONE").read().decode().split()[0]
                assert hashlib.sha256(mb).hexdigest() == done_sha, f"SHA mismatch in {rid}"
                spec = json.loads(tf.extractfile(f"runs/{rid}/spec.json").read())
                summ = json.loads(tf.extractfile(f"runs/{rid}/summary.json").read())
                rows = {}
                for x in mb.decode().splitlines():
                    if x.strip():
                        r = json.loads(x)
                        k = (r["step"], r["set"], r["kind"])
                        assert k not in rows, f"Duplicate key {k} in {rid}"
                        if r["kind"] == "bpb" and "bpb" in r:
                            # Stored per_item bpb is rounded to 6 decimals (~5e-8 max agg diff)
                            assert abs(indep_bpb(r) - float(r["bpb"])) < 1e-6
                        rows[k] = r
                        total_rows += 1
                runs[rid] = (spec, summ, rows)
    return man_sha, tar_sha, runs, total_rows


def _indep_expected_plan_rids() -> dict[str, set[str]]:
    """Reconstruct plan run IDs directly from JSON config files without importing runs.py."""
    cfgs = {
        "g1": json.loads((ROOT / "experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/config.json").read_text()),
        "g2": json.loads((ROOT / "experiments/gpu/g2_cross_domain_math_vs_poetry/config.json").read_text()),
        "g3": json.loads((ROOT / "experiments/gpu/g3_llm_complexity_vs_alignment_elasticity/config.json").read_text()),
    }

    def fmt_cap_val(v: int) -> str:
        return f"{v / 1_000_000:g}M" if v >= 1_000_000 else str(v)

    def fmt_tag(mix: dict, caps: dict | None = None) -> str:
        parts = [f"{k}{mix[k]:g}" for k in sorted(mix)]
        tag = "+".join(parts)
        if caps:
            for ck, cv in sorted(caps.items()):
                tag += f"[cap-{ck}-{fmt_cap_val(int(cv))}]"
        return tag

    out_sets: dict[str, set[str]] = {}
    for pname, cfg in cfgs.items():
        s_out = {"qwen2.5-0.5b__base"}
        for arm_name in cfg["tiers"]["main"]["arms"]:
            a = cfg["arms"][arm_name]
            tag = fmt_tag(a["mixture"], a.get("caps"))
            for s in (0, 1, 2):
                s_out.add(f"qwen2.5-0.5b__{tag}__T610x32x2048__lr5e-06__s{s}")
        out_sets[pname] = s_out
    return out_sets


def verify_summary_dict(s30: dict, runs: dict, total_rows: int, man_sha: str, tar_sha: str,
                        results_md_text: str | None = None) -> None:
    assert man_sha == s30["data_manifest_sha256"]
    assert tar_sha == s30["raw_archive_sha256"]
    assert len(runs) == 18 == s30["n_done_registry"]
    assert s30["n_total_registry"] == 49 and s30["n_pending_registry"] == 31 and s30["n_failed_registry"] == 0
    assert total_rows == 1061 == s30["total_unique_metric_rows"]

    # Verify independent plan progress counts
    plan_sets = _indep_expected_plan_rids()
    assert len(plan_sets["g1"] | plan_sets["g2"] | plan_sets["g3"]) == 49
    for pname, pset in plan_sets.items():
        done_here = pset & set(runs.keys())
        pp = s30["plan_progress"][pname]
        assert pp["n_total"] == len(pset), f"{pname} total mismatch"
        assert pp["n_done"] == len(done_here), f"{pname} done mismatch"
        assert pp["n_pending"] == len(pset) - len(done_here), f"{pname} pending mismatch"
        assert set(pp["done_run_ids"]) == done_here

    # Verify completeness, hardware, budget, and realized shares on all 18 runs
    n_gen_trained = 0
    for rid, (spec, summ, rows) in runs.items():
        assert summ["gpu"] == "NVIDIA H100 80GB HBM3", f"GPU mismatch on {rid}: {summ['gpu']}"
        assert summ["torch"] == "2.6.0+cu124", f"Torch mismatch on {rid}: {summ['torch']}"
        assert summ["data_manifest_sha256"] == WANT_MANIFEST_SHA
        if spec["kind"] == "base":
            for e in BPB_SETS:
                assert (0, e, "bpb") in rows
            assert (0, "gsm8k", "acc") in rows and (0, "math500", "acc") in rows and (0, "hellaswag", "mc") in rows
        else:
            assert spec["max_steps"] == 610 and summ["tokens"] == 610 * TPS and abs(spec["lr"] - 5e-6) < 1e-15
            for pool, target_frac in spec["mixture"].items():
                assert abs(summ["realized_shares"][pool] - float(target_frac)) <= 0.01, f"Share drift in {rid}"
            for st in CKPTS:
                for e in BPB_SETS:
                    assert (st, e, "bpb") in rows, f"Missing {(st, e)} in {rid}"
            if spec["gen_steps"]:
                n_gen_trained += 1
                assert tuple(spec["gen_steps"]) == GENS
                for st in GENS:
                    assert (st, "gsm8k", "acc") in rows and (st, "math500", "acc") in rows and (st, "hellaswag", "mc") in rows
    assert n_gen_trained == 11

    # Recompute base
    b_rows = runs["qwen2.5-0.5b__base"][2]
    hard_idx = [i for i, lv in enumerate(b_rows[(0, "math500", "acc")]["levels"]) if lv is not None and lv >= 4]
    assert len(hard_idx) == 262 == s30["base_model"]["n_math500_L45"]
    b_gsm = [float(x) for x in b_rows[(0, "gsm8k", "acc")]["correct"]]
    b_mall = [float(x) for x in b_rows[(0, "math500", "acc")]["correct"]]
    b_m45 = [b_mall[i] for i in hard_idx]
    b_hs = 100.0 * float(b_rows[(0, "hellaswag", "mc")]["acc_norm"])
    assert abs(100.0 * sum(b_gsm) / len(b_gsm) - s30["base_model"]["gsm8k_pct"]) < 1e-9
    assert abs(100.0 * sum(b_m45) / len(b_m45) - s30["base_model"]["math500_L45_pct"]) < 1e-9
    assert abs(100.0 * sum(b_mall) / len(b_mall) - s30["base_model"]["math500_all_pct"]) < 1e-9
    assert abs(b_hs - s30["base_model"]["hellaswag_pct"]) < 1e-9
    for e in BPB_SETS:
        assert abs(indep_bpb(b_rows[(0, e, "bpb")]) - s30["base_model"]["bpb"][e]) < 1e-9

    p_bytes = np.array(b_rows[(0, "poetry_heldout", "bpb")]["bytes"], dtype=float)
    b_p_bits = np.array(b_rows[(0, "poetry_heldout", "bpb")]["per_item"], dtype=float) * p_bytes
    b_p_bpb = indep_bpb(b_rows[(0, "poetry_heldout", "bpb")])
    idx_1000 = indep_boot_idx(len(p_bytes))
    idx_1319 = indep_boot_idx(len(b_gsm))
    idx_262 = indep_boot_idx(len(hard_idx))

    def verify_poetry_diff_block(rids: list[str], ref_p: dict) -> None:
        p_vals = [indep_bpb(runs[r][2][(610, "poetry_heldout", "bpb")]) for r in rids]
        diffs = [v - b_p_bpb for v in p_vals]
        assert abs(sum(diffs) / 3.0 - ref_p["mean"]) < 1e-9
        for d_got, d_ref in zip(diffs, ref_p["per_seed"]):
            assert abs(d_got - d_ref) < 1e-9
        t_lo, t_hi = indep_t95(diffs)
        assert abs(t_lo - ref_p["seed_t95"][0]) < 1e-9 and abs(t_hi - ref_p["seed_t95"][1]) < 1e-9
        arm_bits = np.array([np.array(runs[r][2][(610, "poetry_heldout", "bpb")]["per_item"], dtype=float) * p_bytes for r in rids])
        da = arm_bits.mean(0) - b_p_bits
        samples = da[idx_1000].sum(1) / p_bytes[idx_1000].sum(1)
        assert abs(float(np.percentile(samples, 2.5)) - ref_p["item_boot_ci95"][0]) < 1e-9
        assert abs(float(np.percentile(samples, 97.5)) - ref_p["item_boot_ci95"][1]) < 1e-9

    # Recompute 3-seed arms (E, M, Hrep)
    tags = {"E": "L1_gradeschool1", "M": "L1_gradeschool0.5+L3_olympiad0.5", "Hrep": "L3_olympiad1[cap-L3_olympiad-2.5M]"}
    gsm_m = {}
    m45_m = {}
    for arm, tag in tags.items():
        rids = [f"qwen2.5-0.5b__{tag}__T610x32x2048__lr5e-06__s{s}" for s in (0, 1, 2)]
        gm = np.array([runs[r][2][(610, "gsm8k", "acc")]["correct"] for r in rids], dtype=float)
        mall_m = np.array([runs[r][2][(610, "math500", "acc")]["correct"] for r in rids], dtype=float)
        mm = mall_m[:, hard_idx]
        hsm = [100.0 * float(runs[r][2][(610, "hellaswag", "mc")]["acc_norm"]) for r in rids]
        gsm_m[arm], m45_m[arm] = gm, mm
        ref = s30["completed_3seed_arms"][arm]
        assert abs(100.0 * float(gm.mean()) - ref["gsm8k_pct"]["mean"]) < 1e-9
        assert abs(100.0 * float(mm.mean()) - ref["math500_L45_pct"]["mean"]) < 1e-9
        assert abs(100.0 * float(mall_m.mean()) - ref["math500_all_pct"]["mean"]) < 1e-9
        assert abs(sum(hsm) / 3.0 - ref["hellaswag_pct"]["mean"]) < 1e-9
        for st in GENS:
            tr_val = 100.0 * sum(sum(runs[r][2][(st, "gsm8k", "acc")]["correct"]) / len(b_gsm) for r in rids) / 3.0
            assert abs(tr_val - ref["gsm8k_trajectory_pct"][str(st)]) < 1e-9
        for metric_key, mat in [("gsm8k_pct", gm), ("math500_L45_pct", mm), ("math500_all_pct", mall_m)]:
            ps = [100.0 * float(mat[i].mean()) for i in range(3)]
            t_lo, t_hi = indep_t95(ps)
            assert abs(t_lo - ref[metric_key]["seed_t95"][0]) < 1e-9
            assert abs(t_hi - ref[metric_key]["seed_t95"][1]) < 1e-9
        for sname in ("L1_heldout", "L2_heldout", "L3_heldout", "poetry_heldout", "web_heldout"):
            vals = [indep_bpb(runs[r][2][(610, sname, "bpb")]) for r in rids]
            assert abs(sum(vals) / 3.0 - ref["bpb_final"][sname]["mean"]) < 1e-9
        verify_poetry_diff_block(rids, ref["poetry_minus_base_bpb"])

    # Verify diluted L1+web poetry drift
    verify_poetry_diff_block(
        [f"qwen2.5-0.5b__L1_gradeschool0.1+web0.9__T610x32x2048__lr5e-06__s{s}" for s in (0, 1, 2)],
        s30["diluted_l1_web_poetry_3seed"]["L1_a0.10_web0.90"],
    )
    verify_poetry_diff_block(
        [f"qwen2.5-0.5b__L1_gradeschool0.03+web0.97__T610x32x2048__lr5e-06__s{s}" for s in (0, 1, 2)],
        s30["diluted_l1_web_poetry_3seed"]["L1_a0.03_web0.97"],
    )

    # Verify seed-0 arms (H, N) and impossibility constraints
    for s0_name, s0_tag in [("H", "L3_olympiad1"), ("N", "web1")]:
        rid = f"qwen2.5-0.5b__{s0_tag}__T610x32x2048__lr5e-06__s0"
        rw = runs[rid][2]
        ref0 = s30["seed0_only_arms"][s0_name]
        g0 = [float(x) for x in rw[(610, "gsm8k", "acc")]["correct"]]
        mall0 = [float(x) for x in rw[(610, "math500", "acc")]["correct"]]
        m45_0 = [mall0[i] for i in hard_idx]
        hs0 = 100.0 * float(rw[(610, "hellaswag", "mc")]["acc_norm"])
        assert abs(100.0 * sum(g0) / len(g0) - ref0["gsm8k_pct"]) < 1e-9
        assert abs(100.0 * sum(m45_0) / len(m45_0) - ref0["math500_L45_pct"]) < 1e-9
        assert abs(100.0 * sum(mall0) / len(mall0) - ref0["math500_all_pct"]) < 1e-9
        assert abs(hs0 - ref0["hellaswag_pct"]) < 1e-9
        for st in GENS:
            gt = [float(x) for x in rw[(st, "gsm8k", "acc")]["correct"]]
            assert abs(100.0 * sum(gt) / len(gt) - ref0["gsm8k_trajectory_pct"][str(st)]) < 1e-9
        assert abs(indep_bpb(rw[(610, "L1_heldout", "bpb")]) - ref0["bpb_L1_heldout"]) < 1e-9
        assert abs(indep_bpb(rw[(610, "L3_heldout", "bpb")]) - ref0["bpb_L3_heldout"]) < 1e-9
        p0 = indep_bpb(rw[(610, "poetry_heldout", "bpb")])
        assert abs(p0 - ref0["bpb_poetry_heldout"]) < 1e-9
        assert abs((p0 - b_p_bpb) - ref0["poetry_minus_base_bpb"]) < 1e-9

    imp = s30["seed0_impossibility_constraints"]
    e0_gsm = s30["completed_3seed_arms"]["E"]["gsm8k_pct"]["per_seed"][0]
    h0 = s30["seed0_only_arms"]["H"]
    assert abs((e0_gsm - h0["gsm8k_pct"]) - imp["A1_seed0_E_minus_H_gsm8k_pts"]) < 1e-9
    assert imp["A1_seed0_E_minus_H_gsm8k_pts"] < 0 and imp["A1_can_achieve_SUPPORTED"] is False
    assert abs((h0["gsm8k_trajectory_pct"]["40"] - h0["gsm8k_trajectory_pct"]["610"]) - imp["A3a_seed0_step40_minus_step610_pts"]) < 1e-9
    assert abs((h0["gsm8k_trajectory_pct"]["160"] - h0["gsm8k_trajectory_pct"]["610"]) - imp["A3a_seed0_step160_minus_step610_pts"]) < 1e-9
    assert imp["A3a_can_achieve_SUPPORTED"] is False and imp["A_crossover_can_achieve_NOT_A_LADDER"] is False

    # Verify all 8 contrasts (point, per-seed, item-boot CI, AND 3-seed t(2) CI)
    def check_contrast(key: str, a_mat: np.ndarray, b_mat: np.ndarray) -> None:
        ref = s30["completed_3seed_contrasts"][key]
        per_s = [100.0 * float(a_mat[i].mean() - b_mat[i].mean()) for i in range(3)]
        est = sum(per_s) / 3.0
        assert abs(est - ref["estimate_pts"]) < 1e-9, f"Est mismatch on {key}"
        for g_s, r_s in zip(per_s, ref["per_seed_pts"]):
            assert abs(g_s - r_s) < 1e-9
        t_lo, t_hi = indep_t95(per_s)
        assert abs(t_lo - ref["seed_t95"][0]) < 1e-9 and abs(t_hi - ref["seed_t95"][1]) < 1e-9, f"t95 mismatch on {key}"
        diff = a_mat.mean(0) - b_mat.mean(0)
        b_idx = idx_1319 if len(diff) == len(b_gsm) else idx_262
        bs = 100.0 * diff[b_idx].mean(1)
        assert abs(float(np.percentile(bs, 2.5)) - ref["item_boot_ci95"][0]) < 1e-9
        assert abs(float(np.percentile(bs, 97.5)) - ref["item_boot_ci95"][1]) < 1e-9

    b_mat3 = np.repeat(np.array(b_gsm)[None, :], 3, axis=0)
    hrep160 = np.array([runs[f"qwen2.5-0.5b__{tags['Hrep']}__T610x32x2048__lr5e-06__s{s}"][2][(160, "gsm8k", "acc")]["correct"]
                        for s in (0, 1, 2)], dtype=float)
    check_contrast("E_minus_base_gsm8k", gsm_m["E"], b_mat3)
    check_contrast("M_minus_base_gsm8k", gsm_m["M"], b_mat3)
    check_contrast("Hrep_minus_base_gsm8k", gsm_m["Hrep"], b_mat3)
    check_contrast("M_minus_E_gsm8k", gsm_m["M"], gsm_m["E"])
    check_contrast("M_minus_E_math500_L45", m45_m["M"], m45_m["E"])
    check_contrast("E_minus_Hrep_gsm8k", gsm_m["E"], gsm_m["Hrep"])
    check_contrast("M_minus_Hrep_gsm8k", gsm_m["M"], gsm_m["Hrep"])
    check_contrast("Hrep_step160_minus_step610_gsm8k", hrep160, gsm_m["Hrep"])

    # Verify g3 L1 3-seed dilution slice (pooled, per-seed, t(2) CI, ratios, retained gain, own-thr sensitivity, M_K s0)
    toks = [st * TPS for st in CKPTS]
    b0_L1 = indep_bpb(b_rows[(0, "L1_heldout", "bpb")])
    d_a1_by_seed = [b0_L1 - indep_bpb(runs[f"qwen2.5-0.5b__L1_gradeschool1__T610x32x2048__lr5e-06__s{s}"][2][(610, "L1_heldout", "bpb")])
                    for s in (0, 1, 2)]
    dmax = sorted(d_a1_by_seed)[1]
    g3_ref = s30["g3_L1_3seed_dilution_slice"]
    assert abs(dmax - g3_ref["D_max_L1_bpb"]) < 1e-9
    assert abs(0.5 * dmax - g3_ref["half_gain_threshold_bpb"]) < 1e-9
    pooled_xy = []
    seed_xy = {0: [], 1: [], 2: []}
    own_xy = {0: [], 1: [], 2: []}
    gm_by_alpha = {}
    for alpha, tag in [(0.03, "L1_gradeschool0.03+web0.97"), (0.10, "L1_gradeschool0.1+web0.9"), (1.00, "L1_gradeschool1")]:
        ts_list = []
        df_list = []
        cref = g3_ref["cells"][f"{alpha:.2f}"]
        for s in (0, 1, 2):
            rw = runs[f"qwen2.5-0.5b__{tag}__T610x32x2048__lr5e-06__s{s}"][2]
            dc = [b0_L1 - indep_bpb(rw[(st, "L1_heldout", "bpb")]) for st in CKPTS]
            ts, cf = indep_tstar(toks, dc, 0.5 * dmax)
            assert cf == "ok"
            assert abs(ts - cref["T_star_tokens_per_seed"][s]) < 1e-6
            ts_list.append(ts)
            df_list.append(dc[-1])
            seed_xy[s].append((math.log(alpha), math.log(ts)))
            ts_o, cf_o = indep_tstar(toks, dc, 0.5 * d_a1_by_seed[s])
            assert cf_o == "ok"
            own_xy[s].append((math.log(alpha), math.log(ts_o)))
        gm_ts = math.exp(sum(math.log(t) for t in ts_list) / 3.0)
        gm_by_alpha[alpha] = gm_ts
        assert abs(gm_ts - cref["T_star_tokens_geom_mean"]) < 1e-6
        assert abs(sum(df_list) / 3.0 - cref["D_final_bpb_mean"]) < 1e-9
        assert abs((sum(df_list) / 3.0) / dmax - cref["fraction_of_alpha1_gain"]) < 1e-9
        pooled_xy.append((math.log(alpha), math.log(gm_ts)))

    e_alpha_mine = indep_ols_e_alpha(pooled_xy)
    assert abs(e_alpha_mine - g3_ref["e_alpha_L1_ols_pooled"]) < 1e-9
    per_s_slopes = [indep_ols_e_alpha(seed_xy[s]) for s in (0, 1, 2)]
    for gs, rs in zip(per_s_slopes, g3_ref["e_alpha_L1_ols_per_seed"]):
        assert abs(gs - rs) < 1e-9
    e_lo, e_hi = indep_t95(per_s_slopes)
    assert abs(e_lo - g3_ref["e_alpha_L1_seed_t95"][0]) < 1e-9 and abs(e_hi - g3_ref["e_alpha_L1_seed_t95"][1]) < 1e-9
    assert abs(gm_by_alpha[0.03] / gm_by_alpha[1.00] - g3_ref["T_star_ratio_a0.03_over_a1.0"]) < 1e-9
    assert abs(gm_by_alpha[0.10] / gm_by_alpha[1.00] - g3_ref["T_star_ratio_a0.10_over_a1.0"]) < 1e-9

    own_slopes = [indep_ols_e_alpha(own_xy[s]) for s in (0, 1, 2)]
    assert abs(sum(own_slopes) / 3.0 - g3_ref["e_alpha_L1_own_thr_sensitivity"]["mean"]) < 1e-9
    olo, ohi = indep_t95(own_slopes)
    assert abs(olo - g3_ref["e_alpha_L1_own_thr_sensitivity"]["seed_t95"][0]) < 1e-9
    assert abs(ohi - g3_ref["e_alpha_L1_own_thr_sensitivity"]["seed_t95"][1]) < 1e-9

    # Seed-0 L3 preview M_K
    b0_L3 = indep_bpb(b_rows[(0, "L3_heldout", "bpb")])
    rw_h0 = runs["qwen2.5-0.5b__L3_olympiad1__T610x32x2048__lr5e-06__s0"][2]
    dc_l3 = [b0_L3 - indep_bpb(rw_h0[(st, "L3_heldout", "bpb")]) for st in CKPTS]
    ts_l3, cf_l3 = indep_tstar(toks, dc_l3, 0.5 * dc_l3[-1])
    assert cf_l3 == "ok" == g3_ref["seed0_L3_alpha1_preview"]["censoring"]
    assert abs(ts_l3 - g3_ref["seed0_L3_alpha1_preview"]["T_star_L3_a1_s0_tokens"]) < 1e-6
    mk_s0 = ts_l3 / g3_ref["cells"]["1.00"]["T_star_tokens_per_seed"][0]
    assert abs(mk_s0 - g3_ref["seed0_L3_alpha1_preview"]["M_K_seed0_preview"]) < 1e-9

    # Enforce exact 9-key set and strict non-gating on all 9 frozen main-tier gates
    gates = s30["frozen_main_tier_gates"]
    assert set(gates.keys()) == EXPECTED_GATES, f"Gate key mismatch: {set(gates.keys())} != {EXPECTED_GATES}"
    for gk, gv in gates.items():
        assert gv["status"] == "NOT_ESTABLISHED_PENDING_31_OF_49", f"Premature gate claim on {gk}: {gv}"

    # Verify results.md cells match summary30.json
    if results_md_text is not None:
        bm = s30["base_model"]
        for req in [
            f"`{bm['gsm8k_pct']:.2f}%`",
            f"`{bm['math500_L45_pct']:.2f}%`",
            f"`{bm['math500_all_pct']:.2f}%`",
            f"`{bm['hellaswag_pct']:.2f}%`",
            f"`{s30['seed0_only_arms']['H']['hellaswag_pct']:.2f}%`",
            f"`{s30['seed0_only_arms']['N']['hellaswag_pct']:.2f}%`",
            f"{g3_ref['e_alpha_L1_ols_pooled']:.3f}",
            f"[{g3_ref['e_alpha_L1_seed_t95'][0]:.3f}, {g3_ref['e_alpha_L1_seed_t95'][1]:.3f}]",
        ]:
            assert req in results_md_text, f"Missing verified value {req!r} in results.md"
        assert "`49.10%`" not in results_md_text and "`49.30%`" not in results_md_text


def main() -> None:
    s30 = json.loads((HERE / "summary30.json").read_text())
    results_md = (HERE / "results.md").read_text()
    man_sha, tar_sha, runs, total_rows = load_raw_archive()
    verify_summary_dict(s30, runs, total_rows, man_sha, tar_sha, results_md_text=results_md)

    manifest_file = HERE / "ARTIFACT_SHA256.json"
    assert manifest_file.exists(), "ARTIFACT_SHA256.json is mandatory"
    mf = json.loads(manifest_file.read_text())
    assert len(mf) >= 12
    for rel, want in mf.items():
        fp = HERE / rel
        assert fp.exists(), f"Missing pinned file: {rel}"
        got = hashlib.sha256(fp.read_bytes()).hexdigest()
        assert got == want, f"SHA-256 mismatch on {rel}: {got} != {want}"
    print(f"SHA-256 manifest verified: {len(mf)}/{len(mf)} files match")
    print("VERIFY30 PASS (standalone: 18/49 DONE SHA-256s, 1,061 unique rows, H100 homogeneity, base/3-seed/seed-0/diluted-poetry/g3-L1 metrics & both CIs, results.md cells, and 9/9 NOT_ESTABLISHED pending gates verified)")


if __name__ == "__main__":
    main()
