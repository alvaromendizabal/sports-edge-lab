"""Reproduce FBS's NCAA 201/202 missing-opinion fallback and its home ablation.

Run in a sports-edge-lab checkout: python3 fallback_winners.py --output /tmp/fbs
Or pass --bundle pointing to the December 8 10:44 season evidence ZIP.
"""
import argparse
import csv
import hashlib
import io
import subprocess
import zipfile
from pathlib import Path

ROOT = "validation/published/"
SOURCES = {
    "head": ("7125b9aaa58deab2ad9ad95bde6d1bf58186ab99", "named-game-results.csv"),
    "models": ("a99c3247c830a980219442fc31d63faa3a594ad5", "locked-all-season-winner-votes.csv"),
    "results": ("57cd4d1a27dd48843982c975a4a364b09161494f", "retained-source/all-901-winners.csv"),
    "prices": ("45eb3f473b1452bdbe50f726a66e86bc08daab76", "fixture-prices.csv"),
}

def read_source(key, repo, bundle):
    sha, name = SOURCES[key]
    if bundle:
        with zipfile.ZipFile(bundle) as archive:
            raw = archive.read(ROOT + name)
    else:
        raw = subprocess.check_output(["git", "-C", str(repo), "cat-file", "blob", sha])
    check = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    if check != sha:
        raise ValueError(f"Original source changed: {name}")
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8"))))

def write(path, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

def run(repo, output, bundle=None):
    model_rows = read_source("models",repo,bundle)
    models = {(r["game_id"],r["registered_model"]):r for r in model_rows}
    heads = {r["game_id"]:r for r in read_source("head",repo,bundle)
             if r["market"] == "winner" and r["model"] == "forecast-only preseason stack"}
    prices = {r["game_id"]:r for r in read_source("prices",repo,bundle) if r["market"] == "winner"}
    fixtures = read_source("results",repo,bundle)
    assert len(models) == len(model_rows) == 1802 and len(heads) == 890
    assert len({r["game_id"] for r in fixtures}) == len(fixtures) == len(prices) == 901
    calls = []
    for f in fixtures:
        gid = f["game_id"]
        price, head = prices[gid], heads.get(gid)
        ridge, native = (models[gid,k] for k in ("ridge2020/half_book_margin/192","native_calibration"))
        assert bool(price["new_ticker"]) == bool(head)
        primary = head["picked_outcome"] if head else ""
        if head:
            assert (head["ticker"],head["result"],head["kalshi_side"]) == (price["new_ticker"],price["result"],price["kalshi_side"])
            assert head["kalshi_correct"] == f["kalshi_correct"]
            assert int(primary == f["winner"]) == int(head["model_correct"])
        for model in (ridge,native):
            assert model["picked_team"] in (f["away"],f["home"])
            assert int(model["picked_team"] == f["winner"]) == int(model["correct"])
        calls.append(dict(game_id=gid,away=f["away"],home=f["home"],kickoff_utc=f["kickoff_utc"],
            cutoff_utc=f["cutoff_utc"],paired_ticker=price["new_ticker"],paired_quote_utc=price["new_quote_utc"],
            paired_head_pick=primary,ridge_pick=ridge["picked_team"],ridge_direct=ridge["direct"],
            native_pick=native["picked_team"],native_direct=native["direct"],
            stack_then_ridge=primary or ridge["picked_team"] or f["home"],
            stack_then_native=primary or native["picked_team"] or f["home"],stack_then_home=primary or f["home"],
            winner=f["winner"],reference_pick=f["kalshi_pick"],reference_provenance=f["evidence"],
            reference_utc=f["kalshi_observation_utc"]))
    policies = ("stack_then_ridge","stack_then_native","stack_then_home","ridge_pick","native_pick","home")
    scorecards = []
    for panel,rows,evidence in (
        ("all finals",calls,"890 paired reference directions plus 11 trade-only directions"),
        ("two-sided pre-cutoff",[r for r in calls if r["paired_ticker"]],"two-sided asks"),
        ("missing opposing asks",[r for r in calls if not r["paired_ticker"]],"last positive-volume trade only")):
        for policy in policies:
            a = [r[policy] == r["winner"] for r in rows]
            b = [r["reference_pick"] == r["winner"] for r in rows]
            scorecards.append(dict(panel=panel,policy=policy,correct=sum(a),graded=len(rows),
                reference_correct=sum(b),model_only=sum(x and not y for x,y in zip(a,b)),
                reference_only=sum(y and not x for x,y in zip(a,b)),reference_evidence=evidence))
    output.mkdir(exist_ok=True,parents=True)
    write(output/"fallback-winner-calls.csv",calls)
    write(output/"fallback-winner-scorecards.csv",scorecards)
    return scorecards

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle",type=Path)
    parser.add_argument("--repo",type=Path,default=Path("."))
    parser.add_argument("--output",type=Path,required=True)
    args = parser.parse_args()
    run(args.repo,args.output,args.bundle)
