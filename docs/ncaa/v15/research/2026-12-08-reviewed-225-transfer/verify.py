"""Recount all decisions, validate cutoff membership, and reverse the held week's results as a leakage probe."""
from compare import *
def unpack(s,n):return np.unpackbits(np.frombuffer(bytes.fromhex(s),dtype='uint8'),bitorder='little')[:n].astype(bool)
for lg,inputs in files().items():
 base=here/lg;rows=csv_read(base/'contract-order.csv.gz');v=csv_read(base/'votes.csv.gz');c=csv_read(base/'scorecards.csv.gz');n=len(rows)
 assert len({x['game_id'] for x in rows})==n
 cards={(x['archive_object'],x['track'],x['policy'],x['cohort']):x for x in c};actual=np.array([r['actual']=='YES' for r in rows]);kalshi=np.array([r['kalshi']=='YES' for r in rows])
 for r in v:
  picks,support=(unpack(r[k],n) for k in ('positive_ballot','direct_mask'))
  assert np.array_equal(picks[~support],kalshi[~support])
  for label,mask in [('observed',np.ones(n,bool)),('exact',np.array([x['exact']=='True' for x in rows])),('certified',np.array([x['certified']=='True' for x in rows]))]:
   z=cards[r['archive_object'],r['track'],r['policy'],label];assert sum(mask)==int(z['graded']) and sum((picks==actual)&mask)==int(z['correct']) and sum((kalshi==actual)&mask)==int(z['kalshi_correct']) and np.count_nonzero(support&mask)==int(z['direct'])
 for r in csv_read(base/'residual-locks.csv.gz'):
  if r['available']=='True':assert int(r['earlier_eligible'])>=16 and ts(r['latest_training_settlement_utc'])<midnight(r['week']).timestamp()
 fi,meta,gr,fr,path=inputs;changed=[dict(r) for r in gr]
 latest=max((midnight(r['date_pacific'])-dt.timedelta(days=midnight(r['date_pacific']).weekday())).timestamp() for r in gr if r['status']=='graded' and r['market']=='total')
 for r in changed:
  if r['market']=='total' and r['status']=='graded' and ts(r['cutoff_utc'])>=latest:
   now=int((r['actual']=='YES'));r['actual']='NO' if now else 'YES';r['home_final']='0';r['away_final']='0' if now else str(int(float(Fraction(r['threshold'])))+1)
 alt=here/('adversarial-'+lg)
 study(lg,(fi,meta,changed,fr,path),alt);t=csv_read(alt/'votes.csv.gz');assert t==v
 j=dict(card_recounts=len(c),vote_arrays=len(v),ballot_decisions=n*len(v),unique_contracts=n,last_week_settlements_flipped=sum(x['actual']!=y['actual'] for x,y in zip(gr,changed)),held_outcome_vote_changes=0,consistent_market_fallbacks=True,earlier_only_residual_training=True,model_refits=0)
 (base/'verification.json').write_text(json.dumps(j,indent=2)+'\n');print(lg,j)
