"""Draw exact, compact phone cards from the public V126 projection only."""
from __future__ import annotations
import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import textwrap
from zoneinfo import ZoneInfo

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from build_v126_replay_board import validate

BG='#08111f';PANEL='#111e30';INK='#f3f7fb';MUTED='#b8c6d7';MINT='#a1ebcb';AMBER='#ffd18b';LINE='#293b51'
WIDTH,HEIGHT,DPI=1290,2796,200
def text(fig,y,value,size=12,color=INK,bold=False,width=52,x=.068):
    wrapped='\n'.join('\n'.join(textwrap.wrap(line,width=width,break_long_words=False,break_on_hyphens=False)) for line in str(value).split('\n'))
    return fig.text(x,y,wrapped,ha='left',va='top',fontsize=size,color=color,fontweight='bold' if bold else 'normal',fontfamily='DejaVu Sans',linespacing=1.35)
def box(fig,top,height):
    fig.add_artist(FancyBboxPatch((.052,top-height),.896,height,boxstyle='round,pad=0.008,rounding_size=.014',facecolor=PANEL,edgecolor=LINE,transform=fig.transFigure,zorder=0))
def base(title,subtitle,page):
    fig=plt.figure(figsize=(WIDTH/DPI,HEIGHT/DPI),dpi=DPI,facecolor=BG)
    text(fig,.959,'SPORTS EDGE LAB  /  FBS',11,MINT,True)
    text(fig,.923,title,27,INK,True,27)
    text(fig,.836,subtitle,11.5,MUTED,False,51)
    text(fig,.068,'INPUTS  NOV 30, 2026 · 4:05 PM PST',9.5,MINT,True)
    text(fig,.047,'Exposed-season replay · stale prices · '+page,9,MUTED,width=58)
    return fig
def save(fig,out,name,title,alt):
    fig.canvas.draw()
    # Graphics are exact data artifacts; reject off-canvas copy rather than crop it.
    for t in fig.texts:
        b=t.get_window_extent(fig.canvas.get_renderer())
        if b.x0<0 or b.y0<0 or b.x1>WIDTH or b.y1>HEIGHT:raise ValueError('phone text outside canvas: '+t.get_text())
    p=out/name;fig.savefig(p,dpi=DPI,facecolor=BG);plt.close(fig)
    raw=p.read_bytes()
    return {'file':'graphics/'+name,'title':title,'alt':alt,'width':WIDTH,'height':HEIGHT,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
def pct(v):return f'{100*v:.1f}%'
def position(g,c):
    if c is None:return 'No qualified observed contract'
    if c['market']=='total':return c['side']+' · '+('Over' if c['side']=='YES' else 'Under')+f" {c['strike']:.1f} · {pct(c['side_probability'])}"
    team=g['home'] if c['yes_team_side']=='home' else g['away']
    return f"{c['side']} · {team} {'>' if c['side']=='YES' else '≤'} {c['strike']:.1f} · {pct(c['side_probability'])}"
def render(d,out):
    validate(d);out.mkdir(parents=True,exist_ok=True);cards=[]
    fig=base('Winner improves.\nSides need work.','891 completed FBS games. Straight-up winner and spread/total are different prediction targets.','1 / evidence')
    for top,title,score,detail in [(.765,'STRAIGHT-UP WINNER','77.44%','690 / 891 · weather-interaction CatBoost'),(.595,'HISTORICAL SPREAD','53.98%','461 / 854 · TensorFlow, currently held'),(.425,'HISTORICAL TOTAL','52.48%','455 / 867 · opponent-adjusted linear')]:
        box(fig,top,.14);text(fig,top-.013,title,10,MUTED,True);text(fig,top-.043,score,30,MINT if 'WINNER' in title else AMBER,True);text(fig,top-.101,detail,11,MUTED,width=49)
    text(fig,.252,'Weather winner: +25 correct',16,MINT,True)
    text(fig,.211,'690 versus 665 on the same 891 games. Selection used exposed 2026 results. No separate winner calibration is verified.',11,MUTED,width=53)
    text(fig,.132,'Spread/total scores use sportsbook rules. They are not native Kalshi accuracy or returns. The 70% spread/total target remains unmet.',10,AMBER,width=57)
    cards.append(save(fig,out,'fbs_v126_evidence.png','What the verified replay supports','Dated November 30 Pacific replay: winner 690 of 891, 77.44%; historical spread 461 of 854, 53.98%; totals 455 of 867, 52.48%. Exposed 2026 sportsbook comparison, not native Kalshi returns.'))
    fig=base('Sources restored.\nRun stays finite.','V126 executable installed. The owner launches the next main run; preparation ran zero owner fits.','2 / sources and run')
    box(fig,.765,.19);text(fig,.749,'2,698 / 2,756 weather games',19,MINT,True,width=34);text(fig,.701,'97.90% historical coverage. Later archive retrieval does not prove original pregame possession.',11,MUTED,width=51);text(fig,.63,'Upcoming fitted T60 weather: 0 / 11. Extended descriptive outlooks: 10 / 11.',11,AMBER,width=51)
    box(fig,.535,.18);text(fig,.519,'29 availability games restored',18,MINT,True,width=35);text(fig,.474,'Authentic pregame 2026 reports, both teams. The earlier index omitted them. These reports are not inputs to the displayed saved models.',11,MUTED,width=51)
    text(fig,.312,'6-hour default · USD 200 guard',17,INK,True,width=40)
    text(fig,.264,'c7i.2xlarge / 4xlarge / 8xlarge / 12xlarge. CPU and memory bounded, up to 42 workers. Registered frontier: at most 140 base fits.',11,MUTED,width=52)
    text(fig,.174,'Actual V125 work: 72 new weather fits, 144 calibration components, 72 opponent fits reused. V126 owner fits completed here: zero.',11,AMBER,width=53)
    cards.append(save(fig,out,'fbs_v126_sources_run.png','Availability recovery and bounded execution','Weather 2,698 of 2,756; 29 authentic 2026 availability games restored. Those availability features are not used by the displayed saved models. V126 installed, six-hour default, USD 200 guard, four c7i sizes, zero V126 owner fits.'))
    games=sorted((g for g in d['games'] if not g['completed']),key=lambda g:(g['kickoff_utc'],g['id']))
    for offset in range(0,len(games),3):
        page=offset//3+1;fig=base('Upcoming\nmodel positions.','Early forecasts, not a validated near-kickoff view. Prices are stale; no executable return ranking.','games '+str(page)+' / 4')
        for top,g in zip((.768,.546,.324),games[offset:offset+3]):
            box(fig,top,.201)
            short=datetime.fromisoformat(g['kickoff_utc'].replace('Z','+00:00')).astimezone(ZoneInfo('America/Los_Angeles')).strftime('%b %d · %-I:%M %p PST')
            text(fig,top-.009,short,9,MUTED)
            text(fig,top-.032,g['away']+' at '+g['home'],14,INK,True,width=40)
            text(fig,top-.064,'Winner: '+g['winner']+' · '+pct(g['winner_probability']),12.3,MINT,True,width=44)
            text(fig,top-.091,f"Mean: {g['favorite']} by {abs(g['home_minus_away']):.1f} · total {g['total']:.1f}",10.5,MUTED,width=52)
            for dy,market in ((.12,'spread'),(.155,'total')):
                c=next((c for c in d['contracts'] if c['game_id']==g['id'] and c['primary'] and c['market']==market),None)
                text(fig,top-dy,market.upper()+': '+position(g,c),10.2,AMBER if c is None else INK,width=59)
            if g['winner']!=g['favorite']:
                text(fig,top-.182,'Winner / mean differ · separate objectives',8.1,AMBER,width=65)
        text(fig,.093,'Winner W01 · point models '+d['current_roles']['margin_point_center']+' / '+d['current_roles']['total_point_center']+' · YES/NO are Kalshi positions.',8.3,MUTED,width=71)
        cards.append(save(fig,out,f'fbs_v126_games_{page:02}.png',f'Upcoming games and Kalshi sides · page {page}',', '.join(g['away']+' at '+g['home'] for g in games[offset:offset+3])+'. Dated early forecast with exact observed primary YES or NO sides, stale prices and separately selected point estimates.'))
    return cards

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--data',type=Path,required=True);p.add_argument('--output',type=Path);a=p.parse_args();d=json.loads(a.data.read_text());d['graphics']=render(d,a.output or a.data.parent/'graphics');a.data.write_text(json.dumps(d,ensure_ascii=False,separators=(',',':'),sort_keys=True)+'\n');print(json.dumps({'cards':len(d['graphics']),'bytes':sum(x['bytes'] for x in d['graphics'])}))
