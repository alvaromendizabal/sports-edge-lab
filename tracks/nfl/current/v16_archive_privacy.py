"""Audit dated V16 downloadable HTML, CSV, JSON and ZIP projection data."""
import base64
import csv
import gzip
import io
import json
import re
from zipfile import ZipFile


FORBIDDEN = {'probability','gross_payout','yes_ask_usd','no_ask_usd','buy_price',
             'sell_price','executable_price','ticker','market_ticker','yes_ask','no_ask'}
EMBED = re.compile(r'<script\b[^>]*type=["\']application/json["\'][^>]*>(.*?)</script\s*>', re.S | re.I)


def check_json(document, label):
    stack = [document]
    while stack:
        value = stack.pop()
        if isinstance(value, dict):
            bad = set(value).intersection(FORBIDDEN)
            if bad:
                raise ValueError(f'Private fields {sorted(bad)} in dated public export {label}')
            for key, item in value.items():
                if isinstance(item,str) and (key.endswith('_gzip') or key == 'rows') and item.startswith('H4sI'):
                    stack.append(json.loads(gzip.decompress(base64.b64decode(item,validate=True))))
                else:
                    stack.append(item)
        elif isinstance(value,list):
            stack.extend(value)


def check_file(name, data, label):
    if name.endswith('.csv'):
        header = next(csv.reader(io.StringIO(data.decode('utf-8-sig'))), [])
        if FORBIDDEN.intersection(header):
            raise ValueError(f'Private columns in dated public CSV {label}')
    elif name.endswith('.json'):
        check_json(json.loads(data),label)
    elif name.endswith('.html'):
        scripts = EMBED.findall(data.decode())
        if name.endswith('index.html') and not scripts:
            raise ValueError(f'Missing inspectable public data block in {label}')
        for script in scripts:
            check_json(json.loads(script), label)


def check_dated_archives(root):
    tested=0
    for folder in sorted((root/'research').glob('v16-owner-*')):
        for path in folder.iterdir():
            if not path.is_file():
                continue
            if path.suffix == '.zip':
                with ZipFile(path) as archive:
                    for name in archive.namelist():
                        check_file(name,archive.read(name),f'{folder.name}/{path.name}/{name}')
                tested+=1
            elif path.suffix in {'.csv','.html','.json'}:
                check_file(path.name,path.read_bytes(),f'{folder.name}/{path.name}')
                tested+=1
    return tested
