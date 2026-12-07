"""Evaluate a frozen V158 challenger on an independently selected native contract."""
import re
from datetime import datetime, timedelta
from decimal import Decimal
from fractions import Fraction
from public_score_lookup import lookup_forecast

TARGETS = {
    "winner": "FBS_WINNER_T15_MIN186_UNCAPPED_R1",
    "winner_unrestricted": "FBS_WINNER_T15_HOME_CONTRACT_ALL_PRICES_R1",
    "spread": "V14_T15_MIN186_UNCAPPED_R1",
    "total": "FBS_TOTAL_T15_MIN186_UNCAPPED_R1",
}


def utc(value):
    stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if stamp.utcoffset() != timedelta(0):
        raise ValueError("Expected a UTC source clock")
    return stamp


def exact(value):
    if not isinstance(value, (str, int, Fraction)) or isinstance(value, bool):
        raise ValueError("Expected exact decimal or rational input")
    return Fraction(value)


def pick_label(contract, side):
    key = side.lower()
    if contract.get(key + "_label"):
        return contract[key + "_label"]
    kind = contract["kind"]
    if kind == "total":
        line = exact(contract["threshold"])
        predicate = contract["predicate"]
        if side == "YES":
            title = "At least" if line.denominator == 1 and predicate != "gt" else "Over"
        else:
            title = "At most" if line.denominator == 1 and predicate == "gt" else "Under"
        return title + " " + str(contract["threshold"])
    team = contract[key + "_team"]
    if kind != "spread":
        return team
    h = exact(contract[key + "_handicap"])
    return f"{team} {Decimal(h.numerator)/Decimal(h.denominator):+f}"


def lookup_challenger(tape, native_contract):
    """Return the precommitted recipe's side and exact native-ask blend at a confirmed strike."""
    kind = native_contract["kind"]
    if native_contract["target_id"] != TARGETS.get(kind):
        raise ValueError("Native contract and frozen target revision differ")
    game_id = tape["game_id"] if "game_id" in tape else tape["first_game"]
    if str(game_id) != str(native_contract["game_id"]):
        raise ValueError("Frozen challenger fixture differs")
    cutoff = utc(tape["cutoff_utc"])
    if (utc(native_contract["cutoff_utc"]) != cutoff or utc(tape["scheduled_start_utc"]) - cutoff != timedelta(seconds=900)
        or max(utc(tape["frozen_utc"]), utc(tape["score_input_cutoff_utc"]), utc(tape["original_score_precommit_utc"])) >= cutoff):
        raise ValueError("Invalid forecast vintage or decision clock")
    if native_contract.get("status","selected") != "selected":
        raise ValueError("A selected contract is required")
    yes, no = (exact(native_contract[k + "_ask"]) for k in ("yes", "no"))
    if not (0 < yes <= 1 and 0 < no <= 1):
        raise ValueError("Native paired asks must be in dollars per dollar of settlement")
    if kind != "winner_unrestricted" and min(1 / yes, 1 / no) < Fraction(93, 50):
        raise ValueError("Contract fails the both-side payout floor")
    if kind == "winner_unrestricted" and native_contract.get("yes_team") != tape["home"]:
        raise ValueError("The all-price winner comparison uses the native home-team YES contract")
    recipe = tape["prospective_recipes"][kind]
    form = re.fullmatch(r"(trees2020_local160)/weight=(1/4|1/2|3/4|1)/offset=(-1/10|0|1/10)", recipe)
    if not form or form.group(1) != tape["model"]:
        raise ValueError("Unknown frozen score recipe")
    weight, offset = map(Fraction, form.groups()[1:])
    lookup = dict(tape, game_id=game_id, policy_id=tape["model"],
        score_precommitted_utc=tape["original_score_precommit_utc"], published_lookup_created_utc=tape["frozen_utc"])
    score = lookup_forecast(lookup, native_contract)
    # Historical inputs are the stored shortest-decimal representation of the empirical model output.
    model_prob = Fraction(str(float(Fraction(score["probability_yes_exact"]))))
    adjusted = max(0, min(1, model_prob + offset))
    blended = weight * adjusted + (1 - weight) * yes / (yes + no)
    side = "YES" if blended > Fraction(1, 2) else "NO"
    chosen = blended if side == "YES" else 1 - blended
    return dict(kind=kind, game_id=str(native_contract["game_id"]), target_id=TARGETS[kind],
        ticker=native_contract["ticker"], model_id=tape["model"], recipe=recipe,
        forecast_commitment_utc=tape["original_score_precommit_utc"], policy_frozen_utc=tape["frozen_utc"],
        probability_yes_exact=str(blended), probability_yes=float(blended),
        pick_probability_exact=str(chosen), pick_probability=float(chosen),
        score_probability_yes_exact=score["probability_yes_exact"], side=side, pick=pick_label(native_contract, side))
