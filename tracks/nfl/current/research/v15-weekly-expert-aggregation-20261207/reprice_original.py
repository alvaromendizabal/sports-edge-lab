"""Reprice every original archived direction on identical completed 2026 contracts."""
import argparse,csv,gzip,json,sys,zipfile
from pathlib import Path
p=argparse.ArgumentParser()
for n in ('owner','source','output'):p.add_argument('--'+n,type=Path,required=True)
a=p.parse_args();a.output.mkdir(exist_ok=True,parents=True)
sys.path.insert(0,str(a.owner.resolve()));sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
from weekly_experts import bound_panel, original_terms, CAPSULE
from menu_consensus import read,write,sha,GRADED,stamp
class Bundle:
    def read(self,key):return z.read('data/'+key)
    def data(self,key):return json.loads(self.read(key))
receipt={};scores=[];best_calls=[]
with zipfile.ZipFile(a.owner) as z:
    b=Bundle();data=b.read('validation-input.json.gz');assert sha(data)==CAPSULE
    source=json.loads(gzip.decompress(data));terms=original_terms(b)
    ledger=read(a.source/'asof-t15-ledger.csv')
    for m in ('winner','spread','total'):
        candidates=sorted(source['policies'][m],key=lambda p:p['id'])
        rows=sorted((r for r in ledger if r['season']=='2026' and r['market']==m and r['status'] in GRADED),key=lambda r:(stamp(r['cutoff_utc']),r['game_id']))
        votes,control,names,_,_=bound_panel(rows,source['rows'][m],candidates,terms)
        actual=np.array([r['settled_native_side']=='YES' for r in rows])
        for pop in ('observed','certified'):
            ii=[i for i,r in enumerate(rows) if pop=='observed' or r['native_marketwide_certified']=='True']
            truth=actual[ii]; market_ok=control[ii]==truth
            ranked={}
            for j,model in enumerate(candidates,1):
                cls=model['category'];ok=votes[j,ii]==truth
                result=dict(season=2026,market=m,population=pop,setting=names[j],category=cls,correct=int(sum(ok)),graded=len(ii),
                            matched_kalshi_correct=int(sum(market_ok)),model_only=int(sum(ok&~market_ok)),control_only=int(sum(market_ok&~ok)))
                scores.append(result)
                if cls not in ranked or result['correct']>ranked[cls][1]['correct']:ranked[cls]=(j,result)
            for category,(j,best) in ranked.items():
                for i in ii:
                    r=rows[i]
                    best_calls.append(dict(game_id=r['game_id'],market=m,population=pop,category=category,setting=names[j],ticker=r['ticker'],
                                           quote_utc=r['provider_snapshot_utc'],settlement_utc=r['settlement_utc'],pick='YES' if votes[j,i] else 'NO',
                                           control=r['control_side'],result=r['settled_native_side']))
        receipt[m]=len(candidates)
write(a.output/'original-setting-scores.csv',scores);write(a.output/'original-setting-leaders-held.csv',best_calls)
print(receipt, len(scores), 'scorecards')
