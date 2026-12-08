"""Restore previously issued picks and attach separately observed native winner YES offers."""
from fractions import Fraction

from forward_slate import terms_id
from odds_current import normalized_pairs
from t15_forward_board import instant


def enrich(entry, fixtures, observations, seed):
    """Call after preserve_prior_previews; return the same entry. Each quote retains its original clock."""
    if seed.get('schema')!='NFL_ODDS_PREGAME_CARRY_R1':
        raise ValueError('Unknown seed schema')
    now=instant(entry['issued_utc'])
    eligible=instant(seed['board_issued_utc'])<=now
    prior={(r['game_id'],r['market']):r for r in seed['rows']} if eligible else {}
    fixture_map={f['game_id']:f for f in fixtures}
    for row in entry['rows']:
        gid,market=row['game_id'],row['market']
        f=fixture_map[gid];p=prior.get((gid,market))
        if p and (p['away']!=f['away'] or p['home']!=f['home'] or instant(p['start'])!=instant(f['scheduled_start_utc'])):
            p=None
        if p and p['saved_pick'] and p['ticker'] and p['paired_source_sha256']:
            q=instant(p['saved_quote_utc']); issued=instant(p['saved_issue_utc']);tip=instant(p['start'])
            existing=row.get('quote_observed_utc') if row.get('pick') else None
            if q<=issued<=now and issued<tip and (not existing or instant(existing)<q or (instant(existing)==q and row.get('issue_class')=='PRIOR_PREVIEW_REFRESH_BLOCKED' and issued>instant(row['issued_utc']))):
                pair=p.get('pair') or {}
                y_label=pair.get('yes_label');n_label=pair.get('no_label')
                if (pair.get('ticker')!=p['ticker'] or not y_label or not n_label or p['saved_pick'] not in (y_label,n_label)
                        or pair.get('terms_id')!=terms_id(p['ticker'],y_label,n_label)):
                    raise ValueError('Carry seed lacks a complete matching ticker and signed terms')
                y,n=(Fraction(pair[k]) for k in ('yes_ask_usd','no_ask_usd'))
                if (min(y,n)<=0 or max(y,n)>1 or Fraction(pair['yes_gross_payout'])!=1/y
                        or Fraction(pair['no_gross_payout'])!=1/n or Fraction(pair['lower_gross_payout'])!=1/max(y,n)
                        or pair['market_control_pick']!=(y_label if y>n else n_label)):
                    raise ValueError('Carry seed paired payout or shorter-payout control mismatch')
                for k in ('prior_pick_gross_payout','market_control_side','prior_market_control_pick','provider_markets','potentially_competing',
                          'chosen_side','yes_ask','no_ask','yes_payout','no_payout','native_ticker','yes_gross_payout_rounded','no_gross_payout_rounded',
                          'pick_gross_payout_rounded','shorter_gross_payout_pick','terms_sha256','quote_sha256','selected','reported_ticker','signed_terms'):
                    row.pop(k,None)
                row.update(pair)
                row.update(quote_source=p['saved_source'],chosen_side='YES' if p['saved_pick']==y_label else 'NO',
                           market_control_side='YES' if y>n else 'NO',complete_native_menu=False)
                probability=p['saved_probability']
                row.update(pick=p['saved_pick'],probability=float(probability.rstrip('%'))/100 if probability else None,
                    ticker=p['ticker'],issued_utc=p['saved_issue_utc'],forecast_issued_utc=p['original_forecast_utc'] or None,
                    quote_observed_utc=p['saved_quote_utc'],catalog_sha256=[p['paired_source_sha256']],source_quote_or_snapshot_utc=p['saved_quote_utc'],
                    issue_class='PRIOR_PREVIEW_REFRESH_BLOCKED',status='Prior published paired pregame issue',
                    prior_market_control_pick=p['last_paired_control'] or p['control'],prior_pick_gross_payout=p['price'],
                    retained_prior_source=p['saved_source'],retained_prior_paired_quote_utc=p['saved_quote_utc'],retained_prior_paired_issue_utc=p['saved_issue_utc'])
        if market!='winner' or not row.get('pick'):
            continue
        book=normalized_pairs(f,'winner',observations.get(gid) or {})
        found=[v for v in book['indicative_sides'].values() if v['side']=='yes' and v['label']==row['pick']]
        r=(observations.get(gid) or {}).get('receipt') or {}
        if len(found)==1 and r.get('received_utc') and instant(found[0]['quote_utc'])<=instant(r['received_utc'])<=now:
            v=found[0]
            row.update(provider_one_sided_side='YES',provider_one_sided_ticker=v['ticker'],provider_one_sided_utc=v['quote_utc'],
                provider_one_sided_price=f"{float(Fraction(v['gross_payout'])):.2f}",provider_one_sided_label=v['label'],
                provider_one_sided_received_utc=r['received_utc'],provider_one_sided_source_sha256=v['source'],
                provider_one_sided_status='Current team YES quote; separate native order from paired winner control')
        elif p and p['provider_one_sided_ticker'] and p['saved_pick']==row['pick'] and instant(p['provider_one_sided_utc'])<=instant(p['received_utc'])<=now:
            row.update(provider_one_sided_side='YES',provider_one_sided_ticker=p['provider_one_sided_ticker'],provider_one_sided_utc=p['provider_one_sided_utc'],
                provider_one_sided_price=p['provider_one_sided_price'],provider_one_sided_label=p['saved_pick'],
                provider_one_sided_received_utc=p['received_utc'],provider_one_sided_source_sha256=p['response_sha256'],
                provider_one_sided_status='Earlier team YES quote retained with its original observation clock')
    return entry
