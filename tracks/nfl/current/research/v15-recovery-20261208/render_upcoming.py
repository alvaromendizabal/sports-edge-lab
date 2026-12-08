"""Render public NFL cards from the owner's already issued rows, joined by fixture identity."""
import argparse
import csv
import hashlib
import html
import json
import re
from collections import Counter
from datetime import date, datetime, timedelta
from fractions import Fraction
from itertools import groupby
from pathlib import Path
from zoneinfo import ZoneInfo

PACIFIC = ZoneInfo("America/Los_Angeles")
MARKETS = ("winner", "spread", "total")
NAMES = dict(line.split("|") for line in """ARI|Arizona Cardinals
ATL|Atlanta Falcons
BAL|Baltimore Ravens
BUF|Buffalo Bills
CAR|Carolina Panthers
CHI|Chicago Bears
CIN|Cincinnati Bengals
CLE|Cleveland Browns
DAL|Dallas Cowboys
DEN|Denver Broncos
DET|Detroit Lions
GB|Green Bay Packers
HOU|Houston Texans
IND|Indianapolis Colts
JAX|Jacksonville Jaguars
KC|Kansas City Chiefs
LA|Los Angeles Rams
LAC|Los Angeles Chargers
LV|Las Vegas Raiders
MIA|Miami Dolphins
MIN|Minnesota Vikings
NE|New England Patriots
NO|New Orleans Saints
NYG|New York Giants
NYJ|New York Jets
PHI|Philadelphia Eagles
PIT|Pittsburgh Steelers
SEA|Seattle Seahawks
SF|San Francisco 49ers
TB|Tampa Bay Buccaneers
TEN|Tennessee Titans
WAS|Washington Commanders""".splitlines())
TICKER_ALIASES = {"LA": {"LAR", "LA"}, "JAX": {"JAX", "JAC"}, "WAS": {"WAS", "WSH"}}
BASE = "https://github.com/alvaromendizabal/sports-edge-lab/blob/main/tracks/nfl/current"
SITE = "https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/upcoming-game-cards/"
OFFICIAL = "https://www.nfl.com/schedules/2026/by-week/week-14"
E = html.escape

def time_of(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))

def local(s, fmt="%b %-d, %-I:%M:%S %p"):
    return time_of(s).astimezone(PACIFIC).strftime(fmt)

def read(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def key(row):
    return row["game_id"], row["market"]

def checked_index(rows):
    out = {}
    for row in rows:
        k = key(row)
        if k in out:
            raise ValueError(f"Duplicate game/market {k}")
        out[k] = row
    return out

def check_row(row, fixture, pick, ticker):
    game_id, market = key(row)
    away, home, start = (fixture[k] for k in ("away", "home", "scheduled_start_utc"))
    if set(game_id.split("_")[-2:]) != {away, home} or game_id.split("_")[-2:] != [away, home]:
        raise ValueError(f"Unexpected ordered teams {game_id}")
    local_date = time_of(start).astimezone(PACIFIC).strftime("%y%b%d").upper()
    prefixes = {"winner":"KXNFLGAME","spread":"KXNFLSPREAD","total":"KXNFLTOTAL"}
    event_tags = {f"{prefixes[market]}-{local_date}{a}{h}" for a in TICKER_ALIASES.get(away,{away}) for h in TICKER_ALIASES.get(home,{home})}
    if ticker.rsplit("-",1)[0] not in event_tags:
        raise ValueError(f"Fixture or market does not match ticker: {game_id} {market} {ticker}")
    if market == "total":
        ok = re.fullmatch(r"(Over|Under) \d+(\.\d+)?",pick)
    elif market == "spread":
        ok = re.fullmatch(r"([A-Z]+) ([+-]\d+(\.\d+)?)", pick) and pick.split()[0] in {away,home}
    else:
        ok = pick in {away,home}
    if not ok:
        raise ValueError(f"Invalid selection {pick!r} for {game_id} {market}")

def clocks(row, label, quote, issue):
    if time_of(quote)>time_of(issue) or time_of(issue)>=time_of(row["start"]):
        raise ValueError(f"Invalid {label} clocks {key(row)}")

def card_view(rows, name, challenger):
    parts = []
    for r in rows:
        c = challenger[key(r)]
        if name=="Saved score model":
            pick,prob,price,quote,issue = (r[k] for k in ("saved_pick","saved_probability","price","saved_quote_utc","saved_issue_utc"))
        elif name=="Frozen leaders":
            pick,prob,price,quote,issue = (r[k] for k in ("policy_pick","policy_probability","policy_price","policy_quote_utc","policy_issue_utc"))
        else:
            yes= c["side"]=="YES"
            prob=f"{(float(c['p_yes']) if yes else 1-float(c['p_yes']))*100:.1f}%"
            pick,price,quote,issue = c["pick"],f"{1/float(Fraction(c['yes_ask' if yes else 'no_ask'])):.2f}",c["quote_utc"],c["challenger_issue_utc"]
        if not pick:
            parts.append(f'<div class="line"><span class="market">{E(r["market"])}</span><strong>No frozen issue</strong><span class="clock">This policy has no recorded pregame call.</span></div>')
            continue
        parts.append(f'<div class="line"><span class="market">{E(r["market"])}</span><strong>{E(pick)}</strong><span class="value">{E(prob)} <span>· {E(price)}× gross</span></span><span class="clock">Quote {local(quote)} PT<br>Issued {local(issue)} PT</span></div>')
    return "".join(parts)

def build(src,out,day,credential_check_utc=None):
    out.mkdir(parents=True,exist_ok=True)
    fixtures=read(src/"season-fixtures-2026.csv")
    picks=checked_index(read(src/"picks.csv"))
    challenge=checked_index(read(src/"week14-challenger-issues.csv"))
    receipt=json.loads((src/"receipt.json").read_text())
    end=day+timedelta(days=7)
    scoped=[f for f in fixtures if f["scheduled_start_utc"] and day<=time_of(f["scheduled_start_utc"]).astimezone(PACIFIC).date()<=end]
    fixture_index=checked_index(scoped)
    ids=sorted({f["game_id"] for f in scoped},key=lambda g:(fixture_index[g,"winner"]["scheduled_start_utc"],g))
    if not ids:
        raise ValueError("No scheduled fixtures in the requested publication window")
    grouped={}
    for g in ids:
        rows=[]
        for m in MARKETS:
            f=fixture_index[g,m]
            r=picks[g,m]
            c=challenge[g,m]
            if (r["away"],r["home"],time_of(r["start"]))!=(f["away"],f["home"],time_of(f["scheduled_start_utc"])) or time_of(c["kickoff_utc"])!=time_of(r["start"]):
                raise ValueError(f"Fixture mismatch for {g} {m}")
            check_row(r,f,r["saved_pick"],r["ticker"])
            clocks(r,"saved",r["saved_quote_utc"],r["saved_issue_utc"])
            if r["policy_pick"]:
                check_row(r,f,r["policy_pick"],r["ticker"])
                clocks(r,"frozen",r["policy_quote_utc"],r["policy_issue_utc"])
            check_row(c,f,c["pick"],c["ticker"])
            clocks(r,"challenger",c["quote_utc"],c["challenger_issue_utc"])
            if not time_of(c["latest_prior_settlement_utc"])<=time_of(c["policy_freeze_utc"])<=time_of(c["challenger_issue_utc"]):
                raise ValueError(f"Challenger freeze mismatch {g} {m}")
            rows.append(r)
        grouped[g]=rows
    rows=[r for g in ids for r in grouped[g]]
    with (out/"week-picks.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    verified={"fixture_manifest_sha256":digest(src/"season-fixtures-2026.csv"),"issued_rows_source_sha256":digest(src/"picks.csv"),"challenger_source_sha256":digest(src/"week14-challenger-issues.csv"),"max_paid_receipt_utc":receipt["latest_provider_completed_utc"],"latest_existing_issue_utc":max(r["saved_issue_utc"] for r in rows),"start_pacific":str(day),"end_pacific_inclusive":str(end),"provider":"The Odds API","bookmaker":"kalshi","verified_fixtures":len(ids),"fixture_markets":len(rows),"saved_picks":len(rows),"frozen_leader_picks":sum(bool(r["policy_pick"]) for r in rows),"independently_issued_challenger_picks":len(rows),"source_sha256_check":digest(src/"picks.csv")==receipt["csv_sha256"],"report": "Public rows from the verified paid snapshot. Derived cards retain the earlier model issue time.","week_picks_sha256":digest(out/"week-picks.csv")}
    if credential_check_utc:
        verified["refresh_check_utc"] = credential_check_utc
        verified["refresh_status"] = "AWS reauthentication required before provider request"
    if not verified["source_sha256_check"]:
        raise ValueError("The issued CSV hash does not match the paid receipt")
    (out/"week-board-receipt.json").write_text(json.dumps(verified,indent=2)+"\n")
    dnames=Counter(local(grouped[g][0]["start"],"%A, %B %-d") for g in ids)
    title=f"{day.strftime('%B %-d')}–{end.strftime('%-d')}, {day.year}" if day.month==end.month else f"{day:%b %d}–{end:%b %d, %Y}"
    latest=local(verified["max_paid_receipt_utc"])
    paired=sum(int(r["paired_tickers"])>0 for r in rows)
    day_count=sum(time_of(grouped[g][0]["start"]).astimezone(PACIFIC).date()==day for g in ids)
    first=grouped[ids[0]][0]
    when=local(first["start"],"%A, %b %-d at %-I:%M %p")
    intro=(f"The next kickoff is {NAMES[first['away']]} at {NAMES[first['home']]}, {when} PT." if day_count else f"No NFL game on {day.strftime('%A, %B %-d')}. {NAMES[first['away']]} visit the {NAMES[first['home']]} on {when} PT.")
    header=f'<header><div class="wrap"><div class="top"><a href="https://github.com/alvaromendizabal/sports-edge-lab/tree/main/tracks/nfl">Sports Edge Lab</a><span>NFL / Week {first["week"]}</span></div><h1>Upcoming game cards</h1><p class="range">{E(title)} · Pacific time</p><p>{E(intro)}</p><div class="stats"><span><b>{len(ids)}</b> games</span><span><b>{len(rows)}</b> saved picks</span><span><b>{len(rows)}</b> challenger picks</span></div></div></header>'
    links=f'<nav><a href="week-picks.csv">Download all {len(rows)} picks</a><a href="week14-challenger-issues.csv">Challenger ledger</a><a href="season-fixtures-2026.csv">Full season</a><a href="validation-and-progress.html">Validation and progress</a><a href="production-task-dispositions/index.html">Run progress</a><a href="https://github.com/alvaromendizabal/sports-edge-lab/blob/main/tracks/nfl/current/research/v15-recovery-20261208/README.md">Owner executable and command</a></nav>'
    coverage=f'The latest verified paid capture finished {latest} PT. The Odds API returned current Kalshi menus for {receipt["current_market_menus"]} of {len(ids)} games. It supplied {paired} paired spread and total prices. Earlier paired prices and their clocks are shown for the other {len(rows)-paired} markets.'
    if credential_check_utc:
        coverage += f" At {local(credential_check_utc)} PT, the owner connection required sign-in before a fresh paid request."
    switch='<div class="switch" role="group" aria-label="Model picks">'+"".join(f'<button data-view="{k}" aria-pressed="{str(i==0).lower()}">{name}</button>' for i,(k,name) in enumerate([("saved","Saved score model"),("leader","Frozen leaders"),("team","Team-residual challenger")]))+'</div>'
    hop='<label for="game">Jump to a game </label><select id="game"><option value="">Select a fixture</option>'+"".join(f'<option value="{g}">{NAMES[grouped[g][0]["away"]]} at {NAMES[grouped[g][0]["home"]]}</option>' for g in ids)+'</select>'
    md=[f"# NFL game cards · {title}","",intro,"",coverage,"",f"[Interactive dashboard]({SITE}) · [All {len(rows)} picks with quote and issue times](week-picks.csv) · [Full season ledger](season-fixtures-2026.csv) · [Week 14 challenger issues](week14-challenger-issues.csv) · [Owner executable and command](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/tracks/nfl/current/research/v15-recovery-20261208/README.md) · [Run progress](production-task-dispositions/README.md) · [Validation and progress]({SITE}validation-and-progress.html)",""]
    sections=[]
    for name,gs in groupby(ids,key=lambda g:local(grouped[g][0]["start"],"%A, %B %-d")):
        cards=[]
        md += [f"## {name}",""]
        for g in gs:
            markets=grouped[g]; r=markets[0]
            match=f"{NAMES[r['away']]} at {NAMES[r['home']]}"
            ko=local(r["start"],"%-I:%M %p")
            cutoff=(time_of(r["start"])-timedelta(minutes=15)).astimezone(PACIFIC).strftime("%b %-d, %-I:%M %p")
            md += [f"### {match} · {ko} PT","",f"![{match}, saved model picks](games/{g}.png)","","| Market | Saved pick | Probability | Gross payout | Quote (PT) | Issued (PT) |","|---|---|---:|---:|---|---|"]
            md.extend(f"| {x['market'].title()} | {x['saved_pick']} | {x['saved_probability']} | {x['price']}× | {local(x['saved_quote_utc'])} | {local(x['saved_issue_utc'])} |" for x in markets)
            md += ["",f"Historical reference {cutoff} PT. [Frozen leaders, challenger and contract details]({SITE}#{g}).",""]
            panels="".join('<div class="panel" data-panel="'+k+'"'+(' hidden' if k!="saved" else '')+'>'+card_view(markets,n,challenge)+'</div>' for k,n in [("saved","Saved score model"),("leader","Frozen leaders"),("team","Team-residual challenger")])
            facts=[]
            for x in markets:
                use=x["control"] or x["last_paired_control"] or "unavailable"
                extra=(f' Separate team YES quote {x["provider_one_sided_price"]}× at {local(x["provider_one_sided_utc"])} PT.' if x["provider_one_sided_price"] else "")
                reason=(f' {x["gap"]}.' if x["gap"] else "")
                facts.append(f'<p><b>{x["market"].title()}</b> <code>{E(x["ticker"])}</code><br>Paired control {E(use)}. {E(x["pair_proof"])}.{E(reason)}{E(extra)} Forecast issued {local(x["original_forecast_utc"])} PT.</p>' if x["original_forecast_utc"] else f'<p>{E(x["market"])} · {E(x["ticker"])}. {E(reason)}</p>')
            cards.append(f'<article id="{E(g)}"><div class="match"><span class="kick">{ko} PT</span><h3>{E(match)}</h3></div>{panels}<details><summary>Contracts, controls and issue history</summary>{"".join(facts)}<p>Historical cutoff {cutoff} PT.</p></details><a class="share" href="games/{g}.png">Open game card image</a></article>')
        sections.append(f'<section><h2>{E(name)} <small>{dnames[name]} game{"s" if dnames[name]!=1 else ""}</small></h2><div class="cards">{"".join(cards)}</div></section>')
    body=f'{header}<main class="wrap">{links}<p class="coverage">{E(coverage)}</p><div class="tools">{switch}<div>{hop}</div></div>{"".join(sections)}<footer><p>Gross decimal payouts include the original stake. Win, spread and total probabilities are specific to each model and line. All games await kickoff. The pregame preview uses the price on the dated issue. Historical grading uses the T−15 target and its separate certification record.</p><p><a href="{OFFICIAL}">Official NFL schedule</a> · <a href="week-board-receipt.json">Source hashes</a> · <a href="dallas-settlement/index.html">Dallas–Seattle settlement</a> · <a href="{BASE}/upcoming-game-cards/prior-issues">Earlier issues</a></p></footer></main>'
    (out/"README.md").write_text("\n".join(md),encoding="utf-8")
    (out/"index.html").write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>NFL game cards · '+title+'</title><style>'+CSS+'</style></head><body>'+body+'<script>'+JS+'</script></body></html>\n',encoding="utf-8")
    return verified

CSS="""
@font-face{font-family:Barlow;src:url('../assets/barlow-bold.ttf');font-weight:700;font-display:swap}
:root{font:16px/1.5 system-ui,sans-serif;color:#162f37;background:#f5f7f6;--teal:#00675f;--line:#cadad4}*{box-sizing:border-box}body{margin:0}.wrap{max-width:1230px;padding:0 clamp(14px,4vw,52px);margin:auto}header{color:#fff;background:#102b32;padding-bottom:28px}.top{border-bottom:1px solid #3e5960;display:flex;justify-content:space-between;padding:15px 0;align-items:center}.top a{font:700 1.2rem Barlow,system-ui;color:#fff;text-decoration:none}.top span,.market,.kick{text-transform:uppercase;font-weight:750;font-size:.76rem;letter-spacing:.07em}h1,h2,h3,.line strong{font-family:Barlow,system-ui,sans-serif}h1{font-size:clamp(2.55rem,6vw,4.8rem);letter-spacing:-.035em;line-height:1.04;margin:32px 0 5px}.range{font-size:1.25rem;color:#b1e5d7;margin:0}header p{max-width:52rem;margin:14px 0}.stats,nav,.switch,.tools{display:flex;gap:8px 16px;align-items:center;flex-wrap:wrap}.stats{margin-top:18px;gap:24px}.stats b{font-size:1.22rem;color:#b1e5d7}nav{padding:21px 0 8px}a{color:var(--teal);text-underline-offset:3px}.coverage{max-width:79ch;margin:10px 0 18px;color:#3f5858}.tools{justify-content:space-between;border-block:1px solid var(--line);padding:13px 0}.switch{gap:5px}button,select{font:inherit;color:inherit;border:1px solid #b1c5bb;background:white;border-radius:6px;padding:7px 10px;max-width:100%}button{cursor:pointer;font-size:.9rem}button[aria-pressed=true]{background:#184b44;border-color:#184b44;color:#fff}.tools label{font-size:.87rem}.tools select{font-size:.87rem}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:14px}.cards:has(>article:only-child){max-width:780px}h2{display:flex;gap:15px;align-items:baseline;font-size:clamp(1.55rem,3.2vw,2rem);line-height:1.2;margin:33px 0 13px}h2 small{font:500 .9rem system-ui;color:#4c6662}article{background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden;scroll-margin-top:1rem}article:target{outline:3px solid #0b7b68}.match{background:#e6f0eb;border-bottom:1px solid #c7d9cf;padding:14px 16px}.kick,.market{color:#38645c}.match h3{font-size:1.32rem;line-height:1.18;margin:4px 0 1px}.panel{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));padding:17px 7px 12px}.panel[hidden]{display:none}.line{padding:0 8px;min-width:0}.line+.line{border-left:1px solid var(--line)}.line span,.line strong{display:block}.line strong{font-size:clamp(1.06rem,2.2vw,1.48rem);margin:5px 0 3px}.value{font-size:.93rem;font-weight:700;color:#075b4f}.value span{display:inline;font-weight:500}.clock{font-size:.71rem;color:#45605a;line-height:1.55;margin-top:8px}details{border-top:1px solid #dde7e0;padding:11px 16px 8px;font-size:.84rem}summary{cursor:pointer;color:#2c5750}details p{margin:.64em 0}code{overflow-wrap:anywhere}.share{display:inline-block;padding:0 16px 11px;font-size:.84rem}footer{margin:32px 0;padding:15px 0;border-top:2px solid #183c35;font-size:.9rem}footer p{max-width:90ch}:focus-visible{outline:3px solid #a86017;outline-offset:2px}@media(max-width:480px){.panel{padding:12px 4px}.line{padding:0 5px}.clock{font-size:.81rem}.panel{grid-template-columns:1fr;padding:4px 14px 8px}.line{display:grid;grid-template-columns:1fr auto;align-items:center;gap:1px 12px;padding:8px 0}.line+.line{border-left:0;border-top:1px solid var(--line)}.line .market{grid-column:1/-1}.line .clock{grid-column:1/-1;margin:2px 0}.line .clock br{display:initial}.line .value span{display:inline}.value span{display:block}.stats{gap:13px}.tools>div{max-width:100%}.tools select{max-width:100%}}
"""
JS="""document.querySelectorAll('[data-view]').forEach(button=>button.addEventListener('click',()=>{const view=button.dataset.view;document.querySelectorAll('[data-view]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.view===view)));document.querySelectorAll('[data-panel]').forEach(p=>p.hidden=p.dataset.panel!==view);}));document.getElementById('game').addEventListener('change',event=>{const id=event.target.value;if(id){const card=document.getElementById(id);card.tabIndex=-1;card.scrollIntoView();card.focus({preventScroll:true});}});"""
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--source",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--day",type=date.fromisoformat,required=True)
    p.add_argument("--credential-check-utc", help="Timestamp of a failed owner authentication check")
    args=p.parse_args()
    print(json.dumps(build(args.source,args.output,args.day,args.credential_check_utc),indent=2))
