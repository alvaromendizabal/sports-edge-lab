"""Decode attributable NFL YES/NO purchase pairs from authorized provider response bodies."""

from collections import defaultdict

from datetime import datetime, timezone

from zoneinfo import ZoneInfo

from fractions import Fraction

from urllib.parse import urlsplit,parse_qs

import re

ET=ZoneInfo("America/New_York")

UTC=timezone.utc

MARKETS=("winner","spread","total")

KEY_MAP={"h2h":"winner","spreads":"spread","alternate_spreads":"spread","totals":"total","alternate_totals":"total"}

PREFIX={"winner":"KXNFLGAME","spread":"KXNFLSPREAD","total":"KXNFLTOTAL"}

NAMES=dict(x.split("|") for x in """Arizona Cardinals|ARI
Atlanta Falcons|ATL
Baltimore Ravens|BAL
Buffalo Bills|BUF
Carolina Panthers|CAR
Chicago Bears|CHI
Cincinnati Bengals|CIN
Cleveland Browns|CLE
Dallas Cowboys|DAL
Denver Broncos|DEN
Detroit Lions|DET
Green Bay Packers|GB
Houston Texans|HOU
Indianapolis Colts|IND
Jacksonville Jaguars|JAX
Kansas City Chiefs|KC
Los Angeles Chargers|LAC
Los Angeles Rams|LA
Las Vegas Raiders|LV
Miami Dolphins|MIA
Minnesota Vikings|MIN
New England Patriots|NE
New Orleans Saints|NO
New York Giants|NYG
New York Jets|NYJ
Philadelphia Eagles|PHI
Pittsburgh Steelers|PIT
San Francisco 49ers|SF
Seattle Seahawks|SEA
Tampa Bay Buccaneers|TB
Tennessee Titans|TEN
Washington Commanders|WAS""".splitlines())

ALIASES={"LA":{"LA","LAR"},"JAX":{"JAC","JAX"},"WAS":{"WAS","WSH"}}

def moment(s):
    d=datetime.fromisoformat(s.replace("Z","+00:00"))
    if d.tzinfo is None:raise ValueError("Timestamp requires timezone")
    return d.astimezone(UTC)

def opened_book(f,market,event,receipt,allow_inplay=False):
    """Use captured outcome links as identity evidence without visited Kalshi URLs."""
    result=dict(pairs={},single={},listed=0,rejected=0,reason=None)
    start=moment(f["start"]);day=start.astimezone(ET).strftime("%y%b%d").upper()
    events={PREFIX[market]+"-"+day+a+h for a in ALIASES.get(f["away"],{f["away"]}) for h in ALIASES.get(f["home"],{f["home"]})}
    books=[b for b in event.get("bookmakers",[]) if b["key"]=="kalshi"]
    if len(books)!=1:
        result["reason"]="Kalshi absent from this paid event response" if not books else "Ambiguous Kalshi bookmaker"
        return result
    book=books[0];blocks=[b for b in book.get("markets",[]) if KEY_MAP.get(b.get("key"))==market]
    if not blocks:
        result["reason"]="Market absent from this paid Kalshi response"
        return result
    variants=defaultdict(list)
    for block in blocks:
        update=block.get("last_update") or book.get("last_update")
        try:
            if not update or moment(update)>moment(receipt["received_utc"]) or (not allow_inplay and moment(update)>=start):raise ValueError
        except (ValueError,TypeError):
            result["rejected"]+=len(block.get("outcomes",[]));continue
        by_tick=defaultdict(dict);bad=set()
        for outcome in block.get("outcomes",[]):
            ticker=outcome.get("sid","")
            if not isinstance(ticker,str) or not ticker:result["rejected"]+=1;continue
            by_tick[ticker]
            try:
                ev,suffix=ticker.rsplit("-",1)
                u=urlsplit(outcome["link"]);q=parse_qs(u.query,strict_parsing=True)
                side=q["orderSide"][0]
                if not (ev in events and block.get("sid")==ev and u.scheme=="https" and u.hostname in {"kalshi.com","www.kalshi.com"} and u.path.rstrip("/").split("/")[-1].upper()==ev and q.get("marketTicker")==[ticker] and q.get("orderSide")==[side] and side in ("yes","no")):raise ValueError
                gross=Fraction(str(outcome["price"]))
                if gross<1:raise ValueError
                if market=="total":
                    point=Fraction(str(outcome["point"]));name=outcome["name"].lower()
                    if point.denominator!=2 or point<0 or not suffix.isdigit() or point!=Fraction(int(suffix))-Fraction(1,2) or name!=("over" if side=="yes" else "under"):raise ValueError
                    label=f"{name.title()} {float(point):g}"
                else:
                    team=NAMES.get(outcome["name"]);point=None
                    if team not in (f["away"],f["home"]):raise ValueError
                    if market=="spread":
                        point=Fraction(str(outcome["point"]))
                        if point.denominator!=2:raise ValueError
                        mm=re.fullmatch(r"([A-Z]+)([0-9]+)",suffix)
                        favorite=team if side=="yes" else (f["home"] if team==f["away"] else f["away"])
                        if not mm or mm[1] not in ALIASES.get(favorite,{favorite}) or (point if side=="yes" else -point)!=Fraction(1,2)-int(mm[2]):raise ValueError
                    else:
                        promoted=team if side=="yes" else (f["home"] if team==f["away"] else f["away"])
                        if suffix not in ALIASES.get(promoted,{promoted}):raise ValueError
                    label=team if point is None else f"{team} {float(point):+g}"
                leg=(label,gross,point)
                if side in by_tick[ticker] and by_tick[ticker][side]!=leg:raise ValueError
                by_tick[ticker][side]=leg
            except (KeyError,ValueError,ZeroDivisionError,TypeError,IndexError):
                bad.add(ticker);result["rejected"]+=1
        for t,legs in by_tick.items():
            variants[t].append((moment(update),update,None if t in bad else legs))
    result["listed"]=len(variants)
    for ticker,obs in variants.items():
        stamp=max(o[0] for o in obs);latest=[v for v in obs if v[0]==stamp]
        if any(v[2] is None for v in latest):continue
        complete=[(u,legs) for _,u,legs in latest if set(legs)=={"yes","no"}]
        offered={}
        for _,_,legs in latest:
            for side,leg in legs.items():offered.setdefault(side,set()).add(leg)
        if any(len(x)!=1 for x in offered.values()):continue
        for side,legs in offered.items():
            label,gross,_=next(iter(legs));result["single"][ticker,side]=[label,gross,latest[0][1]]
        if not complete:continue
        update,legs=complete[0];y,n=legs["yes"],legs["no"]
        if y[0]==n[0]:continue
        if market=="spread" and (y[2]!=-n[2] or y[0].split()[0]==n[0].split()[0]):continue
        if market=="total" and y[2]!=n[2]:continue
        result["pairs"][ticker]=dict(ticker=ticker,yes_label=y[0],no_label=n[0],yes_gross=y[1],no_gross=n[1],clock=update)
    if not result["pairs"]:result["reason"]="No attributable simultaneous opposing pair on one ticker"
    return result

def selected_pair(pairs,market):
    if not pairs:return None
    if market=="winner":return pairs[min(pairs)]
    return min(pairs.values(),key=lambda p:(-min(p["yes_gross"],p["no_gross"]),-max(p["yes_gross"],p["no_gross"]),p["ticker"]))
