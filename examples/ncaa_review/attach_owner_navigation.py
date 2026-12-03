"""Prepare navigation on a complete saved HTML file without changing its data."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

MARKER='<!-- NCAA_SEPARATE_OWNER_NAVIGATION_V1 -->'

def embedded(html,name):
    prefix='const '+name+'='
    if html.count(prefix)!=1:raise ValueError('Exactly one saved '+name+' object is required')
    tail=html.split(prefix,1)[1];_,length=json.JSONDecoder().raw_decode(tail)
    return tail[:length]

def attach(html):
    before={name:embedded(html,name) for name in ('D','OWNER_STATUS')}
    payload=json.loads(before['D'])
    if payload.get('schema')!='sel.ncaa.r58.all_game_cards.v1' or payload.get('product')!='Spread & Totals':raise ValueError('Saved NCAA card schema required')
    if any(row.get('league') not in ('ncaam','ncaaw') for row in payload.get('games',[])):raise ValueError('NCAA rows only')
    if MARKER in html:raise ValueError('Navigation already applied')
    if html.count('</head>')!=1:raise ValueError('A complete original HTML file is required')
    assets=MARKER+'<link rel="stylesheet" href="owner_navigation.css"><script defer src="owner_navigation.js"></script>'
    updated=html.replace('</head>',assets+'</head>',1)
    if any(embedded(updated,name)!=body for name,body in before.items()):raise ValueError('Saved payload changed')
    return updated,dict(saved_objects_byte_exact=True,saved_game_count=len(payload['games']),data_sha256=hashlib.sha256(before['D'].encode()).hexdigest(),new_forecasts=0,owner_fits=0,source_calls=0,published=False)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--input',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    if a.input.resolve()==a.output.resolve():raise ValueError('Preserve the original file; use a distinct output')
    updated,receipt=attach(a.input.read_text());a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(updated)
    a.output.with_suffix('.navigation-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))

if __name__=='__main__':main()
