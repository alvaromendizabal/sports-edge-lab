"""Recover one historical target from public sources with the verified R11 resolver."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from types import FunctionType
from urllib.request import urlopen

PACKAGE_SHA256 = 'f78221abed7bd096636b518347d4b3a350be7cbc2eb6edd3dcb33d80685ffee9'
SCHEDULE_URL = 'https://www.nfl.com/news/2025-nfl-schedule-release-cowboys-commanders-lions-vikings-netflix-christmas'
OLD_RULE = re.compile(
    r'If (?P<team>.+?) wins the (?P<a>.+?) at (?P<b>.+?) professional football game originally scheduled for '
    r'(?P<date>[A-Za-z]+ \d{1,2}, \d{4}) by more than (?P<strike>\d+(?:\.\d+)?) points, then the market resolves to Yes\.'
)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('r11_package', type=Path)
    parser.add_argument('cache', type=Path)
    args = parser.parse_args()
    if hashlib.sha256(args.r11_package.read_bytes()).hexdigest() != PACKAGE_SHA256:
        parser.error('Expected the verified R11 zipapp.')
    sys.path.insert(0, str(args.r11_package.resolve()))
    import t15_source as native
    import t15_target
    import t15_gap_recovery
    args.cache.mkdir(parents=True, exist_ok=True)
    evidence = args.cache / 'schedule2025.html'
    if not evidence.exists():
        with urlopen(SCHEDULE_URL, timeout=20) as response:
            evidence.write_bytes(response.read())
    original = evidence.read_bytes()
    if not all(token in original for token in
               [b'2025-05-14T19:38:20.755Z', b'Dallas', b'Washington', b'1 p.m.']):
        parser.error('Schedule evidence needs review.')
    sha = hashlib.sha256(original).hexdigest()
    fixture = dict(game_id='2025_17_DAL_WAS', teams=['DAL', 'WAS'], season=2025,
                   scheduled_start_utc='2025-12-25T18:00:00Z', cutoff_utc='2025-12-25T17:45:00Z',
                   schedule_known_at_utc='2025-05-14T19:38:20.755Z', schedule_source_sha256=sha,
                   schedule_revision_id='NFL-SCHEDULE-2025-05-14:' + sha)
    client = native.NativeClient(args.cache / 'native_cache', attempts=2, timeout=10, read_spacing_seconds=0.25)
    event = 'KXNFLSPREAD-25DEC25DALWAS'
    acq = native.acquire_event(event, 'KXNFLSPREAD', int(native.timestamp(fixture['cutoff_utc'])), client=client)
    acq = t15_gap_recovery.recover_event_gaps(acq, fixture, client=client, request_budget=12)
    # Apply the older verbatim terms grammar only to this historical probe.
    # The 2026 normalizer and every existing scientific result retain their original definitions.
    func = native.normalize_native_menu
    historical = FunctionType(func.__code__, dict(func.__globals__, _NFL_SPREAD_RULE=OLD_RULE), func.__name__)
    target = t15_target.resolve_target(fixture, historical(fixture, acq))
    print(json.dumps(target, indent=2, sort_keys=True))
    if target['status'] != 'VERIFIED_SELECTED_TARGET':
        raise SystemExit(2)

if __name__ == '__main__':
    main()
