"""Restore exact public NBA JSON from its pinned lossless transport asset."""
from pathlib import Path
import gzip
import hashlib
import json
import os
import tempfile

ROOT=Path(__file__).resolve().parent


def pin(path):
    body=Path(path).read_bytes()
    return {"bytes":len(body),"sha256":hashlib.sha256(body).hexdigest()}


def restore(root=ROOT):
    root=Path(root);manifest=json.loads((root/"board_asset_manifest.json").read_text())
    if manifest.get("schema")!="public.nba.lossless_board_asset.v1" or manifest.get("lossy_projection") is not False:
        raise ValueError("PUBLIC_BOARD_ASSET_SCHEMA")
    if manifest["name"]!="board.json" or manifest["gzip_name"]!="board.json.gz":
        raise ValueError("PUBLIC_BOARD_ASSET_NAME")
    source=root/manifest["gzip_name"];target=root/manifest["name"]
    if source.is_symlink() or target.is_symlink():raise ValueError("PUBLIC_BOARD_ASSET_SYMLINK")
    if pin(source)!=manifest["gzip_pin"]:raise ValueError("PUBLIC_BOARD_COMPRESSED_PIN")
    if target.exists():
        if pin(target)!=manifest["original_pin"]:raise ValueError("PUBLIC_BOARD_ORIGINAL_CHANGED")
        return {"status":"EXACT_ORIGINAL_REUSED","new_sports_computation":False,"network_requests":0}
    temporary=None
    try:
        with tempfile.NamedTemporaryFile(prefix="verified-public-board-",suffix=".part",dir=root,delete=False) as output:
            temporary=Path(output.name)
            with gzip.open(source,"rb") as stream:
                for block in iter(lambda:stream.read(1024*1024),b""):output.write(block)
            output.flush();os.fsync(output.fileno())
        if pin(temporary)!=manifest["original_pin"]:raise ValueError("PUBLIC_BOARD_RESTORED_PIN")
        if target.exists():raise ValueError("PUBLIC_BOARD_TARGET_APPEARED")
        os.replace(temporary,target);temporary=None
        return {"status":"EXACT_ORIGINAL_RESTORED","new_sports_computation":False,"network_requests":0}
    finally:
        if temporary is not None:temporary.unlink(missing_ok=True)


if __name__=="__main__":print(json.dumps(restore(),sort_keys=True))
