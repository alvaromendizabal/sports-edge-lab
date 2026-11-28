"""Render release-only FBS phone cards from public preparation facts.

Reuses the existing phone renderer's fonts, pixel-bound checks and PNG metadata.
It does not touch the scientific board, old game cards, model values or odds.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
from render_phone_cards import Page, MINT, AMBER, INK, MUTED, LINE, PANEL, stamp


def render(status, directory):
    assert status['owner'] == 'FBS' and status['product'] == 'Spread & Totals'
    f = status['new_opponent_features_per_target']; b = status['registered_base_fit_budget']
    assert f['primitive_columns'] + f['algebra_columns'] == f['total_columns']
    assert b['opponent'] + b['weather_and_venue'] == b['total']
    assert status['forecast_snapshot_replaced'] is False and status['owner_research_result_verified'] is False
    directory.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256(json.dumps(status, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    records=[]
    for kind in ('status','research'):
        p=Page()
        p.text((52,55),'SPORTS EDGE LAB · FBS',43,MINT,True)
        p.text((48,130),'Spread & Totals',94,INK,True)
        p.text((52,260),'V121 · prepared and verified',48,INK,True,width=1180)
        p.text((52,345),'MAIN RESEARCH RESULT PENDING',42,AMBER,True,width=1180)
        p.draw.line((50,420,1240,420),fill=LINE,width=2)
        if kind=='status':
            p.text((52,485),'Ready for the owner run',63,INK,True,width=1170)
            p.text((52,590),'Native startup, recovery boundaries and actual feature catalogs qualified.',47,MUTED,width=1170,max_lines=3)
            p.draw.rounded_rectangle((48,835,1242,1205),radius=24,fill=PANEL,outline=LINE,width=2)
            p.text((82,875),'120',140,MINT,True)
            p.text((82,1050),'maximum registered new base fits',43,INK,width=1100,max_lines=2)
            p.text((52,1280),'72 opponent + 48 weather / venue',52,INK,True,width=1170,max_lines=2)
            p.text((52,1455),'A fit budget is not a completed result. New champions, updated forecasts and actual fit counts await a verified owner return.',47,MUTED,width=1170,max_lines=5)
            p.text((52,1815),'Weather and roof context',55,INK,True,width=1170)
            p.text((52,1920),'Forecast weather stays separate from stadium structure and actual roof position. Unknown inputs remain visible.',46,MUTED,width=1170,max_lines=4)
            p.text((52,2240),'No forecast or price refresh claimed.',43,AMBER,True,width=1170,max_lines=2)
        else:
            p.text((52,485),'Opponent-aware research',63,INK,True,width=1170)
            p.text((52,610),'2,676',145,MINT,True)
            p.text((52,800),'new columns per target',54,INK,True,width=1170)
            p.text((52,900),'372 primitive summaries + 2,304 derived terms; both native target catalogs verified.',46,MUTED,width=1170,max_lines=3)
            y=1140
            for title, detail in [('Adjusted performance','Team, offense and defense strength.'),('Shared opponents','Common-opponent and short-path comparisons.'),('Schedule strength','Opponent difficulty, support and missing history.')]:
                p.text((52,y),title,54,INK,True,width=1170)
                p.text((52,y+85),detail,44,MUTED,width=1170,max_lines=2);y+=240
            p.text((52,1930),'Train: 2024 / 2025',48,INK,True,width=1170)
            p.text((52,2010),'Select: exposed 2026 validation',48,AMBER,True,width=1170)
            p.text((52,2120),'Derived features are hypotheses. More columns do not prove higher accuracy or profit.',46,MUTED,width=1170,max_lines=3)
        p.draw.line((50,2450,1240,2450),fill=LINE,width=2)
        p.text((52,2500),'Displayed forecasts: '+stamp(status['forecast_as_of']),40,INK,width=1170,max_lines=2)
        p.text((52,2610),'Prepared '+stamp(status['prepared_at_utc']),38,MUTED,width=1170)
        p.text((52,2690),'Public release update · result pending',38,AMBER,width=1170)
        name='fbs_v121_release_'+kind+'.png'
        info=p.save(directory/name,{'owner':'FBS','product':'Spread & Totals','release':'V121','kind':'release_preparation_only','status_sha256':digest,'forecast_as_of':status['forecast_as_of'],'research_result_verified':False})
        records.append({'file':'graphics/'+name,'kind':kind,'title':'V121 preparation' if kind=='status' else 'V121 opponent research','alt':'V121 release preparation facts; no new game prediction or market quote.','caption':'Native qualified; main result pending. Existing forecast cutoff retained.',**info})
    result={'schema':'fbs.spread-totals.release-phone-cards.v1','release':'V121','status_sha256':digest,'pages':records,'scientific_board_changed':False,'new_model_fits':0,'new_probabilities':0,'text_bounds_checked':True}
    (directory/'v121_release_graphics.json').write_text(json.dumps(result,indent=2)+'\n')
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--status',type=Path,required=True);parser.add_argument('--output',type=Path,required=True)
    a=parser.parse_args();r=render(json.loads(a.status.read_text()),a.output)
    print(json.dumps({'status':'PASS','pages':len(r['pages']),'text_bounds_checked':True,'scientific_board_changed':False}))
