from pathlib import Path
import sys,zipfile,json,csv,io,gzip,hashlib,boto3
from unittest.mock import patch
for v,prefix in [(168,'70b52bc077d3'),(167,'dc9a38bed647')]:sys.path.append(str(Path.home()/f'sports_edge_lab_fbs_v{v}_{prefix}.pyz'))
import kalshi_history168 as store,kalshi_history170 as k
s3=boto3.client('s3',region_name='us-west-2');bh='3fc738270cc9891fc9e7a02f89baa046367f9a3762502397b6a0d034136d48d2';raw=s3.get_object(Bucket=store.BUCKET,Key='tracks/ncaaf/derived/fbs_v169/public/v1/sha256/'+bh+'/board.zip')['Body'].read();assert hashlib.sha256(raw).hexdigest()==bh
z=zipfile.ZipFile(io.BytesIO(raw));cal=list(csv.DictReader(io.StringIO(z.read('season.csv').decode('utf-8-sig'))));game=next(g for g in cal if g['game_id']=='401856636');g=game['game_id'];cut=game['cutoff_utc'];empty=store.gzwrite(store.csv_bytes([]));audit=dict(signature='qualification fault injection omitted previous featured event ID',matched_events=0,source_requests=[],provider_requests_this_invocation=0,provider_requests_for_edition=0,alternate_offers=0,coverage_gaps=[dict(game_id=g)],errors=[])
with patch.object(store,'resolve',return_value=(empty,empty,audit)):
 r=k.resolve([game],s3,None)
assert r[2]['matched_events']==1 and len(r[2]['source_requests'])==1 and r[2]['source_requests'][0]['game_id']==g and not r[2]['errors'] and not r[2]['coverage_gaps'];actual=list(csv.DictReader(io.StringIO(gzip.decompress(r[1]).decode())));assert actual and all(x['bookmaker']=='kalshi' for x in actual);print('Recovered',g,r[2]['source_requests'][0]['event_id'],len(actual),'actual offers:',sorted({x['market_key'] for x in actual}));
with patch.object(store,'resolve',return_value=r):
 repeat=k.resolve([game],s3,None);assert repeat==r
path=Path(__file__).resolve().parent/'edition'/'independent-event-test.json';path.write_text(json.dumps(dict(game_id=g,fixture=game['away']+' at '+game['home'],cutoff_utc=cut,observed_offers=len(actual),market_keys=sorted(set(x['market_key'] for x in actual)),detail=r[2]['source_requests'],directory=r[2]['independent_event_listings'],populated_state_reused_unchanged=True,simulated_missing_event_id=True),sort_keys=True));
