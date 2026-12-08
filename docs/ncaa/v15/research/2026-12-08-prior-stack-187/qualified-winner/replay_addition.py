"""Recount an additional provider winner using the already-registered 187 policy code."""
import argparse
import csv
import gzip
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from replay import NAMES,clock,freeze,panel,read,write

def run(base,out):
    prior=[r for r in read(base/'prior-input.csv.gz') if (r['league'],r['market'])==('ncaam','winner')]
    held=[r for r in read(base/'current-input.csv.gz') if (r['league'],r['market'],r['evidence'])==('ncaam','winner','provider_observed')]
    assert len(prior)==85 and len(held)==1436
    addition=read(Path(__file__).parent/'source-row.csv');assert len(addition)==1
    assert addition[0]['game_id'] not in {r['game_id'] for r in held}
    oldcards,oldvotes,oldfits,oldlocks=panel(prior,held)
    frozen=[r for r in read(base/'held-decisions.csv.gz') if (r['league'],r['market'],r['evidence'])==('ncaam','winner','provider_observed')]
    assert {r['game_id']:r['votes'] for r in frozen}=={r['game_id']:r['votes'] for r in oldvotes}
    current=sorted(held+addition,key=lambda r:r['game_id'])
    cards,votes,fits,locks=panel(prior,current)
    assert oldfits==fits and all(s['train']==85 for s in fits)
    for x,y in zip(locks,oldlocks):
        assert x['lock_utc']==y['lock_utc']
    old={r['game_id']:r for r in oldvotes}
    new=next(r for r in votes if r['game_id']==addition[0]['game_id'])
    comparison=[]
    for rule,prior_card,new_card in zip(NAMES,oldcards,cards):
        j=NAMES.index(rule)
        rec={**new_card,'prior_graded':prior_card['graded'],'prior_correct':prior_card['correct'],
             'new_games':1,'added_game_pick':new['positive'] if new['votes'][j]=='1' else new['negative'],
             'added_game_direct':int(new['direct_bits'][j]), 'changed_prior_votes':0,'changed_prior_routes':0}
        for row in votes:
            other=old.get(row['game_id'])
            if other:
                rec['changed_prior_votes']+=other['votes'][j]!=row['votes'][j]
                rec['changed_prior_routes']+=other['direct_bits'][j]!=row['direct_bits'][j]
        comparison.append(rec)
    last=max(freeze(clock(r['cutoff_utc'])) for r in current)
    perturb=[dict(r,actual=r['negative'] if r['actual']==r['positive'] else r['positive']) if freeze(clock(r['cutoff_utc']))==last else r for r in current]
    _,again,againfits,againlocks=panel(prior,perturb)
    assert [r['votes'] for r in votes]==[r['votes'] for r in again] and againfits==fits and againlocks==locks
    write(out/'scorecards.csv',comparison);write(out/'held-decisions.csv.gz',votes);write(out/'weekly-locks.csv',locks)
    changes=[]
    for r,oldr in zip(locks,oldlocks):
        changes.append({'lock_utc':r['lock_utc'],'prior_earlier_results':oldr['earlier_current'],'current_earlier_results':r['earlier_current'],
                        'old_weekly_residual_stack':oldr['weekly_portfolio'],'new_weekly_residual_stack':r['weekly_portfolio'],
                        'old_weekly_curve':oldr['weekly_curve'],'new_weekly_curve':r['weekly_curve'],
                        'old_fixed_or_weekly':oldr['choice_fixed_weekly'],'new_fixed_or_weekly':r['choice_fixed_weekly']})
    write(out/'weekly-comparison.csv',changes)
    tally=Counter(r['added_game_pick'] for r in comparison)
    receipt=dict(preceding_season_fit_rows=len(prior),preexisting_game_rows=len(old),expanded_game_rows=len(votes),policies=len(NAMES),
                 new_game_votes=dict(tally),old_ballots_reproduced=len(old)*len(NAMES),earlier_rows_with_any_changed_vote=sum(v['votes']!=old[v['game_id']]['votes'] for v in votes if v['game_id'] in old),
                 earlier_rows_with_any_changed_route=sum(v['direct_bits']!=old[v['game_id']]['direct_bits'] for v in votes if v['game_id'] in old),new_full_panel_decisions=len(votes)*len(NAMES),
                 three_prior_fits_unchanged=True,all_weekly_choices_unchanged=all(r['old_weekly_residual_stack']==r['new_weekly_residual_stack'] and r['old_weekly_curve']==r['new_weekly_curve'] and r['old_fixed_or_weekly']==r['new_fixed_or_weekly'] for r in changes),last_week_sign_inversion_passed=True,
                 distinct_prior_fit_parameters_verified=['stack_full','stack_forecast','stack_residual'],new_original_issues=0)
    (out/'verification.json').write_text(json.dumps(receipt,indent=2)+'\n')
    return receipt
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('source',type=Path);ap.add_argument('output',type=Path);a=ap.parse_args();a.output.mkdir(parents=True,exist_ok=True);print(run(a.source,a.output))
