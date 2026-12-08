"""Reconstruct the entire registered fixed NFL candidate ballot and authenticate each original scorecard."""
import csv,gzip,io,json,zipfile,hashlib
from collections import defaultdict
from datetime import datetime
from fractions import Fraction as Q
from pathlib import Path
import argparse,numpy as np
LIMITS=list(map(Q,['0.505','0.515','0.525','0.55','0.60','0.65','0.70','0.80','1.00']))
FALLS=['Fixed Kalshi','Alternate-curve half-market','Weekly probability calibration']
def dt(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
def rd(p):return list(csv.DictReader(gzip.open(p,'rt')))
def sha(b):return hashlib.sha256(b).hexdigest()
def key(r):return r['game_id'],r['market'],r['ticker']
def prepare(owner,ledger,components,weekly,settings,out):
    with zipfile.ZipFile(owner) as z:raw=z.read('NFL_V15_T15_THREE_MARKET_d1b2d62f902f.pyz')
    assert sha(raw)=='d1b2d62f902f3160792f1b634c63067511ef3695ba2fcb0e244e9f01296e024f'
    z=zipfile.ZipFile(io.BytesIO(raw));buf=z.read('data/validation-input.json.gz');assert sha(buf)=='243b58c9488a42b342875b1cf8abde8c73d5d4b7c7d399a4f2838fdd0f7c904b'
    archive=json.loads(gzip.decompress(buf))
    rows=[r for r in rd(ledger) if r['season']=='2026' and r['settled_native_side'] in ('YES','NO') and r['control_side'] in ('YES','NO')]
    team=rd(components/'team-residual-held.csv.gz');point=rd(components/'point-residual-held.csv.gz')
    alt={key(r):r for r in rd(weekly/'menu-consensus/alternate-menu-held.csv.gz') if r['policy']=='Preseason scale / Half market' and r['season']=='2026'}
    stack={key(r):r for r in rd(weekly/'probability-stack/weekly-stack-held.csv.gz') if r['penalty']=='16'}
    registered={(r['market'],r['population'],r['registered_model'],r['fallback'],r['maximum_confidence']):r for r in rd(settings)}
    terms={}
    for m in json.loads(z.read('data/markets.json')):
        incumbent=m['expected']['incumbent'];t=m['terms'][incumbent['ticker']]
        terms[(m['fixture']['game_id'],m['market'])]={incumbent['terms_sha256'],t['terms_sha256']}
        for k in (('yes_team','no_team','yes_handicap','no_handicap','yes_margin_threshold') if m['market']=='spread' else ('yes_side','no_side','total_threshold')):assert t[k]==incumbent[k]
    for g,r in json.loads(z.read('data/winners.json')).items():
        if r.get('selected'):terms[(g,'winner')]={r['selected']['terms_source_sha256']}
    pre=json.loads(gzip.decompress(z.read('data/prior-nfl-scores.json.gz')))['origin']['published_utc']
    package={};recount=0
    for m in ('winner','spread','total'):
        rr=sorted((r for r in rows if r['market']==m),key=lambda r:(r['cutoff_utc'],r['game_id']))
        ix={key(r):i for i,r in enumerate(rr)}
        control=np.array([r['control_side']=='YES' for r in rr]);actual=np.array([r['settled_native_side']=='YES' for r in rr]);cert=np.array([r['native_marketwide_certified']=='True' for r in rr])
        keys=[];votes=[];families=[];point_origin=pre;fit_locks=['']*len(rr);mask_direct=[]
        def add_fixed(source,family,n,side):
            data=np.zeros((n,len(rr)),dtype=bool);seen=set()
            for v in source:
                if v['market']!=m or int(v['setting'])>=n:continue
                i=ix[key(v)];ri=rr[i];j=int(v['setting'])
                assert (j,i) not in seen and v['result']==ri['settled_native_side'] and v['control']==ri['control_side'] and dt(v['quote_utc'])==dt(ri['provider_snapshot_utc'])
                assert dt(v['freeze_utc'])<=dt(v['quote_utc'])
                if family=='team':
                    if fit_locks[i]:assert fit_locks[i]==v['freeze_utc']
                    fit_locks[i]=v['freeze_utc']
                data[j,i]=v[side]=='YES';seen.add((j,i))
            assert len(seen)==data.size
            keys.extend(f'{family}:{i}' for i in range(n));votes.append(data);families.extend([family]*n)
        add_fixed(team,'team',27,'side')
        policies=sorted([p for p in archive['policies'][m] if p['category']!='negative_control' and p['id'].endswith('|ORIGINAL')],key=lambda p:p['id'])
        originals=archive['rows'][m];sources={r['game']:(i,r) for i,r in enumerate(originals)};bound=[];confs=[]
        for i,r in enumerate(rr):
            y,n=1/Q(r['yes_gross']),1/Q(r['no_gross'])
            confs.append(max(y,n)/(y+n));assert ('YES' if y>n else 'NO')==r['control_side']
            assert dt(r['provider_snapshot_utc'])<=dt(r['cutoff_utc'])<dt(r['settlement_utc'])
            idx,source=sources.get(r['game_id'],(-1,None))
            matched=source is not None and r['native_exact_eligible']=='True' and dt(r['provider_snapshot_utc'])==dt(r['cutoff_utc'])==dt(source['cutoff']) and r['ticker']==source['ticker'] and (y,n)==(Q(source['yes']),Q(source['no'])) and bool(terms.get((r['game_id'],m),set()).intersection(r['native_terms_sha256'].split('|')))
            assert matched==(r['incumbent_input']=='registered original votes matched')
            bound.append(idx if matched else -1)
        direct=np.array([[i>=0 and p['direct'][i]=='1' for i in bound] for p in policies])
        base=np.array([[p['side'][i]=='1' if i>=0 else False for i in bound] for p in policies])
        def snap(index,r):
            v=index[key(r)]; assert v['control']==r['control_side'] and dt(v['quote_utc'])==dt(r['provider_snapshot_utc']) and dt(v['cutoff_utc'])==dt(r['cutoff_utc'])
            return v['pick']=='YES'
        backs=(control,np.array([snap(alt,r) for r in rr]),np.array([snap(stack,r) for r in rr]))
        for fn,fb in zip(FALLS,backs):
            for limit in LIMITS:
                allowed=np.array([x<=limit for x in confs]);panel=np.where(direct & allowed,base,fb);votes.append(panel)
                keys.extend(f'confidence:{fn}:{float(limit):.3f}:{p["id"]}' for p in policies);families.extend(['confidence']*len(policies))
                for pop,mask in [('observed',np.ones(len(rr),bool)),('certified',cert)]:
                    cmp=np.sum(panel[:,mask]==actual[mask],axis=1);n=int(mask.sum());kc=int((control[mask]==actual[mask]).sum())
                    for i,p in enumerate(policies):
                        card=registered[m,pop,p['id'],fn,f'{float(limit):.3f}']
                        assert (int(card['correct']),int(card['graded']),int(card['matched_kalshi_correct']))==(cmp[i],n,kc)
                        recount+=1
        if m!='winner':add_fixed(point,'paired points',36,'pick')
        mat=np.concatenate(votes);assert len(keys)==mat.shape[0]==len(set(keys))
        package[m]=dict(candidates=keys,families=families,packed_votes_hex=np.packbits(mat,axis=1).tobytes().hex(),
            rows=[dict(game=r['game_id'],ticker=r['ticker'],market=m,quote=r['provider_snapshot_utc'],cutoff=r['cutoff_utc'],settle=r['settlement_utc'],
                result=r['settled_native_side'],control=r['control_side'],component_freeze=fit_locks[i],point_fit_source_utc=point_origin,
                original_forecast_utc=r['original_model_issue_utc'],original_side_issue_utc=r['original_side_issue_utc'],exact=r['native_exact_eligible']=='True',certified=r['native_marketwide_certified']=='True') for i,r in enumerate(rr)])
    assert recount==47520
    obj=dict(markets=package,source_archive_sha256=sha(buf),source_ledger_sha256=sha(ledger.read_bytes()),confidence_fixed_scorecards_reproduced=recount,
        source_registered_setting_scorecards_sha256=sha(settings.read_bytes()))
    out.write_bytes(gzip.compress(json.dumps(obj,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':
    a=argparse.ArgumentParser();[a.add_argument(k,type=Path) for k in ['owner','ledger','components','weekly','settings','out']];x=a.parse_args();prepare(**vars(x))
