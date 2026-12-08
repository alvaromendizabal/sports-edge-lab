"""Report same-ticker, opposing named Kalshi sides from cutoff-censored historical menus."""
import csv,gzip,hashlib,io,json
from collections import Counter,defaultdict
from datetime import datetime,timedelta,timezone
from fractions import Fraction
from pathlib import Path
from cutoff_sources import HORIZONS,identity
from cutoff_book import book,load_catalog,encode
from nfl_odds_source import dt,stamp
from season_paid_pairs import selected_pair,KEY_MAP

def save_csv(path,rows):
    collect=list(rows)
    fields=list(dict.fromkeys(k for r in collect for k in r))
    buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=fields);w.writeheader();w.writerows(collect)
    data=buf.getvalue().encode()
    if path.suffix=='.gz':data=gzip.compress(data,mtime=0)
    path.parent.mkdir(parents=True,exist_ok=True);tmp=path.with_suffix(path.suffix+'.pending');tmp.write_bytes(data);tmp.replace(path)

def read_frames(path):
    for p in sorted(path.glob('*/*.json.gz')):
        try:v=json.loads(gzip.decompress(p.read_bytes()))
        except (OSError,ValueError):continue
        if v.get('game_id') and v.get('target_utc') and 'error' in v:yield v

class OnDiskFrames:
    """Group immutable source paths so only one fixture's menus need decoding at a time."""
    def __init__(self,root):
        self.paths=defaultdict(list)
        for p in sorted(Path(root).glob('*/*.json.gz')):
            self.paths[p.name.split('__',1)[0]].append(p)
    def for_game(self,gid):
        for p in self.paths.get(gid,[]):
            v=json.loads(gzip.decompress(p.read_bytes()))
            if v.get('game_id')!=gid:raise ValueError('Cutoff frame filename and fixture identity differ')
            yield v

def index_frames(frames):
    frames_by=defaultdict(list);primary={};known=set()
    for v in frames:
        gid=v['game_id'];t=v.get('snapshot_utc');rec=v.get('receipt') or {}
        if v.get('horizon') in HORIZONS:primary[gid,v['horizon']]=v
        if not t:continue
        key=gid,t,rec.get('raw_sha256'),v.get('native_market'),bool(v.get('native_endpoint')),bool(v.get('signed_production'))
        if key in known:continue
        known.add(key);frames_by[gid].append(v)
    for ff in frames_by.values():ff.sort(key=lambda v:(dt(v['snapshot_utc']),bool(v.get('signed_production')),not bool(v.get('native_pair')),v['receipt'].get('raw_sha256','')),reverse=True)
    return frames_by,primary

def render(fixtures,frames,catalog,scores,settlements,out,now=None,closest=False):
    now=now or datetime.now(timezone.utc);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    file_groups=isinstance(frames,OnDiskFrames)
    frames_by,primary=({}, {}) if file_groups else index_frames(frames)
    allpairs=[];rows=[];cached={}
    for f in fixtures:
        gid=f['game_id'];kick=f.get('scheduled_start_utc');score=scores.get(gid) or {};points=score.get('score') or {}
        if file_groups:
            frames_by,primary=index_frames(frames.for_game(gid))
        cached.clear()
        for h,mins in HORIZONS.items():
            target=dt(kick)-timedelta(minutes=mins) if kick else None
            direct=primary.get((gid,h)) or {};direct_at=direct.get('snapshot_utc','');due=bool(target and target<=now)
            frames_ok=[]
            if due:
                for frame in frames_by.get(gid,[]):
                    clock=dt(frame['snapshot_utc'])
                    if clock>=dt(kick) or not closest and clock>target:continue
                    if frame.get('native_pair'):
                        if not closest and dt(frame['available_utc'])>target:continue
                    else:
                        ev=frame.get('event') or {}
                        if not identity(f,ev):continue
                        old_start=dt(ev['commence_time'])
                        if clock>=old_start or (not closest and abs((old_start-dt(kick)).total_seconds())>480 and clock>old_start-timedelta(minutes=mins)):continue
                    frames_ok.append(frame)
                if closest:
                    frames_ok.sort(key=lambda v:(abs((dt(v['snapshot_utc'])-target).total_seconds()),dt(v['snapshot_utc'])>target,not bool(v.get('signed_production'))))
            for m in ('winner','spread','total'):
                ref=next((v for v in frames_ok if not v.get('native_pair') or v.get('native_market')==m),direct)
                selection={};reported=0;summary=''
                for candidate in frames_ok:
                    if candidate.get('native_pair'):
                        if candidate['native_market']!=m:continue
                        selection={}
                        for v in candidate.get('native_rivals') or [candidate['native_pair']]:
                            if not closest and v.get('available_utc') and dt(v['available_utc'])>target:continue
                            q=dict(v);q['yes_gross']=Fraction(q['yes_gross']);q['no_gross']=Fraction(q['no_gross']);selection[q['ticker']]=q
                        if not selection:continue
                        reported=candidate['reported_tickers'];ref=candidate;break
                    if candidate.get('acquisition')=='league' and m!='winner':
                        # League endpoint supplies featured lines only. Event-level five-market responses supply alternates.
                        continue
                    key=(gid,m,candidate['receipt'].get('raw_sha256'))
                    if key not in cached:cached[key]=book(f,m,candidate,catalog)
                    pairs,count=cached[key]
                    if pairs:
                        selection=pairs;reported=count;ref=candidate;break
                    if candidate is ref:reported=count
                r=ref.get('receipt') or {};event=ref.get('event') or {};books=[b for b in event.get('bookmakers',[]) if b.get('key')=='kalshi']
                legs=[o for b in books for block in b.get('markets',[]) if KEY_MAP.get(block.get('key'))==m for o in block.get('outcomes',[])]
                if not target:summary='Official kickoff pending'
                elif not due:summary='Cutoff pending'
                elif selection:summary='Observed two-sided native pair'
                elif not ref.get('snapshot_utc'):summary=direct.get('error') or 'No authenticated event snapshot by target'
                elif not books:summary='Provider event returned without Kalshi book'
                elif not legs:summary='No Kalshi offers in this market'
                else:summary='No simultaneous opposing named offers on the same native ticker'
                base=dict(game_id=gid,week=f.get('week'),season_type=f.get('season_type'),fixture_status=str(f.get('status','')).upper(),away=f.get('away'),home=f.get('home'),horizon=h,market=m,target_utc=stamp(target) if target else '',official_kickoff_utc=kick,provider_commence_utc=event.get('commence_time',''),kickoff_basis='Earlier pre-flex provider and final official cutoffs both enforced' if event and abs((dt(event['commence_time'])-dt(kick)).total_seconds())>480 else 'Official scheduled kickoff',provider_event_id=event.get('id') or f.get('provider_event_id'),provider_snapshot_utc=ref.get('snapshot_utc',''),direct_target_snapshot_utc=direct_at,source_received_utc=r.get('received_utc',''),source_sha256=r.get('raw_sha256',''),pair_count=int(ref.get('reported_pairs') or len(selection)),reported_tickers=ref.get('reported_tickers') or len({o.get('sid') for o in legs if o.get('sid')}),coverage_status=summary,selection_certification=('Verified original paid menu selection, full-menu count reported in signed ledger' if ref.get('retained_paid_projection') else 'Original native verified pairing; marketwide optimality unproven' if ref.get('native_pair') else 'Observed authenticated provider menu; native marketwide optimality unproven') if selection else '',official_score_sha256=score.get('source_sha256',''),away_score=points.get('away',''),home_score=points.get('home',''),ticker='',yes_label='',no_label='',yes_gross='',no_gross='',lower_payout='',bookmaker_update_utc='',quote_lag_seconds='',snapshot_lag_seconds='',control_side='',terms_sha256='',terms_origin='',score_derived_side='',settled_native_side='',settlement_utc='',settlement_sha256='',source_lane=('Previously archived paid The Odds API / Kalshi historical snapshot' if ref.get('retained_paid_projection') else 'Archived original Kalshi native book' if ref.get('native_pair') else 'paid historical provider snapshot') if r else '')
                if ref.get('native_endpoint'):
                    base['source_lane']='Archived native endpoint'
                    base['selection_certification']='Maximum lower payout among authenticated endpoint pairs; global strike menu unproven'
                if ref.get('source_lane_override'):
                    base['source_lane']=ref['source_lane_override']
                    base['selection_certification']=ref['source_certification_override']
                base['source_interval_minutes']=''
                base['snapshot_signed_offset_seconds']=(dt(ref['snapshot_utc'])-target).total_seconds() if ref.get('snapshot_utc') and target else ''
                base['quote_signed_offset_seconds']=''
                base['original_issue_utc']=''
                base['selection_lane']='closest available pregame' if closest else 'available at or before target'
                records=[]
                for tick,q in selection.items():
                    yes=q['yes_label'];yg,ng=q['yes_gross'],q['no_gross'];native=settlements.get(tick,{})
                    yout=''
                    if points.get('home') is not None and points.get('away') is not None:
                        away,home=points['away'],points['home']
                        if m=='total':delta=away+home-Fraction(yes.split()[-1])
                        else:
                            team=yes.split()[0]
                            if team not in (f['away'],f['home']):raise ValueError('Unmatched graded team')
                            delta=(away-home if team==f['away'] else home-away)+(Fraction(yes.split()[-1]) if m=='spread' else 0)
                        yout='YES' if delta>0 else 'NO' if delta<0 else ''
                    native_side=native.get('result','').upper()
                    if m=='winner' and points and points.get('away')==points.get('home'):native_side=''
                    if yout and native_side and native_side!=yout:raise ValueError('Source result conflict '+tick)
                    x=dict(base,ticker=tick,yes_label=yes,no_label=q['no_label'],yes_gross=str(yg),no_gross=str(ng),lower_payout=str(min(yg,ng)),bookmaker_update_utc=q['clock'],quote_lag_seconds=(target-dt(q['clock'])).total_seconds(),snapshot_lag_seconds=(target-dt(ref['snapshot_utc'])).total_seconds(),control_side='YES' if yg<ng else 'NO',terms_sha256=q['terms_sha256'],terms_origin=q['terms_origin'],score_derived_side=yout,settled_native_side=native_side,settlement_utc=native.get('settlement_ts',''),settlement_sha256=native.get('sha256',''))
                    x['quote_signed_offset_seconds']=(dt(q['clock'])-target).total_seconds()
                    if q.get('source_type'):
                        x['source_lane']=q['source_type']
                        x['source_interval_minutes']=q['source_interval_minutes']
                        x['source_sha256']=q['raw_sha256']
                        x['source_received_utc']=q['receipt_received_utc']
                    records.append(x)
                chosen=selected_pair(selection,m)
                if chosen:base=next(v for v in records if v['ticker']==chosen['ticker'])
                allpairs.extend(records);rows.append(base)
    for h in HORIZONS:save_csv(out/(h+'.csv'),(r for r in rows if r['horizon']==h))
    save_csv(out/'all-pairs.csv.gz',allpairs)
    report=dict(fixtures=len(fixtures),reported_rows=len(rows),all_pairs=len(allpairs),selected=sum(bool(v['ticker']) for v in rows),by_horizon={})
    for h in HORIZONS:
        report['by_horizon'][h]={}
        for pop in ('REG','PRE'):
            zz=[r for r in rows if r['horizon']==h and r['season_type']==pop and r['fixture_status'] in ('FINAL','COMPLETED')]
            report['by_horizon'][h][pop]={m:dict(selected=sum(bool(r['ticker']) for r in zz if r['market']==m),native=sum(bool(r['settled_native_side']) for r in zz if r['market']==m),score=sum(bool(r['score_derived_side']) for r in zz if r['market']==m)) for m in ('winner','spread','total')}
    (out/'capture-counts.json').write_text(json.dumps(report,indent=2)+'\n');return report
