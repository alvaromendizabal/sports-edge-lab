"""Dated V133 reporting overlay; exact saved scientific outputs are immutable."""
from pathlib import Path
import hashlib
import json
import re
import struct

SCHEMA = 'fbs.v133.reporting-preparation-public.v1'
HERE = Path(__file__).resolve().parent
BOARD = HERE.parents[2] / 'docs/fbs/spread-totals'
FORBIDDEN = re.compile(r'/home/|s3://|arn:aws:|AKIA[A-Z0-9]{16}|BEGIN (?:RSA |EC )?PRIVATE KEY|(?:owner_relative_path|ordered_raw_feature_names|fit_identity|model_state_sha256|raw_payload|api_key|access_token|password)', re.I)

def require(ok, reason):
    if not ok:
        raise ValueError('V133 public reporting: ' + reason)

def validate(status, data):
    require(status.get('schema') == SCHEMA and status.get('owner') == 'FBS', 'owner schema')
    require(not FORBIDDEN.search(json.dumps(status)), 'private material')
    require(status['preparation']['new_fits_or_forecasts_claimed'] == 0, 'reporting does not create forecasts')
    raw = (json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(',',':')) + '\n').encode()
    require(status['displayed_snapshot']['data_sha256'] == hashlib.sha256(raw).hexdigest(), 'saved forecast bytes changed')
    require(status['displayed_snapshot']['forecast_input_cutoff_utc'] == data['forecast_input_cutoff_utc']
        and status['displayed_snapshot']['market_capture_utc'] == data['market_capture_utc']
        and status['displayed_snapshot']['replay_generated_at_utc'] == data['snapshot_utc'], 'cannot refresh snapshot clocks')
    accounting = status['all_game_accounting']
    require(accounting['full_manifest_games'] == len(data['games']) == 902
        and accounting['completed'] == sum(g['completed'] for g in data['games']) == 891, 'full game denominator')
    for target in ('spread','total'):
        row = accounting['targets'][target]
        require(row['settled_games'] == 0 and row['accuracy'] is None
            and row['status_buckets'] == {'NO_QUALIFIED_NATIVE_PAIR_IN_SAVED_PROJECTION':892, 'PENDING_NORMAL_SETTLEMENT':10}, 'native settlement invented')
    coverage = status['source_coverage']
    require(sum(coverage['qualified_weather_by_season'].values()) == coverage['completed_weather_source_qualified'] == 6007, 'weather census')
    require(coverage['source_preparation_is_fitted_feature_use'] is False
        and coverage['availability_six_year_complete'] is False, 'source preparation is not fitted use')
    require(status['latest_verified_owner_attempt']['new_model_fits'] == 0
        and status['latest_verified_owner_attempt']['new_calibration_components'] == 0, 'unverified new execution counts')
    return status

def validate_saved_cards(data, manifest_raw, read):
    manifest = json.loads(manifest_raw)
    raw = (json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(',',':')) + '\n').encode()
    require(manifest['schema'] == 'fbs.v133.saved-analytical-phone-cards.v1'
        and manifest['source_sha256'] == hashlib.sha256(raw).hexdigest(), 'card source identity')
    require(manifest['new_forecasts'] == manifest['new_model_fits'] == 0
        and manifest['quotes_executable'] is False, 'cards cannot refresh science')
    require(manifest['forecast_input_cutoff_utc'] == data['forecast_input_cutoff_utc']
        and manifest['market_capture_utc'] == data['market_capture_utc'], 'card clocks')
    games = {g['id']:g for g in data['games'] if not g['completed']}
    require(manifest['games'] == len(manifest['cards']) == len(games) == 11
        and {c['game_id'] for c in manifest['cards']} == set(games), 'all upcoming cards')
    for card in manifest['cards']:
        require(card['file'] == 'fbs_saved_' + card['game_id'] + '.png', 'card filename')
        require(card['new_forecast'] is False and card['input_as_of'] == games[card['game_id']]['input_as_of'], 'card issuance')
        body = read(card['file'])
        require(len(body) == card['bytes'] and hashlib.sha256(body).hexdigest() == card['sha256'], 'card bytes')
        require(body[:8] == b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',body[16:24]) == tuple(card['dimensions']) == (1290,2796), 'card dimensions')
    return manifest

def apply_page(original, data, status=None):
    status = validate(status or json.loads((BOARD/'owner-status-v133.json').read_text()), data)
    saved = re.findall(r'<script id="public-data" type="application/json">(.*?)</script>', original, re.S)
    require(len(saved) == 1 and json.loads(saved[0]) == data, 'original page forecast block')
    old = re.search(r'<header>(.*?)</header>', original, re.S)
    require(old is not None, 'header seam')
    updated = original[:old.start()] + HEADER + original[old.end():]
    archived = '<details id="archived-execution-status"><summary>Dated execution and reporting history</summary>' + old.group(1).replace('id="clock-line"','id="archived-clock-line"') + '</details>'
    updated = updated.replace('<footer>', archived + '<footer>', 1)
    updated = updated.replace('<script id="public-data"', '<script id="reporting-status-v133" type="application/json">' + json.dumps(status, sort_keys=True, separators=(',',':')).replace('</','<\\/') + '</script><script id="public-data"', 1)
    updated = updated.replace("'use strict';", "'use strict';\nconst R=JSON.parse(document.getElementById('reporting-status-v133').textContent);", 1)
    updated, count = re.subn(r'function sources\(\)\{.*?\n(?=function ranks\(\))', lambda _: SOURCES_FUNCTION, updated, count=1, flags=re.S)
    require(count == 1, 'source function seam')
    updated = updated.replace('<section class="v131-game-card-gallery">','<section class="v133-game-card-gallery">').replace('href="phone-cards-v131/index.html"','href="phone-cards-v133/index.html"')
    updated = updated.replace('phone-cards-v130/fbs_v130_saved_','phone-cards-v133/fbs_saved_')
    updated = updated.replace('Executed-price coverage: 0.','Executable-price coverage: 0.')
    require(re.findall(r'<script id="public-data" type="application/json">(.*?)</script>',updated,re.S) == saved, 'forecast block changed')
    return updated

HEADER = '<header><div class="eyebrow">SPORTS EDGE LAB / FBS</div><h1>Spread &amp; Totals</h1>\n<p class="lede">All 902 observed games stay on the board. Each qualified Kalshi contract has a YES or NO selection.</p>\n<section class="status" id="v133-current-status" aria-labelledby="v133-status-heading"><h3 id="v133-status-heading">Saved forecasts · November 30, 2026 Pacific</h3>\n<p>Inputs: <strong>4:05 p.m. PST</strong> · market capture: <strong>4:35 p.m. PST</strong>. These are early replay forecasts. Prices are stale and nonexecutable; this update does not create a new pregame issue.</p>\n<p><strong>V133 executable and owner command delivered.</strong> Its owner result is not yet verified. The latest verified attempt is V131, paused at source memory admission with zero new model fits. A newer owner execution has been reported; its return is not yet verified here.</p>\n<p><strong>Displayed saved models trained on 2024–2025.</strong> The five states behind M01–M06 record 1,511 optimizer rows plus 342 disjoint calibration rows. W01 records those training seasons but did not export exact row counts. The 2020–2025 expansion below is prepared work. Its successful fitting is not established by these saved forecasts. Selection on 2026 is exposed development selection.</p>\n<p>Winner W01, spread probability M01 and total probability M02 are independently selected model roles. Their probabilities are not one joint distribution. The board preserves each role and any disagreement without changing its forecast.</p>\n<details><summary>Prepared training and execution</summary><p>The retained six-season campaign uses 2020–2025 history: 4,774 optimizer rows plus 342 disjoint late-2025 calibration rows. The prepared ceiling is 280 base fits and 560 calibration components, before reuse and eligibility. These budgets are not completed fits. The research retains a 42-worker ceiling, a USD 200 guard and no wall-time limit.</p><p>Native completion and available memory remain unverified. A source update, page update or saved card does not refresh a fitted model.</p></details>\n<p class="tiny"><a href="owner-status-v133.json">Execution and source status</a> · <a href="phone-cards-v133/index.html">All 11 saved game cards</a></p></section>\n<div class="stats"><div class="stat"><strong>902 / 902</strong><span>Winner forecasts<br>Full game manifest</span></div><div class="stat"><strong>10 / 902</strong><span>Qualified Kalshi spread pairs<br>10 pending · 0 settled</span></div><div class="stat"><strong>10 / 902</strong><span>Qualified Kalshi total pairs<br>10 pending · 0 settled</span></div><div class="stat"><strong>891 + 11</strong><span>Completed + upcoming<br>Every game remains visible</span></div></div>\n<p>Native Kalshi historical accuracy is unavailable in this saved projection. The 892 missing pairs per target are accounted for separately. A missing contract cannot become a fabricated strike, a loss, a push or half a win.</p>\n<details id="separate-accuracy-results"><summary>Saved accuracy: winner and separate sportsbook benchmarks</summary><p>Winner: <strong>690 / 891 (77.44%)</strong>. Historical sportsbook spread: <strong>461 / 854 (53.98%)</strong>, with 13 refunds and 24 missing thresholds separate. Historical sportsbook total: <strong>455 / 867 (52.48%)</strong>, with 24 missing thresholds separate. Upcoming games are pending. These exposed replay results do not establish native Kalshi accuracy or prospective performance.</p><p>The TensorFlow spread accuracy leader is held from current inference after quote-timing sensitivity. A November 30 diagnostic reproduced all ten examined saved distributions; substituting training-average timing inputs changed its mean home-margin output by 16.38 points. That diagnostic is not a valid forecast and was not used to select a model. Current spread probabilities use the eligible ExtraTrees state; its separate sportsbook result is 418 / 854. It is not being presented as the accuracy winner.</p></details>\n<p class="tiny muted" id="clock-line"></p></header>'
SOURCES_FUNCTION = 'function sources(){const c=R.source_coverage;return \'<h2>Weather and availability: source coverage versus model use</h2><div class="progress-grid"><div class="panel"><h3>Prepared weather sources · 2020–2026</h3><strong style="font-size:30px;color:var(--mint)">\'+c.completed_weather_source_qualified.toLocaleString()+\' / \'+c.completed_games.toLocaleString()+\'</strong><p>Every completed game in the prepared source census has a qualified archived weather source. Source coverage is not evidence that a saved estimator was trained with every newly recovered value.</p><p>\'+Object.entries(c.qualified_weather_by_season).map(([year,count])=>E(year)+\': \'+count).join(\' · \')+\'.</p><p>Remaining field supplement and pooled-weather recipes await a verified owner comparison. Retrieved archives retain their original issue/valid-time assumptions and later retrieval clocks.</p></div><div class="panel"><h3>Weather in the displayed saved models</h3><strong style="font-size:30px;color:var(--mint)">Winner: CatBoost + weather</strong><p>The saved weather-interaction winner scores 690 / 891 in exposed replay. Its earlier weather-input snapshot covered 2,698 / 2,756 records. That older number describes the saved study, not the latest six-season source census.</p><p>Upcoming qualified model-horizon forecasts: \'+c.upcoming_qualified_mos_forecasts+\' / \'+c.upcoming_games+\'. Extended advisories: \'+c.upcoming_extended_advisories+\'. Early outlooks are not substituted for unavailable T60 weather.</p></div><div class="panel"><h3>Player availability</h3><strong style="font-size:30px;color:var(--amber)">\'+c.current_season_availability_both_sides_t60+\' / \'+c.current_season_manifest+\'</strong><p>Both-team T60 report coverage in the dated current-season audit. Six-season completeness is not established. All saved displayed models have zero player-availability inputs; recovered reports do not retroactively change those models.</p><p>Missing reports mean unknown availability, not healthy players.</p></div><div class="panel"><h3>Contract coverage</h3><strong style="font-size:30px;color:var(--mint)">902 games accounted for</strong><p>10 primary spread pairs and 10 primary total pairs are pending. Historical settled native Kalshi accuracy is unavailable in this saved projection. All 495 observed alternatives remain preserved, with YES/NO complements and exact equality rules.</p><p>Executed-price coverage: 0. Net returns after fees: unavailable.</p></div></div>\'+note(\'freshness\')+\'<p><a href="owner-status-v133.json">Dated source and execution record</a> · <a href="all-game-accounting-v130.json">All 902 game statuses</a></p>\'}\n'
