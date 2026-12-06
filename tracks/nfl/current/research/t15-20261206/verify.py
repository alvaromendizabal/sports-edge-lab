"""Verify the published aggregate and all-game snapshot without private inputs."""
from pathlib import Path
import csv, json, math

root = Path(__file__).parent
summary = json.loads((root / 'summary.json').read_text())
rows = list(csv.DictReader((root / 'all-games.csv').open()))
assert len(rows) == 816
assert len({r['game_id'] for r in rows}) == 272
assert len({(r['game_id'], r['market']) for r in rows}) == len(rows)
assert summary['new_inferences'] + summary['reused_evaluations'] == summary['total_evaluations'] == 4760
assert summary['authenticated_upcoming_picks'] == 0
for market, expected in summary['markets'].items():
    completed = [r for r in rows if r['market'] == market and r['fixture_status'] == 'COMPLETED']
    cov = expected['coverage']
    assert len(completed) == cov['completed_fixtures'] == 180
    for status, key in [('ELIGIBLE', 'eligible'), ('NO_QUALIFYING_PAIR', 'no_qualifying_pair'), ('UNRESOLVED', 'unresolved')]:
        assert sum(r['coverage_status'] == status for r in completed) == cov[key]
    assert cov['eligible'] + cov['no_qualifying_pair'] + cov['unresolved'] == 180
for metric in summary['leaderboard']:
    c, n = int(metric['correct']), int(metric['graded'])
    assert int(metric['wrong']) + c == n
    assert abs(float(metric['accuracy']) - c / n) < 1e-12
    assert int(metric['additional_correct_for_70']) == max(0, math.ceil(0.7 * n) - c)
    if metric['matched_control_games']:
        assert int(metric['paired_net_correct']) == int(metric['model_only_correct']) - int(metric['control_only_correct'])
week = list(csv.DictReader((root / 'dec6-13-board.csv').open()))
assert len(week) == 81 and len({r['game_id'] for r in week}) == 27
assert not any(r['best_trained_pick'] for r in week)
for name in ['index.html', 'summary.json', 'selected-leaders.csv', 'all-games.csv', 'dec6-13-board.csv', 'next-168-hours.csv']:
    text = (root / name).read_text()
    assert not any(s in text for s in ['s3://', '/home/sagemaker-user', 'T15_RETAINED/N', 'T15_WINNER/N', 'yes_ask', 'no_ask', 'cdf_beta', 'all_no_market', 'football_control'])
print('PASS: exact fixture/market coverage, matched metric arithmetic, zero missing-pick substitution and public-data boundary')
