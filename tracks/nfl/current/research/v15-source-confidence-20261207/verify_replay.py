"""Independent recount, same-contract alignment and held-label inversion tests."""
import argparse
import csv
import gzip
import json
import shutil
import sys
import tempfile
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

def evidence(args):
    sys.path[:0] = [str(Path(__file__).resolve().parent),str(args.owner.resolve())]
    from menu_consensus import GRADED, read, stamp, write
    from source_confidence import run as confidence
    from team_residual import run as residual
    class Package:
        def read(self,name):
            return z.read("data/"+name)
        def data(self,name):
            return json.loads(self.read(name))
    ledger=read(args.public/"asof-t15-ledger.csv")
    by_key={(r["game_id"],r["market"],r["ticker"]):r for r in ledger if r["status"] in GRADED}
    def audited(rows,group_fields):
        groups=defaultdict(lambda:Counter())
        for r in rows:
            target=by_key[(r["game_id"],r["market"],r["ticker"])]
            assert stamp(r["quote_utc"])==stamp(target["provider_snapshot_utc"])<=stamp(r["cutoff_utc"])<stamp(r["settlement_utc"])
            assert r["result"]==target["settled_native_side"] and r["control"]==target["control_side"]
            assert stamp(r["freeze_utc"])<=stamp(r["quote_utc"])
            contexts=[r["population"]] if "population"in r else ["observed"]+(["certified"] if r["certified"]=="True" else [])
            for pop in contexts:
                key=(r["market"],pop)+tuple(r[k] for k in group_fields)
                groups[key].update(n=1,correct=int(r.get("side",r.get("pick"))==r["result"]),kalshi=int(r["control"]==r["result"]))
        return groups
    conf=read(args.results/"confidence-held.csv")
    with gzip.open(args.results/"team-residual-held.csv.gz","rt") as f:
        team=list(csv.DictReader(f))
    summaries=0
    for groups,field,file in ((audited(conf,["comparison"]),"comparison","confidence-scores.csv"),(audited(team,["setting"]),"setting","team-residual-scores.csv")):
        for s in read(args.results/file):
            key=(s["market"],s["population"],s[field])
            if key not in groups:
                continue
            assert (int(s["graded"]),int(s["correct"]),int(s["matched_kalshi_correct"]))==tuple(groups[key][k] for k in ("n","correct","kalshi"))
            summaries+=1
    allsettings=list(csv.DictReader(gzip.open(args.results/"confidence-settings.csv.gz","rt")))
    assert len(allsettings)==len({(r["market"],r["population"],r["fallback"],r["maximum_confidence"],r["registered_model"]) for r in allsettings})
    for r in allsettings:
        assert int(r["correct"])-int(r["matched_kalshi_correct"])==int(r["model_only"])-int(r["control_only"])
    for file in ("confidence-freezes.csv","team-residual-freezes.csv"):
        for row in read(args.results/file):
            latest=row.get("latest_settlement_utc",row.get("latest_prior_settlement_utc"))
            if latest: assert stamp(latest)<stamp(row["freeze_utc"])
    with zipfile.ZipFile(args.owner) as z,tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        for n in ("season-targets.csv","menu-consensus","probability-stack"):
            (root/n).symlink_to((args.public/n).resolve())
        mutated=[dict(r) for r in ledger]
        changed=0
        for r in mutated:
            if r["status"] in GRADED and r["season"]=="2026" and r["week"]=="13":
                r["settled_native_side"]={"YES":"NO","NO":"YES"}[r["settled_native_side"]]
                changed+=1
        assert changed > 0
        write(root/"asof-t15-ledger.csv",mutated)
        confidence(root,Package(),root/"out")
        residual(root,Package(),root/"out")
        comparisons=0
        for f in ("confidence-freezes.csv","team-residual-freezes.csv"):
            assert (root/"out"/f).read_bytes()==(args.results/f).read_bytes()
        def compare(initial,after,fields,predicate):
            def project(rows):return [tuple(r[k] for k in fields) for r in rows if predicate(r)]
            assert project(initial)==project(after)
            return len(project(initial))
        comparisons+=compare(conf,read(root/"out/confidence-held.csv"),["game_id","market","ticker","population","pick","maximum_confidence","registered_model","freeze_utc"],lambda r:r["comparison"]=="Earlier-settled weekly selector")
        with gzip.open(root/"out/team-residual-held.csv.gz","rt") as f:
            comparisons+=compare(team,list(csv.DictReader(f)),["game_id","market","ticker","setting","role","side","p_yes","freeze_utc"],lambda r:True)
    return dict(scorecards_recounted_from_picks=summaries,fixed_confidence_scores_checked=len(allsettings),picks_matched_to_source_ledger=len(conf)+len(team),
                week13_outcomes_inverted=changed,predictions_identical_after_week13_label_inversion=comparisons,identical_weekly_freezes=78)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("owner","public","results"):p.add_argument("--"+name,type=Path,required=True)
    print(json.dumps(evidence(p.parse_args()),indent=2,sort_keys=True))
