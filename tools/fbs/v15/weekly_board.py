"""Refresh the live seven-day schedule without rewriting an owner's verified season bundle."""
import csv
import hashlib
import io
import json
from datetime import datetime,timedelta,timezone
from pathlib import Path
from zoneinfo import ZoneInfo
from forward import ROOT,utc,atomic
from settle_forward import snapshot

def latest_market(reports, kind, kickoff, now, final):
    """Use each market's actual observation time. An official final uses cutoff evidence only."""
    options = []
    for report in reports:
        preview = report['mode'] in ('preview', 'latest_pregame')
        if preview and final:
            continue
        if utc(report['issued_utc']) > now or preview and utc(report['issued_utc']) >= kickoff:
            continue
        keys = [kind] if preview or kind == 'winner' else [kind+'_certified', kind+'_observed']
        for key in keys:
            target = report.get('targets', {}).get(key, {})
            observed = target.get('quote_utc')
            if not observed:
                continue
            clock = utc(observed)
            if clock > now or clock >= kickoff:
                continue
            # A new full native preview can prove an earlier offer has disappeared.
            # Among historical views of one clock, prefer a certified selection.
            pick = report.get('picks', {}).get(key, {})
            options.append(((clock, bool(pick), key.endswith('_certified'), not preview), report, key))
    if options:
        _, report, key = max(options, key=lambda item: item[0])
        return report, key
    if not final:
        for report in reports:
            if report['mode'] in ('preview', 'latest_pregame') and utc(report['issued_utc'])<=now and kind in report.get('targets', {}):
                return report, kind
    return {}, kind


def production_issues(current):
    name = 'latest-pregame-models.json'
    path, receipt = current/name, current/'sync-receipt.json'
    if not path.is_file() or not receipt.is_file():
        return {}
    expected = json.loads(receipt.read_bytes()).get('files', {}).get(name)
    if not expected:
        return {}
    body = path.read_bytes()
    if expected != {'sha256': hashlib.sha256(body).hexdigest(), 'bytes': len(body)}:
        raise ValueError('Published production issues differ from the verified return')
    return json.loads(body)


def refresh(folder,season,now):
    day=now.astimezone(ZoneInfo('America/Los_Angeles')).date()
    rows=[];lines=['# FBS picks · today and the next seven days','','[Latest verified production owner and full season picks](../owner-runs/README.md)', '', f'Updated {now.isoformat()}. All deadlines use Pacific time.','','| Date | Game | Market | Primary pick | Model probability | Buy ask | Quote (PT) | Issued (PT) | Team8 pick | T−15 (PT) | Status |','|---|---|---|---|---:|---:|---|---|---|---|---|']
    with season.open() as f:fixtures=list(csv.DictReader(f))
    production = production_issues(season.parent)
    for i in range(8):
        date=day+timedelta(days=i);count=0
        for game in fixtures:
            start=game['scheduled_start_utc'];datept=(utc(start).astimezone(ZoneInfo('America/Los_Angeles')).date().isoformat() if start else game.get('date_pt'))
            if datept!=date.isoformat():continue
            count+=1;gid=game['game_id'];reports=[]
            owner=production.get(gid)
            if (owner and start and str(owner['game_id'])==gid and owner['competition']=='FBS' and
                (owner['home'],owner['away'])==(game['home'],game['away']) and utc(owner['scheduled_start_utc'])==utc(start)):
                reports.append(dict(owner,issue_origin='production-owner'))
            for mode in ('capture','preview','owner-preview','qualification-preview'):
                base=folder/gid/mode
                if not (base/'latest.json').is_file():continue
                cand=snapshot(base)
                if (start and str(cand['game_id'])==gid and cand['competition']=='FBS' and
                    (cand['home'],cand['away'])==(game['home'],game['away']) and
                    utc(cand['scheduled_start_utc'])==utc(start)):
                    reports.append(dict(cand, issue_origin=mode))
            cut=game.get('cutoff_utc');c=utc(cut).astimezone(ZoneInfo('America/Los_Angeles')).strftime('%I:%M %p %Z') if cut else 'TBD'
            for kind in ('winner','spread','total'):
                d,key=latest_market(reports,kind,utc(start),now,game.get('status') in ('completed','final')) if start else ({},kind)
                t=d.get('targets',{}).get(key,{});p=d.get('picks',{}).get(key,{});ch=d.get('challenger_picks',{}).get(key,{})
                status=p.get('issue_category') or t.get('status') or 'awaiting forecast and verified market'
                freshness=d.get('market_refresh',{}).get(kind,{})
                if freshness.get('availability')=='last known':
                    age=max(0,int((now-utc(t['quote_utc'])).total_seconds()))
                    status=f"last known ({age//60} min old); {freshness.get('refresh_error','refresh unavailable')}"
                elif freshness.get('refresh_error'):
                    status=freshness['refresh_error']
                if d.get('issue_origin') == 'qualification-preview':
                    status += ' · owner package qualification'
                settlement=folder/gid/'settlement';grade=''
                if d.get('mode')=='capture' and (settlement/'latest.json').exists():
                    result=snapshot(settlement).get('grades',{}).get(key,{})
                    if result.get('target_sha256')==t.get('target_sha256'):grade=result.get('native_result','')
                team8=d.get('team8_picks',{}).get(key,{})
                price=t.get((p.get('side') or '').lower()+'_ask')
                def pacific_clock(stamp):
                    return utc(stamp).astimezone(ZoneInfo('America/Los_Angeles')).strftime('%b %d %I:%M:%S %p') if stamp else '—'
                row=dict(competition='FBS',game_id=gid,date_pt=datept,away=game['away'],home=game['home'],kind=kind,cutoff_utc=cut,cutoff_pt=c,issue_category=status,issued_utc=p.get('issued_utc'),quote_utc=t.get('quote_utc'),refresh_attempt_utc=freshness.get('attempt_utc') or freshness.get('refresh_attempt_utc'),board_utc=now.isoformat(),quote_received_utc=t.get('quote_received_utc'),forecast_issued_utc=p.get('forecast_issued_utc') or d.get('score_precommitted_utc'),buy_ask=price,issue_origin=d.get('issue_origin'),side=p.get('side'),pick=p.get('pick'),model_probability=p.get('pick_probability'),ticker=t.get('ticker'),target_id=t.get('target_id'),target_sha256=t.get('target_sha256'),challenger_pick=ch.get('pick'),challenger_probability=ch.get('pick_probability'),settlement_result=grade,team8_pick=team8.get('pick'),team8_probability=team8.get('pick_probability'),team8_issued_utc=team8.get('issued_utc'),team8_issue_category=team8.get('issue_category'))
                rows.append(row);prob=f"{p['pick_probability']:.1%}" if p else '—'
                lines.append(f"| {date} | {game['away']} vs. {game['home']} | {kind} | {p.get('pick','pending')} | {prob} | {format(float(price), '.2f') if price else '—'} | {pacific_clock(t.get('quote_utc'))} | {pacific_clock(p.get('issued_utc'))} | {team8.get('pick','—')} | {c} | {status} |")
        if not count:lines.append(f'| {date} | No scheduled FBS game | | | | | | | | | |')
    lines+=['','[Issue clocks, primary and challenger picks](week.csv) · [Latest verified owner export](../owner-runs/README.md) · [Season validation](../current/README.md) · [All fixtures and future slots](../current/season.csv)','']
    atomic(folder/'week.md','\n'.join(lines).encode())
    buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=list(rows[0]) if rows else ['competition','game_id','date_pt','kind','pick','issue_category']);w.writeheader();w.writerows(rows);atomic(folder/'week.csv',buf.getvalue().encode())
if __name__=='__main__':
    base=ROOT/'docs/fbs/v15';refresh(base/'forward',base/'current/season.csv',datetime.now(timezone.utc))
