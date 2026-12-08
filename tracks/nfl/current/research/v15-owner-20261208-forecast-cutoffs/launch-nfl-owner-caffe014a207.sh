#!/bin/sh
# Launch the full registered native NFL research queue after checking its exact bytes.
set -eu
script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
exec python3 - "$script_dir" "$@" <<'PY'
import hashlib
import os
from pathlib import Path
import sys
import tempfile

release = "caffe014a207f07ef17d515867876a14d54092ef9227e1d36ea7c5703b895e8d"
name = "NFL_V15_FULL_OWNER_caffe014a207.pyz"
bucket = "sagemaker-sports-edge-lab-560403859723-us-west-2"
key = f"projects/nfl/v15/three-market/executables/{release}/{name}"
script_directory = Path(sys.argv[1])
cache = Path.home() / ".local/share/sports-edge-lab/nfl" / name
def digest(path):
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024*1024), b""):
            hasher.update(block)
    return hasher.hexdigest()
path = next((p for p in (script_directory/name,cache) if p.is_file()),None)
if path is None:
    import boto3
    cache.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=cache.parent,delete=False) as tmp:
        temporary=Path(tmp.name)
    try:
        boto3.client("s3",region_name="us-west-2").download_file(bucket,key,str(temporary))
        if digest(temporary)!=release:
            raise SystemExit("Downloaded NFL executable failed SHA-256 verification")
        temporary.chmod(0o700)
        os.replace(temporary,cache)
    finally:
        temporary.unlink(missing_ok=True)
    path=cache
if digest(path)!=release:
    raise SystemExit("NFL executable failed SHA-256 verification")
args=sys.argv[2:]
print(f"Verified full NFL owner {release}",flush=True)
guard=["--cores","auto","--max-workers","42","--max-compute-cost-usd","200","--max-wall-minutes","1380"]
if "--cutoff-replay" in args or "--validation-only" in args:
    guard=[]
os.execv(sys.executable,[sys.executable,"-u",str(path),*guard,*args])
PY
