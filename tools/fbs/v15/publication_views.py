"""Render current public FBS pages from a hash-verified immutable owner bundle."""
import csv
import gzip
import hashlib
import io
import json
import re
import tempfile
import zipfile
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

try:
    import fbs_public_dashboard as dashboard
except ModuleNotFoundError:
    import dashboard

BASE = 'docs/fbs/v15/'
LANDINGS = ('README.md', 'docs/fbs/README.md', BASE+'README.md', 'tracks/ncaaf/README.md')
MARKETS = ('winner', 'spread', 'total')
PT = ZoneInfo('America/Los_Angeles')
WEEK_FIELDS = 'competition game_id date_pt away home kind cutoff_utc cutoff_pt issue_category issued_utc quote_utc refresh_attempt_utc board_utc quote_received_utc forecast_issued_utc buy_ask issue_origin side pick model_probability ticker target_id target_sha256 challenger_pick challenger_probability settlement_result team8_pick team8_probability team8_issued_utc team8_issue_category'.split()


def encode(obj):
    return (json.dumps(obj, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False)+'\n').encode()


def digest(body):
    return hashlib.sha256(body).hexdigest()


def utc(value):
    t = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if t.tzinfo is None:
        raise ValueError('An FBS publication clock needs a timezone')
    return t


def records(body):
    return csv.DictReader(io.StringIO(body.decode('utf-8-sig')))


def inspect(receipt, bundle):
    if receipt['owner'] != 'FBS' or not re.fullmatch(r'[0-9a-f]{64}', receipt['manifest_sha256']):
        raise ValueError('Invalid FBS publication identity')
    if digest(bundle) != receipt['board_sha256']:
        raise ValueError('Production board digest differs from the immutable receipt')
    expected = receipt['board_members']
    public = {}
    with zipfile.ZipFile(io.BytesIO(bundle)) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)) or set(names) != set(expected):
            raise ValueError('Incomplete or duplicated public members')
        for name in names:
            if not re.fullmatch(r'[A-Za-z0-9_-]+\.(?:md|json|csv)(?:\.gz)?', name):
                raise ValueError('Unapproved FBS public member')
            raw = archive.read(name)
            if {'sha256': digest(raw), 'bytes': len(raw)} != expected[name]:
                raise ValueError('Incorrect FBS public member '+name)
            public[name] = raw
    return public


def weekly(public, receipt, previous):
    by_market = {(r['game_id'],r['kind']):r for r in records(previous or b'')}
    rich = json.loads(public['latest-pregame-models.json'])
    forecasts = []
    asof = receipt['as_of_utc']
    for row in records(public['next-seven-days.csv']):
        kind, gid = row['kind'], row['game_id']
        report = rich.get(gid, {})
        if report.get('scheduled_start_utc') and (not row['kickoff_utc'] or utc(report['scheduled_start_utc']) != utc(row['kickoff_utc'])):
            report = {}
        target = report.get('targets',{}).get(kind,{})
        candidate = report.get('picks',{}).get(kind,{})
        if target.get('ticker') != row.get('ticker') or (candidate and candidate.get('issued_utc')!=row.get('issued_utc')):
            target, candidate, report = {}, {}, {}
        side = row.get('side','').lower()
        team = report.get('team8_picks',{}).get(kind,{})
        result = {k:row.get(k,'') for k in WEEK_FIELDS}
        result.update(cutoff_pt=utc(row['cutoff_utc']).astimezone(PT).strftime('%I:%M %p %Z') if row['cutoff_utc'] else 'TBD',
                      board_utc=asof, buy_ask=row.get(side+'_ask','') if side in ('yes','no') else '', issue_origin='owner-preview',
                      forecast_issued_utc=candidate.get('forecast_issued_utc') or row.get('forecast_frozen_utc',''),
                      target_sha256=target.get('target_sha256',''),quote_received_utc=target.get('quote_received_utc',''),
                      refresh_attempt_utc=report.get('market_refresh',{}).get(kind,{}).get('attempt_utc',''),
                      team8_pick=team.get('pick',''),team8_probability=team.get('pick_probability',''),
                      team8_issued_utc=team.get('issued_utc',''),team8_issue_category=team.get('issue_category',''))
        prior = by_market.get((gid,kind), {})
        same_game = prior and (prior['away'],prior['home'])==(row['away'],row['home']) and prior.get('cutoff_utc') and row.get('cutoff_utc') and utc(prior['cutoff_utc'])==utc(row['cutoff_utc'])
        if same_game and prior.get('pick') and prior.get('issued_utc') and prior.get('quote_utc'):
            final = row['fixture_status'] in ('completed','final')
            prior_cutoff = prior.get('issue_category') in ('at_cutoff','as_issued','t15_as_issued')
            keep_prior = (not final or prior_cutoff) and (not row.get('kickoff_utc') or utc(prior['issued_utc']) < utc(row['kickoff_utc']))
            if keep_prior and result.get('pick') and result.get('issued_utc') and result.get('quote_utc'):
                result = dashboard.latest_issue(prior,result)
            elif keep_prior and ((not result.get('quote_utc') and not report.get('market_refresh',{}).get(kind)) or
                                 (result.get('quote_utc') and utc(prior['quote_utc'])>utc(result['quote_utc']))):
                result = dict(prior)
        forecasts.append(result)
    stream=io.StringIO(newline=''); w=csv.DictWriter(stream,fieldnames=WEEK_FIELDS,extrasaction='ignore');w.writeheader(); w.writerows(forecasts)
    day=utc(asof).astimezone(PT).date()
    lines=['# FBS picks · today and the next seven days','',f'Owner board dated {asof}. Quote and issue clocks use Pacific time.','',
           '| Date | Game | Market | Pick | Probability | Ask | Quoted (PT) | Issued (PT) | T−15 (PT) |','|---|---|---|---|---:|---:|---|---|---|']
    def stamp(v):return utc(v).astimezone(PT).strftime('%b %d %H:%M:%S.%f') if v else '—'
    for offset in range(8):
        date=(day+timedelta(days=offset)).isoformat()
        rows=[r for r in forecasts if r['date_pt']==date]
        if not rows:lines.append(f'| {date} | No scheduled FBS game | | | | | | | |')
        for r in rows:
            prob=f"{float(r['model_probability']):.1%}" if r.get('model_probability') not in (None,'') else '—'
            lines.append('| '+' | '.join(map(str,(date,r['away']+' vs. '+r['home'],r['kind'],r.get('pick') or r.get('issue_category') or 'Pending',prob,r.get('buy_ask') or '—',stamp(r.get('quote_utc')),stamp(r.get('issued_utc')),r['cutoff_pt'])))+' |')
    lines+=['','[Exact clocks and forecast records](week.csv) · [Latest production and all upcoming games](../owner-runs/README.md) · [Season census](../current/season.csv)','']
    return stream.getvalue().encode(), '\n'.join(lines).encode()


def render(receipt, bundle, read_head):
    """Return mutable public view bytes for a verified newest edition. read_head returns bytes or None."""
    public=inspect(receipt,bundle)
    current=BASE+'current/'
    out={current+n:raw for n,raw in public.items()}
    version=receipt['owner_version']
    if not re.fullmatch('V[0-9]+',version):raise ValueError('Invalid FBS owner version')
    manifest=receipt['manifest_sha256'];asof=receipt['as_of_utc']
    sync=dict(manifest_sha256=manifest,bundle_sha256=receipt['board_sha256'],owner_version=version,
              source_as_of_utc=asof,verified_utc=receipt.get('verified_utc') or asof,verified_production_public_members=len(public),files=receipt['board_members'])
    out[current+'sync-receipt.json']=encode(sync)
    week_path=BASE+'forward/week.csv'
    out[week_path],out[BASE+'forward/week.md']=weekly(public,receipt,read_head(week_path))
    lines=['# Latest verified FBS production run','',f"{version} published its verified production board for {asof}. The public return contains {len(public)} checked files.",'',
           '| Production evidence | Value |','|---|---|']
    for key,label in [('run_id','Owner run'),('executable_sha256','Executable SHA-256'),('manifest_sha256','Production manifest SHA-256'),('board_sha256','Public board SHA-256')]:
        if receipt.get(key):lines.append(f"| {label} | `{receipt[key]}` |")
    lines+=['',f'[Immutable production export](owner-runs/{manifest}/README.md) · [All public file digests](current/sync-receipt.json) · [Model and Kalshi scorecards](current/README.md) · [Full season](current/season.csv) · [Rolling picks](forward/week.md) · [All upcoming markets](current/all-upcoming.csv) · [V156–V158 recovery](../v14/owner-status.md)','']
    out[BASE+'execution-latest.md']='\n'.join(lines).encode()
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        for name in LANDINGS:
            original=read_head(name)
            if not original:raise ValueError('Missing FBS navigation anchor '+name)
            path=root/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(original)
        for name,raw in out.items():
            path=root/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(raw)
        # Rehydrate only a previously published, versioned study. The dashboard
        # enforces its production-manifest and season scope before displaying it.
        prior_dashboard = read_head(BASE+'dashboard-data.json')
        if prior_dashboard:
            prior_study = json.loads(prior_dashboard).get('qualification') or {}
            report_path = prior_study.get('report', '')
            if re.fullmatch(r'research/v[0-9]+-(?:qualification|validation)/README\.md', report_path):
                summary_name = BASE+report_path.removesuffix('README.md')+'validation-summary.json'
                summary = read_head(summary_name)
                if summary:
                    parsed = json.loads(summary)
                    if (parsed.get('production_manifest')==manifest and isinstance(parsed.get('metrics'),list)
                        and isinstance(parsed.get('season'),str)):
                        destination=root/summary_name
                        destination.parent.mkdir(parents=True,exist_ok=True)
                        destination.write_bytes(summary)
        original=dashboard.ROOT,dashboard.BOARD,dashboard.CURRENT
        try:
            dashboard.ROOT=root;dashboard.BOARD=root/BASE;dashboard.CURRENT=root/current
            dashboard.main()
            for name in (*LANDINGS,BASE+'dashboard-data.json'):out[name]=(root/name).read_bytes()
        finally:dashboard.ROOT,dashboard.BOARD,dashboard.CURRENT=original
    return out
