"""Refresh the live seven-day schedule without rewriting an owner's verified season bundle."""
import csv
import io
import json
from datetime import datetime,timedelta,timezone
from pathlib import Path
from zoneinfo import ZoneInfo
from forward import ROOT,utc,atomic
from settle_forward import snapshot

def refresh(folder,season,now):
    day=now.astimezone(ZoneInfo('America/Los_Angeles')).date()
    rows=[];lines=['# FBS picks · today and the next seven days','',f'Updated {now.isoformat()}. All deadlines use Pacific time.','','| Date | Game | Market | Primary pick | Model probability | Team8 pick | Deadline (PT) | Status |','|---|---|---|---|---:|---|---|---|']
    with season.open() as f:fixtures=list(csv.DictReader(f))
    for i in range(8):
        date=day+timedelta(days=i);count=0
        for game in fixtures:
            start=game['scheduled_start_utc'];datept=(utc(start).astimezone(ZoneInfo('America/Los_Angeles')).date().isoformat() if start else game.get('date_pt'))
            if datept!=date.isoformat():continue
            count+=1;gid=game['game_id'];d={}
            for mode in ('capture','preview'):
                base=folder/gid/mode
                if not (base/'latest.json').is_file():continue
                cand=snapshot(base)
                if start and utc(cand['scheduled_start_utc'])==utc(start):d=cand;break
            cut=game.get('cutoff_utc');c=utc(cut).astimezone(ZoneInfo('America/Los_Angeles')).strftime('%I:%M %p %Z') if cut else 'TBD'
            for kind in ('winner','spread','total'):
                key=kind if kind in d.get('targets',{}) else kind+'_certified'
                t=d.get('targets',{}).get(key,{});p=d.get('picks',{}).get(key,{});ch=d.get('challenger_picks',{}).get(key,{})
                status=p.get('issue_category') or t.get('status') or 'awaiting forecast and verified market'
                settlement=folder/gid/'settlement';grade=''
                if (settlement/'latest.json').exists():
                    result=snapshot(settlement).get('grades',{}).get(key,{})
                    if result.get('target_sha256')==t.get('target_sha256'):grade=result.get('native_result','')
                team8=d.get('team8_picks',{}).get(key,{})
                row=dict(competition='FBS',game_id=gid,date_pt=datept,away=game['away'],home=game['home'],kind=kind,cutoff_utc=cut,cutoff_pt=c,issue_category=status,issued_utc=p.get('issued_utc'),quote_utc=t.get('quote_utc') if t.get('ticker') else None,pick=p.get('pick'),model_probability=p.get('pick_probability'),ticker=t.get('ticker'),target_id=t.get('target_id'),target_sha256=t.get('target_sha256'),challenger_pick=ch.get('pick'),challenger_probability=ch.get('pick_probability'),settlement_result=grade,team8_pick=team8.get('pick'),team8_probability=team8.get('pick_probability'),team8_issued_utc=team8.get('issued_utc'),team8_issue_category=team8.get('issue_category'))
                rows.append(row);prob=f"{p['pick_probability']:.1%}" if p else '—'
                lines.append(f"| {date} | {game['away']} vs. {game['home']} | {kind} | {p.get('pick','pending')} | {prob} | {team8.get('pick','—')} | {c} | {status} |")
        if not count:lines.append(f'| {date} | No scheduled FBS game | | | | | | |')
    lines+=['','[Issue clocks, primary and challenger picks](week.csv) · [Season validation](../current/README.md) · [All fixtures and future slots](../current/season.csv)','']
    atomic(folder/'week.md','\n'.join(lines).encode())
    buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=list(rows[0]) if rows else ['competition','game_id','date_pt','kind','pick','issue_category']);w.writeheader();w.writerows(rows);atomic(folder/'week.csv',buf.getvalue().encode())
if __name__=='__main__':
    base=ROOT/'docs/fbs/v15';refresh(base/'forward',base/'current/season.csv',datetime.now(timezone.utc))
