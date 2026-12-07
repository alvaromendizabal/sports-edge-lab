"""Apply V15 to the complete source menus captured by the existing FBS collector."""
import argparse
from decimal import Decimal
from datetime import timedelta
from fractions import Fraction
import json
from pathlib import Path
import sys
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT/'tools/fbs/v14'), str(ROOT/'protocols/v15/reference')]
from capture_board import atomic, encode, hash_bytes, now, record, utc
from public_score_lookup import lookup_forecast
from selector import Menu, Observation, Scope, combine, optimistic_rank, select, target_id
from settle_forward import immutable, snapshot, validate_capture, official_score, fetch_market, adjudicate, Source

WINNER = 'FBS_NATIVE_WINNER_SETTLEMENT_NO_PRICE_R1'
PT = ZoneInfo('America/Los_Angeles')

def labels(line, kind):
    if kind == 'total': return line['yes_label'], line['no_label']
    if kind == 'winner': return line['yes_team'], line['no_team']
    return tuple(line[s+'_team']+' '+format(Decimal(Fraction(line[s+'_handicap']).numerator)/Decimal(Fraction(line[s+'_handicap']).denominator),'+f') for s in ('yes','no'))

def price_facts(row, quote_ref, scope, stamp, absent):
    common=dict(scope=scope, as_of=stamp, ticker=row['ticker'])
    yield Observation(**common,labels=labels(row,scope.market),terms_sha256=row['terms_sha256'])
    ranges=row.get('ask_ranges')
    if ranges:
        yield Observation(**common,bounds=(*ranges[0],*ranges[1]),book_sha256=row['envelope_source_sha256'])
    if absent:
        yield Observation(**common,absent_side=True,book_sha256=quote_ref)
    elif all(row.get(s) is not None for s in ('yes_ask','no_ask')):
        yield Observation(**common,asks=(row['yes_ask'],row['no_ask']),book_sha256=quote_ref)
    elif quote_ref and any(row.get(s) is not None for s in ('yes_ask','no_ask')):
        y,n=row.get('yes_ask'),row.get('no_ask')
        yield Observation(**common,bounds=(y or '0',y or '1',n or '0',n or '1'),book_sha256=quote_ref)

def ranked(game,kind,rows,clocks,stamp,ref,roster,absent,preview,event):
    if len({r['ticker'] for r in rows})!=len(rows):raise ValueError('Duplicate native contract in resolved roster')
    rows={r['ticker']:r for r in rows}
    if kind=='winner':
        chosen=[r for r in rows.values() if r['yes_team']==game['home']]
        if len(chosen)!=1:return {'established':dict(status='unresolved native home contract',target_id=WINNER,kind=kind)}
        r=chosen[0];pair=None if r['ticker'] in absent else (r.get('yes_ask'),r.get('no_ask'))
        control=None
        if pair and all(pair):control='YES' if Fraction(pair[0])>Fraction(pair[1]) else 'NO'
        return {'established':dict(**r,kind=kind,target_id=WINNER,status='selected',event_ticker=event,control_side=control,game_id=game['game_id'])}
    scope=Scope('FBS',str(game['game_id']),kind,utc(game['scheduled_start_utc']),utc(clocks['observed_utc']),clocks['sha256'])
    facts={k:list(price_facts(row,ref or row.get('source_sha256'),scope,stamp,k in absent)) for k,row in rows.items()}
    if preview:
        # A live preview has its real clock. Never feed it to the cutoff-only selector.
        offers=[];unknown=[]
        for k,observations in facts.items():
            offer,limits,_=combine(k,observations)
            if offer:offers.append(offer)
            if limits:unknown.append(optimistic_rank(k,limits))
        best=min(offers,key=lambda o:o.rank,default=None)
        sel=[('preview',best,'selected' if best else 'no verified pair observed',
              sorted(x[-1] for x in unknown if best is None or x<best.rank))]
    else:
        menu=Menu(scope,stamp,tuple(rows),bool(roster),tuple(roster))
        selections=select(menu,[f for g in facts.values() for f in g])
        sel=[(key,x.choice,x.status,list(x.blockers)) for key,x in [('certified',selections.certified),('observed',selections.observed)]]
    output={}
    for view,choice,status,blockers in sel:
        t=dict(kind=kind,game_id=game['game_id'],event_ticker=event,status=status,menu_members=len(rows),blockers=blockers,
               target_id=('V15_PREGAME_LATEST_'+kind.upper()+'_MAXIMIN_R1') if preview else target_id(kind,view),evidence_level=view)
        if choice:
            t.update(rows[choice.ticker],ranking_tuple=list(map(str,choice.rank)),d_yes=str(choice.payouts[0]),d_no=str(choice.payouts[1]),control_side=choice.shorter_payout_side)
        output[view]=t
    return output

def bind_team8(tape,targets,mode,out,seal,prior):
    from team8_forward import fixture_law, prediction
    release_path=ROOT/'docs/fbs/v15/research/v160/forward-freeze.json'
    team8_law=fixture_law(release_path.read_bytes(),tape)
    team8={}
    preview=mode=='preview'
    for key,t in targets.items():
        if t.get('status')!='selected' or not team8_law:continue
        old=prior.get('team8_picks',{}).get(key)
        if old and old['target_sha256']==t['target_sha256']:
            if immutable(out,hash_bytes(encode(old)))!=old or immutable(out,old['target_seal'])['targets'][key]!=t:
                raise ValueError('Prior Team8 immutable issue changed')
            team8[key]=old;continue
        issued=now()
        if preview and issued>=utc(tape['scheduled_start_utc']):return {}
        pick=prediction(team8_law,t,mode,issued.isoformat(),seal)
        if pick:
            record(out,pick);team8[key]=pick
    return team8

def issue(game,src,out,mode):
    fb=game.read_bytes(); tape=json.loads(fb);cut=utc(tape['cutoff_utc']);kick=utc(tape['scheduled_start_utc'])
    if kick-cut!=timedelta(seconds=900):raise ValueError('Wrong scheduled decision clock')
    preview=mode=='preview';raw=(src/'latest.json').read_bytes();doc=json.loads(raw)
    if str(doc['game_id'])!=str(tape['game_id']) or utc(doc['cutoff_utc'])!=cut or hash_bytes(fb)!=doc['forecast_sha256']:raise ValueError('Fixture or preissue identity changed')
    if preview and now()>=kick:return None
    if preview:
        if (src/'issues'/(hash_bytes(raw)+'.json')).read_bytes()!=raw:raise ValueError('Immutable preview differs from latest')
        for r in doc['receipts']:immutable(src,r['sha256'],True)
        clock=doc['receipts'][0]
    else:
        if now()<cut:raise ValueError('Cutoff has not arrived')
        checked=snapshot(src)
        if checked!=doc:raise ValueError('Source capture changed during read')
        validate_capture(src,doc)
        prior_clocks=[r for r in doc['schedule_receipts'] if utc(r['observed_utc'])<=cut]
        clock=min(prior_clocks,key=lambda r:r['observed_utc']) if prior_clocks else {'sha256':hash_bytes(fb),'observed_utc':tape['published_lookup_created_utc']}
        # The independently published, pre-cutoff score tape also binds kickoff and fixture.
        if utc(clock['observed_utc'])>=cut:raise ValueError('No original schedule edition at cutoff')
    prior=snapshot(out) if (out/'latest.json').exists() else {}
    targets={};schedule=tape['scheduled_start_utc'];supplements={}
    for k in ('winner','spread','total'):
        absent=set()
        if preview:
            obs=next((r for r in doc['observations'] if r['kind']==k), {})
            if not obs.get('source_sha256'):
                targets[k]=dict(kind=k,status=obs.get('preview_status','missing native market'),availability='unavailable',
                                refresh_error=obs.get('refresh_error'),refresh_attempt_utc=obs.get('refresh_attempt_utc'))
                continue
            stamp=utc(obs['quote_observed_utc']);ref=obs['source_sha256']
            if not utc(tape['score_precommitted_utc']) <= stamp <= utc(doc['issued_utc']) <= now() or utc(doc['issued_utc']) >= kick:
                raise ValueError('Invalid pregame observation or source issue clock')
            if not any(r['sha256']==ref and utc(r['observed_utc'])==stamp and r['url']==obs['source_url'] for r in doc['receipts']):
                raise ValueError('Quote clock differs from the immutable source receipt')
            old=prior.get('targets',{}).get(k,{})
            if (obs.get('availability')=='last known' and prior.get('forecast_sha256')==hash_bytes(fb)
                    and old.get('quote_source_sha256')==ref and old.get('quote_utc') and utc(old['quote_utc'])==stamp):
                targets[k]=old
                continue
            native=immutable(src,ref,True);rows=obs['menu']; originals={m['ticker']:m for m in native['markets']}
            for r in rows:
                m=originals[r['ticker']]
                for s,size in [('yes','yes_ask_size_fp'),('no','yes_bid_size_fp')]:
                    if m.get(size) is not None and Fraction(m[size])==0:absent.add(r['ticker'])
                    val=m.get(s+'_ask_dollars')
                    if r.get(s+'_ask') is None and val is not None and Fraction(val)==1 and m.get(size) is not None and Fraction(m[size])>0:r[s+'_ask']=val
            event=obs.get('event_ticker') or next(iter(originals.values()))['event_ticker'];complete=True
        else:
            from cutoff_repair import repair_cutoff
            rows,event,complete,supplements[k]=repair_cutoff(src,out,doc,tape,k,cut);ref=None;stamp=cut
            if any(utc(r['quote_utc'])!=cut for r in rows):raise ValueError('Quote clock differs from cutoff')
        for view,t in ranked(tape,k,rows,clock,stamp,ref,complete,absent,preview,event).items():
            key=k if view in ('established','preview') else k+'_'+view
            t.update(competition='FBS',quote_utc=stamp.isoformat(),schedule_source_sha256=clock['sha256'])
            if ref or t.get('source_sha256'):t['quote_source_sha256']=ref or t['source_sha256']
            t['target_sha256']=hash_bytes(encode(t));targets[key]=t
    docref=hash_bytes(raw);seal=record(out,dict(game_id=tape['game_id'],targets=targets,source_report_sha256=docref,supplement_receipts=supplements,observed_utc=now().isoformat()))
    picks={}
    for key,t in targets.items():
        if t['status']!='selected':continue
        old=prior.get('picks',{}).get(key)
        if old and old['target_sha256']==t['target_sha256']:
            if immutable(out,hash_bytes(encode(old)))!=old:raise ValueError('Prior issue mismatch')
            picks[key]=old;continue
        pick=lookup_forecast(tape,t);issued=now()
        if preview and issued>=kick:return None
        pick.update(issued_utc=issued.isoformat(),issue_category=('early_quote_preview' if issued<cut else 'latest_pregame_preview') if preview else 'late_pregame_issue' if issued<kick else 'retrospective_replay',target_sha256=t['target_sha256'],target_seal=seal)
        record(out,pick);picks[key]=pick
    from forward_total_challenger import verify_forward_release, challenger_pick
    freeze=(ROOT/'docs/fbs/v15/research/forward-total-freeze.json').read_bytes()
    release=verify_forward_release(freeze,'e0d25016cc1960689e5ceafce35f6940bebafe84','2026-12-07T02:06:51Z',tape['cutoff_utc'])
    if now()<utc(release['published_utc']):raise ValueError('Freeze is not yet effective')
    path=ROOT/'docs/fbs/v15/forward'/str(tape['game_id'])/'challenger-law.json'
    law=json.loads(path.read_bytes()) if path.is_file() else None
    challengers={}
    for key,t in targets.items():
        if t['kind']!='total' or t['status']!='selected':continue
        old=prior.get('challenger_picks',{}).get(key)
        if old and old['target_sha256']==t['target_sha256']:
            if immutable(out,hash_bytes(encode(old)))!=old:raise ValueError('Frozen challenger issue changed')
            challengers[key]=old;continue
        c=challenger_pick(law,dict(t,cutoff_utc=tape['cutoff_utc'],scheduled_start_utc=schedule,home=tape['home'],away=tape['away']))
        ts=now()
        if preview and ts>=kick:return None
        c.update(issued_utc=ts.isoformat(),target_seal=seal,release=release,issue_category=('early_quote_preview' if ts<cut else 'latest_pregame_preview') if preview else 'late_pregame_issue' if ts<kick else 'retrospective_replay')
        record(out,c);challengers[key]=c
    team8=bind_team8(tape,targets,mode,out,seal,prior)
    d=dict(schema='fbs.v15.forward.v1',competition='FBS',game_id=tape['game_id'],home=tape['home'],away=tape['away'],mode=mode,scheduled_start_utc=schedule,cutoff_utc=tape['cutoff_utc'],forecast_sha256=hash_bytes(fb),score_precommitted_utc=tape['score_precommitted_utc'],issued_utc=now().isoformat(),source_report_sha256=docref,targets=targets,picks=picks,challenger_picks=challengers,team8_picks=team8)
    if preview:
        if utc(d['issued_utc'])>=kick:return None
        d['market_refresh']={r['kind']:{key:r[key] for key in ('availability','refresh_attempt_utc','refresh_error') if key in r} for r in doc['observations']}
    d['report_sha256']=record(out,d);atomic(out/'latest.json',encode(d));atomic(out/'README.md',report(d).encode());return d

def report(d):
    lines=['# Navy vs. Army · '+('latest pregame V15 picks' if d['mode']=='preview' else 'V15 cutoff picks'),'',f"Kickoff {utc(d['scheduled_start_utc']).astimezone(PT):%B %d at %I:%M %p %Z}. Decision {utc(d['cutoff_utc']).astimezone(PT):%I:%M %p %Z}. The football score distribution was frozen at {d['score_precommitted_utc']}.",'','| Market | Pick | Model probability | YES / NO asks | Quote time (PT) |','|---|---|---:|---|---|']
    for key,t in d['targets'].items():
        p=d['picks'].get(key,{}); prob=f"{p['pick_probability']:.1%}" if p else '—'
        when=utc(t['quote_utc']).astimezone(PT).strftime('%b %d %I:%M:%S %p') if t.get('quote_utc') else '—'
        freshness=d.get('market_refresh',{}).get(key,{}).get('availability','')
        lines.append(f"| {key.replace('_',' ')} | {p.get('pick',t['status'])} {freshness} | {prob} | {t.get('yes_ask','—')} / {t.get('no_ask','—')} | {when} |")
    for key,p in d.get('challenger_picks',{}).items():
        label=p.get('pick') or d['targets'][key][p['side'].lower()+'_label'];prob=float(Fraction(p['pick_probability_exact']))
        lines.append(f"| {key.replace('_',' ')} · frozen reversal challenger | {label} | {prob:.1%} | {d['targets'][key].get('yes_ask','—')} / {d['targets'][key].get('no_ask','—')} | {utc(d['targets'][key]['quote_utc']).astimezone(PT):%b %d %I:%M:%S %p} |")
    for key,p in d.get('team8_picks',{}).items():
        t=d['targets'][key]
        lines.append(f"| {key.replace('_',' ')} · Team8 | {p['pick']} | {p['pick_probability']:.1%} | {t.get('yes_ask','—')} / {t.get('no_ask','—')} | {utc(p['quote_utc']).astimezone(PT):%b %d %I:%M:%S %p} |")
    lines+=['','Each market uses its own verified native quote clock. A pregame preview retains its observed line and clock. Historical T−15 results are recovered separately.','', '[Decision and receipt hashes](latest.json)','']
    return '\n'.join(lines)

def settle(src,out):
    cap=snapshot(src)
    if cap.get('mode')!='capture':raise ValueError('Settlement requires a cutoff capture')
    if any(t.get('status')=='selected' and utc(t['quote_utc'])!=utc(cap['cutoff_utc']) for t in cap['targets'].values()):raise ValueError('Selection lacks an exact cutoff clock')
    source=Source(out);scores,score_ref=official_score(source,cap); rows={}
    for name,t in cap['targets'].items():
        if t['status']!='selected':continue
        p=cap['picks'][name]
        if immutable(src,p['target_seal'])['targets'][name]!=t or immutable(src,hash_bytes(encode(p)))!=p:raise ValueError('First issue and seal mismatch')
        m,ref=fetch_market(source,t['ticker']);a=adjudicate(cap,t,m,scores,now().isoformat())
        if a['status']=='verified':a.update(correct=p['side']==a['native_result'],control_correct=t['control_side']==a['native_result'] if t.get('control_side') else None)
        if name in cap.get('challenger_picks',{}):
            from forward_total_challenger import settle_challenger
            ch=cap['challenger_picks'][name]
            if immutable(src,hash_bytes(encode(ch)))!=ch or immutable(src,ch['target_seal'])['targets'][name]!=t:raise ValueError('Challenger seal or issue changed')
            a['challenger']=settle_challenger(ch,t,dict(game_id=t['game_id'],target_id=t['target_id'],ticker=t['ticker'],target_sha256=t['target_sha256'],settlement_status=a['status'],result=a.get('native_result')))
        if name in cap.get('team8_picks',{}):
            from team8_forward import grade
            team8=cap['team8_picks'][name]
            if immutable(src,hash_bytes(encode(team8)))!=team8 or immutable(src,team8['target_seal'])['targets'][name]!=t:
                raise ValueError('Team8 immutable issue or target seal mismatch')
            a['team8']=grade(team8,t,dict(a,game_id=t['game_id'],ticker=t['ticker'],target_id=t['target_id'],target_sha256=t['target_sha256']))
        rows[name]=dict(a,market_receipt=ref,target_sha256=t['target_sha256'],issue_category=p['issue_category'])
    d=dict(schema='fbs.v15.settlement.v1',game_id=cap['game_id'],fixture_receipt=score_ref,assessed_utc=now().isoformat(),grades=rows)
    d['report_sha256']=record(out,d);atomic(out/'latest.json',encode(d))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['preview','capture','settlement']);p.add_argument('--source',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--forecast',type=Path)
    a=p.parse_args()
    if a.mode=='settlement':settle(a.source,a.out)
    else:issue(a.forecast,a.source,a.out,a.mode)
