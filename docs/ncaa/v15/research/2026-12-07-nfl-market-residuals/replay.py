"""Replay signed NCAA forecasts on three preregistered receiving families."""
import argparse
import csv
import gzip
import hashlib
import io
import itertools
import json
import re
import sys
import zipfile
from collections import Counter, defaultdict
from datetime import datetime
from fractions import Fraction
from pathlib import Path

import numpy as np

TEAM = list(itertools.product([0, 28, 84], [2, 8, 24], [.5, 1, 2]))
POINT = list(itertools.product([2, 8, 24], [False, True], [True, False], [.5, 1, 2]))
GATES = [.505, .515, .525, .55, .6, .65, .7, .8, 1.]
PRIMARY = dict(team=TEAM.index((84, 8, 1)), points=POINT.index((8, True, False, 1)))
MARKETS = ['winner', 'spread', 'total']
DATE = '2026-11-01T00:00:00Z'

def clock(s):
    return datetime.fromisoformat(s.replace('Z','+00:00')).timestamp() if s else np.nan

def read(p):
    with (gzip.open if p.suffix=='.gz' else open)(p, 'rt') as f:
        return list(csv.DictReader(f))

def write(p, rows):
    buf=io.StringIO()
    writer=csv.DictWriter(buf,fieldnames=list(dict.fromkeys(k for r in rows for k in r)),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    raw=buf.getvalue().encode()
    p.write_bytes(gzip.compress(raw,mtime=0) if p.suffix=='.gz' else raw)

def name(s):
    return re.sub('[^a-z0-9]', '', re.sub(r'\bSt\.(?=$|\s|\))','State',s).lower())

def prior_inputs(a,l):
    sport='mens' if l=='ncaam' else 'womens'
    recap={}
    with zipfile.ZipFile(a.recaps) as z:
        for f in z.namelist():
            if not f.startswith('recaps/'+sport+'-college-basketball/'):continue
            d=json.loads(z.read(f))
            if d.get('kind')=='Recap' and d.get('numeric_score_in_source') and clock(d.get('score_available_at'))<clock(DATE) and re.fullmatch('[a-f0-9]{64}',d['sha256']):
                recap[d['espn_id']]=d
    signed={(r['game_id'],r['market']) for r in read(a.historical/'publish/decisions.csv.gz') if r['league']==l and r['season']=='2025-26' and r['cohort'] in ('regular','tournament')}
    residuals=defaultdict(list); games={}; evidence=[]; reasons=Counter()
    for scope in ['regular','tournament']:
        for r in read(a.historical/scope/'decisions.csv.gz'):
            if r['league']!=l or r['season']!='2025-26':continue
            g,m=r['game_id'],r['market'];q=recap.get(r['espn_id'])
            if (g,m) not in signed:reasons['no same-clock signed price and control']+=1;continue
            if not q:reasons['earlier numeric final publication missing']+=1;continue
            if len(q['teams'])!=2 or sorted(int(t['score']) for t in q['teams'])!=sorted([int(r['home_points']),int(r['away_points'])]):reasons['independent numeric result mismatch']+=1;continue
            t=clock(q['score_available_at'])
            assert clock(r['quote_time'])<=clock(r['provider_snapshot'])<=clock(r['cutoff_utc'])<clock(r['official_tip'])<t
            assert clock(r['provider_reported_start'])==clock(r['official_tip'])
            h,aw=r['home'],r['away'];v=Fraction(r['no_gross'])/(Fraction(r['no_gross'])+Fraction(r['yes_gross']))
            y=r['actual']==('YES' if m!='winner' else r['yes_team'])
            assert (m=='total' and r['yes_team']=='Over') or {r['yes_team'],r['no_team']}=={aw,h}
            first=r['yes_team'] if m!='total' else h;second=aw if first==h else h
            residuals[m].append((t,name(first),name(second),float(y-v)))
            if m!='winner':
                threshold=Fraction(r['line']) if m=='total' else -Fraction(r['terms_yes'].rsplit(' ',1)[1])
                mu=float(threshold)+(8 if m=='spread' else 7)*np.log(float(v/(1-v)))
                info=games.setdefault(g,dict(h=name(h),a=name(aw),hp=int(r['home_points']),ap=int(r['away_points'])))
                info[m]=mu*(-1 if m=='spread' and first!=h else 1)
            evidence.append(dict(league=l,cohort=scope,game=g,market=m,home=h,away=aw,ticker=r['native_ticker'],score_available=q['score_available_at'],recap_sha256=q['sha256'],snapshot=r['provider_snapshot'],quote_sha256=r['quote_source_sha256'],official_tip=r['official_tip']))
    points=[]
    for r in games.values():
        if 'spread' in r and 'total' in r:
            points.extend([(r['h'],r['a'],r['hp']-(r['total']+r['spread'])/2),(r['a'],r['h'],r['ap']-(r['total']-r['spread'])/2)])
    return residuals,points,evidence,reasons

def group_rows(a,l,ts):
    def interval_key(r):return r['game_id'],r['market'],r['evidence']
    align={interval_key(r):r for r in read(a.curves/(l+'-decisions.csv.gz'))}
    offsets={interval_key(r):r for r in read(a.offset/(l+'-offset-decisions.csv.gz'))}
    native={r['game_id']:r for r in read(a.boards/l/'exact-full.csv.gz')}
    providers={(r['game_id'],r['market']):r for r in read(a.state/'outputs'/l/'provider-targets.csv')}
    archived={(r['gid'],r['m'],r['level']):r for r in ts}
    from latest_inputs import latest_inputs
    neighbors=read(a.neighbors/(l+'-decisions.csv.gz'))
    archived,grades,added,receipt=latest_inputs(a,l,neighbors,align,offsets,providers,archived)
    by=defaultdict(list)
    for r in neighbors:
        key=interval_key(r);s=align[key];o=offsets[key];g,m,e=key;prior=archived.get(key);pos,neg=r['positive'],r['negative']
        assert r['actual'] in (pos,neg) and r['kalshi'] in (pos,neg)
        assert s['control']==o['control']==r['kalshi'] and s['actual']==o['actual']==r['actual']
        assert s['ticker']==o['ticker']==r['ticker'] and clock(s['cutoff'])==clock(o['cutoff'])==clock(r['cutoff_utc'])
        prov=providers.get((g,m),{})
        if prior:
            assert clock(prior['cutoff'])==clock(r['cutoff_utc']) and prior['positive']==pos and prior['actual']==r['actual']
            assert prior['ticker']==r['ticker'] or (e=='provider_observed' and m=='winner' and prov['provider_contract_id']==r['ticker'] and not prior['ticker'])
        raw=r['selected_p'];p=float(raw) if raw else np.nan;control=pos==r['kalshi'];act=pos==r['actual']
        curve=(float(s['fixed_leave_out'])+p)/2 if s['fixed_leave_out'] else np.nan
        stackp=json.loads(o['probabilities'])[2]
        def pick(v):
            return control if v is None or not np.isfinite(v) or abs(v-.5)<1e-12 else v>.5
        first=r['home'] if m in ('winner','total') else (prov['yes_label'].rsplit(' ',1)[0] if e=='provider_observed' else native[g]['spread_yes_team'])
        h,aw=name(r['home']),name(r['away']); first=name(first);second=aw if first==h else h
        assert first in (h,aw) and h!=aw
        freeze=clock(r['weekly_freeze']);cut=clock(r['cutoff_utc']);assert freeze<=cut
        settlement=clock(o['settled_at']);assert not np.isfinite(settlement) or settlement>cut
        by[m,e].append(dict(row=r,p=p,kal=control,actual=act,h=h,a=aw,x=first,y=second,freeze=freeze,settle=settlement,curve=pick(curve),stack=pick(stackp),curve_direct=np.isfinite(curve) and abs(curve-.5)>1e-12,stack_direct=stackp is not None and abs(stackp-.5)>1e-12,target=prior))
    return by,grades,added,receipt

def team_preds(rows,m,hist):
    ctl=np.array([r['kal'] for r in rows]);arr=np.tile(ctl,(len(TEAM),1));direct=np.zeros_like(arr)
    for fr in sorted(set(r['freeze'] for r in rows)):
        pool=hist+[(r['settle'],r['x'],r['y'],r['actual']-r['p']) for r in rows if r['freeze']<fr and r['settle']<fr and np.isfinite(r['p'])]
        assert all(v[0]<fr for v in pool)
        indices=[i for i,r in enumerate(rows) if r['freeze']==fr]
        for hl in (0,28,84):
            sums=defaultdict(float);weights=defaultdict(float)
            for t,x,y,val in pool:
                w=2**(-(fr-t)/86400/hl) if hl else 1.
                sums[x]+=w*val;sums[y]+=w*val*(1 if m=='total' else -1);weights[x]+=w;weights[y]+=w
            for j,(h,prior,mult) in enumerate(TEAM):
                if h!=hl:continue
                for i in indices:
                    r=rows[i];x,y=r['x'],r['y']
                    if not np.isfinite(r['p']) or r['p']==.5 or not(weights[x] or weights[y]):continue
                    corr=(sums[x]/(prior+weights[x])+sums[y]/(prior+weights[y])*(1 if m=='total' else -1))/2
                    pred=r['p']+mult*corr;direct[j,i]=True
                    arr[j,i]=r['kal'] if abs(pred-.5)<1e-12 else pred>.5
    return arr,direct

def point_preds(rows,m,history):
    ctl=np.array([r['kal'] for r in rows]);arr=np.tile(ctl,(len(POINT),1));direct=np.zeros_like(arr)
    if not history:return arr,direct
    for j,(sh,clip,center,mult) in enumerate(POINT):
        err=[np.clip(v,-14,14) if clip else v for _,_,v in history]
        mu=np.mean(err) if center else 0
        at=defaultdict(float);de=defaultdict(float);n=Counter()
        for (x,y,_),v in zip(history,err):
            at[x]+=v-mu;de[y]+=v-mu;n[x]+=1
        for i,r in enumerate(rows):
            a,h=r['a'],r['h'];p=r['p']
            if not n[a] or not n[h] or not 0<p<1:continue
            ea=(at[a]/(n[a]+sh)+de[h]/(n[h]+sh))/2;eh=(at[h]/(n[h]+sh)+de[a]/(n[a]+sh))/2
            value=np.log(p/(1-p))+mult*((ea+eh)/7 if m=='total' else (eh-ea)*(1 if r['x']==h else -1)/8)
            direct[j,i]=True;arr[j,i]=r['kal'] if abs(value)<1e-12 else value>0
    return arr,direct

def archive_votes(rows,m,meta,values):
    allowed={'winner':('margin','win'),'spread':('margin',),'total':('total',)}[m]
    obj=sorted((info['prediction_sha256'],i) for i,info in enumerate(meta['models']) if info['target'] in allowed)
    vi=np.array([int(r['target']['event_index']) if r['target'] else -1 for r in rows])
    cutoff=np.array([clock(r['row']['cutoff_utc']) for r in rows]);assert (vi<values.shape[1]-1).all()
    threshold=np.array([float(r['target']['threshold']) if r['target'] else 0 for r in rows])
    home_yes=np.array([r['target'] is not None and r['target']['home_yes']=='True' for r in rows])
    valid=np.zeros((len(obj),len(rows)),bool);v=np.zeros_like(valid)
    for j,(sha,i) in enumerate(obj):
        o=meta['models'][i];raw=values[i,vi];valid[j]=np.isfinite(raw)&(vi>=0)&(clock(o['committed_at'])<cutoff)
        if o['target']=='win':valid[j]&=(raw>=0)&(raw<=1);v[j]=raw<=.5
        elif m=='winner':v[j]=raw<=0
        elif m=='spread':v[j]=np.where(home_yes,-raw,raw)>threshold
        else:v[j]=raw>threshold
    additional=[]
    groups=defaultdict(lambda: defaultdict(list))
    family=defaultdict(list)
    for j,(_,i) in enumerate(obj):
        o=meta['models'][i]
        if o.get('family') and not o.get('calibration_count') and '__' not in str(o.get('recipe_id')).split('frontier_',1)[-1]:
            family[o['family']].append(j)
    for i,o in enumerate(meta['models']):
        if o['target'] in ['away_score','home_score']:
            groups[o['track'],o['recipe_id'],o['feature_set_sha256'],tuple(o['training_seasons'])][o['target']].append(i)
    for spec in groups.values():
        if set(spec)!= {'away_score','home_score'} or any(len(z)!=1 for z in spec.values()):continue
        a,h=spec['away_score'][0],spec['home_score'][0]
        am,hm=meta['models'][a],meta['models'][h]
        committed=max(clock(am['committed_at']),clock(hm['committed_at']))
        raw=values[a,vi]+values[h,vi] if m=='total' else values[a,vi]-values[h,vi]
        ok=np.isfinite(raw)&(vi>=0)&(committed<cutoff)
        voted=raw<=0 if m=='winner' else (np.where(home_yes,-raw,raw)>threshold if m=='spread' else raw>threshold)
        additional.append(('paired '+am['prediction_sha256']+' '+hm['prediction_sha256'],committed,ok,voted))
    fam_clock=np.full(len(rows),np.nan)
    if family:
        tally=np.zeros(len(rows))
        for ii in family.values():
            count=valid[ii].sum(0);yes=(valid[ii]&v[ii]).sum(0);tally+=np.sign(2*yes-count)
            for j in ii:
                t=clock(meta['models'][obj[j][1]]['committed_at']);mask=valid[j]
                fam_clock[mask]=np.fmax(fam_clock[mask],t)
        additional.append(('registered_fbs_family_vote',np.nan,tally!=0,tally>0))
    clocks=[clock(meta['models'][i]['committed_at']) for _,i in obj]+[a[1] for a in additional]
    labels=[x[0] for x in obj]+[a[0] for a in additional]
    valid=np.vstack([valid]+[z[2] for z in additional])
    v=np.vstack([v]+[z[3] for z in additional])
    order=np.argsort(labels)
    return [labels[i] for i in order],valid[order],v[order],np.array(clocks)[order],fam_clock

def run_group(l,m,e,rs,hist,points,meta,values,missing,out):
    rows=sorted(rs,key=lambda x:(x['freeze'],x['row']['game_id']));n=len(rows)
    act=np.array([r['actual'] for r in rows]);ctl=np.array([r['kal'] for r in rows])
    freezes=np.array([r['freeze'] for r in rows]);st=np.array([r['settle'] for r in rows]);px=np.array([r['p'] for r in rows])
    gaps=[r for r in missing if (r['market'],r['evidence'])==(m,e)]; scope=l+'-'+m+'-'+e
    assert n and n+len(gaps)==len({r['row']['game_id'] for r in rows}|{r['game_id'] for r in gaps})
    cc=int((ctl==act).sum());cards=[];held=[];locks=[]
    store={'actual':act,'kalshi':ctl,'width':np.array(n),'confidence':np.maximum(px,1-px),'cutoff':np.array([clock(r['row']['cutoff_utc']) for r in rows])}
    identifiers=[]
    def evaluate(family,slug,ballot,supp):
        good=ballot==act;ctl_good=ctl==act;right=int(good.sum())
        return dict(league=l,market=m,evidence=e,family=family,policy=slug,correct=right,graded=n,kalshi_correct=cc,model_only=int((good&~ctl_good).sum()),kalshi_only=int((~good&ctl_good).sum()),direct=int(supp.sum()),direct_correct=int((good&supp).sum()),fallback=n-int(supp.sum()),fallback_correct=int((good&~supp).sum()),missing=len(gaps),shortfall_to_70=max(0,(7*n+9)//10-right))
    def summarize(fam,pred,sup,labels,primary,warmup,prefer_disagreement):
        cumulative=(pred==act).sum(axis=1);d=(pred!=ctl).sum(axis=1)
        best_set=np.flatnonzero(cumulative==cumulative.max())
        if prefer_disagreement:best_set=best_set[d[best_set]==d[best_set].min()]
        best=primary if primary in best_set and not prefer_disagreement else int(best_set[0])
        chosen=ctl.copy();used=np.zeros(n,bool)
        for freeze in sorted(set(freezes)):
            earlier=(st<freeze)&(freezes<freeze)
            idx=primary
            if earlier.sum()>=32:
                hits=(pred[:,earlier]==act[earlier]).sum(axis=1);pool=np.flatnonzero(hits==hits.max())
                if prefer_disagreement:
                    changes=(pred[pool][:,earlier]!=ctl[earlier]).sum(axis=1)
                    idx=int(pool[changes.argmin()])
                else:idx=primary if primary in pool else int(pool[0])
            elif warmup=='market':idx=-1
            held_mask=freezes==freeze
            if idx>=0:chosen[held_mask]=pred[idx,held_mask];used[held_mask]=sup[idx,held_mask]
            locks.append(dict(league=l,market=m,evidence=e,family=fam,freeze_utc=datetime.fromtimestamp(freeze,__import__('datetime').timezone.utc).isoformat(),eligible_earlier_settlements=int(earlier.sum()),latest_settlement_epoch=float(st[earlier].max()) if earlier.any() else '',held_count=int(held_mask.sum()),choice=labels[idx] if idx>=0 else 'kalshi'))
        picks=[('weekly_selector',chosen,used),('best_reviewed__'+labels[best],pred[best],sup[best])]
        if warmup!='market':picks.append(('primary__'+labels[primary],pred[primary],sup[primary]))
        for lab,b,su in picks:
            cards.append(evaluate(fam,lab,b,su))
            store[fam+'__'+lab.split('__')[0]+'_pick']=np.packbits(b)
            store[fam+'__'+lab.split('__')[0]+'_direct']=np.packbits(su)
        return cumulative,d
    for fam,params in [('team',TEAM),('points',POINT)]:
        if m=='winner' and fam=='points':continue
        pr,su=team_preds(rows,m,hist.get(m,[])) if fam=='team' else point_preds(rows,m,points)
        labs=['/'.join(map(str,t)) for t in params]
        summarize(fam,pr,su,labs,PRIMARY[fam],'primary',False)
        for i,lab in enumerate(labs):cards.append(evaluate(fam,lab,pr[i],su[i]))
        store[fam+'_all_picks']=np.packbits(pr,axis=1);store[fam+'_all_direct']=np.packbits(su,axis=1)
    obj,src,sides,committed,fam_clock=archive_votes(rows,m,meta,values)
    store['archive_shas']=np.array(obj,dtype='S')
    store['archive_commit_epoch']=committed
    store['family_latest_input_epoch']=fam_clock
    store['archive_direct']=np.packbits(src,axis=1);store['archive_positive']=np.packbits(src&sides,axis=1)
    support_count=src.sum(axis=1)
    fb_opts=[('market',ctl,np.zeros(n,bool)),('curve',np.array([r['curve'] for r in rows]),np.array([r['curve_direct'] for r in rows])),('stack16',np.array([r['stack'] for r in rows]),np.array([r['stack_direct'] for r in rows]))]
    # Persist fixed votes once by base object and supporting evidence. Every gate can then be reconstructed.
    shape=(3,len(GATES),len(obj))
    nc=np.zeros(shape,dtype='uint16');nd=np.zeros_like(nc);directs=np.zeros_like(nc)
    fw=np.unique(freezes)
    earlier=[(st<z)&(freezes<z) for z in fw]
    train_correct=np.zeros((len(fw),*shape),dtype='uint16');train_diff=np.zeros_like(train_correct)
    def policy(f,k,ix):
        _,fb,fbdir=fb_opts[f];active=src[ix]&(np.maximum(px,1-px)<=GATES[k]);return np.where(active,sides[ix],fb),active|fbdir
    for f,(fbname,fb,fbdir) in enumerate(fb_opts):
        store['fallback_'+fbname]=np.packbits(fb);store['support_'+fbname]=np.packbits(fbdir)
        for k,g in enumerate(GATES):
            active=src&(np.maximum(px,1-px)<=g);ball=np.where(active,sides,fb);acc=ball==act;flip=ball!=ctl
            nc[f,k]=acc.sum(1);nd[f,k]=flip.sum(1);directs[f,k]=(active|fbdir).sum(1)
            for i,mask in enumerate(earlier):
                if mask.any():
                    train_correct[i,f,k]=acc[:,mask].sum(axis=1);train_diff[i,f,k]=flip[:,mask].sum(axis=1)
    store['confidence_correct']=nc;store['confidence_disagreements']=nd;store['confidence_direct']=directs
    def top(hits,dis):
        ties=(hits==hits.max());return tuple(map(int,np.unravel_index(np.where(ties,dis,65535).argmin(),shape)))
    def label(f,k,j):return f'{fb_opts[f][0]}/{GATES[k]}/{obj[j]}'
    chosen=ctl.copy();used=np.zeros(n,bool)
    for i,(wk,mask) in enumerate(zip(fw,earlier)):
        ix=None
        if mask.sum()>=32:
            ix=top(train_correct[i],train_diff[i]);vote,support=policy(*ix);b=freezes==wk;chosen[b]=vote[b];used[b]=support[b]
        locks.append(dict(league=l,market=m,evidence=e,family='confidence',freeze_utc=datetime.fromtimestamp(wk,__import__('datetime').timezone.utc).isoformat(),eligible_earlier_settlements=int(mask.sum()),latest_settlement_epoch=float(st[mask].max()) if mask.any() else '',held_count=int((freezes==wk).sum()),choice=label(*ix) if ix else 'kalshi'))
    ix=top(nc,nd);b,su=policy(*ix)
    for mode,v,d in [('weekly_selector',chosen,used),('best_reviewed__'+label(*ix),b,su)]:
        cards.append(evaluate('confidence',mode,v,d));store['confidence__'+mode.split('__')[0]+'_pick']=np.packbits(v);store['confidence__'+mode.split('__')[0]+'_direct']=np.packbits(d)
    store['gates']=np.array(GATES);store['settlement']=st;store['freeze']=freezes
    np.savez_compressed(out/(scope+'.npz'),**store)
    for i,r in enumerate(rows):
        v=r['row'];held.append(dict(league=l,market=m,evidence=e,row=i,game_id=v['game_id'],away=v['away'],home=v['home'],positive=v['positive'],negative=v['negative'],actual=v['actual'],kalshi=v['kalshi'],ticker=v['ticker'],cutoff_utc=v['cutoff_utc'],quote_utc=v['selected_quote_utc'],original_points_issue_at=v['original_points_issue_at'],original_side_issue_at=v['original_side_issue_at'],weekly_freeze=v['weekly_freeze'],positive_team=r['x'],settlement_epoch=r['settle'] if np.isfinite(r['settle']) else '',missing_numeric_price=int(not np.isfinite(r['p'])),candidate_direct_archive_objects=int(src[:,i].sum())))
    return cards,held,locks,dict(league=l,market=m,evidence=e,archived_objects=len(obj),direct_objects=int((support_count>0).sum()),settings=nc.size,matrix_matches=n*nc.size,direct_object_target_votes=int(support_count.sum()),maximum_current_correct=int(nc.max()),best_reviewed_ties=int((nc==nc.max()).sum()),control=cc,graded=n)

def main(a):
    sys.path.insert(0,str(a.paired_code))
    from paired_features import data_inputs
    out=a.out;out.mkdir(exist_ok=True,parents=True)
    cards=[];training=[];gaps=[];held=[];fr=[];inventory=[];receipt={}
    for l in ('ncaam','ncaaw'):
        meta,values,targets,grades,_=data_inputs(l,a.packs/(l+'-inputs.zip'),a.signed,a.packs/(l+'-arrays.npz'))
        hist,points,receipts,reasons=prior_inputs(a,l)
        training.extend(receipts)
        grouped,signed_grades,added,rc=group_rows(a,l,targets);missing=[r for r in read(a.neighbors/(l+'-missing.csv.gz')) if (r['game_id'],r['market'],r['evidence']) not in set(added)];gaps.extend(dict(league=l,**q) for q in missing)
        receipt[l]=dict(added_matched=len(added),owner_run=rc['run_id'],owner_archive_sha256=rc['archive_sha256'],archive_objects=len(meta['models']),historical_inputs={k:len(x) for k,x in hist.items()},prior_paired_games=len(points)//2,historical_exclusions=dict(reasons),latest_prior_score=max((r['score_available'] for r in receipts),default=''))
        for (m,e),rows in sorted(grouped.items()):
            cs,hs,locks,iv=run_group(l,m,e,rows,hist,points,meta,values,missing,out)
            cards.extend(cs);held.extend(hs);fr.extend(locks);inventory.append(iv)
            print(l,m,e,len(rows),iv['settings'],flush=True)
    write(out/'scorecards.csv',cards);write(out/'registered-settings.csv',inventory);write(out/'held-contracts.csv.gz',held);write(out/'missing.csv.gz',gaps);write(out/'weekly-freezes.csv',fr);write(out/'prior-price-and-score-clocks.csv',training)
    (out/'input-summary.json').write_text(json.dumps(receipt,indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for arg in ('paired_code','packs','recaps','signed','historical','curves','offset','boards','neighbors','state','current','out'):p.add_argument('--'+arg.replace('_','-'),dest=arg,type=Path,required=True)
    p.add_argument('--added-features',type=Path)
    main(p.parse_args())
