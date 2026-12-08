"""Expand the immutable historical research panels with the newly checked owner return."""
import csv,gzip,hashlib,io,json,zipfile
from collections import defaultdict
from datetime import datetime
from fractions import Fraction
from pathlib import Path
from zoneinfo import ZoneInfo
from replay import clock,read,write

def latest_inputs(a,l,neighbors,baselines,offsets,providers,old_targets):
    with zipfile.ZipFile(a.current/'signed_science.zip') as z:
        receipt=json.loads(z.read(l+'/owner-receipt.json'))
        def member(path):
            raw=z.read(l+'/'+path);pin=receipt['members'][path];assert len(raw)==pin['bytes'] and hashlib.sha256(raw).hexdigest()==pin['sha256']
            return raw
        def table(path):
            b=member(path);return list(csv.DictReader(io.StringIO((gzip.decompress(b) if path.endswith('.gz') else b).decode())))
        signed=table('science/archive_target_coverage.csv.gz')
        grades=table('science/archive_model_scorecards.csv.gz')
        holds=table('science/provider_validation_rows.csv')
        hist=json.loads(member('state/provider_history.json'));score=json.loads(member('state/official_score_clocks.json'));fx={r['game_id']:r for r in table('science/fixtures.csv')}
        assert set(old_targets).issubset({(r['gid'],r['m'],r['level']) for r in signed}) or len(holds)>0
    targets={(r['gid'],r['m'],r['level']):r for r in signed};filled=[]
    for x in holds:
        g,m=x['game_id'],x['market'];k=g,m,'provider_observed'
        if x['policy']!='saved_points_else_earlier_scores' or k in baselines or not x['actual'] or not x['control']:continue
        assert k in targets;t=targets[k];f=fx[g];q=hist[g][m];sel=q['selection'];pos,neg=(f['home'],f['away']) if m=='winner' else ('YES','NO')
        assert x['cutoff'] and clock(f['cutoff_utc'])==clock(q['cutoff'])==clock(x['cutoff'])
        assert x['source_sha256']==q['source_sha256'] and clock(q['quote_time'])<=clock(q['snapshot_time'])<=clock(q['cutoff'])
        assert x['actual']==t['actual'] and x['control']==t['control'] and t['positive']==pos and sel['provider_contract_id']==x['provider_key']
        ticker=sel['ticker'] or sel['provider_contract_id']; p=Fraction(sel['no_gross'])/(Fraction(sel['yes_gross'])+Fraction(sel['no_gross']))
        if m=='winner' and sel['yes_team']!=pos:
            assert sel['no_team']==pos;p=1-p
        xref=dict(game_id=g,market=m,evidence='provider_observed',ticker=ticker,positive=pos,negative=neg,actual=x['actual'],control=x['control'],cutoff=q['cutoff'])
        cut=clock(q['cutoff']);wk=lambda utc:datetime.fromtimestamp(clock(utc),ZoneInfo('America/Los_Angeles')).isocalendar()[:2]
        same=[r['weekly_freeze'] for r in neighbors if wk(r['cutoff_utc'])==wk(q['cutoff'])]
        assert len(set(same))==1 and clock(same[0])<=cut
        s=score.get(g,{});settled=''
        if s.get('source')=='native_final_margin_and_total' and len(set(s.get('source_hashes',[])))>=2 and s['home']==f['home'] and s['away']==f['away'] and int(s['home_points'])==int(f['home_final']) and int(s['away_points'])==int(f['away_final']) and cut<clock(s['available_at']):
            settled=s['available_at']
        latest_prices=read(a.added_features) if a.added_features and a.added_features.is_file() else []
        extras=next((r for r in latest_prices if r['league']==l and r['game_id']==g and r['market']==m),{})
        base=dict(xref,fixed_leave_out=extras.get('fixed_leave_out',''))
        baselines[k]=base;offsets[k]=dict(xref,settled_at=settled,probabilities=json.dumps([None,None,float(extras['stack16']) if extras.get('stack16') else None,None]))
        providers[g,m]=dict(sel,provider_contract_id=sel['provider_contract_id'])
        neighbors.append(dict(xref,kalshi=x['control'],selected_p=str(float(p)),home=f['home'],away=f['away'],cutoff_utc=q['cutoff'],selected_quote_utc=q['quote_time'],weekly_freeze=same[0],original_points_issue_at=f.get('original_points_issue_at') or '',original_side_issue_at=''))
        filled.append(k)
    return targets,grades,filled,receipt
