"""Deterministic 1080×1920 numeric graphics from the sanctioned rounded export."""
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import json, argparse
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parent
FONT=Path('/usr/share/fonts/truetype/dejavu')
INK='#173d47';MUTED='#5c737b';PAPER='#f0f5f2';LINE='#d3e1de';AMBER='#7a5626'

def font(n,bold=False): return ImageFont.truetype(str(FONT/('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')),n)
def team(t):return 'LAR' if t=='LA' else t
def pt(x):return datetime.fromisoformat(x).astimezone(ZoneInfo('America/Los_Angeles')).strftime('%b %-d · %-I:%M %p PT')
def generate(data,out):
 out.mkdir(parents=True,exist_ok=True)
 for i in range(7):
  im=Image.new('RGB',(1080,1920),PAPER);d=ImageDraw.Draw(im)
  def text(x,y,s,size=26,color=INK,bold=False):d.text((x,y),s,font=font(size,bold),fill=color,spacing=7)
  text(64,52,'SPORTS EDGE LAB / NFL',25,MUTED,True)
  text(60,110,'Spread & Totals',64,INK,True);text(60,190,'Week 13.',73,INK,True)
  text(64,302,'DATED RESEARCH · NOT RECERTIFIED',28,AMBER,True)
  text(64,349,'Saved Dec 1, 2026 · 3:35 a.m. PT / 11:35 UTC',24,MUTED)
  text(64,389,'14 saved games · 0 currently qualified forecasts',24,MUTED)
  d.line((64,438,1016,438),fill='#b8ceca',width=2)
  for j,g in enumerate(data['games'][2*i:2*i+2]):
   y=465+j*554;x=58;w=964;h=525
   d.rounded_rectangle((x,y,x+w,y+h),radius=26,fill='white',outline=LINE,width=2)
   text(x+32,y+24,'SAVED MODEL OUTPUTS · AWAITING REFRESH',19,AMBER,True)
   text(x+30,y+62,f'{team(g["away"])}  at  {team(g["home"])}',44,INK,True)
   text(x+32,y+123,'Saved kickoff · '+pt(g['kickoff_utc']),23,MUTED)
   cols=[x+32,x+302,x+528,x+770]
   d.rounded_rectangle((x+24,y+173,x+w-24,y+237),radius=6,fill='#eef4f2')
   for xx,label in zip(cols,['Saved model\nlayer','Team-win\nmarginal','Mean\nmargin','Mean\ntotal']):text(xx,y+181,label,19,MUTED,True)
   for k,(key,label,ids) in enumerate([('raw_selected_heads','Legacy raw heads','R3-M1 / R3-T1'),('point_display_layer','Point-display layer','R3-PM1 / R3-PT1')]):
    yy=y+256+k*110;v=g[key];m=v['margin_away_minus_home'];fav=team(g['away'] if m>0 else g['home']);winner=v['winner_marginal'];color='#5c6c73' if k==0 else INK
    if k==1:d.rectangle((x+24,yy-13,x+w-24,yy+81),fill='#f5f9f6')
    text(cols[0],yy,label,22,color,True);text(cols[0],yy+35,ids,18,MUTED)
    text(cols[1],yy,f'{team(winner["team"])} · {winner["percentage"]:.1f}%',23,color,True);text(cols[1],yy+35,'saved marginal',18,MUTED)
    text(cols[2],yy,f'{fav} by {abs(m):.1f}',23,color,True);text(cols[2],yy+35,f'{m:+.1f} away − home',17,MUTED)
    text(cols[3],yy,f'{v["total"]:.1f}',27,color,True);text(cols[3],yy+37,'total points',17,MUTED)
   note='Winner directions differ.' if g['winner_direction_disagrees'] else 'Separate estimates; neither is currently qualified.'
   text(x+32,y+472,note,19,AMBER);text(x+32,y+498,'Not a current betting signal.',17,MUTED)
  d.line((64,1620,1016,1620),fill='#b8ceca',width=2)
  text(64,1650,'Different model layers. Preserve the distinction.',24,INK,True)
  text(64,1693,'Raw: N208 PyTorch margin + N211X blended total.',22,MUTED)
  text(64,1729,'Point display: separate N213F Ridge references.',22,MUTED)
  text(64,1780,'Saved marginals are not calibrated current confidence.',21,MUTED)
  text(64,1815,'No current Kalshi position or executable price.',21,MUTED)
  text(64,1870,'N222R3 · SOURCES AND SCHEDULE NOT REFRESHED',17,MUTED,True)
  text(940,1854,f'{i+1} / 7',24,INK,True)
  im.save(out/f'week13-research-{i+1:02d}.png',optimize=True)
 return 7

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'phone');a=p.parse_args()
 from build_public import validate
 data=json.loads((ROOT/'week13.json').read_text());validate(data)
 print(f'Rendered {generate(data,a.output)} deterministic 1080×1920 sheets from 14 saved games')
