"""Regenerate archived Week 12 cards from exact saved public data; no new forecasts."""
from pathlib import Path
import argparse, hashlib, json, shutil
from datetime import datetime
from zoneinfo import ZoneInfo
from PIL import Image, ImageDraw, ImageFont
EDITIONS=('n214','n215','n216','n217','n218r1','n219','n220')
FONT=Path('/usr/share/fonts/truetype/dejavu')
def clock(v):
 if not v:return 'Unavailable'
 return datetime.fromisoformat(v.replace('Z','+00:00')).astimezone(ZoneInfo('America/Los_Angeles')).strftime('%b %d · %I:%M %p PT')
def sha(b):return hashlib.sha256(b).hexdigest()
def render(root,site=None):
 records={}
 for edition in EDITIONS:
  folder=root/'week-12-field-notes'/edition;raw=(folder/'week-12-picks.json').read_bytes();data=json.loads(raw);games=data['games'];assert len(games)==16
  for page in range(4):
   im=Image.new('RGB',(1170,2500),'#f2f5f3');d=ImageDraw.Draw(im)
   def text(x,y,s,size=28,bold=False,color='#173f36',max_width=None):
    font=ImageFont.truetype(str(FONT/('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')),size)
    while max_width and d.textlength(str(s),font=font)>max_width and size>16:size-=1;font=ImageFont.truetype(str(FONT/('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')),size)
    d.text((x,y),str(s),font=font,fill=color)
   d.rectangle((0,0,1170,290),fill='#103e34')
   text(55,42,'SPORTS EDGE LAB · NFL',32,True,'#bce0d3');text(55,105,'Week 12 · Weekly cards',56,True,'#ffffff',1060)
   text(55,205,f'{edition.upper()} saved board · {page+1} / 4',31,False,'#d8e8e2')
   for offset,g in enumerate(games[page*4:(page+1)*4]):
    y=330+offset*485;d.rounded_rectangle((35,y,1135,y+455),radius=24,fill='#ffffff',outline='#c4d9ce',width=2)
    text(61,y+17,f"{g['away']} at {g['home']}",42,True)
    score=g.get('score') or {};status=f"Final {score.get(g['away'],'?')}–{score.get(g['home'],'?')}" if g.get('state')=='final' else str(g.get('status_label') or g.get('state','Saved')).capitalize()
    text(650,y+26,status,29,True,max_width=440)
    text(61,y+81,'Issue '+clock(g.get('issue')),27,color='#5c786d')
    p=g.get('win_probability');winner=str(g.get('winner') or 'Unavailable')+(f' {p*100:.1f}%' if p is not None else '')
    margin=g.get('margin');lead=(g['away'] if margin>=0 else g['home'])+f' by {abs(margin):.1f}' if margin is not None else 'Margin unavailable'
    text(61,y+138,winner,34,True,max_width=365);text(449,y+140,lead,32,True,max_width=350);text(845,y+140,'Total '+f"{g['total']:.1f}",32,True,max_width=260)
    replay=g.get('current_selected_replay') or g.get('latest_selected_replay');picks=(replay or {}).get('picks',{}).get('wins') if replay else g['picks'].get(g.get('display_role','wins'))
    assert picks and all(k in picks for k in ['margin','total']),g['id']
    for j,(key,label) in enumerate([('margin','Spread'),('total','Total')]):
     v=picks[key];yy=y+214+j*72;side=str(v['side']).title() if key=='total' else str(v['side']);line=v['line'];pick=f'{side} {line:+g}' if key=='margin' else f'{side} {line:g}'
     unstable=v.get('probability_display_status')=='ESTIMATE_UNSTABLE';prob='Confidence unavailable' if unstable or v.get('probability') is None else f"{v['probability']*100:.1f}%"
     text(61,yy,label,28,color='#5c786d');text(210,yy,pick,34,True,max_width=370);text(610,yy,prob,31,True,'#19654f',360)
     result=v.get('result') or {'WIN':'Won','LOSS':'Lost','PUSH':'Push'}.get(v.get('grade'),'')
     text(998,yy+3,result,24,True,'#5c786d',110)
    note='Retrospective selected-model replay · selected after outcomes' if replay else 'Saved pregame issue · original probabilities and lines'
    text(61,y+390,note,24,color='#5c786d',max_width=1035)
   captured=(data.get('result_refresh') or {}).get('captured_utc') or data.get('rendered_utc') or data.get('forecast_issued_utc')
   text(55,2310,'Saved snapshot '+clock(captured),27,color='#5c786d')
   text(55,2365,'Winner and points use their separate saved forecast layer.',26,color='#5c786d')
   text(55,2415,'Original issue clocks retained · not live odds or new forecasts.',26,color='#5c786d')
   dest=folder/f'week-12-picks-{page+1}.png';old=dest.read_bytes();im.save(dest,optimize=True);new=dest.read_bytes();rel=str(dest.relative_to(root));records[rel]={'original_sha256':sha(old),'original_bytes':len(old),'sha256':sha(new),'bytes':len(new),'kind':'SAVED_DATA_CARD_REGENERATION_NEUTRAL_BRANDING','source_json_sha256':sha(raw)}
   if site:
    target=site/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(dest,target)
  assert (folder/'week-12-picks.json').read_bytes()==raw
 return records
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--site-root',type=Path);p.add_argument('--receipt',type=Path,required=True);a=p.parse_args();records=render(Path(__file__).resolve().parent,a.site_root);a.receipt.write_text(json.dumps(records,indent=2)+'\n');print(json.dumps({'pngs':len(records),'source_json_changed':False,'scientific_fits':0}))
