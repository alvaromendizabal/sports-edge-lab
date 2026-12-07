"""Refresh the FBS section of each public index from the published, dated season board."""
import argparse
import csv
from datetime import datetime
import json
from pathlib import Path
from zoneinfo import ZoneInfo

START = "<!-- FBS_V14_CURRENT -->"
END = "<!-- END_FBS_V14_CURRENT -->"
PAGES = {
    "README.md": "docs/fbs/v14/",
    "docs/fbs/README.md": "v14/",
    "tracks/ncaaf/README.md": "../../docs/fbs/v14/",
}


def issued(utc):
    return datetime.fromisoformat(utc.replace("Z", "+00:00")).astimezone(ZoneInfo("America/Los_Angeles")).strftime("%B %d, %Y at %I:%M %p %Z")


def counts(games, kind):
    states = [row[kind+"_correct"] for row in games]
    if any(v not in ("True","False","") for v in states):
        raise ValueError(f"Unexpected grade for {kind}")
    correct, graded = states.count("True"), states.count("True")+states.count("False")
    return f"{correct}/{graded} ({correct/graded:.2%})" if graded else "accuracy unavailable"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[3])
    args = parser.parse_args()
    data = args.root / "docs/fbs/v14/current"
    meta = json.loads((data/"publication.json").read_bytes())
    games = list(csv.DictReader((data/"season.csv").open()))
    if (meta["target"] != "V14_T15_MIN186_UNCAPPED_R1" or
        len(games) != meta["completed_games"] or len({g["game_id"] for g in games}) != len(games)):
        raise ValueError("Season board and fixture table disagree")
    panels = list(csv.DictReader((data/"leaderboard.csv").open()))
    forward = list(csv.DictReader((data/"next-seven-days.csv").open()))
    summary = []
    for market in ("winner_unrestricted","spread","total"):
        control = next((v for v in panels if v["market"]==market and v["policy_id"]=="shorter_gross_ask_payout"), None)
        if control:
            summary.append(f"{control['correct']}/{control['graded']} on {market.replace('winner_unrestricted','all-price winners')}")
    required = ("spread","total","winner","winner_unrestricted")
    weekly = []
    for line in (data/"README.md").read_text().split("## Weekly policy replay")[-1].splitlines():
        cells = [v.strip() for v in line.strip("|").split("|")]
        if len(cells)==4 and cells[0] in required:
            weekly.append(f"| {cells[0].replace('winner_unrestricted','Winner, all prices').replace('winner','Winner, both payouts ≥1.86').capitalize()} | {cells[1]} | {cells[2]} | {cells[3]} |")
    by_game = {}
    for row in forward:
        by_game.setdefault(row["game_id"],[]).append(row)
    zone=ZoneInfo("America/Los_Angeles")
    today=datetime.fromisoformat(meta["as_of_utc"].replace("Z","+00:00")).astimezone(zone).date()
    today_count=sum(datetime.fromisoformat(rows[0]["scheduled_start_utc"].replace("Z","+00:00")).astimezone(zone).date()==today for rows in by_game.values())
    for filename, stem in PAGES.items():
        path = args.root / filename
        original = path.read_text()
        if original.count(START)!=1 or original.count(END)!=1:
            raise ValueError(f"Ambiguous FBS ownership markers in {filename}")
        before, active = original.split(START)
        _, after = active.split(END)
        lines=[START,"## FBS football · 2026 season on Kalshi","",
               f"Through {issued(meta['as_of_utc'])}, the best retained football models picked **{counts(games,'winner_native_settled')} winners**, **{counts(games,'spread')} spreads** and **{counts(games,'total')} totals** across {len(games)} completed games.",""]
        if summary:
            lines += [f"On the matched paired-price games, the football winner model had {counts(games,'winner_unrestricted')}. Shorter gross payout records were "+", ".join(summary)+".",""]
        if weekly:
            lines+=["| Registered blend comparison | Selected using earlier settlements | Selected using all 2026 outcomes | Kalshi control |","|---|---:|---:|---:|",*weekly,""]
        lines += [f"The board lists {today_count} FBS games on {today.strftime('%B %d')}.",""]
        if len(by_game)==1:
            game_rows=next(iter(by_game.values()))
            first=game_rows[0]
            calls=", ".join(r["pick"] for r in game_rows if r.get("pick"))
            lines += [f"{first['away']} vs {first['home']} is the only game on the published upcoming board. Kickoff is {issued(first['scheduled_start_utc'])}. The T−15 deadline is {issued(first['cutoff_utc'])}." + (f" The published picks are **{calls}**." if calls else ""),""]
        else:
            lines += [f"The published upcoming board lists {len(by_game)} scheduled fixtures.",""]
        lines += [f"[All three season results]({stem}current/README.md) · [Upcoming picks and deadlines]({stem}current/upcoming.md) · [Forward records]({stem}forward/) · [Latest owner execution]({stem}execution-latest.md) · [Matched effects and policy comparisons]({stem}research/settlement-weekly-2026-12-06/README.md)","",END]
        replacement=before+"\n".join(lines)+after
        if replacement!=original:
            path.write_text(replacement)


if __name__ == "__main__":
    main()
