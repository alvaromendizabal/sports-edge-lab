"""Carry signed same-contract evidence into the next NFL return, including its original clocks."""
import csv,json,re
from fractions import Fraction
from datetime import timedelta
from nfl_odds_source import dt
from t15_support import digest,atomic


def add_live_parent(candidates,parent,public):
    ledger=parent/'public/asof-t15-ledger.csv' if parent else None
    report={'source_run':parent.name if parent else None,'examined':0,'eligible':0,'changed_kickoff':0,'reused_without_newer_source':0}
    if ledger and ledger.is_file():
        report['source_sha256']=digest(ledger.read_bytes())
        seen=set()
        with ledger.open(newline='') as stream:
            for row in csv.DictReader(stream):
                key=row['game_id'],row['market']; report['examined']+=1
                if key in seen:raise ValueError('Duplicate fixture-market in confirmed latest owner return')
                seen.add(key)
                if not row.get('ticker') or not row.get('provider_snapshot_utc') or not re.fullmatch('[a-f0-9]{64}',row.get('provider_raw_sha256','')):continue
                cutoff,tip,quote=map(dt,(row['cutoff_utc'],row['official_kickoff_utc'],row['provider_snapshot_utc']))
                if cutoff!=tip-timedelta(minutes=15) or quote>cutoff:raise ValueError('Invalid signed T-15 parent clock')
                group=candidates[key]
                # Current schedule evidence supersedes the parent only where it documents a change.
                kicks={dt(r['official_kickoff_utc']) for r in group if r.get('official_kickoff_utc')}
                if kicks and tip not in kicks:
                    report['changed_kickoff']+=1
                    continue
                if row['status']=='verified native exact grade':row['status']='matched nearest-pregame grade'
                # Recompute all policy selections against the invocation's own ledger.
                for field in tuple(row):
                    if field.startswith(('incumbent_','weekly_')):row.pop(field)
                report['eligible']+=1
                if not any(r.get('provider_snapshot_utc') and r.get('ticker') and dt(r['provider_snapshot_utc'])>=quote for r in group):
                    report['reused_without_newer_source']+=1
                # Preserve a complete signed settlement for the very same observation.
                # Timestamps, source body, ticker, prices and both sides must match. A newly
                # seen quote or stronger native certification keeps its normal precedence.
                def same_observation(c):
                    return (c.get('ticker')==row['ticker'] and c.get('provider_raw_sha256')==row['provider_raw_sha256']
                            and c.get('provider_snapshot_utc') and dt(c['provider_snapshot_utc'])==quote
                            and c.get('control_side')==row.get('control_side')
                            and all(c.get(k) and row.get(k) and Fraction(str(c[k]))==Fraction(str(row[k])) for k in ('yes_gross','no_gross')))
                matches=[c for c in group if same_observation(c)]
                boolflag=lambda v: str(v).lower() in ('true','1')
                advanced=any(boolflag(c.get('native_marketwide_certified')) and not boolflag(row.get('native_marketwide_certified')) for c in matches)
                contradiction=any(c.get('settled_native_side') in ('YES','NO') and c['settled_native_side']!=row.get('settled_native_side') for c in matches)
                if contradiction and row.get('settled_native_side') in ('YES','NO'):
                    raise ValueError('Conflicting settled sides on an identical signed market observation')
                if matches and not advanced and row.get('settled_native_side') in ('YES','NO') and row.get('settlement_sha256'):
                    report['original_settlement_receipts_retained']=report.get('original_settlement_receipts_retained',0)+1
                    group.insert(0,row)
                else:
                    group.append(row)
    atomic(public/'latest-native-ledger-binding.json',json.dumps(report,sort_keys=True).encode())
    return report


def reprice_saved(public,parent,bundle,progress):
    """Revalue only held forecasts on their original signed contract, with the original cutoffs."""
    from fractions import Fraction
    import gzip,io
    path=(parent/'public/asof-t15-ledger.csv') if parent else None
    if path and path.is_file():
        raw=path.read_bytes();source=parent.name
    else:
        raw=gzip.decompress(bundle.read('owner-census/signed-ledger-fallback.csv.gz'))
        source=bundle.data('owner-lineage.json')['acquired_forecast_checkpoint']
    records=[r for r in csv.DictReader(io.StringIO(raw.decode())) if r['season']=='2026']
    results=[];dist={}
    for r in records:
        result=dict(game_id=r['game_id'],market=r['market'],ticker=r['ticker'],cutoff_utc=r['cutoff_utc'],
                    source_quote_utc=r['provider_snapshot_utc'],forecast_issued_utc=r['original_model_issue_utc'],
                    original_side_issued_utc=r['original_side_issue_utc'],saved_side=r['model_side'],
                    matched_control=r['control_side'],settled_side=r['settled_native_side'],signed_gross_payout='',net_return_per_unit='')
        y,n=r.get('yes_gross'),r.get('no_gross')
        if not (r['ticker'] and y and n and r['model_side'] in ('YES','NO') and r['control_side'] in ('YES','NO') and r['provider_snapshot_utc']):
            reason='Original contract, paired price or saved side unavailable'
        elif dt(r['provider_snapshot_utc'])>dt(r['cutoff_utc']):
            raise ValueError('Parent pre-fit repricing crossed the official cutoff')
        elif r['original_model_issue_utc'] and dt(r['original_model_issue_utc'])>dt(r['provider_snapshot_utc']):
            reason='Forecast after historical quote'
        else:
            yes,no=Fraction(y),Fraction(n)
            if min(yes,no)<1:raise ValueError('Invalid signed gross payout')
            if yes!=no and r['control_side']!=('YES' if yes<no else 'NO'):raise ValueError('Signed fixed control differs from shorter payout')
            gross=yes if r['model_side']=='YES' else no
            result['signed_gross_payout']=str(gross)
            if r['settled_native_side'] in ('YES','NO'):
                result['net_return_per_unit']=str(gross-1 if r['model_side']==r['settled_native_side'] else -1)
            reason='Repriced original signed selection'
        result['disposition']=reason
        dist[reason]=dist.get(reason,0)+1;results.append(result)
    from owner import rows_csv
    write_path=public/'pre-fit-saved-repricing.csv';atomic(write_path,rows_csv(results))
    receipt={'source_run':source,'source_ledger_sha256':digest(raw),'reviewed':len(results),'dispositions':dist,
             'rows_sha256':digest(write_path.read_bytes()),'new_fits':0,'new_market_calls':0,'new_issues':0}
    atomic(public/'pre-fit-saved-repricing.json',json.dumps(receipt,sort_keys=True).encode())
    progress('Saved game-market forecasts checked',len(results),len(results))
    return receipt
