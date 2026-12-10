"""Bounded access to original result-edition fixtures and their public retirement.

The N219/N220 source fixtures were withdrawn before V16. Their exact retained
public redirect stubs are checked independently; no historical grade is claimed
from those redirects. An explicit private archive must have a separately pinned
manifest and every required original byte before its original assertions run.
"""
from __future__ import annotations
import hashlib,json,os,re,unittest
from pathlib import Path

PUBLIC_ROOT=Path(__file__).resolve().parent/'current'
REDIRECT_BLOB='4cf835a97dd9f4dea118f0763c4bb899a695dcf7'
REDIRECT_BYTES=668
PREFIX='week-12-field-notes/'
REQUIRED={
 'N219':tuple([PREFIX+'n218r1/week-12-picks.json']+[PREFIX+'n219/'+n for n in ('week-12-picks.json','result-refresh.json','index.html','monday-current-context.json','circa-result-refresh.json')]+['n219-execution-status.json','n219-source-review.json']),
 'N220':tuple(['index.html','n220-source-review.json']+[PREFIX+edition+'/'+name for edition in ('n219','n220') for name in ('week-12-picks.json','monday-current-context.json','all-book-options.json','sunday-midday-issues.json','weather.json','circa-result-refresh.json')]+[PREFIX+'n220/index.html']+[PREFIX+'n220/week-12-picks-'+str(i)+'.png' for i in range(1,5)]),
}
EDITIONS={'N219':('n218r1','n219'),'N220':('n219','n220')}
DEFERRED_METHODS={
  "N219": [
    "test_all_grades_match_exact_saved_lines",
    "test_board_navigation_and_sanitized_assets",
    "test_circa_original_five_and_all_alternatives_are_preserved",
    "test_complete_fixed_population_and_fresh_result_capture",
    "test_every_original_game_and_forecast_is_preserved",
    "test_later_reference_lines_are_explicitly_qualified",
    "test_new_context_has_real_clocks_without_rewriting_forecasts",
    "test_no_new_scientific_or_prospective_claim",
    "test_saved_most_wins_record_excludes_replays_and_missing_roles",
    "test_source_manifest_matches_public_bytes",
    "test_started_game_is_not_presented_as_upcoming"
  ],
  "N220": [
    "test_all_saved_qualifications_remain",
    "test_circa_unchanged_grade_and_five_games",
    "test_clinical_and_weather_clock_unchanged",
    "test_every_changed_grade_from_saved_line",
    "test_execution_report_honest",
    "test_final_grade_requires_completed_source",
    "test_issued_forecasts_unmodified",
    "test_market_options_unchanged",
    "test_phone_assets_and_card_count",
    "test_public_privacy",
    "test_public_source_receipt",
    "test_records_and_denominators",
    "test_root_navigation_preserved",
    "test_source_manifest_matches_published_assets"
  ]
}
ALWAYS_RUN_METHODS={'N219':('test_grade_rule_rejects_wrong_side_and_handles_push_and_nonfinal',),'N220':()}

def require(condition,message):
    if not condition:raise ValueError(message)
def blob(raw):return hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()

def verify_public_retirement(edition,root=None):
    require(edition in REQUIRED,'Unknown historical fixture scope cannot be deferred')
    root=Path(root or PUBLIC_ROOT)
    for name in EDITIONS[edition]:
        folder=root/PREFIX/name
        require(folder.is_dir() and {p.name for p in folder.iterdir()}=={'index.html'},'Historical fixture scope differs from the exact public withdrawal: '+name)
        raw=(folder/'index.html').read_bytes()
        require(len(raw)==REDIRECT_BYTES and blob(raw)==REDIRECT_BLOB,'Retained historical redirect identity changed: '+name)
    for name in REQUIRED[edition]:
        if name=='index.html' or name.endswith('/index.html'):continue
        require(not(root/name).exists(),'A formerly withdrawn historical fixture reappeared without review: '+name)
    return {'edition':edition,'status':'WITHDRAWN_PUBLIC_FIXTURES_VERIFIED','redirect_blob':REDIRECT_BLOB,'redirects':list(EDITIONS[edition]),'historical_results_validated':False}

def verify_archive(edition,root,expected_manifest_sha256):
    require(edition in REQUIRED,'Unknown historical archive scope')
    root=Path(root).resolve()
    require(re.fullmatch(r'[0-9a-f]{64}',expected_manifest_sha256 or '') is not None,'Explicit archive requires NFL_'+edition+'_ARCHIVE_MANIFEST_SHA256')
    manifest_path=root/'ARCHIVE_AUTHENTICATION.json';raw=manifest_path.read_bytes()
    require(hashlib.sha256(raw).hexdigest()==expected_manifest_sha256,'Original archive manifest differs from its explicit external pin')
    manifest=json.loads(raw)
    require(manifest.get('schema')=='NFL_LEGACY_PUBLICATION_ARCHIVE_V1' and manifest.get('edition')==edition,'Original archive identity differs')
    entries=manifest.get('files');require(isinstance(entries,dict) and set(REQUIRED[edition])<=set(entries),'Original archive omits a required historical fixture')
    actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p!=manifest_path}
    require(actual==set(entries),'Original archive contains missing or unpinned files')
    for name,item in entries.items():
        relative=Path(name);require(not relative.is_absolute() and '..' not in relative.parts,'Invalid original archive path')
        path=(root/relative).resolve();require(path.is_relative_to(root),'Original archive path escapes its pinned root')
        value=path.read_bytes()
        require(type(item.get('bytes')) is int and item['bytes']==len(value) and item.get('sha256')==hashlib.sha256(value).hexdigest(),'Original archive file differs from its pinned bytes: '+name)
    source_review=json.loads((root/(edition.lower()+'-source-review.json')).read_bytes())
    require(set(source_review.get('files',{}))<=set(entries),'Historical source review refers to an unpinned file')
    return root

def resolve_historical_root(edition):
    env='NFL_'+edition+'_ARCHIVE_ROOT';pin_env='NFL_'+edition+'_ARCHIVE_MANIFEST_SHA256'
    supplied=os.environ.get(env);pin=os.environ.get(pin_env)
    if supplied:return verify_archive(edition,supplied,pin)
    require(not pin,'An archive digest was supplied without its explicit root')
    verify_public_retirement(edition)
    return None

def historical_root_or_defer(case,edition,always_run=()):
    root=resolve_historical_root(edition)
    if root is not None:return root
    expected=set(DEFERRED_METHODS[edition])|set(ALWAYS_RUN_METHODS[edition])
    actual={n for n in dir(case) if n.startswith('test_')}
    require(actual==expected and tuple(always_run)==ALWAYS_RUN_METHODS[edition],'Historical deferral method inventory changed; unknown assertions cannot be deferred')
    methods=list(DEFERRED_METHODS[edition])
    record={'schema':'NFL_PUBLIC_HISTORICAL_TEST_DEFERRAL_V1','edition':edition,'status':'DEFERRED_WITHDRAWN_FIXTURES',
      'base_commit':'fb55701afb85a96146fe9cf98e7370e6f46b01ab','verified_redirect_blob':REDIRECT_BLOB,
      'deferred_methods':methods,'deferred_method_count':len(methods),'always_run_original_methods':list(always_run),
      'historical_results_pass_claimed':False,'archive_opt_in':'NFL_'+edition+'_ARCHIVE_ROOT with NFL_'+edition+'_ARCHIVE_MANIFEST_SHA256'}
    print(json.dumps(record,sort_keys=True),flush=True)
    raise unittest.SkipTest(edition+' original result assertions deferred: exact preexisting public withdrawal verified; no historical PASS claimed. Supply its externally pinned archive root to execute them.')
