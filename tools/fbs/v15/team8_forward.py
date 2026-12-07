"""Price the precommitted FBS Team8 score mass on an already sealed native target."""
from datetime import datetime, timedelta
from fractions import Fraction
from hashlib import sha256
import json
import re

MODEL = 'v160_team8'
FREEZE_HASH = '1b886f9107ecfe7196f791f3bcd5f53a05ffdcf574eeef398731c7c313b390cb'
REGISTRY = 'fb110b493b7afd9ae759d888b779358be5bd43d999faa57a4cbc37c71b3d1873'
COMMIT = '8b3027c6ccfbb5d67e9fda507deed8fef4724fca'
PUBLISHED = '2026-12-07T04:31:01Z'


def digest(doc):
    encoded = json.dumps(doc, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()
    return sha256(encoded).hexdigest()


def stamp(value):
    result = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if result.utcoffset() is None:
        raise ValueError('Team8 issue requires an aware native clock')
    return result


def fixture_law(raw, game):
    if sha256(raw).hexdigest() != FREEZE_HASH:
        raise ValueError('Team8 public freeze differs from the immutable GitHub commitment')
    doc = json.loads(raw)
    if digest({k:v for k,v in doc.items() if k != 'body_sha256'}) != doc['body_sha256'] or doc['registration_sha256'] != REGISTRY or doc['model_id'] != MODEL:
        raise ValueError('Team8 law or registered model changed')
    rows = [f for f in doc['fixtures'] if str(f['game_id']) == str(game['game_id'])]
    if not rows:
        return None
    if len(rows) != 1:
        raise ValueError('Ambiguous frozen Team8 fixture')
    row = rows[0]
    if (row['home'], row['away']) != (game['home'], game['away']) or any(stamp(row[k]) != stamp(game[k]) for k in ('cutoff_utc','scheduled_start_utc')):
        return None
    if stamp(row['scheduled_start_utc'])-stamp(row['cutoff_utc']) != timedelta(seconds=900) or not stamp(row['as_of_utc']) <= stamp(PUBLISHED) <= stamp(row['cutoff_utc']):
        raise ValueError('Unqualified Team8 release or kickoff clock')
    if row['model_registration'] != REGISTRY or row['score_mass_sha256'] != digest(row['score_mass']):
        raise ValueError('Invalid frozen score mass')
    return row


def amounts(mass):
    values = {int(k): Fraction(v) for k,v in mass.items()}
    if len(values) != len(mass) or any(n < 0 for n in values.values()) or sum(values.values()) != 1:
        raise ValueError('Team8 score law does not normalize')
    return values


def handicap(value):
    v = Fraction(value)
    return format(float(v), '+g')


def prediction(law, target, mode, issued_utc, target_seal):
    """Return a separate first issue for one observed or certified market target."""
    if not law or target.get('status') != 'selected':
        return None
    if (digest({k:v for k,v in target.items() if k != 'target_sha256'}) != target.get('target_sha256') or
            str(target['game_id']) != str(law['game_id']) or target.get('competition') != 'FBS' or
            not target['ticker'].startswith(target['event_ticker']+'-') or
            any(not re.fullmatch('[0-9a-f]{64}',x or '') for x in [target_seal,target.get('terms_sha256')])):
        raise ValueError('Team8 target evidence does not bind')
    cut, kick, quote, issued = [stamp(v) for v in (law['cutoff_utc'],law['scheduled_start_utc'],target['quote_utc'],issued_utc)]
    if not stamp(PUBLISHED) <= quote <= issued:
        raise ValueError('Team8 native quote or issue predates release or confirmation')
    kind=target['kind']
    if mode=='preview':
        if not quote <= issued < kick or kind!='winner' and target.get('evidence_level')!='preview':
            raise ValueError('Team8 preview crossed kickoff or lacks preview evidence')
        category='early_quote_preview' if issued<cut else 'latest_pregame_preview'
    elif mode=='capture':
        if quote!=cut or kind!='winner' and target.get('evidence_level') not in ('certified','observed'):
            raise ValueError('Team8 cutoff market clock or evidence level differs')
        category='as_issued_at_cutoff' if issued==cut else 'late_pregame_issue' if issued<kick else 'retrospective_replay'
    else:
        raise ValueError('Unknown Team8 issue mode')
    expected_id=('FBS_NATIVE_WINNER_SETTLEMENT_NO_PRICE_R1' if kind=='winner' else
                 'V15_T15_'+kind.upper()+'_MAXIMIN_'+('observed' if mode=='preview' else target['evidence_level']).upper()+'_R1')
    allowed={expected_id}
    if mode=='preview' and kind!='winner':allowed.add('V15_PREGAME_LATEST_'+kind.upper()+'_MAXIMIN_R1')
    if target['target_id'] not in allowed:
        raise ValueError('Foreign Team8 target')
    predicate=target.get('predicate')
    if predicate not in ('gt','ge','gte','greater_or_equal'):
        raise ValueError('Unsupported native predicate')
    if kind=='total':
        values=amounts(law['score_mass']['combined_points']);line=Fraction(target['threshold']);sign=1
        labels=[target['yes_label'],target['no_label']]
        if not labels[0].startswith(('Over ','At least ')):raise ValueError('Unsupported total orientation')
    elif kind in ('winner','spread'):
        if {target['yes_team'],target['no_team']}!={law['home'],law['away']}:raise ValueError('Foreign Team8 native team')
        sign=1 if target['yes_team']==law['home'] else -1
        values=amounts(law['score_mass']['winner_home_margin_excluding_zero' if kind=='winner' else 'home_minus_away'])
        line=Fraction(0) if kind=='winner' else -Fraction(target['yes_handicap'])
        labels=[target[s+'_team'] if kind=='winner' else target[s+'_team']+' '+handicap(target[s+'_handicap']) for s in ('yes','no')]
        if kind=='spread' and Fraction(target['yes_handicap'])!=-Fraction(target['no_handicap']):raise ValueError('Non-opposing native handicaps')
    else:raise ValueError('Unsupported native market')
    yes=sum((p for x,p in values.items() if x*sign>line or x*sign==line and predicate!='gt'),Fraction(0))
    side='YES' if yes>Fraction(1,2) else 'NO';choice=yes if side=='YES' else 1-yes
    return dict(model_id=MODEL,game_id=target['game_id'],kind=kind,target_id=target['target_id'],ticker=target['ticker'],target_sha256=target['target_sha256'],
                target_seal=target_seal,terms_sha256=target['terms_sha256'],side=side,pick=(labels[0] if side=='YES' else labels[1]),probability_yes_exact=str(yes),
                pick_probability_exact=str(choice),pick_probability=float(choice),control_side=target.get('control_side'),quote_utc=target['quote_utc'],
                issued_utc=issued_utc,cutoff_utc=law['cutoff_utc'],issue_category=category,forecast_sha256=FREEZE_HASH,
                score_mass_sha256=law['score_mass_sha256'],release_commit=COMMIT,release_utc=PUBLISHED)


def grade(issue,target,adjudication):
    if issue.get('issue_category') in ('early_quote_preview','latest_pregame_preview'):
        raise ValueError('Pregame previews are ineligible for historical cutoff grades')
    if issue.get('model_id')!=MODEL or issue.get('forecast_sha256')!=FREEZE_HASH or issue.get('release_commit')!=COMMIT:
        raise ValueError('Wrong Team8 model or forecast commitment')
    if any(issue.get(k)!=target.get(k) for k in ('game_id','kind','ticker','target_id','target_sha256','terms_sha256')) or stamp(issue['quote_utc'])!=stamp(issue['cutoff_utc']):
        raise ValueError('Team8 issue differs from native cutoff target')
    required=('ticker','target_id','target_sha256','game_id')
    if any(adjudication.get(k)!=target.get(k) for k in required):raise ValueError('Team8 settlement bound to different native contract')
    status=adjudication.get('status');result=adjudication.get('native_result')
    return dict(status=status,result=result if status=='verified' else None,
                correct=issue['side']==result if status=='verified' and result in ('YES','NO') else None,
                control_correct=issue['control_side']==result if status=='verified' and result in ('YES','NO') and issue.get('control_side') else None,
                issue_category=issue['issue_category'],as_issued_at_cutoff=issue['issue_category']=='as_issued_at_cutoff',
                issue_sha256=digest(issue),model_id=MODEL,target_sha256=issue['target_sha256'])
