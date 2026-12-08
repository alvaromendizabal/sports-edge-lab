"""Apply dated subscriber observations for the same game, market and official cutoff."""
import argparse
import csv
import datetime as dt
import gzip
import io
from pathlib import Path

FIELDS = {
    'provider_event_id': 'provider_event_id', 'provider_ticker': 'ticker',
    'provider_snapshot_utc': 'snapshot', 'provider_quote_utc': 'quote',
    'provider_line': 'line', 'provider_yes_label': 'yes_label',
    'provider_no_label': 'no_label', 'provider_yes_gross': 'yes_gross',
    'provider_no_gross': 'no_gross', 'provider_source_sha256': 'provider_source_sha256'
}

def clock(value):
    return dt.datetime.fromisoformat(value.replace('Z', '+00:00'))

def read(path):
    opener = gzip.open if path.suffix == '.gz' else open
    with opener(path, 'rt', encoding='utf-8', newline='') as source:
        return list(csv.DictReader(source))

def apply(source, observations, output):
    rows = read(source)
    by_market = {(r['game_id'], r['market']):r for r in rows}
    if len(by_market) != len(rows):
        raise ValueError('Duplicate fixture-market row in the season directory')
    for price in read(observations):
        row = by_market[price['game_id'], price['market']]
        if clock(row['exact_cutoff_utc']) != clock(price['cutoff']):
            raise ValueError('The subscriber and fixture cutoffs differ')
        if not clock(price['quote']) <= clock(price['snapshot']) <= clock(price['cutoff']):
            raise ValueError('The observation is ineligible at the official cutoff')
        for target, member in FIELDS.items():
            if row[target] and row[target] != price[member]:
                raise ValueError(f'Existing evidence differs for {price["game_id"]}, {target}')
            row[target] = price[member]
    buf = io.StringIO(newline='')
    writer = csv.DictWriter(buf, fieldnames=rows[0].keys(), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    payload = buf.getvalue().encode('utf-8')
    output.write_bytes(gzip.compress(payload,mtime=0) if output.suffix == '.gz' else payload)

if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('source','observations','output'):
        parser.add_argument('--'+key,type=Path,required=True)
    args=parser.parse_args()
    apply(args.source,args.observations,args.output)
