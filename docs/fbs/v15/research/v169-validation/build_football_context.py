"""Reproduce the dated team features. Requires pandas and pyreadr. Supply the directory of the original six verified files."""
import csv
import hashlib
import io
import json
import sys
from collections import defaultdict
from pathlib import Path
import pyreadr
import pandas as pd
def pick(cols,*options):
 names={x.lower():x for x in cols}
 return next((names[v.lower()] for v in options if v.lower() in names),None)
def reduce_plays(df):
 cols=list(df);game=pick(cols,'game_id','gameId');off=pick(cols,'pos_team','offense_play','offense');deff=pick(cols,'def_pos_team','defense_play','defense');yards=pick(cols,'yards_gained','yardsGained','stat_yardage');rt=pick(cols,'rush','rush_attempt','rushAttempt');pt=pick(cols,'pass','pass_attempt','passAttempt');ptype=pick(cols,'play_type','type_text');pid=pick(cols,'id_play','play_id','id')
 if not all((game,off,deff,yards)) or not ((rt and pt) or ptype):raise ValueError('play schema '+str(cols[:45]))
 if rt and pt:
  mask=(pd.to_numeric(df[rt],errors='coerce')==1)|(pd.to_numeric(df[pt],errors='coerce')==1)
 else:
  mask=df[ptype].astype(str).str.match(r'^(rush|rushing|pass |passing |sack|interception|intercepted pass)',case=False,na=False)
 selected=[game,off,deff,yards]+([pid] if pid else [])
 t=df.loc[mask,selected].dropna(subset=[game,off,deff,yards]).copy()
 if pid:t=t.drop_duplicates([game,pid])
 t['_expl']=pd.to_numeric(t[yards],errors='coerce')>=20
 def teams(key):
  a=t.groupby(key,observed=True).agg(plays=(game,'size'),games=(game,'nunique'),explosive=('_expl','sum'))
  return {str(k):{'plays':int(r.plays),'games':int(r.games),'explosive':int(r.explosive)} for k,r in a.iterrows()}
 return dict(eligible_plays=len(t),distinct_games=int(t[game].nunique()),columns=dict(game=game,offense=off,defense=deff,yards=yards,rush=rt,pass_attempt=pt,play_type=ptype),offense=teams(off),defense=teams(deff))

def roster_file(p):
    with p.open(encoding='utf-8',newline='') as f:
        return [(r['athlete_id'],r['team'],r['position']) for r in csv.DictReader(f) if r['athlete_id'] and r['team'] and int(r['season'])==int(p.stem.split('-')[-1])]

def aggregate(old,current):
    oldby=defaultdict(set);previous_qbs=set()
    for pid,team,position in old:
        oldby[pid].add(team)
        if position=='QB': previous_qbs.add((pid,team))
    new=defaultdict(dict)
    for pid,team,pos in current:new[team][pid]=pos
    return {team:dict(athletes=len(ids),retained=sum(team in oldby[pid] for pid in ids),quarterbacks=sum(pos=='QB' for pos in ids.values()),returning_quarterbacks=sum((pid,team) in previous_qbs and pos=='QB' for pid,pos in ids.items()),elsewhere=sum(team not in oldby[pid] and len(oldby[pid])==1 for pid in ids)) for team,ids in new.items()}

def verify(p,expected_git):
    with p.open('rb') as f:
        h=hashlib.sha1(b'blob '+str(p.stat().st_size).encode()+bytes([0]))
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    if h.hexdigest()!=expected_git:raise ValueError('Source bytes differ: '+str(p))

def main(root,context,year):
    data=json.loads(Path(context).read_text())
    for y in (year,):
        ro=data['roster']['editions'][str(y)]
        files=[root/(str(y)+'-roster-'+str(v)+'.csv') for v in (y-1,y)]
        for p,d in zip(files,[ro['prior_roster_blob_sha'],ro['current_roster_blob_sha']]):verify(p,d)
        assert aggregate(*(roster_file(p) for p in files))==ro['teams']
        pl=data['plays']['editions'][str(y)];raw=root/(str(y)+'.rds')
        verify(raw,pl['git_blob_sha'])
        df=next(iter(pyreadr.read_r(str(raw)).values()))
        years=pd.to_numeric(df[pl['source_season_column']],errors='coerce')
        selected=df if (years==y-1).all() else df.loc[years==y-1]
        fresh=reduce_plays(selected)
        assert all(fresh[k]==pl[k] for k in fresh)
        print(y,pl['eligible_plays'],pl['distinct_games'],len(ro['teams']))
if __name__=='__main__':
    if len(sys.argv)==4:
        main(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]))
    else:
        import subprocess
        for year in [2025,2026]:
            subprocess.run([sys.executable,__file__,sys.argv[1],sys.argv[2],str(year)],check=True)
