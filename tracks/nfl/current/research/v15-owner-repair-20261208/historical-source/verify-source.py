#!/usr/bin/env python3
"""Verify private owner raw evidence against the public historical source receipt."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
from datetime import datetime
import gzip
import hashlib
import io
import json
from pathlib import Path
import zipfile

PREFIX = 'projects/nfl/v15/three-market/provenance/'
RECOVERY = PREFIX + 'paid-historical-recovery/20261208-source-r1/raw/'
DALLAS = PREFIX + 'latest-at-or-before/dallas-winner/'
MARKETS = {'winner': {'h2h'}, 'spread': {'spreads', 'alternate_spreads'}, 'total': {'totals', 'alternate_totals'}}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def utc(value):
    stamp = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if stamp.utcoffset() is None:
        raise ValueError('Missing UTC offset')
    return stamp


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def unpack(raw, expected_archive):
    require(sha(raw) == expected_archive, 'Archived response hash mismatch')
    wrapped = json.loads(gzip.decompress(raw))
    receipt = wrapped['receipt']
    body = wrapped['body'].encode()
    require(receipt['provider'] == 'The Odds API' and receipt['bookmaker'] == 'kalshi'
            and receipt['status'] == 200 and receipt['method'] == 'GET'
            and receipt['params']['bookmakers'] == 'kalshi', 'Unexpected source identity')
    require(sha(body) == receipt['raw_sha256'], 'Provider body hash mismatch')
    require(utc(receipt['request_started_utc']) <= utc(receipt['received_utc']), 'Receipt clock inversion')
    return json.loads(body), receipt


def count_tickers(event, market):
    paired = set()
    for book in event['bookmakers']:
        if book['key'] != 'kalshi':
            continue
        for block in book['markets']:
            if block['key'] not in MARKETS[market]:
                continue
            labels = defaultdict(set)
            for offer in block['outcomes']:
                if offer.get('sid'):
                    labels[offer['sid']].add(offer['name'])
            paired.update(t for t, names in labels.items() if len(names) > 1)
    return len(paired)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--public-dir', type=Path, default=Path(__file__).resolve().parent)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--s3-bucket', help='Owner evidence bucket, using its existing AWS access')
    source.add_argument('--private-root', type=Path, help='Local directory mirroring the private S3 object keys')
    args = parser.parse_args()
    if args.s3_bucket:
        import boto3
        client = boto3.client('s3', region_name='us-west-2')

        def read(key):
            with client.get_object(Bucket=args.s3_bucket, Key=key)['Body'] as body:
                return body.read()
    else:
        def read(key):
            return (args.private_root / key).read_bytes()

    summary = json.loads((args.public_dir / 'source-receipt.json').read_bytes())
    with (args.public_dir / '2025-source-frames.csv').open(newline='') as file:
        rows = list(csv.DictReader(file))
    require(len({r['request_id'] for r in rows}) == len(rows) == summary['additional_2025_unique_archived_frames'], 'Frame census mismatch')

    def verify(row):
        doc, receipt = unpack(read(RECOVERY + row['request_id'] + '.json.gz'), row['archive_sha256'])
        require(receipt['request_id'] == row['request_id'] and receipt['raw_sha256'] == row['response_sha256'], 'Request identity mismatch')
        require(doc['data']['id'] == row['provider_event_id'] and doc['timestamp'] == row['provider_snapshot_utc']
                and utc(doc['timestamp']) <= utc(row['requested_utc']), 'Historical snapshot identity mismatch')
        for market in MARKETS:
            required = row[market + '_tickers_with_opposing_outcomes']
            if required:
                require(count_tickers(doc['data'], market) == int(required), 'Opposing ticker count differs')
        if row['source'] != 'subscription':
            return 0
        headers = {k.lower(): v for k, v in receipt['headers'].items()}
        require(int(headers['x-requests-last']) == int(row['provider_reported_new_credits']), 'Credit count differs')
        return int(headers['x-requests-last'])

    with ThreadPoolExecutor(max_workers=6) as pool:
        credits = sum(pool.map(verify, rows))
    require(credits == summary['provider_reported_credits'], 'Campaign credit count differs')
    wanted = summary['dallas_winner_archive_sha256']
    raw = read(DALLAS + wanted + '/audit.zip')
    require(sha(raw) == wanted, 'Dallas archive hash mismatch')
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        frames = [unpack(archive.read(name), Path(name).name.split('.')[0])[0] for name in archive.namelist() if name.endswith('.json.gz')]
    frames.sort(key=lambda f: utc(f['timestamp']))
    require(len(frames) == summary['dallas_verified_contiguous_archival_frames'], 'Dallas coverage mismatch')
    require(all(a['timestamp'] == b['previous_timestamp'] for a, b in zip(frames, frames[1:])), 'Broken Dallas predecessor chain')
    require(all(count_tickers(f['data'], 'winner') == 0 for f in frames), 'Dallas opposing winner pair visible')
    require(frames[-1]['timestamp'] == summary['dallas_latest_t15_eligible_snapshot']
            and frames[-1]['next_timestamp'] == summary['dallas_first_ineligible_snapshot'], 'Dallas cutoff bracket changed')
    print(json.dumps({'verified_2025_frames': len(rows), 'charged_credits': credits, 'verified_dallas_frames': len(frames),
                      'verified_dallas_adjacencies': len(frames)-1, 'new_quote_requests': 0}, sort_keys=True))


if __name__ == '__main__':
    main()
