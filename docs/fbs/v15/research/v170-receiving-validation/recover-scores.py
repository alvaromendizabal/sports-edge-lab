"""Reconstruct the original public scoreboard editions from pinned GitHub commits."""
import csv
import gzip
import hashlib
import io
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen

def recover(entry):
    label, source = entry
    year = source['season']
    url = 'https://raw.githubusercontent.com/sportsdataverse/cfbfastR-data/{}/schedules/csv/cfb_schedules_{}.csv'.format(source['commit'], year)
    with urlopen(Request(url, headers={'User-Agent':'Sports-Edge-Lab-FBS'}), timeout=45) as response:
        raw = response.read()
    if hashlib.sha256(raw).hexdigest() != source['sha256']:
        raise ValueError(f'Score edition hash failed for {label}')
    rows = list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))
    return label, dict(source, rows=rows)

if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    catalog=json.loads((root/'receiving-score-sources.json').read_text())
    with ThreadPoolExecutor(max_workers=6) as readers:
        result = dict(readers.map(recover,sorted(catalog.items())))
    encoded=json.dumps(result,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
    (root/'score-vintages.json.gz').write_bytes(gzip.compress(encoded,mtime=0))
