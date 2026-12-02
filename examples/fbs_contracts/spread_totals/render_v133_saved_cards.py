"""Render precise saved FBS analytical data; no new forecasts or AI imagery."""
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from PIL import Image, ImageDraw, ImageFont
import hashlib
import html
import json

ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'docs/fbs/spread-totals/phone-cards-v133'
FONT=Path('/usr/share/fonts/truetype/dejavu')
BG='#08111f'; PANEL='#111e30'; INK='#f3f7fb'; MUTED='#b8c6d7'; MINT='#a1ebcb'; AMBER='#ffd18b'; LINE='#293b51'

def font(size,bold=False):return ImageFont.truetype(str(FONT/('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')),size)
def pacific(value):return datetime.fromisoformat(value.replace('Z','+00:00')).astimezone(ZoneInfo('America/Los_Angeles')).strftime('%a, %b %-d · %-I:%M %p PST')
def wrap(draw,text,f,width):
    lines=[];line=''
    for word in str(text).split():
        trial=(line+' '+word).strip()
        if draw.textlength(trial,font=f)>width and line:lines.append(line);line=word
        else:line=trial
    if line:lines.append(line)
    return lines

def draw_text(draw,text,x,y,width,size=42,color=INK,bold=False,gap=10):
    f=font(size,bold);lines=wrap(draw,text,f,width)
    for line in lines:draw.text((x,y),line,font=f,fill=color);y+=size+gap
    return y

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    source=(ROOT/'docs/fbs/spread-totals/verified-replay-v126.json').read_bytes()
    data=json.loads(source)
    games=sorted((g for g in data['games'] if not g['completed']),key=lambda g:(g['kickoff_utc'],g['id']))
    metadata=[]
    for i,g in enumerate(games,1):
        im=Image.new('RGB',(1290,2796),BG);dr=ImageDraw.Draw(im)
        dr.rectangle((0,0,1290,18),fill=MINT)
        y=60
        y=draw_text(dr,'SPORTS EDGE LAB / FBS',70,y,1150,36,MINT,True)
        y=draw_text(dr,'SAVED NOV 30 · EARLY REPLAY',70,y+10,1150,36,AMBER,True)
        y=draw_text(dr,pacific(g['kickoff_utc']),70,y+18,1150,38,MUTED)
        y=draw_text(dr,g['away'],70,y+28,1150,72,INK,True)
        y=draw_text(dr,'at '+g['home'],70,y+3,1150,72,INK,True)
        y+=30
        dr.rounded_rectangle((70,y,1220,y+220),radius=22,fill=PANEL,outline=LINE,width=2)
        draw_text(dr,'PREDICTED WINNER',100,y+22,1080,35,MUTED,True)
        draw_text(dr,g['winner'],100,y+73,810,56,INK,True)
        dr.text((930,y+82),f"{100*g['winner_probability']:.1f}%",font=font(52,True),fill=MINT)
        draw_text(dr,'W01 · Weather-interaction CatBoost',100,y+157,1080,33,MUTED)
        y+=244
        dr.rounded_rectangle((70,y,1220,y+245),radius=22,fill=PANEL,outline=LINE,width=2)
        y2=draw_text(dr,'EXPECTED MARGIN / TOTAL',100,y+20,1080,35,MUTED,True)
        y2=draw_text(dr,f"{g['favorite']} by {abs(g['home_minus_away']):.2f}  ·  Total {g['total']:.2f}",100,y2+10,1080,49,INK,True)
        y2=draw_text(dr,f"Home − away: {g['home_minus_away']:+.2f} · M01 / M04",100,y2+5,1080,32,MUTED)
        if g['winner']!=g['favorite']:draw_text(dr,'Winner and margin models disagree.',100,y2+4,1080,32,AMBER)
        y+=269
        contracts={c['market']:c for c in data['contracts'] if c['game_id']==g['id'] and c['primary']}
        for market in ('spread','total'):
            height=480
            dr.rounded_rectangle((70,y,1220,y+height),radius=22,fill=PANEL,outline=LINE,width=2)
            yy=draw_text(dr,'KALSHI '+market.upper()+' · SAVED PRIMARY',100,y+22,1080,35,MUTED,True)
            c=contracts.get(market)
            if c:
                yy=draw_text(dr,f"{c['side']}  ·  Strike {c['strike']:g}  ·  {100*c['side_probability']:.2f}%",100,yy+12,1080,53,MINT,True)
                yy=draw_text(dr,c['proposition'],100,yy+20,1080,38,INK,gap=11)
                yy=draw_text(dr,f"Exact equality: {c['equality_settles']} · Full game + OT · {c['model']}",100,yy+16,1080,31,MUTED)
                assert yy<y+height-7,(g['id'],market,yy,y+height)
            else:
                yy=draw_text(dr,'No qualified observed contract',100,yy+26,1080,49,AMBER,True)
                draw_text(dr,'The saved record has no authentic strike to select. The game and its model forecast remain visible.',100,yy+26,1080,40,INK)
            y+=height+24
        y=draw_text(dr,'No executable quote. No fee-supported return.',70,y+8,1150,35,AMBER,True)
        y=draw_text(dr,'Forecast inputs: Nov 30, 4:05 p.m. PST\nMarket capture: Nov 30, 4:35 p.m. PST',70,y+12,1150,33,MUTED)
        y=draw_text(dr,f"Actual lead time: {g['horizon_minutes']/60:.1f} hours. T60 current-horizon performance and separate winner calibration are unverified.",70,y+12,1150,32,MUTED)
        y=draw_text(dr,'Independent model roles: winner W01, spread M01, total M02. These probabilities are not one joint distribution.',70,y+12,1150,32,MUTED)
        y=draw_text(dr,'Saved V125/V126 outputs. No V133 fits or refreshed predictions.',70,y+12,1150,33,AMBER)
        assert y<2745,(g['id'],y)
        dr.line((70,2715,1220,2715),fill=LINE,width=2)
        dr.text((70,2734),f'SPREAD & TOTALS  /  {i:02d} OF {len(games):02d}',font=font(30,True),fill=MUTED)
        name=f'fbs_saved_{g["id"]}.png';im.save(OUT/name,optimize=True)
        metadata.append({'game_id':g['id'],'away':g['away'],'home':g['home'],'file':name,'bytes':(OUT/name).stat().st_size,'sha256':hashlib.sha256((OUT/name).read_bytes()).hexdigest(),'dimensions':[1290,2796],'last_content_y':y,'input_as_of':g['input_as_of'],'new_forecast':False})
    manifest={'schema':'fbs.v133.saved-analytical-phone-cards.v1','source_sha256':hashlib.sha256(source).hexdigest(),'games':len(metadata),'new_forecasts':0,'new_model_fits':0,'forecast_input_cutoff_utc':data['forecast_input_cutoff_utc'],'market_capture_utc':data['market_capture_utc'],'quotes_executable':False,'cards':metadata}
    (OUT/'manifest.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
    page='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>FBS · All 11 saved game cards</title><style>body{margin:0;background:#08111f;color:#f3f7fb;font:17px/1.6 system-ui,sans-serif}main{max-width:1200px;margin:auto;padding:32px 20px}a{color:#acccff}.notice{border:1px solid #52647b;background:#111e30;padding:20px;border-radius:14px;color:#ffd18b}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:26px}article{margin:0}img{display:block;width:100%;height:auto;border-radius:14px}h2{font-size:22px}small{font-size:14px;color:#b8c6d7}</style></head><body><main><p><a href="../latest.html">Spread &amp; Totals board</a></p><h1>All 11 saved game cards</h1><div class="notice"><strong>November 30, 2026 Pacific snapshot.</strong><p>These cards preserve the saved V125/V126 predictions and exact observed YES/NO propositions. Forecast inputs are from 4:05 p.m. PST; market capture is from 4:35 p.m. PST. Prices are stale and nonexecutable. A newly rendered card does not refresh a model or a market. Winner W01, spread M01 and total M02 are independent model roles; their probabilities are not one joint distribution.</p><p>Latest verified owner attempt: V131 paused before new fitting. A newer owner execution was reported and awaits verification. V132 was locally prepared and delivered. The V133 executable and owner command have been delivered; a V133 owner result is not verified. The displayed saved models trained on 2024–2025; the 2020–2025 expansion remains prepared.</p></div><p>10 games are in the saved current-week slate; Navy–Army is the eleventh upcoming game. Its missing authentic spread and total contracts remain visible.</p><div class="grid">'''
    for c in metadata:
        page+='<article><h2>'+html.escape(c['away']+' at '+c['home'])+'</h2><a href="'+c['file']+'" download><img src="'+c['file']+'" width="1290" height="2796" loading="lazy" alt="Saved early replay for '+html.escape(c['away']+' at '+c['home'])+'; no executable prices"></a><p><a href="'+c['file']+'" download>Download PNG</a></p><details id="'+c['game_id']+'-terms"><summary>Exact saved selections and source clocks</summary>'
        game=next(g for g in games if g['id']==c['game_id'])
        page+='<p>Winner: '+html.escape(game['winner'])+' · '+f"{100*game['winner_probability']:.2f}%"+'. Inputs as of '+html.escape(game['input_as_of'])+'. Separate winner calibration is unverified.</p>'
        terms=[t for t in data['contracts'] if t['game_id']==c['game_id'] and t['primary']]
        for term in terms:
            page+='<p><strong>'+html.escape(term['market'].title()+' '+term['side'])+' · '+f"{100*term['side_probability']:.2f}%"+'</strong><br>'+html.escape(term['proposition'])+'<br>Observed: '+html.escape(term['observed_at'])+'. Exact equality: '+html.escape(term['equality_settles'])+'. Full game including overtime. No executable quote.</p>'
        if not terms:page+='<p>No authenticated observed primary contract for spread or total. Forecast retained.</p>'
        page+='</details></article>'
    page+='</div><p><a href="manifest.json">Card manifest and source cutoff</a></p></main></body></html>\n'
    (OUT/'index.html').write_text(page)
    print(json.dumps({'status':'RENDERED','cards':len(metadata),'bytes':sum(c['bytes'] for c in metadata),'maximum_content_y':max(c['last_content_y'] for c in metadata),'new_forecasts':0,'output':str(OUT)}))

if __name__=='__main__':main()
