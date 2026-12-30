#!/usr/bin/env python3
"""Experiment 42: Pre-registered batch-scaled LR follow-up of Exp 41 G4b on SmolLM2-360M MMLU.
lr(B) = lr_star * sqrt(B/32) after a cal_val-only pilot. Same packing/eval protocol as Exp 41
except SPLIT_SEED=42000, no text arm, and batch-dependent LR.

Zero-leakage split design (cais/mmlu + Salesforce/wikitext):
  - train_tgt:    cais/mmlu 'all' auxiliary_train (deduplicated against validation and test).
  - cal_val:      cais/mmlu 'all' validation (1,531 items -> 64 packed 256-tok chunks; PILOT ONLY).
  - heldout_test: cais/mmlu 'all' test (14,042 items, deterministically permuted with SPLIT_SEED=42000
                  -> 128 packed 256-tok chunks = 32,640 next-token predictions/checkpoint; GATED ONLY).
  - train_dist:   Salesforce/wikitext wikitext-2-raw-v1 train (lines with len(strip) > 40).
  - --mode pilot NEVER loads or evaluates heldout_test.
  - --mode gated executes every trajectory to T_cap with ZERO early stopping.
  - Every cached .npz embeds a SHA-256 fingerprint verified against data_meta_<tag>.json.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import pathlib
import time

import numpy as np
import torch
import torch.nn.functional as F
from datasets import load_dataset
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_REGISTRY = {
    "smollm2_360m": "HuggingFaceTB/SmolLM2-360M",
}
SEQ_LEN = 256
CAL_CHUNKS = 64
HELDOUT_CHUNKS = 128
SPLIT_SEED = 42000
PILOT_SEED = 42000
B_REF = 32
PILOT_T_CAP = 131072
CHOICE_LETTERS = ("A", "B", "C", "D")
CHECKPOINT_TOKENS = [
    0, 2048, 4096, 8192, 16384, 32768, 65536, 98304, 131072, 196608, 262144, 393216, 524288,
]


def sha256_texts(texts: list[str]) -> str:
    h = hashlib.sha256()
    for t in texts:
        h.update(hashlib.sha256(t.encode("utf-8")).digest())
    return h.hexdigest()


def fmt_mmlu(row: dict) -> str:
    ch = row["choices"]
    ans_idx = int(row["answer"])
    lines = [f"Question: {row['question'].strip()}"]
    for letter, opt in zip(CHOICE_LETTERS, ch):
        lines.append(f"{letter}. {str(opt).strip()}")
    lines.append(f"Answer: {CHOICE_LETTERS[ans_idx]}")
    return "\n".join(lines)


def pack_tokens(texts: list[str], tok, seq_len: int = SEQ_LEN, max_chunks: int | None = None) -> np.ndarray:
    eos = tok.eos_token_id
    if eos is None:
        eos = tok.pad_token_id if tok.pad_token_id is not None else 0
    buf: list[int] = []
    chunks: list[list[int]] = []
    for s in texts:
        ids = tok.encode(s, add_special_tokens=False)
        buf.extend(ids)
        buf.append(eos)
        while len(buf) >= seq_len:
            chunks.append(buf[:seq_len])
            buf = buf[seq_len:]
            if max_chunks is not None and len(chunks) >= max_chunks:
                return np.asarray(chunks, dtype=np.int32)
    return np.asarray(chunks, dtype=np.int32)


def get_checkpoints(t_cap: int, tokens_per_step: int) -> list[int]:
    """Deduplicated checkpoint token schedule aligned to exact step multiples."""
    raw = [c for c in CHECKPOINT_TOKENS if c <= t_cap and (c == 0 or c % tokens_per_step == 0)]
    if t_cap not in raw:
        raw.append(t_cap)
    return sorted(set(raw))


def prepare_data(cache_dir: pathlib.Path, model_tag: str, include_heldout: bool, hf_cache: str | None = None):
    model_id = MODEL_REGISTRY[model_tag]
    data_file = cache_dir / f"packed_{model_tag}_mmlu_L{SEQ_LEN}.npz"
    meta_file = cache_dir / f"data_meta_{model_tag}.json"

    tok_kwargs = {"cache_dir": hf_cache} if hf_cache else {}
    tok = AutoTokenizer.from_pretrained(model_id, **tok_kwargs)
    vocab_size = int(len(tok))

    if data_file.exists() and meta_file.exists():
        meta = json.loads(meta_file.read_text())
        d = np.load(data_file, allow_pickle=False)
        fp = str(d["fingerprint"].item())
        assert meta["model_id"] == model_id, f"Cache model mismatch: {meta['model_id']} != {model_id}"
        assert meta["vocab_size"] == vocab_size, f"Cache vocab mismatch: {meta['vocab_size']} != {vocab_size}"
        assert meta["split_seed"] == SPLIT_SEED, "Cache split_seed mismatch"
        assert meta["fingerprint"] == fp, "Cache fingerprint mismatch"
        assert meta["overlap_train_cal"] == 0 and meta["overlap_train_heldout"] == 0 and meta["overlap_cal_heldout"] == 0
        if include_heldout:
            return d["train_tgt"], d["cal_val"], d["heldout_test"], d["train_dist"], meta
        return d["train_tgt"], d["cal_val"], None, d["train_dist"], meta

    mmlu_tr = load_dataset("cais/mmlu", "all", split="auxiliary_train")
    mmlu_val = load_dataset("cais/mmlu", "all", split="validation")
    mmlu_te = load_dataset("cais/mmlu", "all", split="test")
    wiki = load_dataset("Salesforce/wikitext", "wikitext-2-raw-v1", split="train", cache_dir=hf_cache)

    val_raw = [fmt_mmlu(mmlu_val[i]) for i in range(len(mmlu_val))]
    te_raw = [fmt_mmlu(mmlu_te[i]) for i in range(len(mmlu_te))]
    rng = np.random.default_rng(SPLIT_SEED)
    val_perm = [val_raw[int(i)] for i in rng.permutation(len(val_raw))]
    te_perm = [te_raw[int(i)] for i in rng.permutation(len(te_raw))]

    val_set = {hashlib.sha256(t.encode("utf-8")).hexdigest() for t in val_perm}
    te_set = {hashlib.sha256(t.encode("utf-8")).hexdigest() for t in te_perm}
    # Remove any exact-string collision from test against validation (deterministic hygiene)
    te_clean = [t for t in te_perm if hashlib.sha256(t.encode("utf-8")).hexdigest() not in val_set]
    te_clean_set = {hashlib.sha256(t.encode("utf-8")).hexdigest() for t in te_clean}
    forbidden = val_set | te_clean_set

    # Filter auxiliary_train against validation & test; cap at 25,000 items (~30k chunks, plenty for 524K tokens)
    tr_perm_idx = rng.permutation(len(mmlu_tr))
    tr_clean: list[str] = []
    n_removed_overlap = 0
    for idx in tr_perm_idx:
        s = fmt_mmlu(mmlu_tr[int(idx)])
        h = hashlib.sha256(s.encode("utf-8")).hexdigest()
        if h in forbidden:
            n_removed_overlap += 1
            continue
        tr_clean.append(s)
        if len(tr_clean) >= 25_000:
            break

    tr_set = {hashlib.sha256(t.encode("utf-8")).hexdigest() for t in tr_clean}
    ov_tc = len(tr_set & val_set)
    ov_th = len(tr_set & te_clean_set)
    ov_ch = len(val_set & te_clean_set)
    assert ov_tc == 0 and ov_th == 0 and ov_ch == 0, f"Overlap detected: {ov_tc}, {ov_th}, {ov_ch}"

    train_tgt = pack_tokens(tr_clean, tok, SEQ_LEN)
    cal_val = pack_tokens(val_perm, tok, SEQ_LEN, max_chunks=CAL_CHUNKS)
    heldout_test = pack_tokens(te_clean, tok, SEQ_LEN, max_chunks=HELDOUT_CHUNKS)
    assert len(cal_val) == CAL_CHUNKS, f"Insufficient cal_val chunks: {len(cal_val)}"
    assert len(heldout_test) == HELDOUT_CHUNKS, f"Insufficient heldout_test chunks: {len(heldout_test)}"

    wiki_texts = [x["text"] for x in wiki if len(x["text"].strip()) > 40]
    train_dist = pack_tokens(wiki_texts, tok, SEQ_LEN)

    train_sha = sha256_texts(tr_clean)
    cal_sha = sha256_texts(val_perm)
    ho_sha = sha256_texts(te_clean)
    fp = hashlib.sha256(
        f"{model_id}|{vocab_size}|{SPLIT_SEED}|{train_sha}|{cal_sha}|{ho_sha}".encode("utf-8")
    ).hexdigest()

    cache_dir.mkdir(parents=True, exist_ok=True)
    np.savez(
        data_file,
        train_tgt=train_tgt,
        cal_val=cal_val,
        heldout_test=heldout_test,
        train_dist=train_dist,
        fingerprint=np.array(fp),
    )
    meta = {
        "model_tag": model_tag,
        "model_id": model_id,
        "domain": "cais/mmlu (all 57 subjects)",
        "distractor": "Salesforce/wikitext (wikitext-2-raw-v1, train, len>40)",
        "vocab_size": vocab_size,
        "seq_len": SEQ_LEN,
        "split_seed": SPLIT_SEED,
        "n_train_items": len(tr_clean),
        "n_train_removed_exact_overlap": n_removed_overlap,
        "n_cal_items": len(val_perm),
        "n_heldout_items": len(te_clean),
        "overlap_train_cal": ov_tc,
        "overlap_train_heldout": ov_th,
        "overlap_cal_heldout": ov_ch,
        "train_sha256": train_sha,
        "cal_sha256": cal_sha,
        "heldout_sha256": ho_sha,
        "fingerprint": fp,
        "n_train_tgt_chunks": int(len(train_tgt)),
        "n_cal_chunks": int(len(cal_val)),
        "n_heldout_chunks": int(len(heldout_test)),
        "n_heldout_next_tok_preds": int(len(heldout_test) * (SEQ_LEN - 1)),
        "n_train_dist_chunks": int(len(train_dist)),
    }
    meta_file.write_text(json.dumps(meta, indent=2) + "\n")
    if include_heldout:
        return train_tgt, cal_val, heldout_test, train_dist, meta
    return train_tgt, cal_val, None, train_dist, meta


@torch.no_grad()
def eval_nll(model, chunks: np.ndarray, device: torch.device, batch_size: int = 16) -> float:
    model.eval()
    total_loss = 0.0
    total_toks = 0
    for i in range(0, len(chunks), batch_size):
        x = torch.from_numpy(chunks[i : i + batch_size]).long().to(device)
        with torch.amp.autocast("cuda", dtype=torch.bfloat16):
            out = model(input_ids=x)
            logits = out.logits[:, :-1, :].contiguous()
            labels = x[:, 1:].contiguous()
            loss = F.cross_entropy(logits.view(-1, logits.size(-1)), labels.view(-1), reduction="sum")
        total_loss += float(loss.item())
        total_toks += int(labels.numel())
    model.train()
    return total_loss / total_toks


def run_one(model, init_state: dict, model_tag: str, seed: int, B: int, arm: str, alpha: float, lr: float,
            t_cap: int, out_csv: pathlib.Path, train_tgt: np.ndarray, eval_chunks: np.ndarray, eval_col: str,
            train_dist: np.ndarray, device: torch.device, micro_batch: int = 8) -> None:
    if out_csv.exists():
        print(f"SKIP existing {out_csv.name}", flush=True)
        return
    t0 = time.time()
    torch.manual_seed(seed)
    np.random.seed(seed)
    torch.cuda.reset_peak_memory_stats(device)

    model.load_state_dict(init_state, strict=True)
    model.train()

    opt = torch.optim.AdamW(model.parameters(), lr=lr, betas=(0.9, 0.95), weight_decay=0.0)
    rng = np.random.default_rng(
        seed * 1000003 + B * 97 + int(round(alpha * 1000)) * 7 + (1 if arm == "masked" else 0)
    )
    assert arm in ("none", "masked"), f"Exp 42 has no text arm, got {arm}"

    tokens_per_step = B * SEQ_LEN
    assert t_cap % tokens_per_step == 0, f"t_cap={t_cap} not divisible by tokens_per_step={tokens_per_step}"
    n_steps = t_cap // tokens_per_step
    k_tgt = int(round(B * alpha))
    assert k_tgt >= 1 and k_tgt <= B and abs(k_tgt - B * alpha) < 1e-9, f"Non-integer k_tgt for B={B}, alpha={alpha}"
    eff_mb = min(micro_batch, B)
    assert B % eff_mb == 0
    n_micro = B // eff_mb

    ckpts = get_checkpoints(t_cap, tokens_per_step)
    ckpt_set = set(ckpts)
    rows = []

    def record(step: int, toks: int) -> None:
        nll = eval_nll(model, eval_chunks, device)
        rows.append({
            "model_tag": model_tag, "seed": seed, "B": B, "arm": arm, "alpha": alpha, "lr": lr,
            "step": step, "tokens": toks, eval_col: round(nll, 6),
            "wall_s": round(time.time() - t0, 2),
            "peak_vram_mb": round(torch.cuda.max_memory_allocated(device) / (1024 * 1024), 1),
        })

    if 0 in ckpt_set:
        record(0, 0)

    for step in range(1, n_steps + 1):
        tgt_idx = rng.integers(0, len(train_tgt), size=k_tgt)
        tgt_seqs = train_tgt[tgt_idx]
        is_tgt = np.zeros(B, dtype=np.bool_)
        is_tgt[:k_tgt] = True
        if k_tgt < B:
            dist_idx = rng.integers(0, len(train_dist), size=B - k_tgt)
            batch_x = np.concatenate([tgt_seqs, train_dist[dist_idx]], axis=0)
        else:
            batch_x = tgt_seqs

        perm = rng.permutation(B)
        batch_x = batch_x[perm]
        is_tgt = is_tgt[perm]

        opt.zero_grad(set_to_none=True)
        for m in range(n_micro):
            sl = slice(m * eff_mb, (m + 1) * eff_mb)
            x = torch.from_numpy(batch_x[sl]).long().to(device)
            labels = x[:, 1:].clone()
            if arm == "masked":
                mask_rows = ~is_tgt[sl]
                if np.any(mask_rows):
                    labels[torch.from_numpy(mask_rows).to(device)] = -100
                if (labels == -100).all():
                    continue
            with torch.amp.autocast("cuda", dtype=torch.bfloat16):
                logits = model(input_ids=x).logits[:, :-1, :].contiguous()
                loss = F.cross_entropy(
                    logits.view(-1, logits.size(-1)),
                    labels.view(-1),
                    ignore_index=-100,
                    reduction="sum",
                ) / float(B * (SEQ_LEN - 1))
            loss.backward()

        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()

        toks = step * tokens_per_step
        if toks in ckpt_set:
            record(step, toks)

    out_csv.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_csv.with_suffix(".tmp")
    with tmp.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    tmp.replace(out_csv)
    print(
        f"DONE {out_csv.name} ({rows[-1]['wall_s']}s, peak {rows[-1]['peak_vram_mb']} MiB, "
        f"{eval_col}={rows[0][eval_col]:.4f}->{rows[-1][eval_col]:.4f})",
        flush=True,
    )
    del opt
    torch.cuda.empty_cache()


def lr_of_batch(lr_star: float, B: int) -> float:
    return float(lr_star) * math.sqrt(float(B) / float(B_REF))


def select_lr_star(pilot_dir: pathlib.Path, model_tag: str) -> dict:
    rows = []
    for lr in (3e-5, 1e-4, 3e-4):
        fname = f"pilot_{model_tag}_s{PILOT_SEED}_B32_none_a1.0_lr{lr:.0e}.csv"
        fp = pilot_dir / fname
        assert fp.exists(), f"Missing pilot CSV: {fp}"
        recs = list(csv.DictReader(fp.open()))
        cal0 = float(recs[0]["cal_nll"])
        calT = float(recs[-1]["cal_nll"])
        eligible = math.isfinite(calT) and calT < cal0
        rows.append({"lr": lr, "cal_nll_0": cal0, "cal_nll_final": calT, "eligible": eligible, "file": fname})
    eligible = [r for r in rows if r["eligible"]]
    if not eligible:
        out = {"lr_star": None, "abort": True, "reason": "no eligible pilot LR", "candidates": rows}
    else:
        best = sorted(eligible, key=lambda r: (r["cal_nll_final"], r["lr"]))[0]
        out = {"lr_star": best["lr"], "abort": False, "selected": best, "candidates": rows}
    (pilot_dir / "lr_star.json").write_text(json.dumps(out, indent=2) + "\n")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["prep", "pilot", "select", "gated"], required=True)
    ap.add_argument("--model-tag", choices=list(MODEL_REGISTRY.keys()), default="smollm2_360m")
    ap.add_argument("--cache-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--hf-cache", default=None)
    ap.add_argument("--lr-star", type=float, default=None)
    ap.add_argument("--t-cap", type=int, default=524288)
    ap.add_argument("--seeds", default="42101,42102,42103,42104,42105")
    ap.add_argument("--micro-batch", type=int, default=4)
    ap.add_argument("--grad-ckpt", action="store_true")
    ap.add_argument("--shard-id", type=int, default=0)
    ap.add_argument("--n-shards", type=int, default=1)
    args = ap.parse_args()

    cache_dir = pathlib.Path(args.cache_dir)
    out_dir = pathlib.Path(args.out_dir)
    include_heldout = args.mode == "gated"
    train_tgt, cal_val, heldout_test, train_dist, meta = prepare_data(
        cache_dir, args.model_tag, include_heldout=include_heldout, hf_cache=args.hf_cache
    )
    if args.mode == "prep":
        print("PREP_DONE", args.model_tag, meta["fingerprint"][:12], len(train_tgt), len(cal_val), len(train_dist))
        return
    if args.mode == "select":
        sel = select_lr_star(out_dir, args.model_tag)
        print("LR_STAR", json.dumps(sel))
        if sel["abort"]:
            raise SystemExit(2)
        return

    device = torch.device("cuda")
    model_id = MODEL_REGISTRY[args.model_tag]
    m_kwargs = {"torch_dtype": torch.bfloat16}
    if args.hf_cache:
        m_kwargs["cache_dir"] = args.hf_cache
    model = AutoModelForCausalLM.from_pretrained(model_id, **m_kwargs).to(device)
    if args.grad_ckpt:
        model.gradient_checkpointing_enable()
    model.config.use_cache = False
    init_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}

    if args.mode == "pilot":
        assert heldout_test is None, "Pilot mode must never load heldout_test!"
        jobs = [(lr, 32, "none", 1.0) for lr in (3e-5, 1e-4, 3e-4)]
        jobs = [j for i, j in enumerate(jobs) if i % args.n_shards == args.shard_id]
        for lr, B, arm, alpha in jobs:
            fname = f"pilot_{args.model_tag}_s{PILOT_SEED}_B{B}_{arm}_a{alpha}_lr{lr:.0e}.csv"
            run_one(
                model, init_state, args.model_tag, PILOT_SEED, B, arm, alpha, lr, PILOT_T_CAP,
                out_dir / fname, train_tgt, cal_val, "cal_nll", train_dist,
                device=device, micro_batch=args.micro_batch,
            )
        return

    assert args.lr_star is not None and args.lr_star > 0, "Gated mode requires --lr-star from the frozen pilot rule"
    seeds = [int(x) for x in args.seeds.split(",") if x.strip()]
    assert PILOT_SEED not in seeds, "Pilot seed must never appear in gated seeds!"
    assert set(seeds).isdisjoint({41000, 41101, 41102, 41103, 41104, 41105, 41401, 41402, 41403, 41404, 41405})
    Bs = [8, 32, 128]
    cells = [("none", 1.0), ("masked", 0.50), ("masked", 0.25), ("masked", 0.125)]
    all_jobs = [(s, B, arm, alpha) for s in seeds for B in Bs for (arm, alpha) in cells]
    all_jobs = [j for i, j in enumerate(all_jobs) if i % args.n_shards == args.shard_id]
    print(f"Gated {args.model_tag}: shard {args.shard_id}/{args.n_shards} {len(all_jobs)} runs (lr_star={args.lr_star}, T_cap={args.t_cap})", flush=True)
    for seed, B, arm, alpha in all_jobs:
        lr = lr_of_batch(args.lr_star, B)
        fname = f"run_{args.model_tag}_s{seed}_B{B}_{arm}_a{alpha}.csv"
        run_one(
            model, init_state, args.model_tag, seed, B, arm, alpha, lr, args.t_cap,
            out_dir / fname, train_tgt, heldout_test, "test_nll", train_dist,
            device=device, micro_batch=args.micro_batch,
        )


if __name__ == "__main__":
    main()
