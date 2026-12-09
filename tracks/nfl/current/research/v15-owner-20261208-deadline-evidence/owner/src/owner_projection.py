"""Create a digest-bound publication request for public derived owner tables only."""
from pathlib import Path
from t15_support import atomic,digest
import json
TARGET='tracks/nfl/current/research/v15-owner-native-returns'
FILES=('reviewed-primary/current-team-winner-picks.csv','reviewed-primary/current-team-winner-receipt.json','reviewed-primary/champion-picks.csv','reviewed-primary/champion-receipt.json','season-census/original-score-previews.csv','projection-sources/original-forecast-roles.csv','projection-sources/original-forecast-roles.json','paired-review/original-total-issues.csv','paired-review/paired-game-decisions.csv','paired-review/paired-scorecards.csv','season-census/season-fixture-census.csv','season-census/season-market-census.csv','season-census/provider-events.csv',
       'season-census/unmatched-provider-events.csv','season-census/season-census-receipt.json','season-census/season-picks.csv','season-census/archived-event-id-checks.csv',
       'season-census/all-upcoming-score-receipt.json','season-census/all-upcoming-score-projections.csv',
       'registered-continuation/validation.csv','registered-continuation/receipt.json','registered-continuation/exceptions.csv','registered-continuation/prior-year-custody.json',
       'latest-native-ledger-binding.json','pre-fit-saved-repricing.json')
def write(out,qualification):
    files=list(FILES)
    for n in ('prior-year-scorecards.csv','prior-year-weekly-locks.csv','monday-committee-custody.json',
              'monday-committee-scorecards.csv','monday-committee-weekly-locks.csv','setting-grid-custody.json',
              'setting-grid-matrix-scorecards.csv','setting-grid-matrix-feature-contrasts.csv',
              'setting-grid-matrix-weekly-selector.csv','setting-grid-matrix-week-locks.csv'):
        if (out/'public'/'registered-continuation'/n).is_file():files.append('registered-continuation/'+n)
    for path in sorted((out/'public'/'registered-continuation').glob('prior-law-*')):
        files.append('registered-continuation/'+path.name)
    for pattern in ('ranked-primary-*','original-n231-pmfs-*'):
        files += ['registered-continuation/'+p.name for p in sorted((out/'public'/'registered-continuation').glob(pattern))]
    for path in sorted((out/'public'/'registered-continuation').glob('n231-heldout-*')):
        files.append('registered-continuation/'+path.name)
    for path in sorted((out/'public'/'registered-continuation').glob('sport-fallback-*')):
        files.append('registered-continuation/'+path.name)
    for path in sorted((out/'public'/'registered-continuation').glob('projection-audit-*')):
        files.append('registered-continuation/'+path.name)
    for path in sorted((out/'public').glob('paid-history-*')):
        if path.suffix in ('.csv','.json'):
            files.append(path.name)
    extra=json.loads((out/'public/forecast-cutoffs/owner-receipt.json').read_bytes())
    files += ['forecast-cutoffs/'+n for n in sorted(extra['files'])]
    files += ['forecast-cutoffs/owner-receipt.json']
    manifest={}
    for name in files:
        data=(out/'public'/name).read_bytes()
        atomic(out/'github-season-owner-public'/name,data)
        manifest[name]={'sha256':digest(data),'bytes':len(data)}
    req={'run_id':out.name,'competition':'NFL','branch':'main','repository':'alvaromendizabal/sports-edge-lab','destination':TARGET+'/'+out.name,
         'qualification_only':qualification,'status':'QUALIFICATION_ONLY' if qualification else 'READY_FOR_AUTHORIZED_GITHUB_PUBLISHER','files':manifest}
    atomic(out/'OWNER_CONTINUATION_PUBLICATION_REQUEST.json',json.dumps(req,sort_keys=True,indent=2).encode())
    return req
