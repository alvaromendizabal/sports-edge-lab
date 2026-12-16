from copy import deepcopy
import unittest
from season_split import LOCK_PARTS
from test_season_split import evidence
from janus import fingerprint
from verify_forward import verify, unique_object


def case():
    parts = {k: fingerprint(k) for k in LOCK_PARTS}
    f = {"lock_hash":fingerprint(parts), "project":"nfl","season":"2026","fixture":"Example", "venue":"kalshi",
         "validation_source":"kalshi","price_source":"kalshi","display_only":False,
         "market":"spread","cutoff":"T1H","design":"binary","policy":"frozen-a",
         "kind":"original","basis":"decision","target":"target-hash","side":1,
         "start":"2026-12-12T21:00Z","schedule_known":"2026-10-10T10:00Z",
         "quote":"2026-12-12T19:58Z","last_input":"2026-12-12T19:58Z",
         "computed":"2026-12-12T19:59Z","issued":"2026-12-12T20:00Z"}
    r = {"issue":f, "issue_hash":fingerprint(f), "frozen_policy":"frozen-a",
         "sealed_target":"target-hash","registered":"2025-07-01T10:00Z",
         "training_end":"2025-02-01T11:00Z","freeze":"2026-07-01T12:00Z",
         "lock":parts, "training_seasons":list(evidence().training),
         "clocked_input_seasons":list(evidence().clocked_inputs),
         "folds":[dict(origin=x.origin, training=list(x.training), fit_end=x.fit_end.isoformat(),
                       first_cutoff=x.first_cutoff.isoformat()) for x in evidence().folds],
         "training_close":"2025-03-01T00:00Z", "validation_open":"2025-09-01T00:00Z",
         "validation_close":"2026-03-01T00:00Z", "first_test_cutoff":"2026-09-01T00:00Z",
         "delivered":"2026-12-12T20:00Z","pregame_stop":"2026-12-12T21:00Z",
         "producer":"analyst","verifier":"independent","authenticated":True,"control":0}
    result = dict(outcome=1,settled="2026-12-13T01:00Z",target="target-hash")
    return {"fixture":r}, {"fixture":result}


class Independent(unittest.TestCase):
    def test_us_forward_requires_its_own_prices_and_kalshi_validation(self):
        a,b = case()
        r = a["fixture"]
        r["issue"].update(venue="polymarket_us",price_source="polymarket_us")
        r["issue_hash"] = fingerprint(r["issue"])
        self.assertEqual(verify(a,b)["panels"][0]["graded"],1)
        for change in (dict(validation_source="fanduel"),dict(price_source="kalshi"),
                       dict(display_only=True),dict(display_only=None)):
            changed = deepcopy(a)
            x = changed["fixture"]
            x["issue"].update(change)
            x["issue_hash"] = fingerprint(x["issue"])
            with self.assertRaises(ValueError):
                verify(changed,b)

    def test_verified(self):
        a, b = case()
        self.assertEqual(verify(a, b)["panels"][0]["model_only"],1)
        self.assertEqual(verify(a, {})["pending"],["fixture"])
        b["fixture"]["outcome"]="void"
        self.assertEqual(verify(a,b)["excluded"],[["fixture","void"]])

    def test_test_label_changes_grade_only(self):
        a,b = case()
        a["fixture"]["issue"]["probability"] = 0.61
        a["fixture"]["issue_hash"] = fingerprint(a["fixture"]["issue"])
        before = deepcopy(a)
        self.assertEqual(verify(a,b)["panels"][0]["correct"],1)
        b["fixture"]["outcome"] = 0
        self.assertEqual(verify(a,b)["panels"][0]["correct"],0)
        self.assertEqual(a,before)

    def test_postseason_uses_official_season(self):
        a,b = case()
        r = a["fixture"]
        for obj in (r, r["issue"], b["fixture"]):
            for k,v in obj.items():
                if isinstance(v,str) and v.startswith("2026-12"):
                    obj[k] = v.replace("2026-12","2027-01")
        r["issue_hash"] = fingerprint(r["issue"])
        self.assertEqual(verify(a,b)["panels"][0]["graded"],1)
        r["issue"]["season"] = "2027"
        r["issue_hash"] = fingerprint(r["issue"])
        with self.assertRaises(ValueError):
            verify(a,b)

    def test_partial_or_changed_lock(self):
        for key in LOCK_PARTS:
            a,b = case()
            del a["fixture"]["lock"][key]
            with self.assertRaises(ValueError):
                verify(a,b)
        a,b = case()
        a["fixture"]["lock"]["policy"] = fingerprint("changed")
        with self.assertRaises(ValueError):
            verify(a,b)

    def test_original_clock_and_verifier(self):
        for k,v in (("delivered","2026-12-12T20:01Z"),("authenticated",False),
                    ("freeze","2026-12-12T21:20Z"),("frozen_policy","bad"),
                    ("training_end","2025-11-01T00:00Z"),("freeze","2026-10-01T01:00Z"),
                    ("verifier","analyst"),("sealed_target","bad")):
            a, b = case()
            a["fixture"][k]=v
            with self.assertRaises(ValueError):
                verify(a,b)

    def test_modified_issue(self):
        a,b = case()
        a["fixture"]["issue"]["side"]=0
        with self.assertRaises(ValueError):
            verify(a,b)

    def test_missing_and_duplicate(self):
        a,b = case()
        with self.assertRaises(ValueError):
            verify({},b)
        with self.assertRaises(ValueError):
            verify(dict(a,another=deepcopy(a["fixture"])),b)
        with self.assertRaises(ValueError):
            unique_object([("fixture",1),("fixture",2)])

    def test_wrong_result(self):
        for k,v in (("outcome","push"),("target","changed"),("settled","2026-11-01T03:00Z")):
            a,b = case()
            b["fixture"][k]=v
            with self.assertRaises(ValueError):
                verify(a,b)
