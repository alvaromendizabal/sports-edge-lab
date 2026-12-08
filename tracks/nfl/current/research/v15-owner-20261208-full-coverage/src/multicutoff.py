"""Validate and price deadline-specific NFL contracts from verified source tables. No network calls."""
import argparse,csv,gzip,hashlib,json,re
from collections import Counter,defaultdict
from datetime import datetime,timezone
from fractions import Fraction
from pathlib import Path
import numpy as np
from cutoff_rank import M,Panel,issue_key,clock,digest,freeze,iso,read_csv,save,t15,yes
from cutoff_models import sports_panel
from model_laws import Laws,team
HORIZONS={'T-5d':120*3600,'T-1d':24*3600,'T-1h':3600}
def pick(r,*keys):return next((r[k] for k in keys if r.get(k) not in ('',None)),'')
def valid_sha(v):return bool(re.fullmatch(r'[a-fA-F0-9]{64}',str(v or '')))
def gross(r,k):
    text=pick(r,k+'_gross',k+'_decimal',k+'_payout')
    if text:return Fraction(text)
    a=pick(r,k+'_ask',k+'_price');return 1/Fraction(a) if a else None
def current_law_inputs(ledger):
    # A later run supplies additional final scores through the owner paired review (same archive directory).
    p=ledger.parent/'paired-review/paired-game-decisions.csv';out={}
    if not p.is_file():return []
    for r in read_csv(p):
        if r.get('settled_side') not in ('YES','NO','TIE') or not r.get('settlement_utc') or not r.get('away_points') or not r.get('home_points'):continue
        if not valid_sha(r.get('settlement_sha256')):continue
        g=r['game_id'];rec=dict(game=g,away=team(r['away']),home=team(r['home']),kick=int(clock(r['kickoff_utc'])),score_clock=int(clock(r['settlement_utc'])),season=2026,ys=[int(r['away_points']),int(r['home_points'])])
        if g in out:
            assert out[g]['ys']==rec['ys'];out[g]['score_clock']=min(out[g]['score_clock'],rec['score_clock'])
        else:out[g]=rec
    return list(out.values())
def menu_load(p,h):
    menus=defaultdict(list)
    cand=[p/(h+k) for k in ('-menus.csv.gz','-menus.csv','-menu.csv.gz','-menu.csv')]+[p/'menus.csv',p/'menus.csv.gz',p/'all-pairs.csv.gz']
    for file in cand:
        if not file.exists():continue
        seen=set()
        for r in read_csv(file):
            if r.get('horizon',h)!=h:continue
            y,n=gross(r,'yes'),gross(r,'no');ss=pick(r,'provider_snapshot_utc','quote_utc','snapshot_utc');ticker=pick(r,'ticker','native_ticker')
            if not y or not n or not ticker or not ss:continue
            if 1/y+1/n<1:continue
            new=(r['game_id'],r['market'],ticker,ss)
            if new in seen:continue
            seen.add(new);menus[new[:2]].append(dict(ticker=ticker,yes_label=r['yes_label'],market_p=float((1/y)/(1/y+1/n)),quote_utc=ss))
        break
    return menus
def row_inputs(r,h,fixtures,asof,finals):
    g=r['game_id'];m=r['market'];f=fixtures.get(g,{});kick=pick(r,'kickoff_utc','official_kickoff_utc','scheduled_start_utc') or f.get('scheduled_start_utc');k=clock(kick)
    target=pick(r,'target_utc','cutoff_utc') or (iso(k-HORIZONS[h]) if k is not None else '')
    quote=pick(r,'provider_snapshot_utc','quote_utc','snapshot_utc');book=pick(r,'bookmaker_update_utc','market_update_utc','book_update_utc')
    ticker=pick(r,'ticker','native_ticker');cls=pick(r,'selection_certification','selection_status','target_certification');proof=pick(r,'source_sha256','provider_raw_sha256','receipt_sha256','raw_sha256');evidence=pick(r,'settlement_sha256','native_settlement_sha256','settlement_source_sha256');scoreproof=pick(r,'score_sha256','official_score_sha256','score_source_sha256')
    outcome=pick(r,'settled_native_side','native_result');derived=pick(r,'score_derived_side','score_derived_result','official_score_side','derived_side','score_settled_side');native=outcome in ('YES','NO','TIE','PUSH','VOID') and valid_sha(evidence)
    if native and derived in ('YES','NO') and outcome in ('YES','NO') and derived!=outcome:raise ValueError(f'Contradictory source settlements {g} {m}')
    gsrc='Verified signed native settlement' if native else 'Resolved from authenticated terms and official final score' if derived in ('YES','NO','TIE','PUSH','VOID') and valid_sha(scoreproof) else ''
    y=outcome if native else derived if gsrc else '';settle=pick(r,'settlement_utc','native_settlement_utc') if native else pick(r,'score_settlement_utc','official_score_utc','score_utc','settlement_utc')
    if not native and y and not settle:
        final=finals.get(g)
        if not final or not r.get('away_score') or not r.get('home_score') or [int(r['away_score']),int(r['home_score'])]!=list(final['ys']):raise ValueError(f'No clock-bound official score for {g}')
        # Source final in the saved same-game score ledger; this is a bound on observed final score availability, not an exchange settlement on another ticker.
        settle=iso(max(final['score_clock'],final['kick']+72*3600))
        gsrc+='; 72-hour score-input embargo'
    if y=='VOID':y='TIE'
    ser=pick(r,'season_type') or f.get('season_type') or ('PRE' if '_PRE_' in g else 'REG');status=pick(r,'fixture_status','game_status') or f.get('status','');week=pick(r,'week') or f.get('week',g.split('_')[2 if ser=='PRE' else 1])
    reached=bool(k and clock(target)<=asof);ex=bool(quote and target and clock(quote)==clock(target))
    if k is not None and target and abs(clock(target)-(k-HORIZONS[h]))>.01:raise ValueError(f'Cutoff mismatch {g} {m} {h}')
    code=pick(r,'certified','marketwide_certified','full_menu_certified','native_marketwide_certified');cert=yes(code) or cls.lower() in ('proven market-wide best','verified complete native market menu')
    rec=dict(game_id=g,week=week,market=m,season_type=ser,fixture_status=status,kickoff_utc=kick,target_utc=target,quote_utc=quote,bookmaker_update_utc=book,ticker=ticker,yes_label=pick(r,'yes_label'),no_label=pick(r,'no_label'),away=team(f.get('away') or g.split('_')[-2]),home=team(f.get('home') or g.split('_')[-1]),control_side='',settled_native_side=y,settlement_utc=settle,grade_evidence=gsrc,source_sha256=proof,term_sha256=pick(r,'terms_sha256','native_terms_sha256','target_terms_sha256'),settlement_sha256=evidence or scoreproof,exact=ex,certified=cert,can_issue=False,reached=reached,issue_utc=iso(asof),selection_certification=cls,reason=pick(r,'coverage_status','reason','missing_reason','status','disposition'))
    if not ticker or not quote or not target or not book or not valid_sha(proof) or not rec['yes_label'] or not rec['no_label']:return rec,False
    if clock(book)>clock(quote) or clock(quote)>clock(target) or clock(quote)>asof or clock(quote)>=k:raise ValueError(f'Late source for {g} {m} {h}')
    if not valid_sha(rec['term_sha256']):return rec,False
    a,b=gross(r,'yes'),gross(r,'no')
    if not a or not b or min(a,b)<=1 or 1/a+1/b<1:return rec,False
    if y and (not settle or clock(settle)<=clock(quote)):raise ValueError(f'Invalid settlement clock {g} {m} {h}')
    c='YES' if a<b else 'NO'
    if r.get('control_side') and c!=r['control_side']:raise ValueError('Fixed control differs')
    rec.update(control_side=c,market_p=float((1/a)/(1/a+1/b)),can_issue=bool(not y and asof<k),yes_gross=str(a),no_gross=str(b))
    return rec,True
def effective_weekly(panel,out):
    ps=panel.config;ids=np.array(sorted((i for i,p in enumerate(ps) if p['weekly'] and p['source']!='Control'),key=lambda i:(ps[i]['priority'],ps[i]['candidate'])))
    v=np.asarray(panel.v);di=np.asarray(panel.d);truth=panel.truth;c=panel.ctrl;t=panel.settle;wk=panel.w;future=np.flatnonzero(~panel.graded)
    def predict(y):
        side=c.copy();direct=np.zeros(len(c),bool);picked={}
        for w,lock in sorted(panel.locks.items()):
            prior=panel.graded&(wk<w)&(t<lock);held=wk==w
            if not held.any():continue
            j=None
            if prior.sum()>=32:
                j=ids[np.argmax((v[ids][:,prior]==y[prior]).sum(axis=1))];side[held]=v[j,held];direct[held]=di[j,held]
            picked[w]=(j,int(prior.sum()),max(t[prior],default=None),lock)
        return side,direct,picked
    s,d,choices=predict(truth);latest=max(panel.w[panel.graded],default=-1);rev=truth.copy();rev[wk==latest]=~rev[wk==latest];vv,dd,choices2=predict(rev)
    # A pending week can legitimately change under a prior-game reversal: test every settled fold.
    for w in choices:
        if w<=latest:assert choices[w]==choices2[w] and np.array_equal(s[wk==w],vv[wk==w]) and np.array_equal(d[wk==w],dd[wk==w])
    name='Earlier-settled complete-roster weekly nomination'
    for w,(j,n,last,lock) in choices.items():
        nm=ps[j]['candidate'] if j is not None else 'Fixed shorter-payout Kalshi'
        out['cutoffs-weekly-freezes.csv'].append(dict(horizon=panel.h,market=panel.m,week=int(w),freeze_utc=iso(lock),earlier_settled=n,last_training_settlement_utc=iso(last),candidate=nm,graded_held=int((panel.graded&(wk==w)).sum()),status='Final-week outcome reversal leaves every settled fold unchanged'))
    for lane,mask in [('observed',panel.graded),('exact',panel.graded&panel.exact)]:
        out['cutoffs-weekly-selector.csv'].append(dict(horizon=panel.h,lane=lane,market=panel.m,correct=int(((s==truth)&mask).sum()),graded=int(mask.sum()),control_correct=int(((c==truth)&mask).sum()),direct=int((d&mask).sum())))
    def detail():
        by={};ret=[]
        for i,w in enumerate(wk):
            j,n,last,lock=choices[int(w)]
            if j is None:ret.append(dict(p_yes=rows_market(panel.rs[i]),source_mode='Fixed price warmup',source_utc=panel.rs[i]['quote_utc']));continue
            nm=ps[j]['candidate']
            if nm not in by:
                stored=panel.details.get(nm);by[nm]=stored() if callable(stored) else stored
            ret.append(by[nm][i] if by[nm] else dict(source_mode=nm))
        return ret
    panel.add(name,s,d,'Weekly model selection','32 earlier official-week grades; freeze no later than earliest quoted or scheduled decision',detail,weekly=False)
def rows_market(r):return r.get('market_p','')
class ScoreSpool:
    def __init__(self, path):
        self.path=path
        self.file=path.open('w',newline='')
        self.writer=None
    def append(self,row):
        if self.writer is None:
            self.writer=csv.DictWriter(self.file,fieldnames=list(row),lineterminator='\n')
            self.writer.writeheader()
        self.writer.writerow(row)
    def __bool__(self):
        return self.writer is not None
    def finish(self,target):
        self.file.close()
        if self.writer is not None:
            target.write_bytes(gzip.compress(self.path.read_bytes(),mtime=0))
        self.path.unlink()

def process(args):
    class Tables(dict):
        def __missing__(self,name):
            self[name]=ScoreSpool(args.output/(name+'.spool')) if name in ('cutoffs-scores.csv.gz','team-yes-scores.csv.gz') else []
            return self[name]
    out=Tables();src=json.loads(gzip.decompress(args.assets.read_bytes()));asof=clock(args.as_of) if args.as_of else datetime.now(timezone.utc).timestamp();laws=Laws(src,current_law_inputs(args.ledger));fix={r['game_id']:r for r in src['fixture']}
    receipt=dict(registration_commit=src['registration_commit'],as_of_utc=iso(asof),intake_register=230,input_asset_sha256=digest(args.assets.read_bytes()),ranking_capsule_sha256=digest(args.ranking.read_bytes()),ledger_sha256=digest(args.ledger.read_bytes()),inputs={},horizons={})
    import gc
    args.output.mkdir(parents=True,exist_ok=True)
    if not args.skip_t15:
        print('NFL_PROGRESS '+json.dumps(dict(name='Verify saved forecasts and reprice signed T−15 panels',done=0,total=3)),flush=True)
        try:t15(args.ranking,args.ledger,out);receipt['t15_sealed_rows_verified']=True
        except ValueError as e:receipt.update(t15_sealed_rows_verified=False,t15_custody_exception=str(e))
    horizons=[args.horizon] if args.horizon else list(HORIZONS)
    for h in horizons:
        p=args.quotes_dir/(h+'.csv')
        if not p.is_file():receipt['horizons'][h]='Source table absent';continue
        raw=read_csv(p);receipt['inputs'][p.name]=digest(p.read_bytes());menus=menu_load(args.quotes_dir,h);records=defaultdict(list);locks=defaultdict(list);keys=set();missing=Counter()
        for r in raw:
            k=r['game_id'],r['market'];assert k not in keys,('duplicate current market',k);keys.add(k)
            if r.get('horizon',h)!=h:raise ValueError('Horizon source mismatch')
            rec,ok=row_inputs(r,h,fix,asof,laws.ys)
            if rec['target_utc'] and rec['kickoff_utc']:locks[rec['season_type']].append(rec)
            if ok:records[rec['season_type'],rec['market']].append(rec)
            reason=rec['reason'] if not ok else 'Paired quote and graded' if rec['settled_native_side'] in ('YES','NO') else 'Native void or tie' if rec['settled_native_side'] else 'Paired quote; no binary settlement available'
            if not ok and rec['ticker']:reason='Missing recorded paired quote, native terms, or eligible source proof. '+str(reason)
            missing[reason]+=1
            out['cutoffs-coverage.csv'].append(dict(horizon=h,game_id=rec['game_id'],season_type=rec['season_type'],week=rec['week'],market=rec['market'],kickoff_utc=rec['kickoff_utc'],target_utc=rec['target_utc'],quote_utc=rec['quote_utc'],bookmaker_update_utc=rec['bookmaker_update_utc'],ticker=rec['ticker'],valid_pair=ok,graded=ok and rec['settled_native_side'] in ('YES','NO'),result=rec['settled_native_side'],grade_evidence=rec['grade_evidence'],exact=rec['exact'],certified=rec['certified'],source_sha256=rec['source_sha256'],terms_sha256=rec['term_sha256'],settlement_sha256=rec['settlement_sha256'],reason=reason))
        cohort={}
        for si,m in enumerate(M):
            rs=sorted(records['REG',m],key=lambda r:(int(r['week']),clock(r['kickoff_utc']),r['game_id']))
            if rs:
                panel=Panel(h,m,rs);panel.locks=freeze(locks['REG']);sports_panel(panel,laws,menus,out);effective_weekly(panel,out)
                if not panel.graded.any():
                    for r in rs:
                        if not r['can_issue']:continue
                        out['cutoffs-future.csv'].append(dict(horizon=h,lane='observed',market=m,game_id=r['game_id'],week=r['week'],rank=0,candidate='Fixed shorter-payout Kalshi / no graded native horizon',ticker=r['ticker'],yes_label=r['yes_label'],no_label=r['no_label'],side=r['control_side'],direct=False,source_mode='Fixed shorter-payout preview; no native binary ranking available',source_utc=r['quote_utc'],p_yes=round(r['market_p'],12),target_utc=r['target_utc'],quote_utc=r['quote_utc'],issue_utc=iso(asof),issued_by_target=asof<=clock(r['target_utc']),independent_cutoff_eligible=False,qualification='Pending scientific preview'))
                for lane in ('observed','exact'):panel.summarize(lane,out)
                native=np.array([r['grade_evidence']=='Verified signed native settlement' for r in rs]);sub=panel.graded&native
                # Marketwide certification and settlement identity are independent provenance axes.
                for lane,mask in [('all observed',panel.graded),('exact snapshot',panel.graded&panel.exact),('certified menu',panel.graded&panel.cert),('native settlement confirmed',sub),('official-score derived',panel.graded&~native)]:
                    out['cutoffs-grade-census.csv'].append(dict(horizon=h,season_type='REG',market=m,population=lane,graded=int(mask.sum()),control_correct=int(((panel.ctrl==panel.truth)&mask).sum())))
                cohort[m]=dict(observed=int(panel.graded.sum()),exact=int((panel.graded&panel.exact).sum()),native=int(sub.sum()),named=len(panel.config))
                panel.details.clear();del panel;gc.collect()
            if not rs:
                for lane in ('all observed','exact snapshot','certified menu','native settlement confirmed','official-score derived'):
                    out['cutoffs-grade-census.csv'].append(dict(horizon=h,season_type='REG',market=m,population=lane,graded=0,control_correct=0))
            pre=records['PRE',m];pg=[r for r in pre if r['settled_native_side'] in ('YES','NO')]
            out['cutoffs-grade-census.csv'].append(dict(horizon=h,season_type='PRE',market=m,population='all observed; separate preseason price benchmark',graded=len(pg),control_correct=sum(r['control_side']==r['settled_native_side'] for r in pg)))
            print('NFL_PROGRESS '+json.dumps(dict(name='Reprice '+h+' market models and earlier-settled folds',done=si+1,total=3,market=m,graded=cohort.get(m,{}).get('observed',0))),flush=True)
        receipt['horizons'][h]=dict(rows=len(raw),cohort=cohort,status_counts=dict(missing))
    args.output.mkdir(parents=True,exist_ok=True)
    for f in ('team-yes.csv','all-pairs.csv.gz'):
        p=args.quotes_dir/f
        if p.exists():receipt['inputs'][f]=digest(p.read_bytes())
    from team_yes import rank_two_yes
    rank_two_yes(args.quotes_dir/'team-yes.csv',horizons,laws,asof,out,menu_load,effective_weekly,valid_sha,fix)
    for key in ('cutoffs-future.csv','team-yes-future.csv'):
        for row in out.get(key,[]):
            old=src.get('first_issues',{}).get(issue_key(row));issue=min(clock(old),asof) if old else asof
            row['issue_utc']=iso(issue);row['issued_by_target']=issue<=clock(row['target_utc'])
            row['qualification']='Issued after milestone on historical quote; game still upcoming' if not row['issued_by_target'] else 'Issued before milestone; early preview on current quote'
    for filename,rows in out.items():
        if isinstance(rows,ScoreSpool):rows.finish(args.output/filename)
        else:save(args.output/filename,rows)
    receipt['outputs']={k:digest((args.output/k).read_bytes()) for k in out if out[k]};(args.output/'cutoffs-verification.json').write_text(json.dumps(receipt,indent=2)+'\n')
    return receipt
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--assets',type=Path,required=True);p.add_argument('--ranking',type=Path,required=True);p.add_argument('--ledger',type=Path,required=True);p.add_argument('--quotes-dir',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--as-of');p.add_argument('--horizon',choices=tuple(HORIZONS));p.add_argument('--skip-t15',action='store_true');process(p.parse_args())
