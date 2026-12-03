"""Deterministic phone graphics from the admitted V138 public game projection.

The same measured instructions produce PNG and SVG. No model fitting, source
retrieval, forecast selection, price refresh, or private data export is performed.
"""
from __future__ import annotations
import gzip
import hashlib
import html
import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from PIL import Image, ImageDraw, ImageFont
from build_v138_board import DEST, canonical, require, public_boundary, read_json

OUT=DEST/'assets'
FOREST='#142D2A'
PAPER='#F2F6F5'
SECONDARY='#566B61'
LIME='#CDF29B'
AMBER='#985020'
WHITE='#FFFFFF'
RULE='#D3DFDB'
FONT_ROOT=Path('/usr/share/fonts/truetype/open-sans')
FONTS={'regular':FONT_ROOT/'OpenSans-Regular.ttf','semibold':FONT_ROOT/'OpenSans-Semibold.ttf','bold':FONT_ROOT/'OpenSans-Bold.ttf','display':FONT_ROOT/'OpenSans-CondBold.ttf'}
PST=ZoneInfo('America/Los_Angeles')

class Canvas:
    def __init__(self, width: int, height: int, title: str, description: str):
        self.width, self.height = width, height
        self.im = Image.new("RGB", (width, height), PAPER)
        self.draw = ImageDraw.Draw(self.im)
        self.elements = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{html.escape(title)}</title>',
            f'<desc id="desc">{html.escape(description)}</desc>',
            f'<rect width="{width}" height="{height}" fill="{PAPER}"/>',
        ]
        self.bounds = []

    def rect(self, box, fill, radius=0, stroke=None, stroke_width=1):
        x, y, w, h = box
        self.draw.rounded_rectangle((x, y, x + w, y + h), radius=radius, fill=fill, outline=stroke, width=stroke_width)
        self.elements.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{stroke_width}"' if stroke else "") + '/>')

    def line(self, xy, fill=RULE, width=2):
        self.draw.line(xy, fill=fill, width=width)
        self.elements.append(f'<line x1="{xy[0]}" y1="{xy[1]}" x2="{xy[2]}" y2="{xy[3]}" stroke="{fill}" stroke-width="{width}"/>')

    def text(self, x, y, text, size=32, fill=FOREST, weight="regular", max_width=None):
        font = ImageFont.truetype(str(FONTS[weight]), size)
        bounds = self.draw.textbbox((x, y), text, font=font, anchor="lt")
        if max_width is not None and bounds[2] - bounds[0] > max_width:
            raise ValueError(f"Text exceeds declared width: {text!r}, {bounds}, maximum={max_width}")
        if not (0 <= bounds[0] and bounds[2] <= self.width and 0 <= bounds[1] and bounds[3] <= self.height):
            raise ValueError(f"Text outside artwork: {text!r}: {bounds}")
        self.draw.text((x, y), text, font=font, fill=fill, anchor="lt")
        # SVG uses an alphabetic baseline; map the TrueType top anchor exactly.
        baseline = y - font.getbbox(text, anchor="ls")[1]
        family = "Open Sans Condensed" if weight == "display" else "Open Sans"
        fontweight = 700 if weight in ("bold", "display") else (600 if weight == "semibold" else 400)
        self.elements.append(f'<text x="{x}" y="{baseline}" font-family="{family}, sans-serif" font-size="{size}" font-weight="{fontweight}" fill="{fill}">{html.escape(text)}</text>')
        self.bounds.append({"text": text, "font_pixels": size, "bounds": list(bounds)})
        return bounds[3] - bounds[1]

    def paragraph(self, x, y, text, width, size=30, fill=SECONDARY, weight="regular", line_height=None):
        font = ImageFont.truetype(str(FONTS[weight]), size)
        line_height = line_height or round(size * 1.45)
        lines = []
        current = ""
        for word in text.split():
            trial = word if not current else current + " " + word
            if self.draw.textlength(trial, font=font) <= width:
                current = trial
            else:
                if not current:
                    raise ValueError(f"Word cannot fit: {word}")
                lines.append(current)
                current = word
        if current:
            lines.append(current)
        for i, line in enumerate(lines):
            self.text(x, y + i * line_height, line, size, fill, weight, width)
        return len(lines) * line_height

    def save(self, stem):
        png = OUT / f"{stem}.png"
        svg = OUT / f"{stem}.svg"
        # Palette encoding is used only when it preserves every pixel exactly.
        palette = self.im.getcolors(maxcolors=256)
        if palette is not None:
            encoded = self.im.convert("P", palette=Image.Palette.ADAPTIVE, colors=len(palette))
            if encoded.convert("RGB").tobytes() != self.im.tobytes():
                encoded = self.im
        else:
            encoded = self.im
        encoded.save(png, optimize=True, compress_level=9)
        svg.write_text("\n".join(self.elements) + "\n</svg>\n")
        return {"png": str(png), "svg": str(svg), "width": self.width, "height": self.height, "text_bounds": self.bounds}


def clock(value, weekday=False):
    dt=datetime.fromisoformat(value.replace('Z','+00:00'))
    require(dt.tzinfo is not None,'timezone required on card source clock')
    return dt.astimezone(PST).strftime('%a %b %-d · %-I:%M %p %Z' if weekday else '%b %-d · %-I:%M %p %Z')

def compact(team):
    return {'Jacksonville State':'Jacksonville St.','North Dakota State':'North Dakota St.','San Diego State':'San Diego St.','Georgia Southern':'Georgia Southern'}.get(team,team)

def brand(c):
    c.rect((64,54,44,44),FOREST,9)
    for y in [65,76,87]: c.line((74,y,98,y),LIME,2)
    c.text(127,58,'SPORTS EDGE LAB',30,FOREST,'bold')
    c.text(815,58,'FBS / V138',29,SECONDARY,'semibold',205)

def chosen_label(row,c,side):
    require(c['operator']=='GT' and float(c['strike'])%1==.5,'card exact half-point strict proposition')
    strike=float(c['strike'])
    if c['kind']=='total': return ('Over ' if side=='YES' else 'Under ')+f'{strike:.1f}'
    named=c['team_side'] if side=='YES' else ('home' if c['team_side']=='away' else 'away')
    return compact(row[named])+(' −' if side=='YES' else ' +')+f'{strike:.1f}'

def public_weekly(board):
    by={c['alias']:c for c in board['contracts']}
    games=sorted((g for g in board['games'] if not g['completed']),key=lambda g:(g['kickoff_utc'],g['game_id']))
    require(len(games)==11,'complete upcoming graphic population')
    result={'schema':'fbs.v138.public-upcoming-graphics.v1','source_board_as_of':board['snapshot']['as_of'],'source_capture_as_of':board['source_coverage']['source_capture_as_of'],'source_evidence_sha256':board['provenance'][0]['sha256'],'snapshot_label_pacific':clock(board['snapshot']['as_of']),'scope':'Selected saved pregame snapshots; 2026 selection-exposed; early horizon unvalidated','new_model_fits':0,'new_provider_requests':0,'winner_probabilities_held':11,'games':[]}
    for g in games:
        require(g['upcoming_winner_probability_held'] and g['values']['win_probability'] is None,'held winner in phone card')
        m,t=g['values']['expected_home_minus_away_margin'],g['values']['expected_combined_total']
        require(m!=0,'renderer must not invent a point winner tie rule')
        row={'game_id':g['game_id'],'away':g['away'],'home':g['home'],'kickoff_utc':g['kickoff_utc'],'kickoff_pacific':clock(g['kickoff_utc'],True),'home_margin':round(m,2),'total':round(t,2),'away_score':round((t-m)/2,2),'home_score':round((t+m)/2,2),'point_winner':g['values']['point_winner_baseline'],'winner_probability':None,'winner_probability_status':'HELD','model_input_information_as_of':g['roles']['point_model_identities']['margin']['information_as_of'],'contracts':{}}
        for kind,key in [('spread','preferred_spread'),('total','preferred_total')]:
            v=by.get(g[key]);c=None
            if v is not None:
                require(v['game_id']==g['game_id'] and v['terms_verified'] and v['primary'],'exact qualified primary join')
                require(v['point_baseline_comparison_checked'],'point baseline source authority')
                require(v['period']=='FULL_GAME' and v['overtime_included'] and v['equality_settles']=='NO','authentic card contract settlement')
                if kind=='spread': require(v['side_probability'] is None and not v['probability_qualified'],'held spread card')
                else: require(v['probability_qualified'],'qualified total card authority')
                chosen=v['side'] if v['probability_qualified'] else v['point_baseline_side']
                ask=v['observed_ask'].get(chosen) or {}
                c={'kind':kind,'operator':v['operator'],'strike':float(v['strike']),'team_side':v['yes_team_side'],'point_baseline_side':v['point_baseline_side'],'saved_side':v['side'],'saved_side_probability':v['side_probability'],'qualified_probability':v['probability_qualified'],'source_observed_at':v['source_observed_at'],'ask_observed_at':ask.get('observed_at'),'chosen_observed_ask_cents':round(float(ask['price'])*100,2) if ask.get('price') is not None else None,'equality_settles':'NO','current_execution_guaranteed':False,'net_return':None}
                c['point_label']=chosen_label(row,c,c['point_baseline_side']);c['selected_label']=chosen_label(row,c,chosen)
            row['contracts'][kind]=c
        result['games'].append(row)
    require(sum(r['contracts']['total'] is not None for r in result['games'])==9,'nine total card contracts')
    public_boundary(result)
    return result

def individual(data,row,index):
    alt=f"{row['away']} at {row['home']}, {row['kickoff_pacific']}. Saved point winner {row['point_winner']} by {abs(row['home_margin']):.1f}; total {row['total']:.1f}. Winner and spread probabilities held. 2026 selection-exposed; early horizon unvalidated. Board {data['snapshot_label_pacific']}."
    c=Canvas(1080,1920,f"FBS saved research: {row['away']} at {row['home']}",alt);brand(c)
    c.rect((48,138,984,350),FOREST,28)
    c.text(82,169,'SAVED PREGAME RESEARCH',32,LIME,'bold',915)
    c.text(80,225,compact(row['away']),66,PAPER,'display',920)
    c.text(80,303,'at '+compact(row['home']),66,PAPER,'display',920)
    c.text(83,414,row['kickoff_pacific'],34,PAPER,'semibold',915)
    c.rect((64,519,952,269),WHITE,24)
    c.text(94,549,'POINT BASELINE',32,SECONDARY,'bold',890)
    c.text(92,600,f"{compact(row['point_winner'])} by {abs(row['home_margin']):.1f}",57,FOREST,'display',892)
    c.text(94,678,f"Scores: {row['away_score']:.1f} away / {row['home_score']:.1f} home",34,SECONDARY,max_width=890)
    c.text(94,731,f"Point total {row['total']:.1f} · winner probability held",32,SECONDARY,max_width=890)
    for kind,y,color in [('spread',818,WHITE),('total',1118,LIME)]:
        v=row['contracts'][kind];c.rect((64,y,952,270),color,24)
        c.text(94,y+28,'KALSHI '+('SPREAD · POINT BASELINE' if kind=='spread' else 'TOTAL · SAVED PROBABILITY'),30,FOREST,'bold',890)
        if not v:
            c.text(92,y+82,'No admitted primary market',53,FOREST,'display',890)
            c.text(94,y+166,'The game stays in the complete board.',33,SECONDARY,max_width=890)
            c.text(94,y+216,'No threshold or price is inferred.',32,SECONDARY,max_width=890)
        elif kind=='spread':
            c.text(92,y+82,v['point_label'],57,FOREST,'display',890)
            c.text(94,y+163,f"{v['point_baseline_side']} on the exact saved proposition",33,SECONDARY,max_width=890)
            ask=v['chosen_observed_ask_cents'];a=f'{ask:g}¢' if ask is not None else 'unavailable'
            c.text(94,y+214,f"Probability held · saved ask {a}",32,SECONDARY,max_width=890)
        else:
            c.text(92,y+82,f"{v['selected_label']} · {100*v['saved_side_probability']:.1f}%",61,FOREST,'display',890)
            c.text(94,y+164,'Early horizon has not been validated.',33,FOREST,max_width=890)
            c.text(94,y+214,'Point baseline: '+v['point_label'],32,SECONDARY,max_width=890)
    c.text(72,1430,'2026 SELECTION-EXPOSED',33,FOREST,'bold',940)
    c.text(72,1484,'Board: '+data['snapshot_label_pacific'],33,SECONDARY,'semibold',938)
    c.text(72,1536,'Inputs: '+clock(row['model_input_information_as_of']),32,SECONDARY,max_width=938)
    c.line((68,1602,1012,1602))
    c.paragraph(72,1641,'Saved analytical values. No live-price or net-return claim. Weather and availability are not inputs to these saved models.',930,33,SECONDARY,line_height=46)
    c.line((68,1816,1012,1816))
    c.text(72,1852,f'V138 REPORTING · GAME {index:02d} OF 11',30,FOREST,'bold',938)
    return c.save(f'fbs-v138-game-{index:02d}')|{'kind':'individual_game','game_ids':[row['game_id']],'alt':alt}

def overview(data,rows,index,offset):
    alt=f"FBS upcoming saved research, page {index} of 4. {len(rows)} games, every upcoming game retained across four cards. Winner and spread probabilities are held; totals retain an unvalidated early horizon."
    c=Canvas(1080,1920,'FBS upcoming research board',alt);brand(c)
    c.rect((48,138,984,242),FOREST,28)
    c.text(82,174,'THE UPCOMING BOARD',32,LIME,'bold',915)
    c.text(80,232,'Research snapshots',78,PAPER,'display',920)
    c.text(84,326,data['snapshot_label_pacific'],32,LIME,'semibold',915)
    for j,row in enumerate(rows):
        y=426+j*366;c.rect((64,y,952,338),WHITE,24)
        c.text(94,y+27,row['kickoff_pacific'],31,SECONDARY,'semibold',890)
        c.text(92,y+79,compact(row['away'])+' at '+compact(row['home']),47,FOREST,'display',890)
        c.text(94,y+145,f"Point: {compact(row['point_winner'])} by {abs(row['home_margin']):.1f}",34,FOREST,'semibold',890)
        c.text(94,y+195,f"Total {row['total']:.1f} · winner probability held",32,SECONDARY,max_width=890)
        sp,tp=row['contracts']['spread'],row['contracts']['total']
        c.text(94,y+245,'Spread baseline: '+(sp['point_label'] if sp else 'market missing'),31,SECONDARY,max_width=890)
        c.text(94,y+292,'Total model: '+(f"{tp['selected_label']} · {100*tp['saved_side_probability']:.1f}%" if tp else 'market missing'),32,FOREST,'semibold',890)
    if len(rows)<3:
        c.rect((64,1175,952,250),LIME,24)
        c.text(94,1206,'ALL 11 UPCOMING GAMES RETAINED',33,FOREST,'bold',890)
        c.paragraph(94,1266,'Nine games have admitted primary markets. Missing contracts remain visible on the other two.',870,34,FOREST,line_height=47)
    c.line((68,1567,1012,1567))
    c.paragraph(72,1608,'2026 selection-exposed. Winner and spread probabilities held. Early horizons unvalidated; point and probability models can disagree.',930,34,SECONDARY,line_height=48)
    c.text(72,1832,f'V138 REPORTING · PAGE {index} OF 4 · NO LIVE PRICES',30,FOREST,'bold',938)
    return c.save(f'fbs-v138-weekly-{index:02d}')|{'kind':'weekly_overview','game_ids':[r['game_id'] for r in rows],'alt':alt}

def release_card(status):
    alt='V138 release verified: 13 fresh sealed checks plus one source-equivalent prior preparation reuse. Owner execution pending; 48 estimator and 96 calibration components registered in 24 matched residual pairs. No new accuracy claim.'
    c=Canvas(1080,1920,'FBS V138 research continuation',alt);brand(c)
    c.rect((48,138,984,349),FOREST,28)
    c.text(82,175,'VERIFIED RESEARCH RELEASE',32,LIME,'bold',915)
    c.text(80,231,'A stronger next test.',85,PAPER,'display',920)
    c.text(82,343,'Owner execution is next.',51,PAPER,'display',915)
    c.text(84,423,clock(status['status_as_of_utc']),32,LIME,'semibold',915)
    c.rect((64,523,952,267),WHITE,24)
    c.text(94,553,'NATIVE QUALIFICATION',32,SECONDARY,'bold',890)
    c.text(92,600,'13 + 1',103,FOREST,'display',890)
    c.text(94,732,'Fresh checks + source-equivalent prior reuse',33,SECONDARY,max_width=890)
    c.rect((64,821,952,285),LIME,24)
    c.text(94,852,'NEW MATCHED RESIDUAL RESEARCH',31,FOREST,'bold',890)
    c.text(92,905,'48 + 96',103,FOREST,'display',890)
    c.text(94,1037,'Estimator + calibration ceilings · 24 pairs',33,FOREST,max_width=890)
    c.rect((64,1137,952,271),WHITE,24)
    c.text(94,1168,'PRESERVE THE EARLIER CHECKPOINT',31,SECONDARY,'bold',890)
    c.text(92,1221,'282 + 564',93,FOREST,'display',890)
    c.text(94,1342,'Earlier base fits + calibrations, subject to reuse checks',30,SECONDARY,max_width=890)
    c.line((68,1457,1012,1457))
    c.paragraph(72,1495,'The latest V137 owner run added zero fits. V138 is verified and uploaded; new research results await owner execution.',930,35,SECONDARY,line_height=49)
    c.paragraph(72,1684,'A prior resource refusal remains disclosed. Launch checks capacity again. No accuracy improvement is claimed.',930,33,SECONDARY,line_height=46)
    c.text(72,1851,'FBS / V138 · RELEASE EVIDENCE, NOT RESULTS',30,FOREST,'bold',938)
    return c.save('fbs-v138-release-story')|{'kind':'release_status','game_ids':[],'alt':alt,'title':'V138 release and recovery evidence'}

def main():
    OUT.mkdir(exist_ok=True)
    board=read_json(DEST/'board.json.gz');status=read_json(DEST/'release-status.json');data=public_weekly(board)
    (DEST/'weekly-public-data.json').write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
    assets=[release_card(status)]
    assets += [individual(data,row,index) for index,row in enumerate(data['games'],1)]
    assets += [overview(data,data['games'][offset:offset+3],offset//3+1,offset) for offset in range(0,11,3)]
    for a in assets:
        bounds=a.pop('text_bounds');a['all_text_bounds_verified']=True;a['minimum_font_pixels']=min(v['font_pixels'] for v in bounds)
        for kind in ['png','svg']:
            p=Path(a[kind]);a[kind+'_bytes']=p.stat().st_size;a[kind+'_sha256']=hashlib.sha256(p.read_bytes()).hexdigest();a[kind]='assets/'+p.name
    expected=sorted(r['game_id'] for r in data['games'])
    for kind in ['individual_game','weekly_overview']:require(sorted(i for a in assets if a['kind']==kind for i in a['game_ids'])==expected,'all upcoming graphic membership')
    manifest={'schema':'fbs.v138.public-weekly-graphics.v1','source_board_as_of':data['source_board_as_of'],'source_evidence_sha256':data['source_evidence_sha256'],'public_data_sha256':hashlib.sha256((DEST/'weekly-public-data.json').read_bytes()).hexdigest(),'all_upcoming_games_accounted_for':True,'individual_game_count':11,'overview_page_count':4,'publication_status':'PREPARED_LOCAL_ONLY','assets':assets}
    public_boundary(manifest);(DEST/'weekly-graphics.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'status':'RENDERED_FROM_PUBLIC_SNAPSHOT','assets':len(assets),'games':11,'png_bytes':sum(a['png_bytes'] for a in assets),'svg_bytes':sum(a['svg_bytes'] for a in assets)}))
if __name__=='__main__':main()
