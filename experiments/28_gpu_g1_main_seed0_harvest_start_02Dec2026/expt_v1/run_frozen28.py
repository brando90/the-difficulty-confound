"""Run the frozen g1 analyze.py / verify.py (from a119c5d9, unchanged) on the seed-0 first look.

Both scripts call runs.expand(tier, plans, ...) without a seeds argument, so on a seed-0 first look every
arm with seeds 1-2 missing would be dropped. This shim restricts runs.expand to seeds=[0] (the registry
helper already supports it: "a seed-0 first look reuses exactly the ids of the full tier") and then calls
the frozen main() unchanged.

    python run_frozen28.py analyze --repo <clone> --out-root <runs> --report-dir <dir>
    python run_frozen28.py verify  --repo <clone> --out-root <runs> --report-dir <dir>
"""
from __future__ import annotations

import sys
from pathlib import Path


def main() -> None:
    which, rest = sys.argv[1], sys.argv[2:]
    repo = Path(rest[rest.index("--repo") + 1])
    i = rest.index("--repo")
    rest = rest[:i] + rest[i + 2:]
    gpu = repo / "experiments" / "gpu"
    sys.path.insert(0, str(gpu / "common"))
    import runs  # noqa: E402

    orig = runs.expand

    def expand_seed0(tier, plans, secondary=False, allow_unset_lr=False, seeds=None):
        return orig(tier, plans, secondary, allow_unset_lr=allow_unset_lr, seeds=[0] if seeds is None else seeds)

    runs.expand = expand_seed0
    if which == "analyze":
        sys.path.insert(0, str(gpu / "g1_hard_to_easy_putnam_style_vs_gsm8k"))
        import analyze  # noqa: E402
        sys.argv = ["analyze.py", "--tier", "main"] + rest
        analyze.main()
    elif which == "verify":
        import verify  # noqa: E402
        sys.argv = ["verify.py", "--plan", "g1", "--tier", "main"] + rest
        raise SystemExit(verify.main())
    else:
        raise SystemExit("first argument: analyze or verify")


if __name__ == "__main__":
    main()
