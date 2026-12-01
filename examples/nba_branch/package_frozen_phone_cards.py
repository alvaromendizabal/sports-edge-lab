"""Package the already-rendered public phone cards without redrawing them."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

ROOT=Path(__file__).resolve().parents[2]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    path=ROOT/"tracks/nba/current/board.json"
    data=json.loads(path.read_text());cards=data["frozen_phone_graphics"]
    directory=ROOT/"tracks/nba/current"/Path(cards["gallery_path"]).parent
    archive=directory/"nba_40_game_cards.zip"
    manifest=json.loads((directory/"manifest.json").read_text())
    names=[row["filename"] for row in manifest["images"]]+["manifest.json"]
    if not archive.exists():
        if args.check:raise ValueError("Public card archive is absent")
        with zipfile.ZipFile(archive,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=6) as out:
            for name in names:
                info=zipfile.ZipInfo(name,date_time=(2026,11,30,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
                out.writestr(info,(directory/name).read_bytes())
    with zipfile.ZipFile(archive) as package:
        if package.namelist()!=names or package.testzip() is not None:
            raise ValueError("Phone archive member or CRC differs")
        for name in names:
            if package.read(name)!=(directory/name).read_bytes():
                raise ValueError("Phone archive changed a saved card")
    relative=str(archive.relative_to(ROOT/"tracks/nba/current"))
    mirror=ROOT/"docs/nba/spread-totals"/relative
    if args.check:
        if mirror.read_bytes()!=archive.read_bytes() or cards["archive_path"]!=relative or cards["archive_sha256"]!=hashlib.sha256(archive.read_bytes()).hexdigest():
            raise ValueError("Public phone archive mirror or identity differs")
    else:
        mirror.write_bytes(archive.read_bytes())
        cards.update(archive_path=relative,archive_sha256=hashlib.sha256(archive.read_bytes()).hexdigest(),archive_bytes=archive.stat().st_size)
        path.write_text(json.dumps(data,indent=2,ensure_ascii=False,allow_nan=False)+"\n")
    print(json.dumps({"saved_cards":len(manifest["images"]),"new_card_renders":0,"archive_bytes":archive.stat().st_size}))


if __name__=="__main__":main()
