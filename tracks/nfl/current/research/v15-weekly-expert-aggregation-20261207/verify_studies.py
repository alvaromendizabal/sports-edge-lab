"""Independently recount weekly grades and challenge the held-week time boundary."""
import argparse,csv,json,hashlib,shutil,sys,tempfile,zipfile
from collections import Counter,defaultdict
from datetime import datetime
from pathlib import Path

p=argparse.ArgumentParser()
for name in ("owner","source","result","receipt"):p.add_argument("--"+name,required=True,type=Path)
a=p.parse_args()
sys.path.insert(0,str(a.owner.resolve()))
sys.path.insert(0,str(Path(__file__).resolve().parent))
import weekly_experts,weekly_probability
def rows(path):
    with path.open(newline="") as f:return list(csv.DictReader(f))
def save(path,data):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,data[0]);w.writeheader();w.writerows(data)
def t(s):return datetime.fromisoformat(s.replace("Z","+00:00"))
class Bundle:
    def read(self,k):return z.read("data/"+k)
    def data(self,k):return json.loads(self.read(k))
proof={}
with zipfile.ZipFile(a.owner) as z,tempfile.TemporaryDirectory() as wd:
    root=Path(wd)
    source=rows(a.source/"asof-t15-ledger.csv")
    (root/"menu-consensus").mkdir()
    shutil.copyfile(a.source/"menu-consensus/alternate-menu-held.csv",root/"menu-consensus/alternate-menu-held.csv")
    index={(r["game_id"],r["market"]):r for r in source if r["season"]=="2026" and r["status"].endswith("grade") and r["settled_native_side"] in ("YES","NO")}
    last=max(int(r["week"]) for r in index.values())
    for r in source:
        if (r["game_id"],r["market"]) in index and int(r["week"])==last:
            r["settled_native_side"]="NO" if r["settled_native_side"]=="YES" else "YES"
    save(root/"asof-t15-ledger.csv",source)
    for name,mod,key in [("expert",weekly_experts,"rule"),("stack",weekly_probability,"penalty")]:
        stem="weekly-"+name+"-"
        held=rows(a.result/(stem+"held.csv"));scores=rows(a.result/(stem+"scores.csv"));folds=rows(a.result/(stem+"freezes.csv"))
        groups=defaultdict(list)
        for r in held:
            pair=(r["game_id"],r["market"])
            assert pair in index and r["ticker"]==index[pair]["ticker"] and t(r["freeze_utc"])<=t(r["quote_utc"])<=t(r["cutoff_utc"])<t(r["settlement_utc"])
            groups[r[key],r["market"],"observed"].append(r)
            if r["certified"]=="True":groups[r[key],r["market"],"certified"].append(r)
        assert all(not f.get("latest_prior_settlement_utc",f.get("latest_training_settlement_utc")) or t(f.get("latest_prior_settlement_utc",f.get("latest_training_settlement_utc")))<t(f["freeze_utc"]) for f in folds)
        for s in scores:
            g=groups[s[key],s["market"],s["population"]]
            assert len(g)==len({x["game_id"] for x in g})==int(s["graded"])
            assert sum(x["pick"]==x["result"] for x in g)==int(s["correct"])
            assert sum(x["control"]==x["result"] for x in g)==int(s["matched_kalshi_correct"])
            assert sum(x["pick"]==x["result"] and x["control"]!=x["result"] for x in g)==int(s["model_only"])
            assert sum(x["control"]==x["result"] and x["pick"]!=x["result"] for x in g)==int(s["control_only"])
        altered=root/name
        mod.run(root,Bundle(),altered)
        changed=rows(altered/(stem+"held.csv"))
        assert len(held)==len(changed) and (altered/(stem+"freezes.csv")).read_bytes()==(a.result/(stem+"freezes.csv")).read_bytes()
        for orig,mut in zip(held,changed):
            assert all(orig[k]==mut[k] for k in orig if k!="result")
            assert (orig["result"]!=mut["result"])==(int(orig["week"])==last)
        proof[name]=dict(independently_recounted_scorecards=len(scores),decisions=len(held),folds=len(folds),rerun_last_week=int(last),altered_last_week_labels=sum(x["result"]!=y["result"] for x,y in zip(held,changed)),unchanged_selections=len(held),identical_weekly_fits=True)
    source=rows(a.source/"asof-t15-ledger.csv")
    bad=next(r for r in source if r["season"]=="2026" and r["status"]=="verified native exact grade")
    bad["control_side"]="NO" if bad["control_side"]=="YES" else "YES"
    save(root/"asof-t15-ledger.csv",source)
    for mod in (weekly_experts,weekly_probability):
        try:mod.run(root,Bundle(),root/"bad")
        except ValueError as e:assert "control" in str(e)
        else:raise ValueError("Tampered control accepted")
proof["control_tamper_rejections"]=2
a.receipt.write_text(json.dumps(proof,indent=2)+"\n")
print(json.dumps(proof))
