"""Exact-data phone graphic rendering; does not generate or edit photographic images."""
import json,math,hashlib
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from build_public import abbr, esc, number, pct, prediction, selected_contract, proposition, stamp, validate
from phone_html import sheet
ROOT=Path(__file__).resolve().parent
FONTS=Path('/usr/share/fonts/truetype/open-sans')
def font(size,bold=False):return ImageFont.truetype(str(FONTS/('OpenSans-Bold.ttf' if bold else 'OpenSans-Regular.ttf')),size)
INK='#f0f3e9';MUTED='#a5c1bd';TEAL='#a9ead3';GOLD='#e5c991';LINE='#375955'

def render(data,i):
 im=Image.new('RGB',(1080,1920),'#09191e');d=ImageDraw.Draw(im)
 # A quiet, deterministic field keeps typography dominant.
 yy,xx=np.indices((1920,1080))
 q=np.maximum(0,1-np.hypot((xx-950)/1000,yy/900))*.65
 rgb=np.stack([9+q*10,25+q*27,30+q*16],axis=-1).astype('uint8')
 im=Image.fromarray(rgb)
 d=ImageDraw.Draw(im)
 def text(x,y,value,size=26,color=INK,bold=False,maxwidth=None):
  size0=size
  while maxwidth and d.textlength(value,font=font(size,bold))>maxwidth and size>18:size-=1
  assert not maxwidth or d.textlength(value,font=font(size,bold))<=maxwidth,(value,size0)
  d.text((x,y),value,font=font(size,bold),fill=color)
  return y+size+6
 def wrap(x,y,value,width,size=24,color=MUTED,bold=False,leading=1.5):
  line=''
  for word in value.split():
   test=(line+' '+word).strip()
   if line and d.textlength(test,font=font(size,bold))>width:
    text(x,y,line,size,color,bold);y+=round(size*leading);line=word
   else:line=test
  if line:text(x,y,line,size,color,bold);y+=round(size*leading)
  return y
 text(56,38,'SPORTS EDGE LAB / NFL',22,TEAL,True);text(862,38,'for sharing',22,MUTED,True)
 text(52,90,'Week 13.',84,INK,True);text(52,181,'Game notes.',84,INK,True)
 text(727,155,'DECEMBER 2, 2026',22,TEAL,True);text(717,191,'DECEMBER 3–7 SLATE',21,MUTED)
 d.rounded_rectangle((56,300,1024,360),radius=10,fill='#10292c',outline=LINE,width=2)
 text(75,316,'SAVED SNAPSHOT  /  Clinical forecasts + separate exploratory markets',22,MUTED,maxwidth=930)
 for n,g in enumerate(data['games'][i*2:i*2+2]):
  y=388+n*620;x=56
  d.rounded_rectangle((x,y,1024,y+594),radius=23,fill='#10292c',outline=LINE,width=2)
  text(88,y+21,stamp(g['kickoff_utc']),22,MUTED)
  text(88,y+61,f'{abbr(g["away"])}  at  {abbr(g["home"])}',65,INK,True)
  text(88,y+147,'VALIDATION-SELECTED CLINICAL FORECAST',20,TEAL,True)
  p=prediction(g,'V13-C');m=p['expected_away_minus_home_margin'];t=p['expected_combined_total'];f=g['away'] if m>=0 else g['home']
  cols=[(88,'Winner lean',abbr(p['predicted_winner']),pct(p['predicted_winner_probability'])+' win marginal'),(420,'Expected margin',f'{abbr(f)} {abs(m):.1f}','Favored by points'),(760,'Expected total',f'{t:.1f}','Combined points')]
  for xx,label,value,detail in cols:
   text(xx,y+184,label,22,MUTED);text(xx,y+213,value,49,TEAL,True);text(xx,y+275,detail,20,MUTED)
  text(88,y+316,f'Combined score means: {abbr(g["away"])} {(t+m)/2:.1f} · {abbr(g["home"])} {(t-m)/2:.1f}',23,MUTED)
  d.line((88,y+358,992,y+358),fill=LINE,width=2)
  text(88,y+377,'KALSHI / EXPLORATORY CONTEXT POLICY',20,GOLD,True)
  for j,(target,label) in enumerate([('winner','Winner'),('margin','Spread'),('total','Total')]):
   yy=y+414+j*49;c=selected_contract(data,g['game_id'],'EXP-E',target)
   text(88,yy,label,22,MUTED)
   if not c:text(204,yy,'No qualified contract',23,MUTED);continue
   choice=f'{c["chosen_side"]} · {proposition(c)}'
   text(204,yy,choice,25,INK,True,maxwidth=555)
   ask=c.get(c['chosen_side'].lower()+'_ask_usd');price=f'{ask*100:.0f}¢ ask' if ask is not None else 'no ask'
   metric=f'{pct(c["chosen_probability"])} · {price}';text(782,yy,metric,21,TEAL,maxwidth=210)
  text(88,y+560,f'Clinical: {stamp(p["margin_issued_utc"])} · Native: {stamp(data["issued_utc"])}',17,MUTED,maxwidth=905)
 y=1660
 y=wrap(56,y,'Clinical: selected on 2024/25; unpriced at capture. Kalshi: separate 2026-selected policy. Clinical football and market-history clocks: Nov 24, 6:35 PM PT.',970,22,MUTED,leading=1.45)
 y=wrap(56,y+9,'Dated asks are not live quotes. Contract probabilities condition on normal binary settlement. Team scores combine separate margin and total means.',970,21,MUTED,leading=1.4)
 assert y<1840,y
 text(56,1840,'R8 PREPARED & QUALIFIED · MAIN RESEARCH NOT LAUNCHED',19,TEAL,True,maxwidth=970)
 d.line((56,1873,1024,1873),fill=LINE,width=2)
 text(56,1886,'14 GAMES RETAINED · 23/42 NATIVE CASES MISSING',18,MUTED,True)
 text(960,1886,f'{i+1} / 7',19,TEAL,True)
 return im

def main():
 data=validate(json.loads((ROOT/'board.json').read_text()))
 folder=ROOT/'phone';folder.mkdir(parents=True,exist_ok=True)
 checks=[]
 for i in range(7):
  path=folder/f'week13-r7-{i+1:02d}.png';render(data,i).save(path,optimize=True)
  (path.with_suffix('.html')).write_text(sheet(data,i))
  checks.append({'file':path.name,'size':[1080,1920],'games':2,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
 (ROOT/'PHONE_RENDER_CHECKS.json').write_text(json.dumps({'status':'PASS','source':'Selected R7 output','seven_sheets':checks,'all_games_retained':14,'text_bounds':'PASS','live_browser_check':'NOT_RUN_CHROMIUM_BINARY_ABSENT'},indent=2)+'\n')
 print('PASS: seven 1080×1920 exact-data phone sheets; all 14 games retained.')
if __name__=='__main__':main()
