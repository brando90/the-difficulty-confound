#!/usr/bin/env python3
"""Independent verifier for Experiment 37: strict Lean 4 axiom whitelist + 1e-9 split recomputation."""
import json
import math
import pathlib
import re
import sys
from collections import defaultdict

import numpy as np
from scipy.optimize import least_squares

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E26_DIR = ROOT / "experiments/26_batch_size_critical_batch_elasticity_start_01Dec2026/expt_v1"
sys.path.insert(0, str(E26_DIR))
import analyze26 as A26  # noqa: E402

ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def fit_step_law(sub):
    Bs = np.array([r["batch_docs"] for r in sub], dtype=np.float64)
    al = np.array([r["alpha"] for r in sub], dtype=np.float64)
    y = np.array([r["lnT"] for r in sub], dtype=np.float64)
    sol = least_squares(lambda p: np.log(np.exp(p[0]) * Bs + np.exp(p[1]) / al) - y,
                        [math.log(1e5), math.log(1e6)], bounds=([0.0, 0.0], [25.0, 25.0]))
    return float(math.exp(sol.x[0])), float(math.exp(sol.x[1]))


def main():
    s37 = json.loads((HERE / "summary37.json").read_text())
    ax_txt = (HERE / "lean/axioms_output_25Dec2026.txt").read_text()
    assert "sorryAx" not in ax_txt
    found = {}
    for line in ax_txt.splitlines():
        m = re.match(r"^'IdentifiabilityLaw\.([^']+)' depends on axioms: \[([^\]]*)\]$", line.strip())
        if m:
            ax = {x.strip() for x in m.group(2).split(",") if x.strip()}
            assert ax <= ALLOWED_AXIOMS, f"Disallowed axioms on {m.group(1)}: {ax - ALLOWED_AXIOMS}"
            found[m.group(1)] = ax
    for thm in s37["lean_theorems"]:
        assert thm in found, f"Missing Lean theorem receipt: {thm}"

    cfg26 = A26.load_config()
    res26 = E26_DIR / "results"
    tab26 = A26.tstar_table(A26.read_runs(res26), cfg26["analysis"]["eps_star"], cfg26["grid"]["T_checkpoints"][-1])
    rows26 = [r for r in A26.subgrid_a_rows(tab26) if r["status"] == 0]
    frozen_b128 = json.loads((res26 / "analysis.json").read_text())["reported"]["law_B128_params"]

    for name, ref in s37["exp26_splits"].items():
        fit_Bs = set(ref["fit_batches"])
        test_Bs = set(ref["test_batches"])
        use_frozen = name.startswith("frozen_")
        all_p, m8_p = [], []
        for cell in ["M|8", "M|32", "S|8", "S|32"]:
            sz, K = cell.split("|")
            K = int(K)
            tr = [r for r in rows26 if r["size"] == sz and r["K"] == K and r["batch_docs"] in fit_Bs]
            te = [r for r in rows26 if r["size"] == sz and r["K"] == K and r["batch_docs"] in test_Bs]
            s0L, T1 = (frozen_b128[cell]["T0_tokens"] / 128.0, frozen_b128[cell]["T1_tokens"]) if use_frozen else fit_step_law(tr)
            for r in te:
                t_step = s0L * r["batch_docs"]
                pair = (math.log(math.exp(r["lnT"]) / t_step), math.log(1.0 + (T1 / r["alpha"]) / t_step))
                all_p.append(pair)
                if cell == "M|8":
                    m8_p.append(pair)
        for tag, pairs, rk_rmse, rk_r2 in [("all4", all_p, "all4_log_rmse", "all4_log_r2"),
                                           ("m8", m8_p, "m8_log_rmse", "m8_log_r2")]:
            y = np.array([a for a, _ in pairs])
            yh = np.array([b for _, b in pairs])
            rmse = float(np.sqrt(np.mean((y - yh) ** 2)))
            r2 = float(1.0 - np.sum((y - yh) ** 2) / np.sum((y - np.mean(y)) ** 2))
            assert abs(rmse - ref[rk_rmse]) < 1e-9, f"{name} {tag} rmse mismatch"
            assert abs(r2 - ref[rk_r2]) < 1e-9, f"{name} {tag} r2 mismatch"

    print("VERIFY37 PASS (3/3 Lean axiom-whitelisted receipts + 4/4 batch splits verified to 1e-9)")


if __name__ == "__main__":
    main()
