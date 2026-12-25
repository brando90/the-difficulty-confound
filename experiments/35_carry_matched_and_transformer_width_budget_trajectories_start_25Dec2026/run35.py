#!/usr/bin/env python3
"""Experiment 35: Carry-marginal-matched MLP (Arm A, Study 06) and causal
autoregressive transformer (Arm B, Studies 10-11) width x budget trajectories.

Usage:
  python3 run35.py --check-only
  python3 run35.py --arm A --seed 6101 --out-dir /tmp/tdc_exp35
  python3 run35.py --arm B --seed 11101 --out-dir /tmp/tdc_exp35
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import time
from pathlib import Path

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

# Locked configs mirroring Study 06 (Arm A) and Study 11 (Arm B)
ARM_A = dict(
    name="A_mlp_carry_matched",
    split_seed=20261026,
    seeds=[6101, 6202, 6303, 6404, 6505, 6606, 6707, 6808],
    widths=[32, 64, 96, 128, 384],
    mixtures=[0.1, 0.9],
    warmup_steps=500,
    checkpoints=[50, 100, 200, 300, 500, 750, 1000, 1500, 2000, 3000, 5000, 10000, 15000],
    batch_size=256,
    lr=1e-3,
    weight_decay=1e-4,
    minimum_pairs_per_answer_cell=28,
    train_per_answer=40,
    test_per_answer_cell=4,
    calibration_per_answer_cell=2,
    probe_per_answer_cell=2,
)

ARM_B = dict(
    name="B_transformer_carry_matched",
    split_seed=20261111,
    seeds=[11101, 11202, 11303, 11404, 11505, 11606, 11707, 11808],
    widths=[32, 64, 96, 128, 384],
    mixtures=[0.1, 0.9],
    warmup_steps=0,
    checkpoints=[50, 100, 150, 200, 300, 450, 600, 900, 1200, 1500, 2000, 3000],
    batch_size=256,
    lr=1e-3,
    weight_decay=1e-4,
    minimum_pairs_per_answer_cell=28,
    train_per_answer=40,
    test_per_answer_cell=4,
    calibration_per_answer_cell=2,
    probe_per_answer_cell=2,
)

PLUS, EQUALS = 10, 11
PROMPT_LEN, ANSWER_LEN = 8, 4
MAX_LEN = PROMPT_LEN + ANSWER_LEN - 1


def digits_of(values: np.ndarray, n_digits: int) -> np.ndarray:
    v = np.asarray(values, dtype=np.int64)
    return np.stack([(v // (10 ** k)) % 10 for k in range(n_digits)], axis=1)


def carry_cells(a: np.ndarray, b: np.ndarray):
    da, db = digits_of(a, 3), digits_of(b, 3)
    c0 = (da[:, 0] + db[:, 0]) >= 10
    c1 = (da[:, 1] + db[:, 1] + c0) >= 10
    c2 = (da[:, 2] + db[:, 2] + c1) >= 10
    cell = np.full(len(a), -1, dtype=int)
    valid = ((a + b) < 1000) & (~c2)
    cell[valid & (~c0) & (~c1)] = 0
    cell[valid & c0 & (~c1)] = 1
    cell[valid & (~c0) & c1] = 2
    cell[valid & c0 & c1] = 3
    stratum = np.where(np.isin(cell, [1, 2]), 1, np.where(np.isin(cell, [0, 3]), 2, -1))
    return cell, stratum, c0, c1, c2


def build_dataset(cfg: dict):
    a, b = np.triu_indices(1000)
    cell, stratum, c0, c1, c2 = carry_cells(a, b)
    y = a + b
    counts = np.stack([np.bincount(y[cell == cid], minlength=1000) for cid in range(4)], axis=1)
    answers = np.flatnonzero(counts.min(axis=1) >= cfg["minimum_pairs_per_answer_cell"])
    rng = np.random.default_rng(cfg["split_seed"])
    splits = {name: [] for name in ("test", "calibration", "probe")}
    pools = {}
    for answer in answers:
        for cid in range(4):
            pop = np.flatnonzero((y == answer) & (cell == cid))
            ids = rng.permutation(pop)
            off = 0
            for name in splits:
                n = cfg[name + "_per_answer_cell"]
                splits[name].extend(ids[off : off + n])
                off += n
            pools[int(answer), cid] = rng.permutation(np.setdiff1d(pop, ids[:off]))
    return a, b, cell, stratum, c0, c1, c2, answers, pools, {k: np.asarray(v) for k, v in splits.items()}


def training_ids(cfg: dict, pools: dict, seed: int, q: float) -> np.ndarray:
    rng = np.random.default_rng(seed)
    chosen = []
    half = cfg["train_per_answer"] // 2
    for (_answer, cid), ids in sorted(pools.items()):
        perm = rng.permutation(ids)
        n = round(half * (q if cid in (0, 3) else 1 - q))
        chosen.extend(perm[:n])
    return np.random.default_rng(seed + 1000).permutation(np.asarray(chosen))


def make_mlp(width: int) -> nn.Module:
    return nn.Sequential(
        nn.Linear(60, width),
        nn.ReLU(),
        nn.Linear(width, width),
        nn.ReLU(),
        nn.Linear(width, 40),
    )


def prompt_tokens(a_lsb: np.ndarray, b_lsb: np.ndarray) -> np.ndarray:
    n = len(a_lsb)
    return np.concatenate(
        [a_lsb[:, ::-1], np.full((n, 1), PLUS), b_lsb[:, ::-1], np.full((n, 1), EQUALS)], axis=1
    ).astype(np.int64)


class Block(nn.Module):
    def __init__(self, width: int, heads: int):
        super().__init__()
        self.heads = heads
        self.ln1 = nn.LayerNorm(width)
        self.qkv = nn.Linear(width, 3 * width)
        self.proj = nn.Linear(width, width)
        self.ln2 = nn.LayerNorm(width)
        self.ff = nn.Sequential(nn.Linear(width, 4 * width), nn.GELU(), nn.Linear(4 * width, width))

    def forward(self, h, mask):
        b, t, w = h.shape
        q, k, v = self.qkv(self.ln1(h)).reshape(b, t, 3, self.heads, w // self.heads).permute(2, 0, 3, 1, 4)
        att = (q @ k.transpose(-1, -2)) / math.sqrt(w // self.heads)
        att = att.masked_fill(mask[:t, :t], float("-inf")).softmax(-1)
        h = h + self.proj((att @ v).transpose(1, 2).reshape(b, t, w))
        return h + self.ff(self.ln2(h))


class AdditionTransformer(nn.Module):
    def __init__(self, width: int, layers: int = 2, heads: int = 4):
        super().__init__()
        assert width % heads == 0
        self.tok = nn.Embedding(12, width)
        self.pos = nn.Embedding(MAX_LEN, width)
        self.blocks = nn.ModuleList(Block(width, heads) for _ in range(layers))
        self.norm = nn.LayerNorm(width)
        self.head = nn.Linear(width, 10)
        self.register_buffer("mask", torch.triu(torch.ones(MAX_LEN, MAX_LEN, dtype=torch.bool), 1), persistent=False)

    def _logits(self, seq):
        t = seq.shape[1]
        h = self.tok(seq) + self.pos(torch.arange(t, device=seq.device))
        for blk in self.blocks:
            h = blk(h, self.mask)
        return self.head(self.norm(h))

    def forward(self, prompt, y_lsb):
        answer_msb = y_lsb.flip(1)
        z = self._logits(torch.cat([prompt, answer_msb[:, : ANSWER_LEN - 1]], 1))
        return z[:, PROMPT_LEN - 1 :].flip(1)

    @torch.no_grad()
    def generate(self, prompt):
        seq = prompt
        for _ in range(ANSWER_LEN):
            nxt = self._logits(seq)[:, -1].argmax(-1, keepdim=True)
            seq = torch.cat([seq, nxt], 1)
        return seq[:, PROMPT_LEN:].flip(1)


@torch.no_grad()
def eval_mlp(net, x_all, y_all, ids, device):
    net.eval()
    preds, bits = [], []
    pow10 = 10 ** torch.arange(4, device=device)
    for off in range(0, len(ids), 1024):
        ii = ids[off : off + 1024]
        z = net(x_all[ii]).reshape(-1, 4, 10)
        preds.append((z.argmax(-1) * pow10).sum(-1).cpu().numpy())
        bits.append(
            F.cross_entropy(z.reshape(-1, 10), y_all[ii].reshape(-1), reduction="none")
            .reshape(-1, 4)
            .sum(1)
            .cpu()
            .numpy()
            / math.log(2)
        )
    net.train()
    return np.concatenate(preds), np.concatenate(bits)


@torch.no_grad()
def eval_transformer(net, p_all, y_all, ids, device):
    net.eval()
    preds, bits = [], []
    pow10 = 10 ** torch.arange(4, device=device)
    for off in range(0, len(ids), 1024):
        ii = ids[off : off + 1024]
        z = net(p_all[ii], y_all[ii])
        preds.append((net.generate(p_all[ii]) * pow10).sum(-1).cpu().numpy())
        bits.append(
            F.cross_entropy(z.reshape(-1, 10), y_all[ii].reshape(-1), reduction="none")
            .reshape(-1, 4)
            .sum(1)
            .cpu()
            .numpy()
            / math.log(2)
        )
    net.train()
    return np.concatenate(preds), np.concatenate(bits)


def summarize_cells(preds, bits, true_sums, cell_ids):
    out = {}
    for cid in range(4):
        m = cell_ids == cid
        out[cid] = (int(np.sum(preds[m] == true_sums[m])), int(m.sum()), float(bits[m].mean()))
    return out


def check_invariants():
    for label, cfg in [("A", ARM_A), ("B", ARM_B)]:
        a, b, cell, stratum, c0, c1, c2, answers, pools, splits = build_dataset(cfg)
        assert len(answers) == 180 and np.all(a <= b)
        sets = [set(v) for v in splits.values()] + [set(np.concatenate(list(pools.values())))]
        assert sum(map(len, sets)) == len(set.union(*sets))
        assert len(splits["test"]) == 2880
        for seed in cfg["seeds"][:2]:
            for q in cfg["mixtures"]:
                ids = training_ids(cfg, pools, seed, q)
                assert len(ids) == 7200 and len(set(ids)) == 7200
                assert not set(ids) & set(splits["test"])
                assert int(c0[ids].sum()) == 3600
                assert int(c1[ids].sum()) == 3600
                assert int(c2[ids].sum()) == 0
        print(f"CHECK_ONLY Arm {label}: OK (answers=180, test=2880, train=7200, c0=3600, c1=3600, c2=0, overlap=0)")


def run_arm_seed(arm: str, seed: int, out_dir: Path, device: torch.device):
    cfg = ARM_A if arm == "A" else ARM_B
    a, b, cell_arr, _stratum, _c0, _c1, _c2, _answers, pools, splits = build_dataset(cfg)
    test_ids = splits["test"]
    test_sums = (a + b)[test_ids]
    test_cells = cell_arr[test_ids]

    y_all = torch.from_numpy(digits_of(a + b, 4)).long().to(device)
    if arm == "A":
        xd = np.concatenate([digits_of(a, 3), digits_of(b, 3)], 1)
        x_all = F.one_hot(torch.from_numpy(xd).long(), 10).float().reshape(-1, 60).to(device)
    else:
        p_all = torch.from_numpy(prompt_tokens(digits_of(a, 3), digits_of(b, 3))).long().to(device)

    trains = {q: training_ids(cfg, pools, seed, q) for q in ([0.5] + cfg["mixtures"] if arm == "A" else cfg["mixtures"])}
    ckpt_set = set(cfg["checkpoints"])
    max_step = max(cfg["checkpoints"])
    rows = []
    t0 = time.monotonic()

    for width in cfg["widths"]:
        torch.manual_seed(seed)
        if arm == "A":
            net = make_mlp(width).to(device)
            opt_w = torch.optim.AdamW(net.parameters(), lr=cfg["lr"], weight_decay=cfg["weight_decay"])
            tx_w, ty_w = x_all[trains[0.5]], y_all[trains[0.5]]
            gen_w = torch.Generator().manual_seed(seed + 20000)
            for _ in range(cfg["warmup_steps"]):
                batch = torch.randint(len(tx_w), (cfg["batch_size"],), generator=gen_w).to(device)
                loss = F.cross_entropy(net(tx_w[batch]).reshape(-1, 10), ty_w[batch].reshape(-1))
                opt_w.zero_grad(set_to_none=True)
                loss.backward()
                opt_w.step()
            warm_state = {k: v.detach().clone() for k, v in net.state_dict().items()}
        else:
            net = AdditionTransformer(width, layers=2, heads=4).to(device)
            warm_state = {k: v.detach().clone() for k, v in net.state_dict().items()}

        for q_idx, q in enumerate(cfg["mixtures"]):
            net.load_state_dict(warm_state)
            opt = torch.optim.AdamW(net.parameters(), lr=cfg["lr"], weight_decay=cfg["weight_decay"])
            t_ids = trains[q]
            if arm == "A":
                tx, ty = x_all[t_ids], y_all[t_ids]
                gen = torch.Generator().manual_seed(seed + 30000 + int(round(q * 1000)) + width)
            else:
                tp, ty = p_all[t_ids], y_all[t_ids]
                gen = torch.Generator().manual_seed(seed + 30000 + int(round(q * 1000)) + width)

            for step in range(1, max_step + 1):
                batch = torch.randint(len(t_ids), (cfg["batch_size"],), generator=gen).to(device)
                if arm == "A":
                    z = net(tx[batch]).reshape(-1, 10)
                else:
                    z = net(tp[batch], ty[batch]).reshape(-1, 10)
                loss = F.cross_entropy(z, ty[batch].reshape(-1))
                if not torch.isfinite(loss):
                    raise FloatingPointError(f"Nonfinite loss arm={arm} seed={seed} w={width} q={q} step={step}")
                opt.zero_grad(set_to_none=True)
                loss.backward()
                opt.step()

                if step in ckpt_set:
                    if arm == "A":
                        preds, bits = eval_mlp(net, x_all, y_all, test_ids, device)
                    else:
                        preds, bits = eval_transformer(net, p_all, y_all, test_ids, device)
                    cs = summarize_cells(preds, bits, test_sums, test_cells)
                    for cid in range(4):
                        corr, n, mbits = cs[cid]
                        rows.append(
                            dict(
                                arm=arm,
                                seed=seed,
                                width=width,
                                mixture=q,
                                step=step,
                                cell_id=cid,
                                correct=corr,
                                n=n,
                                mean_bits=mbits,
                            )
                        )
        print(f"[Arm {arm}] seed={seed} width={width} done ({time.monotonic() - t0:.1f}s)", flush=True)

    out_dir.mkdir(parents=True, exist_ok=True)
    out_csv = out_dir / f"arm{arm}_seed{seed}.csv"
    with out_csv.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["arm", "seed", "width", "mixture", "step", "cell_id", "correct", "n", "mean_bits"])
        w.writeheader()
        w.writerows(rows)
    print(f"[Arm {arm}] seed={seed} WROTE {out_csv} ({len(rows)} rows, {time.monotonic() - t0:.1f}s)", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check-only", action="store_true")
    ap.add_argument("--arm", choices=["A", "B"])
    ap.add_argument("--seed", type=int)
    ap.add_argument("--out-dir", type=Path, default=Path("/tmp/tdc_exp35"))
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    args = ap.parse_args()
    if args.check_only:
        check_invariants()
        return
    if not args.arm or args.seed is None:
        raise SystemExit("pass --arm A|B and --seed <int>")
    run_arm_seed(args.arm, args.seed, args.out_dir, torch.device(args.device))


if __name__ == "__main__":
    main()
