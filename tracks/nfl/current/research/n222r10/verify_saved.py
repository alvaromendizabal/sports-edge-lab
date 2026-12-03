"""Check public aggregate denominators, exposure and source-only repair claims."""
import json
import re
from pathlib import Path
from html.parser import HTMLParser

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'href' in a and tag == 'a': self.links.append(a['href'])
        if 'id' in a: self.ids.add(a['id'])

def verify(root=None):
    root = Path(root or __file__).resolve()
    if root.is_file(): root = root.parent
    e = json.loads((root/'evidence.json').read_text())
    html = (root/'index.html').read_text()
    assert e['completed_game_manifest'] == 179
    for target, correct, graded, missing in [('spread',107,175,4),('totals',98,171,8)]:
        r = e['exploratory_2026'][target]
        assert (r['correct'],r['graded'],r['missing_at_evaluation']) == (correct,graded,missing)
        assert graded + missing == 179
        assert abs(r['accuracy_pct'] - correct/graded*100) < 1e-6
        assert abs(r['full_manifest_lower_pct'] - correct/179*100) < 1e-6
        assert abs(r['full_manifest_upper_pct'] - (correct+missing)/179*100) < 1e-6
    repair = e['source_repair']
    assert repair['spread_quote_settlement_pairs'] == repair['totals_quote_settlement_pairs'] == 179
    assert repair['new_fits'] == repair['model_selection_operations'] == 0
    assert repair['accuracy_rescored'] is False
    assert e['exploratory_2026']['full_manifest_rescore_after_source_repair'] == 'PENDING_OWNER_EXECUTION'
    assert e['canonical_selection_changed'] is False
    assert e['release_readiness']['native_tests_passed'] == 2039
    assert e['release_readiness']['qualification_real_nfl_fits'] == e['release_readiness']['owner_launches'] == 0
    h = e['historical_2025']
    assert h['grammar_accepted'] + h['post_kickoff_records_rejected'] + h['misspelled_label_rejected'] == h['retained_records']
    assert h['games_in_catalog_per_target'] == 264 and h['full_game_manifest'] == 285
    assert h['full_season_quote_coverage_verified'] is False
    assert e['preserved_boards']['status'] == 'FROZEN_HISTORICAL_REPLAY_NOT_REFRESHED'
    assert e['preserved_boards']['season_completed'] + e['preserved_boards']['season_pending_in_saved_census'] == 272
    text = re.sub('<[^>]*>', ' ', html)
    for claim in ['61.14','57.31','59.78–62.01%','54.75–59.22%','179 of 179 source pairs','not yet been rescored','selection-exposed','125 MiB','PARTIAL_RESUMABLE','frozen historical replay','0 R10 owner launches','five minutes old']:
        assert claim in text, claim
    for forbidden in [r's3://',r'/home/sagemaker-user',r'/workspace/',r'\b[0-9]{12}\b',r'\.pyz(?:\W|$)',r'AKIA[0-9A-Z]{16}',r'\"selected_features\"',r'\"calibration_parameters\"']:
        assert not re.search(forbidden, html + json.dumps(e)), forbidden
    p = Links(); p.feed(html)
    for link in p.links:
        if link.startswith('https://'): continue
        path, _, fragment = link.partition('#')
        if not path:
            assert fragment in p.ids, link
            continue
        target = (root/path).resolve()
        if link.split('#')[0].endswith('/'): target /= 'index.html'
        assert target.is_file(), link
    print(json.dumps({'status':'PASS','checks':['exact aggregate arithmetic','full-manifest coverage bounds','source repair not rescored','canonical unchanged','qualification not research','historical sample limits','frozen board status','private-data exclusion','all local navigation targets exist'],'new_real_nfl_fits':0}))

if __name__ == '__main__': verify()
