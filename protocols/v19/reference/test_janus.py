import unittest
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from janus import (CUTOFFS, MARKETS, VENUES, POLICY, Offer, Snapshot, census, clocks,
                   control, issue_state, no_vig, paired, target, top_five, price_sources,
                   pooled_weights, target_sha256)
from progress import capacity, progress
from pick_panel import render

START = datetime(2026, 12, 14, 4, 0, tzinfo=timezone.utc)
KNOWN = START - timedelta(days=10)
D = START - timedelta(minutes=15)


def books(*offsets):
    return [Snapshot(D + timedelta(seconds=x), str(x)) for x in offsets]


class Timing(unittest.TestCase):
    def test_nine_times(self):
        self.assertEqual(list(CUTOFFS.values()), [2880,1440,120,60,45,30,15,10,5])
        self.assertEqual(len({t["label"] for t in POLICY["cutoffs"]}), 9)

    def test_every_boundary(self):
        for k, m in CUTOFFS.items():
            t = START - timedelta(minutes=m)
            with self.subTest(k=k):
                for x in [-1, 0, 1]:
                    s = Snapshot(t + timedelta(seconds=x), "book")
                    r = clocks(START, KNOWN, [s])[k]
                    self.assertEqual(r["closest"]["offset_seconds"], x)
                    self.assertEqual(r["decision"] is None, x > 0)

    def test_nearer_later(self):
        r = clocks(START, KNOWN, books(-240,60))["T15M"]
        self.assertEqual(r["closest"]["offset_seconds"], 60)
        self.assertEqual(r["decision"]["offset_seconds"], -240)

    def test_equidistant_earlier(self):
        r = clocks(START, KNOWN, books(60,-60))["T15M"]
        self.assertEqual(r["closest"]["offset_seconds"], -60)

    def test_approximate_clock_preserves_actual_decision_time(self):
        early = Snapshot(START-timedelta(minutes=144),"early")
        late = Snapshot(START-timedelta(hours=47,minutes=3),"late")
        rows = clocks(START,KNOWN,[early,late])
        at_two_hours = rows["T2H"]["decision"]
        self.assertTrue(at_two_hours["within_window"])
        self.assertEqual(at_two_hours["offset_seconds"],-24*60)
        self.assertIsNone(rows["T2D"]["decision"])
        later = rows["T2D"]["later_pregame"]
        self.assertTrue(later["within_window"])
        self.assertEqual(later["offset_seconds"],57*60)
        self.assertEqual(later["seconds_to_start"],(47*60+3)*60)
        self.assertFalse(rows["T15M"]["decision"]["within_window"])

    def test_sparse_archive(self):
        a = Snapshot(START-timedelta(days=7), "early")
        self.assertTrue(all(x["decision"]["snapshot"] == "early"
                            for x in clocks(START,KNOWN,[a]).values()))

    def test_rescheduled(self):
        self.assertIsNone(clocks(START,D+timedelta(seconds=5),books(125))["T15M"]["closest"])

    def test_withdrawn(self):
        w = Snapshot(D-timedelta(hours=1),"gone",withdrawn=D)
        self.assertIsNone(clocks(START,KNOWN,[w])["T15M"]["decision"])

    def test_simultaneous(self):
        a = books(0)[0]
        b = Snapshot(D,"secondary",preference=2)
        self.assertEqual(clocks(START,KNOWN,[b,a])["T15M"]["closest"]["snapshot"],"0")
        with self.assertRaises(ValueError):
            clocks(START,KNOWN,[a, Snapshot(D,"conflict")])

    def test_early_stop(self):
        self.assertIsNone(clocks(START,KNOWN,books(1),stop=D)["T15M"]["closest"])

    def test_no_live_or_future_start(self):
        self.assertIsNone(clocks(START,KNOWN,books(900,910))["T15M"]["closest"])

    def test_timezone(self):
        with self.assertRaises(ValueError):
            clocks(START.replace(tzinfo=None), KNOWN, [])

    def test_preview_and_custody(self):
        a = dict(now=D, deadline=D, start=START, freeze=KNOWN, known=KNOWN,
                 quote=D, feature=KNOWN, calculated=D, issued=D, original=True, verified=True)
        self.assertEqual(issue_state(**a),"verified")
        self.assertEqual(issue_state(**(a | {"now":KNOWN})),"preview")
        self.assertEqual(issue_state(**(a | {"replay":True})),"replay")
        for field in ("verified", "original","issued","freeze","quote","feature","calculated"):
            value = False if field in ("verified","original") else D+timedelta(seconds=1)
            self.assertEqual(issue_state(**(a | {field:value})),"unverified")


class Products(unittest.TestCase):
    def test_target_is_independent_of_grades_and_calls(self):
        row = dict.fromkeys(POLICY["target_construction"]["seal"])
        row.update(competition="nfl",season=2026,game_id="game-a",schedule_revision="1",
                   venue="draftkings",market="spread",design="main",cutoff="T15M",
                   timing_policy="on_time",observation_utc=D.isoformat(),
                   positive_side="home",negative_side="away",positive_gross="1.91",
                   negative_gross="1.90",signed_line="-3.5",settlement_predicate="home_cover",
                   evidence_scope="historical",receipt_sha256="f"*64)
        sealed = target_sha256(row)
        for outcome in (0,1):
            joined = dict(row,outcomes=outcome,grades=[outcome],model_id="changed",prediction=1)
            self.assertEqual(target_sha256(joined),sealed)
        for revision in (dict(schedule_revision="2"),dict(negative_gross="1.93"),
                         dict(signed_line="+3.5"),dict(cutoff="T5M"),
                         dict(evidence_scope="display_only"),dict(timing_policy="shifted")):
            self.assertNotEqual(target_sha256(row|revision),sealed)
        row["negative_gross"] = None
        with self.assertRaises(ValueError):
            target_sha256(row)
        row["gap_reason"] = "Second side unavailable"
        self.assertNotEqual(target_sha256(row),sealed)
        del row["negative_gross"]
        with self.assertRaises(ValueError):
            target_sha256(row)

    def test_scope(self):
        self.assertEqual(VENUES,("kalshi","polymarket_us","draftkings","fanduel"))
        for p in ("polymarket","unexpected_book"):
            with self.assertRaises(ValueError):
                target(p,"winner",[])

    def test_venue_routes(self):
        expected = dict(kalshi=("draftkings","kalshi"),polymarket_us=("fanduel","polymarket_us"),
                        draftkings=("draftkings",),fanduel=("fanduel",))
        for venue in VENUES:
            for year in range(2020,2025):
                self.assertEqual(price_sources(venue,year),expected[venue])
            source = "kalshi" if venue=="polymarket_us" else venue
            self.assertEqual(price_sources(venue,2025),(source,))
            self.assertEqual(price_sources(venue,2026),(venue,))
        for source in VENUES:
            args = dict(venue="polymarket_us",season_start=2025,validation_source=source)
            if source == "kalshi":
                self.assertEqual(top_five({"a":1},{},**args)["validation_source"],"kalshi")
            else:
                with self.assertRaises(ValueError):
                    top_five({"a":1},{},**args)

    def test_pooled_books_preserve_game_weights(self):
        rows = [("a","draftkings"),("a","fanduel"),("b","fanduel")]
        weights = pooled_weights(rows)
        self.assertEqual([weights[r] for r in rows],[0.5,0.5,1])
        for bad in [rows+[rows[0]],rows+[("b","kalshi")]]:
            with self.assertRaises(ValueError):
                pooled_weights(bad)

    def test_whole_grid(self):
        grids = [set(census(p,["same","tbd"])) for p in POLICY["projects"]]
        self.assertEqual(len(set.union(*grids)),1080)
        with self.assertRaises(ValueError):
            census("nba",["same","same"])

    def test_maximin_then_larger_then_name(self):
        rows = [Offer("s","a","1.40","9"),Offer("s","c","1.8","2.10"),
                Offer("s","d","2.20","1.80"),Offer("s","b","1.8","2.20")]
        for v in POLICY["exchanges"]:
            self.assertEqual(target(v,"spread",rows).contract,"b")

    def test_books_keep_main(self):
        a,b = Offer("s","a","1.3","3"),Offer("s","b","1.87","2",False)
        for venue in POLICY["books"]:
            self.assertEqual(target(venue,"total",[a,b]),a)
            self.assertIsNone(target(venue,"total",[b]))
            with self.assertRaises(ValueError):
                target(venue,"total",[a,Offer("s","c","1.9","2")])
            self.assertEqual(target(venue,"total",[a,b],alternate=True),b)

    def test_invalid_prices(self):
        for v in ["0","1","NaN","Infinity"]:
            with self.assertRaises(ValueError):
                target("kalshi","spread",[Offer("s","a",v,"3")])

    def test_no_mix_or_duplicate(self):
        a = Offer("s","a","2","2")
        for b in [a,Offer("t","b","2","2")]:
            with self.assertRaises(ValueError):
                target("kalshi","total",[a,b])

    def test_unbound_winner(self):
        with self.assertRaises(ValueError):
            target("kalshi","winner",[Offer("s","a","2","2"),Offer("s","b","2","2")])

    def test_control(self):
        self.assertEqual(control(Offer("s","a","2","2"),"YES","NO","NO"),"NO")
        self.assertEqual(control(Offer("s","a","1.8","2"),"YES","NO","NO"),"YES")
        self.assertEqual(no_vig(["1.91","1.91"]), (Decimal("0.5"),)*2)


class Validation(unittest.TestCase):
    def test_match_ids_not_counts(self):
        with self.assertRaises(ValueError):
            paired({"a":1},{"b":1},{"a":1})
        with self.assertRaises(ValueError):
            paired({}, {}, {})

    def test_disagreements_and_goal(self):
        t = {str(i):1 for i in range(4)}
        a,b = dict(zip(t,[1,1,0,0])),dict(zip(t,[0,1,0,1]))
        p = paired(t,a,b)
        self.assertEqual([p[k] for k in ["model_only","control_only","both_right","both_wrong","needed"]],[1]*5)
        self.assertEqual(p["graded"],4)

    def test_ranks_and_aliases(self):
        t = {str(i):1 for i in range(4)}
        a = {str(j):{k:(j>>int(k))&1 for k in t} for j in range(16)}
        a["duplicate"] = t
        a["small"] = {"0":1}
        x = top_five(t,a,season_start=2025,venue="kalshi",validation_source="kalshi")
        self.assertEqual(len(x["roles"]),5)
        self.assertEqual(x["equivalent"]["duplicate"],"15")
        self.assertEqual(x["incomplete"],["small"])
        self.assertEqual(x["roles"][0]["correct"],4)
        self.assertEqual(top_five(t,{"one":t},season_start=2025,venue="kalshi",validation_source="kalshi")["shortfall"],4)

    def test_tie_group(self):
        t = dict(a=1,b=0)
        a = {"first":dict(a=0,b=0),"second":dict(a=1,b=1)}
        p = {"second":dict(a=.9,b=.55)}
        self.assertEqual(top_five(t,a,p,season_start=2025,venue="kalshi",validation_source="kalshi")["roles"][0]["policy"],"first")
        p["first"] = dict(a=.1,b=.2)
        self.assertEqual(top_five(t,a,p,season_start=2025,venue="kalshi",validation_source="kalshi")["roles"][0]["policy"],"second")

    def test_no_abstention(self):
        with self.assertRaises(ValueError):
            top_five({"a":1},{"invalid":{"a":None}},season_start=2025,venue="kalshi",validation_source="kalshi")

    def test_validation_only(self):
        for bad in (2024,2026,(2024,2025)):
            with self.assertRaises(ValueError):
                top_five({"a":1},{},season_start=bad,venue="kalshi",validation_source="kalshi")

    def test_capacity(self):
        self.assertEqual(capacity("auto",80,64,48,48,48),42)
        self.assertEqual(capacity(2,30,64,48,48,48),2)
        self.assertEqual(capacity(24,0,64,48,48,48),0)

    def test_progress(self):
        msg=progress("3/6","2/4",48,new=24,reused=12,running=8,queued=4,active=8,admitted=12,rate=1.5)
        self.assertIn("36/48",msg)
        self.assertIn("12 left",msg)
        self.assertIn("8.0s",msg)
        with self.assertRaises(ValueError):
            progress("3/6","2/4",1,new=1,failed=1)


def example():
    teams = [{"name":n, "abbreviation":n[:2].upper(), "color":c}
             for n,c in [("Harbor","#0E5570"),("Summit","#924025")]]
    models = [dict(id=str(i), name=n, family="Example", feature_groups=["Form"])
              for i,n in enumerate(["Pace","Continuity","Depth","Possession","Form"],1)]
    def panel(v,market,k):
        sides = {"spread":["Harbor +2.5","Summit −2.5"],"total":["Over 49.5","Under 49.5"],
                 "winner":["Harbor","Summit"]}[market]
        return dict(contract=" / ".join(sides),
                    ballots=[dict(model=str(i),rank=i,leader=i==1,
                                  pick=sides[(i+VENUES.index(v))%2],state="Preview · awaiting cutoff",
                                  issue_time="Dec 1, 18:00 UTC",quote_time="Dec 1, 17:58 UTC",
                                  record=dict(correct=14-i,graded=20,finals=21,control_correct=10,
                                              validation_source="kalshi" if v=="polymarket_us" else v,
                                              cohort=f"{v}-{market}-{k}")) for i in range(1,6)])
    return dict(competition="Illustrative matchup", edition="Invented data",
                away=teams[0], home=teams[1], scheduled_start=START.isoformat(),models=models,
                venues={v:{m:{k:panel(v,m,k) for k in CUTOFFS} for m in MARKETS} for v in VENUES})


class Comparison(unittest.TestCase):
    def test_cells(self):
        g = example()
        g["private_recipe"] = "NEVER-RELEASE"
        page = render(g)
        self.assertEqual(page.count('class="panel"'),108)
        self.assertEqual(page.count('class="ballot"'),540)
        self.assertIn("Harbor +2.5",page)
        self.assertIn("Summit −2.5",page)
        self.assertIn("FanDuel 10/21",page)
        self.assertIn("13/20 matched",page)
        self.assertEqual(page.count("Kalshi 2025 validation"),270)
        self.assertNotIn("NEVER-RELEASE",page)

    def test_us_requires_correct_validation_source(self):
        g = example()
        r = g["venues"]["polymarket_us"]["spread"]["T2H"]["ballots"][0]["record"]
        r["validation_source"] = "fanduel"
        with self.assertRaises(ValueError):
            render(g)

    def test_mixed_grades(self):
        g=example()
        g["venues"]["kalshi"]["winner"]["T2D"]["ballots"][0]["record"]["cohort"]="other"
        with self.assertRaises(ValueError):
            render(g)

    def test_missing_and_escaping(self):
        g=example()
        g["venues"].pop("fanduel")
        g["models"][0]["name"]="<b>Unsafe</b>"
        page=render(g)
        self.assertNotIn("<b>Unsafe</b>",page)
        self.assertEqual(page.count("No verified cutoff record"),27)
