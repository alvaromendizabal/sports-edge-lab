"""Reproduce the registered scores-and-fixtures projection from the original nflverse games.csv."""
import argparse
import csv
import gzip
import hashlib
import io
from pathlib import Path

source_sha = "6b9e0be79d156cc4ddc80297da4fdc0aea30fd034a3e6416424ae81574e19f11"
projected_sha = "886dea5ed585ef88e1faf185be2ba287bbe336898e0ef462d84efc43e34aa881"
fields = "game_id season week gameday gametime away_team home_team away_score home_score div_game location".split()
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("games_csv", type=Path)
p.add_argument("output", type=Path)
args = p.parse_args()
source = args.games_csv.read_bytes()
assert hashlib.sha256(source).hexdigest() == source_sha
rows = [r for r in csv.DictReader(io.StringIO(source.decode())) if 2015 <= int(r["season"]) <= 2026]
buf = io.StringIO()
writer = csv.DictWriter(buf, fields, extrasaction="ignore", lineterminator="\n")
writer.writeheader()
writer.writerows(rows)
payload = bytearray(gzip.compress(buf.getvalue().encode(), mtime=0))
payload[9] = 3
assert hashlib.sha256(payload).hexdigest() == projected_sha
args.output.write_bytes(payload)
print(f"{len(rows):,} verified fixture rows, SHA-256 {projected_sha}")
