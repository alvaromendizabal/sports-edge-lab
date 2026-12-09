"""Issue the actual strict one-day and one-hour leader on a dated earlier NFL ticket."""
import argparse,csv,gzip,hashlib,json
from pathlib import Path
from datetime import datetime,timezone
from fractions import Fraction
from collections import defaultdict
import sys
from zipfile import ZipFile
def read(p):
    with (gzip.open if p.suffix=='.gz' else open)(p,'rt',newline='') as src:return list(csv.DictReader(src))
def write(p,rs):
    with open(p,'w',newline='') as target:
        w=csv.DictWriter(target,rs[0]);w.writeheader();w.writerows(rs)
def hx(v):return hashlib.sha256(v).hexdigest()
def prob(a,b):
    x,y=Fraction(a),Fraction(b);return float((1/x)/(1/x+1/y))
def main(args):
    sys.path.insert(0,str(args.owner));sys.path.insert(0,str(args.inputs/'scripts'))
    from cutoff_models import sports_panel
    from cutoff_rank import Panel,iso,clock,freeze
    from model_laws import Laws
    from multicutoff import menu_load,current_law_inputs
    from season_paid_pairs import NAMES,opened_book
    from reviewed_projections import capture
    issued=datetime.now(timezone.utc).isoformat()
    paid=capture(args.capture);events={(NAMES[x['away_team']],NAMES[x['home_team']],clock(x['commence_time'])):(x,r) for x,r in paid.values()}
    legs=read(args.prices);old={}
    if args.previous and args.previous.is_file():old={r['input_identity']:r for r in read(args.previous)}
    rankings={(r['deadline'],r['market']):r for r in read(args.ranking) if r['population']=='strict' and r['rank']=='1'}
    historical=json.loads(gzip.decompress(args.signed.read_bytes()))['rows']
    winner_dates=read(args.winner_coverage)
    assets=json.loads(gzip.decompress((args.inputs/'assets.json.gz').read_bytes()))
    laws=Laws(assets,current_law_inputs(args.inputs/'ledger.csv'))
    output=[];checks=[]
    for h,seconds in [('T-1d',86400),('T-1h',3600)]:
        archive_menus=menu_load(args.inputs/'quotes',h)
        for m in ('winner','spread','total'):
            lead=rankings[h,m];records=[];metadata={}
            for r in historical:
                if (r['population'],r['deadline'],r['market'])!=('strict',h,m):continue
                records.append(dict(r,kickoff_utc=r['official_kickoff_utc'],market_p=prob(r['yes_gross'],r['no_gross']),exact=False,certified=False))
            for l in legs:
                if l['market']!=m:continue
                assert clock(l['quote_utc'])<=clock(l['receipt_utc'])<=clock(issued)<clock(l['kickoff_utc'])-seconds
                game=l['game_id'];wk=int(game.split('_')[1]);native=l['first_ticker'] if l['first_ticker']==l['second_ticker'] else l['first_ticker']+' & '+l['second_ticker']
                control='YES' if Fraction(l['first_gross'])<Fraction(l['second_gross']) else 'NO'
                rec=dict(game_id=game,week=wk,away=l['away'],home=l['home'],kickoff_utc=l['kickoff_utc'],target_utc=iso(clock(l['kickoff_utc'])-seconds),quote_utc=l['quote_utc'],market=m,ticker=native,yes_label=l['first_label'],no_label=l['second_label'],market_p=prob(l['first_gross'],l['second_gross']),control_side=control,settled_native_side='',settlement_utc='',exact=False,certified=False,original_source_model_issue_utc='',original_source_side_issue_utc='')
                records.append(rec);metadata[game]=l
                ev,receipt=events.get((l['away'],l['home'],clock(l['kickoff_utc'])),(None,None))
                current=ev and receipt['body_sha256']==l['source_sha256']
                if current and m in ('spread','total'):
                    pairs=opened_book(dict(away=l['away'],home=l['home'],start=l['kickoff_utc']),m,ev,receipt)['pairs'];assert native in pairs and clock(pairs[native]['clock'])==clock(l['quote_utc'])
                    archive_menus[game,m]=[dict(ticker=t['ticker'],yes_label=t['yes_label'],quote_utc=t['clock'],market_p=prob(t['yes_gross'],t['no_gross'])) for t in pairs.values() if 1/t['yes_gross']+1/t['no_gross']>=1]
                elif m in ('spread','total'):
                    preserved=[r for r in read(args.inputs/'quotes/all-pairs.csv.gz') if r['game_id']==game and r['market']==m and r['ticker']==native and r['source_sha256']==l['source_sha256'] and clock(r['provider_snapshot_utc'])==clock(l['quote_utc'])]
                    assert preserved and int(preserved[0]['pair_count'])==1,(game,m,'missing retained native menu')
                    archive_menus[game,m]=[dict(ticker=native,yes_label=l['first_label'],quote_utc=l['quote_utc'],market_p=rec['market_p'])]
            records.sort(key=lambda r:(int(r['week']),clock(r['kickoff_utc']),r['game_id']))
            pnl=Panel(h,m,records)
            if m=='winner':
                dates=[r for r in winner_dates if r['horizon']==h and r['rule']=='strict']
                pnl.locks=freeze(dates+[r for r in records if r['game_id'] in metadata])
            def choose(name,v,d,origin,features,detail=None,weekly=True,priority=1):
                if name==lead['candidate']:pnl.selected=(v,d,detail(),origin,features)
            pnl.add=choose;sports_panel(pnl,laws,archive_menus,defaultdict(list));votes,direct,details,origin,features=pnl.selected
            matches=0;audited=0;correct=0;shown=[]
            for i,r in enumerate(records):
                gid=r['game_id'];side='YES' if votes[i] else 'NO';detail=details[i]
                if gid not in metadata:
                    audited+=1;matches+=int(side==r['prior_side']);correct+=int(side==r['settled_native_side'])
                    if side!=r['prior_side']:shown.append(gid)
                    continue
                l=metadata[gid];idx='first' if side=='YES' else 'second'
                assert clock(detail['source_utc'])<=clock(r['quote_utc'])
                lock=pnl.locks[int(r['week'])];assert lock<=clock(issued)
                identity=hx(json.dumps([h,lead['candidate'],gid,l['source_sha256'],r['ticker'],r['quote_utc'],side,detail['p_yes'],detail['source_utc'],iso(lock)]).encode())
                previous=old.get(identity)
                if previous:output.append(previous);continue
                output.append(dict(horizon=h,market=m,week=r['week'],game_id=gid,away=r['away'],home=r['home'],policy=lead['candidate'],selection_basis='Current season reviewed accuracy leader',correct=lead['correct'],graded=lead['graded'],kalshi_correct=lead['control_correct'],family=origin,features=features,source_mode=detail['source_mode'],direct=bool(direct[i]),feature_max_utc=detail['source_utc'],freeze_utc=iso(lock),input_identity=identity,source_sha256=l['source_sha256'],contract=r['ticker'],contract_design=l['purchase_design'],yes_label=l['first_label'],no_label=l['second_label'],side=side,pick=l[idx+'_label'],purchased_ticker=l[idx+'_ticker'],purchase_side=l[idx+'_side'],purchase_gross=l[idx+'_gross'],fixed_pick=l['fixed_control'],p_yes=detail['p_yes'],quote_utc=r['quote_utc'],receipt_utc=l['receipt_utc'],issue_utc=issued,target_utc=r['target_utc'],kickoff_utc=r['kickoff_utc'],hours_early=round((clock(r['target_utc'])-clock(issued))/3600,4),status='Published early on current available price; deadline ahead'))
            checks.append(dict(horizon=h,market=m,candidate=lead['candidate'],matched=matches,archived=audited,correct=correct,archive_correct=int(lead['correct']),different=shown))
    dest=args.out;dest.mkdir(exist_ok=True)
    (dest/'preissue-audit.json').write_text(json.dumps(checks,indent=2))
    assert all(r['matched']==r['archived'] and r['correct']==r['archive_correct'] for r in checks),checks
    assert len(output)==len({(r['game_id'],r['horizon'],r['market']) for r in output})==90
    write(dest/'early-reviewed-horizon-picks.csv',output);print(len(output),checks)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ['owner','inputs','capture','prices','ranking','signed','winner_coverage','out','previous']:p.add_argument('--'+k,type=Path,required=k!='previous')
    main(p.parse_args())
