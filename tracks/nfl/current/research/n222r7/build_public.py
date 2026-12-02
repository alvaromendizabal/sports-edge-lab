"""Build a dated, selected-output NFL board from the reviewed public export."""
import argparse
import html
import json
import math
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HERE=Path(__file__).resolve().parent
PT=ZoneInfo('America/Los_Angeles')
TEAMS={'ARI':'Cardinals','ATL':'Falcons','BAL':'Ravens','BUF':'Bills','CAR':'Panthers','CHI':'Bears','CIN':'Bengals','CLE':'Browns','DAL':'Cowboys','DEN':'Broncos','DET':'Lions','GB':'Packers','HOU':'Texans','IND':'Colts','JAX':'Jaguars','KC':'Chiefs','LA':'Rams','LAC':'Chargers','LV':'Raiders','MIA':'Dolphins','MIN':'Vikings','NE':'Patriots','NO':'Saints','NYG':'Giants','NYJ':'Jets','PHI':'Eagles','PIT':'Steelers','SEA':'Seahawks','SF':'49ers','TB':'Buccaneers','TEN':'Titans','WAS':'Commanders'}

def esc(x): return html.escape(str(x),quote=True)
def stamp(x):
    if not x:return 'Unavailable'
    return datetime.fromisoformat(x.replace('Z','+00:00')).astimezone(PT).strftime('%b %-d · %-I:%M %p PT')
def abbr(t):return 'LAR' if t=='LA' else t
def number(n):return '—' if n is None else f'{n:.1f}'
def pct(n):return '—' if n is None else f'{n*100:.1f}%'

def validate(data):
    assert data['schema']=='nfl.public.selected-owner-r7/1'
    assert len(data['games'])==data['manifest_games']==14
    assert len({g['game_id'] for g in data['games']})==14
    ids={g['game_id'] for g in data['games']}
    for row in data['contracts']:
        assert row['game_id'] in ids and row['chosen_side'] in ('YES','NO')
        assert row['model'] in ('V13-C','EXP-E')
        assert abs(row['p_yes']+row['p_no']-1)<.00021
        assert row['primary_strike'] is True
        assert row['chosen_probability'] >= .4999  # displayed probabilities are rounded
        assert abs(row['chosen_probability'] - row['p_yes' if row['chosen_side']=='YES' else 'p_no']) < .00021
        assert row['price_display_status']=='DATED_OBSERVATION_NOT_LIVE_EXECUTABLE_QUOTE'
    for game in data['games']:
        assert len([f for f in game['clinical_forecasts'] if f['target']=='margin'])==1
        assert len([f for f in game['clinical_forecasts'] if f['target']=='total'])==1
    return data

def prediction(game,model):
    found=next((r for r in game['forecasts'] if r['model']==model),None)
    if found and found.get('expected_away_minus_home_margin') is not None and found.get('expected_combined_total') is not None:return found
    if model!='V13-C':return {}
    m=next((r for r in game['clinical_forecasts'] if r['target']=='margin'),{})
    t=next((r for r in game['clinical_forecasts'] if r['target']=='total'),{})
    away,home=m.get('p_away_win'),m.get('p_home_win')
    return dict(expected_away_minus_home_margin=m.get('mean'),expected_combined_total=t.get('mean'),
        predicted_winner=m.get('predicted_winner'),predicted_winner_probability=max(away,home) if away is not None and home is not None else None,
        margin_issued_utc=m.get('forecast_issued_utc'),total_issued_utc=t.get('forecast_issued_utc'),football_history_clock_utc=m.get('football_history_clock_utc'),market_feature_clock_utc=m.get('market_feature_clock_utc'))

def proposition(c):
    if c['target']=='winner':return f"{abbr(c['yes_variable'])} wins"
    variable='Combined points' if c['target']=='total' else f"{abbr(c['yes_variable'])} margin"
    return f"{variable} {c['yes_operator']} {c['strike_decimal']}"

def selected_contract(data,gid,model,target):
    rows=[r for r in data['contracts'] if r['game_id']==gid and r['model']==model and r['target']==target]
    assert len(rows)<=1,(gid,model,target)
    return rows[0] if rows else None

def contract_html(c,target):
    label={'winner':'Winner contract','margin':'Spread contract','total':'Total contract'}[target]
    if not c:return f'<div class="contract missing"><span class="eyebrow">{label}</span><strong>Unavailable</strong><p>No admitted contract at this capture.</p></div>'
    ask=c.get(c['chosen_side'].lower()+'_ask_usd')
    asktext=f'{ask*100:.0f}¢' if ask is not None else 'Unavailable'
    return f'<div class="contract"><span class="eyebrow">{label}</span><strong><i>{c["chosen_side"]}</i> {esc(proposition(c))}</strong><p>Model {pct(c["chosen_probability"])} <span>·</span> observed ask {asktext}</p><small>{esc(stamp(c["quote_seen_utc"]))}</small></div>'

def game_html(data,game,model):
    p=prediction(game,model);margin=p.get('expected_away_minus_home_margin');total=p.get('expected_combined_total');winner=p.get('predicted_winner')
    favorite=game['away'] if margin is not None and margin>=0 else game['home']
    margintext=f'{abbr(favorite)} by {abs(margin):.1f}' if margin is not None else 'Unavailable'
    wx=game.get('weather',{});weather=wx.get('game_window_summary',{});av=game.get('availability',{})
    venue=wx.get('venue_name') or 'Venue not in saved summary'
    conditions=[]
    if weather.get('temperature_c_mean') is not None:conditions.append(f'{weather["temperature_c_mean"]*9/5+32:.0f}°F')
    if weather.get('wind_mps_mean') is not None:conditions.append(f'{weather["wind_mps_mean"]*2.23694:.0f} mph wind')
    if wx.get('field_weather_exposure'):conditions.append(wx['field_weather_exposure'].replace('_',' ').lower())
    weathertext=' · '.join(conditions) or 'Game-window weather unavailable'
    clinical=sum(bool(t.get('clinical_observed')) for t in av.get('teams',[]))
    summary=f'Final designations: {clinical}/2 team reports. Missing reports do not mean healthy players.'
    scoretext=f'{abbr(game["away"])} {(total+margin)/2:.1f} · {abbr(game["home"])} {(total-margin)/2:.1f}' if total is not None and margin is not None else 'Unavailable'
    contracts=''.join(contract_html(selected_contract(data,game['game_id'],model,t),t) for t in ('winner','margin','total'))
    role='Validation-selected clinical' if model=='V13-C' else '2026 exploratory context'
    return f'''<article class="game" data-search="{esc(' '.join([game['away'],game['home'],TEAMS.get(game['away'],''),TEAMS.get(game['home'],''),game['game_id']]).lower())}" data-model="{model}"{' hidden' if model!='V13-C' else ''}>
    <div class="game-top"><span class="eyebrow">{esc(stamp(game['kickoff_utc']))}</span><span class="role">{role}</span></div>
    <h2>{abbr(game['away'])}<span>at</span>{abbr(game['home'])}</h2><p class="teams">{TEAMS.get(game['away'],game['away'])} at {TEAMS.get(game['home'],game['home'])}</p>
    <div class="scoreline"><div><span>Winner lean</span><b>{abbr(winner) if winner else '—'}</b><small>{pct(p.get('predicted_winner_probability'))} team-win marginal</small></div><div><span>Expected margin</span><b class="margin">{margintext}</b><small>Away minus home: {number(margin)}</small></div><div><span>Expected total</span><b>{number(total)}</b><small>Combined points</small></div></div>
    <p class="derived">Combined score means · {scoretext}</p><div class="contracts">{contracts}</div>
    <details><summary>Weather, availability &amp; source clocks</summary><p><b>{esc(venue)}</b><br>{esc(weathertext)}</p><p>{esc(summary)}</p><dl><dt>Margin issued</dt><dd>{esc(stamp(p.get('margin_issued_utc')))}</dd><dt>Total issued</dt><dd>{esc(stamp(p.get('total_issued_utc')))}</dd><dt>Football history clock</dt><dd>{esc(stamp(p.get('football_history_clock_utc')))}</dd><dt>Market-feature history clock</dt><dd>{esc(stamp(p.get('market_feature_clock_utc')))}</dd><dt>Weather observed</dt><dd>{esc(stamp(wx.get('source_as_of_utc')))}</dd><dt>Availability observed</dt><dd>{esc(stamp(av.get('source_as_of_utc')))}</dd></dl><p class="small">{'The branch was selected by equal-weight 2024/2025 distribution error. It is not a globally certified winner champion.' if model=='V13-C' else 'This expanded-context branch was selected using completed 2026 outcomes. Its historical results are selection-exposed.'} Winner marginals and contract probabilities are not independently calibrated. Displayed team scores combine the separate margin and total means; they are not a fitted joint score distribution.</p></details></article>'''

CSS='''*{box-sizing:border-box}html{color-scheme:dark;scroll-behavior:smooth}body{margin:0;background:#0a1519;color:#f3f1e8;font:16px/1.5 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}a{color:#8edecb}button,input{font:inherit}button{cursor:pointer}header,main,footer{max-width:1180px;margin:auto;padding:26px}.brand{display:flex;justify-content:space-between;gap:20px;padding-bottom:20px;border-bottom:1px solid #314247;font-size:12px;letter-spacing:.16em;font-weight:800}.brand em{color:#8edecb;font-style:normal}.hero{padding:55px 0 26px;max-width:900px}.eyebrow{font-size:12px;letter-spacing:.11em;text-transform:uppercase;font-weight:750;color:#9cafb2}.hero .eyebrow{color:#8edecb}.hero h1{font-size:clamp(46px,7vw,88px);line-height:1.03;letter-spacing:-.055em;margin:18px 0}.hero p{font-size:19px;color:#b4c2c2;max-width:720px}.stamp{display:inline-block;max-width:100%;border:1px solid #3a5558;border-radius:30px;padding:7px 14px;color:#c3d4d2;font-size:14px}.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:#304347;border:1px solid #304347;border-radius:14px;overflow:hidden;margin-top:24px}.stats>div{background:#112227;padding:18px 20px}.stats b{display:block;font-size:29px;letter-spacing:-.04em}.stats span{font-size:14px;color:#a9bdbe}.notice{border-left:3px solid #d8b778;padding:12px 20px;margin:25px 0;color:#c8d1cd;font-size:16px}.toolbar{display:flex;flex-wrap:wrap;gap:12px;align-items:center;padding:20px 0 26px;position:sticky;top:0;z-index:3;background:#0a1519ee;backdrop-filter:blur(12px)}.tabs{display:flex;border:1px solid #335056;border-radius:10px;overflow:hidden}.tabs button{padding:11px 15px;background:transparent;color:#b5c6c7;border:0}.tabs button[aria-pressed=true]{background:#a7e7d6;color:#0a2828;font-weight:750}input{margin-left:auto;background:#102126;border:1px solid #335056;padding:11px 14px;color:#f3f1e8;border-radius:10px;max-width:230px}.count{width:100%;font-size:14px;color:#98afb2}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}.game{padding:24px;background:linear-gradient(140deg,#13282d,#102025);border:1px solid #2b474d;border-radius:16px;min-width:0}.game[hidden]{display:none}.game-top .eyebrow{font-size:14px}.contract .eyebrow{font-size:14px}.game-top{display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px;align-items:start}.role{font-size:14px;border:1px solid #3a5758;border-radius:5px;padding:3px 6px;color:#b0d0c8;max-width:145px;text-align:right}.game h2{font-size:43px;letter-spacing:-.04em;margin:17px 0 0;line-height:1.1}.game h2 span{font-size:15px;color:#a1b3b4;font-weight:400;margin:0 14px;vertical-align:middle}.teams{margin:5px 0 23px;color:#a7babc;font-size:14px}.scoreline{display:grid;grid-template-columns:1fr 1.35fr 1fr;gap:10px;padding:18px 0;border-top:1px solid #2b474d;border-bottom:1px solid #2b474d}.scoreline span{display:block;font-size:14px;color:#a1b9ba}.scoreline b{display:block;font-size:31px;letter-spacing:-.04em;color:#a7e7d6}.scoreline b.margin{font-size:24px;margin:5px 0}.scoreline small{display:block;font-size:14px;color:#8da9ad}.derived{font-size:14px;color:#a5bdbd;margin:12px 0}.contracts{margin-top:16px;display:grid;gap:8px}.contract{background:#0b1a1f;padding:12px 14px;border-radius:8px}.contract strong{display:block;font-size:16px;line-height:1.4;margin:5px 0}.contract i{font-style:normal;font-size:14px;letter-spacing:.06em;color:#a7e7d6;border:1px solid #50756f;border-radius:4px;padding:2px 5px;margin-right:5px}.contract p{margin:0;color:#b3c7c6;font-size:16px}.contract p span{color:#6e898b;padding:0 5px}.contract small{display:block;font-size:14px;color:#7f999d;margin-top:4px}.contract.missing strong{color:#9eafb0;font-weight:500}.contract.missing p{color:#a2b9be;font-size:14px}.game details{border-top:1px solid #2b474d;margin-top:18px;padding-top:14px;font-size:14px;color:#b8c8c7}.game summary{cursor:pointer;color:#bdcfce;font-weight:650}.game dl{display:grid;grid-template-columns:1fr 1fr;gap:7px}.game dt{color:#819da2}.game dd{margin:0}.small{font-size:14px;color:#90a9ac}.empty{padding:50px;text-align:center;border:1px dashed #36535b;border-radius:12px}.evidence{margin-top:50px;border-top:1px solid #2b474d;padding-top:28px}.evidence h2{font-size:28px;letter-spacing:-.03em}.evidence-grid{display:grid;grid-template-columns:1fr 1fr;gap:24px}.evidence p,.evidence li{color:#a8bfc0;font-size:16px}.evidence b{color:#edf2e9}table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;padding:11px 8px;border-bottom:1px solid #2a4148}th{font-weight:500;color:#8ea8ad}.sheets{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}.sheets a{border:1px solid #345057;border-radius:9px;padding:15px;text-decoration:none}.sheets b,.sheets span{display:block}.sheets span{font-size:14px;color:#8faeb1;margin-top:5px}footer{font-size:12px;color:#6f939a;border-top:1px solid #284047;margin-top:40px}button:focus-visible,input:focus-visible,a:focus-visible,summary:focus-visible{outline:3px solid #e6c382;outline-offset:3px}@media(max-width:760px){header,main,footer{padding:19px}.hero{padding-top:34px}.hero p{font-size:16px}.stats{grid-template-columns:repeat(2,1fr)}.grid,.evidence-grid{grid-template-columns:1fr}.tabs{width:100%}.tabs button{flex:1;font-size:14px;padding:12px 8px}input{width:100%;max-width:none;margin:0}.game{padding:20px}.game h2{font-size:39px}.game-top .eyebrow{font-size:14px}.role{max-width:140px}.sheets{grid-template-columns:repeat(2,1fr)}.scoreline b{font-size:29px}.scoreline b.margin{font-size:23px}.brand{font-size:10px;letter-spacing:.1em}}'''

def build(data):
    validate(data)
    body=''.join(game_html(data,g,m) for m in ('V13-C','EXP-E') for g in data['games'])
    native=len(data['contracts'])
    sheets=''.join(f'<a href="phone/week13-r7-{i+1:02d}.png"><b>Sheet {i+1}</b><span>{abbr(data["games"][i*2]["away"])} at {abbr(data["games"][i*2]["home"])} · {abbr(data["games"][i*2+1]["away"])} at {abbr(data["games"][i*2+1]["home"])}</span></a>' for i in range(7))
    script='''let lane='V13-C';const cards=[...document.querySelectorAll('.game')],search=document.querySelector('input');function update(){let n=0;for(const card of cards){const show=card.dataset.model===lane&&card.dataset.search.includes(search.value.trim().toLowerCase());card.hidden=!show;if(show)n++}document.querySelector('.count').textContent=n+' of 14 games shown · saved forecasts and observed markets';document.querySelector('.empty').hidden=n!==0;for(const b of document.querySelectorAll('[data-lane]'))b.setAttribute('aria-pressed',String(b.dataset.lane===lane))}for(const b of document.querySelectorAll('[data-lane]'))b.addEventListener('click',()=>{lane=b.dataset.lane;update()});search.addEventListener('input',update);update();'''
    return f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>NFL Week 13 · Sports Edge Lab · December 2 snapshot</title><meta name="description" content="Fourteen dated NFL game outlooks with dated score forecasts, native binary contract sides where qualified, source clocks, and separate research branches."><style>{CSS}</style><header><div class="brand"><span>SPORTS EDGE LAB <em>/ NFL</em></span><span>DEC 3–7 · 2026</span></div><div class="hero"><span class="eyebrow">The December 2 research edition · December 3–7 slate</span><h1>Week 13.<br>All fourteen games.</h1><p>A complete dated outlook, with score forecasts and observed Kalshi sides where qualification passed. Compare the validation-selected clinical branch with the separate 2026 exploratory context branch.</p><span class="stamp">Saved market capture · {esc(stamp(data['issued_utc']))}</span></div><aside class="notice" aria-label="Next execution readiness"><b>R8 prepared and qualified · main research not launched.</b><br>1,788 native tests passed; nine diagnostic fit units; zero new real NFL research fits during qualification. Forecasts below remain the dated R7 capture.</aside><div class="stats"><div><b>14 / 14</b><span>Games retained on this board</span></div><div><b>{native} / 42</b><span>Observed native game–target cases</span></div><div><b>118 / 179</b><span>Clinical winner replay · 65.9%</span></div><div><b>0</b><span>Qualified historical contract–prediction pairs</span></div></div><div class="notice">This is a dated research snapshot. Clinical score forecasts remain unpriced because they failed the final capture freshness gate. Their football and market-history clocks remain November 24 at 6:35 p.m. PT. The exploratory tab retains 19 observed game–target cases; 23/42 cases have no qualified contract. Displayed asks are observations at the printed time; prices have not been refreshed. Historical spread and total accuracy remains ungraded for authentic Kalshi contracts. The 179-game replay retains prior test exposure.</div></header><main><div class="toolbar"><div class="tabs" role="group" aria-label="Research branch"><button data-lane="V13-C" aria-pressed="true">Validation-selected clinical</button><button data-lane="EXP-E" aria-pressed="false">2026 exploratory context</button></div><input type="search" aria-label="Search teams" placeholder="Find a team or matchup"><div class="count"></div></div><div class="grid">{body}</div><div class="empty" hidden>No matchups match this search.</div><section class="evidence" id="evidence"><span class="eyebrow">What this execution established</span><h2>New work, preserved work, honest coverage.</h2><div class="evidence-grid"><div><p><b>N222R7 completed its stage sequence without an exception.</b> The return remains partial and resumable because market and forecast readiness are incomplete.</p><table><tr><th>New fitted units</th><td>4</td></tr><tr><th>Reused fitted units</th><td>116</td></tr><tr><th>New optimizer calls</th><td>64</td></tr><tr><th>Optimizer CPU time</th><td>193.87 seconds</td></tr><tr><th>Native model–contract rows</th><td>{data['observed_model_contract_rows']:,}</td></tr><tr><th>Distinct observed contracts</th><td>{data['unique_observed_contracts']:,}</td></tr></table></div><div><p><b>The clinical branch uses 285 games in each validation season.</b> Its margin model and total model were selected using equal-weight 2024/2025 distribution error. The 2026 evaluation retains all 179 completed games in its saved census.</p><p>Winner replay is <b>118 correct / 179 games = 65.9%</b>. One actual tied game receives no correct-win credit. The earlier 118/178 display excluded that tie and is not the full-game result.</p><p>The current native board contains genuine observed contracts, but recovered historical pregame contract qualification is <b>zero qualified historical contract–prediction pairs</b>; 537 catalog captures are retained. That gap prevents a defensible Kalshi spread or total accuracy headline.</p><p>Clinical probabilities come from score distributions, with no separate winner calibration. Changing validation weights changes evaluation only. No global champion promotion or 70% accuracy result is claimed.</p></div></div></section><section class="evidence" id="phone"><span class="eyebrow">Made for a phone</span><h2>Seven sheets for the full slate.</h2><p>Two games per sheet: clinical score forecasts alongside clearly labeled exploratory contract sides, with the original observation time.</p><div class="sheets">{sheets}</div></section><script>{script}</script></main><footer>Sports Edge Lab · NFL only · N222R7 dated owner evidence · No orders submitted. Circa retains its separate authentic-line research and is not inferred from these binary contracts.</footer></html>'''

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--data',default=str(HERE/'board.json'));parser.add_argument('--output',default=str(HERE/'index.html'));args=parser.parse_args()
    data=json.loads(Path(args.data).read_text());Path(args.output).write_text(build(data))
    print('Rendered 14-game dated NFL board with separate research branches.')

if __name__=='__main__':main()
