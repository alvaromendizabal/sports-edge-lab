"""Build separate public NCAA owner views from sanitized execution status.

This writes presentation files only. It never reads private models, requests
provider data, modifies the saved game payload, fits, publishes, or trades.
"""
from __future__ import annotations
import argparse
from datetime import datetime
from html import escape
import json
import math
from pathlib import Path
import re
import subprocess
from zoneinfo import ZoneInfo

ROOT=Path(__file__).resolve().parents[2]
DOCS=ROOT/'docs/ncaa'
LABELS={'ncaam':('NCAA men',"NCAA men's basketball",'men'),
        'ncaaw':('NCAA women',"NCAA women's basketball",'women')}

def digest(value):
    return isinstance(value,str) and re.fullmatch('[0-9a-f]{64}',value) is not None

def clock(value):
    try:return isinstance(value,str) and datetime.fromisoformat(value.replace('Z','+00:00')).tzinfo is not None
    except (TypeError,ValueError):return False

def pacific(value):
    if not clock(value):return 'Clock unavailable'
    return datetime.fromisoformat(value.replace('Z','+00:00')).astimezone(ZoneInfo('America/Los_Angeles')).strftime('%b %d, %Y · %I:%M %p Pacific')

def release_label(status):return status['release'].rsplit('_',1)[-1]

def display_board(status):return status.get('observed_board') or status['saved_board']

def attempt_label(attempt):
    return {'RUNNING':'Running at last observation','FAILED_RESUMABLE':'Stopped · resumable','PARTIAL_RESUMABLE':'Partial · resumable',
            'COMPLETED_VERIFIED':'Verified return available','INTERRUPTED_RESUMABLE':'Interrupted · resumable',
            'STATUS_NOT_VERIFIED':'Completion unverified'}[attempt['status']]

def attempt_fits(attempt):
    count=attempt['new_scientific_fits']
    return 'Fit count unavailable' if count is None else f'{count:,} observed scientific fits'

def campaign_label(status,owner):
    if status['owners'][owner]['latest_owner_attempt']['release']==status['release']:return attempt_label(status['owners'][owner]['latest_owner_attempt'])
    if status['readiness']=='WITHDRAWN_PENDING_CORRECTION':return 'Corrected release pending'
    return 'Owner launch prepared' if status['owners'][owner]['owner_command_delivered'] else 'Qualification and command pending'

def validate_campaign(status,row):
    campaign=row.get('campaign',{});attempt=row['latest_owner_attempt']
    if campaign.get('release')!=status['release'] or row['forecasts']['new_forecasts']!=0:raise ValueError('A newer campaign needs its own publication evidence')
    if attempt['release']==status['release']:
        if (attempt['source_sha256']!=status['canonical_source_sha256'] or type(campaign.get('main_runs')) is not int or campaign['main_runs']<1 or campaign.get('status')!=attempt['status'] or
            campaign.get('run_id')!=attempt['run_id'] or campaign.get('evidence_sha256')!=(attempt.get('evidence_sha256') or attempt.get('recovery_evidence_sha256')) or
            campaign.get('asof_utc')!=(attempt.get('status_observed_at_utc') or attempt.get('completed_at_utc')) or
            campaign.get('owner_scientific_fit_credit') is not None and (type(campaign['owner_scientific_fit_credit']) is not int or campaign['owner_scientific_fit_credit']<0)):
            raise ValueError('Current owner campaign needs the exact observed run and evidence')
    elif campaign.get('status')!='AWAITING_OWNER_LAUNCH' or campaign.get('main_runs')!=0 or campaign.get('owner_scientific_fit_credit')!=0:
        raise ValueError('A newer campaign needs its own publication evidence')

def validate_attempt(attempt,owner):
    if (attempt.get('owner')!=owner or not re.fullmatch(r'NCAA_V13_FRONTIER_R[0-9]{2}',str(attempt.get('release',''))) or
        attempt.get('status') not in ('RUNNING','FAILED_RESUMABLE','PARTIAL_RESUMABLE','COMPLETED_VERIFIED','INTERRUPTED_RESUMABLE','STATUS_NOT_VERIFIED') or
        attempt.get('owner_main_launched') is not True or not (digest(attempt.get('source_sha256')) or attempt.get('status')=='STATUS_NOT_VERIFIED' and attempt.get('source_sha256') is None) or
        not digest(attempt.get('evidence_sha256') or attempt.get('recovery_evidence_sha256')) or not attempt.get('run_id') or
        not (clock(attempt.get('started_at_utc')) or attempt.get('status')=='STATUS_NOT_VERIFIED' and attempt.get('started_at_utc') is None) or not clock(attempt.get('status_observed_at_utc') or attempt.get('completed_at_utc')) or
        (attempt.get('new_scientific_fits') is not None and (type(attempt['new_scientific_fits']) is not int or attempt['new_scientific_fits']<0)) or not attempt.get('fit_count_basis')):
        raise ValueError('Owner attempt needs its exact observed-run evidence')
    if attempt['status'] not in ('RUNNING','STATUS_NOT_VERIFIED') and (not clock(attempt.get('completed_at_utc')) or datetime.fromisoformat(attempt['completed_at_utc'].replace('Z','+00:00'))<datetime.fromisoformat(attempt['started_at_utc'].replace('Z','+00:00'))):
        raise ValueError('Completed owner attempt needs its recorded stop clock')
    returns=attempt.get('verified_returns')
    if not isinstance(returns,list) or len(returns)>2 or attempt.get('both_track_returns_verified') is True and len(returns)!=2:
        raise ValueError('Track return evidence is inconsistent')
    tracks=set()
    for item in returns:
        if (item.get('track') not in ('canonical','exploratory') or item['track'] in tracks or item.get('owner')!=owner or
            item.get('run_id')!=attempt['run_id'] or item.get('source_sha256')!=attempt['source_sha256'] or not digest(item.get('sha256')) or
            type(item.get('bytes')) is not int or item['bytes']<=0 or type(item.get('parts')) is not int or item['parts']<1 or not clock(item.get('verified_at_utc')) or
            item.get('local_integrity')!='VERIFIED_MEMBER_SHA_CRC_ORDERED_RECONSTRUCTION' or item.get('durable_integrity')!='ALL_PARTS_READBACK_VERIFIED'):
            raise ValueError('Prior return evidence is inconsistent')
        tracks.add(item['track'])

def validate_status(status,require_qualified=False):
    if status.get('schema')!='sel.ncaa.separate_owner.execution_status.v2' or not re.fullmatch(r'NCAA_V13_FRONTIER_R[0-9]{2}',str(status.get('release',''))) or status.get('product')!='Spread & Totals':
        raise ValueError('Explicit sanitized owner execution status required')
    if status.get('readiness') not in ('PENDING_FINAL_QUALIFICATION','QUALIFIED_AWAITING_OWNER_LAUNCH','QUALIFIED_OWNER_EXECUTION_AVAILABLE','WITHDRAWN_PENDING_CORRECTION'):
        raise ValueError('Unsupported successor readiness')
    pending_source=status.get('canonical_source_sha256') is None and status.get('canonical_source_bytes') is None
    if not pending_source and (not digest(status.get('canonical_source_sha256')) or type(status.get('canonical_source_bytes')) is not int or status['canonical_source_bytes']<=0):
        raise ValueError('Canonical source SHA-256 required')
    scope=status.get('prepared_research_scope')
    if scope and (scope.get('status')!='SEALED_SOURCE_DEFAULTS_NOT_COMPLETED_RESEARCH' or scope.get('source_sha256')!=status['canonical_source_sha256'] or not digest(scope.get('receipt_sha256')) or
        any(type(scope.get(k)) is not int or scope[k]<0 for k in ('maximum_new_fit_contexts_per_owner','canonical_fit_context_budget','exploratory_fit_context_budget','maximum_calibration_contexts_per_track','maximum_feature_candidates')) or
        scope['canonical_fit_context_budget']+scope['exploratory_fit_context_budget']!=scope['maximum_new_fit_contexts_per_owner'] or scope.get('scientific_fit_credit')!=0 or scope.get('all_features_or_models_exhausted') is not False or
        any(not isinstance(scope.get(k),list) for k in ('registered_estimator_families','training_windows','source_dependent_branches','deferred_branches'))):
        raise ValueError('Prepared research scope must retain source-bound limits and zero completion credit')
    if set(status.get('owners',{}))!=set(LABELS):raise ValueError('Both independent NCAA owners are required')
    if re.search(r's3://|/home/|/workspace/|AKIA[A-Z0-9]{16}',json.dumps(status),re.I):raise ValueError('Private paths or credentials are prohibited in public status')
    observed=status.get('observed_board')
    if observed and (not re.fullmatch(r'[a-z0-9_]+\.json(?:\.gz)?',str(observed.get('path',''))) or not digest(observed.get('sha256')) or
        type(observed.get('bytes')) is not int or observed['bytes']<=0 or not clock(observed.get('capture_completed_at')) or not clock(observed.get('review_cutoff')) or
        observed.get('full_official_census_verified') is not False or observed.get('qualification_predictions_published') is not False):
        raise ValueError('Observed inventory needs its exact source-only descriptor')
    for owner in LABELS:
        row=status['owners'][owner];q=row['qualification']
        if row['owner']!=owner or q['source_sha256']!=status['canonical_source_sha256']:raise ValueError('Owner or source mismatch')
        if q['status'] not in ('PENDING_FINAL_RECEIPT','PASS'):raise ValueError('Unsupported qualification state')
        if type(row.get('owner_command_delivered')) is not bool or row['owner_command_delivered'] and q['status']!='PASS':
            raise ValueError('Owner command delivery requires that owner qualification receipt')
        if q['status']=='PASS' and (pending_source or not digest(q.get('receipt_sha256')) or not clock(q.get('qualified_at_utc')) or q.get('interruption_recovery_verified') is not True or q.get('publication_recovery_verified') is not True or
            any(type(q[k]) is not int or q[k]<0 for k in ('real_data_diagnostic_fits','calibrations','exact_reuses')) or
            type(q['worker_cpu_seconds']) not in (int,float) or not math.isfinite(q['worker_cpu_seconds']) or q['worker_cpu_seconds']<0 or
            type(q.get('peak_scientific_workers')) is not int or not 1<=q['peak_scientific_workers']<=42 or q.get('three_minute_occupancy_gate') not in ('NOT_PROVEN','PASS')):
            raise ValueError('PASS requires the completed source-bound qualification receipt')
        if q.get('three_minute_occupancy_gate')=='PASS':
            o=q.get('occupancy_evidence',{})
            if (type(o.get('eligible_seconds')) not in (int,float) or not math.isfinite(o['eligible_seconds']) or o['eligible_seconds']<180 or
                type(o.get('useful_fit_fraction')) not in (int,float) or not math.isfinite(o['useful_fit_fraction']) or not .75<=o['useful_fit_fraction']<=1 or not digest(o.get('receipt_sha256'))):
                raise ValueError('Occupancy PASS requires measured real-work evidence')
        preparation=q.get('full_main_preparation')
        if preparation and (any(type(preparation.get(k)) is not int or preparation[k]<0 for k in ('full_preparation_rows','historical_rows','current_rows','features')) or preparation['features']<1 or
            preparation['full_preparation_rows']!=preparation['historical_rows']+preparation['current_rows'] or preparation.get('status')!='PASS' or preparation.get('full_main_code_path') is not True or
            preparation.get('source_qualification')!='unqualified_reconstruction' or preparation.get('source_population_is_official_complete') is not False or preparation.get('owner_scientific_fit_credit')!=0):
            raise ValueError('Full preparation counts and source limitations must match their receipt')
        recovery=row.get('predecessor_recovery')
        if recovery and (recovery.get('status')!='PASS' or recovery.get('owner')!=owner or recovery.get('source_sha256')!=status['canonical_source_sha256'] or not digest(recovery.get('receipt_sha256')) or
            any(type(recovery.get(k)) is not int or recovery[k]<0 for k in ('base_model_components','calibrator_components','completed_worker_envelopes_without_parent_commit')) or
            recovery.get('original_indexes_unchanged') is not True or recovery.get('actual_new_fit_credit')!=0 or recovery.get('actual_calibration_credit')!=0 or recovery.get('staging_is_not_actual_reuse') is not True or
            recovery.get('scope')!='PREDECESSOR_COMPONENT_INTEGRITY_AND_STAGING_NOT_NEWEST_ATTEMPT_FIT_COUNT'):
            raise ValueError('Predecessor recovery cannot become new owner fit or reuse credit')
        registration=row.get('registered_campaign')
        if registration and (registration.get('status')!='REGISTERED_NOT_EXECUTED' or registration.get('owner')!=owner or registration.get('source_sha256')!=status['canonical_source_sha256'] or
            not digest(registration.get('receipt_sha256')) or registration.get('qualification_receipt_sha256')!=q['receipt_sha256'] or not clock(registration.get('asof_utc')) or
            any(type(registration.get(k)) is not int or registration[k]<0 for k in ('registered_contexts','canonical_contexts','exploratory_contexts','recipe_descriptors','recipes_with_contexts','feature_candidates','cataloged_feature_views','distinct_training_contexts','direct_market_contexts','calibrator_task_ids_materialized')) or
            registration['canonical_contexts']+registration['exploratory_contexts']!=registration['registered_contexts'] or registration['recipes_with_contexts']>registration['recipe_descriptors'] or
            registration.get('new_fit_credit')!=0 or registration.get('new_calibration_credit')!=0 or registration.get('main_launch_must_refresh_and_reregister') is not True or registration.get('all_catalog_views_claimed_in_each_track') is not False or not isinstance(registration.get('source_family_gaps'),list)):
            raise ValueError('Registration counts cannot become completed research or cross-owner evidence')
        validate_attempt(row.get('latest_owner_attempt',{}),owner)
        for attempt in row.get('historical_owner_attempts',[]):validate_attempt(attempt,owner)
        validate_campaign(status,row)
    ready=status['readiness'] in ('QUALIFIED_AWAITING_OWNER_LAUNCH','QUALIFIED_OWNER_EXECUTION_AVAILABLE')
    if ready and (pending_source or any(row['qualification']['status']!='PASS' for row in status['owners'].values())):raise ValueError('Ready successor requires both owner qualification receipts')
    if status['readiness']=='QUALIFIED_AWAITING_OWNER_LAUNCH' and any(row['latest_owner_attempt']['release']==status['release'] for row in status['owners'].values()):
        raise ValueError('Observed current owner execution cannot remain awaiting launch')
    if status.get('owner_commands_delivered') is True and (not ready or any(row['owner_command_delivered'] is not True for row in status['owners'].values())):
        raise ValueError('Command delivery requires both qualified owner commands')
    if require_qualified and (not ready or status.get('owner_commands_delivered') is not True):
        raise ValueError('Final source, both owner receipts and delivered commands are required before publication output')

def navigation(active=''):
    links=''.join(f'<a href="{slug}.html"'+(' aria-current="page"' if active==slug else '')+f'>{label}</a>' for label,_,slug in LABELS.values())
    return '<div class="topbar"><a class="brand" href="owners.html">SPORTS EDGE LAB · Spread &amp; Totals</a><nav aria-label="Basketball owner">'+('<a href="#games-title">Game board</a>' if active else '')+links+'<a href="share-cards.html">Saved combined board</a></nav></div>'

def weekly_roster_section(owner, row):
    context = row.get('weekly_roster_context')
    if not context:
        return ''
    if context['owner'] != owner or not clock(context['source_observed_at_utc']) or not clock(context['production_link_verified_at_utc']):
        raise ValueError('Roster coverage requires a matching owner and verified clocks')
    teams, games = context['registered_teams'], context['registered_games']
    measurements = (
        ('Teams with an observed roster', context['roster_teams'], teams),
        ('Teams with a coach listed', context['coach_teams'], teams),
        ('Games with rosters for both teams', context['both_rosters'], games),
        ('Both rosters observed by one hour before tipoff', context['both_rosters_by_cutoff'], games),
        ('Games with prior production for both teams', context['both_prior_production_denominators'], games),
        ('Prior production for both teams by one hour before tipoff', context['both_prior_production_denominators_by_cutoff'], games),
    )
    for _, covered, total in measurements:
        if type(covered) is not int or type(total) is not int or not 0 <= covered <= total:
            raise ValueError('Weekly roster count exceeds the registered owner population')
    if context['both_rosters_by_cutoff'] > context['both_rosters'] or context['both_prior_production_denominators_by_cutoff'] > context['both_prior_production_denominators']:
        raise ValueError('Cutoff coverage exceeds observed weekly coverage')
    lines = ''.join(f'<div><dt>{name}</dt><dd>{covered:,} of {total:,}</dd></div>' for name, covered, total in measurements)
    return (f'<section class="rank-panel" id="weekly-roster-context"><h2>Weekly rosters and returning production</h2>'
            f'<p>Roster snapshot {escape(pacific(context["source_observed_at_utc"]))}. '
            f'Prior-season production linked {escape(pacific(context["production_link_verified_at_utc"]))}.</p>'
            f'<dl>{lines}</dl><p class="fine">The earlier forecast and market decisions retain their issue times. '
            'Player availability remains unknown from the roster feed.</p></section>')


def later_points(owner, status):
    descriptor = status.get('weekly_point_updates')
    if not descriptor:
        return ''
    item = descriptor['owners'][owner]
    return (f'<section class="rank-panel" id="latest-points"><h2>Latest point forecasts</h2>'
            f'<p><strong>{item["issued"]} of {item["registered_games"]} games</strong> received a new winner and score forecast at {escape(pacific(item["issue_time"]))}. '
            f'The models used inputs frozen at {escape(pacific(item["data_snapshot_time"]))}.</p>'
            '<p class="fine">No selected winner changed on the overlapping games. Each game card retains the earlier forecast and the separately issued Kalshi selections. '
            'Prices and selections use their own timestamps.</p></section>')


def latest_markets(owner, status):
    overlay = status.get('weekly_market_updates', {}).get('owners', {}).get(owner)
    if not overlay:
        return ''
    counts, targets, n = overlay['combined_games'], overlay['contracts'], overlay['schedule_games']
    numbers = ''.join(f'<div><dt>{label}</dt><dd>{counts[key]} of {n} games · {targets[key]:,} contracts</dd></div>' for key,label in [('winner','Winner'),('spread','Spread'),('total','Total')])
    added = overlay['new_games']
    successor = status['successor_regression']
    comparison = status['owners'][owner].get('return_comparison')
    detail = ''
    if comparison:
        detail = (f'<details><summary>Women’s R05 paired validation</summary><p>On {comparison["paired_games"]:,} identical {comparison["season"]} games, a fixed linear candidate selected {comparison["linear_candidate_correct"]:,} winners. The earlier candidate selected {comparison["earlier_candidate_correct"]:,} (+8 games, +0.151 percentage points). Margin MAE was 9.6890 versus 9.6895 and total MAE was 12.6489 versus 12.6130. The R05 canonical return lacked the 2025–26 prediction partition. This single-season comparison did not establish a new champion.</p></details>')
    return (f'<section class="rank-panel" id="latest-market-issues"><h2>Weekly Kalshi coverage</h2><dl>{numbers}</dl><p><strong>V13 issued spread selections.</strong> The project selected a median observed strike for each game. V14 requires the spread featured on Kalshi’s default game card exactly one hour before the scheduled tip. A V14 spread champion awaits verified featured-contract and settlement evidence.</p>'
            f'<p>At {escape(pacific(overlay["winner_issued_at"]))}, the winner review added {added["winner"]} games. At {escape(pacific(overlay["spread_total_issued_at"]))}, the frozen point models and their saved scoring distributions supplied {added["spread"]} additional primary spreads and {added["total"]} additional totals.</p>'
            '<p class="fine">Each card records the original forecast, decision and price times. Each game contributes one primary decision per available target. Outcomes and fee-adjusted returns await verification.</p>'
            f'<p class="fine">R07 software checks passed {successor["native_passed"]} of {successor["native_tests"]}. Owner qualifications passed {successor["owner_qualifications_passed"]} of {successor["required_owner_qualifications"]} as of {escape(pacific(successor["as_of_utc"]))}.</p>{detail}</section>')


def page(owner,status):
    label,title,slug=LABELS[owner]
    row=status['owners'][owner];q=row['qualification'];attempt=row['latest_owner_attempt'];release=release_label(status)
    board=display_board(status);observed=bool(status.get('observed_board'));withdrawn=status['readiness']=='WITHDRAWN_PENDING_CORRECTION'
    qualified=release+(' withdrawn; correction pending' if withdrawn else ' runtime qualified' if q['status']=='PASS' else ' qualification pending')
    source_note=('The schedule and results use verified source observations. Original pregame research issues, later market decisions and completed-game replays carry their own timestamps. The original dated board remains available. Qualification models contribute no published picks.' if observed else 'Qualification does not refresh games, injuries, prices or model forecasts. Upcoming and completed labels retain their saved review clock.')
    window_label='Next seven days at source review' if observed else 'Captured week'
    sample=(f'<a class="button" href="{owner}_weekly_issue.png">Weekly share card</a>' if board.get('per_owner',{}).get(owner,{}).get('winner_forecasts') else '')
    source_option='<option value="source_inventory">Unresolved NCAA observations</option>' if observed else ''
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="dark">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: blob:; connect-src 'self'; object-src 'none'; base-uri 'self'">
<title>{escape(label)} · Spread &amp; Totals</title><meta name="description" content="{escape(label)} saved all-game Spread and Totals board, execution qualification and honest missing forecasts.">
<link rel="stylesheet" href="owner_boards.css"><script defer src="share_cards_presentation.js"></script><script defer src="owner_boards.js"></script></head>
<body data-ncaa-owner="{owner}"><main class="shell">{navigation(slug)}
<header class="hero"><p class="eyebrow">Spread &amp; Totals · Separate {label.lower()} evaluation</p><h1>{escape(title)}</h1>
<p class="lead">Every observed game stays visible, including unavailable forecasts. Winner, spread and total views use the saved inputs for this owner. Runtime qualification and a new research campaign have separate receipts.</p></header>
<section aria-label="Execution and publication"><div class="execution" id="execution"><div><span class="label">Replacement runtime</span><strong>{escape(qualified)}</strong></div><div><span class="label">Latest observed owner run · {escape(attempt['release'].rsplit('_',1)[-1])}</span><strong>{escape(attempt_label(attempt))}</strong><span class="fine">{escape(attempt_fits(attempt))}</span></div><div><span class="label">Replacement campaign · {release}</span><strong>{escape(campaign_label(status,owner))}</strong><span class="fine">Qualification is separate from actual owner execution</span></div><div><span class="label">Publication</span><strong>Source prepared</strong></div></div></section>
<section class="rank-panel" id="recovery-evidence" aria-label="Owner execution and recovery"><h2>Owner execution and recovery</h2><p>{escape(attempt.get('failure_summary') or attempt.get('status_summary') or 'Recorded owner execution status.')}</p><p class="fine">Status observed {escape(pacific(attempt.get('status_observed_at_utc') or attempt.get('completed_at_utc')))}. Replacement qualification is a separate engineering record.</p></section>
<div class="source-notice"><p><strong>Source capture completed: <span id="source-cutoff">{escape(pacific(board['capture_completed_at']))}</span>.</strong> {escape(source_note)}</p><p id="data-state" role="status">Loading the verified owner game inventory. No substitute rows or predictions will be generated.</p></div>
{later_points(owner,status)}
{latest_markets(owner,status)}
{weekly_roster_section(owner, row)}
<section class="rank-panel" id="owner-research-summary" hidden aria-label="Observed owner model results"></section>
<section class="rank-panel" id="observed-source-evidence" hidden aria-label="Current source inventory"></section>
<section class="rank-panel" id="current-source-diagnostic" aria-label="Preserved source diagnostic"><h2>Preserved R01 source sample</h2><p>Loading the historical owner-specific receipt. This sample retains its original identity and does not replace the current game inventory.</p></section>
<div class="links">{sample}<a class="button" href="share-cards.html">Original saved game board</a><a class="button" href="{owner}_execution_phone.png" download>Download {label.lower()} status PNG</a><a class="button" href="{owner}_execution_phone.svg" download>SVG</a><a class="button" href="owner_execution_status.json">Execution evidence</a></div>
<section class="stats" aria-label="Observed owner coverage"><div><strong id="observed-count">—</strong><span class="label">Observed owner games</span></div><div><strong id="completed-count">—</strong><span class="label">Completed in source</span></div><div><strong id="week-count">—</strong><span class="label">{escape(window_label)}</span></div><div><strong id="forecast-count">—</strong><span class="label">Games with an issued winner forecast</span></div></section>
<section aria-labelledby="rank-title"><div class="ranking-head"><div><h2 id="rank-title">V13 spread and total boards</h2><p class="fine">The probability view ranks predeclared primary strikes for this owner. Fee-adjusted returns require verified prices, depth and fees.</p></div><div class="segmented" aria-label="Ranking basis"><button data-rank-mode="probability" aria-pressed="true">Most probable side</button><button data-rank-mode="net" aria-pressed="false">Best quoted net return</button></div></div><div class="ranks"><section class="rank-panel"><h3>Spreads</h3><div id="spread-ranks"><p class="empty">Waiting for the saved source.</p></div></section><section class="rank-panel"><h3>Totals</h3><div id="total-ranks"><p class="empty">Waiting for the saved source.</p></div></section></div></section>
<section aria-labelledby="games-title"><h2 id="games-title">All observed {label.lower()} games</h2><div class="tools"><label>View<select id="view"><option value="week">{escape(window_label)}</option><option value="all">All observed games</option><option value="completed">Completed in source</option><option value="replays">Completed-game replays</option><option value="latest_points">Latest point forecasts</option><option value="issued">Original pregame issues</option>{source_option}</select></label><label>Game date (Pacific)<input id="game-date" type="date"></label><label>Conference<select id="conference"><option value="">All conferences</option></select></label><label class="search">Team or event<input id="search" type="search" placeholder="Search source games" autocomplete="off"></label><label>Display order<select id="sort"><option value="time">Game time</option><option value="winner">Winner probability</option><option value="spread">Spread probability</option><option value="total">Total probability</option></select></label></div>
<p id="count" class="fine" aria-live="polite">Every source-bound game identity is retained. Unresolved cross-source observations stay separate from the distinct-game count.</p><div id="cards" class="cards"></div><div class="pager"><button id="previous" disabled>Previous</button><span id="page">—</span><button id="next" disabled>Next</button></div><p id="download-status" class="missing" role="status"></p></section>
<details><summary>Saved all-game accuracy and full-manifest gaps</summary><p class="fine">Annual metrics stay with their saved season and owner. This view does not choose champions, regrade contracts, or combine ranked subsets with all-game results.</p><div id="coverage"></div></details>
<details><summary>Observed contract status ledger</summary><p class="fine">All saved strikes are retained as contract records. Pending, canceled, void and unavailable cases stay separate from normal resolved YES/NO grades. This display does not recalculate settlement.</p><div id="settlement-ledger"></div></details>
<details><summary>Execution identity, source cutoff and publication</summary><dl><dt>Prepared {release} source</dt><dd id="canonical-source">{escape(status['canonical_source_sha256'] or 'Final source identity pending')}</dd><dt>Owner qualification receipt</dt><dd id="qualification-evidence">{escape(status['owners'][owner]['qualification']['receipt_sha256'] or 'Final receipt pending')}</dd><dt>Displayed game file SHA-256</dt><dd id="source-hash">{escape(board['sha256'])}</dd><dt>Historical prior attempt</dt><dd><a href="owner_status_latest.json">Retained failed R58 owner-run record</a></dd><dt>Hosted publication</dt><dd>Source preparation and deployment have separate receipts. The previous verified hosted release was version {status['publication']['last_verified_hosted_version']}.</dd></dl></details>
<footer class="footer"><p>Offered Kalshi choices are YES or NO. Exact strict/inclusive thresholds, overtime, postponement and void terms control normal settlement; equality is not a push selection. Probability and quoted return are different decisions.</p><p>Official complete NCAA and postseason coverage remains unverified. All observed alternatives and missing inputs remain in the saved game records. No trading credentials or private model payloads are included.</p></footer></main></body></html>'''

def phone(owner,status):
    label,_,_=LABELS[owner];row=status['owners'][owner];q=row['qualification'];attempt=row['latest_owner_attempt']
    board=display_board(status);saved=board['per_owner'][owner];release=release_label(status);observed=bool(status.get('observed_board'))
    passed=q['status']=='PASS';withdrawn=status['readiness']=='WITHDRAWN_PENDING_CORRECTION'
    lines=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920" role="img" aria-labelledby="title desc"><title id="title">'+escape(label)+' · Spread and Totals execution status</title><desc id="desc">Actual owner execution and replacement qualification have separate records. Source observations do not create model forecasts.</desc><rect width="1080" height="1920" fill="#091326"/><rect x="36" y="36" width="1008" height="1848" rx="32" fill="#111f37" stroke="#294261"/><g font-family="Arial,Helvetica,sans-serif">']
    def text(y,value,size=30,color='#e4eaf8',weight=400,x=80):lines.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(str(value))}</text>')
    def box(y,h):lines.append(f'<rect x="76" y="{y}" width="928" height="{h}" rx="18" fill="#0c192c" stroke="#294261"/>')
    text(112,'SPORTS EDGE LAB',27,'#5be4c3',700);text(205,'Spread & Totals',64,'#ffffff',700);text(270,label+' · Share cards',42,'#aebfdc')
    box(320,238);text(369,'LATEST OBSERVED OWNER RUN · '+attempt['release'].rsplit('_',1)[-1],25,'#efbd77',700,x=104)
    text(422,attempt_label(attempt),39,'#ffffff',700,x=104)
    text(468,attempt_fits(attempt),30,'#aebfdc',x=104)
    gate = attempt.get('canonical_fit_occupancy')
    if gate:
        result = 'below 75% target' if gate['status'].startswith('FAILED') else 'met target at admitted capacity'
        exploratory = attempt.get('exploratory_fit_occupancy')
        if exploratory:
            text(510, f"Fit CPU · canonical {gate['fit_cpu_occupancy']:.2%} · exploratory {exploratory['fit_cpu_occupancy']:.2%}", 25, '#aebfdc', x=104)
        else:
            text(510, f"Canonical fit CPU {gate['fit_cpu_occupancy']:.2%} · {result}", 25, '#aebfdc', x=104)
    else:
        text(510,'Owner execution is separate from runtime qualification.',25,'#aebfdc',x=104)
    text(543,pacific(attempt.get('status_observed_at_utc') or attempt.get('completed_at_utc')),23,'#aebfdc',x=104)
    box(592,302);text(642,'REPLACEMENT EXECUTION · '+release,25,'#5be4c3',700,x=104)
    text(696,'Execution withdrawn' if withdrawn else 'Runtime qualified' if passed else 'Final qualification pending',42,'#ffffff',700,x=104)
    if passed:
        text(741,f'{q["real_data_diagnostic_fits"]} diagnostic fits · {q["calibrations"]} calibrations · {q["exact_reuses"]} reuses',28,'#5be4c3',700,x=104)
        text(785,f'{q["worker_cpu_seconds"]:.2f} worker CPU seconds · peak {q["peak_scientific_workers"]} workers',26,'#aebfdc',x=104)
        text(827,'Checkpoint recovery + durable returns verified',26,'#aebfdc',x=104)
        text(865,pacific(q['qualified_at_utc']),23,'#aebfdc',x=104)
    else:
        text(751,'Exact-source qualification receipt is still pending.',28,'#aebfdc',x=104)
        text(798,'No ready-to-launch or new research result is claimed.',26,'#efbd77',x=104)
        text(850,'Earlier owner runs retain their observed status.',24,'#aebfdc',x=104)
    box(930,150);text(979,release+' OWNER CAMPAIGN',25,'#5be4c3',700,x=104)
    text(1029,campaign_label(status,owner),36,'#ffffff',700,x=104)
    text(1064,f'{saved.get("winner_forecasts",0)} saved pregame winner issues · no qualifier model promotion',23,'#aebfdc',x=104)
    box(1116,238);text(1166,'OBSERVED SCHEDULE + RESULTS' if observed else 'SAVED GAME BOARD · ORIGINAL CLOCK',25,'#5be4c3',700,x=104)
    text(1221,f'{saved["games"]:,} games · {saved["completed"]:,} completed',37,'#ffffff',700,x=104)
    text(1267,f'{saved["captured_week"]} '+('next-seven-day' if observed else 'captured-week') +f' games · {saved.get("winner_forecasts",0)} issued winner forecasts',27,'#aebfdc',x=104)
    text(1317,pacific(board['capture_completed_at']),27,'#ffffff',700,x=104)
    box(1390,224);text(1440,'EVIDENCE LIMITS',25,'#5be4c3',700,x=104)
    occupancy='Three-minute useful-fit occupancy gate passed.' if q.get('three_minute_occupancy_gate')=='PASS' else 'Three-minute useful-fit occupancy remains unproven.'
    text(1486,occupancy,27,'#efbd77',x=104)
    recovery=row.get('predecessor_recovery')
    text(1528,f'{recovery["base_model_components"]} prior model + {recovery["calibrator_components"]} calibrator components retained.' if recovery else f'{saved["unresolved_source_records"]:,} unresolved source records counted separately.' if observed else 'Historical source sample retains its R01 identity.',27,'#aebfdc',x=104)
    later_winners=sum(bool(r.get('winner_supplement')) for r in status.get('schedule_revisions',{}).get('owners',{}).get(owner,[]))
    counts=status.get('weekly_market_updates',{}).get('owners',{}).get(owner,{}).get('combined_games',{})
    market_n=sum(counts.values()) if counts else saved.get('contract_positions',0)+later_winners
    text(1571,f'{market_n} primary Kalshi research decisions · outcomes pending.' if market_n else 'Full game and market coverage remains unverified.',25,'#aebfdc',x=104)
    latest=status.get('weekly_point_updates',{}).get('owners',{}).get(owner)
    text(1685,f'{latest["issued"]} of {latest["registered_games"]} games in the later point issue.' if latest else 'Men and women keep independent research records.',27,'#aebfdc')
    text(1741,'Exact YES / NO terms · missing inputs remain visible',27,'#aebfdc')
    text(1797,'Qualification does not establish new champions.',27,'#aebfdc')
    text(1850,'Publication and execution have separate receipts.',25,'#aebfdc')
    metadata={'owner':owner,'release':status['release'],'canonical_source_sha256':status['canonical_source_sha256'],'qualification':q,'latest_owner_attempt':attempt,'new_forecasts':0,'displayed_source_cutoff':board['capture_completed_at'],'displayed_owner_counts':saved,'original_board_sha256':status['saved_board']['sha256'],'observed_source_only':observed,'publication_receipt_scope':'EXTERNAL_TO_PREPARED_ARTIFACT'}
    lines.append('</g><metadata>'+escape(json.dumps(metadata,sort_keys=True))+'</metadata></svg>')
    return ''.join(lines)

def landing(status):
    release=release_label(status)
    cards=''.join(f'<section class="owner-panel"><p class="eyebrow">Independent owner</p><h2>{label}</h2><p>Separate game inventory, validation results, selected models, spread and total ranks, and Share cards exports.</p><p class="status">Runtime qualification: '+(release+' withdrawn' if status['readiness']=='WITHDRAWN_PENDING_CORRECTION' else release+' qualified' if status['owners'][owner]['qualification']['status']=='PASS' else release+' final receipt pending')+f'</p><p class="fine">Latest observed owner run: {escape(attempt_label(status["owners"][owner]["latest_owner_attempt"]))}. Replacement qualification and game forecasts have separate evidence.</p><a class="button" href="{slug}.html">Open {label.lower()} board</a><br><img class="phone-preview" src="{owner}_execution_phone.svg" width="1080" height="1920" alt="{label} execution status"></section>' for owner,(label,_,slug) in LABELS.items())
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>NCAA Spread &amp; Totals · Separate owners</title><link rel="stylesheet" href="owner_boards.css"></head><body><main class="shell">'+navigation()+'<header class="hero"><p class="eyebrow">Sports Edge Lab</p><h1>NCAA Spread &amp; Totals</h1><p class="lead">Men and women keep independent evaluations and champion registries. Choose the owner board; all saved source clocks and unavailable inputs remain visible.</p></header><div class="owner-grid">'+cards+'</div><section id="v12-current-evidence"><h2>Retained source and research</h2><p><a href="share-cards.html">Saved all-game board</a> · <a href="spread_totals.html">Earlier Spread &amp; Totals evidence</a> · <a href="owner_status_latest.json">Prior owner-run record</a></p><p class="fine">The linked dated historical research below these current views remains available. Preparing or qualifying an executable does not refresh those saved forecasts.</p></section></main></body></html>'

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--render-png',action='store_true');p.add_argument('--allow-pending',action='store_true',help='Internal preview only; never qualifies delivery');a=p.parse_args()
    status=json.loads((DOCS/'owner_execution_status.json').read_text());validate_status(status,require_qualified=not a.allow_pending)
    subprocess.run(['node',str(Path(__file__).with_name('build_weekly_game_graphics.cjs'))],check=True)
    for owner,(_,_,slug)in LABELS.items():
        (DOCS/(slug+'.html')).write_text(page(owner,status));(DOCS/(owner+'_execution_phone.svg')).write_text(phone(owner,status))
        if a.render_png:
            for suffix in ('_execution_phone','_weekly_issue'):
                svg=DOCS/(owner+suffix+'.svg')
                if svg.exists():subprocess.run(['inkscape',str(svg),'--export-type=png','--export-filename='+str(svg.with_suffix('.png'))],check=True,capture_output=True)
    (DOCS/'owners.html').write_text(landing(status));(DOCS/'index.html').write_text(landing(status));print(json.dumps({'status':'LOCAL_ONLY','owners':list(LABELS),'game_payload_changed':False,'source_calls':0,'owner_fits':0,'new_forecasts':0,'published':False}))

if __name__=='__main__':main()
