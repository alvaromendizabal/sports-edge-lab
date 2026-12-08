"""Compare confirmed FBS settlements with full-game official scoring and the signed contract."""
import csv,io,gzip,json,zipfile,hashlib
from collections import Counter
from fractions import Fraction
from pathlib import Path
def evaluate(z,app):
    menu={(m['game_id'],m['kind']):m for m in map(json.loads,gzip.decompress(z.read('menus.jsonl.gz')).splitlines()) if str(m['season'])=='2026'}
    schedule={g['game_id']:g for g in json.loads(z.read('V15_SCHEDULE.json'))['rows'] if str(g['season'])=='2026' and g['status']=='completed'}
    settles={s['target_sha256']:s for s in map(json.loads,z.read('settlements.jsonl').splitlines()) if str(s['season'])=='2026'}
    checks=Counter();conflicts=[]
    def official(k,t,g):
        home,away=int(g['home_score']),int(g['away_score'])
        if k=='spread':
            margin=home-away if t['yes_team']==g['home'] else away-home
            assert t['yes_team'] in (g['home'],g['away'])
            yes=margin+Fraction(t['yes_handicap'])>0
        elif k=='total':yes=home+away>Fraction(t['threshold'])
        else:
            assert k=='winner' and g['home']!=g['away']
            yes=(g['home'] if home>away else g['away'])==t['yes_team']
        return 'YES' if yes else 'NO'
    for t in map(json.loads,z.read('targets.jsonl').splitlines()):
        if str(t['season'])!='2026' or t['game_id'] not in schedule or t['status']!='selected' or t['kind'] not in ('spread','total'):continue
        s=settles.get(t['target_sha256'])
        if not s or s['settlement_status']!='verified' or s['result'] not in ('YES','NO'):
            checks[t['kind']+'/'+t['evidence_level']+'/unverified']+=1;continue
        g=schedule[t['game_id']];score=official(t['kind'],t,g)
        checks[t['kind']+'/'+t['evidence_level']+('/agreement' if s['result']==score else '/conflict')]+=1
        if s['result']!=score:conflicts.append(dict(game_id=t['game_id'],ticker=t['ticker'],selected=True,actual=s['result'],score=score))
    witnesses=zipfile.ZipFile(io.BytesIO(app.read('evidence/v167-native-settlement-sources.zip')))
    source_cache={}
    for a in csv.DictReader(io.StringIO(gzip.decompress(z.read('V167_POSSIBLE_NATIVE_CONTRACTS.csv.gz')).decode())):
        s=a['settlement_source_sha256']
        if s not in source_cache:
            body=witnesses.read('objects/'+s)
            assert hashlib.sha256(body).hexdigest()==s
            doc=json.loads(body)
            source_cache[s]={t['ticker']:t for t in doc['markets']}
        native=source_cache[s][a['ticker']]
        g=schedule[a['game_id']]
        m=next(t for t in menu[a['game_id'],a['kind']]['members'] if t['ticker']==a['ticker'])
        result=official(a['kind'],m,g)
        raw=native['result'].upper()
        checks['possible/'+a['kind']+('/agreement' if raw==result else '/conflict')]+=1
        if result!=raw:
            conflicts.append(dict(game_id=a['game_id'],away=g['away'],home=g['home'],away_score=g['away_score'],home_score=g['home_score'],ticker=a['ticker'],native_rule=native['rules_primary'],native_result=raw,score_implied_result=result,settled_utc=native['settlement_ts'],settlement_source_sha256=s,selected=False,held_grade='unresolved'))
    return dict(checks=dict(sorted(checks.items())),conflicts=conflicts)
if __name__=='__main__':
    root=Path(__file__).resolve().parent
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('return_zip',type=Path)
    parser.add_argument('v167_source_package',type=Path)
    args=parser.parse_args()
    with zipfile.ZipFile(args.return_zip) as z,zipfile.ZipFile(args.v167_source_package) as app: result=evaluate(z,app)
    (root/'settlement-comparison.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(result['checks'])
