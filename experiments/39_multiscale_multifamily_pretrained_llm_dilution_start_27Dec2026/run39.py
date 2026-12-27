#!/usr/bin/env python3
"""Experiment 39: Pre-registered multi-scale & multi-family pretrained-LLM validation
of the step-plus-token dilution law T*(B, alpha) = S0*L*B + T1/alpha on:
  - qwen05b:   Qwen/Qwen2.5-0.5B (494M)
  - qwen3b:    Qwen/Qwen2.5-3B (3.09B)
  - granite3b: ibm-granite/granite-3b-code-base (3.3B)

Zero-leakage split design:
  - Official GSM8K test (1,319 items) is deterministically permuted (seed 39000) into
    two disjoint halves: cal_test (659 items -> 64 chunks) and heldout_test (660 items -> 64 chunks).
  - --mode pilot evaluates ONLY cal_test (never loads/evaluates heldout_test).
  - --mode gated runs every trajectory to T_cap with ZERO early stopping and evaluates heldout_test.
  - Every cached .npz embeds a SHA-256 fingerprint verified against data_meta_<tag>.json.
"""
import argparse
import csv
import hashlib
import json
import pathlib
import time

import numpy as np
import torch
import torch.nn.functional as F
from datasets import load_dataset
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_REGISTRY = {
    "qwen05b": "Qwen/Qwen2.5-0.5B",
    "qwen3b": "Qwen/Qwen2.5-3B",
    "granite3b": "ibm-granite/granite-3b-code-base",
}
SEQ_LEN = 256
EVAL_CHUNKS = 64
SPLIT_SEED = 39000
CHECKPOINT_TOKENS = [
    0, 16384, 32768, 65536, 98304, 131072, 196608, 262144,
    393216, 524288, 786432, 1048576,
]


def sha256_texts(texts) -> str:
    h = hashlib.sha256()
    for t in texts:
        h.update(hashlib.sha256(t.encode("utf-8")).digest())
    return h.hexdigest()


def pack_tokens(texts, tok, seq_len=SEQ_LEN, max_chunks=None):
    eos = tok.eos_token_id
    if eos is None:
        eos = tok.pad_token_id if tok.pad_token_id is not None else 0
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


def get_checkpoints(t_cap: int, tokens_per_step: int):
    """Deduplicated checkpoint token schedule aligned to exact step multiples."""
    raw = [c for c in CHECKPOINT_TOKENS if c <= t_cap and (c == 0 or c % tokens_per_step == 0)]
    if t_cap not in raw:
        raw.append(t_cap)
    return sorted(set(raw))


def prepare_data(cache_dir: pathlib.Path, model_tag: str, include_heldout: bool):
    model_id = MODEL_REGISTRY[model_tag]
    data_file = cache_dir / f"packed_{model_tag}_L{SEQ_LEN}.npz"
    meta_file = cache_dir / f"data_meta_{model_tag}.json"

    tok = AutoTokenizer.from_pretrained(model_id)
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
            return d["train_tgt"], d["cal_test"], d["heldout_test"], d["train_dist"], meta
        return d["train_tgt"], d["cal_test"], None, d["train_dist"], meta

    gsm_tr = load_dataset("openai/gsm8k", "main", split="train")
    gsm_te = load_dataset("openai/gsm8k", "main", split="test")
    wiki = load_dataset("wikitext", "wikitext-2-raw-v1", split="train")

    def fmt_one(row):
        return f"Question: {row['question']}\nAnswer: {row['answer']}"

    train_texts = [fmt_one(gsm_tr[i]) for i in range(len(gsm_tr))]
    test_all = [fmt_one(gsm_te[i]) for i in range(len(gsm_te))]
    perm = np.random.default_rng(SPLIT_SEED).permutation(len(test_all))
    n_cal = len(test_all) // 2
    cal_texts = [test_all[int(i)] for i in perm[:n_cal]]
    heldout_texts = [test_all[int(i)] for i in perm[n_cal:]]

    tr_set = {hashlib.sha256(t.encode("utf-8")).hexdigest() for t in train_texts}
    cal_set = {hashlib.sha256(t.encode("utf-8")).hexdigest() for t in cal_texts}
    ho_set = {hashlib.sha256(t.encode("utf-8")).hexdigest() for t in heldout_texts}
    ov_tc = len(tr_set & cal_set)
    ov_th = len(tr_set & ho_set)
    ov_ch = len(cal_set & ho_set)
    assert ov_tc == 0 and ov_th == 0 and ov_ch == 0, f"Split overlap detected: {ov_tc}, {ov_th}, {ov_ch}"

    train_tgt = pack_tokens(train_texts, tok, SEQ_LEN)
    cal_test = pack_tokens(cal_texts, tok, SEQ_LEN, max_chunks=EVAL_CHUNKS)
    heldout_test = pack_tokens(heldout_texts, tok, SEQ_LEN, max_chunks=EVAL_CHUNKS)
    wiki_texts = [x["text"] for x in wiki if len(x["text"].strip()) > 40]
    train_dist = pack_tokens(wiki_texts, tok, SEQ_LEN)

    train_sha = sha256_texts(train_texts)
    cal_sha = sha256_texts(cal_texts)
    ho_sha = sha256_texts(heldout_texts)
    fp = hashlib.sha256(
        f"{model_id}|{vocab_size}|{SPLIT_SEED}|{train_sha}|{cal_sha}|{ho_sha}".encode("utf-8")
    ).hexdigest()

    cache_dir.mkdir(parents=True, exist_ok=True)
    np.savez(
        data_file,
        train_tgt=train_tgt,
        cal_test=cal_test,
        heldout_test=heldout_test,
        train_dist=train_dist,
        fingerprint=np.array(fp),
    )
    meta = {
        "model_tag": model_tag,
        "model_id": model_id,
        "vocab_size": vocab_size,
        "seq_len": SEQ_LEN,
        "split_seed": SPLIT_SEED,
        "n_train_items": len(train_texts),
        "n_cal_items": len(cal_texts),
        "n_heldout_items": len(heldout_texts),
        "overlap_train_cal": ov_tc,
        "overlap_train_heldout": ov_th,
        "overlap_cal_heldout": ov_ch,
        "train_sha256": train_sha,
        "cal_sha256": cal_sha,
        "heldout_sha256": ho_sha,
        "fingerprint": fp,
        "n_train_tgt_chunks": int(len(train_tgt)),
        "n_cal_chunks": int(len(cal_test)),
        "n_heldout_chunks": int(len(heldout_test)),
        "n_train_dist_chunks": int(len(train_dist)),
    }
    meta_file.write_text(json.dumps(meta, indent=2) + "\n")
    if include_heldout:
        return train_tgt, cal_test, heldout_test, train_dist, meta
    return train_tgt, cal_test, None, train_dist, meta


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


def run_one(model_tag: str, seed: int, B: int, arm: str, alpha: float, lr: float,
            t_cap: int, out_csv: pathlib.Path, train_tgt, eval_chunks, eval_col: str,
            train_dist, micro_batch: int = 8, grad_ckpt: bool = False):
    if out_csv.exists():
        print(f"SKIP existing {out_csv.name}", flush=True)
        return
    model_id = MODEL_REGISTRY[model_tag]
    t0 = time.time()
    torch.manual_seed(seed)
    np.random.seed(seed)
    device = torch.device("cuda")
    torch.cuda.reset_peak_memory_stats(device)

    model = AutoModelForCausalLM.from_pretrained(model_id, torch_dtype=torch.bfloat16).to(device)
    if grad_ckpt:
        model.gradient_checkpointing_enable()
    model.config.use_cache = False
    model.train()

    opt = torch.optim.AdamW(model.parameters(), lr=lr, betas=(0.9, 0.95), weight_decay=0.0)
    rng = np.random.default_rng(
        seed * 1000003 + B * 97 + int(round(alpha * 1000)) * 7 + (1 if arm == "masked" else 0)
    )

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

    def record(step, toks):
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
    del model, opt
    torch.cuda.empty_cache()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["prep", "pilot", "gated"], required=True)
    ap.add_argument("--model-tag", choices=list(MODEL_REGISTRY.keys()), required=True)
    ap.add_argument("--cache-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--lr", type=float, default=2e-5)
    ap.add_argument("--t-cap", type=int, default=1048576)
    ap.add_argument("--seeds", default="39101,39202,39303")
    ap.add_argument("--micro-batch", type=int, default=8)
    ap.add_argument("--grad-ckpt", action="store_true")
    args = ap.parse_args()

    cache_dir = pathlib.Path(args.cache_dir)
    out_dir = pathlib.Path(args.out_dir)
    include_heldout = args.mode == "gated"
    train_tgt, cal_test, heldout_test, train_dist, meta = prepare_data(
        cache_dir, args.model_tag, include_heldout=include_heldout
    )
    if args.mode == "prep":
        print("PREP_DONE", args.model_tag, meta["fingerprint"][:12], len(train_tgt), len(cal_test), len(train_dist))
        return

    if args.mode == "pilot":
        assert heldout_test is None, "Pilot mode must never load heldout_test!"
        jobs = [
            (SPLIT_SEED, 8, "none", 1.0, args.lr),
            (SPLIT_SEED, 128, "none", 1.0, args.lr),
            (SPLIT_SEED, 128, "masked", 0.125, args.lr),
            (SPLIT_SEED, 128, "text", 0.125, args.lr),
        ]
        for seed, B, arm, alpha, lr in jobs:
            fname = f"pilot_{args.model_tag}_s{seed}_B{B}_{arm}_a{alpha}_lr{lr:.0e}.csv"
            run_one(
                args.model_tag, seed, B, arm, alpha, lr, args.t_cap,
                out_dir / fname, train_tgt, cal_test, "cal_nll", train_dist,
                micro_batch=args.micro_batch, grad_ckpt=args.grad_ckpt,
            )
        return

    seeds = [int(x) for x in args.seeds.split(",") if x.strip()]
    assert SPLIT_SEED not in seeds, "Pilot seed must never appear in gated seeds!"
    Bs = [8, 32, 128]
    cells = [
        ("none", 1.0),
        ("masked", 0.50), ("masked", 0.25), ("masked", 0.125),
        ("text", 0.50), ("text", 0.25), ("text", 0.125),
    ]
    all_jobs = [(s, B, arm, alpha) for s in seeds for B in Bs for (arm, alpha) in cells]
    print(f"Gated {args.model_tag}: {len(all_jobs)} runs (lr={args.lr}, T_cap={args.t_cap})", flush=True)
    for seed, B, arm, alpha in all_jobs:
        fname = f"run_{args.model_tag}_s{seed}_B{B}_{arm}_a{alpha}.csv"
        run_one(
            args.model_tag, seed, B, arm, alpha, args.lr, args.t_cap,
            out_dir / fname, train_tgt, heldout_test, "test_nll", train_dist,
            micro_batch=args.micro_batch, grad_ckpt=args.grad_ckpt,
        )


if __name__ == "__main__":
    main()
