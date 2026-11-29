"""Public report contract; no private model, source archive, or fitting code."""
import datetime as dt
import json
import struct
from collections import Counter
from pathlib import Path


def verify(root):
    root = Path(root)
    board = root / 'week-12-field-notes/n217'
    read = lambda p: json.loads(p.read_text())
    data = read(board / 'week-12-picks.json')
    prior = read(root / 'week-12-field-notes/n216/week-12-picks.json')
    options = read(board / 'all-book-options.json')
    weather = read(board / 'weather.json')
    status = read(root / 'n217-execution-status.json')
    errors = []
    def check(ok, message):
        if not ok: errors.append(message)
    def clock(s): return dt.datetime.fromisoformat(s.replace('Z', '+00:00'))
    def private_free(v):
        if isinstance(v, dict):
            return not (set(v) & {'candidate', 'recipe', 'config', 'fit_key', 'fit_sha256', 'baseline_fit_sha256', 'issue_id'}) and all(private_free(x) for x in v.values())
        if isinstance(v, list): return all(private_free(x) for x in v)
        if isinstance(v, str): return not any(p in v for p in ['/home/sagemaker-user', 's3://', '.pyz'])
        return True
    for name, value in [('selected forecasts',data),('comparison options',options),('weather',weather)]:
        check(private_free(value), name + ': private publication field')
    check(data['edition'] == 'N217', 'wrong report edition')
    check(data['forecast_issued_utc'] == '2026-11-29T04:53:55.956057+00:00', 'issue clock changed')
    check(len(data['games']) == len({g['id'] for g in data['games']}) == 16, 'incomplete full-week population')
    check(Counter(g['state'] for g in data['games']) == {'upcoming':11,'final':5}, 'changed issue/replay population')
    check((status['completed_units'],status['failed_units'],status['estimator_fits'],status['calibrator_fits'],status['optimizer_completions']) == (33,0,132,396,528), 'wrong fitting evidence')
    check(status['scientific_status'] == 'PARTIAL_RESUMABLE' and status['v13_status'] == 'INCOMPLETE', 'overstated acceptance')
    check(status['occupancy_gate'] == 'BELOW_THRESHOLD', 'failed throughput gate hidden')
    check(data['execution']['new_optimizer_calls_for_this_publication'] == 0, 'render claimed model fits')
    check([(x['wins'],x['losses'],x['settlement_pushes']) for x in data['champions'] if x['objective']=='strict_wins'] == [(100,64,4),(101,67,0)], 'retained results changed')
    check([(data['new_n217_champions'][target]['strict_wins']['selection_score'][k]) for target in ['margin','total'] for k in ['wins','losses','settlement_pushes']] == [85,79,4,90,78,0], 'new model comparison changed')
    for game in data['games']:
        if game['state'] == 'final':
            check(game == next(g for g in prior['games'] if g['id']==game['id']), game['id']+': original/replay record changed')
            continue
        check(clock(game['issue']) < clock(game['kickoff_utc']), game['id']+': post-kickoff issue')
        check(game['total'] >= abs(game['margin']), game['id']+': negative implied score')
        check(set(game['new_n217_alternatives']) == {'wins','probability','logloss'}, game['id']+': missing objective')
        for target in ['margin','total']:
            pick=game['picks']['wins'][target]
            check(0 <= pick['probability'] <= 1 and 0 <= pick['p_push'] <= 1, game['id']+': invalid probability')
            check(clock(pick['quote_utc']) <= clock(pick['issued_utc']), game['id']+': quote leaked past issue')
            diagnostic=game['probability_diagnostics'][target]
            if diagnostic['status']=='ESTIMATE_UNSTABLE':
                check(pick['probability_display_status']=='ESTIMATE_UNSTABLE', game['id']+': flagged confidence promoted')
    check(len(options)==128 and Counter(o['source'] for o in options)=={'draftkings':44,'kalshi':40,'polymarket':44}, 'incorrect three-source comparison coverage')
    for option in options:
        check(abs(option['p_win']+option['p_loss']+option['p_push']-1)<3e-6,'comparison probability conservation')
        check(abs(option['expected_profit_per_unit']-(option['p_win']*(option['decimal_price']-1)-option['p_loss']))<1e-5,'comparison return arithmetic')
    check(len(weather['games'])==11, 'missing venue context')
    for game in weather['games']:
        check(clock(game['forecast_issued_utc'])<=clock(game['captured_utc'])<=clock(weather['captured_utc'])<clock(data['forecast_issued_utc']),game['game_id']+': weather clocks invalid')
        check([r['offset_hours'] for r in game['samples']]==[0,1,2,3,4],game['game_id']+': incomplete weather horizon')
    markup=(board/'index.html').read_text()
    check('Confidence under review' in markup and 'Probability-accuracy model' in markup,'confidence distinction missing')
    for number in range(1,5):
        raw=(board/f'week-12-picks-{number}.png').read_bytes()
        check(raw[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',raw[16:24])==(1170,2500),'invalid phone image')
    return errors


if __name__ == '__main__':
    errors=verify(Path(__file__).resolve().parent)
    print(json.dumps({'status':'FAIL' if errors else 'PASS','errors':errors}))
    raise SystemExit(bool(errors))
