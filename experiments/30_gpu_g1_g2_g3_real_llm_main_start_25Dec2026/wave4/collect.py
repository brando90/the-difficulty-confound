"""Run with Sherlock's frozen Python from tdc_gpu via stdin. No training or scoring.

Reads current main-tier DONE receipts. Exports the delta from the original archive
and just the ordered public document IDs (no text). Writes only to a fresh private
scratch directory. Use sherlockctl get on the printed paths, then remove those files.
"""
from datetime import datetime, timezone
from hashlib import sha256
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile

root = Path.cwd()
repo = root / 'the-difficulty-confound'
sys.path.insert(0, str(repo / 'experiments/gpu/common'))
import runs

os.umask(0o077)
out = root / 'runs'
rev = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=repo, text=True).strip()
assert rev == 'a119c5d9d1bb18ec7b1f36d9928a9464486e80fd'
assert not subprocess.check_output(['git', 'status', '--porcelain'], cwd=repo)
manifest = (root / 'data/v1/manifest.json').read_bytes()
assert sha256(manifest).hexdigest() == '168634321ec11542e615975b5d570683709a57d87e707a7af82e4929103ed997'
items = (root / 'data/v1/evals/poetry_heldout.jsonl').read_bytes()
item_hash = sha256(items).hexdigest()
assert item_hash == json.loads(manifest)['evals']['poetry_heldout']['sha256']
ids = [json.loads(line)['id'] for line in items.splitlines()]
assert len(set(ids)) == len(ids) == 1000
registry = runs.expand('main', runs.ALL_PLANS)
assert len(registry) == 49
# The initial 21 are supplied by the caller from the previous manifest.
known = set(json.loads(sys.argv[1]))
done, claimed, failed, files = {}, [], [], {}
queue = subprocess.check_output(['squeue', '-u', os.environ['USER'], '-h',
                                 '-o', '%100i %j %T %M %R'], text=True)
for spec in registry:
    rid = spec['run_id']
    d = runs.run_dir(out, rid)
    if (d / 'FAILED').exists():
        failed.append(rid)
    if not (d / 'DONE').exists():
        if (out / 'claims' / rid).exists():
            claimed.append(rid)
        continue
    done[rid] = (d / 'DONE').read_text().split()[0]
    if rid in known:
        continue
    for name in ('spec.json', 'summary.json', 'metrics.jsonl', 'DONE'):
        data = (d / name).read_bytes()
        if name == 'metrics.jsonl':
            assert sha256(data).hexdigest() == done[rid]
        files[f'runs/{rid}/{name}'] = data
assert known <= done.keys()
meta = dict(as_of_utc=datetime.now(timezone.utc).isoformat(timespec='seconds'),
            revision=rev, done=done, claimed=claimed, failed=failed,
            queue=[' '.join(x.split()) for x in queue.splitlines()
                   if x.strip().startswith(('57067274', '57067278'))],
            poetry_sha256=item_hash, poetry_ids=ids)
files['receipt.json'] = (json.dumps(meta, indent=2) + '\n').encode()
dest = Path(tempfile.mkdtemp(prefix='tdc-harvest-', dir=root))
print('DONE', len(done), 'claims', claimed, 'failed', failed, 'queue', meta['queue'])
# Split only at run boundaries for the bridge's small-file transfer limit.
for index, rid in enumerate([None] + sorted(done.keys() - known)):
    path = dest / f'part{index:02}.tar.xz'
    with tarfile.open(path, 'x:xz') as archive:
        for name, data in files.items():
            if (rid is None and name == 'receipt.json') or (rid and name.startswith(f'runs/{rid}/')):
                entry = tarfile.TarInfo(name)
                entry.size = len(data)
                archive.addfile(entry, io.BytesIO(data))
    print(sha256(path.read_bytes()).hexdigest(), path, path.stat().st_size)
