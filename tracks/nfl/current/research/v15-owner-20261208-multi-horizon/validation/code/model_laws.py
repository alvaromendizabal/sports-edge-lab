"""Reprice score laws from eligible, timestamped inputs at an arbitrary signed native strike."""
import hashlib,json,math
from fractions import Fraction
from statistics import mean
from collections import defaultdict
import numpy as np
from cutoff_rank import clock,iso
TEAM={'LAR':'LA','JAC':'JAX','WSH':'WAS','WFT':'WAS','OAK':'LV','SD':'LAC','STL':'LA','LA RAMS':'LA'}
def team(s):return TEAM.get(s,s)
def terms(away,home,m,label):
    if m=='winner':
        a=team(label.strip());assert a in (away,home),(m,label,away,home);return (1 if a==away else -1),0.
    a,sp=label.rsplit(' ',1);strike=float(Fraction(sp))
    if m=='total':assert a in ('Over','Under'),label;return (1 if a=='Over' else -1),strike
    a=team(a);assert a in (away,home),(m,label,away,home);return (1 if a==away else -1),-strike
def distribution(support,pmf,away,home,m,label):
    d,strike=terms(away,home,m,label);x=np.asarray(support);p=np.asarray(pmf)
    if m=='winner':return float(p[d*x>0].sum()/(1-p[x==0].sum()))
    if m=='total':return float(p[x>strike].sum()) if d==1 else float(p[x<strike].sum())
    return float(p[d*x>strike].sum())
def half(x):return abs(2*x)%2==1
def fullrow(p,clock_,name,issue=''):
    if not -1e-10<=p<=1+1e-10:raise ValueError('Invalid probability')
    return dict(p=float(np.clip(p,0,1)),clock=iso(clock_),mode=name,issue=issue)
class Laws:
    def __init__(self,a,additional=()):
        self.a=a;self.fit=a['fit']['model'];self.res=np.array(self.fit['resid']);self.ys={g['game']:dict(g) for g in a['history'] if g.get('ys') is not None}
        for g in additional:
            if g['game'] in self.ys:
                assert self.ys[g['game']]['ys']==g['ys'];continue
            self.ys[g['game']]=g
        self.teams=defaultdict(list);prior=[]
        for g in sorted(self.ys.values(),key=lambda g:(g['kick'],g['game'])):
            if g['season']<2024:continue
            a1,h1=g['ys'];t=max(g['kick']+72*3600,g.get('score_clock',0));away,home=team(g['away']),team(g['home'])
            self.teams[away].append((t,g['kick'],g['season'],a1,h1,home,g['game']))
            self.teams[home].append((t,g['kick'],g['season'],h1,a1,away,g['game']))
            if g['season']==2025:prior.extend((a1,h1))
        self.base=mean(prior);self.cache={};self.points_cache={}
    def recent(self,team_,t,year):return [v for v in self.teams[team_] if v[0]<=t and year-1<=v[2]<=year]
    def score_points(self,g,kick,t):
        key=g,kick,t
        if key in self.points_cache:return self.points_cache[key]
        y=int(g[:4]);away,home=map(team,g.split('_')[-2:]);h=[self.recent(tm,t,y) for tm in (away,home)];ym=max([v[0] for grp in h for v in grp],default=0)
        assert not any(v[6]==g for grp in h for v in grp)
        def rate(a):
            ws=[.5**(i/6)*(1 if z[2]==y else .5) for i,z in enumerate(reversed(a))];scale=4+sum(ws)
            pts=[(4*self.base+sum(w*z[st] for w,z in zip(ws,reversed(a))))/scale for st in (3,4)]
            rest=min(16,(kick-a[-1][1])/86400) if a and a[-1][2]==y else 7.
            return pts+[rest]
        ra,rh=[rate(a) for a in h];bb=self.base
        x=np.array([[ra[0]-bb,rh[1]-bb,ra[2]-rh[2],0.],[rh[0]-bb,ra[1]-bb,rh[2]-ra[2],1.]])
        pts=np.column_stack([np.ones(2),(x-np.asarray(self.fit['mean']))/np.asarray(self.fit['scale'])])@np.asarray(self.fit['beta'])
        # The registered score projection fits one shared output coefficient, returning away and home locations.
        out={'F':(np.asarray(pts).ravel(),ym)};last=[a[-8:] for a in h]
        if min(map(len,last))>=4:
            own=[mean(v[3] for v in a) for a in last];allow=[mean(v[4] for v in a) for a in last]
            raw=[(own[j]+allow[1-j])/2 for j in range(2)];tm=max(v[0] for a in last for v in a);out['R']=(np.array(raw),tm);adj=[];cl=tm
            for grp in last:
                diffs=[]
                for v in grp:
                    opp=self.recent(v[5],min(t,v[1]-7200),v[2])[-8:]
                    if len(opp)<4:break
                    diffs.append(v[3]-mean(x[4] for x in opp));cl=max(cl,max(x[0] for x in opp))
                if len(grp)==len(diffs):adj.append(mean(diffs))
            if len(adj)==2:out['O']=(np.array([(raw[j]+allow[1-j]+adj[j])/2 for j in range(2)]),cl)
        assert all(v[1]<=t for v in out.values());self.points_cache[key]=out;return out
    def forecast(self,r):
        g=r['game_id'];away,home=map(team,g.split('_')[-2:]);m=r['market'];label=r['yes_label'];q=clock(r['quote_utc']);t=min(q,clock(r['target_utc']));kick=clock(r['kickoff_utc']);d,strike=terms(away,home,m,label);out={}
        if m!='winner' and not half(strike):return out # New native integer payoff operators require authenticated treatment of equality.
        for id,(pt,src) in self.score_points(g,kick,min(t,kick-7200)).items():
            arr=np.maximum(0,np.rint(self.res+pt));delta=(arr[:,0]-arr[:,1])*d
            if m=='winner':v=delta[delta!=0]>0
            elif m=='total':v=arr.sum(axis=1)>strike if d==1 else arr.sum(axis=1)<strike
            else:v=delta>strike
            out[id]=fullrow((v.sum()+.5)/(len(v)+1),src,'Reconstructed preceding settled team scores')
        k='total' if m=='total' else 'margin';h=self.a['n202']['targets'][k];nr=h['games'].get(g)
        if nr and m!='winner' and (clock(nr.get('witness_clock') or nr['feature_cutoff_utc'])<=t):
            actual=clock(nr.get('witness_clock') or nr['feature_cutoff_utc'])
            supp=np.array(h['support']);pmf=np.array(nr['pmf'])
            # The original N202 spread calibrates greater-than on away-minus-home first, then reverses if YES is home.
            if m=='spread':
                py=float(pmf[supp>d*strike].sum());py=float(np.clip(py,1e-7,1-1e-7));a,b=h['calibration'];cp=1/(1+math.exp(-a-b*math.log(py/(1-py))));p=cp if d==1 else 1-cp
            else:p=float(np.clip(distribution(supp,pmf,away,home,m,label),1e-7,1-1e-7))
            out['N202']=fullrow(p,actual,'Prior-trained N202 fit; verified source inputs by quote')
            if clock(self.a['n202']['ordinary_prior_selection_utc'])<=t:out['N202selected']=fullrow(p,actual,'Original fit selected by quote; no original contract issue')
        if k=='margin' and self.a.get('n205'):
            h=self.a['n205'];nr=h['games'].get(g)
            if nr and clock(nr['clock'])<=t:
                for id,field in [('Xraw','pmf'),('Xbeta','calibrated')]:out[id]=fullrow(distribution(h['support'],nr[field],away,home,m,label),clock(nr['clock']),'Original N205 XGBoost empirical score law')
        # Row-level clinical history and calendar clocks do not witness every selected
        # feature in the older composite. The acceptance receipt bounds the complete state.
        clinic=self.a.get('n231_witnessed',{});cr=clinic.get('rows',{}).get(g)
        if cr:
            ub=max(clock(v) for v in (clinic['witness'],cr['cutoff_utc'],cr['history_snapshot_utc'],cr['target_schedule_snapshot_utc']) if v)
            if ub<=t:
                head=clinic['targets'][k];py=distribution(head['support'],head['pmfs'][g],away,home,m,label)
                out['N231sealed']=fullrow(py,ub,'Complete N231 state witnessed; no original contract-side issue')
        docs=[f for f in self.a['n231_issues'].get(g+'|'+k,[]) if max(clock(f['issue_utc']),clock(f['feature_utc']))<=t]
        if docs:
            f=max(docs,key=lambda f:clock(f['issue_utc']));u,v=f['support'];supp=np.arange(u,v+1)
            p=distribution(supp,f['pmf'],away,home,m,label);out['N231issued']=fullrow(p,clock(f['feature_utc']),'Original prequote N231 score law',f['issue_utc'])
        return out
