import csv,hashlib,gzip,io,json,zipfile,statistics
from pathlib import Path
from collections import Counter
from datetime import datetime
import boto3
base=Path(__file__).resolve().parent;ed=base/'edition';p=base/'checked-source';p.mkdir(exist_ok=True);summary=json.loads((ed/'source-summary.json').read_bytes());ref=summary['owner_board_sha256'];bucket='sagemaker-sports-edge-lab-560403859723-us-west-2';s3=boto3.client('s3',region_name='us-west-2');sha=lambda x:hashlib.sha256(x).hexdigest();enc=lambda v:json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode();body=s3.get_object(Bucket=bucket,Key='tracks/ncaaf/derived/fbs_v169/public/v1/sha256/'+ref+'/board.zip')['Body'].read();assert sha(body)==ref
z=zipfile.ZipFile(io.BytesIO(body));csvread=lambda b:list(csv.DictReader(io.StringIO(b.decode())));source=json.loads((Path.home()/'FBS_V170_SUBSCRIBED_WINNER_GAP_RECEIPTS.json').read_bytes());rs=source['receipts'];sel=source['selected'];wd=json.loads((ed/'weekly-alternate-history.json').read_bytes());(p/'weekly-alternate-history.json').write_bytes(enc(wd));pop='latest available including cached native';targets={r['game_id']:r for r in csvread(gzip.decompress(z.read('archive-reprice-targets.csv.gz'))) if r['population']==pop and r['kind']=='winner'};leaders=[r for r in csvread(gzip.decompress(z.read('archive-reprice-leader-decisions.csv.gz'))) if r['population']==pop and r['market']=='winner'];cards=csvread(gzip.decompress(z.read('archive-reprice-family-leaders.csv.gz')));report={};decisions=[]
def csvb(rows):
 o=io.StringIO(newline=''); w=csv.DictWriter(o,fieldnames=list(dict.fromkeys(k for r in rows for k in r)),lineterminator='\n');w.writeheader();w.writerows(rows);return o.getvalue().encode()
assert sorted(g for g,r in targets.items() if not r['control_side'])==sorted({r['game_id'] for r in rs});assert len(targets)==901; assert len({(r['game_id'],r['request_time']) for r in rs})==len(rs)
def dt(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
fixtures=[]
for gid in sorted({r['game_id'] for r in rs}):
 obs=[r for r in rs if r['game_id']==gid];t=targets[gid];candidates=[r for r in sel if r['game_id']==gid];q=max(candidates,key=lambda r:(dt(r['snapshot_utc']),dt(r['quote_utc'])),default=None);row={k:obs[0].get(k) for k in ('game_id','away','home','cutoff_utc','event_id')};row.update(requests=len(obs),matched_responses=sum(r['http_status']==200 for r in obs),event_unavailable=sum(r['http_status']==404 for r in obs),two_sided_snapshots=len(candidates),latest_valid_snapshot='',last_update='',control_team='',fixed_team='',result_team='',control_correct='',fixed_correct='',formerly_unmatched=True)
 yes_team=t['yes_team'];no_team=t['away'] if t['home']==yes_team else t['home'];assert yes_team in (t['home'],t['away']);row['fixed_team']=yes_team if t['fixed_side']=='YES' else no_team;row['result_team']=yes_team if t['result']=='YES' else no_team;row['fixed_correct']=int(row['fixed_team']==row['result_team']);
 if q:
  row['latest_valid_snapshot']=q['snapshot_utc'];row['last_update']=q['quote_utc'];row['control_team']=q['yes_team'] if q['control_side']=='YES' else q['no_team'];row['control_correct']=int(row['control_team']==row['result_team']);row['control_side']=q['control_side'];row['yes_ticker']=q['ticker'];row['opposing_ticker']=q['opposite_ticker'];row['yes_gross']=q['yes_gross'];row['no_gross']=q['no_gross'];row['source_sha256']=q['source_sha256'];assert dt(q['quote_utc'])<=dt(q['snapshot_utc'])<=dt(row['cutoff_utc']);group=[r for r in leaders if r['game_id']==gid];
  for leader in group:
   call=yes_team if leader['side']=='YES' else no_team; decisions.append(dict(game_id=gid,policy=leader['policy'],family=leader['family'],track=leader['track'],recovered_snapshot=q['snapshot_utc'],original_policy_team=call,original_direct=leader['direct'],verified_winner=row['result_team'],control_team=row['control_team'],model_correct=int(call==row['result_team']),kalshi_correct=row['control_correct']))
 fixtures.append(row)
prev=lambda k:sum(bool(t['control_side']) and t[k]==t['result'] for t in targets.values());extended=[r for r in fixtures if r['control_team']];fixed=prev('fixed_side')+sum(r['fixed_correct'] for r in extended);kalshi=prev('control_side')+sum(r['control_correct'] for r in extended); n=874+len(extended);report.update(production_manifest=source['production_sha256'],requests=len(rs),games=len(fixtures),recovered=len(extended),scheduled_hours_continuous=6,extra_checkpoints_hours=[8,10,12,16,20,24,48,72,168],statuses=Counter(r['disposition'] for r in rs),credits=sum(r.get('credits',0) for r in rs),cached=sum(r.get('reused',False) for r in rs),all_season_fixed_correct=sum(t['fixed_side']==t['result'] for t in targets.values()),all_season=901,previous_matched=874,previous_fixed=prev('fixed_side'),previous_kalshi=prev('control_side'),expanded_matched=n,expanded_fixed=fixed,expanded_kalshi=kalshi,exact_new=0,scope='Supplemental latest available earlier event-level observation; original final snapshot and exact-cutoff proof retained separately.')
errors=json.loads((ed/'not-listed-responses.json').read_bytes());x={(r['game_id'],r['request_time']):r for r in errors};assert len(x)==sum(r['http_status']==404 for r in rs)
for r in rs:
 if r['http_status']==404:
  record=x[(r['game_id'],r['request_time'])];assert record['event_id']==r['event_id'];r.update(source_sha256=record['response_sha256'],retrieved_utc=record['retrieved_utc'],source_bytes=record['body_bytes'],server_date=record['server_date'])
(p/'404-response-readbacks.json').write_bytes(enc(errors));report['verified_404_response_hashes']=len(errors);report['raw_sweep_s3_sha256']='388770f7e24a48de169d28ef57d3b70cde7f2450e1883e0eb7cbf862812cc300'
(p/'winner-gaps.csv').write_bytes(csvb(fixtures));(p/'winner-source-receipts.csv.gz').write_bytes(gzip.compress(csvb(rs),mtime=0));(p/'winner-source-summary.json').write_bytes(enc(report));(p/'winner-paired-targets.json').write_bytes(enc(sel));(p/'winner-source.py').write_bytes((base/'winner_history.py').read_bytes());(p/'weekly-source.py').write_bytes((base/'army_history.py').read_bytes());(p/'grade.py').write_bytes(Path(__file__).read_bytes());
if decisions:(p/'matched-saved-leader-decisions.csv.gz').write_bytes(gzip.compress(csvb(decisions),mtime=0))
credit=wd['credits'];tot=len(wd['requests']);published='../../forward/subscribed-owner/editions/0afa7f3bcc1d31d71aece2b26576489a56b434ec24fedca1e4f517ed1d4072d1/README.md';report_md=f'''# FBS historical winner controls and the Army–Navy price archive

All 901 final scores and saved winner calls are present. The verified owner had paired prices for 874 of them. We requested each of the other 27 games by its actual The Odds API event ID with `bookmakers=kalshi` and `markets=h2h`. Each five-minute request in the six hours before its game’s verified T−15 used the most recent available subscription snapshot. Checks at 8, 10, 12, 16, 20, 24, 48, 72 and 168 hours looked for an earlier pair. A discovered earlier pair triggered a continuous search back from the six-hour point. Responses carry the bookmaker, club orientation, event identity, source digest and original quote time wherever present.

| Winner check | Correct/graded |
|---|---:|
| Fixed FBS winner, all outcomes | {report['all_season_fixed_correct']}/901 |
| Fixed FBS, original matched set | {report['previous_fixed']}/874 |
| Kalshi, original matched set | {report['previous_kalshi']}/874 |
| Fixed FBS, including recovered historical pairs | {fixed}/{n} |
| Kalshi, identical expanded games | {kalshi}/{n} |

The sweep verified {len(rs):,} event requests over 27 games, with {report['cached']:,} cache hits and {report['credits']:,} subscription credits used. It recovered {len(extended)} previously missing comparisons. The exact T−15 proof retained its original population. Earlier priced snapshots and their recorded update times are visible in the fixture ledger. A 404 records a provider event that was unavailable at the requested time. A response containing a game can still have zero Kalshi offers.

[All 27 fixtures and their outcomes](winner-gaps.csv) · [All dated requests and response digests](winner-source-receipts.csv.gz) · [All missing-event HTTP readbacks](404-response-readbacks.json) · [Verified selection receipts](winner-paired-targets.json) · [Validation counts](winner-source-summary.json)

## Forward check for December 7–14 Pacific

At 6:51 p.m. Pacific, the subscription returned no live two-sided books for the 41 named games. The archived subscription issued 41 winners, five spreads and one total. Army–Navy is the only scheduled game in the week. We then checked all {tot} game-specific five-minute snapshots from the latest subscribed quote through 6:50 p.m. Pacific. All three latest subscription prices carried the December 7 12:15:58 p.m. Pacific quote time. The native event offered one winner pair, 17 spread pairs and 17 total pairs in its last observed priced snapshot. The subscription picks remain Navy, Army +1.5 and Over 36.5. The archived direct Kalshi quote at 4:49:29 p.m. supported Over 37.5. The full archive sweep used {credit} subscription credits. The game and market clocks are retained in both editions.

[Every weekly price, pick and issue time]({published}) · [Every forward archive observation](weekly-alternate-history.json) · [Reproduce winner prices](winner-source.py) · [Reproduce weekly alternate prices](weekly-source.py) · [Verify and grade](grade.py)
''';(p/'README.md').write_text(report_md);(p/'SHA256SUMS').write_text(''.join(sha(x.read_bytes())+'  '+x.name+'\n' for x in sorted(p.iterdir()) if x.name!='SHA256SUMS'));print(json.dumps(report));
