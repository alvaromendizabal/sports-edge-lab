"""Receive NFL registrations 143–145 on unchanged NBA contract and archive matrices."""
import csv
import gzip
import hashlib
import itertools
import json
import math
from collections import defaultdict
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

from nba_score_transport import score_tape
from nba_weekly_receivers import inputs, read_rows, timestamp, week, NAMES

REG = '99504a49b15cfb913cf62eabce03d084536a2765'
TEAM = list(itertools.product((0,28,84),(2,8,24),(.5,1.,2.)))
POINT = list(itertools.product((2,8,24),(False,True),(True,False),(.5,1.,2.)))
CEILINGS = (.505,.515,.525,.55,.6,.65,.70,.80,1.)
GROUPS = ('143_team_market_residual','144_archived_confidence','145_preseason_point_error')


def bits(vals):
    return sum(1 << i for i, value in enumerate(vals) if value)


def price(r):
    a, b = (Fraction(r[k]) for k in ('yes_ask','no_ask'))
    assert 0<a<=1 and 0<b<=1
    return float(a/(a+b))


def sides(r):
    if r['market_type']=='total':
        if not r['yes_label'].lower().startswith('over ') or not r['no_label'].lower().startswith('under '):
            return None
        return (r['home_team'],r['away_team'])
    teams = (r['yes_team'],r['no_team'])
    return teams if set(teams)=={r['home_team'],r['away_team']} else None


def get_history(assets):
    all_rows=list(read_rows(assets/'validation/targets.jsonl.gz'))
    games=json.loads((assets/'validation_official_games.json').read_bytes())
    tape={r['gid']:r for r in score_tape(all_rows)['2025-26']}
    histories=defaultdict(list)
    paired=defaultdict(dict)
    for r in all_rows:
        if r['season']!='2025-26' or r['grade_status']!='graded' or 'CERTIFIED' in r['target_id']:
            continue
        if not r['settlement_source_sha256'] or not r['terms_sha256'] or not r['quote_source_sha256']:continue
        r=dict(r,p=price(r),orientation=sides(r),settlement=timestamp(r['settlement_time_utc']))
        histories[r['market_type']].append(r)
        if r['market_type']!='winner':paired[r['game_id']][r['market_type']]=r
    points=[]
    for game, market in paired.items():
        if set(market)!={'spread','total'} or game not in games:continue
        s,t=market['spread'],market['total']
        g=games[game]; gov=tape.get(game)
        if not gov or not gov['mature'] or not gov['receipt'] or not (s['orientation'] and t['orientation']):continue
        assert g['season']=='2025-26' and gov['scores']==(g['home_points'],g['away_points'])
        h,a=s['home_team'],s['away_team']; assert (h,a)==(t['home_team'],t['away_team']) and h.endswith(g['home']) and a.endswith(g['away'])
        margin=-float(Fraction(s['yes_handicap']))+8*math.log(s['p']/(1-s['p']))
        if s['yes_team']!=h:margin=-margin
        total=float(Fraction(t['strike']))+7*math.log(t['p']/(1-t['p']))
        clock=max(gov['mature'].timestamp(),s['settlement'],t['settlement'])
        if not math.isfinite(clock):continue
        points.extend([(h,a,g['home_points']-(total+margin)/2,clock,game),(a,h,g['away_points']-(total-margin)/2,clock,game)])
    return histories,points


def point_effects(points):
    out={}
    for weight,clip,center,_ in POINT:
        key=(weight,clip,center)
        if key in out:continue
        errs=[max(-14,min(14,r[2])) if clip else r[2] for r in points]
        mean=sum(errs)/len(errs) if center and errs else 0
        off=defaultdict(float);defe=defaultdict(float);n=defaultdict(int)
        for (a,b,_,__,___),e in zip(points,errs):
            off[a]+=e-mean;defe[b]+=e-mean;n[a]+=1
        out[key]={t:(v/(weight+n[t]),defe[t]/(weight+n[t])) for t,v in off.items()}
    return out


def weekly_residual(rows, past_rows, held, cutoff, market):
    answers=[0]*len(TEAM);support=0
    sign=1 if market=='total' else -1
    for half in (0,28,84):
        s=defaultdict(float);n=defaultdict(float)
        for r in past_rows:
            if not r['orientation'] or r['settlement']>=cutoff:continue
            a,b=r['orientation'];decay=2**(-(cutoff-r['settlement'])/(half*86400)) if half else 1
            e=((r['settled_side']=='yes')-r['p'])*decay
            s[a]+=e;s[b]+=sign*e;n[a]+=decay;n[b]+=decay
        for i in held:
            r=rows[i];q=r['p'];ctl=r['matched_control']=='yes'
            for j,(rate,prior,mult) in enumerate(TEAM):
                if rate!=half:continue
                p=q
                if r['orientation'] and q!=.5:
                    a,b=r['orientation']
                    if n[a]>0 or n[b]>0:support|=1<<i
                    p+=mult*(s[a]/(prior+n[a])+sign*s[b]/(prior+n[b]))/2
                if ctl if abs(p-.5)<1e-12 else p>.5:answers[j]|=1<<i
    return answers,support


def save_csv(file,rows):
    with (gzip.open(file,'wt',newline='') if file.suffix=='.gz' else file.open('w',newline='')) as f:
        if rows:
            writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)


def calculate(folder,assets,out,progress=None,raw_exports=False):
    import io, struct, zipfile
    out=Path(out);folder=Path(folder);out.mkdir(exist_ok=True,parents=True)
    groups,settings=inputs(folder)
    hist,points=get_history(Path(assets))
    meta={r['target_fingerprint']:r for r in read_rows(folder/'target_manifest.jsonl.gz')}
    for name in ('odds_snapshot_fixtures.csv','odds_snapshot_displayed_winner_fixtures.csv'):
        for r in read_rows(folder/name):
            if r.get('target_fingerprint'):meta[r['target_fingerprint']]=r
    prev={(r['target'],r['fingerprint']):r for r in read_rows(folder/'weekly-archive-decisions.jsonl.gz')}
    cards=[];locks=[];order=[];encoded=[];summaries=[];history_counts={};panels_meta={};members={};records=0;decisions=0
    for idx,(panel,rows) in enumerate(sorted(groups.items()),1):
        if progress:progress(idx-1,len(groups),panel)
        if not rows:continue
        rows.sort(key=lambda r:r['bit_offset'])
        for r in rows:
            m=meta[r['target_fingerprint']]
            assert (m['game_id'],m['ticker'],m['cutoff_utc'],m['control_side'])==(r['game_id'],r['ticker'],r['cutoff_utc'],r['matched_control'])
            assert abs(price(m)-r['market_p'])<1e-8
            r.update(p=price(m),orientation=sides(m),home_team=m['home_team'],away_team=m['away_team'],yes_team=m['yes_team'],
                     settlement=timestamp(r.get('settlement_utc')),week=week(r['cutoff_utc']),market_type=m['market_type'])
        assert len({r['game_id'] for r in rows})==len(rows) and all(r['bit_offset']==i for i,r in enumerate(rows))
        n=len(rows);full=(1<<n)-1;ctl=bits(r['matched_control']=='yes' for r in rows);truth=bits(r['settled_side']=='yes' for r in rows)
        weeks=sorted({r['week'] for r in rows});market=rows[0]['market_type']
        earlier=list(hist.get(market,[]))
        available_points=[p for p in points if p[3]<weeks[0].timestamp()]
        
        effects=point_effects(available_points)
        grids={GROUPS[0]:[0]*27};supports={GROUPS[0]:[(0,0)]*27}
        names={GROUPS[0]:[str(v) for v in TEAM]};primary={GROUPS[0]:TEAM.index((84,8,1.))}
        if market in ('spread','total'):
            names[GROUPS[2]]=[str(v) for v in POINT];primary[GROUPS[2]]=POINT.index((8,True,False,1.))
            g=[]
            for sh,clip,center,mult in POINT:
                eff=effects[sh,clip,center];mask=0
                for i,r in enumerate(rows):
                    h,a=r['home_team'],r['away_team'];pr=r['p'];score=math.log(pr/(1-pr))
                    if r['orientation'] and h in eff and a in eff:
                        he=(eff[h][0]+eff[a][1])/2;ae=(eff[a][0]+eff[h][1])/2
                        delta=he+ae if market=='total' else (he-ae)*(1 if r['yes_team']==h else -1)
                        score+=mult*delta/(7 if market=='total' else 8)
                    if (bool(ctl & (1<<i)) if abs(score)<1e-12 else score>0):mask|=1<<i
                g.append(mask)
            grids[GROUPS[2]]=g
            supports[GROUPS[2]]=[(bits(r['orientation'] and r['home_team'] in eff and r['away_team'] in eff for r in rows),0)]*len(g)
        experts=sorted((k[1],k[0],*v) for k,v in settings[panel].items())
        fallback_curve=[];fallback_stack=[]
        for i,r in enumerate(rows):
            c=r.get('curve');p=(c+r['p'])/2 if c is not None else r['p']
            fallback_curve.append(r['matched_control']=='yes' if abs(p-.5)<1e-12 else p>.5)
            old=prev[panel,r['target_fingerprint']]
            assert (old['ticker'],old['control'],old['outcome'])==(r['ticker'],r['matched_control'],r['settled_side'])
            fallback_stack.append(bool(int(old['yes_mask']) & (1<<NAMES.index('offset_l2_16'))))
        gates=[bits(max(r['p'],1-r['p']) <= c+1e-12 for r in rows) for c in CEILINGS]
        c_names=[];c_preds=[];c_support=[]
        fb_support=dict(control=0,half_curve=bits(r.get('curve') is not None for r in rows),offset16=bits(prev[panel,r['target_fingerprint']]['applied_mask']&(1<<NAMES.index('offset_l2_16')) for r in rows))
        for fb,b in zip(('control','half_curve','offset16'),(ctl,bits(fallback_curve),bits(fallback_stack))):
            for c,gate in zip(CEILINGS,gates):
                for kid,family,opinion,direct in experts:
                    keep=gate & direct;c_names.append(f'{fb}|{c:g}|{kid}|{family}');c_preds.append((opinion&keep)|(b&(~keep&full)));c_support.append((keep,fb_support[fb]&(~keep&full)))
        if c_preds:
            supports[GROUPS[1]]=c_support
            names[GROUPS[1]]=c_names;grids[GROUPS[1]]=c_preds;primary[GROUPS[1]]=None
        weekly={method:0 for method in grids};weekly_support={method:(0,0) for method in grids}
        history_counts[panel]=dict(earlier_market_rows=len(earlier),paired_preseason_games=len(available_points)//2,archived_opinions=len(experts),settlement_clocks=sum(math.isfinite(r['settlement']) for r in rows))
        for w in weeks:
            held=[i for i,r in enumerate(rows) if r['week']==w]
            histidx=[i for i,r in enumerate(rows) if r['week']<w and r['settlement']<w.timestamp()]
            hm=sum(1<<i for i in held);pm=sum(1<<i for i in histidx);assert hm&pm==0
            now,known=weekly_residual(rows,earlier+[rows[i] for i in histidx],held,w.timestamp(),market)
            for j,v in enumerate(now):
                grids[GROUPS[0]][j]|=v;direct,_=supports[GROUPS[0]][j];supports[GROUPS[0]][j]=(direct|known,0)
            for method,pred in grids.items():
                default=primary[method];choice=default
                if len(histidx)>=32:
                    def elect(label):
                        if method==GROUPS[1]:
                            return min(range(len(pred)),key=lambda j:(((pred[j]^label)&pm).bit_count(),((pred[j]^ctl)&pm).bit_count(),j))
                        return min(range(len(pred)),key=lambda j:(((pred[j]^label)&pm).bit_count(),j!=default,j))
                    choice=elect(truth)
                    # Masking the present week's outcomes must produce the identical selected setting.
                    assert choice==elect(truth^hm)
                current=ctl if choice is None else pred[choice]
                direct,other=(0,0) if choice is None else supports[method][choice]
                a,b=weekly_support[method];weekly_support[method]=(a|(direct&hm),b|(other&hm))
                weekly[method]|=current&hm
                locks.append(dict(panel=panel,method=method,freeze_utc=w.astimezone(timezone.utc).isoformat(),past=len(histidx),held=len(held),choice=names[method][choice] if choice is not None else 'control',held_yes_mask=hex(current&hm),prior_mask=hex(pm),held_mask=hex(hm)))
        for i,r in enumerate(rows):
            order.append(dict(panel=panel,offset=i,game=r['game_id'],ticker=r['ticker'],fingerprint=r['target_fingerprint'],cutoff_utc=r['cutoff_utc'],settlement_utc=r.get('settlement_utc') or '',control=r['matched_control'],outcome=r['settled_side']))
        for method,pred in grids.items():
            cg=[];index={};seq=bytearray();counts=bytearray()
            for j,yes in enumerate(pred+[weekly[method]]):
                role='weekly' if j==len(pred) else 'primary' if j==primary[method] else 'sensitivity'
                name='earlier_week_selector' if role=='weekly' else names[method][j]
                assert yes&~full==0
                right=n-(yes^truth).bit_count();control=n-(ctl^truth).bit_count()
                diff=yes^ctl;won=(diff & (truth^ctl)).bit_count();lost=diff.bit_count()-won
                assert right-control==won-lost
                one=dict(panel=panel,method=method,setting=j,name=name,role=role,correct=right,graded=n,kalshi=control,model_only=won,kalshi_only=lost)
                direct,other=weekly_support[method] if role=='weekly' else supports[method][j]
                assert direct&other==0 and (direct|other)&~full==0
                one.update(primary_input=direct.bit_count(),alternative_model_fallback=other.bit_count(),market_fallback=n-(direct|other).bit_count())
                cg.append(one)
                seq.extend(struct.pack('<I',index.setdefault(yes,len(index))));counts.extend(struct.pack('<HHH',right,won,lost))
                if raw_exports:encoded.append(dict(panel=panel,method=method,setting=j,yes_mask=hex(yes)))
            records+=len(cg);decisions+=n*len(cg)
            filename='i'+str(len(members))+'.bin';members[filename]=seq
            manifest=dict(votes=[hex(x) for x in index],indices=filename,counts=counts.hex(),primary=primary[method])
            if method==GROUPS[1]:
                manifest.update(archive_ids=[[k,f] for k,f,*_ in experts],fallback=['control','half_curve','offset16'],ceilings=CEILINGS,order='fallback, ceiling, archived opinion; last setting is earlier_week_selector')
            else:manifest['names']=names[method]+['earlier_week_selector']
            panels_meta.setdefault(panel,{})[method]=manifest
            if raw_exports:cards.extend(cg)
            for label,c in [('weekly',cg[-1]),('highest',max(cg,key=lambda v:v['correct']))]+([('primary',cg[primary[method]])] if primary[method] is not None else []):
                summaries.append(dict(summary=label,**c))
        if progress:progress(idx,len(groups),panel)
    if raw_exports:
        save_csv(out/'scorecards.csv.gz',cards);save_csv(out/'all-picks.csv.gz',encoded)
    save_csv(out/'weekly-freezes.csv',locks)

    save_csv(out/'contract-order.csv',order);save_csv(out/'headline.csv',summaries)
    members['panels.json']=json.dumps(panels_meta,separators=(',',':')).encode()
    members['contracts.csv']=(out/'contract-order.csv').read_bytes();members['weekly.csv']=(out/'weekly-freezes.csv').read_bytes()
    members['checksums.json']=json.dumps({k:hashlib.sha256(v).hexdigest() for k,v in members.items()},sort_keys=True).encode()
    with zipfile.ZipFile(out/'decisions.zip','w') as z:
        for k,b in members.items():
            entry=zipfile.ZipInfo(k);entry.compress_type=zipfile.ZIP_DEFLATED;z.writestr(entry,b)
    receipt=dict(registration=REG,base_refits=0,weekly_locks=len(locks),graded_recipe_decisions=decisions,scorecards=records,inputs=history_counts,closed=True,prospective_grades=0)
    (out/'verification.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
    return receipt

PUBLIC=('shareable/late-nfl-validation.csv','shareable/late-nfl-summary.json')
OUTPUTS=PUBLIC+('late-nfl-decisions.zip',)


def run(folder,assets,progress=None,check=None,*,root=None,code_sha=None):
    from tempfile import TemporaryDirectory
    import io,zipfile
    from nba_receiver_checkpoint import restore
    from nba_weekly_receivers import INPUTS
    from v15_science import write
    folder,assets=Path(folder),Path(assets)
    if root is not None and (not code_sha or len(code_sha)!=64):raise ValueError("Release digest required for cached research")
    dependencies=[(n,folder/n) for n in sorted(set(INPUTS)|{'weekly-archive-decisions.jsonl.gz'})]
    dependencies += [('assets/'+n,assets/n) for n in ('validation/targets.jsonl.gz','validation_official_games.json')]
    pin={}
    if progress:progress.activity('Check registered NFL-to-NBA validation inputs',len(dependencies),'files')
    for i,(n,p) in enumerate(dependencies,1):
        if check:check()
        pin[n]=hashlib.sha256(p.read_bytes()).hexdigest()
        if progress:progress.update(done=i,detail=n)
    key=hashlib.sha256(json.dumps([REG,code_sha,pin],sort_keys=True).encode()).hexdigest()
    cache=Path(root)/'transfer_tasks'/('late-nfl-'+key+'.zip') if root else None
    if cache and restore(cache,key,OUTPUTS,folder):
        if progress:
            progress.activity('Restore verified late NFL validation',len(OUTPUTS),'files')
            progress.update(done=len(OUTPUTS),reused=len(OUTPUTS))
        return json.loads((folder/PUBLIC[1]).read_bytes())
    started=False
    def advance(done,total,label):
        nonlocal started
        if check:check()
        if progress:
            if not started:progress.activity('Evaluate NBA team residuals, archive confidence and paired point errors',total,'market panels');started=True
            progress.update(done=done,detail=label)
    with TemporaryDirectory(dir=folder) as tmp:
        dest=Path(tmp);s=calculate(folder,assets,dest,advance)
        s.update(register_through=147,cache_key=key,input_sha256=pin)
        write(folder/PUBLIC[0],(dest/'headline.csv').read_bytes());write(folder/PUBLIC[1],(json.dumps(s,sort_keys=True,indent=2)+'\n').encode())
        write(folder/OUTPUTS[2],(dest/'decisions.zip').read_bytes())
    if cache:
        buf=io.BytesIO();checks={}
        with zipfile.ZipFile(buf,'w',zipfile.ZIP_DEFLATED) as z:
            for n in OUTPUTS:
                b=(folder/n).read_bytes();checks[n]=hashlib.sha256(b).hexdigest();z.writestr(n,b)
            z.writestr('checksums.json',json.dumps(dict(input_key=key,files=checks),sort_keys=True))
        write(cache,buf.getvalue())
    return s
