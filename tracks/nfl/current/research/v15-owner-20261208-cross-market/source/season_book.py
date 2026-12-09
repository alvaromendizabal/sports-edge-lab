"""Assemble the 193-game season scorecard from settlement and quote evidence."""
import csv
import gzip
import io
import json
import sys
from collections import defaultdict
from datetime import datetime
from fractions import Fraction
from pathlib import Path

FIELDS = 'week game kickoff market deadline view quote target offset status pick control correct control_correct ticker model_issue side_issue offer_a offer_b source_sha256'.split()
NUMBER = {'week','offset','correct','control_correct'}
def read(p):
    with (gzip.open if p.suffix=='.gz' else open)(p,'rt',newline='') as f:
        return list(csv.DictReader(f))
def stamp(x):
    return datetime.fromisoformat(x.replace('Z','+00:00')).timestamp()
def bit(x):
    return {'True':1,'False':0,'':None}[x]
def offered(r,side):
    if not r or not r.get(side+'_gross'):return ''
    return r[side+'_label']+' · '+format(float(Fraction(r[side+'_gross'])),'.3f').rstrip('0').rstrip('.')+'×'
def build(site,validation,out,frontier=None):
    groups=defaultdict(list);ranks=defaultdict(list);desc={}
    for name in ['actual-ontime-first-top-five.csv','actual-nearest-top-five.csv','winner-ticket-top-five.csv','error-top-five.csv','top-five-with-features.csv']:
        for r in read(site/name):
            if r.get('feature_set'):desc[r['candidate']]=r['feature_set']
    for mode,name in [('strict','top-five-with-features.csv'),('','full-coverage-top-five.csv')]:
        for r in read(site/name):
            key=(mode or r['selection'],r.get('reported_deadline',r.get('deadline')),r['market'])
            ranks[key].append([int(r['rank']),r['candidate'],int(r['correct']),int(r['graded']),int(r.get('kalshi_correct',r.get('control_correct'))),desc.get(r['candidate'],r['origin'])])
    winner=read(site/'winner-ticket-coverage.csv');offers={}
    historic={v:read(site/(v+'-coverage.csv')) for v in ('ontime-first','nearest')}
    for r in historic['nearest']+historic['ontime-first']+winner:
        if r['quote_utc'] and r['ticker']: offers[r['game_id'],r['ticker'],stamp(r['quote_utc'])]=r
    if frontier:
        native=frontier.parent/'prod-data/signed-study.json.gz'
        if native.is_file():
            import hashlib
            proof=json.loads((frontier/'verification.json').read_text())
            assert hashlib.sha256(native.read_bytes()).hexdigest()==proof['input_sha256']['signed-study.json.gz']
            with gzip.open(native,'rt') as f:
                for r in json.load(f)['rows']:offers[r['game_id'],r['ticker'],stamp(r['quote_utc'])]=r
    for r in read(site/'all-games-and-exceptions.csv'):
        q,t=r['quote_utc'],r['target_utc']; offer=offers.get((r['game_id'],r['ticker'],stamp(q))) if q else None
        key=('strict',r['deadline'],r['market'])
        groups[key].append(dict(zip(FIELDS,[int(r['week']),r['game_id'],r['official_kickoff_utc'],r['market'],r['deadline'],'strict',q,t,int(stamp(q)-stamp(t)) if q and t else None,r['grade'],r['model_pick'],r['control_pick'],bit(r['correct']),bit(r['control_correct']),r['ticker'],r['original_source_model_issue_utc'],r['original_source_side_issue_utc'],offered(offer,'yes'),offered(offer,'no'),r['quote_source_sha256']])))
    held={(r['selection'],r['deadline'],r['market'],r['game_id']):r for r in read(validation/'practical-held-leader-picks.csv.gz')}
    for mode in ('ontime-first','nearest'):
        contracts=[r for r in historic[mode] if r['market']!='winner']+[r for r in winner if r['rule']==mode]
        for r in contracts:
            key=(mode,r['horizon'],r['market']);h=held.get(key+(r['game_id'],));n=k=None;pick=''
            assert bool(h)==(r['status']=='Graded')
            if h:
                assert (h['ticker'],h['source_sha256'],h['settled_native_side'],h['control_side'])==(r['ticker'],r['source_sha256'],r['settled_native_side'],r['control_side'])
                n=int(h['model_side']==r['settled_native_side']);k=int(r['control_side']==r['settled_native_side']);pick=h['pick']
            groups[key].append(dict(zip(FIELDS,[int(r['week']),r['game_id'],r['kickoff_utc'],r['market'],r['horizon'],mode,r['quote_utc'],r['target_utc'],int(r['signed_seconds_from_target']),r['status'],pick,r['yes_label'] if r['control_side']=='YES' else r['no_label'],n,k,r['ticker'],r['original_source_model_issue_utc'],r['original_source_side_issue_utc'],offered(r,'yes'),offered(r,'no'),r['source_sha256']])))
    if frontier:
        import importlib.util
        spec=importlib.util.spec_from_file_location('frontier_merge',Path(__file__).with_name('frontier_merge.py'))
        merge=importlib.util.module_from_spec(spec);spec.loader.exec_module(merge)
        merge.apply(frontier,groups,ranks)
    out.mkdir(parents=True,exist_ok=True);ordered=[]
    for key,rr in groups.items():
        ranks[key].sort()
        assert len(rr)==len({r['game'] for r in rr})==193 and len(ranks[key])==5
        eligible=[r for r in rr if r['correct'] is not None]
        assert [sum(r['correct'] for r in eligible),len(eligible),sum(r['control_correct'] for r in eligible)]==ranks[key][0][2:5],key
        assert all(not r['quote'] or stamp(r['quote'])<stamp(r['kickoff']) for r in rr)
        ordered.extend(sorted(rr,key=lambda r:(r['kickoff'],r['game'])))
    strings=[];index={}
    def intern(x):
        if x not in index:index[x]=len(strings);strings.append(x)
        return index[x]
    compact=[[intern(r[f]) if f not in NUMBER else r[f] for f in FIELDS] for r in ordered]
    with open(out/'season-contract-ledger.csv.gz','wb') as raw:
        with gzip.GzipFile(filename='',mode='wb',fileobj=raw,mtime=0) as gz:
            with io.TextIOWrapper(gz,encoding='utf8',newline='') as buf:
                writer=csv.DictWriter(buf,FIELDS);writer.writeheader();writer.writerows(ordered)
    payload=dict(fields=FIELDS,stringFields=[i for i,f in enumerate(FIELDS) if f not in NUMBER],strings=strings,rows=compact,ranks={'|'.join(k):v for k,v in ranks.items()})
    (out/'season-data.js').write_text('window.NFL_SEASON='+json.dumps(payload,ensure_ascii=True,separators=(',',':'))+';\n')
    counts=dict(fixture_price_market_rows=len(ordered),populations=len(groups),ranked_settings=sum(map(len,ranks.values())),priced_rows=sum(bool(r['quote']) for r in ordered),priced_rows_with_both_payouts=sum(bool(r['offer_a'] and r['offer_b']) for r in ordered),held_graded_rows=sum(r['correct'] is not None for r in ordered))
    (out/'season-checks.json').write_text(json.dumps(counts,indent=2)+'\n');print(counts)
if __name__=='__main__':build(*map(Path,sys.argv[1:]))

