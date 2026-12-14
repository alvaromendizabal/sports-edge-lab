"""Exercise the real catalog and isolated candidate edits without modifying the site."""
import copy
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

import publish as p


HERE = Path(__file__).resolve().parent
SITE = Path(sys.argv.pop(1)) if __name__=="__main__" and len(sys.argv)>1 else HERE.parents[2]/"docs/nfl/v17"
ROOT = SITE/"stories"


class CatalogTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = p.registry(SITE)
        cls.book = p.validate(SITE)
        cls.media = {f.relative_to(ROOT).as_posix(): f.read_bytes()
                     for folder in ("graphics","thumbs","covers") for f in (ROOT/folder).rglob("*") if f.is_file()}

    def check(self, book=None, media=None, registry=None, online=False):
        media = self.media if media is None else media
        return p.check(book or self.book,registry or self.registry,lambda path:media.get(path,b""),online)

    def test_launch_cohort(self):
        originals = {"detroit-injury-replacements": [12], "rams-at-49ers": [6],
                     "vikings-at-patriots": [5], "giants-at-seahawks": [4]}
        stories = {s["slug"]:s for s in self.book["stories"]}
        self.assertEqual({key:[len(e["cards"]) for e in stories[key]["editions"]]
                          for key,lengths in originals.items()}, originals)
        rams = stories["rams-at-49ers"]["editions"][0]["cards"]
        self.assertEqual([c.get("share_id",c["position"]) for c in rams], [1,2,3,4,6,7])
        self.assertEqual(stories["rams-at-49ers"]["cover_graphic"],3)
        self.assertEqual(stories["detroit-injury-replacements"]["fixture"],None)
        self.assertEqual(stories["rams-at-49ers"]["editions"][0]["id"],"field-notes")
        self.assertEqual(stories["vikings-at-patriots"]["editions"][0]["cards"][-1]["title"],
                         "The missing starters.")
        self.assertEqual(stories["giants-at-seahawks"]["fixture"],"2026_14_NYG_SEA")
        self.assertEqual([c["title"] for c in stories["giants-at-seahawks"]["editions"][0]["cards"]],
                         ["Does flying west cost wins?", "Scoring drops in Seattle.",
                          "Five trips. Zero halftime leads.", "Can the Giants run on Seattle?"])
        self.assertEqual(len(self.check()),len(self.media))

    def test_invalid_catalogs(self):
        def test(path,value):
            book=copy.deepcopy(self.book)
            holder=book["stories"][0]
            for part in path[:-1]:
                holder=holder[part]
            holder[path[-1]]=value
            with self.subTest(path=path,value=value), self.assertRaises(p.Invalid):
                self.check(book)
        card=["editions",0,"cards",0]
        for path, value in [
            (["route"],"#tab=desk"),(["slug"],"../unsafe"),(["type"],"Bad Id"),(["teams"],["ZZ"]),
            (["teams"],["DET","DET"]),(["fixture"],"2026_14_XXX_SF"),(["week"],0),
            (["edition_date_pt"],"2026-02-31"),(["edition_date_pt"],"2025-12-10"),
            (["sources"],[["Unknown","https://localhost/q"]]),(["sources"],[["Relative","../draft"]]),
            (["sources"],[["Scheme","javascript:alert(1)"]]),(["sources"],[["Signed","https://site.com?q=1&token=123"]]),
            (["editions"],[]),(["editions",0,"id"],"bad/id"),(["cover_graphic"],0),
            (card+["title"],"<script>"),(card+["position"],9),(card+["alt"]," \t"),
            (card+["sha256"],"0000"),(card+["height"],0),(card+["path"],"../no.png"),
            (card+["thumb"],"thumbs/missing.webp"),(card+["private_notes"],"not for export")]:
            test(path,value)

    def test_fixture(self):
        for key,val in (("game_date_pt","2026-12-12"),("teams",["SF","LA"]),("edition_date_pt","2026-12-14"),("week",12)):
            book=copy.deepcopy(self.book)
            r=next(s for s in book["stories"] if s["slug"]=="rams-at-49ers")
            r[key]=val
            r["route"]=p.route(r)
            with self.subTest(key=key), self.assertRaises(p.Invalid):
                self.check(book)

    def test_duplicates(self):
        book=copy.deepcopy(self.book)
        book["stories"].append(book["stories"][0])
        with self.assertRaisesRegex(p.Invalid,"duplicate story"):
            self.check(book)
        book=copy.deepcopy(self.book)
        editions=book["stories"][0]["editions"]
        editions.append(editions[0])
        with self.assertRaisesRegex(p.Invalid,"duplicate edition"):
            self.check(book)
        book=copy.deepcopy(self.book)
        cards=(c for s in book["stories"] for e in s["editions"] for c in e["cards"])
        a,b=next(cards),next(cards)
        duplicate={**self.media,b["path"]:self.media[a["path"]]}
        b["sha256"]=a["sha256"]
        with self.assertRaisesRegex(p.Invalid,"duplicate PNG"):
            self.check(book,duplicate)

    def test_broken_media(self):
        for ext in [".png",".webp"]:
            broken=dict(self.media)
            name=next(k for k in broken if k.endswith(ext))
            broken.pop(name)
            with self.assertRaises(p.Invalid):
                self.check(media=broken)
        sample=next(v for k,v in self.media.items()if k.endswith(".png"))
        with self.assertRaises(p.Invalid):
            p.png(sample[:-3],"cut-off image")

    def test_outage(self):
        with patch.object(p,"probe",side_effect=OSError("offline")):
            with self.assertRaisesRegex(p.Invalid,"source links unavailable"):
                self.check(online=True)

    def test_rollover(self):
        with tempfile.TemporaryDirectory() as temp:
            snapshots=Path(temp)
            p.archive_fixtures(SITE,2026,folder=snapshots)
            before=self.registry[0]
            after=p.with_history({"2027_01_LA_SF":{}},snapshots)
            for key in ("2026_14_LA_SF","2026_14_MIN_NE","2026_14_NYG_SEA"):
                self.assertEqual(before[key]["kickoff_utc"],after[key]["kickoff_utc"])
            self.assertEqual(p.with_history({"2026_14_LA_SF":{}},snapshots),{"2026_14_LA_SF":{}})

    @unittest.skipUnless(shutil.which("magick") or shutil.which("convert"), "ImageMagick required for new thumbnails")
    def test_example(self):
        with tempfile.TemporaryDirectory() as temp:
            stage=Path(temp)
            dest=stage/"stories"
            dest.mkdir()
            book=copy.deepcopy(self.book)
            source=next(s for s in book["stories"] if s["slug"]=="detroit-injury-replacements")
            book["stories"]=[s for s in book["stories"] if s["slug"]=="rams-at-49ers"]
            book["season"],book["week"]=2026,14
            for name,b in self.media.items():
                if "/rams-at-49ers/" in name or name=="covers/rams-at-49ers.webp":
                    target=dest/name
                    target.parent.mkdir(parents=True,exist_ok=True)
                    target.write_bytes(b)
            catalog=dest/"catalog.json"
            catalog.write_text(json.dumps(book),encoding="utf-8")
            sample=stage/"incoming"/"story.json"
            sample.parent.mkdir()
            shutil.copyfile(HERE/"example/story.json",sample)
            before=catalog.read_bytes()
            with self.assertRaisesRegex(p.Invalid,"missing or unsafe image"):
                p.publish(stage,add=sample,registry_dir=SITE)
            self.assertEqual(catalog.read_bytes(),before)
            for i,card in enumerate(source["editions"][0]["cards"][:2],1):
                (sample.parent/f"{i:02d}.png").write_bytes(self.media[card["path"]])
            result=p.publish(stage,add=sample,registry_dir=SITE)
            self.assertEqual(result["stories"][1:],book["stories"])
            self.assertEqual(p.validate(stage,registry_dir=SITE),result)
            before=catalog.read_bytes()
            with self.assertRaisesRegex(p.Invalid,"duplicate story"):
                p.publish(stage,add=sample,registry_dir=SITE)
            self.assertEqual(catalog.read_bytes(),before)


if __name__=="__main__":
    unittest.main()
