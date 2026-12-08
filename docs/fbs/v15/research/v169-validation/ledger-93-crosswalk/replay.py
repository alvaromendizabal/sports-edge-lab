"""Run the three FBS receiving studies frozen at ledger entry 93; no fitted parameters."""
import argparse,ast,base64,csv,gzip,hashlib,io,json,math,sys,types
from collections import Counter,defaultdict
from datetime import timedelta
from fractions import Fraction as F
from pathlib import Path
from zipfile import ZipFile
import numpy as np

def enc(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':')).encode()
def sha(x):return hashlib.sha256(x).hexdigest()
def show(x):return 'YES' if x else 'NO'
def iso(t):return t.strftime('%Y-%m-%dT%H:%M:%SZ')
def stat(arr):return sum(arr,F(0))/len(arr)
def fraction(x):return F(str(x))

def family_votes(m,archive,cohorts):
    # Use the archive's own admitted input byte and binding implementation.
    from contract_bindings import bind,full_matrix
    src=ast.parse(archive.read('retained_portfolios.py'))
    item=next(n for n in src.body if isinstance(n,ast.FunctionDef) and n.name=='matrix')
    mod=types.ModuleType('retained_portfolios');mod.__dict__.update(np=np,json=json,gzip=gzip,base64=base64)
    exec(compile(ast.Module(body=[item],type_ignores=[]),'retained_portfolios.py','exec'),mod.__dict__)
    sys.modules['retained_portfolios']=mod
    index=gzip.decompress(archive.read('contract-bindings.json.gz'));assert sha(archive.read('contract-bindings.json.gz'))=='8537e0bcf4f8e62d38d4744023016fccffdf72b730b7f97b90798105f589207f'
    co,binding,_=bind(m,json.loads(index));binary=archive.read('evidence/validated-panels.zip');assert sha(binary)=='535e8e2c9400833bcbbc50e882156930daa133d596869e5ea7760ec374863645'
    z=ZipFile(io.BytesIO(binary));orig=json.loads(z.read('target-rows.json'));calls={};sizes={}
    for k,l in cohorts:
        ids,fm,data=full_matrix(z,orig,co,binding,k,l);pred,direct,rows=data['2026']
        raw=np.array([x.endswith('/raw') for x in ids]);fams=sorted(set(fm[raw]));counts=[]
        for f in fams:
            sub=raw & (fm==f);active=direct[sub].sum(axis=0);yes=(pred[sub].astype(bool)&direct[sub]).sum(axis=0)
            counts.append((yes,active))
        for j,r in enumerate(rows):
            ballot=[F(int(y[j]),int(n[j])) for y,n in counts if n[j]]
            val=stat(ballot) if ballot else F(1,2)
            calls[r[0]]=(show(val>F(1,2)),val!=F(1,2),len(ballot))
        sizes[k+'/'+l]={'raw_candidates':int(raw.sum()),'families':fams}
    return calls,sizes

def history(edition,fs,latest,freeze,utc):
    out=[]
    if not edition:return out
    for r in edition['rows']:
        gid=str(r.get('game_id',r.get('id',r.get('gameId',''))));g=fs.get(gid)
        if not g or gid not in latest or r.get('season_type')!='regular':continue
        # cfbfastR schedules record final by ID, terminal status, and both scores.
        status=r.get('status_type_completed',r.get('completed',r.get('status','')))
        if str(status).lower() not in ('true','final','completed','status_final','1'):continue
        hs=r.get('home_score',r.get('home_points'));aw=r.get('away_score',r.get('away_points'))
        if hs in ('','NA',None) or aw in ('','NA',None):continue
        h,a=int(float(hs)),int(float(aw))
        if (h,a)!=(int(g['home_score']),int(g['away_score'])):continue
        mature=max(utc(g['scheduled_start_utc'])+timedelta(hours=48),latest[gid])
        if mature>=freeze:continue
        out.append((mature,gid,g['home'],g['away'],h,a,r.get('neutral_site','')))
    return sorted(out)

def score(target,h,a):
    k=target['kind']
    if k=='total':return h+a-fraction(target['threshold'])
    orient=1 if target.get('yes_team')==target['home'] else -1
    return orient*(h-a)+(fraction(target['yes_handicap']) if k=='spread' else 0)

def shrink5(history,home,away,neutral):
    if not history:return None
    league=stat([F(n) for r in history for n in r[4:6]])
    def profile(team):
        seq=[(r[4],r[5]) if r[2]==team else (r[5],r[4]) for r in history if team in r[2:4]]
        return tuple((sum(x[i] for x in seq)+5*league)/(len(seq)+5) for i in (0,1))
    h=profile(home);a=profile(away)
    venue=[r for r in history if r[6]=='FALSE']
    advantage=F(sum(r[4]-r[5] for r in venue),len(venue)+10) if neutral=='FALSE' else F(0)
    return ((h[0]+a[1]+advantage)/2,(a[0]+h[1]-advantage)/2)

def run(z,path167,path158,vintages):
    import importlib
    from replay_helpers import load,utc
    from observed168 import load_laws
    m={k:z.read(k) for k in ['targets.jsonl','settlements.jsonl','VALIDATION_PICKS.csv.gz','V15_SCHEDULE.json']}
    tg,settles=load(m);all_rows={r['game_id']:r for r in json.loads(m['V15_SCHEDULE.json'])['rows'] if str(r['season'])=='2026' and r['status']=='completed'};assert len(all_rows)==901
    latest={}
    for s in settles.values():
        if str(s['season'])=='2026' and s['settlement_status']=='verified' and s['settlement_ts']:
            dt=utc(s['settlement_ts']);gid=s['game_id'];latest[gid]=max(latest.get(gid,dt),dt)
    targets=[v for h,v in tg.items() if v['season']=='2026' and h in settles and settles[h]['settlement_status']=='verified' and settles[h]['result'] in ('YES','NO')]
    cohorts=sorted({(r['kind'],r['evidence_level']) for r in targets});calls,roster=family_votes(m,ZipFile(path167),cohorts)
    grade,index,ident,pre,law_sha=load_laws(path158);law_by_game={};history_by_week={};vintage_use={}
    rows=[];models=('ridge2016','ridge2020','trees2020')
    def issue(t,name,side,direct,support):
        rows.append(dict(game_id=t['game_id'],market=t['kind'],panel=t['evidence_level'],target_sha256=t['target_sha256'],ticker=t['ticker'],week=iso(t['week']),policy=name,side=side if direct else t['control_side'],direct=int(direct),support=support,control=t['control_side']))
    for t in sorted(targets,key=lambda t:(t['stamp'],t['target_sha256'])):
        g=all_rows[t['game_id']];cut=t['stamp'];wk=t['week'];gid=g['game_id'];kind=t['kind'];h=t['target_sha256'];e=vintages.get(iso(wk))
        if wk not in history_by_week:
            hist=history(e,all_rows,latest,wk,utc);history_by_week[wk]=hist;vintage_use[iso(wk)]=dict(commit=e['commit'] if e else '',source_utc=e['published_utc'] if e else '',eligible_finals=len(hist),last_maturity=iso(max(x[0] for x in hist)) if hist else '',sha256=e['sha256'] if e else '')
        hist=history_by_week[wk]
        fam,ok,n=calls[h];issue(t,'ncaa_fractional_family_archive_vote',fam,ok,n)
        if (gid,cut) not in law_by_game:
            ktime=utc(t['scheduled_start_utc']).timestamp()
            laws=grade.forecast_rows(dict(g,scheduled_start_utc=t['scheduled_start_utc']),ident,{gid:[r for r in index.get(gid,[]) if r[4]==ktime]},pre,cut.timestamp())
            law_by_game[gid,cut]={r['model']:r for r in laws}
        ls=law_by_game[gid,cut];valid=all(k in ls for k in models)
        if valid:
            p=stat([fraction(grade.probability(t,ls[k],'local')[0]) for k in models])
            tie=(kind!='winner' or t['yes_team']==t['home'])
            mix=show(p>F(1,2) or (p==F(1,2) and tie))
            hscore=stat([fraction(ls[k]['h']) for k in models]);ascore=stat([fraction(ls[k]['a']) for k in models])
            point=score(t,hscore,ascore)
        else:mix=t['control_side'];point=0
        issue(t,'ncaa_saved_point_two_point_gate',mix,valid and abs(point)>2,int(valid))
        neutral=next((r['neutral_site'] for r in e['rows'] if r['game_id']==gid),'') if e else ''
        shrink=shrink5(hist,g['home'],g['away'],neutral)
        if shrink is None:agree=False
        else:
            gap=score(t,*shrink);ref=show(gap>0 or (gap==0 and kind=='winner' and t['yes_team']==t['home']))
            agree=valid and mix==ref
        issue(t,'ncaa_mix_agrees_earlier_score5',mix,agree,len(hist))
        if kind=='total':
            line=fraction(t['threshold']);eq=t.get('predicate') in ('ge','gte','greater_or_equal')
            def over(r):return int((r[4]+r[5]>=line) if eq else (r[4]+r[5]>line))
            team=[[r for r in hist if name in r[2:4]][-8:] for name in (g['home'],g['away'])]
            admissible=len(hist)>=24 and all(team)
            base=F(sum(map(over,hist)),len(hist)) if admissible else F(0)
            for strength in (2,5,10):
                p=stat([(sum(map(over,records))+strength*base)/(len(records)+strength) for records in team]) if admissible else F(0)
                issue(t,'nfl_weekly_team_totals_'+str(strength),show(p>F(1,2)),bool(admissible),len(hist))
    seal=sha(enc(rows));cc=defaultdict(Counter)
    for row in rows:
        ans=settles[row['target_sha256']]['result'];key=(row['market'],row['panel'],row['policy']);c=cc[key];correct=row['side']==ans;market=row['control']==ans
        for label,v in [('graded',1),('model',correct),('kalshi',market),('direct',row['direct']),('direct_correct',correct*row['direct']),('direct_kalshi',market*row['direct']),('fallback',1-row['direct']),('model_only',correct and not market),('kalshi_only',market and not correct)]:c[label]+=v
        row['result']=ans
    cards=[dict(market=k[0],panel=k[1],policy=k[2],**v) for k,v in sorted(cc.items())]
    return rows,dict(validation_only=True,base_refits=0,prospective_grades=0,seal_before_grade_sha256=seal,graded_decision_sha256=sha(enc(rows)),decision_count=len(rows),scorecards=cards,raw_family_roster=roster,history_by_week=vintage_use,law_sha256=law_sha)

if __name__=='__main__':
    args=argparse.ArgumentParser()
    for field in ('return_zip','release_167','release_168','release_158','vintages'):args.add_argument(field)
    a=args.parse_args();sys.path.extend([a.release_167,a.release_168]);v=json.loads(Path(a.vintages).read_text())
    rr,res=run(ZipFile(a.return_zip),a.release_167,a.release_158,v)
    res['inputs_sha256']={Path(p).name:sha(Path(p).read_bytes()) for p in (a.return_zip,a.release_167,a.release_168,a.release_158)}
    Path('results.json').write_bytes(enc(res)+b'\n')
    stream=io.StringIO();w=csv.DictWriter(stream,fieldnames=list(rr[0]));w.writeheader();w.writerows(rr)
    Path('decisions.csv.gz').write_bytes(gzip.compress(stream.getvalue().encode(),mtime=0))
    print(json.dumps(res['scorecards'],indent=2))
