"""Build the authorized rounded clinical research view; no private inputs or fits."""
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import argparse
import html
import json
import math
import re

ROOT = Path(__file__).resolve().parent
PT = ZoneInfo('America/Los_Angeles')
TEAMS = {'ARI':'Arizona Cardinals','ATL':'Atlanta Falcons','BUF':'Buffalo Bills','CAR':'Carolina Panthers','CHI':'Chicago Bears','CIN':'Cincinnati Bengals','CLE':'Cleveland Browns','DAL':'Dallas Cowboys','DEN':'Denver Broncos','DET':'Detroit Lions','GB':'Green Bay Packers','HOU':'Houston Texans','JAX':'Jacksonville Jaguars','KC':'Kansas City Chiefs','LA':'Los Angeles Rams','LAC':'Los Angeles Chargers','MIA':'Miami Dolphins','MIN':'Minnesota Vikings','NE':'New England Patriots','NO':'New Orleans Saints','NYG':'New York Giants','PHI':'Philadelphia Eagles','PIT':'Pittsburgh Steelers','SEA':'Seattle Seahawks','SF':'San Francisco 49ers','TB':'Tampa Bay Buccaneers','TEN':'Tennessee Titans','WAS':'Washington Commanders'}

def team(value): return 'LAR' if value == 'LA' else value
def pt(value): return datetime.fromisoformat(value.replace('Z','+00:00')).astimezone(PT).strftime('%a, %b %-d, %-I:%M %p PT')
def signed(value): return ('+' if value >= 0 else '−') + f'{abs(value):.1f}'
def esc(value): return html.escape(str(value),quote=True)

def validate(data):
    assert data['schema']=='nfl.selected-saved-clinical-board/1'
    assert data['owner']=='NFL' and data['product']=='Spread & Totals'
    assert data['release']=='N222R6' and data['week']==13 and data['season']==2026
    assert data['status']=='SAVED_EARLY_RESEARCH_FROM_PARTIAL_RUN'
    assert data['winner_probability_kind']=='UNCALIBRATED_SCORE_LAW_TEAM_WIN_MARGINAL'
    assert data['selection_basis']=='EXPOSED_2026_WITHIN_HORIZON_FULL_COMPLETED_CENSUS_CRPS'
    assert not data['current_champion_claim'] and not data['provider_quotes_refreshed'] and not data['all_legacy_inputs_fresh']
    assert (data['new_fit_units'],data['reused_fit_units'],data['optimizer_calls'])==(0,112,0)
    assert data['nominal_horizon_qualified_issues']==data['current_native_kalshi_positions']==0
    assert data['saved_game_count']==14 and data['saved_forecast_rows']==56
    assert len(data['games'])==14 and len({g['id'] for g in data['games']})==14
    assert set(data['model_roles'])=={'CL24-M','CL24-T','CL90-M','CL90-T'}
    issue=datetime.fromisoformat(data['forecast_issue_utc'])
    assert issue.tzinfo is not None
    for game in data['games']:
        assert game['id']==f'2026_13_{game["away"]}_{game["home"]}'
        assert game['away'] in TEAMS and game['home'] in TEAMS and game['away']!=game['home']
        kickoff=datetime.fromisoformat(game['kickoff_utc']);assert kickoff.tzinfo and kickoff>issue
        assert set(game['horizons'])=={'T24H','T90M'}
        for horizon,forecast in game['horizons'].items():
            assert forecast['issued_utc']==forecast['effective_cutoff_utc']==data['forecast_issue_utc']
            nominal=datetime.fromisoformat(forecast['nominal_cutoff_utc'])
            assert issue<nominal<kickoff
            assert (kickoff-nominal).total_seconds()==(86400 if horizon=='T24H' else 5400)
            assert forecast['provisional'] is True and forecast['status']=='PROVISIONAL_BEFORE_NOMINAL_HORIZON'
            assert forecast['all_legacy_inputs_fresh'] is False
            assert forecast['native_market_position'] is None and forecast['native_market_price'] is None
            margin,total=forecast['margin'],forecast['total']
            for key,target in (('margin',margin),('total',total)):
                assert target['model_role']==('CL24-' if horizon=='T24H' else 'CL90-')+('M' if key=='margin' else 'T')
                assert all(isinstance(target[k],(int,float)) and math.isfinite(target[k]) for k in ('mean','q10','q50','q90'))
                assert target['q10']<=target['q50']<=target['q90']
            assert 0<=total['mean']<=200 and abs(margin['mean'])<=100
            assert margin['mean_orientation']=='AWAY_MINUS_HOME'
            assert margin['expected_favorite']==(game['away'] if margin['mean']>0 else game['home'])
            probabilities=[margin[k] for k in ('away_win_percent','home_win_percent','equal_score_percent')]
            assert all(0<=p<=100 for p in probabilities) and abs(sum(probabilities)-100)<=.151
            winner=margin['team_win_marginal'];assert winner['team'] in (game['away'],game['home'])
            chosen=margin['away_win_percent'] if winner['team']==game['away'] else margin['home_win_percent']
            assert winner['percent']==chosen and chosen==max(probabilities[:2])
    raw=json.dumps(data)
    for forbidden in ('/home/','s3://','arn:aws:','N222/T24H/','N222/T90M/','source_sha256','candidate','fit_key','secret_access_key','token='):
        assert forbidden not in raw,forbidden
    assert not re.search(r'\b[0-9a-f]{64}\b',raw)
    return data

def game_card(game,horizon='T24H'):
    f=game['horizons'][horizon];m=f['margin'];t=f['total'];w=m['team_win_marginal']
    return f'''<article class="game" data-game="{esc(game['id'])}" data-horizon="{horizon}"><header class="gamehead"><div><div class="kicker">Saved Week 13 matchup</div><h3>{team(game['away'])}<small>at</small>{team(game['home'])}</h3><time datetime="{esc(game['kickoff_utc'])}">{esc(pt(game['kickoff_utc']))}</time></div><div class="teamdots" aria-hidden="true"><b>{team(game['away'])}</b><b>{team(game['home'])}</b></div></header><div class="metrics"><div class="metric"><label>Score-law lean</label><strong class="team">{team(w['team'])}</strong><span class="sub">Team-win marginal below</span></div><div class="metric"><label>Model favorite / margin</label><strong><span class="unit">{team(m['expected_favorite'])} by</span> {abs(m['mean']):.1f}</strong><span class="sub">{signed(m['mean'])} away − home</span></div><div class="metric"><label>Expected total</label><strong>{t['mean']:.1f}</strong><span class="sub">Combined points</span></div></div><div class="probline"><span>Score-law P({team(w['team'])} wins) <b>{w['percent']:.1f}%</b></span><span class="rawpill">UNCALIBRATED</span></div><div class="marketrow"><span>Kalshi position / price</span><b>Unavailable · no matched adapter</b></div><details class="gdetails"><summary>Model roles, ranges &amp; clocks</summary><dl><div><dt>Margin / total roles</dt><dd>{m['model_role']} / {t['model_role']}</dd></div><div><dt>Actual issue · Pacific</dt><dd>{esc(pt(f['issued_utc']))}</dd></div><div><dt>Nominal cutoff · not reached at issue</dt><dd>{esc(pt(f['nominal_cutoff_utc']))}</dd></div><div><dt>Input status</dt><dd>Inherited inputs not all fresh</dd></div><div><dt>Margin 10th–90th percentiles</dt><dd>{signed(m['q10'])} to {signed(m['q90'])} away − home</dd></div><div><dt>Total 10th–90th percentiles</dt><dd>{t['q10']:.0f}–{t['q90']:.0f} points</dd></div></dl><p>Early provisional research selected on exposed 2026 outcomes. These are score-law outputs; no current priced spread or over/under position is available.</p></details></article>'''

def render(data):
    validate(data)
    template=(ROOT/'board.template.html').read_text()
    cards='\n'.join(game_card(game) for game in data['games'])
    links=[]
    for i in range(7):
        games=data['games'][i*2:i*2+2]
        label=' · '.join(team(g['away'])+' at '+team(g['home']) for g in games)
        links.append(f'<a class="sheet" href="phone/week13-clinical-{i+1:02d}.png"><b>Sheet {i+1} ↗</b><span>{label}</span><span>Both early model views · 1080 × 1920</span></a>')
    encoded=json.dumps(data,sort_keys=True,separators=(',',':'),ensure_ascii=False).replace('</','<\\/')
    result=template.replace('__INITIAL_CARDS__',cards).replace('__PHONE_LINKS__',''.join(links)).replace('__BOARD_DATA__',encoded).replace('__TEAM_NAMES__',json.dumps(TEAMS,sort_keys=True))
    assert not re.search(r'__(?:INITIAL_CARDS|PHONE_LINKS|BOARD_DATA|TEAM_NAMES)__',result)
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    data=json.loads((ROOT/'board.json').read_text());result=render(data)
    if args.check:
        assert (ROOT/'index.html').read_text()==result,'Generated HTML differs'
        print('PASS: 14 games, 56 selected rows, original clocks, probability arithmetic, explicit gaps, deterministic HTML')
    else:
        (ROOT/'index.html').write_text(result)
        print('Rendered self-contained NFL clinical research board: 14 games / 56 selected rows')
