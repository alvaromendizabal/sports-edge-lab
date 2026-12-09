"""Matched-contract rank, fixed-market evaluation, week evaluation, and source accounting."""
import base64,csv,gzip,hashlib,io,json,math
from collections import Counter,defaultdict
from datetime import datetime,timezone,timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np
M=('winner','spread','total');PT=ZoneInfo('America/Los_Angeles')
def clock(s):
    if s in ('',None):return None
    if isinstance(s,(float,int)):return float(s)
    v=datetime.fromisoformat(s.replace('Z','+00:00'));assert v.tzinfo;return v.timestamp()
def iso(t):return datetime.fromtimestamp(t,timezone.utc).isoformat().replace('+00:00','Z') if t is not None else ''
def digest(b):return hashlib.sha256(b).hexdigest()
def unpack(s,n):return np.unpackbits(np.frombuffer(base64.b64decode(s),dtype='u1'),bitorder='little')[:n].astype(bool)
def yes(x):return str(x).lower() in ('true','yes','1','y')
def read_csv(path):
    with gzip.open(path,'rt') if str(path).endswith('.gz') else open(path) as f:return list(csv.DictReader(f))
def save(path,rows):
    if not rows:return
    f=io.StringIO(newline='');w=csv.DictWriter(f,rows[0],lineterminator='\n');w.writeheader();w.writerows(rows);buf=f.getvalue().encode()
    path.write_bytes(gzip.compress(buf,mtime=0) if path.suffix=='.gz' else buf)
def issue_key(row):
    fields=('horizon','lane','market','game_id','candidate','ticker','yes_label','no_label','team_a_ticker','team_b_ticker','quote_utc','target_utc','side','selected_team','p_yes','p_away','source_utc','direct','source_sha256','source_receipt_sha256','yes_gross','no_gross','team_a_yes_gross','team_b_yes_gross')
    encoded=json.dumps([str(row.get(k,'')) for k in fields],separators=(',',':')).encode()
    return digest(encoded)
def bounds(k,n):
    if not n:return ('','')
    x=k/n;s=1.95996398454005**2;d=1+s/n;mid=(x+s/(2*n))/d;delta=math.sqrt(s*x*(1-x)/n+s*s/(4*n*n))/d;return round(mid-delta,6),round(mid+delta,6)
def freeze(rows):
    times=defaultdict(list)
    for r in rows:
        date=datetime.fromtimestamp(clock(r['kickoff_utc']),PT);monday=date.date()-timedelta(days=date.weekday())
        mon=datetime.combine(monday,datetime.min.time(),PT).timestamp();q=clock(r['quote_utc'])
        times[int(r['week'])].append(min(mon,clock(r['target_utc']),q) if q is not None else min(mon,clock(r['target_utc'])))
    return {w:min(ts) for w,ts in times.items()}
class Panel:
    def __init__(self,h,m,rows):
        self.h=h;self.m=m;self.rs=rows;self.n=len(rows);self.ctrl=np.array([r['control_side']=='YES' for r in rows]);self.truth=np.array([r['settled_native_side']=='YES' for r in rows])
        self.graded=np.array([r['settled_native_side'] in ('YES','NO') for r in rows]);self.exact=np.array([r['exact'] for r in rows]);self.cert=np.array([r['certified'] for r in rows]);self.w=np.array([int(r['week']) for r in rows]);self.settle=np.array([clock(r['settlement_utc']) or np.inf for r in rows]);self.locks=freeze(rows);self.config=[];self.v=[];self.d=[];self.slots={};self.details={}
    def add(self,name,v,d,origin,features,detail=None,weekly=True,priority=1):
        assert name not in self.slots;self.slots[name]=len(self.config);self.config.append(dict(candidate=name,source=origin,feature_set=features,weekly=weekly,priority=priority));self.v.append(np.asarray(v,bool));self.d.append(np.asarray(d,bool))
        if detail is not None:self.details[name]=detail
    def summarize(self,lane,out,number=5):
        v=np.asarray(self.v);d=np.asarray(self.d);g=self.graded.copy();g &= self.exact if lane=='exact' else True;n=int(g.sum())
        if not n:return
        truth=self.truth;control=self.ctrl;correct=v==truth;cd=control==truth;counts=correct[:,g].sum(1);dc=d[:,g].sum(1);cc=int(cd[g].sum())
        ids=sorted(range(len(self.config)),key=lambda i:(-counts[i],self.config[i]['priority'],self.config[i]['candidate']));groups={};dig={};allc=[];top=[];den=int(g.sum())
        for i in ids:
            b=np.packbits(v[i,g],bitorder='little').tobytes();sig=digest(b);dig[i]=sig
            if sig not in groups:groups[sig]=len(groups)+1;top.append(i)
        dup=Counter(dig.values());counters=Counter(counts)
        for i in ids:
            rec=self.config[i];ncorrect=int(counts[i]);h=dig[i];role=groups[h];chead=dict(horizon=self.h,lane=lane,market=self.m,rank=role,candidate=rec['candidate'],correct=ncorrect,graded=den,control_correct=cc,direct=int(dc[i]),fallback=den-int(dc[i]),accuracy=round(ncorrect/den,8),independent_graded=0,feature_set=rec['feature_set'],family=rec['source'],exact_vote_sha256=h,identical_decision_configurations=dup[h],tied_correct_count=int(counters[ncorrect]))
            out['cutoffs-scores.csv.gz'].append(chead)
            if role>number or i!=top[role-1]:continue
            native=np.array([r['grade_evidence']=='Verified signed native settlement' for r in self.rs])
            official_only=np.array([r['grade_evidence'].startswith('Resolved from authenticated terms') for r in self.rs])
            lo,hi=bounds(ncorrect,den)
            row=chead|dict(native_settlement_correct=int((g&correct[i]&native).sum()),native_settlement_graded=int((g&native).sum()),official_only_correct=int((g&correct[i]&official_only).sum()),official_only_graded=int((g&official_only).sum()),wilson_low=lo,wilson_high=hi,model_only=int((correct[i]&~cd&g).sum()),control_only=int((~correct[i]&cd&g).sum()),additional_correct_to_70=max(0,(7*den+9)//10-ncorrect),certified_correct=int((correct[i]&g&self.cert).sum()),certified_graded=int((g&self.cert).sum()),certified_control_correct=int((cd&g&self.cert).sum()),named_settings=len(self.config),distinct_decisions=len(top))
            out['cutoffs-top-five.csv'].append(row);detail=self.details.get(rec['candidate'])
            if callable(detail):detail=detail()
            if detail is None:detail=[{}]*self.n
            for j in np.flatnonzero(g):
                r=self.rs[j];inf=detail[j];out['cutoffs-game-picks.csv'].append(dict(horizon=self.h,lane=lane,market=self.m,game_id=r['game_id'],week=r['week'],rank=role,candidate=rec['candidate'],ticker=r['ticker'],yes_label=r['yes_label'],no_label=r['no_label'],p_yes=inf.get('p_yes',''),selection_basis='Retrospectively ranked on this cohort',side='YES' if v[i,j] else 'NO',direct=bool(d[i,j]),source_mode=inf.get('source_mode',rec['source'] if d[i,j] else 'Registered fallback'),source_utc=inf.get('source_utc',''),original_source_model_issue_utc=r.get('original_model_issue_utc',''),original_source_side_issue_utc=r.get('original_side_issue_utc',''),target_utc=r['target_utc'],quote_utc=r['quote_utc'],settled_native_side=r['settled_native_side'],correct=bool(correct[i,j]),control_side=r['control_side'],control_correct=bool(cd[j]),exact=bool(self.exact[j]),certified=bool(self.cert[j]),grade_evidence=r['grade_evidence']))
            for w in sorted(set(self.w[g])):
                z=(self.w==w)&g;out['cutoffs-weekly.csv'].append(dict(horizon=self.h,lane=lane,market=self.m,rank=role,candidate=rec['candidate'],week=int(w),correct=int(correct[i,z].sum()),graded=int(z.sum()),control_correct=int(cd[z].sum()),direct=int(d[i,z].sum()),freeze_utc=iso(self.locks[int(w)])))
            for j,r in enumerate(self.rs):
                if r['settled_native_side'] or not r.get('can_issue'):continue
                inf=detail[j];out['cutoffs-future.csv'].append(dict(horizon=self.h,lane=lane,market=self.m,game_id=r['game_id'],week=r['week'],rank=role,candidate=rec['candidate'],ticker=r['ticker'],yes_label=r['yes_label'],no_label=r['no_label'],side='YES' if v[i,j] else 'NO',direct=bool(d[i,j]),source_mode=inf.get('source_mode',rec['source'] if d[i,j] else 'Registered fallback'),source_utc=inf.get('source_utc',''),p_yes=inf.get('p_yes',''),target_utc=r['target_utc'],quote_utc=r['quote_utc'],issue_utc=r.get('issue_utc',''),issued_by_target=clock(r.get('issue_utc'))<=clock(r['target_utc']),independent_cutoff_eligible=False,qualification='Issued after milestone on historical quote; game still upcoming' if clock(r.get('issue_utc'))>clock(r['target_utc']) else 'Issued before milestone; early preview on current quote'))
        out['cutoffs-ranking-census.csv'].append(dict(horizon=self.h,lane=lane,market=self.m,graded=n,control_correct=cc,named_settings=len(ids),distinct_decisions=len(top),published=min(number,len(top)),tie_count=int(counters[max(counts)])))
def t15(ranking,ledger,out):
    cap=json.loads(gzip.decompress(ranking.read_bytes()));live={(r['game_id'],r['market']):r for r in read_csv(ledger) if r.get('season')=='2026'}
    sealed={(r['game_id'],m) for m in M for r in cap['rows'][m]}
    sealed.update((r['game_id'],r['market']) for r in cap.get('ungraded',[]))
    extra=sorted(set(live)-sealed)
    out['t15-source-scope.csv'].append(dict(live_2026_rows=len(live),registered_2026_rows=len(sealed),new_rows_outside_registered_scope=len(extra),missing_registered_rows=len(sealed-set(live)),scope='36,228 named settings validated only on verified matching contracts. Newly settled rows require new signed votes.'))
    for k in extra:
        r=live[k];out['t15-additional-rows.csv'].append(dict(game_id=k[0],market=k[1],ticker=r['ticker'],snapshot_utc=r['provider_snapshot_utc'],settled_native_side=r['settled_native_side'],status='Outside saved ranking cohort; no sealed votes'))
    fields=('ticker','provider_raw_sha256','native_terms_sha256','yes_gross','no_gross','control_side','settled_native_side','native_exact_eligible','native_marketwide_certified','original_model_issue_utc','original_side_issue_utc','cutoff_utc','provider_snapshot_utc','settlement_utc','settlement_sha256')
    for m in M:
        for r in cap['rows'][m]:
            observed=live.get((r['game_id'],m))
            if observed is None or any(observed[k]!=r[k] for k in fields):raise ValueError('T15 sealed source mismatch '+str((r['game_id'],m)))
    for r in cap.get('ungraded',[]):
        observed=live.get((r['game_id'],r['market']))
        if observed is None or any(r[k]!=observed[k] for k in ('ticker','control_side','settled_native_side','official_kickoff_utc')):raise ValueError('Original ungraded contract changed')

    for key in sorted(sealed):
        r=live[key]
        out['t15-price-coverage.csv'].append(dict(game_id=key[0],market=key[1],week=r['week'],kickoff_utc=r['official_kickoff_utc'],target_utc=r['cutoff_utc'],quote_utc=r['provider_snapshot_utc'],bookmaker_update_utc=r['market_update_utc'],ticker=r['ticker'],yes_label=r['yes_label'],no_label=r['no_label'],settled_native_side=r['settled_native_side'],original_source_model_issue_utc=r['original_model_issue_utc'],original_source_side_issue_utc=r['original_side_issue_utc'],exact=r['native_exact_eligible'],certified=r['native_marketwide_certified'],source_sha256=r['provider_raw_sha256'],terms_sha256=r['native_terms_sha256'],settlement_sha256=r['settlement_sha256'],graded=r['settled_native_side'] in ('YES','NO')))
    for m in M:
        rs=[]
        for r in cap['rows'][m]:
            live_r=live.get((r['game_id'],m))
            fields=('ticker','provider_raw_sha256','native_terms_sha256','yes_gross','no_gross','control_side','settled_native_side','native_exact_eligible','native_marketwide_certified','original_model_issue_utc','original_side_issue_utc','cutoff_utc','provider_snapshot_utc','settlement_utc','settlement_sha256')
            if live_r is None or any(live_r[k]!=r[k] for k in fields):raise ValueError('T15 sealed source mismatch '+str((r['game_id'],m)))
            rs.append(dict(r,target_utc=r['cutoff_utc'],quote_utc=r['provider_snapshot_utc'],kickoff_utc=r['official_kickoff_utc'],exact=yes(r['native_exact_eligible']),certified=yes(r['native_marketwide_certified']),grade_evidence='Verified signed native settlement'))
        panel=Panel('T-15m',m,rs)
        for p in cap['policies'][m]:
            priority=0 if p['origin']=='Fixed archived grid' or (p['origin']=='team-residual' and 'selector' not in p['name']) else 1
            panel.add(p['name'],unpack(p['v'],len(rs)),unpack(p['d'],len(rs)),p['origin'],p['features'],weekly=p['weekly_eligible'],priority=priority)
        # The sealed 36,228th-setting total includes the original fixed-cohort weekly selector.
        nms=sorted(range(len(panel.config)),key=lambda k:(panel.config[k]['priority'],panel.config[k]['candidate']));valid=np.array([k for k in nms if panel.config[k]['weekly']]);votes=np.asarray(panel.v);primary=np.asarray(panel.d);vv=panel.ctrl.copy();dd=np.zeros(len(rs),bool)
        for w in sorted(set(panel.w)):
            use=panel.w==w;lock=min(rs[j]['lock'] for j in np.flatnonzero(use));prev=(panel.w<w)&panel.exact&(panel.settle<lock)
            i=None
            if prev.sum()>=32:
                i=valid[np.argmax((votes[valid][:,prev]==panel.truth[prev]).sum(axis=1))];vv[use]=votes[i,use];dd[use]=primary[i,use]
            out['cutoffs-weekly-freezes.csv'].append(dict(horizon='T-15m',market=m,week=int(w),freeze_utc=iso(lock),earlier_settled=int(prev.sum()),last_training_settlement_utc=iso(max(panel.settle[prev],default=None)),candidate=panel.config[i]['candidate'] if i is not None else 'Fixed shorter-payout Kalshi',graded_held=int((use&panel.graded).sum()),status='Original exact-cohort prior-week nomination applied to both cutoffs'))
        for lane,mask in [('observed',panel.graded),('exact',panel.graded&panel.exact)]:
            out['cutoffs-weekly-selector.csv'].append(dict(horizon='T-15m',lane=lane,market=m,correct=int(((vv==panel.truth)&mask).sum()),graded=int(mask.sum()),control_correct=int(((panel.ctrl==panel.truth)&mask).sum()),direct=int((dd&mask).sum())))
        for lane,mask in [('all observed',panel.graded),('exact snapshot',panel.graded&panel.exact),('certified menu',panel.graded&panel.cert),('native settlement confirmed',panel.graded),('official-score derived',panel.graded&False)]:
            out['cutoffs-grade-census.csv'].append(dict(horizon='T-15m',season_type='REG',market=m,population=lane,graded=int(mask.sum()),control_correct=int(((panel.ctrl==panel.truth)&mask).sum())))
        panel.add('All eligible recipes / earlier-settled weekly nomination',vv,dd,'Weekly model selection','Original 32-settlement minimum; previous exact grades',weekly=False)
        for lane in ('observed','exact'):panel.summarize(lane,out)
        print('NFL_PROGRESS '+json.dumps(dict(name='Rank saved T−15 markets on each cohort',done=M.index(m)+1,total=3)),flush=True)
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--ranking',type=Path,required=True);p.add_argument('--ledger',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();out=defaultdict(list);t15(a.ranking,a.ledger,out);a.output.mkdir(parents=True,exist_ok=True)
    for k,rows in out.items():save(a.output/k,rows)
