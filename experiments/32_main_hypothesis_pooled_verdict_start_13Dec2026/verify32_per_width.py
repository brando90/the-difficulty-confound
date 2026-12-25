#!/usr/bin/env python3
"""Additive Exp 32 verifier for the per-width positive-mean sign condition.

Reads committed results/recompute32.json (without modifying pinned verify32.py)
and asserts that every width's seed-mean lead is strictly positive (> 0) across
all 5 widths for Studies 03, 04, 05, and 06 (both full-stratum and pure contrasts).
Exit 0 = VERIFY_PER_WIDTH PASS.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
R = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "results"
rc = json.load(open(R / "recompute32.json"))

EXPECTED = {
    "03": ["e_low", "e_high"],
    "04": ["e_low", "e_high"],
    "05": ["e_low", "e_high"],
    "06": ["e_low", "e_high", "pure_single_vs_double_low", "pure_double_vs_single_high"],
}

fails = []
checked = 0
for study, stats in EXPECTED.items():
    sdata = rc["studies"][study]
    widths = [str(w) for w in sdata["widths"]]
    for stat in stats:
        checked += 1
        st = sdata["stats"][stat]
        byw = st["by_width"]
        if st["widths_positive_mean"] != len(widths):
            fails.append(f"Study {study} {stat}: widths_positive_mean={st['widths_positive_mean']} != {len(widths)}")
        for w in widths:
            if w not in byw:
                fails.append(f"Study {study} {stat}: missing width {w}")
            elif byw[w] <= 0.0:
                fails.append(f"Study {study} {stat} width {w}: mean {byw[w]} <= 0")
        print(
            f"Study {study} {stat:28s}: {st['widths_positive_mean']}/{len(widths)} widths > 0 "
            f"(min={min(byw[w] for w in widths)*100:.2f} pp at w={min(widths, key=lambda x: byw[x])})"
        )

if fails:
    print("\nFAILURES:\n" + "\n".join(fails))
    print("VERIFY_PER_WIDTH FAIL")
    sys.exit(1)

print(f"Checked {checked} contrasts across 5 widths each ({checked * 5} width-mean cells): all > 0.")
print("VERIFY_PER_WIDTH PASS")
