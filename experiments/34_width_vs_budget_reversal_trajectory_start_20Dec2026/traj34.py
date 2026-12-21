#!/usr/bin/env python3
"""Exp 34: dense training-step trajectories of the archive-03 reversal, exact replay, extended to 30,000 updates."""
import json, sys, time
from multiprocessing import Pool
from pathlib import Path
import numpy as np, torch
from torch.nn import functional as F
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'frozen_src'))
import run  # archive 03 frozen run.py, unchanged
C = json.loads((HERE / 'frozen_src' / 'config.json').read_text())
STEPS = [10, 20, 30, 50, 75, 100, 150, 200, 300, 450, 650, 1000, 1500, 2000, 3000, 4500, 6500, 10000, 15000, 20000, 30000]
WIDTHS = C['train_widths'] + C['heldout_widths']
QS = [0.1, 0.9]
ARCH = Path(sys.argv[1])  # archive 03 expt_v1/results
OUT = HERE / 'runs'; OUT.mkdir(exist_ok=True)

def job(args):
    seed, width = args
    torch.set_num_threads(1); torch.use_deterministic_algorithms(True)
    a, b, k, answers, pools, splits = run.dataset(C)
    xd = np.concatenate([run.digits_of(a, 3), run.digits_of(b, 3)], 1)
    x = F.one_hot(torch.from_numpy(xd).long(), 10).float().reshape(-1, 60)
    y = torch.from_numpy(run.digits_of(a + b, 4)).long()
    torch.manual_seed(seed); net = run.model(dict(hidden_width=width))
    run.advance(net, x, y, run.training_ids(C, pools, seed, .5), C, torch.Generator().manual_seed(seed + 20000), C['warmup_steps'])
    init = {n: v.clone() for n, v in net.state_dict().items()}
    res = {'repro': []}
    for q in QS:
        ids = run.training_ids(C, pools, seed, q)
        net.load_state_dict(init)
        opt = torch.optim.AdamW(net.parameters(), lr=C['learning_rate'], weight_decay=C['weight_decay'])
        g = torch.Generator().manual_seed(seed + 10000)
        tx, ty = x[ids], y[ids]
        rec = []
        for step in range(1, max(STEPS) + 1):
            batch = torch.randint(len(tx), (C['batch_size'],), generator=g)
            loss = F.cross_entropy(net(tx[batch]).reshape(-1, 10), ty[batch].reshape(-1))
            opt.zero_grad(set_to_none=True); loss.backward(); opt.step()
            if step in STEPS:
                pred, bits = run.evaluate(net, x, y, splits['test'])
                rec.append((step, pred.copy(), bits.copy()))
                if step in C['checkpoints']:
                    z = np.load(ARCH / f'test_{seed}_{width}_{q:.2f}_{step}.npz')
                    res['repro'].append(dict(seed=seed, width=width, q=q, step=step,
                        pred_mismatch=int((pred != z['prediction']).sum()),
                        max_bits_diff=float(np.abs(bits - z['bits']).max()),
                        item_ids_equal=bool(np.array_equal(splits['test'], z['item_id']))))
        for step, pred, bits in rec:
            np.savez_compressed(OUT / f'test_{seed}_{width}_{q:.2f}_{step}.npz', item_id=splits['test'], prediction=pred, bits=bits, carry=k[splits['test']], target=(a + b)[splits['test']])
    return res

if __name__ == '__main__':
    t = time.time()
    jobs = [(s, w) for s in C['seeds'] for w in WIDTHS]
    with Pool(7) as p:
        out = p.map(job, jobs)
    repro = [r for o in out for r in o['repro']]
    summ = dict(cells_checked=len(repro), pred_mismatch_total=sum(r['pred_mismatch'] for r in repro),
                max_bits_diff=max(r['max_bits_diff'] for r in repro), item_ids_equal=all(r['item_ids_equal'] for r in repro),
                torch=torch.__version__, numpy=np.__version__, elapsed_s=time.time() - t, steps=STEPS, per_cell=repro)
    summ['REPRO_PASS'] = summ['pred_mismatch_total'] == 0 and summ['max_bits_diff'] <= 1e-6 and summ['item_ids_equal'] and len(repro) == 240
    (HERE / 'repro_check.json').write_text(json.dumps(summ, indent=1))
    print({k: v for k, v in summ.items() if k != 'per_cell'})
