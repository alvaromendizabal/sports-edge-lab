"""Evaluate the FBS V15 frozen totals reversal on an already sealed native target."""
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
import json
import re

FREEZE = 'FBS_V15_NFL_TOTAL_REVERSAL_FORWARD_20261207_R1'
FREEZE_SHA = '07d6a4d5b0633e6195f1a392351c44cd06afdffef9bbaa4b9e8bc0b1d1500b3b'
MODEL = 'fbs_nfl_tree_total_reversed_q45'
ORIGINAL = 'fbs_nfl_tree_total_original_q45'
THRESHOLD = Fraction(9,20)
TARGETS = {'V15_T15_TOTAL_MAXIMIN_CERTIFIED_R1','V15_T15_TOTAL_MAXIMIN_OBSERVED_R1'}
PINNED_LAWS = {'401862844':'4610d1df55f64f05d98e453a4f635b08e67ebb621a38e46cad4ac1640bd46389'}

def canonical(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()

def time(s):
    d=datetime.fromisoformat(s.replace('Z','+00:00'))
    if d.tzinfo is None:raise ValueError('An aware UTC timestamp is required')
    return d

def verify_forward_release(freeze_bytes,commit_sha,commit_utc,cutoff_utc):
    """Call with the verified GitHub commit containing the exact public freeze bytes."""
    if sha256(freeze_bytes).hexdigest()!=FREEZE_SHA or not re.fullmatch('[a-f0-9]{40}',commit_sha):raise ValueError('Release identity mismatch')
    if time(commit_utc)>=time(cutoff_utc):raise ValueError('Target predates first durable freeze')
    return {'freeze_id':FREEZE,'freeze_sha256':FREEZE_SHA,'github_commit':commit_sha,'published_utc':commit_utc}

def rational(x):
    if isinstance(x,(bool,float)):raise ValueError('Supply a string or integer native price/strike')
    return Fraction(x)

def _admitted(tape,target):
    g=str(target['game_id'])
    if tape is None or str(tape.get('game_id'))!=g:return False,'no committed score law for this fixture'
    expected=PINNED_LAWS.get(g)
    if expected is None:return False,'score law absent from the prereleased fixture registry'
    body={k:v for k,v in tape.items() if k!='score_mass_sha256'}
    if sha256(canonical(body)).hexdigest()!=tape.get('score_mass_sha256') or tape.get('score_mass_sha256')!=expected:raise ValueError('Corrupt committed FBS total mass')
    if tape.get('freeze_sha256')!=FREEZE_SHA or tape.get('freeze_id')!=FREEZE or tape.get('model')!='trees2020_global':raise ValueError('Wrong challenger forecast recipe')
    if (target.get('cutoff_utc') and time(tape['cutoff_utc'])!=time(target['cutoff_utc'])) or (target.get('scheduled_start_utc') and time(tape['scheduled_start_utc'])!=time(target['scheduled_start_utc'])):return False,'schedule changed since score-law commitment'
    if any(target.get(k) and tape[k]!=target[k] for k in ('home','away')):raise ValueError('Native fixture teams disagree')
    until=time(target.get('quote_utc') or target.get('cutoff_utc') or tape['cutoff_utc'])
    if any(time(tape[k])>until for k in ('model_input_latest_utc','score_projection_precommitted_utc','training_information_cutoff_utc')):return False,'score evidence arrived after decision clock'
    return True,None

def challenger_pick(tape,target):
    """Compute a side. The caller records actual binding, release receipt, and durable issue clock."""
    allowed=TARGETS | {'V15_PREGAME_LATEST_TOTAL_MAXIMIN_R1'} if target.get('evidence_level')=='preview' else TARGETS
    if target.get('kind')!='total' or target.get('competition','FBS')!='FBS' or target.get('target_id') not in allowed:raise ValueError('Wrong native target')
    if target.get('status')!='selected':raise ValueError('No selected native target')
    if not target.get('target_sha256') or not target.get('ticker'):raise ValueError('Unsealed native total')
    level=target.get('evidence_level')
    if level in ('certified','observed'):
        cut=target.get('cutoff_utc') or (tape or {}).get('cutoff_utc')
        if not cut or time(target['quote_utc'])!=time(cut):raise ValueError('Native price clock differs from T-15')
    elif level!='preview':raise ValueError('Unknown evidence class')
    a,b=rational(target['yes_ask']),rational(target['no_ask'])
    if not(0<a<=1 and 0<b<=1 and a+b>=1):raise ValueError('Invalid two-sided purchase quotes')
    control='YES' if a>b else 'NO'
    if control!=target['control_side']:raise ValueError('Native market control disagrees')
    line=rational(target['threshold']);predicate=target.get('predicate')
    if predicate not in ('gt','ge','gte','greater_or_equal'):raise ValueError('Unsupported total predicate')
    if not all(target.get(k) for k in ('yes_label','no_label','terms_sha256')):raise ValueError('Named native total terms are missing')
    ok,reason=_admitted(tape,target)
    if ok:
        mass=tape['total_mass'];total=tape['global_draws']
        if any(type(x)!=int or type(n)!=int or x<0 or n<=0 for x,n in mass) or len(set(x for x,n in mass))!=len(mass) or sum(n for x,n in mass)!=total:raise ValueError('Incomplete score law')
        hit=sum(n for x,n in mass if (x>line or x==line and predicate!='gt'))
        original=Fraction(2*hit+1,2*total+2);p=1-original
        side='YES' if p>THRESHOLD else 'NO';origside='YES' if original>THRESHOLD else 'NO'
    else:
        p=original=a/(a+b);side=origside=control
    chosen=p if side=='YES' else 1-p
    return dict(kind='total',game_id=str(target['game_id']),target_id=target['target_id'],target_sha256=target['target_sha256'],ticker=target['ticker'],
        freeze_id=FREEZE,freeze_sha256=FREEZE_SHA,model_id=MODEL,original_id=ORIGINAL,threshold_exact=str(THRESHOLD),line=str(line),side=side,pick=target[side.lower()+'_label'],
        probability_yes_exact=str(p),probability_yes=float(p),pick_probability_exact=str(chosen),pick_probability=float(chosen),
        original_probability_yes_exact=str(original),original_side=origside,original_pick=target[origside.lower()+'_label'],control_side=control,method='direct' if ok else 'fallback',
        fallback_reason=reason,score_mass_sha256=tape['score_mass_sha256'] if ok else None,
        forecast_commitment_utc=tape['score_projection_precommitted_utc'] if ok else None)

def settle_challenger(issue,target,native_settlement):
    """Return the matched grade for a previously persisted issue and upstream verified settlement."""
    if target.get('evidence_level')=='preview' or issue.get('issue_category') in ('early_quote_preview','latest_pregame_preview'):
        raise ValueError('Pregame previews are ineligible for historical cutoff grades')
    if any(issue.get(k)!=target.get(k) for k in ('game_id','ticker','target_id','target_sha256')):raise ValueError('Issue no longer matches original target')
    if issue.get('freeze_sha256')!=FREEZE_SHA or issue.get('model_id')!=MODEL:raise ValueError('Wrong frozen issue')
    if any(native_settlement.get(k)!=target.get(k) for k in ('game_id','ticker','target_id','target_sha256')):raise ValueError('Wrong settlement identity')
    if native_settlement.get('settlement_status')!='verified' or native_settlement.get('result') not in ('YES','NO'):return {'settlement_status':'ungraded'}
    result=native_settlement['result']
    return dict(settlement_status='verified',result=result,correct=issue['side']==result,original_correct=issue['original_side']==result,control_correct=issue['control_side']==result)
