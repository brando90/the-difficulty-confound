"""Wave 4 monitoring only. Run as python3 analyze_wave4.py > summary.json."""
import json
import numpy as np

from inventory import check, load


def summarize(loss):
    """Final axis = base, H, E, P. Divide after pooling, never before."""
    base, h, e, p = np.moveaxis(loss, -1, 0)
    d = base - p
    valid = d > 0
    return {
        "D": d,
        "B1": np.divide(base - h, d, out=np.full_like(d, np.nan), where=valid),
        "B2": np.divide(e - h, d, out=np.full_like(d, np.nan), where=valid),
    }


def intervals(loss, family=False):
    stats = summarize(loss)
    out = {"draws": len(loss), "nonpositive_D": int((stats["D"] <= 0).sum())}
    for name, values in stats.items():
        out[name] = None
        if name != "D" and out["nonpositive_D"]:
            continue
        out[name] = {"ci95": np.percentile(values, [2.5, 97.5]).tolist()}
        if family and name != "D":
            out[name]["ci97.5"] = np.percentile(values, [1.25, 98.75]).tolist()
    return out


def bootstrap(bits, sizes, unit, draws, seed, paired_seeds):
    """Resample units, not bytes. First sum all bits/bytes in each document or book."""
    rng = np.random.default_rng(seed)
    n_seeds, _, n_items = bits.shape
    groups = np.unique(unit, return_inverse=True)[1]
    n_groups = groups.max() + 1
    check(len(groups) == n_items, "wrong group dimension")
    by_unit = np.array([[np.bincount(groups, weights=x) for x in s] for s in bits])
    lengths = np.bincount(groups, weights=sizes)
    # Generate all paired book indices before seed indices for reproducibility.
    ix = rng.integers(0, n_groups, size=(draws, n_groups))
    resample = paired_seeds and n_seeds > 1
    sx = rng.integers(0, n_seeds, (draws, n_seeds)) if resample else None
    out = np.empty((draws, bits.shape[1]))
    for i in range(0, draws, 200):
        batch = ix[i:i+200]
        sums = by_unit[:, :, batch].sum(axis=-1).transpose(2, 0, 1)
        if resample:
            sums = sums[np.arange(len(batch))[:, None], sx[i:i+len(batch)]]
        out[i:i+len(batch)] = sums.mean(axis=1) / lengths[batch].sum(axis=1)[:, None]
    return intervals(out, family=paired_seeds)


def analyze():
    progress, specs, rows, books = load()
    book = np.asarray(books)
    arm = {tag: {s["seed"]: r for r, s in specs.items() if f"g2:{tag}" in s["used_by"] and r in rows}
           for tag in ("base", "E", "H", "P", "N")}
    seeds = sorted(set(arm["E"]) & set(arm["H"]) & set(arm["P"]))
    check(bool(seeds), "no matched seeds, withhold estimates")

    def row(tag, seed):
        rid = arm[tag][seed if tag != "base" else 0]
        return rows[rid][0 if tag == "base" else 610, "poetry_heldout", "bpb"]

    sizes = np.asarray(row("base", 0)["bytes"])
    tags = ["base", "H", "E", "P"]
    bits = np.asarray([[row(t, s)["per_item"] for t in tags] for s in seeds]) * sizes
    loss = bits.sum(axis=2).mean(axis=0) / sizes.sum()
    arms = {t: {"loss": float(x), "gain": float(loss[0] - x)} for t, x in zip(tags, loss)}
    n_seeds = sorted(set(arm["N"]) & set(seeds))
    if n_seeds:
        web = np.mean([np.average(row("N", s)["per_item"], weights=sizes) for s in n_seeds])
        arms["N"] = {"loss": float(web), "gain": float(loss[0] - web)}
    points = summarize(loss)
    # Fixed three-seed numerator. Do not impute the pending in-domain gains.
    check(all(len(arm[t]) == 3 for t in ("E", "H")), "need complete math cells")
    delta = np.mean([np.average(np.subtract(row("E", s)["per_item"], row("H", s)["per_item"]),
                                weights=sizes) for s in range(3)])
    required = delta / .05
    n_left = 3 - len(seeds)
    rest = (3 * required - len(seeds) * points["D"]) / n_left if n_left and delta > 0 else None
    omitted = []
    for gid in np.unique(book):
        keep = book != gid
        omitted.append(bits[:, :, keep].sum(axis=2).mean(axis=0) / sizes[keep].sum())
    ranges = {}
    for key, values in summarize(np.array(omitted)).items():
        ranges[key] = [float(values.min()), float(values.max())] if np.isfinite(values).all() else None
    return {
        "inventory": progress, "matched_seeds": seeds, "web_seeds": n_seeds,
        "n_passages": len(book), "n_books": len(set(books)), "bytes": int(sizes.sum()),
        "arms": arms, "point": {k: float(x) if np.isfinite(x) else None for k, x in points.items()},
        "document": bootstrap(bits, sizes, np.arange(len(sizes)), 10000, 20261018, False),
        "book": bootstrap(bits, sizes, book, 20000, 20261230, True),
        "leave_one_book_out": ranges,
        "sensitivity": {"E_minus_H_bpb_all_seeds": float(delta),
                        "target_D_at_B2_0.05": float(required) if delta > 0 else None,
                        "required_mean_remaining_gain": float(rest) if rest is not None else None},
    }


if __name__ == "__main__":
    print(json.dumps(analyze(), indent=2, allow_nan=False))
