"""Fetch the current Exp 30 delta into a NEW directory. Never submit training.

Example (from here): python3 harvest.py /path/to/new-directory
Requires an authorized sherlockctl bridge. The remote collector writes only
temporary .tar.xz parts. Remove them by exact path after the local SHA checks.
"""
import base64
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import shlex
import subprocess
import sys
import zipfile

from inventory import EXP, HERE, check, load


def recover(log, request_id, expected):
    """gh run view can drop long lines. Read the same completed job's raw log."""
    with zipfile.ZipFile(io.BytesIO(log)) as archive:
        text = archive.read("0_command.txt").decode()
    clean = re.sub(r"(?m)^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d+Z ?", "", text)
    receipt = json.loads(clean.split("SHERLOCK_RECEIPT_" + request_id + "=")[1].splitlines()[0])
    check(receipt["exit_code"] == 0, "failed remote transfer")
    body = clean.split("SHERLOCK_OUTPUT_BEGIN_" + request_id + "\n")[1]
    body = body.split("\nSHERLOCK_OUTPUT_END_" + request_id)[0]
    data = base64.b64decode(body.strip(), validate=True)
    check(sha256(data).hexdigest() == expected, "raw log checksum")
    return data


def fetch(src, dest, expected):
    proc = subprocess.run(["sherlockctl", "get", src, str(dest)], stderr=subprocess.PIPE, text=True)
    print(proc.stderr, file=sys.stderr)
    if proc.returncode and "No complete output receipt" in proc.stderr:
        rid = re.search(r"request_id=([0-9a-f]{32})", proc.stderr)[1]
        run = re.search(r"github.com/brando90/sherlock-agent-bridge/actions/runs/(\d+)", proc.stderr)[1]
        log = subprocess.check_output(["gh", "api", f"repos/brando90/sherlock-agent-bridge/actions/runs/{run}/logs"])
        with dest.open("xb") as f:
            f.write(recover(log, rid, expected))
    else:
        proc.check_returncode()
    check(sha256(dest.read_bytes()).hexdigest() == expected, "local checksum")


def main(dest):
    dest.mkdir(exist_ok=False)
    plans = json.loads((EXP / "summary30.json").read_text())["plan_progress"]
    known = sorted({rid for p in plans.values() for rid in p["done_run_ids"]})
    check(len(known) == 21, "baseline IDs")
    cmd = ('set -eu; hostname; echo "$SLURM_JOB_ID"; cd "$SCRATCH/tdc_gpu"; '
           'PYTHONDONTWRITEBYTECODE=1 venv_py312_torch260/bin/python - '
           + shlex.quote(json.dumps(known)) + " <<'PY'\n" + (HERE / "collect.py").read_text() + "\nPY")
    out = subprocess.check_output(["sherlockctl", "exec", cmd], text=True)
    print(out, flush=True)
    parts = re.findall(r"(?m)^([0-9a-f]{64}) (/\S+/tdc_gpu/tdc-harvest-[a-z0-9_-]+/part\d+.tar.xz) (\d+)$", out)
    check(parts, "missing bridge output")
    for sha, src, size in parts:
        check(int(size) <= 1048576, "use approved data transfer for larger parts")
        fetch(src, dest / Path(src).name, sha)
    progress = load(dest)[0]
    print(json.dumps(progress, indent=2))
    print("Verified local copies. Clean these temporary remote parts only:", [p[1] for p in parts])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
