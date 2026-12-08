"""Map each immutable central-ledger record to its independently applicable receiver evidence."""
from pathlib import Path
import csv, json, hashlib, sys
ledger=Path(sys.argv[1]);out=Path(sys.argv[2])
rows=[json.loads(line) for line in ledger.read_text().splitlines()]
assert len(rows)==86 and len({r['id'] for r in rows})==86
groups=[
((0,2,3,4,5,6,14,16,17,20,21,51),'native catalog and competing-strike coverage','existing receiver evidence','../../../current/{league}/exact-regrade/coverage.json','Sealed native targets are regraded on the refreshed local fixture census. Complete and bounded rival menus produce certified targets; gaps persist where competing asks cannot be bounded.'),
((1,7,13,18,19,22,23,50),'total direction and inversion','existing receiver comparison','../../../current/{league}/exact-regrade/validation.csv','Local registered reverse-score5 total policy and unreversed local score5 have identical targets and distinct rows. Donor football or NBA fitted CDF is not a receiver probability artifact.'),
((8,52,53,54,55,60,80),'earlier-settled weekly switching','new registered local adaptation','receiver-scores.csv#weekly_four_choice','Selection uses earlier verified native ticker settlements and never the held week. Rank four registered local alternatives independently by division.'),
((9,15,34,35,36,37,66,70,76),'sparse team or separate team empirical tails','related local evidence; donor exact recipe requires more inputs','../../../current/{league}/exact-regrade/coverage.json','Current frozen residual rows use a clocked local distribution. A strict last-eight team total tail with traceable eight-game pre-cutoff histories is distinct. Legacy men receiving record preserves its earlier sparse-tail result; no new claim for unused receiver or recipe.'),
((10,40),'timely lineup or availability','specific inputs unavailable','', 'Matching pre-cutoff lineup or injury announcement, receiver-specific player effect, and the signed training version used for that fixture are required.'),
((11,12,72),'four previous tournament games','verified prior-season receiving example','../../../current/historical.md','The 2025–26 receiver has one exact NCAA semifinal with four pregame team scores per side. Both 2024–25 spread/total products and multi-season selection panels remain unverified.'),
((24,25,28,29,30,31,32,33,67,69),'locally shrunk team-score and timely score projections','existing local exact-policy comparison','../../../current/{league}/exact-regrade/validation.csv','Archived timely scores and independent earlier-date shrinkage 2, 5 and 10 have their own registered same-contract scorecards, direct support and market fallback.'),
((26,27,43,44,46,48,49),'two-point disagreement guard','existing local exact-policy comparison','../../../current/{league}/exact-regrade/validation.csv','Local score5-plus-market-close falls back on close lines. Registered score model panel additionally tests the two-point gate on its calibrated score output.'),
((38,77),'team score panels and probability pools','partial local adaptation','receiver-scores.csv#brier_pool_expanding','Local saved calibrated components are eligible for earlier-settled probability pooling. Football play components and the donor opposite-edge recipe are not available as the same saved NCAA predictions.'),
((39,),'prior play efficiency','sport-specific inputs unavailable','','American-football EPA per play has no corresponding NCAA basketball play-level possessions with an as-of receiver fit.'),
((41,47,65),'nearby exchange strikes and score key numbers','specific inputs unavailable','','The selected exact target is available. This receiver panel has no verified full same-second neighboring bidirectional strike surfaces and frozen basketball integer-mass model for all targets.'),
((42,45,57),'expanding or trailing Brier-weighted probability pool','new registered local adaptation','receiver-scores.csv#brier_pool_expanding','Earlier common settled outcomes weight distinct locally calibrated probability histories; short data windows or identical component histories trigger reported native fallback.'),
((56,64),'two-model agreement and pair repricing','new registered related control','receiver-scores.csv#earlier_disagreement_route','Timely saved scores and local earlier-score model agree or are routed from earlier settled disagreements. This adaptation and the four-vote comparison do not claim the identical NFL base models.'),
((58,59),'weekly market-offset logit','specific inputs unavailable','','A complete historical target-price feature panel with pre-fit offset, frozen receiver coefficient histories and held-train splits is unavailable for these no-base-refit comparisons.'),
((61,62),'held-week comparable score-error transport','new registered local adaptation','receiver-scores.csv#transport_all','Earlier native settlements and timely saved receiver score forecasts support all-residual and nearest-160 variants. Feature distance uses expected margin and total. Between-model score disagreement required by the donor three-model version is absent.'),
((63,71,73,81,85),'saved forecast family pooling, repricing or voting','new registered local adaptation','receiver-scores.csv#four_family_majority','Requires four live local directions including fixed native comparator. Ties and missing direction use that native comparator. Historical donor object identities or grids are outside this four-lane test.'),
((68,),'four-way held forecast vote','new registered local adaptation','receiver-scores.csv#four_family_majority','Vote the four registered local sources on the single frozen target. Original donor family membership differs.'),
((74,83),'earlier disagreement routing','new registered local adaptation','receiver-scores.csv#earlier_disagreement_route','Compare only earlier disagreements settled before the week freeze, with a preset minimum and native tie rule.'),
((75,),'outright transfer across representative contracts','existing local winner control; cross-representative test unavailable','../../../current/{league}/exact-regrade/coverage.json','The winner scorecard preserves its own paired moneyline/native control. An independent additional model-representative winner contract and authenticated calibrated side are absent in this receiver panel.'),
((78,),'book and conference residuals','specific inputs unavailable','','Time-stamped pregame book inputs from the original model training, signed conference membership and paired removed-feature predictions are required.'),
((79,),'signed margin grid','specific inputs unavailable','','Frozen receiver predictions for the complete donor 1,485-setting signed-margin grid and corresponding pregame feature versions are unavailable.'),
((82,84),'whole preceding-season single choice','registered; historical selection inputs unavailable','../../../current/historical.md','One prior-year verified semifinal per division cannot rank the full frozen menu. No complete earlier-season common NCAA target/policy vector and settlement panel is verified. The 2026–27 outcomes cannot select this rule.'),
]
mapping={i:(family,status,proof,detail) for indices,family,status,proof,detail in groups for i in indices}
assert set(mapping)==set(range(86)), sorted(set(range(86))-set(mapping))
result=[]
for i,record in enumerate(rows):
 family,status,proof,detail=mapping[i]
 origin=record.get('origin') or record.get('competition') or record.get('receiver') or record.get('receiving_league') or record['id'].split('_')[0]
 if isinstance(origin,list):origin='; '.join(origin)
 for league in ('ncaam','ncaaw'):
  result.append(dict(donor_index=i+1,record_id=record['id'],donor=origin,donor_source_id=record.get('parent_id') or '',receiver=league,method=family,receiver_status=status,evidence=proof.replace('{league}',league),what_was_tested_or_missing=detail,record_sha256=hashlib.sha256(json.dumps(record,sort_keys=True,separators=(',',':')).encode()).hexdigest()))
with (out/'donor-intake.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=result[0]);w.writeheader();w.writerows(result)
