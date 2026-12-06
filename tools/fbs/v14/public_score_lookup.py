"""Evaluate a published pregame score distribution at a frozen native contract."""
from fractions import Fraction


def lookup_forecast(tape,contract):
    """Return the designated side and exact probabilities for a contract in its native orientation."""
    if str(tape['game_id'])!=str(contract['game_id']):raise ValueError('Forecast and fixture do not match')
    if contract.get('cutoff_utc'):
        from datetime import datetime
        read=lambda x:datetime.fromisoformat(x.replace('Z','+00:00'))
        if read(tape['cutoff_utc'])!=read(contract['cutoff_utc']):raise ValueError('Forecast cutoff changed')
    kind=contract['kind'];home=tape['home'];away=tape['away']
    def rational(v):
        if isinstance(v,float):raise ValueError('Supply native decimal strings or exact rational numbers')
        return Fraction(v)
    if kind=='total':
        cutoff=rational(contract['threshold'])
        counts=tape['total_mass']
        sgn=1
    elif kind in ('winner','winner_unrestricted','spread'):
        if {contract['yes_team'],contract['no_team']}!={home,away}:raise ValueError('Both native team sides must match')
        sgn=1 if contract['yes_team']==home else -1
        cutoff=-rational(contract['yes_handicap']) if kind=='spread' else Fraction(0)
        if kind=='spread' and rational(contract['no_handicap'])!=cutoff:raise ValueError('Signed spread terms disagree')
        counts=tape['home_margin_mass']
    else:raise ValueError('Unsupported contract kind')
    total=sum(count for _,count in counts)
    if total!=tape['draws']:raise ValueError('Incomplete committed forecast')
    above=sum(n for val,n in counts if sgn*val>cutoff)
    ties=sum(n for val,n in counts if sgn*val==cutoff)
    if kind in ('winner','winner_unrestricted'):
        num=1+2*above+ties
    else:
        predicate=contract.get('predicate')
        if predicate is None and kind=='total' and contract.get('yes_label')=='Over '+str(contract['threshold']):
            predicate='gt'
        if predicate not in ('gt','ge','gte','greater_or_equal'):raise ValueError('Unknown native payoff predicate')
        num=1+2*(above+(ties if predicate!='gt' else 0))
    p=Fraction(num,2*total+2);side='YES' if p>Fraction(1,2) else 'NO'
    if kind=='total':
        label=contract.get(side.lower()+'_label')
        if not label:
            eq=rational(contract['threshold']).denominator==1
            head=(('At least ' if predicate!='gt' and eq else 'Over ') if side=='YES' else ('At most ' if predicate=='gt' and eq else 'Under '))
            label=head+str(contract['threshold'])
    else:
        label=contract[side.lower()+'_team']
        if kind=='spread':
            val=rational(contract[side.lower()+'_handicap'])
            from decimal import Decimal
            dec=Decimal(val.numerator)/Decimal(val.denominator)
            label+=' '+('+' if dec>=0 else '')+format(dec,'f')
    return dict(kind=kind,game_id=tape['game_id'],ticker=contract.get('ticker'),target_id=contract.get('target_id'),
        forecast_commitment_utc=tape['score_precommitted_utc'],projection_registered_utc=tape['published_lookup_created_utc'],
        model_id=tape['policy_id'],side=side,pick=label,probability_yes_exact=str(p),pick_probability_exact=str(p if side=='YES' else 1-p),
        probability_yes=float(p),pick_probability=float(p if side=='YES' else 1-p))
