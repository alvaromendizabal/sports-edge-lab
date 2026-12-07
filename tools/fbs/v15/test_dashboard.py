import unittest
from dashboard import latest_issue

class DashboardIssueTests(unittest.TestCase):
    def setUp(self):
        self.first = dict(issued_utc="2026-12-07T02:00:00Z",ticker="NATIVE-39",pick="Over 38.5",
                          issue_category="early_quote_preview",challenger_pick="Under 38.5")
    def test_challenger_from_earlier_line_cannot_transfer(self):
        moved = dict(issued_utc="2026-12-07T04:00:00Z",ticker="NATIVE-38",pick="Over 37.5",
                     issue_category="early_quote_preview")
        self.assertNotIn("challenger_pick",latest_issue(self.first,moved))
    def test_two_source_views_of_same_issue_merge_by_timestamp(self):
        extra = dict(issued_utc="2026-12-06T18:00:00-08:00",ticker="NATIVE-39",pick="Over 38.5",
                     issue_category="early_quote_preview",model_probability="0.804")
        merged = latest_issue(self.first, extra)
        self.assertEqual(merged["challenger_pick"],"Under 38.5")
        self.assertEqual(merged["model_probability"],"0.804")
    def test_later_issue_using_an_older_quote_preserves_the_freshest_market(self):
        live = dict(self.first, quote_utc="2026-12-07T01:59:00Z")
        replay = dict(self.first, quote_utc="2026-12-07T01:00:00Z", issued_utc="2026-12-07T03:00:00Z")
        self.assertEqual(latest_issue(live, replay), live)

    def test_earlier_preview_cannot_displace_authenticated_cutoff(self):
        at_cutoff = dict(self.first,issue_category="at_cutoff")
        self.assertEqual(latest_issue(at_cutoff,dict(self.first,issued_utc="2026-12-07T04:00:00Z")),at_cutoff)

if __name__=="__main__":
    unittest.main()
