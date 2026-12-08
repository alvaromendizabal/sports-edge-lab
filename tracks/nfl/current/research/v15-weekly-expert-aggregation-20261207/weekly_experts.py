"""Weekly, source-balanced aggregation of time-eligible archived NFL votes."""
import gzip
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

import numpy as np
from menu_consensus import GRADED, interval, read, sha, stamp, write
from saved_weekly_live import original_terms

REGISTER = "4da0063d0227c1e266c344974df6f701b26b151f"
CAPSULE = "243b58c9488a42b342875b1cf8abde8c73d5d4b7c7d399a4f2838fdd0f7c904b"
RULES = [(window, rate) for window in ("expanding", "four-week half-life") for rate in (0, 0.125, 0.25, 0.5)]
PRIMARY = RULES.index(("expanding", 0.25))
RULE_NAMES = [f"{window} / {rate:g}" for window, rate in RULES]
SELECTOR = "Earlier-settled weekly selector"


def week_clocks(ledger):
    locks = {}
    for row in ledger:
        if row["season"] != "2026":
            continue
        week = int(row["week"])
        cutoff = stamp(row["cutoff_utc"])
        snapshot = stamp(row["provider_snapshot_utc"]) if row["ticker"] and row["provider_snapshot_utc"] else cutoff
        lock = min(cutoff, snapshot)
        locks[week] = min(lock, locks.get(week, lock))
    return locks


def bound_panel(rows, registered, policies, terms):
    locations = {r["game"]: (i, r) for i, r in enumerate(registered)}
    if len(locations) != len(registered):
        raise ValueError("Duplicate registered fixture")
    controls, matched = [], []
    for row in rows:
        yes, no = (1 / Fraction(row[k]) for k in ("yes_gross", "no_gross"))
        ctrl = yes > no
        controls.append(ctrl)
        if ctrl != (row["control_side"] == "YES"):
            raise ValueError("Shorter payout and control disagree")
        game = row["game_id"]
        cutoff, snapshot, settle = map(stamp, (row["cutoff_utc"], row["provider_snapshot_utc"], row["settlement_utc"]))
        if not snapshot <= cutoff < settle or row["settled_native_side"] not in ("YES", "NO"):
            raise ValueError("Invalid settlement or cutoff")
        pos = -1
        if game in locations:
            idx, original = locations[game]
            hashes = terms.get((game, row["market"]), [])
            hashes = [hashes] if isinstance(hashes, str) else hashes
            if (row["native_exact_eligible"] == "True" and cutoff == snapshot == stamp(original["cutoff"])
                    and row["ticker"] == original["ticker"] and (yes, no) == (Fraction(original["yes"]), Fraction(original["no"]))
                    and set(hashes).intersection(row["native_terms_sha256"].split("|"))):
                pos = idx
        if (pos >= 0) != (row["incumbent_input"] == "registered original votes matched"):
            raise ValueError("Archived contract binding differs from verified ledger")
        matched.append(pos)
    controls = np.array(controls, dtype=bool)
    votes = [controls.copy()]
    names = ["Kalshi fixed control"]
    families = ["Kalshi fixed control"]
    for policy in policies:
        if len(policy["side"]) != len(registered) or len(policy["direct"]) != len(registered):
            raise ValueError("Archived setting lacks aligned opinions")
        votes.append([policy["side"][idx] == "1" if idx >= 0 and policy["direct"][idx] == "1" else bool(controls[i])
                      for i, idx in enumerate(matched)])
        names.append(policy["id"])
        families.append(policy["id"].split("|")[1])
    if len(names) != len(set(names)):
        raise ValueError("Duplicate original setting")
    frequencies = Counter(families)
    log_prior = np.array([-np.log(frequencies[name]) for name in families])
    return np.array(votes, dtype=bool), controls, names, log_prior, len(frequencies)


def predict_weeks(votes, controls, truth, weeks, times, locks, market, names, prior):
    guesses = np.tile(controls, (len(RULES) + 1, 1))
    correct_excess = (votes == truth).astype(float) - (controls == truth).astype(float)
    freezes = []
    for week in sorted(set(weeks.tolist())):
        lock = locks[week]
        train = np.array([i for i, t in enumerate(times) if weeks[i] < week and t < lock], dtype=int)
        held = np.flatnonzero(weeks == week)
        base = dict(market=market, week=int(week), freeze_utc=lock.isoformat(), prior_graded=len(train),
                    latest_prior_settlement_utc=max((times[i].isoformat() for i in train), default=""), held=len(held))
        for k, (window, rate) in enumerate(RULES):
            decay = np.ones(len(train)) if window == "expanding" else 0.5 ** ((week - weeks[train]) / 4)
            score = prior + rate * np.sum(correct_excess[:, train] * decay, axis=1)
            mass = np.exp(score - np.max(score))
            mass /= mass.sum()
            chance = np.sum(votes[:, held] * mass[:, None], axis=0)
            guesses[k, held] = np.where(np.abs(chance - .5) <= 1e-12, controls[held], chance > .5)
            freezes.append(dict(**base, rule=RULE_NAMES[k], top_expert=names[int(np.argmax(mass))],
                                weight_sha256=sha(mass.astype("<f8").tobytes()), selected_rule=""))
        order = [PRIMARY] + [k for k in range(len(RULES)) if k != PRIMARY]
        choice = max(order, key=lambda k: int(np.sum(guesses[k, train] == truth[train]))) if len(train) >= 25 else PRIMARY
        guesses[-1, held] = guesses[choice, held]
        freezes.append(dict(**base, rule=SELECTOR, top_expert="", weight_sha256="", selected_rule=RULE_NAMES[choice]))
    return guesses, freezes


def run(public, bundle, out=None):
    public = Path(public)
    out = Path(out) if out is not None else public
    out.mkdir(parents=True, exist_ok=True)
    data = bundle.read("validation-input.json.gz")
    if sha(data) != CAPSULE:
        raise ValueError("Unrecognized archived opinions")
    raw = json.loads(gzip.decompress(data))
    terms = original_terms(bundle)
    ledger_file = public / "asof-t15-ledger.csv"
    ledger = read(ledger_file)
    locks = week_clocks(ledger)
    scores, freezes, held = [], [], []
    counts = {}
    for market in ("winner", "spread", "total"):
        rows = sorted((r for r in ledger if r["season"] == "2026" and r["market"] == market and r["status"] in GRADED),
                      key=lambda r: (stamp(r["cutoff_utc"]), r["game_id"]))
        if not rows or len({r["game_id"] for r in rows}) != len(rows):
            raise ValueError(f"Missing or duplicated eligible {market} population")
        policies = sorted((p for p in raw["policies"][market] if p["id"].endswith("|ORIGINAL") and p["category"] != "negative_control"),
                          key=lambda p: p["id"])
        votes, controls, names, prior, families = bound_panel(rows, raw["rows"][market], policies, terms)
        weeks = np.array([int(r["week"]) for r in rows])
        times = [stamp(r["settlement_utc"]) for r in rows]
        truth = np.array([r["settled_native_side"] == "YES" for r in rows])
        guesses, weekly = predict_weeks(votes, controls, truth, weeks, times, locks, market, names, prior)
        freezes.extend(weekly)
        counts[market] = {"registered_settings": len(policies), "sources_including_control":families, "held":len(rows)}
        for j, name in enumerate(RULE_NAMES + [SELECTOR]):
            for i, row in enumerate(rows):
                held.append(dict(game_id=row["game_id"], market=market, week=int(weeks[i]), rule=name, ticker=row["ticker"],
                                 cutoff_utc=row["cutoff_utc"], quote_utc=row["provider_snapshot_utc"], freeze_utc=locks[weeks[i]].isoformat(),
                                 certified=row["native_marketwide_certified"], pick="YES" if guesses[j, i] else "NO",
                                 control=row["control_side"], result=row["settled_native_side"], settlement_utc=row["settlement_utc"]))
            for pop in ("observed", "certified"):
                subset = [i for i, row in enumerate(rows) if pop == "observed" or row["native_marketwide_certified"] == "True"]
                if not subset:
                    continue
                pair = [dict(week=int(weeks[i]), model_correct=int(guesses[j, i] == truth[i]),
                             control_correct=int(controls[i] == truth[i])) for i in subset]
                a, b = sum(r["model_correct"] for r in pair), sum(r["control_correct"] for r in pair)
                n = len(pair)
                lo, hi, dlo, dhi = interval(pair)
                scores.append(dict(season=2026, market=market, population=pop, rule=name,
                                   class_of_rule=("primary" if j == PRIMARY else "earlier-settled selector" if name == SELECTOR else "sensitivity"),
                                   correct=a, graded=n, matched_kalshi_correct=b, accuracy=round(a/n,7),
                                   model_only=sum(r["model_correct"] > r["control_correct"] for r in pair),
                                   control_only=sum(r["model_correct"] < r["control_correct"] for r in pair),
                                   additional_correct_for_70=max(0,(7*n+9)//10-a), wilson_low=lo,wilson_high=hi,
                                   paired_week_low=dlo,paired_week_high=dhi))
    outputs = {"weekly-expert-scores.csv":scores,"weekly-expert-freezes.csv":freezes,"weekly-expert-held.csv":held}
    for file, records in outputs.items():
        write(out / file, records)
    receipt = dict(registration=REGISTER, archived_opinions_sha256=CAPSULE, market_sources=counts,
                   scorecards=len(scores), weekly_freezes=len(freezes), contract_calls=len(held),
                   outputs={f:sha((out/f).read_bytes()) for f in outputs}, exposure="2026 held weekly; hypothesis selection exposed; no original prospective issue")
    (out/"weekly-expert-receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
    return receipt
