"""Freeze the signed validation tickets, archived predictions and score history."""
import argparse,csv,gzip,hashlib,json
from pathlib import Path
def read(p):
    with (gzip.open(p,'rt',newline='') if p.suffix=='.gz' else p.open(newline='')) as f:return list(csv.DictReader(f))
def write(p,data):
    p.write_bytes(gzip.compress((json.dumps(data,separators=(',',':'),sort_keys=True)+'\n').encode(),mtime=0))
def prepare(work,out):
    return prepare_inputs(work/'science/delivery/current',work/'science/delivery/current-results',work/'site/.sites-checkout/dist/upcoming-game-cards',out)
def prepare_inputs(hist,prior,p,out):
    hist,prior,p,out=map(Path,(hist,prior,p,out))
    paths=[hist/'historical-scores.json',hist/'matched-contracts.json',prior/'combined-leader-picks.csv',prior/'practical-held-leader-picks.csv.gz',p/'winner-ticket-coverage.csv',p/'ontime-first-coverage.csv',p/'nearest-coverage.csv']
    scores=json.loads(paths[0].read_text());strict=json.loads(paths[1].read_text())
    previous={(r['deadline'],r['market'],r['game_id']):r for r in read(paths[2])}
    practical={(r['selection'],r['deadline'],r['market'],r['game_id']):r for r in read(paths[3])}
    priced=[];anchors={}
    def terms(r):
        return {a:r[a] for a in ('game_id','market','away','home','ticker','yes_label','no_label','yes_gross','no_gross','quote_utc')}
    def anchor(r):
        k=(r['game_id'],r['market'],r['ticker'],r['quote_utc'])
        item=dict(**terms(r),source_sha256=r.get('source_sha256') or r['quote_source_sha256'])
        assert len(item['source_sha256'])==64
        value=anchors.setdefault(k,item)
        assert all(value[f]==item[f] for f in ('ticker','yes_label','no_label','yes_gross','no_gross')),k
    for r in strict:
        old=previous[r['deadline'],r['market'],r['game_id']]
        assert old['ticker']==r['ticker'] and old['quote_source_sha256']==r['quote_source_sha256']
        priced.append(dict(**r,prior_side=old['side'],prior_policy=old['policy'],population='strict'))
    winner=read(paths[4])
    for k,selection in enumerate(('ontime-first','nearest')):
        native=[r for r in read(paths[5+k]) if r['market']!='winner']
        for r in native+[r for r in winner if r['rule']==selection]:
            if not (r['ticker'] and r['quote_utc'] and r['yes_gross'] and r['no_gross']):continue
            anchor(r)
            if r['status']!='Graded':continue
            old=practical[selection,r['horizon'],r['market'],r['game_id']]
            assert old['ticker']==r['ticker'] and old['source_sha256']==r['source_sha256']
            priced.append(dict(**terms(r),week=r['week'],official_kickoff_utc=r['kickoff_utc'],target_utc=r['target_utc'],quote_source_sha256=r['source_sha256'],control_side=r['control_side'],settled_native_side=r['settled_native_side'],settlement_utc=r['settlement_utc'],settlement_sha256=r['settlement_sha256'],prior_side=old['model_side'],prior_policy=old['candidate'],population=selection,deadline=r['horizon']))
    for r in winner:
        if r['rule']=='strict' and r['ticker'] and r['quote_utc'] and r['yes_gross'] and r['no_gross']:anchor(r)
    for r in strict:anchor(r)
    out.mkdir(parents=True,exist_ok=True)
    write(out/'historical-scores.json.gz',scores);write(out/'signed-study.json.gz',dict(rows=priced,anchors=list(anchors.values())))
    info={x.parent.name+'/'+x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in paths}
    (out/'input-sources.json').write_text(json.dumps(info,sort_keys=True,indent=2)+'\n')
    return len(priced),len(anchors),len(scores)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--work',type=Path,required=True);a.add_argument('--out',type=Path,required=True);v=a.parse_args();print(prepare(v.work,v.out))
