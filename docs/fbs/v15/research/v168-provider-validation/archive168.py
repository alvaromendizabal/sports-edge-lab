"""Regrade saved FBS decisions on individual signed Kalshi payoffs and new observed prices."""
import base64
import csv
import gzip
import hashlib
import io
import itertools
import json
import math
import zipfile
from collections import defaultdict
from datetime import datetime
from fractions import Fraction

import numpy as np
from contract_bindings import settled_targets
from legacy_grid import policy_id


def sha(body):
    return hashlib.sha256(body).hexdigest()


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def csv_bytes(rows):
    if not rows:
        return b''
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode()


def csv_rows(raw):
    return csv.DictReader(io.StringIO(gzip.decompress(raw).decode()))


def read_archive(raw):
    return zipfile.ZipFile(io.BytesIO(raw))


def stamp(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00')).timestamp()


def present(value):
    return value in (True, 1, '1', 'True', 'direct')


def wilson(k, n):
    if not n:
        return None, None
    z=1.95996398454
    mid=(k+z*z/2)/(n+z*z)
    delta=z*math.sqrt(k*(n-k)/n+z*z/4)/(n+z*z)
    return round(mid-delta,6),round(mid+delta,6)


def ints(bits):
    return int.from_bytes(np.packbits(np.asarray(bits,dtype=bool),bitorder='little').tobytes(),'little')


def clean_native(rows, fixed, expanded):
    out={}
    for t,s,_ in rows:
        k=t['kind'];gid=str(t['game_id'])
        if str(t['season'])!='2026' or (k!='winner' and t['evidence_level']!='observed'):continue
        if t['target_sha256'] not in fixed:continue
        r=dict(t, result=s['result'],fixed_side=fixed[t['target_sha256']],source='saved native exact observed',settlement_utc=s['settlement_ts'])
        if k=='winner':
            exp=expanded.get(gid,{})
            if exp.get('source')=='opposing':
                # Represent both price and pick on the chosen opposing-team binary.
                r.update(ticker=exp['ticker'],yes_team=t['away'],no_team=t['home'],yes_label=t['away'],no_label=t['home'],quote_utc=exp['quote_utc'],
                         yes_ask=exp['yes_ask'],no_ask=exp['no_ask'],control_side=exp['native_control_side'],result=exp['native_result'],
                         fixed_side='NO' if r['fixed_side']=='YES' else 'YES',source='saved native complementary winner')
                if (r['result']=='YES')==(s['result']=='YES'):raise ValueError('Same outcome on opposing winner contracts')
            elif r['control_side'] not in ('YES','NO'):
                r['source']='established winner without paired prices'
        out[gid,k]=r
    return out


def signature(t):
    """The payoff is home covers the signed line, home wins, or the game goes over."""
    k=t['kind']; gid=str(t['game_id'])
    if k=='winner':
        if t['yes_team'] not in (t['home'],t['away']):raise ValueError('Unidentified winner YES team')
        return (gid,k), t['yes_team']==t['away']
    if k=='total':
        return (gid,k,Fraction(str(t['threshold'])),t.get('predicate') or 'gt'),False
    if t['yes_team'] not in (t['home'],t['away']):raise ValueError('Unidentified spread YES team')
    h=Fraction(str(t['yes_handicap']))
    # Half points are exact complements. With integral points a team change cannot imply
    # the same signed proposition across opposite orientations without examining tie rules.
    if h.denominator==1:
        return (gid,k,h,t['yes_team'],t.get('predicate') or 'gt'),False
    invert=t['yes_team']==t['away']
    return (gid,k,-h if invert else h,t.get('predicate') or 'gt'),invert


class Cohort:
    def __init__(self,label,kind,targets,old_rows):
        self.label,self.kind=label,kind
        self.rows=sorted((r for r in targets if r['kind']==kind),key=lambda r:str(r['game_id']))
        n=len(self.rows);self.mask=(1<<n)-1
        self.truth=ints([r['result']=='YES' for r in self.rows])
        self.fixed=ints([r['fixed_side']=='YES' for r in self.rows])
        self.paired=ints([r['control_side'] in ('YES','NO') for r in self.rows])
        self.control=ints([r['control_side']=='YES' for r in self.rows])
        self.ids={str(r['game_id']):i for i,r in enumerate(self.rows)}
        if len(self.ids)!=n:raise ValueError('Multiple targets for a fixture/market')
        self.target_digest=sha(encode([[r['game_id'],r['ticker'],r.get('quote_utc'),r.get('yes_ask'),r.get('no_ask'),r['result'],r['control_side'],r['fixed_side']] for r in self.rows]))
        self.bind={}
        for t,s,f in old_rows:
            if t['kind']!=kind or str(t['season'])!='2026':continue
            i=self.ids.get(str(t['game_id']))
            if i is None:continue
            selected=self.rows[i]
            if stamp(t['cutoff_utc'])!=stamp(selected['cutoff_utc']):continue
            a,old_inverse=signature(t);b,new_inverse=signature(selected)
            if a!=b:continue
            reverse=old_inverse!=new_inverse
            if (s['result']=='YES')^reverse != (selected['result']=='YES'):continue
            for ref in (f,t['target_sha256']):self.bind[ref]=i,reverse
        self.cards=[];self.leaders={};self.prior_candidates={}
    def add(self,family,policy,direct,side,prior=None,clock='held; source-qualified',keep=True,control_fallback=False):
        active=self.mask & direct
        fallback=self.control if control_fallback else self.fixed
        pred=(side&active)|(fallback&(self.mask^active))
        good=~(pred^self.truth)&self.mask
        km=~(self.control^self.truth)&self.paired
        matched=good&self.paired;n=len(self.rows);k=good.bit_count()
        low,high=wilson(k,n)
        card=dict(population=self.label,market=self.kind,family=family,policy=policy,source_clock=clock,graded=n,correct=k,wrong=n-k,
                  direct=active.bit_count(),common_fallback=0 if control_fallback else n-active.bit_count(),registered_control_fallback=n-active.bit_count() if control_fallback else 0,matched_n=self.paired.bit_count(),matched_model=matched.bit_count(),
                  matched_kalshi=km.bit_count(),both_correct=(matched&km).bit_count(),model_only=(matched&~km).bit_count(),
                  kalshi_only=(km&~matched).bit_count(),both_wrong=((~(matched|km))&self.paired).bit_count(),lower_95=low,upper_95=high,
                  more_for_70=max(0,math.ceil(7*n/10)-k),target_ledger_sha256=self.target_digest)
        self.cards.append(card)
        if keep and active and (family not in self.leaders or (-k,-card['direct'],policy)<self.leaders[family][0]):
            self.leaders[family]=((-k,-card['direct'],policy),card,pred,active)
        if prior and (family not in self.prior_candidates or prior<self.prior_candidates[family][0]):
            self.prior_candidates[family]=(prior,card,pred,active)
    def align(self,order):
        inds=[];tar=[];inverted=[]
        for j,ref in enumerate(order):
            if ref in self.bind:
                i,rev=self.bind[ref];inds.append(j);tar.append(i);inverted.append(rev)
        if len(tar)!=len(set(tar)):raise ValueError('Duplicate signed fixture in archived lane')
        return np.array(inds,dtype=int),np.array(tar,dtype=int),np.array(inverted,dtype=bool)
    def aligned_bits(self,binding,valid,yes):
        inds,target,reverse=binding
        d=np.zeros(len(self.rows),dtype=bool);p=d.copy()
        d[target]=valid[inds];p[target]=yes[inds]^reverse
        return ints(d),ints(p)


def archived_panels(cohorts,m,z,detail=None):
    raw=z.read('evidence/archive-decisions.zip')
    if sha(raw)!='a5ec602d34e2f9dda8c8ac2ba0c24ae2cb096e82bdc894376c9f85649c4bf590':raise ValueError('Panel source hash')
    timing={'possessed','checkpoint-time-qualified'};earlier={}
    for r in csv_rows(m['V165_HISTORICAL_PANEL_CARDS.csv.gz']):
        if r['season']=='2025' and r['source_timing'] in timing and int(r['direct']) and int(r['graded']):
            earlier[r['source_policy'],r['market']]=(-Fraction(int(r['correct']),int(r['graded'])),-int(r['direct']),r['source_policy'])
    with read_archive(raw) as tape:
        source=json.loads(tape.read('contracts.json'));cat=defaultdict(list)
        for group,release,policy,clock,*rest in json.loads(tape.read('catalog.json')):cat[group].append((policy,clock))
        all_count=2*sum(clock in timing for group,items in cat.items() if '/2026/' in group for _,clock in items);count=0
        for group,policies in cat.items():
            family,year,kind=group.split('/')
            if year!='2026':continue
            refs=[r[0] for r in source[group]];width=(len(refs)+7)//8
            bits=np.frombuffer(tape.read(group+'.bin'),np.uint8).reshape(len(policies),2,width)
            for c in cohorts[kind]:
                b=c.align(refs)
                for i,(name,clock) in enumerate(policies):
                    if clock not in timing:continue
                    a,p=np.unpackbits(bits[i],axis=1,bitorder='little')[:,:len(refs)].astype(bool)
                    direct,side=c.aligned_bits(b,a,p);count+=1
                    if detail and (count==1 or count%2048==0 or count==all_count):detail(f'{count:,}/{all_count:,} archived spread and total scorecards; {all_count-count:,} left')
                    c.add('five archived panel releases' if family=='panels' else 'seven distribution releases',name,direct,side,earlier.get((name,kind)),clock)
    raw=z.read('evidence/winner-campaign-calls.zip')
    if sha(raw)!='6c5a04e72577691212dcc79655e79eee1cdb1cf531c81627ae1881460bd4c825':raise ValueError('Winner tape source hash')
    with read_archive(raw) as tape:
        orders=json.loads(tape.read('orders.json'))
        source_priors={}
        for r in csv_rows(m['V166_WINNER_CONTROL_CARDS.csv.gz']):
            if r['season']=='2025' and r['clock_qualified_archive_direct'] and int(r['clock_qualified_archive_direct'])>0:
                source_priors[r['source'],r['policy']]=(-Fraction(int(r['correct']),int(r['graded'])),-int(r['clock_qualified_archive_direct']),r['policy'])
        for group,order in orders.items():
            family,year=group.split('/')
            if year!='2026':continue
            policies=json.loads(tape.read(group+'.json'))
            for c in cohorts['winner']:
                b=c.align(order)
                for name,md,sd,*_ in policies:
                    a,p=(np.unpackbits(np.frombuffer(base64.b64decode(x),np.uint8),bitorder='little')[:len(order)].astype(bool) for x in (md,sd))
                    direct,side=c.aligned_bits(b,a,p)
                    c.add(family+' archived winner campaigns',name,direct,side,source_priors.get((family+'-campaign',name)),clock='clock-qualified archive decisions')


def spread_grid(cohorts,m,z):
    reg=json.loads(z.read('legacy_grid_registration.json'));margins=json.loads(gzip.decompress(z.read('archive_margins.json.gz')))
    recipes=sorted([(*w,b,p,method) for w,b,p,method in itertools.product(*(reg['recipes'][k] for k in ('weights','bias','pull','method')))],key=policy_id)
    names=[policy_id(v) for v in recipes]
    weights=np.asarray([r[:3] for r in recipes]);bias=np.asarray([r[3] for r in recipes]);pull=np.asarray([r[4] for r in recipes]);methods=np.asarray([r[5] for r in recipes])
    with read_archive(m['FBS_V164_ARCHIVE_POOL_DECISIONS.zip']) as a, read_archive(a.read('grid/spread/observed.zip')) as saved:
        old=json.loads(saved.read('bindings.json'))
        if old['policies']!=names:raise ValueError('Saved recipe order differs')
        data=np.unpackbits(np.frombuffer(saved.read('bits.bin'),np.uint8).reshape(len(old['targets']),-1),axis=1,bitorder='little')[:,:len(names)]
        hit=np.array([r[1]=='2025' for r in old['targets']]);y=np.array([r[-1]=='YES' for r in old['targets']])
        older_correct=(data[hit]==y[hit,None]).sum(axis=0)
        expected={r[0]:(r,data[i]) for i,r in enumerate(old['targets']) if r[1]=='2026'}
    checks=0
    for c in cohorts['spread']:
        calls=[];direct=[]
        for r in c.rows:
            vals=margins.get(str(r['game_id']))
            valid=vals and vals[1:3]==[r['home'],r['away']] and stamp(vals[3])==stamp(r['cutoff_utc']) and stamp(vals[4])<=stamp(r['cutoff_utc'])
            v=np.array([vals[5].get(k,np.nan) for k in ('ridge2020_local160','trees2020_local160','ridge2016_local160')]) if valid else np.array([np.nan]*3)
            ctl=r['control_side']=='YES';home=r['yes_team']==r['home'];sign=1 if home else -1
            direct.append(np.isfinite(v).any())
            if direct[-1]:
                v=np.where(np.isfinite(v),v,np.nanmedian(v));strike=-float(Fraction(str(r['yes_handicap'])))*sign
                linear=(weights@v/4+bias+pull*(1 if ctl==home else -1)-strike)*sign>0
                votes=weights@((v-strike)*sign>0)
                side=np.where(methods=='sign',np.where(votes==2,linear,votes>2),np.where((methods=='disagree_gross')&(votes>0)&(votes<4),ctl,linear))
            else:side=np.full(len(names),ctl)
            ref=expected.get(str(r['game_id']))
            if ref and r['ticker']==ref[0][2] and r['control_side']==ref[0][4]:
                if not np.array_equal(side,ref[1]):raise ValueError('Historical spread policy replay changed on identical inputs')
                checks+=len(names)
            calls.append(side)
        if not calls:continue
        matrix=np.asarray(calls);dm=ints(direct)
        # Grid historically used the shorter-payout control on missing margin. Keep it on every such row.
        for i,name in enumerate(names):
            actual=ints(matrix[:,i]);c.add('1,485 repriced signed-margin policies',name,dm,actual,(-int(older_correct[i]),name),control_fallback=True)
    return checks

def transferred_decisions(cohorts,m,z):
    """Re-bind one registered option at a time. Bit 1 indicates native YES. Bit 2 indicates a direct historical call."""
    choices=defaultdict(dict)
    prior=defaultdict(lambda:[0,0,0])
    def remember(family,name,kind,proof,ref,side,active,season,result=None):
        if side not in ('YES','NO'):return
        ident=(family,name,kind,proof)
        if str(season)=='2025':
            if result in ('YES','NO'):
                v=prior[ident];v[0]+=side==result;v[1]+=1;v[2]+=active
            return
        if str(season)!='2026':return
        if active:
            bucket=choices[ident]
            if ref in bucket and bucket[ref]!=(side=='YES'):raise ValueError('Conflicting saved side on the same contract')
            bucket[ref]=side=='YES'
        else:choices[ident]
    for name,label in [('VALIDATION_PICKS.csv.gz','football feature and scoring policies'),('V160_VALIDATION_PICKS.csv.gz','team scoring and graph transfers')]:
        for r in csv_rows(m[name]):
            clock=r.get('input_available_utc')
            if clock and stamp(clock)>stamp(r['cutoff_utc']):continue
            remember(label,r['policy_id'],r['kind'],r['evidence_level'],r['target_sha256'],r['side'],r['method']=='direct',r['season'],r['result'])
    for r in csv_rows(m['V161_GATE_PRIVATE-DECISIONS.CSV.GZ']):
        if any(stamp(r[k])>stamp(r['cutoff_utc']) for k in ('forecast_input_utc','market_input_utc') if r.get(k)):continue
        remember('NFL and basketball disagreement gates','registered close-band switch',r['kind'],r['evidence_level'],r['target_sha256'],r['side'],'fallback' not in r['gate_method'],r['season'],r['result'])
    for filename,family in [('V161_NEIGHBOR_PRIVATE-DECISIONS.JSON.GZ','native-neighbor transfers'),('FBS_LOGIT_PANEL_R1_DECISIONS.json.gz','held-week calibrated models and feature removals')]:
        for r in json.loads(gzip.decompress(m[filename])):
            d=r.get('direct','fallback' not in str(r.get('mode','')).lower())
            remember(family,r['policy'],r['kind'],r.get('evidence_level',r.get('proof')),r['target_sha256'],r['side'],bool(d),r['season'],r['result'])
    with read_archive(m['V163_SCORE_TRANSPORT_DECISIONS.zip']) as a:
        for n in a.namelist():
            year,k,proof,name,_=n.split('/')
            for r in json.loads(gzip.decompress(a.read(n))):
                remember('registered score distribution transport',name,k,proof,r['target_sha256'],r['side'],'fallback' not in r['mode'],year,r['result'])
    with read_archive(m['FBS_V165_POSTSEASON_DECISIONS.zip']) as a:
        for n in a.namelist():
            k,proof,file=n.split('/')
            for r in csv_rows(a.read(n)):
                remember('postseason football transfers',file.removesuffix('.csv.gz'),k,proof,r['target_sha256'],r['side'],present(r['direct']),r['season'],r['result'])
    with read_archive(m['FBS_V164_ARCHIVE_POOL_DECISIONS.zip']) as a:
        for n in a.namelist():
            if not n.startswith('archive/'):continue
            with read_archive(a.read(n)) as inner:
                for r in json.loads(gzip.decompress(inner.read('decisions.json.gz'))):
                    remember('six archive ensembles',r['policy'],r['kind'],r['proof'],r['target_sha256'],r['side'],r['mode']!='fallback',r['season'],r['result'])
    reverse={}
    for k,cs in cohorts.items():
        for c in cs:
            for ref in c.bind:reverse[ref]=k
    with read_archive(m['V164_PORTFOLIO_CALLS.zip']) as a:
        for n in a.namelist():
            k,proof,rule,variant=n.split('/')
            for ref,side,direct in json.loads(gzip.decompress(a.read(n))):
                if ref in reverse:
                    remember('historical weekly forecast pools',rule+'/'+variant.removesuffix('.json.gz'),k,proof,ref,side,present(direct),2026)
    for (family,name,k,proof),calls in choices.items():
        earlier=prior.get((family,name,k,proof));prior_key=(-Fraction(earlier[0],earlier[1]),-earlier[2],name) if earlier and earlier[1] and earlier[2] else None
        for c in cohorts[k]:
            valid=predicted=0
            for ref,side in calls.items():
                b=c.bind.get(ref)
                if b is None:continue
                i,flip=b;bit=1<<i;valid|=bit
                if side^flip:predicted|=bit
            c.add(family+' / '+proof,name,valid,predicted,prior_key)
    # Limit peak memory when the owner runs this alongside other sports.
    del choices
    with read_archive(m['FBS_V166_FAMILY_ROUTING_DECISIONS.zip']) as a:
        for n in a.namelist():
            k,proof=n.removesuffix('.zip').split('/')
            with read_archive(a.read(n)) as b:
                order=json.loads(b.read('order.json'))
                for c in cohorts[k]:
                    mapped=c.align([r[0] for r in order]);year=np.array([int(r[2]) for r in order])
                    for name in b.namelist():
                        if not name.endswith('.u1') or name.endswith('ablation_masks.u1'):continue
                        values=np.frombuffer(b.read(name),np.uint8)
                        d,p=c.aligned_bits(mapped,(values>=2)&(year==2026),(values&1).astype(bool))
                        c.add('cross-sport family routing and removals / '+proof,name[:-3],d,p)
    with read_archive(m['V167_BOOK_CONFERENCE_DECISIONS.zip']) as a:
        order=json.loads(a.read('contracts.json'))
        for k,cs in cohorts.items():
            for proof in (('established',) if k=='winner' else ('certified','observed')):
                pos=[j for j,r in enumerate(order) if int(r['season'])==2026 and r['kind']==k and r['proof']==proof]
                refs=[order[i]['sha256'] for i in pos]
                for c in cs:
                    mapped=c.align(refs)
                    for n in a.namelist():
                        if not n.endswith('.u1'):continue
                        b=np.frombuffer(a.read(n),np.uint8)[pos]
                        d,p=c.aligned_bits(mapped,b>=2,(b&1).astype(bool))
                        c.add('bookmaker and conference features / '+proof,n[:-3],d,p)


def earlier_single_choice(cohorts,members,old):
    """Use the receiving NBA selection rule on an identical historical FBS denominator for every trial."""
    deadline=min(stamp(t['cutoff_utc']) for t,s,h in old if str(t['season'])=='2026')
    previous={t['target_sha256']:(t,s) for t,s,_ in old if str(t['season'])=='2025' and stamp(s['settlement_ts'])<deadline and
              t['evidence_level']==('established' if t['kind']=='winner' else 'observed')}
    anchors={};by_kind=defaultdict(dict);prior=defaultdict(dict);current=defaultdict(dict)
    for source,filename in [('football','VALIDATION_PICKS.csv.gz'),('team scoring','V160_VALIDATION_PICKS.csv.gz')]:
        for r in csv_rows(members[filename]):
            if r['evidence_level']!=('established' if r['kind']=='winner' else 'observed'):continue
            h=r['target_sha256'];candidate=(r['kind'],source+' / '+r['policy_id'])
            if r['season']=='2025' and h in previous:
                prior[candidate]
                if source=='football' and r['policy_id']=='ridge2020_local160' and r['side'] in ('YES','NO'):
                    anchors[h]=r['side'];by_kind[r['kind']][h]=previous[h][1]['result']
            if r['method']!='direct' or r['side'] not in ('YES','NO') or (r['input_available_utc'] and stamp(r['input_available_utc'])>stamp(r['cutoff_utc'])):continue
            if r['season']=='2025' and h in previous:prior[candidate][h]=r['side']
            if r['season']=='2026':current[candidate][h]=r['side']
    out=[]
    for k,cs in cohorts.items():
        population=by_kind[k]
        if set(population)!={h for h,(t,s) in previous.items() if t['kind']==k}:raise ValueError('Missing fixed historical side in full prior-season cohort')
        trials=[]
        for candidate,mapped in prior.items():
            if candidate[0]!=k or not mapped:continue
            direct=sum(ref in mapped for ref in population)
            correct=sum(mapped.get(ref,anchors[ref])==truth for ref,truth in population.items())
            trials.append((correct,direct,candidate[1]))
        if len(trials)<2:raise ValueError('Insufficient prior candidates')
        prior_correct,prior_direct,name=min(trials,key=lambda v:(-v[0],-v[1],v[2]))
        key=k,name
        for c in cs:
            direct=side=0
            for ref,value in current[key].items():
                binding=c.bind.get(ref)
                if binding is None:continue
                i,flip=binding;direct|=1<<i
                if (value=='YES')^flip:side|=1<<i
            c.add('NBA full earlier-season single choice',name,direct,side,(-prior_correct,-prior_direct,name))
            out.append(dict(population=c.label,kind=k,selection=name,prior_season=2025,eligible_2025=len(population),
                            correct_2025=prior_correct,direct_2025=prior_direct,candidates=len(trials),all_candidate_2025_grades=len(trials)*len(population),
                            prior_target_sha256=sha(encode(sorted(population))),prior_trials=[dict(policy=x[2],correct=x[0],direct=x[1],graded=len(population)) for x in sorted(trials,key=lambda v:(-v[0],-v[1],v[2]))],
                            held_2026=c.cards[-1]))
    return out


def evaluate(members,v167_zip,provider_targets,on_progress=None):
    """Inputs are V167-compatible private members and provider-selected graded 2026 rows in native YES orientation."""
    def tick(n,total,detail):
        if on_progress:on_progress(n,total,detail)
    required=('game_id','kind','home','away','ticker','cutoff_utc','quote_utc','result','fixed_side','control_side')
    provider={}
    for row in provider_targets:
        if row.get('result') not in ('YES','NO') or row.get('fixed_side') not in ('YES','NO') or row.get('control_side') not in ('YES','NO'):continue
        for key in required:
            if row.get(key) is None or row[key]=='':raise ValueError('Missing provider target field '+key)
        if stamp(row['quote_utc'])>stamp(row['cutoff_utc']):raise ValueError('Provider quote after registered cutoff')
        k=str(row['game_id']),row['kind']
        if k in provider:raise ValueError('Duplicate per-game provider target')
        provider[k]=dict(row,source='The Odds API Kalshi observed')
    old=list(settled_targets(members))
    fixed={r['target_sha256']:r['side'] for r in csv_rows(members['VALIDATION_PICKS.csv.gz']) if r['policy_id']=='ridge2020_local160'}
    expanded={r['game_id']:r for r in csv_rows(members['V166_WINNER_CONTROL_ROWS.csv.gz']) if r['season']=='2026'}
    native=clean_native(old,fixed,expanded)
    combined=dict(native)
    for k,r in provider.items():
        oldrow=native.get(k,{})
        if oldrow.get('control_side') not in ('YES','NO') or not oldrow.get('quote_utc') or stamp(oldrow['quote_utc'])<stamp(r['quote_utc']):
            combined[k]=r
    labels=('provider observed','latest available including cached native')
    cohorts={k:[Cohort(label,k,data.values(),old) for label,data in zip(labels,(provider,combined))] for k in ('winner','spread','total')}
    aliases=json.loads(gzip.decompress(v167_zip.read('contract-bindings.json.gz')))
    for cs in cohorts.values():
        for c in cs:
            for fingerprint,sources in aliases.items():
                if fingerprint in c.bind:
                    for h,_ in sources.values():c.bind[h]=c.bind[fingerprint]
            c.add('fixed football model','ridge2020_local160',c.mask,c.fixed)
            c.add('matched Kalshi','higher ask; NO on equal asks',c.paired,c.control)
    tick(1,4,'Freeze signed target and matched control for both observed populations')
    archived_panels(cohorts,members,v167_zip,lambda text:tick(1,4,text))
    tick(2,4,'Grade clock-qualified archived panels, distributions and winner campaigns')
    checks=spread_grid(cohorts,members,v167_zip)
    tick(3,4,'Reprice all registered V157 margin recipes')
    transferred_decisions(cohorts,members,v167_zip)
    prior_choice=earlier_single_choice(cohorts,members,old)
    tick(4,4,'Grade registered historical portfolios, calibrations, ablations and cross-sport gates')
    cards=[];leaders=[];decisions=[];summary=[];targets=[]
    for kind,cs in cohorts.items():
        for c in cs:
            for t in c.rows:
                targets.append({k:t.get(k,'') for k in ('game_id','home','away','kind','ticker','cutoff_utc','quote_utc','yes_team','yes_handicap','threshold','control_side','result','fixed_side','source')}|{'population':c.label})
            cards.extend(c.cards)
            runs=[('2026 selection-exposed family maximum',v) for v in c.leaders.values()]
            runs.extend(('chosen on 2025 registered source results',v) for v in c.prior_candidates.values())
            for track,(_,card,pred,active) in runs:
                entry=dict(card,track=track);leaders.append(entry)
                for i,t in enumerate(c.rows):
                    decisions.append((c.label,c.kind,track,card['family'],card['policy'],str(t['game_id']),t['ticker'],'YES' if (pred>>i)&1 else 'NO',int((active>>i)&1),t['result'],t['control_side']))
            real=[v[1] for key,v in c.leaders.items() if key!='matched Kalshi' and v[1]['direct']]
            best=max((r['correct'] for r in real),default=None)
            top=[r for r in real if r['correct']==best]
            summary.append(dict(population=c.label,market=kind,graded=len(c.rows),cards=len(c.cards),held_decisions=sum(r['graded'] for r in c.cards),
                                fixed=c.cards[0],best=top,prior_selected=[dict(v[1]) for v in c.prior_candidates.values()],target_ledger_sha256=c.target_digest))
    for r in cards+leaders:
        r.setdefault('registered_control_fallback',0)
    stream=io.StringIO(newline='');writer=csv.writer(stream,lineterminator='\n')
    writer.writerow('population market track family policy game_id ticker side direct result control_side'.split());writer.writerows(decisions)
    overview=dict(id='FBS_V168_ARCHIVE_KALSHI_SNAPSHOT_REPLAY_R1',verified_source_grid_decisions=checks,base_refits=0,cohorts=summary,total_scorecards=len(cards),total_held_decisions=sum(r['graded'] for r in cards),scope='Trials include reused decisions across policies and populations. 2026 leaders are retrospective. Prior choices use prior settled results on original native strikes, so their provider-cohort grades also test a change of source.')
    return {'archive-earlier-single-choice.json':encode(prior_choice),'archive-reprice-summary.json':encode(overview),'archive-reprice-cards.csv.gz':gzip.compress(csv_bytes(cards),mtime=0),
            'archive-reprice-family-leaders.csv.gz':gzip.compress(csv_bytes(leaders),mtime=0),
            'archive-reprice-leader-decisions.csv.gz':gzip.compress(stream.getvalue().encode(),mtime=0),
            'archive-reprice-targets.csv.gz':gzip.compress(csv_bytes(targets),mtime=0)}
