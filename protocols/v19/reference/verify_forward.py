"""Independently check exported binary decisions against frozen originals.

The caller authenticates the two input files independently before running this
read-only check. No keys, private models, provider access or training required.
"""
import argparse
from datetime import datetime, timedelta
import json
from pathlib import Path
from season_split import Evidence, Fold, label
from janus import CUTOFFS, MARKETS, POLICY, VENUES, fingerprint, utc, check_source


def stamp(t):
    return utc(datetime.fromisoformat(t.replace("Z", "+00:00")))


def verify(frozen, outcomes):
    """Input mappings are keyed by the canonical per-target row ID."""
    if not set(outcomes) <= set(frozen):
        raise ValueError("Settlement without original issue")
    evidence, counts = [], {}
    pending, excluded = [], []
    unique, locks = set(), {}
    for row, r in sorted(frozen.items()):
        original = r["issue"]
        if fingerprint(original) != r["issue_hash"]:
            raise ValueError("Changed original issue")
        project, venue, market, horizon, design, policy = (
            original[x] for x in ("project","venue","market","cutoff","design","policy"))
        if (project not in POLICY["projects"] or venue not in VENUES or
                market not in MARKETS or horizon not in CUTOFFS or not design or not policy):
            raise ValueError("Invalid issue scope")
        check_source(venue,2025,original.get("validation_source"))
        check_source(venue,2026,original.get("price_source"))
        if original.get("display_only") is not False:
            raise ValueError("An original issue must explicitly exclude display-only evidence")
        if original["kind"] != "original" or original["basis"] != "decision":
            raise ValueError("Cannot admit a preview or replay")
        if r["frozen_policy"] != policy or r["sealed_target"] != original["target"]:
            raise ValueError("Changed policy or target")
        group = (project, original["season"], venue, market, horizon, design, policy)
        unit = (*group, original["fixture"])
        if unit in unique:
            raise ValueError("Repeated game for this policy and panel")
        unique.add(unit)
        start, known, quote, features, calculated, issued = (
            stamp(original[k]) for k in ("start","schedule_known","quote","last_input",
                                         "computed","issued"))
        deadline = start - timedelta(minutes=CUTOFFS[horizon])
        sealed = stamp(r["registered"])
        trained, freeze, delivered = (stamp(r[k]) for k in ("training_end","freeze","delivered"))
        if str(original["season"]).replace("–", "-") != label(project, 2026):
            raise ValueError("Only the official 2026 season is test")
        folds = tuple(Fold(f["origin"], tuple(f["training"]), stamp(f["fit_end"]),
                           stamp(f["first_cutoff"])) for f in r["folds"])
        split = Evidence(tuple(r["training_seasons"]), tuple(r["clocked_input_seasons"]),
                         folds, *(stamp(r[k]) for k in ("training_close", "validation_open",
                                                       "validation_close", "first_test_cutoff")))
        split.check_lock(trained, freeze, r["lock"], original["lock_hash"])
        binding = (original["lock_hash"], freeze, trained, split)
        if locks.setdefault(group, binding) != binding:
            raise ValueError("Pipeline changed during test")
        if not (max(sealed,trained) <= freeze <= calculated <= issued <= delivered
                <= deadline < start and split.first_test_cutoff <= deadline
                and known <= quote <= calculated
                and features <= calculated and delivered < stamp(r["pregame_stop"])):
            raise ValueError("Leakage or late delivery")
        if r["producer"] == r["verifier"] or r["authenticated"] is not True:
            raise ValueError("Independent custody required")
        if any(type(v) is not int or v not in (0,1) for v in (original["side"],r["control"])):
            raise ValueError("Missing forced side")
        if row not in outcomes:
            pending.append(row)
            continue
        result = outcomes[row]
        if result["target"] != r["sealed_target"] or stamp(result["settled"]) <= delivered:
            raise ValueError("Incorrect settlement identity or clock")
        outcome = result["outcome"]
        if outcome in ("void", "tie", "push", "nonbinary"):
            if outcome == "push" and venue == "kalshi":
                raise ValueError("Invalid push on Kalshi")
            excluded.append([row, outcome])
            continue
        if type(outcome) is not int or outcome not in (0,1):
            raise ValueError("Not a settled binary question")
        a,b = original["side"] == outcome,r["control"] == outcome
        bucket = counts.setdefault(group,dict(graded=0, correct=0, control=0,
                                             model_only=0, control_only=0))
        for key, delta in zip(bucket,(1,a,b,a and not b,b and not a)):
            bucket[key] += int(delta)
        evidence.append([row,r["issue_hash"],r["sealed_target"],outcome,a,b])
    return {"panels":[dict(group=list(g),**v) for g,v in sorted(counts.items())],
            "pending":pending,"excluded":excluded,"verified_grade_sha256":fingerprint(evidence)}


def unique_object(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return dict(pairs)


if __name__ == "__main__":
    command = argparse.ArgumentParser(description=__doc__)
    command.add_argument("originals",type=Path)
    command.add_argument("settlements",type=Path)
    files = command.parse_args()
    print(json.dumps(verify(*(json.loads(f.read_text(),object_pairs_hook=unique_object)
                              for f in (files.originals,files.settlements))),indent=2))
