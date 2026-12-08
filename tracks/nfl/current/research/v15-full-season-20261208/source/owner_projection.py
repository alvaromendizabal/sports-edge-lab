"""Create a digest-bound publication request for public derived owner tables only."""
from pathlib import Path
from t15_support import atomic,digest
import json
TARGET='tracks/nfl/current/research/v15-full-season-20261208'
FILES=('season-census/season-fixture-census.csv','season-census/season-market-census.csv','season-census/provider-events.csv',
       'season-census/unmatched-provider-events.csv','season-census/season-census-receipt.json','season-census/season-picks.csv','season-census/archived-event-id-checks.csv',
       'season-census/all-upcoming-score-receipt.json','season-census/all-upcoming-score-projections.csv',
       'registered-continuation/validation.csv','registered-continuation/receipt.json','registered-continuation/exceptions.csv','registered-continuation/prior-year-custody.json',
       'latest-native-ledger-binding.json','pre-fit-saved-repricing.json')
def write(out,qualification):
    files=list(FILES)
    for n in ('prior-year-scorecards.csv','prior-year-weekly-locks.csv'):
        if (out/'public'/'registered-continuation'/n).is_file():files.append('registered-continuation/'+n)
    manifest={}
    for name in files:
        data=(out/'public'/name).read_bytes()
        atomic(out/'github-season-owner-public'/name,data)
        manifest[name]={'sha256':digest(data),'bytes':len(data)}
    req={'run_id':out.name,'competition':'NFL','branch':'main','repository':'alvaromendizabal/sports-edge-lab','destination':TARGET,
         'qualification_only':qualification,'status':'QUALIFICATION_ONLY' if qualification else 'READY_FOR_AUTHORIZED_GITHUB_PUBLISHER','files':manifest}
    atomic(out/'OWNER_CONTINUATION_PUBLICATION_REQUEST.json',json.dumps(req,sort_keys=True,indent=2).encode())
    return req
