"""Experiment 28: independent recomputation and re-grade of the g1 main-tier seed-0 first look.

Independent of experiments/gpu/common (no imports from it): reads metrics.jsonl, DONE, spec.json, summary.json
and generations/*.jsonl directly, recomputes every headline number, bootstraps its own intervals, and re-grades
GSM8K and MATH-500 from the raw generations with a third, deliberately simple grader.

    python recompute28.py --runs <dir with run folders> --frozen results_frozen/results.json --out results/
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from fractions import Fraction
from pathlib import Path

import numpy as np

ARMS = {
    "E": "qwen2.5-0.5b__L1_gradeschool1__T610x32x2048__lr5e-06__s0",
    "H": "qwen2.5-0.5b__L3_olympiad1__T610x32x2048__lr5e-06__s0",
    "M": "qwen2.5-0.5b__L1_gradeschool0.5+L3_olympiad0.5__T610x32x2048__lr5e-06__s0",
    "N": "qwen2.5-0.5b__web1__T610x32x2048__lr5e-06__s0",
    "Hrep": "qwen2.5-0.5b__L3_olympiad1[cap-L3_olympiad-2.5M]__T610x32x2048__lr5e-06__s0",
}
BASE = "qwen2.5-0.5b__base"
FINAL, GEN_STEPS, TOKENS_FINAL = 610, (40, 160, 610), 610 * 32 * 2048
DRAWS, SEED = 10_000, 28_120_226


def load_rows(d: Path) -> dict:
    out = {}
    for line in (d / "metrics.jsonl").read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            out[(r["step"], r["set"], r["kind"])] = r
    return out


def boot(a: np.ndarray, b: np.ndarray, rng) -> tuple[float, float]:
    n = len(a)
    idx = rng.integers(0, n, size=(DRAWS, n))
    d = 100 * (a[idx].mean(1) - b[idx].mean(1))
    return float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))


# ---------- an independent, deliberately simple grader ----------
NUM = re.compile(r"-?\d[\d,]*\.?\d*|-?\.\d+")


def last_boxed(s: str) -> str | None:
    i = s.rfind("\\boxed")
    if i < 0:
        return None
    j = s.find("{", i)
    if j < 0:
        return None
    depth, k = 0, j
    while k < len(s):
        if s[k] == "{":
            depth += 1
        elif s[k] == "}":
            depth -= 1
            if depth == 0:
                return s[j + 1:k]
        k += 1
    return None


def to_number(s: str) -> Fraction | None:
    s = s.replace("\\$", "").replace("$", "").replace("\\%", "").replace("%", "").replace("\\!", "")
    s = re.sub(r"\\text\{[^}]*\}", "", s).replace("\\,", "").replace(",", "").strip()
    m = re.fullmatch(r"\\d?frac\{(-?\d+)\}\{(-?\d+)\}", s)
    if m and int(m.group(2)) != 0:
        return Fraction(int(m.group(1)), int(m.group(2)))
    nums = NUM.findall(s)
    if len(nums) != 1:
        return None
    try:
        return Fraction(nums[0].replace(",", "")).limit_denominator(10**6)
    except (ValueError, ZeroDivisionError):
        return None


def grade_gsm8k(gen: str, gold: str) -> int:
    g = to_number(gold)
    box = last_boxed(gen)
    if box is not None:
        v = to_number(box)
    else:
        nums = NUM.findall(gen.replace(",", ""))
        v = Fraction(nums[-1]).limit_denominator(10**6) if nums else None
    return int(v is not None and g is not None and v == g)


def norm_tex(s: str) -> str:
    s = re.sub(r"\\text\{([^}]*)\}", r"\1", s)
    s = s.replace("\\left", "").replace("\\right", "").replace("\\dfrac", "\\frac").replace("\\tfrac", "\\frac")
    s = s.replace("^\\circ", "").replace("^{\\circ}", "").replace("\\$", "").replace("$", "")
    return re.sub(r"\s+", "", s).rstrip(".")


def grade_math(gen: str, gold: str) -> int:
    box = last_boxed(gen)
    if box is None:
        return 0
    a, b = to_number(box), to_number(gold)
    if a is not None and b is not None:
        return int(a == b)
    return int(norm_tex(box) == norm_tex(gold))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", required=True)
    ap.add_argument("--frozen", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    root, out = Path(a.runs), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    frozen = json.loads(Path(a.frozen).read_text())
    rng = np.random.default_rng(SEED)
    res: dict = {"checks": [], "integrity": {}, "spec": {}, "gates_recomputed": {}, "descriptive": {}, "trajectory": {},
                 "regrade": {}, "format": {}, "bpb": {}}
    fails = []

    rows, specs, summ = {}, {}, {}
    for name, rid in list(ARMS.items()) + [("base", BASE)]:
        d = root / rid
        want = (d / "DONE").read_text().split()[0]
        got = hashlib.sha256((d / "metrics.jsonl").read_bytes()).hexdigest()
        res["integrity"][name] = {"run_id": rid, "done_sha256": want, "metrics_sha256": got, "match": want == got}
        if want != got:
            fails.append(f"{name}: DONE hash mismatch")
        rows[name] = load_rows(d)
        specs[name] = json.loads((d / "spec.json").read_text())
        summ[name] = json.loads((d / "summary.json").read_text())

    # spec / leakage / bug checks
    for name in ARMS:
        s, m = specs[name], summ[name]
        info = {"max_steps": s["max_steps"], "lr": s["lr"], "seed": s["seed"], "tokens": m.get("tokens"),
                "realized_shares": m.get("realized_shares"), "data_manifest_sha256": m.get("data_manifest_sha256"),
                "torch": m.get("torch"), "gpu": m.get("gpu"), "gen": s.get("gen"), "unique_docs": m.get("unique_docs"),
                "epochs_completed": m.get("epochs_completed"), "train_seconds": m.get("train_seconds"),
                "wall_seconds": m.get("wall_seconds"), "tokens_per_second": m.get("tokens_per_second")}
        res["spec"][name] = info
        if s["max_steps"] != FINAL or m.get("tokens") != TOKENS_FINAL or s["lr"] != 5e-6 or s["seed"] != 0:
            fails.append(f"{name}: budget/lr/seed mismatch {info}")
        exp = {k: float(v) for k, v in s["mixture"].items()}
        for k, v in exp.items():
            if abs(m["realized_shares"].get(k, -1) - v) > 0.01:
                fails.append(f"{name}: realized share {k} {m['realized_shares'].get(k)} vs {v}")
    manis = {summ[n].get("data_manifest_sha256") for n in summ}
    res["spec"]["one_data_manifest"] = sorted(x for x in manis if x)
    if len([x for x in manis if x]) != 1:
        fails.append(f"data manifests differ: {manis}")
    res["spec"]["base"] = {"torch": summ["base"].get("torch"), "gpu": summ["base"].get("gpu"), "gen": specs["base"].get("gen")}

    def acc(name, step, set_, mask=None):
        c = np.array(rows[name][(step, set_, "acc")]["correct"], float)
        return c if mask is None else c[mask]

    levels = np.array([x if x is not None else 0 for x in rows["E"][(FINAL, "math500", "acc")]["levels"]])
    hard = levels >= 4
    res["n_math500_L45"] = int(hard.sum())
    for name in list(ARMS) + ["base"]:
        lv = rows[name][((0 if name == "base" else FINAL), "math500", "acc")]["levels"]
        if [x if x is not None else 0 for x in lv] != levels.tolist():
            fails.append(f"{name}: MATH-500 item order differs")

    def contrast(p, q, step_p, step_q, set_, mask=None):
        x, y = acc(p, step_p, set_, mask), acc(q, step_q, set_, mask)
        lo, hi = boot(x, y, rng)
        return {"estimate_pts": float(100 * (x.mean() - y.mean())), "ci95": [lo, hi], "n_items": int(len(x))}

    g = res["gates_recomputed"]
    g["A1_easy_not_subsumed"] = contrast("E", "H", FINAL, FINAL, "gsm8k")
    g["A2_hard_end_needs_hard_data"] = contrast("H", "E", FINAL, FINAL, "math500", hard)
    best = max((40, 160), key=lambda s: acc("H", s, "gsm8k").mean())
    g["A3a_more_hard_training_forgets"] = contrast("H", "H", best, FINAL, "gsm8k")
    g["A3a_more_hard_training_forgets"]["compared_step"] = best
    g["A3b_repeated_hard_slice_forgets"] = contrast("H", "Hrep", FINAL, FINAL, "gsm8k")
    for k, v in g.items():
        fz = frozen["gates"][k]["estimate_pts"]
        ok = abs(v["estimate_pts"] - fz) <= 1e-9
        v["frozen_estimate_pts"], v["frozen_ci95"], v["point_match_1e-9"] = fz, frozen["gates"][k]["ci95"], ok
        v["ci_abs_diff_vs_frozen"] = max(abs(v["ci95"][0] - frozen["gates"][k]["ci95"][0]), abs(v["ci95"][1] - frozen["gates"][k]["ci95"][1]))
        if not ok:
            fails.append(f"{k}: point estimate {v['estimate_pts']} vs frozen {fz}")
        if v["ci_abs_diff_vs_frozen"] > 0.5:
            fails.append(f"{k}: CI differs from frozen by {v['ci_abs_diff_vs_frozen']:.3f} points")
        v["visible"] = bool(v["ci95"][0] > 0 or v["ci95"][1] < 0)

    d = res["descriptive"]
    for p, q in (("E", "N"), ("H", "N"), ("M", "E"), ("M", "H"), ("Hrep", "N")):
        d[f"{p}_minus_{q}_gsm8k"] = contrast(p, q, FINAL, FINAL, "gsm8k")
        d[f"{p}_minus_{q}_math45"] = contrast(p, q, FINAL, FINAL, "math500", hard)
    for p in ARMS:
        d[f"{p}_minus_base_gsm8k"] = contrast(p, "base", FINAL, 0, "gsm8k")
        d[f"{p}_minus_base_math45"] = contrast(p, "base", FINAL, 0, "math500", hard)
    for k in frozen["descriptive"]:
        fz = frozen["descriptive"][k]["estimate_pts"]
        if abs(d[k]["estimate_pts"] - fz) > 1e-9:
            fails.append(f"descriptive {k}: {d[k]['estimate_pts']} vs frozen {fz}")
    for name, t in frozen["table"].items():
        if name == "base":
            mine = {"gsm8k": 100 * acc("base", 0, "gsm8k").mean(), "math500_L45": 100 * acc("base", 0, "math500", hard).mean()}
        else:
            mine = {"gsm8k": 100 * acc(name, FINAL, "gsm8k").mean(), "math500_L45": 100 * acc(name, FINAL, "math500", hard).mean(),
                    "math500_all": 100 * acc(name, FINAL, "math500").mean()}
            for s_ in ("L1_heldout", "L3_heldout", "web_heldout"):
                r_ = rows[name][(FINAL, s_, "bpb")]
                pi_, by_ = np.array(r_["per_item"]), np.array(r_["bytes"], float)
                mine[f"bpb_{s_}"] = float((pi_ * by_).sum() / by_.sum())
        if set(mine) != set(t):
            fails.append(f"table {name}: columns {sorted(t)} vs recomputed {sorted(mine)}")
        for k, v in mine.items():
            if abs(v - t[k]) > 1e-9:
                fails.append(f"table {name} {k}: {v} vs {t[k]}")

    # trajectories
    for name in ARMS:
        res["trajectory"][name] = {str(s): {"gsm8k": 100 * acc(name, s, "gsm8k").mean(),
                                            "math500_L45": 100 * acc(name, s, "math500", hard).mean(),
                                            "math500_all": 100 * acc(name, s, "math500").mean(),
                                            "hellaswag": rows[name][(s, "hellaswag", "mc")]["acc_norm"]} for s in GEN_STEPS}
    res["trajectory"]["base"] = {"0": {"gsm8k": 100 * acc("base", 0, "gsm8k").mean(), "math500_L45": 100 * acc("base", 0, "math500", hard).mean(),
                                       "math500_all": 100 * acc("base", 0, "math500").mean(), "hellaswag": rows["base"][(0, "hellaswag", "mc")]["acc_norm"]}}
    E_H = {str(s): 100 * (acc("E", s, "gsm8k").mean() - acc("H", s, "gsm8k").mean()) for s in GEN_STEPS}
    res["trajectory"]["E_minus_H_gsm8k_by_step"] = E_H

    # bits per byte at the final checkpoint (byte-weighted)
    for name in ARMS:
        res["bpb"][name] = {}
        for s_ in ("L1_heldout", "L2_heldout", "L3_heldout", "gsm8k", "math500", "poetry_heldout", "web_heldout"):
            r = rows[name][(FINAL, s_, "bpb")]
            pi, by = np.array(r["per_item"]), np.array(r["bytes"], float)
            res["bpb"][name][s_] = float((pi * by).sum() / by.sum())

    # re-grade from raw generations with the simple grader; consistency with stored grades
    regr, disagree_list = {}, []
    for name, rid in list(ARMS.items()) + [("base", BASE)]:
        steps = [0] if name == "base" else list(GEN_STEPS)
        for st in steps:
            for set_ in ("gsm8k", "math500"):
                f = root / rid / "generations" / f"step{st:05d}_{set_}.jsonl"
                if not f.exists():
                    fails.append(f"missing generations {f.name} for {name}")
                    continue
                items = [json.loads(x) for x in f.read_text().splitlines() if x.strip()]
                stored = rows[name][(st, set_, "acc")]["correct"]
                gen_stored = [it["correct"] for it in items]
                if gen_stored != list(stored):
                    fails.append(f"{name} step {st} {set_}: generations 'correct' != metrics 'correct'")
                mine = [grade_gsm8k(it["generation"], it["answer"]) if set_ == "gsm8k" else grade_math(it["generation"], it["answer"]) for it in items]
                fb = [it.get("correct_fallback") for it in items]
                agree = float(np.mean([x == y for x, y in zip(mine, gen_stored)]))
                if set_ == "gsm8k" and agree < 0.98:
                    fails.append(f"{name} step {st} gsm8k: simple-grader agreement {agree:.4f} < 0.98")
                if set_ == "gsm8k":
                    disagree_list.extend({"run": name, "step": st, "id": it["id"], "gold": it["answer"], "mathverify": y, "simple": x,
                                          "fallback": it.get("correct_fallback"), "tail": it["generation"][-160:]}
                                         for it, x, y in zip(items, mine, gen_stored) if x != y)
                boxed = float(np.mean([last_boxed(it["generation"]) is not None for it in items]))
                ntok = float(np.mean([len(it["generation"]) for it in items]))
                regr[f"{name}|{st}|{set_}"] = {"n": len(items), "acc_stored_mathverify": 100 * float(np.mean(gen_stored)),
                                               "acc_fallback": 100 * float(np.mean(fb)) if None not in fb else None,
                                               "acc_simple_grader": 100 * float(np.mean(mine)), "agree_simple_vs_mathverify": agree,
                                               "boxed_rate": boxed, "mean_generation_chars": ntok}
                if set_ == "gsm8k":
                    regr[f"{name}|{st}|{set_}"]["_mine"] = mine
    res["regrade"] = {k: {kk: vv for kk, vv in v.items() if kk != "_mine"} for k, v in regr.items()}
    # A1 / A3b under the alternative graders
    def alt(p, q, key):
        if key == "simple":
            x, y = np.array(regr[f"{p}|{FINAL}|gsm8k"]["_mine"], float), np.array(regr[f"{q}|{FINAL}|gsm8k"]["_mine"], float)
        else:
            def fbv(n):
                st = 0 if n == "base" else FINAL
                rid = ARMS.get(n, BASE)
                items = [json.loads(z) for z in (root / rid / "generations" / f"step{st:05d}_gsm8k.jsonl").read_text().splitlines() if z.strip()]
                return np.array([it["correct_fallback"] for it in items], float)
            x, y = fbv(p), fbv(q)
        lo, hi = boot(x, y, rng)
        return {"estimate_pts": float(100 * (x.mean() - y.mean())), "ci95": [lo, hi]}
    res["grader_robustness"] = {f"{p}-{q}_gsm8k_{key}": alt(p, q, key) for key in ("simple", "fallback")
                                for p, q in (("E", "H"), ("H", "Hrep"), ("H", "N"), ("E", "N"))}
    (out / "gsm8k_grader_disagreements.jsonl").write_text("".join(json.dumps(x) + "\n" for x in disagree_list))
    res["n_gsm8k_disagreements_simple_vs_mathverify"] = len(disagree_list)
    res["fails"] = fails
    res["status"] = "RECOMPUTE PASS" if not fails else "RECOMPUTE FAIL"
    (out / "recompute28.json").write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps({"gates": {k: [round(v["estimate_pts"], 3), [round(x, 2) for x in v["ci95"]], v["point_match_1e-9"]] for k, v in g.items()},
                      "grader_robustness": {k: [round(v["estimate_pts"], 2), [round(x, 2) for x in v["ci95"]]] for k, v in res["grader_robustness"].items()},
                      "fails": fails}, indent=1))
    print(res["status"])
    raise SystemExit(0 if not fails else 1)


if __name__ == "__main__":
    main()
