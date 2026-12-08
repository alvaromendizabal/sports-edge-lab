"""Index the complete captured three-series directory without requesting prices."""
import argparse
import csv
import gzip
from collections import defaultdict
from pathlib import Path
from build_listing_census import read, write

def build(capture, output):
    events = read(output / "all-years-native-events.csv.gz")
    by_event = {row["event_ticker"]: row for row in events}
    games = {}
    contracts = {}
    for event in events:
        key = event["event_ticker"].partition("-")[2]
        game = games.setdefault(key, dict(game_key=key, event_date=event["event_date"],
                                         official_2026_game_id=event["game_id"], title="",
                                         winner_event="", spread_event="", total_event="",
                                         listed_contracts=0, active_contracts=0))
        market = event["market"]
        if game[market + "_event"]:
            raise ValueError("Duplicate market for game " + key)
        game[market + "_event"] = event["event_ticker"]
        if market == "winner" or not game["title"]:
            game["title"] = event["title"]
        game["listed_contracts"] += int(event["listed_contracts"])
        game["active_contracts"] += int(event["active_contracts"])
    for series in ("KXNFLGAME", "KXNFLSPREAD", "KXNFLTOTAL"):
        for tier in ("markets", "historical-markets"):
            for row in read(capture / f"{series}-{tier}.csv.gz"):
                event = by_event[row["event_ticker"]]
                identity = row["ticker"]
                fields = dict(native_ticker=identity, game_key=row["event_ticker"].partition("-")[2],
                              official_2026_game_id=event["game_id"], market=event["market"],
                              event_ticker=row["event_ticker"], status=row["status"],
                              opened_utc=row["open_time"], closed_utc=row["close_time"],
                              settled_utc=row["settlement_ts"], yes_label=row["yes_sub_title"],
                              no_label=row["no_sub_title"])
                existing = contracts.get(identity)
                if existing and existing["event_ticker"] != fields["event_ticker"]:
                    raise ValueError("Inconsistent contract " + identity)
                contracts.setdefault(identity, fields)
    if sum(row["listed_contracts"] for row in games.values()) != len(contracts):
        raise ValueError("Game and contract counts disagree")
    write(output / "all-years-native-games.csv", sorted(games.values(), key=lambda row: (row["event_date"], row["game_key"])))
    write(output / "all-years-native-contracts.csv.gz", [contracts[key] for key in sorted(contracts)])
    print(f"{len(games)} game keys, {len(events)} series events, {len(contracts)} contracts")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capture", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    build(args.capture, args.output)
