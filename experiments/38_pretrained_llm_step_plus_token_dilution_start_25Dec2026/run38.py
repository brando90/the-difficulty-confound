#!/usr/bin/env python3
"""Experiment 38: Pre-registered real-pretrained-LLM validation of the step-plus-token
dilution law T*(B, alpha) = S0*L*B + T1/alpha on Qwen2.5-0.5B (GSM8K target vs WikiText
and zero-gradient masked distractors).
"""
import argparse
import csv
import json
import math
import os
import pathlib
import time

import numpy as np
import torch
import torch.nn.functional as F
from datasets import load_dataset
from transformers import AutoModelForCausalLM, AutoTokenizer

SEQ_LEN = 256
MICRO_BATCH = 2
EVAL_CHUNKS = 128
CHECKPOINT_TOKENS = [
    0, 8192, 16384, 32768, 49152, 65536, 98304, 131072, 196608, 262144,
    393216, 524288,
]


def pack_tokens(texts, tok, seq_len=SEQ_LEN, max_chunks=None):
    eos = tok.eos_token_id
    buf = []
    chunks = []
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


def prepare_data(cache_dir: pathlib.Path, model_id: str):
    data_file = cache_dir / "packed_gsm8k_wikitext_L256.npz"
    if data_file.exists():
        d = np.load(data_file)
        return d["train_tgt"], d["val_tgt"], d["test_tgt"], d["train_dist"]

    tok = AutoTokenizer.from_pretrained(model_id)
    gsm_tr = load_dataset("openai/gsm8k", "main", split="train")
    gsm_te = load_dataset("openai/gsm8k", "main", split="test")
    wiki = load_dataset("wikitext", "wikitext-2-raw-v1", split="train")

    def fmt(ds, lo, hi):
        return [f"Question: {ds[i]['question']}\nAnswer: {ds[i]['answer']}" for i in range(lo, hi)]

    # Strictly disjoint splits: train=[0..6472], val=[6473..7472], test=official test (1319)
    train_tgt = pack_tokens(fmt(gsm_tr, 0, 6473), tok, SEQ_LEN)
    val_tgt = pack_tokens(fmt(gsm_tr, 6473, len(gsm_tr)), tok, SEQ_LEN, max_chunks=EVAL_CHUNKS)
    test_tgt = pack_tokens(fmt(gsm_te, 0, len(gsm_te)), tok, SEQ_LEN, max_chunks=EVAL_CHUNKS)
    wiki_texts = [x["text"] for x in wiki if len(x["text"].strip()) > 40]
    train_dist = pack_tokens(wiki_texts, tok, SEQ_LEN)

    cache_dir.mkdir(parents=True, exist_ok=True)
    np.savez(
        data_file,
        train_tgt=train_tgt,
        val_tgt=val_tgt,
        test_tgt=test_tgt,
        train_dist=train_dist,
    )
    meta = {
        "model_id": model_id,
        "seq_len": SEQ_LEN,
        "n_train_tgt_chunks": int(len(train_tgt)),
        "n_val_tgt_chunks": int(len(val_tgt)),
        "n_test_tgt_chunks": int(len(test_tgt)),
        "n_train_dist_chunks": int(len(train_dist)),
    }
    (cache_dir / "data_meta.json").write_text(json.dumps(meta, indent=2) + "\n")
    return train_tgt, val_tgt, test_tgt, train_dist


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


def run_one(model_id: str, seed: int, B: int, arm: str, alpha: float, lr: float,
            t_cap: int, out_csv: pathlib.Path, train_tgt, val_tgt, test_tgt, train_dist,
            early_stop_nll: float = 0.68):
    if out_csv.exists():
        print(f"SKIP existing {out_csv.name}", flush=True)
        return
    t0 = time.time()
    torch.manual_seed(seed)
    np.random.seed(seed)
    device = torch.device("cuda")
    torch.cuda.reset_peak_memory_stats(device)

    model = AutoModelForCausalLM.from_pretrained(model_id, torch_dtype=torch.bfloat16).to(device)
    model.gradient_checkpointing_enable()
    model.config.use_cache = False
    model.train()

    opt = torch.optim.AdamW(model.parameters(), lr=lr, betas=(0.9, 0.95), weight_decay=0.0)
    rng = np.random.default_rng(seed * 1000003 + B * 97 + int(round(alpha * 1000)) * 7 + (1 if arm == "masked" else 0))

    tokens_per_step = B * SEQ_LEN
    n_steps = t_cap // tokens_per_step
    k_tgt = int(round(B * alpha))
    assert k_tgt >= 1 and k_tgt <= B, f"Invalid k_tgt={k_tgt} for B={B}, alpha={alpha}"
    assert B % MICRO_BATCH == 0
    n_micro = B // MICRO_BATCH

    ckpts = sorted(set([c for c in CHECKPOINT_TOKENS if c <= t_cap] + [t_cap]))
    ckpt_idx = 0
    rows = []

    def record(step, toks):
        val_n = eval_nll(model, val_tgt, device)
        test_n = eval_nll(model, test_tgt, device)
        rows.append({
            "seed": seed, "B": B, "arm": arm, "alpha": alpha, "lr": lr,
            "step": step, "tokens": toks,
            "val_nll": round(val_n, 6), "test_nll": round(test_n, 6),
            "wall_s": round(time.time() - t0, 2),
            "peak_vram_mb": round(torch.cuda.max_memory_allocated(device) / (1024 * 1024), 1),
        })

    if ckpts[0] == 0:
        record(0, 0)
        ckpt_idx = 1

    for step in range(1, n_steps + 1):
        # Sample exact k_tgt target sequences and (B - k_tgt) distractor/masked sequences
        tgt_idx = rng.integers(0, len(train_tgt), size=k_tgt)
        tgt_seqs = train_tgt[tgt_idx]
        is_tgt = np.zeros(B, dtype=np.bool_)
        is_tgt[:k_tgt] = True
        if k_tgt < B:
            if arm == "text":
                dist_idx = rng.integers(0, len(train_dist), size=B - k_tgt)
                batch_x = np.concatenate([tgt_seqs, train_dist[dist_idx]], axis=0)
            else:  # masked: zero-gradient dummy sequences
                dist_idx = rng.integers(0, len(train_dist), size=B - k_tgt)
                batch_x = np.concatenate([tgt_seqs, train_dist[dist_idx]], axis=0)
        else:
            batch_x = tgt_seqs

        perm = rng.permutation(B)
        batch_x = batch_x[perm]
        is_tgt = is_tgt[perm]

        opt.zero_grad(set_to_none=True)
        for m in range(n_micro):
            sl = slice(m * MICRO_BATCH, (m + 1) * MICRO_BATCH)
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
                # Exact 1 / (B * (SEQ_LEN - 1)) normalization so every unmasked token
                # has identical gradient weight across none, text, and masked arms!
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
        while ckpt_idx < len(ckpts) and toks >= ckpts[ckpt_idx]:
            record(step, toks)
            ckpt_idx += 1
        if early_stop_nll is not None and rows[-1]["val_nll"] < early_stop_nll and rows[-1]["test_nll"] < early_stop_nll:
            break

    out_csv.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_csv.with_suffix(".tmp")
    with tmp.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    tmp.replace(out_csv)
    print(f"DONE {out_csv.name} ({rows[-1]['wall_s']}s, peak {rows[-1]['peak_vram_mb']} MiB, "
          f"val={rows[0]['val_nll']:.4f}->{rows[-1]['val_nll']:.4f})", flush=True)
    del model, opt
    torch.cuda.empty_cache()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["prep", "pilot", "shard"], required=True)
    ap.add_argument("--model-id", default="Qwen/Qwen2.5-0.5B")
    ap.add_argument("--cache-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--lr", type=float, default=2e-5)
    ap.add_argument("--t-cap", type=int, default=1048576)
    ap.add_argument("--shard-id", type=int, default=0)
    ap.add_argument("--num-shards", type=int, default=8)
    args = ap.parse_args()

    cache_dir = pathlib.Path(args.cache_dir)
    out_dir = pathlib.Path(args.out_dir)
    train_tgt, val_tgt, test_tgt, train_dist = prepare_data(cache_dir, args.model_id)
    if args.mode == "prep":
        print("PREP_DONE", len(train_tgt), len(val_tgt), len(test_tgt), len(train_dist))
        return

    if args.mode == "pilot":
        jobs = [
            (38000, 8, "none", 1.0, 2e-5),
            (38000, 64, "none", 1.0, 2e-5),
            (38000, 64, "masked", 0.125, 2e-5),
            (38000, 8, "none", 1.0, 5e-5),
            (38000, 64, "none", 1.0, 5e-5),
        ]
        for seed, B, arm, alpha, lr in jobs:
            fname = f"pilot_s{seed}_B{B}_{arm}_a{alpha}_lr{lr:.0e}.csv"
            run_one(args.model_id, seed, B, arm, alpha, lr, args.t_cap,
                    out_dir / fname, train_tgt, val_tgt, test_tgt, train_dist)
        return

    # Full 63-run gated grid: 3 fresh seeds x 3 batch sizes x 7 (arm, alpha) cells
    seeds = [38101, 38202, 38303]
    Bs = [8, 32, 64]
    cells = [
        ("none", 1.0),
        ("text", 0.50), ("text", 0.25), ("text", 0.125),
        ("masked", 0.50), ("masked", 0.25), ("masked", 0.125),
    ]
    all_jobs = [(s, B, arm, alpha) for s in seeds for B in Bs for (arm, alpha) in cells]
    my_jobs = [j for idx, j in enumerate(all_jobs) if idx % args.num_shards == args.shard_id]
    print(f"Shard {args.shard_id}/{args.num_shards}: {len(my_jobs)}/{len(all_jobs)} runs", flush=True)
    for seed, B, arm, alpha in my_jobs:
        fname = f"run_s{seed}_B{B}_{arm}_a{alpha}.csv"
        run_one(args.model_id, seed, B, arm, alpha, args.lr, args.t_cap,
                out_dir / fname, train_tgt, val_tgt, test_tgt, train_dist)


if __name__ == "__main__":
    main()
