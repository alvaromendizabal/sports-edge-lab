"""Render deterministic numeric phone sheets from the authorized rounded JSON."""
from pathlib import Path
import argparse
import hashlib
import json
from PIL import Image, ImageDraw, ImageFont
from build_public import ROOT, validate, team, pt, signed

FONT=Path('/usr/share/fonts/truetype/dejavu')
INK='#183640';MUTED='#5b7379';PAPER='#f6f7f1';DEEP='#142c35';LIME='#dcecac';LINE='#d8e2df';AMBER='#805221'

def font(size,bold=False):
    return ImageFont.truetype(str(FONT/('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')),size)

def generate(data,out):
    validate(data);out.mkdir(parents=True,exist_ok=True);receipts=[]
    for i in range(7):
        im=Image.new('RGB',(1080,1920),PAPER);d=ImageDraw.Draw(im)
        def text(x,y,value,size=25,color=INK,bold=False):
            f=font(size,bold)
            assert d.textbbox((x,y),value,font=f)[2]<=1038,(x,y,value)
            d.text((x,y),value,font=f,fill=color,spacing=6)
        d.rectangle((0,0,1080,450),fill=DEEP)
        for j,h in enumerate((14,24,34)):d.rectangle((62+j*12,77-h,69+j*12,77),fill=LIME)
        text(112,47,'SPORTS EDGE LAB / NFL',24,'#cfdfdb',True)
        text(60,110,'Spread & Totals',64,'white',True)
        text(60,194,'Week 13.',76,LIME,True)
        text(64,306,'SAVED EARLY RESEARCH · N222R6',26,LIME,True)
        text(64,357,'Issued Dec 1 · 11:50 p.m. PT / Dec 2 · 07:50 UTC',24,'#d3e0dd')
        text(64,397,'Both model views are provisional before their nominal horizon.',23,'#d3e0dd')
        selected=data['games'][2*i:2*i+2]
        for j,g in enumerate(selected):
            x=54;y=484+j*526;w=972;h=492
            d.rounded_rectangle((x,y,x+w,y+h),radius=24,fill='white',outline=LINE,width=2)
            text(x+30,y+23,pt(g['kickoff_utc']),22,MUTED)
            text(x+28,y+66,team(g['away'])+'  at  '+team(g['home']),48,INK,True)
            d.rectangle((x+22,y+143,x+w-22,y+197),fill='#eff4ed')
            cols=(x+30,x+267,x+530,x+780)
            for xx,label in zip(cols,('Model view','Team-win marginal','Mean margin','Total')):
                text(xx,y+158,label,19,MUTED,True)
            for k,horizon in enumerate(('T24H','T90M')):
                f=g['horizons'][horizon];m=f['margin'];t=f['total'];winner=m['team_win_marginal'];yy=y+221+k*111
                text(cols[0],yy,'24-hour model' if k==0 else '90-minute model',23,INK,True)
                text(cols[0],yy+38,m['model_role']+' / '+t['model_role'],19,MUTED)
                text(cols[1],yy,team(winner['team'])+' · '+f'{winner["percent"]:.1f}%',25,INK,True)
                text(cols[1],yy+38,'uncalibrated',19,AMBER)
                text(cols[2],yy,team(m['expected_favorite'])+' by '+f'{abs(m["mean"]):.1f}',24,INK,True)
                text(cols[2],yy+38,signed(m['mean'])+' away − home',18,MUTED)
                text(cols[3],yy,f'{t["mean"]:.1f}',30,INK,True)
                text(cols[3],yy+40,'points',18,MUTED)
            text(x+30,y+442,'Kalshi position / price unavailable · no matched adapter',21,MUTED)
        d.line((64,1557,1016,1557),fill='#b6c9c1',width=2)
        text(64,1590,'Same early issue. Two model horizons.',30,INK,True)
        text(64,1640,'Neither view was issued at its nominal 24h or 90m cutoff.',23,MUTED)
        text(64,1676,'Some inherited inputs are stale. 2026 selection is exposed.',23,MUTED)
        text(64,1731,'Score-law marginals are not calibrated winner probabilities.',22,MUTED)
        text(64,1767,'No current contract, executable quote or priced edge is claimed.',22,MUTED)
        text(64,1830,'14 GAMES · 56 SAVED ROWS · 112 REUSED FITS · 0 NEW FITS',19,INK,True)
        text(64,1872,'SPORTS EDGE LAB · SPREAD & TOTALS',17,MUTED,True)
        text(939,1856,f'{i+1} / 7',25,INK,True)
        path=out/f'week13-clinical-{i+1:02d}.png';im.save(path,optimize=True)
        receipts.append(dict(file='phone/'+path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),width=1080,height=1920,game_ids=[g['id'] for g in selected],horizons=['T24H','T90M']))
    return receipts

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=ROOT/'phone');args=parser.parse_args()
    data=json.loads((ROOT/'board.json').read_text());rows=generate(data,args.output)
    (ROOT/'phone_manifest.json').write_text(json.dumps(dict(schema='nfl.sanctioned-phone-render/1',source='board.json',source_sha256=hashlib.sha256((ROOT/'board.json').read_bytes()).hexdigest(),method='DETERMINISTIC_PILLOW_TEXT_FROM_SELECTED_ROUNDED_DATA',forecast_issue_utc=data['forecast_issue_utc'],sheets=rows),indent=2)+'\n')
    print('Rendered seven 1080×1920 sheets; every saved game appears exactly once with both horizons')
