"""Attach truthful repair2 status without changing an existing NCAA card payload.

Local source preparation only. No source retrieval, model work or publication.
This optional bridge is for standalone HTML without the shared presentation
adapter. The public board's repair2-enabled adapter already owns its integration.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re

MARKER='<!-- NCAA_REPAIR2_ENGINEERING_STATUS_V1 -->'

def encoded_data(html):
    if html.count('const D=') != 1:
        raise ValueError('Exactly one existing card data object is required')
    tail=html.split('const D=',1)[1]
    _,consumed=json.JSONDecoder().raw_decode(tail)
    return tail[:consumed]

def apply_status_overlay(original,status,section):
    before=encoded_data(original)
    payload=json.loads(before)
    if payload.get('schema')!='sel.ncaa.r58.all_game_cards.v1' or payload.get('product')!='Spread & Totals':
        raise ValueError('Exact native NCAA Spread & Totals card schema required')
    games=payload.get('games')
    if not isinstance(games,list) or any(g.get('league') not in ('ncaam','ncaaw') for g in games):
        raise ValueError('NCAA men/women rows only')
    identities=[(g['league'],str(g.get('event_id'))) for g in games]
    if len(set(identities))!=len(identities):
        raise ValueError('Duplicate NCAA league/event identity')
    if status.get('schema')!='sel.ncaa.repair2.public_engineering_status.v1' or status.get('owner')!='ncaa_basketball':
        raise ValueError('Explicit NCAA repair2 status required')
    if status.get('science',{}).get('new_forecasts')!=0 or status.get('snapshot',{}).get('data_refreshed_by_this_update') is not False:
        raise ValueError('A presentation update cannot assert refreshed forecasts')
    if MARKER in original:
        raise ValueError('Original prior HTML is required; status already applied')
    if re.search(r'<script\b[^>]*\bsrc=[\"\'](?:\./)?jmac_presentation\.js[\"\']',original,re.I):
        raise ValueError('Existing presentation adapter owns repair2 integration; do not apply a second bridge')
    if original.count('</head>')!=1 or len(re.findall(r'<body\b[^>]*>',original))!=1:
        raise ValueError('Expected one complete HTML document')
    encoded=json.dumps(status,sort_keys=True,separators=(',',':')).replace('<','\\u003c')
    assets=MARKER+'<link rel="stylesheet" href="repair2_status.css">'+\
        '<script src="repair2_status.js"></script><script>const NCAA_REPAIR2_RELEASE_STATUS='+encoded+';</script>'
    updated=original.replace('</head>',assets+'</head>',1)
    updated=re.sub(r'(<body\b[^>]*>)',lambda m:m.group(1)+section,updated,count=1)
    calls=updated.count('P.cardSvg(c,D)')
    updated=updated.replace('P.cardSvg(c,D)',
        'NCAARepair2Status.decorateCardSvg(P.cardSvg(c,D),NCAA_REPAIR2_RELEASE_STATUS)')
    if encoded_data(updated)!=before:
        raise ValueError('Saved game/forecast payload changed')
    return updated,dict(saved_encoded_payload_sha256=hashlib.sha256(before.encode()).hexdigest(),
        saved_data_bytes_unchanged=True,saved_game_count=len(games),decorated_export_calls=calls,
        new_forecasts=0,new_model_fits=0,source_requests=0,publication_performed=False)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input-html',type=Path,required=True)
    p.add_argument('--output-html',type=Path,required=True)
    p.add_argument('--status-json',type=Path,required=True)
    p.add_argument('--section-html',type=Path,required=True)
    a=p.parse_args()
    if a.input_html.resolve()==a.output_html.resolve():
        raise ValueError('Preserve the original HTML; use a distinct output')
    before=a.input_html.read_bytes()
    updated,report=apply_status_overlay(before.decode(),json.loads(a.status_json.read_text()),a.section_html.read_text())
    body=updated.encode();a.output_html.parent.mkdir(parents=True,exist_ok=True);a.output_html.write_bytes(body)
    report.update(input_sha256=hashlib.sha256(before).hexdigest(),output_sha256=hashlib.sha256(body).hexdigest())
    a.output_html.with_suffix('.repair2-verification.json').write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
    print(json.dumps(report,sort_keys=True))

if __name__=='__main__':main()
