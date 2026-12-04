"""Regenerate archived shareable cards from their saved public structured values.

Requires Pillow and DejaVu Sans. No data refresh, model fitting or forecasts.
"""
from pathlib import Path
import json,hashlib,zipfile
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[2];FONT=Path('/usr/share/fonts/truetype/dejavu')
def render(path,title,scope,sections,footer,height=1920):
 im=Image.new('RGB',(1080,height),'#0b1a24');d=ImageDraw.Draw(im);y=48
 def para(s,size=30,color='#d9e8ed',bold=False,gap=14):
  nonlocal y
  font=ImageFont.truetype(str(FONT/('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')),size)
  line=''
  for w in str(s).split():
   n=(line+' '+w).strip()
   if d.textlength(n,font=font)>960 and line:d.text((56,y),line,font=font,fill=color);y+=size+10;line=w
   else:line=n
  if line:d.text((56,y),line,font=font,fill=color);y+=size+10
  y+=gap
 para('SPORTS EDGE LAB',28,'#68ddc8',True)
 para(title,46,'#ffffff',True)
 para(scope,24,'#eec68a')
 size=28 if len(sections)<3 else 24
 for heading,lines in sections:
  d.line((56,y,1024,y),fill='#315260',width=2);y+=22
  para(heading,32 if len(sections)<3 else 29,'#ffffff',True)
  for line in lines:para(line,size,gap=9)
  y+=8
 para(footer,22,'#a4bdc6')
 assert y<height-20,(str(path),y,height)
 path.parent.mkdir(parents=True,exist_ok=True);im.save(path,optimize=True)
 return {'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size}
def fmt(x,d=1):return 'Unavailable' if x is None else f'{x:.{d}f}'
# Preserve saved selected rows exactly; only display rounding and typography.
p=ROOT/'docs/nba/current-r13/shareable/manifest.json';m=json.loads(p.read_text());data=json.loads((p.parent/'../projection.json').resolve().read_text());games={g['game_id']:g for g in data['games']}
for row in m['cards']:
 sections=[]
 for gid in row['game_ids']:
  g=games[gid];h=g['horizons']['60'];disp=h['display'];lines=[f"Score means: {disp['away_score']} – {disp['home_score']}",f"Winner: {h['predicted_winner']} · {disp['winner_probability']}%",f"Margin: {disp['margin_label']} · Total: {disp['total']}"]
  for key in ['preferred_spread','preferred_total']:
   v=h.get(key)
   lines.append(key.replace('preferred_','').title()+': '+('No authentic cached contract' if v is None else json.dumps(v,ensure_ascii=False,separators=(',',':'))))
  sections.append((g['away_team']+' at '+g['home_team'],lines))
 row.update(render(p.parent/row['filename'],row['title'],'R13 / T60 reconstructed · Prior test exposure. No original issue clock.',sections,m['saved_application_clock_label']+' · Saved forecasts; prices are not live.'))
m['privacy_render']='Regenerated from the same saved T60 public rows with neutral branding; no model fit or source refresh.';p.write_text(json.dumps(m,indent=2)+'\n');print('NBA reconstructed cards',len(m['cards']),flush=True)
# Earlier saved R11 forecasts retain their dated issue clocks and missing market coverage.
p=ROOT/'docs/nba/frontier/graphics/r13/manifest.json';m=json.loads(p.read_text());data=json.loads((ROOT/'docs/nba/frontier/frontier.json').read_text());games={g['id']:g for g in data['games']}
for row in m['images']:
 sections=[]
 for gid in row['game_ids']:
  g=games[gid];h=g['forecasts']['60'];v=h['display'];lines=[f"Score means: {v['away_score']} – {v['home_score']}",f"Winner: {h['winner']} · {v['winner_probability']}%",f"Margin: {v['margin_label']} · Total: {v['total']}"]
  for key,label in [('spread','Spread'),('total_market','Total contract')]:
   c=h.get(key);lines.append(label+': '+('Authentic contract unavailable' if c is None else str(c.get('selected_label') or c.get('proposition') or c.get('side') or 'See saved board for contract details')))
  sections.append((g['away']+' at '+g['home'],lines))
 row.update(render(p.parent/row['path'],row['label'],'Saved R11 early outlook · Nominal T60. Schedule not refreshed.',sections,'Source cutoff '+str(m.get('forecast_input_at_utc'))+' · Derived score means; availability refresh unavailable. No new forecast.',height=row['height']))
m['privacy_render']='Regenerated from preserved saved R11 public forecasts with neutral branding.';p.write_text(json.dumps(m,indent=2)+'\n')
with zipfile.ZipFile(p.parent/'shareable-nba-dec2-7.zip','w',zipfile.ZIP_DEFLATED) as z:
 for row in m['images']:z.write(p.parent/row['path'],row['path'])
 z.write(p,'manifest.json')
print('NBA earlier cards',len(m['images']),flush=True)
# FBS retained public data: never supply held winner or spread probabilities.
p=ROOT/'docs/fbs/spread-totals/v139/shareable/graphics.json';m=json.loads(p.read_text());data=json.loads((p.parent.parent/'weekly-public-data.json').read_text());games={g['game_id']:g for g in data['games']}
for row in m['artifacts']:
 sections=[]
 for gid in row['game_ids']:
  g=games[gid];lines=[g['kickoff_pacific'],f"Score means: {g['away_score']:.1f} – {g['home_score']:.1f}; total {g['total']:.1f}",f"Point lean: {g['point_winner']}"]
  for key in ['spread','total']:
   c=g['contracts'].get(key)
   if c:
    label=c.get('selected_label') or c.get('point_label')
    if c.get('qualified_probability') and c.get('saved_side_probability') is not None:label+=' · '+f"{c['saved_side_probability']*100:.1f}%"
    elif key=='spread':label+=' · point baseline; probability held'
    lines.append(key.title()+': '+str(label))
   else:lines.append(key.title()+': authentic contract unavailable')
  sections.append((g['away']+' vs '+g['home'],lines))
 if not sections:sections=[('Saved evidence',[row['alt']])]
 row.update(render(p.parent/row['filename'],row['title'],'Recovered V138 research · 2026 selection-exposed. No new V139 forecast.',sections,'Snapshot Dec 3, 2026 · Inputs 11:10 AM PT; contracts 11:11 AM PT. Winner/spread probabilities held; weather and availability absent.'))
m['privacy_render']='Regenerated from saved public V138 values and original evidence descriptions; neutral branding only.';p.write_text(json.dumps(m,indent=2)+'\n');print('FBS cards',len(m['artifacts']),flush=True)
