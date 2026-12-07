"""Render the NCAA scorecard and Pacific daily boards from verified public owner files."""
import argparse
import csv
import datetime as dt
import gzip
import hashlib
import io
import json
from pathlib import Path
from zoneinfo import ZoneInfo
from collections import Counter, defaultdict

PT = ZoneInfo("America/Los_Angeles")
NAMES = {"ncaam":"Men","ncaaw":"Women"}
TARGET = "V14_T15_MIN186_UNCAPPED_R1"
def js(path):
    return json.loads(path.read_bytes())
def write(path, body):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(body.rstrip()+"\n")
def metric(row):
    n=row.get("graded",0)
    return f"{row['correct']:,}/{n:,} ({100*row['correct']/n:.1f}%)" if n else "Unavailable (0 graded)"
def count(n):
    return f"{n:,}"
def val(v):
    return v if v not in ("",None) else "—"
def number(v):
    return f"{float(v):.1f}" if v not in (None,"") else "—"
def pct(v):
    return "—" if v in (None,"") else f"{100*float(v):.0f}%"
def tm(v):
    if not v:return "TBD"
    t=dt.datetime.fromisoformat(v.replace("Z","+00:00")).astimezone(PT)
    return t.strftime("%I:%M %p").lstrip("0")
def cell(v):
    return str(v).replace("|","\\|").replace("\n"," ")
def raw_board(r,asof):
    side=r.get('spread_pick')
    preview=r.get('spread_preview_pick')
    tot=r.get('total_pick')
    ended=r.get('status') in ('completed','in_progress')
    passed=bool(r.get('cutoff') and dt.datetime.fromisoformat(r['cutoff'].replace('Z','+00:00'))<=asof)
    if r['status'] in ('postponed','canceled','cancelled','removed_from_current_schedule'):
        return 'No active pick','No active pick'
    if side:spread=f"{side} {float(r['spread_handicap']):+g}"
    elif preview and not passed:spread=f"{preview} {float(r['spread_preview_handicap']):+g} (preview)"
    elif r.get('spread_status')=='PROVEN_NO_ELIGIBLE_PAIR':spread="No qualifying pair"
    elif passed or ended:spread="Unresolved at cutoff"
    elif r.get('home_fair_handicap') not in ('',None):
        spread=f"{r['home']} {float(r['home_fair_handicap']):+.2f} fair (line pending)"
    else:spread="Line pending" 
    total=f"{tot} {number(r.get('total_line'))}" if tot and r.get('total_line') is not None else "Line pending"
    if tot and r.get('total_status')=='advance_preview':
        total+=" (earlier preview)" if passed else " (preview)"
    elif tot and r.get('total_status')=='native_listed_median_reference':
        total+=" (listed reference)"
    elif total=='Line pending' and not ended and not passed and r.get('predicted_total') not in ('',None):
        total=f"Over below {float(r['predicted_total']):.2f}, Under otherwise (line pending)" 
    if r.get('status') in ('completed','in_progress') and total=="Line pending":total="Unresolved"
    return spread,total
def day_page(league,day,games,folder,asof):
    name=NAMES[league]; lines=[f"# {name}’s college basketball · {day}","",f"[Season scorecard](../../README.md) · [Full week](../../upcoming.md) · [Download {name.lower()}’s week](../week.csv)","",f"{len(games)} official fixtures. All times Pacific. The deadline is exactly 15 minutes before scheduled tip. Projected points appear in away–home order. The full-precision forecast, issue clock and contract ticker are in the CSV.","","A fair handicap is the model’s threshold. Take the named home team when its offered handicap is higher, or the away team when lower. When a line is pending, the projected score gives the conditional selection. Choose the side whose projected points plus its signed handicap exceed its opponent’s projected points. For a native total, choose Over when the projected total exceeds the line and Under otherwise. A preview uses the displayed observation time in the CSV. The exact V14 spread still needs a qualifying complete menu at the deadline.","","| T−15 PT | Away at home | Status | Winner | Projected points | Spread | Total | Projected total |","|---|---|---|---|---:|---|---|---:|"]
    for r in sorted(games,key=lambda r:(r.get('scheduled_start') or '9999',r['game_id'])):
        win=r.get('winner_pick'); sp,to=raw_board(r,asof)
        if r['status'] in ('postponed','canceled','cancelled','removed_from_current_schedule'):win='No active pick'
        status=r['status'].replace('_',' ')
        if r.get('forecast_timing')=='retrospective_replay' or str(r.get('forecast_timing','')).startswith('retrospective'):status+=" · replay"
        vals=(tm(r.get('cutoff')),f"{r['away']} at {r['home']}",status,val(win),number(r.get('predicted_away_score'))+'–'+number(r.get('predicted_home_score')),sp,to,number(r.get('predicted_total')))
        lines.append('| '+' | '.join(cell(v) for v in vals)+' |')
    write(folder/'days'/f'{day}.md','\n'.join(lines))
def main(root):
    summary={};counts={}; dates=defaultdict(dict)
    for l,n in NAMES.items():
        folder=root/l
        a=js(folder/'accuracy.json')
        if a['target_id']!=TARGET or a['league']!=l:raise ValueError('Owner or revision mismatch')
        with (folder/'week.csv').open(newline='') as inp:week=list(csv.DictReader(inp))
        if len({r['game_id'] for r in week})!=len(week):raise ValueError('Duplicate weekly fixture')
        byday=defaultdict(list)
        for r in week:byday[r.get('date_pacific') or r['source_date']].append(r)
        for day,g in byday.items():day_page(l,day,g,folder,dt.datetime.fromisoformat(a['as_of_utc'].replace('Z','+00:00')));dates[day][l]=len(g)
        counts[l]=len(week)
        cov=js(folder/'coverage.json');mu=a['metrics']
        summary[l]=a,cov
        it=sorted(folder.glob('fixtures-*.csv'))
        lines=[f"# {n}’s season files","",f"[Season scorecard](../README.md) · [Daily boards](../upcoming.md) · [All official fixtures CSV, compressed](fixtures.csv.gz) · [Week CSV](week.csv)","", f"Official schedule rows {a['official_fixtures']:,}. Completed games {a['completed_fixtures']:,}.","", "## Official fixtures",""]
        lines += [f"- [{q.name}]({q.name})" for q in it]
        lines += ["","## Accuracy and spread evidence","","[All metric definitions and intervals](accuracy.json) · [Coverage](coverage.json)"]
        for file,label in [('spread_summary.json','Spread scorecard'),('saved_leaderboard.csv','Saved policies on identical lines'),('selected_evidence.json','Exact quote and settlement evidence'),('target_manifest.json','Sealed fixture hashes'),('fixture_spreads.csv.gz','Every fixture and source gap'),('capture_audit.csv','Live captures'),('as_issued.json','Original side issues')]:
            if (folder/file).exists():lines.append(f"- [{label}]({file})")
        if (folder/'forward-vanderbilt-california.json').exists():lines.append('- [Vanderbilt–California conditional commitment and exact cutoff results](forward-vanderbilt-california.json)')
        if (folder/'native_public_markets.json.gz').exists():lines.append('- [Matched native winner and total contracts and advance quotes](native_public_markets.json.gz)')
        write(folder/'README.md','\n'.join(lines))
    days=sorted(dates);asofs=[summary[l][0]['as_of_utc'] for l in NAMES]
    upcoming=["# Picks and deadlines","",f"[Season scorecard](README.md) · [Men’s CSV](ncaam/week.csv) · [Women’s CSV](ncaaw/week.csv)","",f"{counts['ncaam']:,} men’s and {counts['ncaaw']:,} women’s fixtures from {days[0]} through {days[-1]}, Pacific. An event with a date and no verified start stays on its day with a TBD deadline. Completed games remain visible. Each CSV retains the original issue or retrospective label and forecast values.","","| Date (Pacific) | Men | Women |","|---|---:|---:|"]
    for day in days:
        vals=[f"[{dates[day][l]} games]({l}/days/{day}.md)" if l in dates[day] else "0" for l in NAMES]
        upcoming.append('| '+day+' | '+' | '.join(vals)+' |')
    write(root/'upcoming.md','\n'.join(upcoming))
    labels=[('Directly matched native winner settlement','kalshi_winner_settlement'),('Winner with paired native T−15 prices','kalshi_winner_t15_paired_quotes'),('Selected V14 spread, saved margin or separate score-history fallback','v14_spread_saved_or_points_replay'),('Selected V14 spread issued by T−15','v14_spread_as_issued'),('Native total, listed central threshold','kalshi_total_reference'),('Native total, two-sided T−15 price selection','kalshi_total_t15')]
    heads=['# NCAA basketball · 2026–27','','**[Today and the next seven days](upcoming.md)** · [Selected contracts and policy leaders](targets.md) · [Men’s fixtures and evidence](ncaam/README.md) · [Women’s fixtures and evidence](ncaaw/README.md)','',f"Season to date through {max(asofs)[:19].replace('T',' ')} UTC. The official ledger contains {summary['ncaam'][0]['completed_fixtures']:,} men’s and {summary['ncaaw'][0]['completed_fixtures']:,} women’s completed fixtures. Each denominator below counts games in that particular comparison.","","| Study | Men, correct/graded | Women, correct/graded |","|---|---:|---:|"]
    saved={l:js(root/l/'saved_point_studies.json') for l in NAMES if (root/l/'saved_point_studies.json').exists()}
    if len(saved)==2:
        heads=heads[:-2]+["## Saved models against Kalshi","","The R04 prediction partitions retain the original winner, margin, total and score models. These grades use saved outputs with zero new fits. Their historical input clocks could not be independently verified. Original pregame issues and their results appear separately below.","","| Saved model and native comparison | Men, correct/graded | Women, correct/graded |","|---|---:|---:|"]
        for title,k,model in [('Winner model, native winner settlement','kalshi_winner_settlement','win'),('Winner model, paired T−15 prices','kalshi_winner_t15_prices','win'),('Margin model, exact V14 spread','v14_spread','margin_head'),('Total model, listed central total','kalshi_total_reference','total_head'),('Total model, both T−15 payouts at least 1.86','kalshi_total_t15','total_head'),('Combined home and away scores, listed central total','kalshi_total_reference','independent_score_heads')]:
            heads.append('| '+title+' | '+' | '.join(metric(saved[l]['leaderboards'].get(k,{}).get(model,{})) for l in NAMES)+' |')
        heads+=['','[Men’s model details](ncaam/saved_point_studies.json) · [Women’s model details](ncaaw/saved_point_studies.json) · [Men’s game-level model grades](ncaam/saved_point_grades.csv.gz) · [Women’s game-level model grades](ncaaw/saved_point_grades.csv.gz)','','## All-game board policies','','| Study | Men, correct/graded | Women, correct/graded |','|---|---:|---:|']
    for name,k in labels:heads.append('| '+name+' | '+' | '.join(metric(summary[l][0]['metrics'].get(k,{})) for l in NAMES)+' |')
    heads+=["","The winner and listed-total rows combine previously recorded score forecasts with a chronological fallback replay. Each native outcome must agree with the official final. The listed central total uses the lower median of distinct native total thresholds open at the comparison time. The separately labeled T−15 total requires complete eligible price evidence. Totals and straight-up winners have their own denominators.","","## Saved spread policies","",f"Target `{TARGET}`. The cutoff is scheduled tip minus 900 seconds. Both gross payouts must be at least 1.86 with no upper cap. Native YES and NO asks select one line for every policy. The shorter-payout control buys the side with the higher ask and selects native NO on an equal price. For source details and fixture hashes, use the league evidence links.","","| Policy | Men | Women |","|---|---:|---:|"]
    for name,k in [('Saved margin, direct','saved_margin'),('Saved margin with registered market fallback','hybrid'),('Shorter gross payout','market')]:
        vals=[]
        for l in NAMES:
            path=root/l/'spread_summary.json'
            vals.append(metric(js(path).get(k,{})) if path.exists() else 'See league results')
        heads.append('| '+name+' | '+' | '.join(vals)+' |')
    for l in NAMES:
        p=root/l/'spread_summary.json'
        if p.exists():
            s=js(p);vals=s['completed_spread_status'];good=vals.get('VERIFIED_SELECTED',0);no=vals.get('PROVEN_NO_ELIGIBLE_PAIR',0);den=s['official_completed'];heads+=['',f"{NAMES[l]}’s spread coverage — {good:,} selected, {no:,} proven to have no qualifying pair and {den-good-no:,} unresolved among {den:,} completed games. The league scorecard breaks down missing schedule, menu and quote evidence."]
    heads+=["","## Original weekly picks","","These archived issues use their original native tickers, lines and issue times under the preceding weekly protocol. They can be graded directly against Kalshi settlements.","","| Earlier as-issued picks | Men | Women |","|---|---:|---:|"]
    for name,k in [('Winner','legacy_win_as_issued'),('Spread','legacy_spread_as_issued'),('Total','legacy_total_as_issued')]:
        heads.append('| '+name+' | '+' | '.join(metric(summary[l][0]['metrics'].get(k,{})) for l in NAMES)+' |')
    heads+=["","The historical two-season V14 ranking is provisional because the native spread product postdates the 2024–25 validation window. Searching the current season can select a perfect tiny sample. Forward performance requires new, timely issued picks on subsequent verified targets.","","The CSVs preserve cutoff times, model timing, named sides, point forecasts and source gaps. League accuracy files include matched control counts, discordant picks, uncertainty intervals, model trials and additional correct picks required for 70%."]
    write(root/'README.md','\n'.join(heads))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('directory',type=Path);main(ap.parse_args().directory)
