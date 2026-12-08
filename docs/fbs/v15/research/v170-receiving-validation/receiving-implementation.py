"""Replay NFL and NCAA transfer rules on previously sealed FBS contracts."""
import csv
import gzip
import hashlib
import io
import json
import math
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from fractions import Fraction
from statistics import median
from zoneinfo import ZoneInfo

import numpy as np

UTC=timezone.utc
PT=ZoneInfo('America/Los_Angeles')
MODELS=('ridge2016','ridge2020','trees2020')
NCAA=('weekly_four_choice','earlier_disagreement_route','four_family_majority',
      'brier_pool_expanding','brier_pool_past42','median_error_all','median_error_nearest160')
NFL=('paired_error_all','paired_error_nearest160','paired_error_half_market')
def dt(t): return datetime.fromisoformat(t.replace('Z','+00:00')).astimezone(UTC)
def iso(t): return t.isoformat().replace('+00:00','Z') if t else ''
def week(t):
    d=t.astimezone(PT)
    return (d-timedelta(days=d.weekday())).replace(hour=0,minute=0,second=0,microsecond=0).astimezone(UTC)
def yes(x): return 'YES' if x else 'NO'
def sha(x): return hashlib.sha256(x).hexdigest()
def canon(x): return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False,ensure_ascii=False).encode()
def readcsv(b):return list(csv.DictReader(io.StringIO(gzip.decompress(b).decode())))
def csvbytes(rows):
    out=io.StringIO(newline='')
    if rows:
        w=csv.DictWriter(out,list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
    return out.getvalue().encode()
def amount(t,margin,total):
    if t['kind']=='total':return total-float(Fraction(t['threshold']))
    orient=1 if t['yes_team']==t['home'] else -1
    return orient*margin+(float(Fraction(t['yes_handicap'])) if t['kind']=='spread' else 0)
def wilson(n,c):
    p=c/n;z=1.959963984540054;d=1+z*z/n
    center=(p+z*z/(2*n))/d;h=z*math.sqrt((p*(1-p)+z*z/(4*n))/n)/d
    return round(center-h,6),round(center+h,6)
def load_inputs(m):
    raw=lambda k:m[k]
    files=['V15_SOURCE_SCHEDULE.json','V15_SCHEDULE.json','targets.jsonl','settlements.jsonl','VALIDATION_PICKS.csv.gz','V168_PROVIDER_TARGETS.csv.gz','archive-reprice-targets.csv.gz','V166_WINNER_CONTROL_ROWS.csv.gz']
    evidence={k:sha(raw(k)) for k in files}
    fs={str(r['game_id']):r for r in json.loads(raw(files[0])) if str(r['season']) in ('2025','2026') and r['status']=='completed'}
    fs.update({str(r['game_id']):r for r in json.loads(raw(files[1]))['rows'] if r['status']=='completed'})
    ss={r['target_sha256']:r for r in map(json.loads,raw(files[3]).splitlines()) if r['settlement_status']=='verified' and r['result'] in ('YES','NO')}
    fixed={r['target_sha256']:r for r in readcsv(raw(files[4])) if r['policy_id']=='ridge2020_local160'}
    out=[]; bykey={}; settlements={}; mature={}; original_winner={}
    for t in map(json.loads,raw(files[2]).splitlines()):
        key=t['target_sha256']; s=ss.get(key); f=fixed.get(key);gid=str(t['game_id'])
        if not s or not f or t['status']!='selected' or gid not in fs:continue
        assert sha(canon({k:v for k,v in t.items() if k!='target_sha256'}))==key
        cut=dt(t['cutoff_utc']); settled=dt(s['settlement_ts']); assert settled>cut
        assert all(s[k]==t[k] for k in ('ticker','game_id','target_id','kind'))
        assert (dt(t['scheduled_start_utc'])-cut).total_seconds()==900
        g=fs[gid]; finished=settled
        # Strictly require both the displayed final and authenticated settlement to agree.
        gdiff=int(g['home_score'])-int(g['away_score']); gtotal=int(g['home_score'])+int(g['away_score'])
        if yes(amount(t,gdiff,gtotal)>0)==s['result']:
            mature[gid]=max(mature.get(gid,finished),finished)
        settlements[t['ticker']]=(s['result'],settled)
        if t['kind']=='winner':original_winner[gid]=t
        row=dict(t,result=s['result'],fixed=f['side'],settled=settled,cut=cut,week=week(cut))
        bykey[gid,t['kind'],t['ticker'],t['evidence_level']]=row
        if not t.get('control_side') or not t.get('yes_ask') or not t.get('no_ask'):continue
        assert dt(t['quote_utc'])==cut
        if t['kind']=='winner' or t['evidence_level']=='certified':
            out.append(dict(row,panel='native certified or established'))
        elif t['evidence_level']=='observed':out.append(dict(row,panel='native observed'))
    provider={(r['game_id'],r['kind'],r['ticker']):r for r in readcsv(raw(files[5])) if r['status']=='selected'}
    companions={r['game_id']:r for r in readcsv(raw(files[7])) if r['season']=='2026'}
    for r in readcsv(raw(files[6])):
        if r['control_side'] not in ('YES','NO'):continue
        g,k,tick=r['game_id'],r['kind'],r['ticker']; source=r['source']; cut=dt(r['cutoff_utc'])
        if source=='The Odds API Kalshi observed':
            t=provider[g,k,tick].copy()
            assert dt(t['quote_utc'])<=dt(t['snapshot_utc'])<=cut
            native=settlements.get(tick);settled=native[1] if native and native[0]==r['result'] else None
        elif source=='saved native complementary winner':
            a=companions[g];t=dict(original_winner[g],ticker=tick,yes_team=r['yes_team'],yes_ask=a['yes_ask'],no_ask=a['no_ask'],quote_utc=a['quote_utc'],control_side=r['control_side'])
            assert a['ticker']==tick and a['native_result']==r['result'] and a['native_control_side']==r['control_side']
            t['target_sha256']=sha(canon({'established':a['established_target_sha256'],'ticker':tick,'quote':a['quote_source_sha256'],'terms':a['terms_sha256'],'cutoff':r['cutoff_utc']}))
            # An established companion authenticates outcome; its own timestamp may differ.
            native=settlements.get(tick);settled=native[1] if native and native[0]==r['result'] else None
        else:
            t=bykey[g,k,tick,'established' if k=='winner' else 'observed'];settled=t['settled']
        assert t['control_side']==r['control_side'] and dt(t['quote_utc'])==dt(r['quote_utc'])<=cut
        assert r['result']==yes(amount(t,int(fs[g]['home_score'])-int(fs[g]['away_score']),int(fs[g]['home_score'])+int(fs[g]['away_score']))>0)
        out.append(dict(t,season='2026',panel=r['population'],cut=cut,week=week(cut),settled=settled,fixed=r['fixed_side'],result=r['result']))
    assert len({(t['season'],t['panel'],t['kind'],t['game_id']) for t in out})==len(out)
    for r in out:
        y,n=Fraction(r['yes_ask']),Fraction(r['no_ask']);assert y>0 and n>0
        assert r['control_side']==yes(y>n)
    return fs,out,mature,evidence

def tape(edition,fixtures,maturity,freeze):
    if edition is None:return [],{}
    assert dt(edition['published_utc'])<freeze
    rows=[];neutral={}
    for r in edition['rows']:
        gid=str(r['game_id']);g=fixtures.get(gid)
        if not g:continue
        neutral[gid]=r.get('neutral_site')
        if gid not in maturity or str(r['completed']).lower()!='true' or r['home_points'] in ('','NA') or r['away_points'] in ('','NA'):continue
        if (int(float(r['home_points'])),int(float(r['away_points'])))!=(int(g['home_score']),int(g['away_score'])):continue
        clock=max(maturity[gid],dt(g['scheduled_start_utc'])+timedelta(hours=48))
        if clock<freeze:rows.append((clock,gid,g['home'],g['away'],int(g['home_score']),int(g['away_score']),neutral[gid]))
    return sorted(rows),neutral

def project(history,home,away,neutral,window,strength):
    if not history:return None
    mean=sum(r[4]+r[5] for r in history)/(2*len(history))
    def team(name):
        seq=[(r[4],r[5]) if r[2]==name else (r[5],r[4]) for r in history if name in r[2:4]]
        if window:
            seq=seq[-window:]
            if not seq:return None
        return [(sum(v[i] for v in seq)+strength*mean)/(len(seq)+strength) for i in (0,1)]
    h,a=team(home),team(away)
    if h is None or a is None:return None
    venue=[r for r in history if str(r[6]).upper()=='FALSE']
    shift=sum(x[4]-x[5] for x in venue)/(len(venue)+10) if not window and str(neutral).upper()=='FALSE' else 0
    hp=(h[0]+a[1]+shift)/2;ap=(a[0]+h[1]-shift)/2
    return (hp-ap,hp+ap)

def evaluate(m,score_vintages,forecast_release,progress=None):
    from observed168 import load_laws
    fs,targets,maturity,evidence=load_inputs(m)
    grade,index,ids,pre,law_hash=load_laws(forecast_release)
    target_by_game=defaultdict(list)
    for t in targets:target_by_game[t['game_id']].append(t)
    weekly=defaultdict(list)
    for gid,g in fs.items():
        if gid in maturity or gid in target_by_game:weekly[week(dt(g['scheduled_start_utc'])-timedelta(minutes=15))].append(gid)
    weeks=sorted(weekly);states={};forecast={};projections={};clock_entries=[];stored={}
    for wi,w in enumerate(weeks):
        held=weekly[w];year=str(fs[held[0]]['season']);assert all(str(fs[gid]['season'])==year for gid in held)
        editions=[v for v in score_vintages.values() if str(v['season'])==year and dt(v['published_utc'])<w]
        ed=max(editions,key=lambda e:dt(e['published_utc'])) if editions else None
        hist,neutral=tape(ed,fs,maturity,w)
        # Past-season residuals can enter only once their own dated score and native settlement have matured.
        if ed:states[year]=(ed,hist)
        past=[]
        for y,(ey,_) in states.items():
            local=hist if y==year else tape(ey,fs,maturity,w)[0]
            for mature,gid,h,a,hp,ap,_ in local:
                if gid in forecast and forecast[gid] and week(dt(fs[gid]['scheduled_start_utc'])-timedelta(minutes=15))<w:
                    pivot=forecast[gid];past.append((gid,pivot[0],pivot[1],hp-ap-pivot[0],hp+ap-pivot[1]))
        past.sort()
        pool=np.asarray([r[1:] for r in past],dtype=float) if past else np.empty((0,4))
        clock_entries.append(dict(freeze_utc=iso(w),season=year,weekly_score_edition=ed['commit'] if ed else '',published_utc=ed['published_utc'] if ed else '',earlier_confirmed_scores=len(hist),mature_paired_errors=len(past)))
        for gid in sorted(held):
            g=fs[gid];p=project(hist,g['home'],g['away'],neutral.get(gid),10,4);forecast[gid]=p
            q=project(hist,g['home'],g['away'],neutral.get(gid),0,5)
            if gid not in target_by_game:continue
            cut=dt(g['scheduled_start_utc'])-timedelta(minutes=15);start=dt(g['scheduled_start_utc']).timestamp()
            laws=grade.forecast_rows(g,ids,{gid:[r for r in index.get(gid,[]) if r[4]==start]},pre,cut.timestamp())
            laws={x['model']:x for x in laws};local=all(k in laws for k in MODELS)
            hpoint=sum(laws[k]['h'] for k in MODELS)/3 if local else None
            apoint=sum(laws[k]['a'] for k in MODELS)/3 if local else None
            piv=(hpoint-apoint,hpoint+apoint) if local else None
            if piv:projections[gid]=piv
            nearest=None
            if p and len(pool)>=40:
                scale=pool[:,:2].std(axis=0);scale[scale==0]=1
                dist=(((pool[:,:2]-p)/scale)**2).sum(axis=1)
                nearest=np.argsort(dist,kind='stable')[:160]
            for t in target_by_game[gid]:
                k=t['kind'];ctl=t['control_side'];op={};x=amount(t,*piv) if piv else None
                sid=lambda a: yes(a>0)
                if local:
                    pr=tuple(float(grade.probability(t,laws[o],'local')[0]) for o in MODELS);pr=pr+(sum(pr)/len(pr),)
                else:pr=()
                base_sides=(ctl,sid(x) if piv else None,sid(amount(t,*q)) if q else None,yes(pr[-1]>.5) if pr else None)
                for name in NFL:op[name]=(ctl,False)
                def transport(sample):
                    mm=p[0]+sample[:,2];tt=p[1]+sample[:,3]
                    if k=='winner':mm=mm[~np.isclose(mm,0,atol=1e-9,rtol=0)];tt=0
                    n=len(mm)
                    if not n:return None
                    v=amount(t,mm,tt)
                    return (int((v>1e-9).sum())+.5)/(n+1)
                if nearest is not None:
                    prob=transport(pool);nprob=transport(pool[nearest]); y=Fraction(t['yes_ask']);n=Fraction(t['no_ask']); marketp=float(y/(y+n))
                    for method,value in zip(NFL,(prob,nprob,(nprob+marketp)/2 if nprob is not None else None)):
                        if value is not None:op[method]=(yes(value>.5+1e-14),True)
                t.update(base_sides=base_sides,components=pr,piv=piv,nfl=op)
        if progress:progress(wi+1,len(weeks),'Repriced saved football forecasts and matured weekly residuals')
    groups=defaultdict(list)
    for t in targets:groups[t['panel'],t['kind']].append(t)
    rows=[];folds=[]
    for (panel,k),ts in sorted(groups.items()):
        ts.sort(key=lambda t:(t['cut'],t['game_id']))
        # When a provider/combined population lacks prior-year quotes, no synthetic older native market enters that group.
        for w in sorted({t['week'] for t in ts}):
            hist=[t for t in ts if t['week']<w and t['settled'] and t['settled']<w]
            quality=[sum((t['base_sides'][i] or t['control_side'])==t['result'] for t in hist) for i in range(4)]
            best=quality.index(max(quality)) if len(hist)>=20 else 0
            dis=[t for t in hist if (t['base_sides'][1] or t['control_side'])!=(t['base_sides'][2] or t['control_side'])]
            hit=sum((t['base_sides'][1] or t['control_side'])==t['result'] for t in dis)
            choose=(1 if 2*hit>len(dis) else 2 if 2*hit<len(dis) else 0) if len(dis)>=5 else 0
            coeff={}
            for name,window in [('brier_pool_expanding',None),('brier_pool_past42',42)]:
                joint=[t for t in hist if t['components'] and (not window or t['settled']>=w-timedelta(days=window))]
                if len(joint)<5:continue
                comp=np.array([t['components'] for t in joint]);real=np.array([t['result']=='YES' for t in joint])
                seen=set();weights=[]
                for col in comp.T:
                    key=col.tobytes()
                    weights.append(0 if key in seen else 1/(((col-real)**2).mean()+.01));seen.add(key)
                if sum(x>0 for x in weights)>=2:coeff[name]=weights
            # Use score residuals only after verifying the corresponding official published final before this freeze.
            allowed=set()
            for year in {str(t['season']) for t in hist}:
                editions=[e for e in score_vintages.values() if str(e['season'])==year and dt(e['published_utc'])<w]
                if editions:
                    e=max(editions,key=lambda e:dt(e['published_utc']));allowed.update(r[1] for r in tape(e,fs,maturity,w)[0])
            hh=[t for t in hist if t['piv'] and t['game_id'] in allowed];errors=[]
            for t in hh:
                g=fs[t['game_id']];h,a=int(g['home_score']),int(g['away_score'])
                errors.append((h+a-t['piv'][1]) if k=='total' else (h-a-t['piv'][0]))
            folds.append(dict(panel=panel,market=k,freeze_utc=iso(w),past_contracts=len(hist),latest_training_settlement=iso(max((t['settled'] for t in hist),default=None)),prior_disagreements=len(dis),weekly_choice=best,disagreement_choice=choose,saved_pivot_errors=len(hh)))
            for t in (r for r in ts if r['week']==w):
                c=t['control_side']; opts={n:(c,False) for n in NCAA};ss=t['base_sides'];s1,s2=ss[1] or c,ss[2] or c
                if best and ss[best]:opts['weekly_four_choice']=(ss[best],True)
                if s1==s2:opts['earlier_disagreement_route']=(s1,ss[1] is not None or ss[2] is not None)
                elif choose and ss[choose]:opts['earlier_disagreement_route']=(ss[choose],True)
                if all(ss):
                    votes=ss.count('YES')
                    if votes!=2:opts['four_family_majority']=(yes(votes>2),True)
                if t['components']:
                    for n,ww in coeff.items():
                        prob=np.average(t['components'],weights=ww)
                        if abs(prob-.5)>1e-14:opts[n]=(yes(prob>.5),True)
                if t['piv'] and len(hh)>=20:
                    ii=sorted(range(len(hh)),key=lambda j:(abs(hh[j]['piv'][0]-t['piv'][0])+abs(hh[j]['piv'][1]-t['piv'][1]),hh[j]['cut'],hh[j]['game_id']))[:160]
                    for n,es in [('median_error_all',errors),('median_error_nearest160',[errors[i] for i in ii])]:
                        v=median(es);a,b=t['piv'];gap=amount(t,a+(v if k!='total' else 0),b+(v if k=='total' else 0))
                        if abs(gap)>1e-9:opts[n]=(yes(gap>0),True)
                opts.update(t['nfl'])
                for n,(side,direct) in opts.items():
                    rows.append(dict(season=str(t['season']),panel=panel,market=k,game_id=t['game_id'],ticker=t['ticker'],target_sha256=t['target_sha256'],cutoff_utc=iso(t['cut']),quote_utc=t['quote_utc'],freeze_utc=iso(w),policy=n,side=side,direct=int(direct),fixed=t['fixed'],kalshi=c))
    sealed=sha(csvbytes(rows));outcomes={(str(t['season']),t['panel'],t['kind'],t['game_id'],t['ticker']):t['result'] for t in targets}
    by=defaultdict(Counter)
    for row in rows:
        ans=outcomes[tuple(row[k] for k in ('season','panel','market','game_id','ticker'))];row['result']=ans
        acc=by[tuple(row[k] for k in ('season','panel','market','policy'))];hit=row['side']==ans;ctl=row['kalshi']==ans;direct=row['direct']
        for n,v in [('correct',hit),('graded',1),('kalshi_correct',ctl),('fixed_correct',row['fixed']==ans),('direct',direct),('fallback',1-direct),('direct_correct',hit*direct),('model_only',hit and not ctl),('kalshi_only',ctl and not hit)]:acc[n]+=v
    cards=[]
    for key,acc in sorted(by.items()):
        lo,hi=wilson(acc['graded'],acc['correct'])
        cards.append(dict(zip(('season','panel','market','policy'),key),**acc,wilson95_low=lo,wilson95_high=hi,more_for_70=max(0,math.ceil(.7*acc['graded'])-acc['correct'])))
    return {'receiving-decisions.csv.gz':gzip.compress(csvbytes(rows),mtime=0),'receiving-scorecards.csv':csvbytes(cards),'receiving-weekly.csv':csvbytes(folds),'receiving-proof.json':canon(dict(input_members=evidence,score_law_sha256=law_hash,decisions_before_results_sha256=sealed,decisions=len(rows),scorecards=len(cards),clock_editions=clock_entries,base_refits=0,prospective_grades=0))+b'\n'}
