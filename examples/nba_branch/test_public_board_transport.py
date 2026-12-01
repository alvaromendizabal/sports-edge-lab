"""Verify lossless board transport and exact cold/warm reconstruction."""
import base64
import gzip
import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest

from tracks.nba.current.restore_board_asset import ROOT, restore


class PublicBoardTransportTest(unittest.TestCase):
    def test_actual_json_cold_restore_and_warm_reuse(self):
        with tempfile.TemporaryDirectory() as name:
            folder=Path(name)
            for asset in ("board_asset_manifest.json","board.json.gz"):
                shutil.copyfile(ROOT/asset,folder/asset)
            self.assertEqual(restore(folder)["status"],"EXACT_ORIGINAL_RESTORED")
            self.assertEqual((folder/"board.json").read_bytes(),(ROOT/"board.json").read_bytes())
            self.assertEqual(restore(folder)["status"],"EXACT_ORIGINAL_REUSED")

    def test_corrupted_transport_cannot_overwrite_saved_data(self):
        with tempfile.TemporaryDirectory() as name:
            folder=Path(name)
            shutil.copyfile(ROOT/"board_asset_manifest.json",folder/"board_asset_manifest.json")
            (folder/"board.json.gz").write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError,"COMPRESSED_PIN"):
                restore(folder)
            self.assertFalse((folder/"board.json").exists())

    def test_standalone_html_contains_every_exact_public_value(self):
        repository=Path(__file__).resolve().parents[2]
        wrapper=(repository/"docs/nba/spread-totals/index.html").read_text()
        packed=re.search(r'const encoded="([A-Za-z0-9+/=]+)";',wrapper).group(1)
        inner=gzip.decompress(base64.b64decode(packed)).decode()
        payload=re.search(r'<script id="board-data" type="application/json">(.*?)</script>',inner,re.S).group(1)
        expected=json.loads((ROOT/"board.json").read_text())
        self.assertEqual(json.loads(payload),expected)
        self.assertEqual(json.loads(gzip.decompress((repository/"docs/nba/spread-totals/board.json.gz").read_bytes())),expected)
        self.assertIn('href="board.json.gz"',inner)


if __name__=="__main__":unittest.main()
