"""Pin a lossless transport of the already validated public board JSON."""
from pathlib import Path
import gzip
import hashlib
import json

ROOT=Path(__file__).resolve().parents[2]/"tracks/nba/current"


def pin(body):return {"bytes":len(body),"sha256":hashlib.sha256(body).hexdigest()}


def main():
    raw=(ROOT/"board.json").read_bytes()
    from .build_spread_totals import validate
    validate(json.loads(raw))
    compressed=gzip.compress(raw,compresslevel=9,mtime=0)
    if gzip.decompress(compressed)!=raw:raise ValueError("PUBLIC_BOARD_TRANSPORT_CHANGED")
    (ROOT/"board.json.gz").write_bytes(compressed)
    manifest={"schema":"public.nba.lossless_board_asset.v1","name":"board.json","gzip_name":"board.json.gz",
        "original_pin":pin(raw),"gzip_pin":pin(compressed),"lossy_projection":False,
        "new_fits":0,"new_inference_calls":0,"new_provider_requests":0}
    (ROOT/"board_asset_manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
    print(json.dumps(manifest))


if __name__=="__main__":main()
