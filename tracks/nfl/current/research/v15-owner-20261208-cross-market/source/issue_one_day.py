"""Issue the closest-to-one-day reviewed spread policy on the latest verified current ticket."""
import argparse,csv,hashlib,json
from datetime import datetime,timezone
from pathlib import Path
from cross_market_scores import CONFIG,Study,load,name,price,ts,utc,write
def issue(history,prices,comparison,output,issue_utc):
    candidates=list(csv.DictReader(Path(comparison).open()));leader=next(r for r in candidates if (r['population'],r['deadline'],r['market'])==('nearest','T-1d','spread'))
    assert int(leader['challenger_correct'])>int(leader['prior_correct'])
    idx=[name(c) for c in CONFIG].index(leader['challenger']);assert CONFIG[idx][1]=='none'
    all_prices=list(csv.DictReader(Path(prices).open()));targets=[r for r in all_prices if r['market']=='spread']
    model=Study(load(Path(history)),[]);prior={};p=Path(output)
    if p.is_file():prior={r['identity']:r for r in csv.DictReader(p.open())}
    issues=[]
    for r in targets:
        gid=r['game_id'];week=int(gid.split('_')[1]);kick=ts(r['kickoff_utc']);q=ts(r['quote_utc'])
        assert q<=ts(r['receipt_utc'])<=ts(issue_utc)<kick
        assert r['first_ticker']==r['second_ticker'] and (r['first_side'],r['second_side'])==('YES','NO') and len(r['source_sha256'])==64
        accepted=[s for s in all_prices if int(s['game_id'].split('_')[1])==week]
        lock=min([ts(s['kickoff_utc'])-86400 for s in accepted]+[ts(s['quote_utc']) for s in accepted])
        rr=dict(game_id=gid,market='spread',week=week,away=r['away'],home=r['home'],official_kickoff_utc=r['kickoff_utc'],ticker=r['first_ticker'],yes_label=r['first_label'],no_label=r['second_label'],yes_gross=r['first_gross'],no_gross=r['second_gross'],quote_utc=r['quote_utc'])
        votes,probs,anchors,latest=model.predict(rr,lock)
        assert not anchors and latest<lock
        side='YES' if votes[idx] else 'NO';pick=r['first_label' if side=='YES' else 'second_label']
        identity=hashlib.sha256(json.dumps([gid,leader['challenger'],rr['ticker'],r['source_sha256'],side,round(float(probs[idx]),10),utc(lock),utc(latest)],separators=(',',':')).encode()).hexdigest()
        stamp=prior.get(identity,{}).get('issue_utc',issue_utc)
        issues.append(dict(identity=identity,game_id=gid,week=week,market='spread',policy=leader['challenger'],validated_correct=leader['challenger_correct'],validated_graded=leader['graded'],control_correct=leader['control_correct'],quote_utc=r['quote_utc'],book_receipt_utc=r['receipt_utc'],target_utc=utc(kick-86400),issue_utc=stamp,kickoff_utc=r['kickoff_utc'],seconds_quote_from_one_day=int(q-kick+86400),seconds_issue_from_one_day=int(ts(stamp)-kick+86400),source_sha256=r['source_sha256'],weekly_lock_utc=utc(lock),latest_score_utc=utc(latest),purchased_ticker=rr['ticker'],purchased_side=side,pick=pick,p_yes=round(float(probs[idx]),10),gross=r['first_gross' if side=='YES' else 'second_gross'],control_side='YES' if price(rr)>.5 else 'NO',prior_main_pick=r['pick'],status='Early latest-available pregame issue' if ts(stamp)<kick-86400 else 'Issued on latest pregame ticket',official_one_day_quote_selected=False))
    write(p,issues);return issues
if __name__=='__main__':
    a=argparse.ArgumentParser()
    for f in ('history','prices','comparison','output'):a.add_argument('--'+f,required=True)
    a.add_argument('--issue-utc');x=a.parse_args();v=issue(x.history,x.prices,x.comparison,x.output,x.issue_utc or datetime.now(timezone.utc).isoformat());print(len(v),'issues',v[0]['issue_utc'])
