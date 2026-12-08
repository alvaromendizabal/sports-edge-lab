"""Compare point-in-time NFL models against the shorter payout on the same closest pregame contracts."""
import argparse
import csv
import gzip
import io
import json
from collections import Counter,defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np
from cutoff_rank import Panel, clock, freeze, iso, save, unpack
from cutoff_models import sports_panel
from model_laws import Laws
from multicutoff import current_law_inputs, effective_weekly
from closest_books import WINDOWS, MARKETS, csv_rows

def promoted_ids(market,cap):
    """Reconstruct the original, independently frozen weekly option in the sealed roster."""
    source=cap['rows'][market]
    p=Panel('T-15m',market,[dict(r,kickoff_utc=r['official_kickoff_utc'],target_utc=r['cutoff_utc'],
            quote_utc=r['provider_snapshot_utc'],exact=str(r['native_exact_eligible']).lower()=='true',
            certified=str(r['native_marketwide_certified']).lower()=='true') for r in source])
    configs=cap['policies'][market];length=len(source)
    vs=np.asarray([unpack(c['v'],length) for c in configs]);ds=np.asarray([unpack(c['d'],length) for c in configs])
    def priority(i):
        item=configs[i];early=item['origin']=='Fixed archived grid' or item['origin']=='team-residual' and 'selector' not in item['name']
        return (0 if early else 1,item['name'])
    eligible=[i for i in sorted(range(len(configs)),key=priority) if configs[i]['weekly_eligible']]
    wv=p.ctrl.copy();wd=np.zeros(len(source),bool)
    for w in sorted(set(p.w)):
        hold=p.w==w;lock=min(source[j]['lock'] for j in np.flatnonzero(hold))
        prior=(p.w<w)&p.exact&(p.settle<lock)
        if int(prior.sum())>=32:
            i=eligible[int(np.argmax((vs[eligible][:,prior]==p.truth[prior]).sum(1)))]
            wv[hold]=vs[i,hold];wd[hold]=ds[i,hold]
    return source,configs+[dict(name='All eligible recipes / earlier-settled weekly nomination',origin='Archived weekly policy',features='Earlier-settled 32-game weekly nomination')],np.vstack([vs,wv]),np.vstack([ds,wd])

def add_ballots(panel,archive):
    baseline_i=panel.slots['Earlier-settled complete-roster weekly nomination']
    base_votes=panel.v[baseline_i];base_direct=panel.d[baseline_i]
    source,configs,vs,ds=archive
    idx={r['game_id']:j for j,r in enumerate(source)}
    dest=[];orig=[]
    for i,r in enumerate(panel.rs):
        j=idx.get(r['game_id'])
        if j is None:continue
        o=source[j]
        if (r['ticker']==o['ticker'] and r['source_sha256']==o['provider_raw_sha256'] and
            r['settlement_sha256']==o['settlement_sha256'] and r['control_side']==o['control_side'] and
            Fraction(r['yes_gross'])==Fraction(o['yes_gross']) and Fraction(r['no_gross'])==Fraction(o['no_gross']) and
            clock(r['quote_utc'])==clock(o['provider_snapshot_utc']) and clock(o['cutoff_utc'])<=clock(r['effective_decision_utc'])):
            dest.append(i);orig.append(j)
    dest=np.array(dest,int);orig=np.array(orig,int)
    for i,conf in enumerate(configs):
        for fallback,base in (('shorter payout',panel.ctrl),('frozen sports selector',base_votes)):
            vote=base.copy();direct=np.zeros(panel.n,bool)
            vote[dest]=vs[i,orig];direct[dest]=ds[i,orig]
            name=conf['name']+' / other books: '+fallback
            panel.add(name,vote,direct,'Source-matched archived vote','Archived inputs: '+conf['features']+'. Different book: '+fallback,weekly=False,priority=2)
    return len(dest)

def normalized(r):
    row=dict(r);a,b=Fraction(r['yes_gross']),Fraction(r['no_gross'])
    row.update(nominal_utc=r['target_utc'],target_utc=r['effective_decision_utc'],market_p=float((1/a)/(1/a+1/b)),can_issue=False,
            exact=r['signed_seconds_from_target']=='0',certified=r['certified']=='True',reached=True)
    return row

def run(data,assets,ranking,ledger,output,strategy='nearest'):
    output.mkdir(parents=True,exist_ok=True)
    inp=csv_rows(data/(strategy+'-coverage.csv'))
    rs=[normalized(r) for r in inp if r.get('ticker')]
    money=defaultdict(lambda:defaultdict(list))
    with gzip.open(data/(strategy+'-menus.csv.gz'),'rt') as stream:
        for r in csv.DictReader(stream):
            a,b=Fraction(r['yes_gross']),Fraction(r['no_gross'])
            money[r['horizon']][r['game_id'],r['market']].append(dict(r,market_p=float((1/a)/(1/a+1/b))))
    laws=Laws(json.loads(gzip.decompress(assets.read_bytes())),current_law_inputs(ledger))
    cap=json.loads(gzip.decompress(ranking.read_bytes()))
    archives={m:promoted_ids(m,cap) for m in MARKETS}
    result=defaultdict(list);n=0
    with (output/(strategy+'-scores.csv.gz')).open('wb') as raw,gzip.GzipFile(fileobj=raw,mode='wb',filename='',mtime=0) as gz,io.TextIOWrapper(gz,encoding='utf-8',newline='') as handle:
        writer=None
        for h in WINDOWS:
            allh=[r for r in rs if r['horizon']==h]
            locks=freeze([dict(r,target_utc=min((r['effective_decision_utc'],r['nominal_utc']),key=clock)) for r in allh])
            for m in MARKETS:
                rows=sorted((r for r in allh if r['market']==m),key=lambda x:(int(x['week']),clock(x['kickoff_utc']),x['game_id']))
                panel=Panel(h,m,rows);panel.locks=locks;out=defaultdict(list)
                sports_panel(panel,laws,money[h],out);effective_weekly(panel,out)
                eligible=add_ballots(panel,archives[m]);panel.summarize('closest_pregame' if strategy=='nearest' else 'on_time_first',out)
                lookup={r['game_id']:r for r in rows}
                for d in out['cutoffs-game-picks.csv']:
                    src=lookup[d['game_id']];d.update(effective_decision_utc=src['effective_decision_utc'],target_utc=src['nominal_utc'],
                        signed_seconds_from_target=src['signed_seconds_from_target'],within_nominal_deadline=src['within_nominal_deadline'],
                        source_sha256=src['source_sha256'],terms_sha256=src['terms_sha256'],settlement_sha256=src['settlement_sha256'])
                    if d.get('source_utc') and clock(d['source_utc'])>clock(src['effective_decision_utc']):raise ValueError('Source after decision '+d['candidate'])
                    if d['side'] not in ('YES','NO') or (d['side']==d['settled_native_side'])!=bool(d['correct']):raise ValueError('Ballot error')
                counts=out.pop('cutoffs-scores.csv.gz')
                if writer is None:
                    writer=csv.DictWriter(handle,fieldnames=list(counts[0]),lineterminator='\n');writer.writeheader()
                writer.writerows(counts)
                for key,values in out.items():
                    if key in ('cutoffs-weekly-selector.csv',):values=[v for v in values if v['lane']=='observed']
                    result[key.replace('cutoffs-',strategy+'-')].extend(values)
                result[strategy+'-archived-roster.csv'].append(dict(horizon=h,market=m,registered_archived=len(archives[m][1]),
                    same_source_and_time_fixtures=eligible,policies_evaluated=len(panel.config),fixtures=len(rows)))
                panel.details.clear();del panel
                import gc
                gc.collect()
                n+=1;print('NFL_PROGRESS '+json.dumps(dict(name='Rank closest-pregame model and policy cohorts',done=n,total=len(WINDOWS)*len(MARKETS))),flush=True)
    for name,rows in result.items():
        if rows:save(output/name,rows)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('data','assets','ranking','ledger','output'):p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--strategy',choices=['nearest','ontime-first'],default='nearest')
    a=p.parse_args();run(a.data,a.assets,a.ranking,a.ledger,a.output,a.strategy)
