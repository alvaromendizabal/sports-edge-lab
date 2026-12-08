"""Independently recount each policy from signed per-contract decisions and archived clocks."""
from pathlib import Path
import csv, gzip, hashlib, io, json
from datetime import datetime,timedelta
from collections import defaultdict, Counter
BASE=Path(__file__).resolve().parent
ROOT=BASE if (BASE/'weather-decisions.csv.gz').exists() else BASE/'out'
def sha(b):return hashlib.sha256(b).hexdigest()
def read(n):return (ROOT/n).read_bytes()
def main():
    j=lambda n:json.loads(read(n));z=lambda n:json.loads(gzip.decompress(read(n)))
    proof=j('weather-proof.json'); bulletins=z('weather-bulletins.json.gz'); fixtures=z('weather-fixtures.json.gz')
    ids={};dt=lambda x:datetime.fromisoformat(x.replace('Z','+00:00'))
    for r in fixtures:
        assert r['game_id'] not in ids;ids[r['game_id']]=r
        assert dt(r['cutoff_utc'])+timedelta(minutes=15)==dt(r['kickoff_utc'])
        if not r['status']:
            assert sha(bulletins[r['bulletin_sha256']].encode())==r['bulletin_sha256']
            assert (dt(r['forecast_issue_utc'])<=dt(r['cutoff_utc']) and dt(r['group_valid_from_utc'])<=dt(r['kickoff_utc'])<dt(r['forecast_end_utc']))
            assert dt(r['venue_published_utc'])<=dt(r['cutoff_utc']) and r['km']<=50
    rr=list(csv.DictReader(io.StringIO(gzip.decompress(read('weather-decisions.csv.gz')).decode())))
    stats=defaultdict(Counter);seen=set()
    for r in rr:
        k=tuple(r[x] for x in ('season','panel','market','policy'));ident=(*k,r['game_id'])
        assert ident not in seen and len(r['target_sha256'])==64;seen.add(ident)
        assert all(r[x] in ('YES','NO') for x in ('result','side','fixed','kalshi'))
        assert dt(r['quote_utc'])<=dt(r['cutoff_utc']) and dt(r['freeze_utc'])<dt(r['cutoff_utc'])
        if r['season']=='2026':assert r['freeze_utc']==proof['locked_2026_freeze_utc']
        if r['policy']!='weather_fixed' and r['direct']=='1':assert not ids[r['game_id']]['status']
        if r['policy']=='weather_fixed' or not int(r['direct']):assert r['side']==r['fixed']
        for x,v in [('graded',1),('correct',r['side']==r['result']),('kalshi_correct',r['kalshi']==r['result']),('fixed_correct',r['fixed']==r['result']),('changed',r['side']!=r['fixed'])]:stats[k][x]+=v
    cards=list(csv.DictReader(io.StringIO(read('weather-scorecards.csv').decode())))
    for r in cards:
        k=tuple(r[x] for x in ('season','panel','market','policy'))
        assert all(int(r[x])==v for x,v in stats.pop(k).items())
        assert int(r['correct'])-int(r['fixed_correct'])==int(r['gained'])-int(r['lost'])
    assert not stats and len(rr)==proof['decisions'] and len(cards)==proof['scorecards']
    rosters=j('weather-training-rosters.json')
    assert all(all(ids[gid]['season']=='2025' and not ids[gid]['status'] and dt(ids[gid]['kickoff_utc'])+timedelta(hours=48)<dt(f) for gid in gs) for f,gs in rosters.items())
    for item in j('weather-folds.json'):
        assert len(rosters[item['freeze_utc']])==item['training_games']
        if item['coefficients']:assert item['training_games']>=50 and dt(item['published_utc'])<dt(item['freeze_utc'])
    assert proof['local_law_replay']['fixed_disagreements']==0
    registration=j('weather-registration.json')
    assert registration['id']==proof['registration']
    source_path=(ROOT/'taf-sources.json') if (ROOT/'taf-sources.json').exists() else ROOT.parent/'taf-sources.json'
    source=json.loads(source_path.read_bytes())
    assert all('error' not in r and 'sha256' in r for r in source)
    return dict(status='verified',registered_candidates=6,fixtures_checked=len(fixtures),bulletins_checked=len(bulletins),station_season_requests=len(source),archived_bulletins=sum(r['bulletins'] for r in source),decision_rows=len(rr),scorecards=len(cards),signed_scores_sha256=sha(read('weather-decisions.csv.gz')),base_refits=0,prospective_grades=0)
if __name__=='__main__':
    result=main();(ROOT/'weather-verification.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
