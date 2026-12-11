from copy import deepcopy
import unittest
from janus import fingerprint
from verify_forward import verify, unique_object


def case():
    f = {"project":"nfl","season":"2026","fixture":"Example", "venue":"kalshi",
         "market":"spread","cutoff":"T1H","design":"binary","policy":"frozen-a",
         "kind":"original","basis":"decision","target":"target-hash","side":1,
         "start":"2026-12-12T21:00Z","schedule_known":"2026-10-10T10:00Z",
         "quote":"2026-12-12T19:58Z","last_input":"2026-12-12T19:58Z",
         "computed":"2026-12-12T19:59Z","issued":"2026-12-12T20:00Z"}
    r = {"issue":f, "issue_hash":fingerprint(f), "frozen_policy":"frozen-a",
         "sealed_target":"target-hash","registered":"2026-11-01T10:00Z",
         "training_end":"2026-11-01T11:00Z","freeze":"2026-11-01T12:00Z",
         "delivered":"2026-12-12T20:00Z","pregame_stop":"2026-12-12T21:00Z",
         "producer":"analyst","verifier":"independent","authenticated":True,"control":0}
    result = dict(outcome=1,settled="2026-12-13T01:00Z",target="target-hash")
    return {"fixture":r}, {"fixture":result}


class Independent(unittest.TestCase):
    def test_verified(self):
        a, b = case()
        self.assertEqual(verify(a, b)["panels"][0]["model_only"],1)
        self.assertEqual(verify(a, {})["pending"],["fixture"])
        b["fixture"]["outcome"]="void"
        self.assertEqual(verify(a,b)["excluded"],[["fixture","void"]])

    def test_original_clock_and_verifier(self):
        for k,v in (("delivered","2026-12-12T20:01Z"),("authenticated",False),
                    ("freeze","2026-12-12T21:20Z"),("frozen_policy","bad"),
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
