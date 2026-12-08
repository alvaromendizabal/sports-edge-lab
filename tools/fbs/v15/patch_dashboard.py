"""Update only the scoped freshness merge in the FBS V15 self-contained dashboard."""
from pathlib import Path
import argparse
def apply(text,helper):
    if 'function combineFbsEditions(' not in text:
        marker='async function start(){'
        if text.count(marker)!=1:raise ValueError('Unknown dashboard startup')
        text=text.replace(marker,helper.rstrip()+'\n\n'+marker)
    previous='if(!board||live.verified>board.verified)show(live,"GitHub board")'
    updated='show(combineFbsEditions(board,live),"GitHub board")'
    text=text.replace(previous,updated)
    old='show({version:1,year,verified:pointer.as_of_utc,manifest:pointer.manifest_sha256,'
    new='show(combineFbsEditions(board,{version:1,year,verified:pointer.as_of_utc,forward_verified:upcoming.reduce((latest,row)=>Date.parse(row.checked_utc)>Date.parse(latest)?row.checked_utc:latest,pointer.as_of_utc),manifest:pointer.manifest_sha256,'
    if old in text:
        text=text.replace(old,new).replace('tests:[]},"Verified live production owner")','tests:[]}),"Verified live production owner")')
    if updated not in text or new not in text:raise ValueError('Owner or public dashboard is missing the scoped merge')
    return text
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('page',type=Path);args=parser.parse_args();helper=Path(__file__).with_name('scoped-editions.js').read_text();args.page.write_text(apply(args.page.read_text(),helper))
