"""Join verified owner Odds API receipts to the official fixtures and named native contracts."""
import argparse
from collections import Counter, defaultdict
import csv
import gzip
import hashlib
import json
from datetime import datetime
from pathlib import Path
import sys
from zipfile import ZipFile

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def clock(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))

def load_rows(path):
    with path.open(newline="") as source:
        return list(csv.DictReader(source))

def save(path, rows):
    with path.open("w", newline="") as out:
        writer = csv.DictWriter(out, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

def main(args):
    sys.path.insert(0,str(args.owner))
    from cutoff_book import book, load_catalog
    from season_paid_pairs import selected_pair
    from team_yes_quotes import two_offers

    cache = ZipFile(args.checkpoint)
    catalog = load_catalog(args.inputs / "native-contracts.csv.gz")
    templates = {r["game_id"]: r for r in load_rows(args.inputs / "T-1h.csv")
                 if r["market"] == "winner" and r["season_type"] == "REG"}
    registered_ids = json.loads((args.inputs / "candidate-ids.json").read_bytes())
    game_for_id = {event: game for game, events in registered_ids.items() for event in events}
    comparisons = load_rows(args.exceptions)
    deadlines = defaultdict(list)
    for r in comparisons:
        if r["deadline"] in ("T-5d", "T-1d", "T-1h", "T-15m at/before"):
            deadlines[r["game_id"]].append(r)
    better = defaultdict(list)
    count = Counter()
    last_game = []
    for member in cache.namelist():
        if not member.startswith("checkpoints/odds-api-v1/"):
            continue
        count["stored_odds_api_receipts"] += 1
        record = json.loads(gzip.decompress(cache.read(member)))
        receipt = record["receipt"]
        if not receipt["route"].startswith("historical/") or not receipt["route"].endswith("/odds"):
            continue
        count["historical_event_receipts"] += 1
        assert sha(record["body"].encode()) == receipt["raw_sha256"]
        history = json.loads(record["body"])
        event = history.get("data", {})
        game = game_for_id.get(event.get("id"))
        if not game or game not in deadlines or not event.get("bookmakers"):
            continue
        if receipt["status"] != 200 or receipt["params"]["bookmakers"]!="kalshi":
            continue
        stamp = clock(history["timestamp"])
        row = templates[game]
        if stamp >= clock(row["official_kickoff_utc"]):
            continue
        count["mapped_pregame_bodies_with_book"] += 1
        fr = dict(event=event,receipt=receipt,snapshot_utc=history["timestamp"],
                  target_utc=receipt["params"]["date"])
        rows = [r for r in deadlines[game] if stamp<=clock(r['target_utc']) and
                (not r['quote_utc'] or stamp>clock(r['quote_utc']))]
        game_fixture = dict(row,scheduled_start_utc=row["official_kickoff_utc"])
        if game=="2026_13_DAL_SEA" and fr["target_utc"]=="2026-12-08T01:00:00Z":
            team_proof=two_offers(fr,dict(row,provider_event_id=event["id"],target_utc=fr["target_utc"]),catalog)
            last_game.append(dict(event_id=event['id'],cutoff=fr["target_utc"],actual=fr["snapshot_utc"],
                                  next_snapshot_utc=history["next_timestamp"],native_terms_matched=bool(team_proof),
                                  official_score_sha256=row["official_score_sha256"],home_score=row["home_score"],
                                  away_score=row["away_score"],exact=fr["snapshot_utc"]==fr["target_utc"],
                                  published_native_ticket_matches_this_two_team_design=False,team_proof=team_proof,
                                  original_source_receipt_utc=receipt["received_utc"],response_sha256=receipt["raw_sha256"]))
        if not rows:
            continue
        proofs={}
        for market in {r["market"] for r in rows}:
            pair=selected_pair(book(game_fixture,market,fr,catalog)[0],market)
            if pair:
                proofs[market]=[dict(ticker=pair["ticker"],yes_label=pair["yes_label"],no_label=pair["no_label"],
                                     first_gross=str(pair["yes_gross"]),second_gross=str(pair["no_gross"]),
                                     design="Native YES/NO",terms_sha256=pair["terms_sha256"])]
            if market=="winner":
                two=two_offers(fr,dict(row,provider_event_id=event["id"],target_utc=fr["snapshot_utc"]),catalog)
                if two:
                    proofs.setdefault(market,[]).append(dict(ticker=two["team_a_ticker"]+" & "+two["team_b_ticker"],
                        yes_label=row["away"],no_label=row["home"],first_gross=two["team_a_yes_gross"],
                        second_gross=two["team_b_yes_gross"],design="Two distinct team YES",
                        terms_sha256=two["terms_sha256"]))
        for r in rows:
            for pair in proofs.get(r["market"],[]):
                better[r["deadline"],game,r["market"]].append(dict(deadline=r["deadline"],game_id=game,
                    market=r["market"],registered_quote_utc=r["quote_utc"],registered_grade=r["grade"],
                    registered_ticker=r["ticker"],additional_quote_utc=history["timestamp"],
                    target_utc=r["target_utc"],quote_lag_seconds=int((clock(r["target_utc"])-stamp).total_seconds()),
                    source_received_utc=receipt["received_utc"],source_sha256=receipt["raw_sha256"],**pair))
    latest=[]
    for values in better.values():
        last=max(clock(v["additional_quote_utc"]) for v in values)
        seen=set()
        for v in sorted(values, key=lambda v:(v["source_received_utc"],v["ticker"])):
            if clock(v["additional_quote_utc"]) != last or v["ticker"] in seen:
                continue
            seen.add(v["ticker"])
            latest.append(v)
    latest.sort(key=lambda v:(v["deadline"],v["game_id"],v["market"],v["ticker"]))
    if latest:
        save(args.out/"historical-paid-closer-tickets.csv",latest)
    receipt=dict(counts=count,distinct_fixture_market_horizons=len(better),latest_distinct_tickets=len(latest),
                 by_horizon=dict(Counter(r["deadline"] for r in latest)),dallas_seattle=last_game)
    (args.out/"historical-paid-source-proof.json").write_text(json.dumps(receipt,indent=2)+"\n")
    print(json.dumps(receipt,indent=2))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("owner","checkpoint","inputs","exceptions","out"):
        p.add_argument("--"+name,required=True,type=Path)
    main(p.parse_args())
