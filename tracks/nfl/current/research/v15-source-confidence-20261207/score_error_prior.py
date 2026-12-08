"""Project team scoring errors learned from paired market prices and a sealed season of NFL points."""
import csv
import gzip
import io
import json
import math
from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path

from menu_consensus import GRADED, interval, read, sha, stamp, write
from source_confidence import compressed_scores
from weekly_experts import week_clocks

REGISTER="444609026ea73a37c7c19ae8fd1d86f5a04e4a29"
GRID=tuple(product((2,8,24),(False,True),(True,False),(.5,1.,2.)))
PRIMARY=GRID.index((8,True,False,1.))
SCALE={"spread":8,"total":7}


def line_terms(bundle,public):
    anchors={}
    def add(game,market,ticker,yes,no):
        if not yes or not no or market not in SCALE or not ticker:
            return
        a,x=yes.split();b,y=no.split()
        if market=="spread":
            if {a,b}!=set(game.split("_")[-2:]) or Fraction(x)!=-Fraction(y):raise ValueError("Invalid signed spread")
            anchor=(a,-Fraction(x))
        else:
            if (a.lower(),b.lower())!=("over","under") or Fraction(x)!=Fraction(y):raise ValueError("Invalid total")
            anchor=("Over",Fraction(x))
        if anchors.setdefault((game,market,ticker),anchor)!=anchor:raise ValueError("Conflicting signed line")
    data=bundle.read("cross-terms.csv.gz")
    for r in csv.DictReader(io.StringIO(gzip.decompress(data).decode())):
        add(r["game_id"],r["market"],r["ticker"],r["yes_label"],r["no_label"])
    for r in json.loads(gzip.decompress(bundle.read("historical-native-recovered.json.gz")))["rows"]:
        if r['market'] not in SCALE or not r.get("terms"):continue
        t=json.loads(r["terms"]);assert t['ticker']==r['ticker']
        if r['market']=='total':
            yl='Over '+t['total_threshold'];nl='Under '+t['total_threshold']
            assert (t['yes_side'],t['no_side'])==('OVER','UNDER')
        else:
            yl=t['yes_team']+' '+t['yes_handicap'];nl=t['no_team']+' '+t['no_handicap']
        add(r['game_id'],r['market'],r['ticker'],yl,nl)
    for r in read(public/'season-targets.csv')+read(public/'asof-t15-ledger.csv'):
        add(r['game_id'],r['market'],r['ticker'],r['yes_label'],r['no_label'])
    return anchors


def ratio(row):
    yes,no=(1/Fraction(row[k]) for k in ("yes_gross","no_gross"))
    if not 0<yes<=1 or not 0<no<=1 or yes+no<1 or (yes>no)!=(row['control_side']=='YES'):
        raise ValueError("Invalid archived purchase pair")
    return math.log(float(yes/no))


def histories(ledger,bundle,terms):
    buf=bundle.read("prior-nfl-scores.json.gz")
    dataset=json.loads(gzip.decompress(buf))
    official={r['game']:r for r in dataset['games'] if r['season']==2025}
    panel=defaultdict(dict)
    for r in ledger:
        if r['season']=='2025' and r['status'] in GRADED and r['market'] in SCALE:
            if r['market'] in panel[r['game_id']]:raise ValueError('Duplicate native target')
            panel[r['game_id']][r['market']]=r
    points=[];training=[]
    for g,markets in sorted(panel.items()):
        if set(markets)!=set(SCALE) or g not in official:continue
        info=official[g];away,home=g.split('_')[-2:];assert (away,home)==(info['away'],info['home'])
        centers={}
        for m,r in markets.items():
            key=(g,m,r['ticker'])
            if key not in terms:break
            side,line=terms[key];mu=float(line)+SCALE[m]*ratio(r)
            centers[m]=mu if m=='total' or side==home else -mu
        if set(centers)!=set(SCALE):continue
        a,h=info['ys'];mean_a=(centers['total']-centers['spread'])/2;mean_h=(centers['total']+centers['spread'])/2
        points.extend([(away,home,a-mean_a),(home,away,h-mean_h)])
        training.append(g)
    if not points:raise ValueError('Missing paired preseason point errors')
    return stamp(dataset['origin']['published_utc']),points,training,sha(buf)


def effects(points,shrink,clip,center):
    errors=[max(-14.,min(14.,v)) if clip else v for _,_,v in points]
    baseline=sum(errors)/len(errors) if center else 0.
    attack=defaultdict(float);defense=defaultdict(float);count=defaultdict(int)
    for (team,opp,_),v in zip(points,errors):
        attack[team]+=v-baseline;defense[opp]+=v-baseline;count[team]+=1
    return {t:(attack[t]/(n+shrink),defense[t]/(n+shrink)) for t,n in count.items()}


def run(public,bundle,out=None):
    public=Path(public);out=Path(out) if out is not None else public;out.mkdir(exist_ok=True,parents=True)
    ledger=read(public/'asof-t15-ledger.csv');clocks=week_clocks(ledger);terms=line_terms(bundle,public)
    origin,points,training,digest=histories(ledger,bundle,terms)
    cache={(sh,c,z):effects(points,sh,c,z) for sh,c,z,_ in GRID}
    cards=[];pick_rows=[];frozen=[]
    for m in SCALE:
        rows=sorted([r for r in ledger if r['season']=='2026' and r['market']==m and r['status'] in GRADED],key=lambda r:(stamp(r['cutoff_utc']),r['game_id']))
        if len({r['game_id'] for r in rows})!=len(rows):raise ValueError('Duplicate game')
        masks=[]
        for r in rows:
            w=int(r['week']);assert stamp(r['provider_snapshot_utc'])<=stamp(r['cutoff_utc'])<stamp(r['settlement_utc'])
            base=ratio(r);key=(r['game_id'],m,r['ticker']);a,h=r['game_id'].split('_')[-2:];ctl=r['control_side']
            p=[]
            for sh,c,z,mult in GRID:
                eff=cache[sh,c,z]
                if key not in terms or origin>=clocks[w] or h not in eff or a not in eff:
                    p.append(ctl);continue
                aerr=(eff[a][0]+eff[h][1])/2;herr=(eff[h][0]+eff[a][1])/2
                delta=aerr+herr if m=='total' else (herr-aerr)*(1 if terms[key][0]==h else -1)
                log_odds=base+mult*delta/SCALE[m]
                p.append(ctl if abs(log_odds)<1e-12 else 'YES' if log_odds>0 else 'NO')
            masks.append(p)
        order=[PRIMARY]+[i for i in range(len(GRID)) if i!=PRIMARY]
        for week,lock in sorted(clocks.items()):
            past=[i for i,r in enumerate(rows) if int(r['week'])<week and stamp(r['settlement_utc'])<lock]
            group=[i for i,r in enumerate(rows) if int(r['week'])==week]
            j=max(order,key=lambda k:sum(masks[i][k]==rows[i]['settled_native_side'] for i in past)) if len(past)>=32 else PRIMARY
            frozen.append(dict(market=m,week=week,freeze_utc=lock.isoformat(),prior_settled_2026=len(past),latest_prior_settlement_utc=max((rows[i]['settlement_utc'] for i in past),default=''),held=len(group),choice=j))
            for i in group:masks[i].append(masks[i][j])
        for j in range(len(GRID)+1):
            spec=GRID[j] if j<len(GRID) else ('','','','')
            for i,r in enumerate(rows):
                pick_rows.append(dict(game_id=r['game_id'],market=m,ticker=r['ticker'],setting=j,week=r['week'],quote_utc=r['provider_snapshot_utc'],cutoff_utc=r['cutoff_utc'],freeze_utc=clocks[int(r['week'])].isoformat(),pick=masks[i][j],control=r['control_side'],result=r['settled_native_side'],settlement_utc=r['settlement_utc']))
            for pop in ('observed','certified'):
                inds=[i for i,r in enumerate(rows) if pop=='observed' or r['native_marketwide_certified']=='True']
                pairs=[dict(week=int(rows[i]['week']),model_correct=int(masks[i][j]==rows[i]['settled_native_side']),control_correct=int(rows[i]['control_side']==rows[i]['settled_native_side'])) for i in inds]
                n=len(pairs);a=sum(r['model_correct'] for r in pairs);l,u,dl,du=interval(pairs)
                cards.append(dict(season=2026,market=m,population=pop,setting=j,role='Earlier-settled selector' if j==len(GRID) else 'Prespecified primary' if j==PRIMARY else 'Sensitivity',
                     prior_weight=spec[0],winsorized=spec[1],centered=spec[2],multiplier=spec[3],correct=a,graded=n,matched_kalshi_correct=sum(r['control_correct'] for r in pairs),accuracy=round(a/n,8),wilson_low=l,wilson_high=u,paired_week_low=dl,paired_week_high=du))
    write(out/'point-residual-scores.csv',cards);write(out/'point-residual-freezes.csv',frozen);compressed_scores(out/'point-residual-held.csv.gz',pick_rows)
    report=dict(registration=REGISTER,preseason_archive_sha256=digest,preseason_final_scores_published_utc=origin.isoformat(),training_paired_2025_games=len(training),teams=len({t for t,_,_ in points}),scorecards=len(cards),
                held_rows=len(pick_rows),weekly_freezes=len(frozen),eligible_2025_training_fixtures=training,added_2026_score_training_cases=0,
                outputs={f:sha((out/f).read_bytes()) for f in ('point-residual-scores.csv','point-residual-freezes.csv','point-residual-held.csv.gz')})
    (out/'point-residual-receipt.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    return report
