"""Bounded offline regression checks using the immutable R11 Sunday supplement and return."""
import copy
import json
import os
from collections import Counter
from pathlib import Path
import unittest

import t15_sunday_reuse as reuse


class SundayReuse(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive = Path(os.environ["NFL_SUNDAY_ARCHIVE"])
        cls.sources = Path(os.environ["NFL_R11_SOURCE_DIR"])
        cls.return_part = Path(os.environ["NFL_R11_RETURN_PART1"])
        cls.files = reuse.pinned_files(cls.archive, reuse.ARCHIVE_SHA256)
        cls.index = reuse.ReceiptIndex(cls.files)
        cls.laws = reuse.verified_issued_laws(cls.sources, cls.return_part)
        cls.rows = reuse.load_sunday_supplement(cls.archive, issued_laws=cls.laws)
        cls.evidence = json.loads(cls.files["refined/2026_13_DET_ATL.winner.json"])

    def test_inventory_and_postgame_guard(self):
        expected = {"winner":(11,5,7,5),"spread":(9,3,6,1),"total":(8,3,5,4)}
        for market,(selected, model_correct, graded, control_correct) in expected.items():
            rows = [r for (g,m), r in self.rows.items() if m==market]
            self.assertEqual(11,len(rows))
            self.assertEqual(selected,sum(r["target"]["selected"] is not None for r in rows))
            self.assertEqual(selected,sum("revalidated_prediction" in r for r in rows))
            self.assertEqual(graded,sum(r["model_grade"] is not None for r in rows))
            self.assertEqual(model_correct,sum(r["model_grade"] or 0 for r in rows))
            self.assertEqual(control_correct,sum(r["control_grade"] or 0 for r in rows))
        self.assertEqual(Counter({ "VERIFIED_SELECTED_TARGET":28, "PROVEN_NO_ELIGIBLE_PAIR":3, "TARGET_SELECTION_UNRESOLVED":2 }),
                         Counter(r["target"]["status"] for r in self.rows.values()))

    def test_no_supplied_law_no_model_grade(self):
        rows=reuse.load_sunday_supplement(self.archive)
        self.assertTrue(all(r["model_grade"] is None for r in rows.values()))
        self.assertEqual(18,sum(r["control_grade"] is not None for r in rows.values()))

    def test_archive_pin_and_body_tamper(self):
        with self.assertRaisesRegex(ValueError,"SUPPLEMENT_ARCHIVE_HASH"):
            reuse.pinned_files(self.archive,"f"*64)
        files=dict(self.files)
        receipt=self.index.get(self.evidence["receipts"][0])[0]
        files["objects/"+receipt["raw_sha256"]]=b'{}'
        with self.assertRaisesRegex(ValueError,"RAW_HTTP_BODY"):
            reuse.ReceiptIndex(files)

    def test_missing_historical_catalog(self):
        evidence=copy.deepcopy(self.evidence)
        evidence["receipts"]=[p for p in evidence["receipts"] if reuse.endpoint(self.index.get(p)[0])[0]!="/historical/markets"]
        with self.assertRaisesRegex(ValueError,"CATALOG_INCOMPLETE"):
            reuse.rebuild_menu(evidence,"winner",self.index)

    def test_wrong_paired_ask_rejected(self):
        evidence=copy.deepcopy(self.evidence)
        evidence["menu"]["contracts"][0]["quote"]["no_ask"]="0.0001"
        with self.assertRaisesRegex(ValueError,"INDIVIDUAL_EXACT_QUOTE"):
            reuse.rebuild_menu(evidence,"winner",self.index)


if __name__=="__main__":
    unittest.main()
