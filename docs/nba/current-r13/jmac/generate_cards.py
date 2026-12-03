#!/usr/bin/env python3
"""Render exact R13 reconstructed NBA forecasts; no network or model fitting."""
from pathlib import Path
import argparse, hashlib, html, json, math, shutil
from datetime import datetime
from zoneinfo import ZoneInfo
from PIL import Image, ImageDraw, ImageFont

EXPECTED_SOURCE='c6600893832b2cd47ec832855fb87ebe1758263c03b34453250ff31bb2eff7dc'
W=1080
BG='#081523'; PANEL='#112538'; EDGE='#274357'; TEXT='#EFF6FA'; MUTE='#B3C8D8'; TEAL='#6FE3CA'; AMBER='#F5BE6D'; SOFT='#0C1D2C'
FONT='/usr/share/fonts/truetype/open-sans/OpenSans-Regular.ttf'
BOLD='/usr/share/fonts/truetype/open-sans/OpenSans-Semibold.ttf'
HEAVY='/usr/share/fonts/truetype/open-sans/OpenSans-Bold.ttf'
ABBR={'Washington Wizards':'WAS','Miami Heat':'MIA','Cleveland Cavaliers':'CLE','Chicago Bulls':'CHI','Utah Jazz':'UTA','Portland Trail Blazers':'POR','Philadelphia 76ers':'PHI','Atlanta Hawks':'ATL','San Antonio Spurs':'SAS','Dallas Mavericks':'DAL','Boston Celtics':'BOS','Detroit Pistons':'DET','Memphis Grizzlies':'MEM','Phoenix Suns':'PHX','Houston Rockets':'HOU','Milwaukee Bucks':'MIL','Orlando Magic':'ORL','New York Knicks':'NYK','Los Angeles Clippers':'LAC','Minnesota Timberwolves':'MIN','Los Angeles Lakers':'LAL','Oklahoma City Thunder':'OKC','Sacramento Kings':'SAC','Denver Nuggets':'DEN','Indiana Pacers':'IND','Charlotte Hornets':'CHA','Toronto Raptors':'TOR','Brooklyn Nets':'BKN','Golden State Warriors':'GSW','New Orleans Pelicans':'NOP'}
SHORT={'Washington Wizards':'Washington','Miami Heat':'Miami','Cleveland Cavaliers':'Cleveland','Chicago Bulls':'Chicago','Utah Jazz':'Utah','Portland Trail Blazers':'Portland','Philadelphia 76ers':'Philadelphia','Atlanta Hawks':'Atlanta','San Antonio Spurs':'San Antonio','Dallas Mavericks':'Dallas','Boston Celtics':'Boston','Detroit Pistons':'Detroit','Memphis Grizzlies':'Memphis','Phoenix Suns':'Phoenix','Houston Rockets':'Houston','Milwaukee Bucks':'Milwaukee','Orlando Magic':'Orlando','New York Knicks':'New York','Los Angeles Clippers':'LA Clippers','Minnesota Timberwolves':'Minnesota','Los Angeles Lakers':'LA Lakers','Oklahoma City Thunder':'Oklahoma City','Sacramento Kings':'Sacramento','Denver Nuggets':'Denver','Indiana Pacers':'Indiana','Charlotte Hornets':'Charlotte','Toronto Raptors':'Toronto','Brooklyn Nets':'Brooklyn','Golden State Warriors':'Golden State','New Orleans Pelicans':'New Orleans'}
font_cache={}
def font(size,bold=False,heavy=False):
 k=(size,bold,heavy)
 if k not in font_cache:font_cache[k]=ImageFont.truetype(HEAVY if heavy else BOLD if bold else FONT,size)
 return font_cache[k]
def wrap(draw,s,ft,width):
 lines=[];line=''
 for word in s.split():
  test=(line+' '+word).strip()
  if line and draw.textlength(test,font=ft)>width:lines.append(line);line=word
  else:line=test
 if line:lines.append(line)
 return lines

def text(draw,xy,s,size=42,color=TEXT,bold=False,heavy=False,maxwidth=None):
 ft=font(size,bold,heavy)
 if maxwidth is not None:
  while size>32 and draw.textlength(s,font=ft)>maxwidth:
   size-=1;ft=font(size,bold,heavy)
 assert maxwidth is None or draw.textlength(s,font=ft)<=maxwidth+1,(s,maxwidth,size)
 draw.text(xy,s,font=ft,fill=color)
 return size

def right(draw,x,y,s,size=42,color=TEXT,bold=False):
 ft=font(size,bold);draw.text((x-draw.textlength(s,font=ft),y),s,font=ft,fill=color)
def para(draw,x,y,s,size=38,color=MUTE,width=920,lineheight=None,bold=False):
 lines=wrap(draw,s,font(size,bold),width);lineheight=lineheight or int(size*1.32)
 for line in lines:text(draw,(x,y),line,size,color,bold);y+=lineheight
 return y

def tip(r):return datetime.fromisoformat(r['tip_at_utc']).astimezone(ZoneInfo('America/Los_Angeles'))
def tiptime(r):return tip(r).strftime('%-I:%M %p')+' PT'
def lead(r):
 m=r['expected_away_minus_home_margin'];team=r['away_team'] if m>0 else r['home_team']
 return team,f"{ABBR[team]} by {abs(m):.1f}"
def differs(r):return lead(r)[0]!=r['predicted_winner']

def canvas(height):
 im=Image.new('RGB',(W,height),BG);d=ImageDraw.Draw(im)
 for y in range(height):
  p=y/max(1,height-1);d.line((0,y,W,y),fill=(8+int(p*3),21+int(p*4),35+int(p*5)))
 d.ellipse((650,-370,1410,390),outline='#14364A',width=3)
 d.ellipse((735,-285,1325,305),outline='#173F4E',width=2)
 d.line((0,0,W,0),fill=TEAL,width=9)
 return im,d

def header(d,day,number,total,market=False,part=None):
 text(d,(56,40),'SPORTS EDGE LAB',34,MUTE,True)
 right(d,1024,40,f'{number:02d} / {total:02d}',34,MUTE,True)
 text(d,(52,95),'JMac / NBA',92,TEXT,True)
 daylabel=day.strftime('%A, %b %-d')
 if part:daylabel+='  •  '+part
 text(d,(56,205 if market else 212),daylabel,50 if market else 56,TEXT,True,maxwidth=968)
 label_y=267 if market else 291
 d.rounded_rectangle((56,label_y,1024,label_y+57),radius=12,fill='#2C2925',outline='#6E5737',width=1)
 text(d,(76,label_y+6),'R13  /  T60 RECONSTRUCTED',34,AMBER,True)
 text(d,(56,336 if market else 366),'Prior test exposure · No original issue clock',34,AMBER,False,maxwidth=968)

def game_panel(d,r,y,height=410,market=False):
 d.rounded_rectangle((56,y,1024,y+height),radius=24,fill=PANEL,outline=EDGE,width=2)
 text(d,(82,y+17),tiptime(r),36,MUTE,True)
 right(d,998,y+17,'AWAY  /  HOME',28,MUTE,True)
 for j,k in enumerate(('away','home')):
  team=r[k+'_team'];yy=y+65+j*65
  text(d,(82,yy),team,48,TEXT,True,maxwidth=720)
  right(d,998,yy-5,f"{r['predicted_'+k+'_score']:.1f}",58,TEXT,True)
 d.line((82,y+210,998,y+210),fill=EDGE,width=2)
 text(d,(82,y+228),'Winner · '+SHORT[r['predicted_winner']],46,TEXT,True,maxwidth=680)
 right(d,998,y+222,f"{100*r['p_win']:.1f}%",56,TEAL,True)
 text(d,(82,y+301),'Lead · '+lead(r)[1],40,MUTE,True)
 right(d,998,y+301,f"Total {r['expected_total']:.1f}",40,MUTE,True)
 if height>=390:
  if differs(r):text(d,(82,y+361),'Separate winner and point models disagree.',34,AMBER,False,maxwidth=916)
  elif market:text(d,(82,y+361),'Authentic cached Kalshi terms below.',34,AMBER)
  else:text(d,(82,y+361),'Authentic spread / total terms unavailable.',34,MUTE,maxwidth=916)

def footer(d,height,market=False,disagreement=False,application_clock=None):
 y=height-208
 d.line((56,y-19,1024,y-19),fill=EDGE,width=2)
 if market:
  y=para(d,56,y,'Quotes: Dec 2, 2026 · 11:20 AM PT. Cached, unqualified and not current or executable.',34,AMBER,968,44)
 else:
  y=para(d,56,y,'Scores derived from saved margin and total models. No authentic cached markets on this card.',32,MUTE,968,42)
 y=para(d,56,y+9,'Cup matchups awaiting confirmed teams remain pending.',31,MUTE,968,40)
 assert application_clock
 text(d,(56,height-49),application_clock,30,TEAL,True,maxwidth=968)

def market_box(d,c,y):
 d.rounded_rectangle((56,y,1024,y+459),radius=24,fill='#10292F',outline='#2F565A',width=2)
 title='KALSHI · SPREAD' if c['variable']!='total' else 'KALSHI · TOTAL'
 text(d,(82,y+20),title,32,TEAL,True)
 right(d,998,y+20,'CACHED TERMS',28,AMBER,True)
 lines=wrap(d,c['proposition'],font(38),916)
 assert len(lines)<=5,(c['contract_id'],len(lines))
 for i,line in enumerate(lines):text(d,(82,y+71+i*46),line,38,TEXT)
 choose_y=y+71+len(lines)*46+10
 choose_y=max(choose_y,y+274)
 text(d,(82,choose_y),'Choose '+c['most_probable_side'],58,TEXT,True)
 right(d,998,choose_y,f"{100*c['chosen_side_probability']:.1f}%",58,TEAL,True)
 price=c['observed_prices'][c['most_probable_side'].lower()+'_ask']
 price_y=choose_y+79
 text(d,(82,price_y),f"Cached {c['most_probable_side']} ask {100*price:.0f}¢ · unqualified",38,AMBER,False,maxwidth=916)
 text(d,(82,y+415),'Includes overtime · Binary YES / NO',29,MUTE)
 assert price_y+48<=y+415,(c['contract_id'],price_y-y)

def group_rows(rows):
 days={}
 for r in rows:days.setdefault(tip(r).date(),[]).append(r)
 groups=[]
 for day,rs in sorted(days.items()):
  if any(r['contracts'] for r in rs):
   for r in rs:groups.append({'day':day,'rows':[r],'market':bool(r['contracts'])})
  else:
   n=len(rs);sizes={3:[3],4:[2,2],7:[3,2,2]}.get(n,[min(3,n)])
   assert sum(sizes)==n,(day,n,sizes)
   i=0
   for j,size in enumerate(sizes):
    groups.append({'day':day,'rows':rs[i:i+size],'market':False,'part':f'{j+1} of {len(sizes)}' if len(sizes)>1 else None});i+=size
 return groups

def main():
 p=argparse.ArgumentParser();p.add_argument('--source',required=True);p.add_argument('--output',default=str(Path(__file__).parent));a=p.parse_args()
 source=Path(a.source);raw=source.read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha==EXPECTED_SOURCE
 data=json.loads(raw);rows=data['rows'];assert data['count']==len(rows)==18
 assert len({r['game_id'] for r in rows})==18
 assert all(r['prior_test_exposure'] and r['forecast_issued_at_utc'] is None for r in rows)
 assert sum(bool(r['contracts']) for r in rows)==4
 for r in rows:
  assert abs(r['predicted_away_score']+r['predicted_home_score']-r['expected_total'])<1e-8
  assert abs(r['predicted_away_score']-r['predicted_home_score']-r['expected_away_minus_home_margin'])<1e-8
  assert abs(r['p_home_win']+r['p_away_win']-1)<1e-10
  for c in r['contracts']:
   assert c['executable_quote_qualified'] is False and c['price_qualified'] is False
   assert c['most_probable_side'] in ('YES','NO') and c['overtime_included'] is True
 out=Path(a.output);(out/'assets').mkdir(parents=True,exist_ok=True)
 if source.resolve()!=(out/'upcoming.json').resolve():shutil.copyfile(source,out/'upcoming.json')
 groups=group_rows(rows);cards=[]
 applied=datetime.fromisoformat(data['application_finished_at_utc']).astimezone(ZoneInfo('America/Los_Angeles'))
 application_clock='Saved application · '+applied.strftime('%b %-d, %Y · %-I:%M %p PT')+' · Not an issue clock'
 for i,g in enumerate(groups,1):
  height=1920 if g['market'] or len(g['rows'])==3 else 1600
  im,d=canvas(height);header(d,g['day'],i,len(groups),g['market'],g.get('part'))
  if g['market']:
   r=g['rows'][0];game_panel(d,r,390,height=355)
   for j,c in enumerate(r['contracts']):market_box(d,c,759+j*465)
   footer(d,height,True,application_clock=application_clock)
  else:
   for j,r in enumerate(g['rows']):game_panel(d,r,424+j*430)
   footer(d,height,False,any(differs(r) for r in g['rows']),application_clock=application_clock)
  filename=f"jmac-nba-r13-{i:02d}-{g['day'].isoformat()}.png";path=out/'assets'/filename
  im.save(path,optimize=True)
  card={'filename':'assets/'+filename,'date_pacific':g['day'].isoformat(),'width':W,'height':height,'game_ids':[r['game_id'] for r in g['rows']],'has_cached_markets':g['market'],'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size,'title':g['day'].strftime('%A, %B %-d')+((' · '+ABBR[g['rows'][0]['away_team']]+' at '+ABBR[g['rows'][0]['home_team']]) if g['market'] else (' · '+g.get('part') if g.get('part') else ''))}
  cards.append(card)
 assert sorted(x for c in cards for x in c['game_ids'])==sorted(r['game_id'] for r in rows)
 manifest={'schema':'NBA_R13_JMAC_RENDERED_CARD_MANIFEST_V1','source_filename':source.name,'source_pin':{'bytes':len(raw),'sha256':sha},'source_public_projection_sha256':data['source_public_projection_sha256'],'forecast_release':'R13','saved_application_clock':data['application_finished_at_utc'],'saved_application_clock_label':application_clock,'nominal_horizon_minutes':60,'reconstructed':True,'prior_test_exposed':True,'original_issue_clock_available':False,'current_or_executable_prices_claimed':False,'new_R14_picks_claimed':False,'injury_or_live_availability_claimed':False,'game_count':18,'authentic_cached_market_games':4,'source_window_pacific':data['upcoming_window_pacific'],'unresolved_cup_matchups':'Awaiting confirmed teams; remain pending and are not added to these18resolved rows.','card_count':len(cards),'max_games_per_card':max(len(c['game_ids']) for c in cards),'cards':cards,'display_rounding':{'scores':1,'margin':1,'total':1,'probabilities_percent':1,'price_cents':0},'model_disagreements':[{'game_id':r['game_id'],'winner_model':r['predicted_winner'],'point_model_leader':lead(r)[0]} for r in rows if differs(r)]}
 (out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
 css='''*{box-sizing:border-box}body{margin:0;background:#081523;color:#eff6fa;font:17px/1.55 system-ui,sans-serif}a{color:#6fe3ca}header,main,footer{max-width:1320px;margin:auto;padding:32px 24px}.brand{font-weight:700;letter-spacing:.12em;color:#b3c8d8;font-size:14px}h1{font-size:clamp(40px,7vw,76px);line-height:1.1;letter-spacing:-.05em;margin:.3em 0}h2{font-size:26px}.eyebrow{color:#6fe3ca;font-size:15px;font-weight:700}.notice{background:#2c2925;border:1px solid #6e5737;padding:20px;border-radius:18px;color:#f5be6d}.stats{display:flex;gap:18px;flex-wrap:wrap;margin:24px 0}.stats span{padding:10px 16px;border:1px solid #274357;border-radius:12px;background:#112538}.muted{color:#b3c8d8}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:28px}.card{margin:0;border:1px solid #274357;background:#112538;border-radius:18px;overflow:hidden}.card img{display:block;width:100%;height:auto}.card figcaption{padding:18px}.card h2{font-size:19px;margin:0 0 14px}.button{display:inline-block;color:#081523;background:#6fe3ca;border-radius:10px;padding:10px 15px;text-decoration:none;font-weight:700}.tablewrap{overflow:auto;border:1px solid #274357;border-radius:16px}table{border-collapse:collapse;min-width:950px;width:100%;font-size:16px}td,th{text-align:left;padding:14px 16px;border-bottom:1px solid #274357;vertical-align:top}th{color:#b3c8d8;background:#112538}.prob{color:#6fe3ca;font-weight:700}.small{font-size:14px}.warning{color:#f5be6d}details{padding:20px;margin:12px 0;border:1px solid #274357;border-radius:16px;background:#112538}summary{cursor:pointer;font-size:18px;font-weight:650}.contract{border-left:3px solid #6fe3ca;padding-left:16px;margin:22px 0}nav{display:flex;gap:18px;flex-wrap:wrap;margin:20px 0}footer{border-top:1px solid #274357;margin-top:36px}.sr{position:absolute;left:-10000px}.legend{max-width:1000px}code{font-size:13px;overflow-wrap:anywhere}@media(max-width:600px){header,main,footer{padding:24px 16px}.notice{padding:16px}.stats{gap:8px}.stats span{font-size:15px}.grid{gap:24px}}'''
 esc=html.escape
 figures=''.join(f'<figure class="card"><a href="{c["filename"]}"><img src="{c["filename"]}" alt="{esc(c["title"])}. R13 reconstructed NBA forecast card. Prior test exposure retained; no original issue clock." width="{c["width"]}" height="{c["height"]}" loading="lazy"></a><figcaption><h2>{esc(c["title"])}</h2><a class="button" href="{c["filename"]}" download>Save PNG</a></figcaption></figure>' for c in cards)
 trs=[];contracts_html=[]
 for r in rows:
  _,mar=lead(r);dis='<br><span class="warning small">Separate winner and point models disagree.</span>' if differs(r) else ''
  trs.append(f'<tr><td>{tip(r).strftime("%a %b %-d")}<br>{tiptime(r)}</td><td>{esc(r["away_team"])}<br>at {esc(r["home_team"])}</td><td>{esc(r["predicted_winner"])}<br><span class="prob">{100*r["p_win"]:.1f}%</span>{dis}</td><td>{ABBR[r["away_team"]]} {r["predicted_away_score"]:.1f}<br>{ABBR[r["home_team"]]} {r["predicted_home_score"]:.1f}</td><td>{mar}<br>Total {r["expected_total"]:.1f}</td><td>{"2 cached contracts" if r["contracts"] else "Authentic terms unavailable"}</td></tr>')
  if r['contracts']:
   cs=''
   for c in r['contracts']:
    side=c['most_probable_side'];price=c['observed_prices'][side.lower()+'_ask']
    cs+=f'<div class="contract"><p>{esc(c["proposition"])}</p><p><strong>Choose {side} · {100*c["chosen_side_probability"]:.1f}%</strong><br>Cached {side} ask: {100*price:.0f}¢. Unqualified, not current or executable. Overtime included.</p><p class="small muted">Contract: <code>{esc(c["contract_id"])}</code><br>Observed: {esc(c["observed_at_utc"])}. Net return withheld because exact fees are unqualified.</p></div>'
   contracts_html.append(f'<details><summary>{esc(r["away_team"])} at {esc(r["home_team"])} · {tip(r).strftime("%b %-d")}</summary>{cs}</details>')
 page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>JMac NBA cards · R13 reconstructed | Sports Edge Lab</title><meta name="description" content="18 resolved NBA matchups in ten iPhone-ready cards. R13 reconstructed T60 forecasts; prior test exposure retained. Four games include cached Kalshi terms, not current prices."><style>{css}</style></head><body><header><div class="brand">SPORTS EDGE LAB / JMAC</div><h1>NBA, ready to share.</h1><p class="eyebrow">18 resolved matchups · December 3–9, 2026 window</p><div class="notice"><strong>R13 · T60 reconstructed · Prior test exposure</strong><p>These are preserved R13 model reconstructions, with no original forecast issue clock. They are not new R14 picks or fresh tipoff forecasts.</p><p>Only four games have authentic cached Kalshi spread and total terms. All displayed prices were observed <strong>December 2 at 11:20 AM Pacific</strong>; they are unqualified, not current or executable.</p></div><div class="stats"><span>18 resolved games</span><span>10 iPhone cards</span><span>4 games with cached markets</span></div><nav><a href="../index.html">Return to NBA board</a><a href="#allgames">All games</a><a href="#terms">Exact cached contracts</a><a href="manifest.json">Card verification</a></nav><p class="muted legend">Tap a card to open the full image, or use Save PNG. Times are Pacific. Cup matchups awaiting confirmed teams remain pending; this set does not prove all future fixtures have resolved identities.</p></header><main><section class="grid" aria-label="JMac share cards">{figures}</section><section id="allgames"><h2>The complete 18-game snapshot</h2><p class="muted">Score values are algebraically derived from the saved margin and total forecasts. Winner probabilities come from a separately selected model. Cleveland at Chicago and Golden State at New Orleans have different probability-selected winners and narrow point-model leaders.</p><div class="tablewrap"><table><thead><tr><th>Pacific tip</th><th>Matchup</th><th>Winner model</th><th>Derived scores</th><th>Point model</th><th>Market coverage</th></tr></thead><tbody>{''.join(trs)}</tbody></table></div></section><section id="terms"><h2>Authentic cached Kalshi terms</h2><p class="warning">Historical cache only: December 2, 2026 at 11:20 AM Pacific. These probabilities rank most likely sides; no current price, executable quote, or net-return claim is made.</p>{''.join(contracts_html)}</section></main><footer><h2>What this snapshot establishes</h2><p>No original as-issued forecast clock is available. A nominal T60 cutoff is a model horizon, not an issuance time. Prior test exposure remains attached to these forecasts. No live injury, lineup, or availability coverage is claimed.</p><p class="muted">Reconstructed forecast source as of {esc(data['source_as_of_at_utc'])}; saved application finished {esc(data['application_finished_at_utc'])}. These are provenance clocks, not original forecast issuance.</p><p class="small muted">Exact input SHA-256: <code>{sha}</code><br>Read the <a href="upcoming.json">unchanged input data</a> or the <a href="manifest.json">image manifest</a>.</p></footer></body></html>'''
 (out/'index.html').write_text(page)
 print(json.dumps({'status':'GENERATED_PENDING_VISUAL_REVIEW','output':str(out),'source_sha256':sha,'cards':len(cards),'games':len(rows),'bytes':sum(c['bytes'] for c in cards),'files':[c['filename'] for c in cards]},indent=2))
if __name__=='__main__':main()
