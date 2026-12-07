"""Issue the independently registered team-eight transfer before a future FBS event."""
import json
from collections import Counter
from datetime import datetime, timedelta
from fractions import Fraction
from pathlib import Path
from zoneinfo import ZoneInfo

from v160_science import REGISTRY_SHA, UTC, base_probabilities, build_state, enc, extract, iso, sha, ts, week

def marginal(scores, league):
    if not scores or not league:return None
    source=Counter(scores);source_league=Counter(league);den=(len(scores)+5)*len(league)
    return {str(k):str(Fraction(v*len(league)+5*source_league[k],den)) for k,v in sorted((k,source[k]) for k in set(scores)|set(league))}

def mass_for(g,state):
    h,a=g['home'],g['away'];d=state['teams']
    if len(state['margin'])<24 or h not in d or a not in d:return None
    margins=[x-y for x,y in d[h]]+[y-x for x,y in d[a]];totals=[x+y for team in (h,a) for x,y in d[team]]
    return dict(home_minus_away=marginal(margins,state['margin']),combined_points=marginal(totals,state['total']),winner_home_margin_excluding_zero=marginal([m for m in margins if m],[m for m in state['margin'] if m]))

def reprice(g,t,mass):
    k=t['kind'];pred=t.get('predicate') or 'gt';sign=1
    if k=='total':
        arr=mass['combined_points'];line=Fraction(t['threshold']);yes=t['yes_label'];no=t['no_label']
    else:
        if {t['yes_team'],t['no_team']}!={g['home'],g['away']}:raise ValueError('Forward fixture mismatch')
        sign=1 if t['yes_team']==g['home'] else -1
        if k=='winner':
            arr=mass['winner_home_margin_excluding_zero'];line=Fraction(0);yes=t['yes_team'];no=t['no_team']
        else:
            arr=mass['home_minus_away'];line=-Fraction(t['yes_handicap']);yes=f"{t['yes_team']} {float(Fraction(t['yes_handicap'])):+g}";no=f"{t['no_team']} {float(Fraction(t['no_handicap'])):+g}"
    if pred not in ('gt','ge','gte','greater_or_equal'):raise ValueError('Native relation unsupported')
    if sum(map(Fraction,arr.values()))!=1:raise ValueError('Unnormalized forecast score mass')
    p=sum((Fraction(v) for x,v in arr.items() if (int(x)*sign>line if pred=='gt' else int(x)*sign>=line)),Fraction(0))
    side='YES' if p>Fraction(1,2) else 'NO'
    return dict(kind=k,side=side,pick=yes if side=='YES' else no,probability_yes_exact=str(p),probability_yes=float(p),pick_probability=float(p if side=='YES' else 1-p),ticker=t.get('ticker'),target_id=t.get('target_id'),target_sha256=t.get('target_sha256'),source_quote_utc=t.get('quote_utc'),issue_class='early_quote_preview' if t.get('ticker') else 'pregame_winner_projection')

def issue(members,preserved,future_rows=None,issued_utc=None):
    if preserved is not None:return preserved
    now=datetime.now(UTC) if issued_utc is None else datetime.fromtimestamp(ts(issued_utc),UTC);pac=ZoneInfo('America/Los_Angeles');day=now.astimezone(pac).date()
    _,_,_,games,_,source=extract(members);pre=json.loads(members.get('V15_FORWARD.json',b'{}'));previews={str(pre['game_id']):pre} if pre else {};out=[]
    for gid,report in json.loads(members.get('V160_FORWARD_ISSUES.json',b'{}')).items():
        if not isinstance(report,dict) or str(report.get('game_id'))!=str(gid):raise ValueError('Forward report game identity mismatch')
        existing=previews.get(str(gid))
        if not existing or ts(report['issued_utc'])>=ts(existing['issued_utc']):previews[str(gid)]=report
    for g in list(source.values()) if future_rows is None else future_rows:
        start=g.get('scheduled_start_utc')
        if not start or g.get('status')=='completed' or not g.get('home') or not g.get('away'):continue
        kick=ts(start);kd=datetime.fromtimestamp(kick,pac).date();cutoff=kick-900
        if kd<day or kd>day+timedelta(days=7) or now.timestamp()>=cutoff:continue
        origin=min(week(cutoff),now.timestamp());training=[h for h in games if h[-1]<origin];state=build_state(training,origin);g_id=str(g['game_id']);mass=mass_for(g,state)
        p=previews.get(g_id,{})
        if p and ((p.get('home'),p.get('away'))!=(g['home'],g['away']) or ts(p['scheduled_start_utc'])!=kick or ts(p['cutoff_utc'])!=cutoff):p={}
        if p and ts(p['issued_utc'])>now.timestamp():p={}
        labels={**p.get('targets',{})};labels.setdefault('winner',dict(kind='winner',yes_team=g['home'],no_team=g['away']))
        picks={}
        if mass:
            for k,t in labels.items():
                if t.get('game_id') and str(t['game_id'])!=g_id:raise ValueError('Native quote bound to different fixture')
                if t.get('quote_utc') and ts(t['quote_utc'])>now.timestamp():raise ValueError('Future preview source')
                if t.get('status','selected')!='selected':continue
                picks[k]=reprice(g,t,mass)
                audit=dict(t,home=g['home'],away=g['away'])
                if k=='spread':audit.update(yes_label=picks[k]['pick'] if picks[k]['side']=='YES' else 'spread',no_label='spread')
                expected=base_probabilities(audit,state,g.get('neutral_site'))[0]
                if abs(picks[k]['probability_yes']-expected)>1e-12:raise ValueError('Frozen mass and registered model disagree')
        for k in ('spread','total'):picks.setdefault(k,dict(kind=k,issue_class='conditional_on_native_t15_pair',pick=None))
        out.append(dict(game_id=g_id,home=g['home'],away=g['away'],scheduled_start_utc=iso(kick),cutoff_utc=iso(cutoff),as_of_utc=now.isoformat(),training_frozen_before_utc=iso(origin),latest_eligible_scored_game_utc=iso(max(i[-1] for i in training)) if training else None,history_count=len(training),model_id='v160_team8',model_registration=REGISTRY_SHA,score_mass_sha256=sha(enc(mass)) if mass else None,score_mass=mass,picks=picks,grade_status='forward_ungraded',final_action='Seal authentic T-15 target and reprice frozen mass at its exact native predicate.',origin='registered NCAA/NFL score-tail transfer locally validated in FBS'))
    doc=dict(schema='fbs.v160.forward_issue.1',issued_utc=now.isoformat(),model_id='v160_team8',registration_sha256=REGISTRY_SHA,fixtures=out);doc['body_sha256']=sha(enc(doc));return enc(doc)

if __name__=='__main__':
    import argparse,zipfile
    from v160_science import INPUTS
    a=argparse.ArgumentParser();a.add_argument('archive');a.add_argument('dest');x=a.parse_args();dest=Path(x.dest)
    with zipfile.ZipFile(x.archive) as z:m={n:z.read(n) for n in (*INPUTS,'V15_FORWARD.json')}
    b=issue(m,dest.read_bytes() if dest.exists() else None)
    if not dest.exists():dest.write_bytes(b)
    print([(r['game_id'],{k:v.get('pick') for k,v in r['picks'].items()}) for r in json.loads(b)['fixtures']])
