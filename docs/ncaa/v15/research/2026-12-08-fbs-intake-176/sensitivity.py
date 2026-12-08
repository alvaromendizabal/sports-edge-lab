"""Apply the two changed historical choices to previously signed held NCAA spread votes."""
import argparse
import json
from collections import defaultdict
from pathlib import Path
from replay import SOURCES, clock, digest, rate_interval, read, write

def check(root,out):
    dirs=root/'research/2026-12-07-2230-repricing'
    inputs=[out/'prior-selection-check.csv',root/SOURCES['curves'],root/SOURCES['contracts'],dirs/'study.json',dirs/'ncaam-decisions.csv.gz']
    changed=[r for r in read(inputs[0]) if r['original_choice']!=r['choice_on_recap_witnessed_inputs']]
    assert {(r['league'],r['market'],r['selector'],r['original_choice'],r['choice_on_recap_witnessed_inputs']) for r in changed}=={
        ('ncaam','spread',p,'adaptive_curve','half_fixed_market') for p in ('regular','equal')}
    org={(r['game_id'],r['evidence'],r['arm']):r for r in read(inputs[1]) if r['division']=='ncaam' and r['market']=='spread' and r['arm'] in ('regular','equal')}
    source={(r['game_id'],r['evidence']):r for r in read(inputs[2]) if r['division']=='ncaam' and r['market']=='spread'}
    order=json.loads(inputs[3].read_text())['candidate_order']
    new=order.index('half_fixed_market'); old=order.index('adaptive_curve')
    outcomes=[]
    for r in read(inputs[4]):
        if r['market']!='spread':continue
        g,e=r['game_id'],r['evidence'];sel=source[g,e]
        assert (sel['actual'],sel['kalshi'])==(r['actual'],r['control']) and r['ticker'] in (sel['contract'],sel['native_ticker'])
        assert clock(sel['cutoff_utc'])==clock(r['cutoff'])
        def vote(i):return r['positive'] if r['positive_picks_bitmap'][i]=='1' else r['negative']
        actual=r['actual'];control=r['control'];current=vote(new);original=vote(old)
        assert all(org[g,e,p]['pick']==original for p in ('regular','equal'))
        direct=r['source_bitmap'][new]=='C'
        assert (direct and clock(r['curve_quote_utc'])<=clock(r['curve_snapshot_utc'])<=clock(r['cutoff'])) or (not direct and current==control)
        outcomes.append(dict(game_id=g,evidence=e,contract=sel['contract'],ticker=r['ticker'],cutoff_utc=r['cutoff'],selected_quote_utc=r['selected_quote_utc'],
            curve_quote_utc=r['curve_quote_utc'] if direct else '',new_pick=current,previous_pick=original,control=control,actual=actual,route='direct' if direct else 'market fallback',original_policy_issue_utc=''))
    assert len(outcomes)==len(source) and len({(r['game_id'],r['evidence']) for r in outcomes})==len(source)
    panels=defaultdict(list)
    for r in outcomes:panels[r['evidence']].append(r)
    cards=[]
    for e,rows in sorted(panels.items()):
        n=len(rows);c=sum(r['new_pick']==r['actual'] for r in rows);o=sum(r['previous_pick']==r['actual'] for r in rows);k=sum(r['control']==r['actual'] for r in rows)
        a=sum(r['new_pick']==r['actual']!=r['control'] for r in rows);b=sum(r['new_pick']!=r['actual']==r['control'] for r in rows)
        direct=sum(r['route']=='direct' for r in rows);lo,hi=rate_interval(c,n)
        assert c-k==a-b
        cards.append(dict(division='ncaam',market='spread',evidence=e,phase_selectors='regular and equal',selected='half_fixed_market',prior_selector_choice='adaptive_curve',
            model_correct=c,prior_choice_correct=o,kalshi_correct=k,graded=n,finals=2014,missing=2014-n,direct=direct,fallback=n-direct,model_only=a,kalshi_only=b,
            changes_vs_prior_choice=sum(r['new_pick']!=r['previous_pick'] for r in rows),wilson95_low=lo,wilson95_high=hi,extra_correct_for_70=max(0,(7*n+9)//10-c)))
    write(out/'dated-prior-spread-sensitivity.csv',cards);write(out/'dated-prior-spread-decisions.csv.gz',outcomes)
    receipt=dict(registration='540a88826cddc7156446066c0ed9ce2706023138',decisions=len(outcomes),scores=len(cards),changed_choices=2,reused_choices=16,
        prospective_issues=0,canonical_promotions=0,source_sha256={p.name:digest(p.read_bytes()) for p in inputs},
        result_sha256={n:digest((out/n).read_bytes()) for n in ('dated-prior-spread-sensitivity.csv','dated-prior-spread-decisions.csv.gz')})
    (out/'prior-sensitivity-verification.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
    print(cards)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('repo',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
    check(a.repo/'docs/ncaa/v15',a.out)
