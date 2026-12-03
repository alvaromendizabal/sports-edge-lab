"""Display-only V136 readiness overlay on the byte-preserved public FBS data.

This public renderer reads sanitized aggregate status and the previously
published selected-output snapshot. It cannot fit models or refresh forecasts.
"""
from __future__ import annotations
import argparse
import hashlib
import html
import json
from pathlib import Path
import re

from build_v134_board import build as build_saved, canonical, privacy, stamp, validate as validate_saved

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SCHEMA = 'fbs.spread-totals.execution-readiness-public.v136'
SAVED_SHA = '490d69643eaa4a7d969c44ea10d75bc6c20f1315a8fc88190c1a7549a57298ac'
SAVED_COMMIT = 'aa700489a97d83c9490d946cbfffa7510decde9f'
OLD_ASSETS = 'https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab/' + SAVED_COMMIT + '/docs/fbs/spread-totals/v134/'
KEYS = set('schema owner product status_as_of_utc release launch campaign tracks features qualification retained_snapshot source_status publication evidence'.split())


def require(value, message):
    if not value: raise ValueError('V136 public status: ' + message)


def validate(status, saved):
    require(set(status) == KEYS and status['schema'] == SCHEMA, 'status allowlist')
    require(status['owner'] == 'FBS' and status['product'] == 'Spread & Totals', 'owner identity')
    privacy(status); validate_saved(saved); stamp(status['status_as_of_utc'])
    require(hashlib.sha256(canonical(saved)).hexdigest() == SAVED_SHA, 'saved science bytes changed')
    require(status['retained_snapshot']['public_data_sha256'] == SAVED_SHA, 'saved snapshot pin changed')
    require(status['retained_snapshot']['as_of_utc'] == saved['snapshot']['as_of'], 'snapshot clock changed')
    require(status['retained_snapshot']['population'] == saved['population'], 'full population changed')
    require(status['launch']['command_delivered'] is True, 'command delivery missing')
    require(status['launch']['owner_run_observed'] is False and status['launch']['new_owner_fits'] == 0
        and status['launch']['new_owner_forecasts'] == 0, 'preparation claimed owner work')
    require(status['launch']['native_qualification'] == 'PENDING'
        and status['launch']['verified_installation_and_remote_backup'] == 'PENDING', 'native result invented')
    require(status['campaign']['policy_job_budget'] == 522
        and status['campaign']['base_estimator_fit_budget'] == 558
        and status['campaign']['calibrator_component_budget'] == 1044, 'registered budget changed')
    require(status['campaign']['completed_research_jobs'] == 0
        and status['campaign']['budget_is_completed_work'] is False, 'budget credited as execution')
    require(status['tracks']['A']['selection_seasons'] == [2024, 2025]
        and status['tracks']['A']['primary_weights'] == [.5, .5]
        and status['tracks']['A']['test_season'] == 2026, 'canonical selection scope changed')
    require(status['tracks']['B']['selection_season'] == 2026
        and status['tracks']['B']['test_is_independent'] is False, 'exploratory exposure hidden')
    f = status['features']
    require(f['new_opponent_columns'] == 5792 and f['substantive_opponent_columns'] == 3760
        and f['opponent_support_columns'] == 2032 and f['interaction_candidate_ceiling'] == 5248,
        'feature registration counts changed')
    require(f['registered_columns_are_selected_model_inputs'] is False, 'catalog is not selected inputs')
    q = status['qualification']
    require(q['independent_tests_passed'] == 46 and q['failed_tests'] == q['skipped_tests'] == 0,
        'qualification counts changed')
    require(q['local_self_test'] == 'PASS' and q['native_sagemaker_qualification_claimed'] is False
        and q['production_occupancy_claimed'] is False, 'local/native qualification conflated')
    require(q['fixture_base_fits'] == 25 and q['fixture_calibrator_fits'] == 16
        and q['fixtures_are_owner_research'] is False, 'engineering fixture credit changed')
    require(status['source_status']['weather'] == saved['weather_coverage']
        and status['source_status']['availability'] == saved['availability_coverage'], 'source coverage changed')
    require(status['publication']['new_predictions'] == status['publication']['new_model_fits'] == 0,
        'publication claimed research')
    return status


def build(status, saved, *, status_asset_base=''):
    validate(status, saved)
    require(not status_asset_base or re.fullmatch(
        r'https://raw\.githubusercontent\.com/alvaromendizabal/sports-edge-lab/[0-9a-f]{40}/docs/fbs/spread-totals/v136/',
        status_asset_base), 'status asset base must pin public source')
    e = html.escape
    page = build_saved(saved, OLD_ASSETS)
    card = e(status_asset_base + 'release-status.png')
    record = e(status_asset_base + 'release-status.json')
    panel = '''<!-- V136_STATUS_BEGIN -->
<section id="v136-readiness" class="v136-readiness" aria-labelledby="v136-title">
<div class="v136-head"><div><span class="eyebrow">Next execution · V136</span><h2 id="v136-title">Launch package delivered</h2></div><span class="v136-state">Owner run pending</span></div>
<p>The next campaign is prepared and locally verified. Native qualification, verified installation and remote backup await the owner command. <strong>The game forecasts below remain the December 2, 8:58 a.m. Pacific export.</strong></p>
<p class="meta">Release-status check: ''' + e(status['status_as_of_utc']) + '''. Zero new V136 owner fits, forecasts or champions are published here.</p>
<div class="actions"><a class="button" href="#content">View saved game forecasts</a><a class="button secondary" href="''' + card + '''">Phone status card</a><a class="button secondary" href="''' + record + '''">Release evidence JSON</a></div>
<details class="v136-details"><summary>What the V136 campaign will test</summary>
<div class="v136-budget"><div><strong>522</strong><span>Registered policy-job budget</span></div><div><strong>558</strong><span>Base-estimator fit budget</span></div><div><strong>1,044</strong><span>Calibration-component budget</span></div></div>
<p>These are finite registered ceilings. Unavailable frameworks, insufficient history or unqualified source views remain explicitly blocked; the numbers are not completed fits.</p>
<div class="evidence-grid"><div class="panel"><h3>Track A · canonical comparison</h3><p>Chronological 2024 and 2025 validation, equal annual weights, calibration on earlier outcomes, then a frozen comparison on completed 2026 games. Sensitivity ratios reuse the same predictions. Previously inspected 2026 outcomes remain disclosed.</p></div><div class="panel"><h3>Track B · exposed exploration</h3><p>A separately labeled 2026 selection analysis. Its results cannot be presented as an independent test or silently promoted into Track A.</p></div></div>
<p><strong>5,792 new opponent columns</strong> are registered: 3,760 substantive columns and 2,032 support columns. Up to <strong>5,248 interaction candidates</strong> are available. Opponent-adjusted performance, common opponents, schedule strength, recent form, weather and availability are tested with source ablations. These catalog sizes are not the final selected feature counts.</p>
<p>Registered comparisons include transparent point/distribution baselines, tree and boosting families, neural frameworks, calibration and blends. Every contender retains its eligible population, source clocks and missing-input ledger. Actual fitted inputs and champions require the owner return.</p>
<p><strong>Runtime:</strong> 4–42 safely available cores, an absolute 42-worker cap, one native thread per worker, independent heartbeats, resumable checkpoints and a USD 200 compute guard. A smaller safe remainder is allowed. No particular instance size is required.</p>
<p><strong>Local engineering qualification:</strong> 46 independent tests passed with zero failures or skips; the canonical self-test passed. Bounded invented-data fixtures performed 25 base fits and 16 calibrations. This is software evidence, not football accuracy, native installation or a sustained production-throughput pass.</p>
<p><strong>Coverage and actual model use are different:</strong> the retained upcoming snapshot has 4 qualified MOS forecasts, 6 MEX-only advisories and 1 later NBX-only advisory. All 11 upcoming games have a report or advisory at its own printed clock. The four displayed models use zero weather and zero availability inputs. Timestamp-qualified availability is attached to 0 of 902 games in this export. V136 prepares a broader 2016+ source program; actual coverage, usable inputs and improvements await its return.</p>
<p>The saved board still retains 902 observed games, including 891 completed and 11 upcoming; 10 are in the captured current week. Held probabilities and the UCLA–Indiana identity gap remain visible. A later 445-contract cached comparison has report-level evidence only; its detailed replacement export is still pending.</p>
<p class="meta">Publication changes status and presentation only. Exact native propositions still choose YES or NO; equality follows the actual contract. No synthetic odds, new settlement, forecast refresh or 70% accuracy claim is added.</p>
</details></section>
<!-- V136_STATUS_END -->'''
    anchor = '<div id="snapshot-status"'
    require(page.count(anchor) == 1, 'saved presentation insertion seam changed')
    page = page.replace(anchor, panel + anchor, 1)
    css = '''.v136-readiness{border:1px solid #426658;border-radius:16px;background:#10282b;padding:22px;margin:24px 0}.v136-head{display:flex;gap:16px;align-items:center;justify-content:space-between}.v136-head h2{margin:7px 0}.v136-state{color:#ffd18b;border:1px solid #7a684b;border-radius:20px;padding:6px 12px;font-size:14px;white-space:nowrap}.v136-details{margin:18px 0 0}.v136-budget{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:18px 0}.v136-budget>div{padding:16px;background:#0b1e23;border:1px solid #315052;border-radius:10px}.v136-budget strong{display:block;color:#a1ebcb;font-size:28px}.v136-budget span{font-size:14px;color:#b8c6d7}.v136-readiness p{margin:12px 0}.v136-readiness .button{font-size:14px}@media(max-width:600px){.v136-readiness{padding:18px}.v136-head{display:block}.v136-state{display:inline-block;margin:6px 0}.v136-budget{grid-template-columns:1fr}.v136-budget>div{display:flex;align-items:center;gap:16px}.v136-budget strong{min-width:90px}}'''
    page = page.replace('</style>', css + '</style>', 1)
    page = page.replace('V134 execution preparation and latest owner result', 'Saved snapshot execution history · V134 / V133')
    page = page.replace('<title>Spread &amp; Totals · FBS · Sports Edge Lab</title>', '<title>Spread &amp; Totals · FBS · V136 prepared</title>')
    old_footer = "$('#publication-status').textContent=`Source: ${ASSET_BASE?'Reviewed GitHub commit '+ASSET_BASE.split('/')[5]:D.publication.source_state}. Deployment: ${location.origin===D.publication.site_url?'This reviewed static report is being served on the public FBS Site':D.publication.deployment_state}. Forecast refresh and scientific model promotion: none.`;"
    new_footer = "$('#publication-status').textContent=`Saved forecast source: reviewed GitHub commit ${ASSET_BASE.split('/')[5]}. V136 status publication: ${location.origin===D.publication.site_url?'this status page is being served on the public FBS Site':'source or local preview; hosted publication requires its own verified deployment receipt'}. Forecast refresh and scientific model promotion: none.`;"
    require(page.count(old_footer) == 1, 'saved publication presentation seam changed')
    page = page.replace(old_footer, new_footer, 1)
    return page


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--status', type=Path, default=ROOT / 'docs/fbs/spread-totals/v136/release-status.json')
    parser.add_argument('--saved', type=Path, default=ROOT / 'docs/fbs/spread-totals/v134/board.json')
    parser.add_argument('--output', type=Path, default=ROOT / 'docs/fbs/spread-totals/v136/index.html')
    parser.add_argument('--status-asset-base', default='')
    args = parser.parse_args()
    rendered = build(json.loads(args.status.read_text()), json.loads(args.saved.read_text()), status_asset_base=args.status_asset_base)
    args.output.parent.mkdir(parents=True, exist_ok=True); args.output.write_text(rendered)
    print(json.dumps({'output': str(args.output), 'bytes': args.output.stat().st_size,
        'saved_data_sha256': SAVED_SHA, 'new_model_fits': 0, 'new_predictions': 0}))


if __name__ == '__main__': main()
