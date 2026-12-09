"""Exercise all three scientific receipts against actual forecast tables and a simulated repeat issue."""
import csv,gzip,hashlib,io,json,sys,tempfile
from datetime import datetime,timezone,timedelta
from pathlib import Path
from zipfile import ZipFile
owner=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(owner/'src'),str(owner.parent/'base/owner')]
from cutoff_issue_history import keep_served_issue_clocks
import os
ref=Path(os.environ.get('NFL_ISSUE_TEST_REFERENCE',owner/'reference'));proof=owner/'checks/forecast-issue-custody-test.json'
inputs=['cutoffs-future.csv','team-yes-future.csv','frontier-future.csv','frontier-team-yes-future.csv','error-future.csv','sports-all-games.csv','frontier-live-inference.csv.gz']
receipts=['cutoffs-verification.json','frontier-verification.json','error-verification.json']
sha=lambda raw:hashlib.sha256(raw).hexdigest()
def rawcsv(rs):
    buf=io.StringIO(newline='');w=csv.DictWriter(buf,list(rs[0]),lineterminator='\n');w.writeheader();w.writerows(rs);return buf.getvalue().encode()
def read(data):return list(csv.DictReader(io.StringIO(data.decode())))
class Bundle:
    def __init__(self,raw):self.raw=raw
    def read(self,_):return self.raw
with tempfile.TemporaryDirectory() as tmp:
    d=Path(tmp);reports={name:json.loads((ref/name).read_bytes()) for name in receipts}
    archive=io.BytesIO();controls={};changed_games={};pre={}
    with ZipFile(archive,'w') as z:
        for n in inputs:
            raw=(ref/n).read_bytes();rs=read(gzip.decompress(raw) if n.endswith(".gz") else raw);z.writestr(n,raw)
            controls[n]=[(r['game_id'],r['issue_utc']) for r in rs]
            for r in rs:
                if not r['issue_utc']:continue
                r['issue_utc']=(datetime.fromisoformat(r['issue_utc'].replace('Z','+00:00'))+timedelta(minutes=1)).isoformat()
            if n=='error-future.csv':
                rs[0]['source_sha256']='b'*64;changed_games[n]=rs[0]['issue_utc']
            new=rawcsv(rs);new=gzip.compress(new,mtime=0) if n.endswith('.gz') else new;(d/n).write_bytes(new);pre[n]=sha(new)
            for report in reports.values():
                if n in report['outputs']:report['outputs'][n]=sha(new)
    for n,v in reports.items():(d/n).write_text(json.dumps(v))
    bundle=Bundle(archive.getvalue());keep_served_issue_clocks(d,bundle,d/'cache')
    checks={}
    for n in inputs:
        raw=(d/n).read_bytes();rows=read(gzip.decompress(raw) if n.endswith('.gz') else raw);issued=sum(bool(o[1]) for o in controls[n]);match=sum(bool(o[1]) and r['issue_utc']==o[1] for r,o in zip(rows,controls[n]))
        assert match==issued-(n=='error-future.csv'),(n,match,len(rows))
        if n in changed_games:assert rows[0]['issue_utc']==changed_games[n]
        r=next(json.loads((d/f).read_bytes()) for f in receipts if n in reports[f]['outputs']);c=r['served_issue_custody'][n]
        assert r['outputs'][n]==sha((d/n).read_bytes())==c['served_sha256']
        assert c['original_computed_sha256']==pre[n] and c['restored_original_issue_rows']==match
        checks[n]=dict(rows=len(rows),originally_issued=issued,earlier_issue_restored=match,served_hash_verified=True)
    first={n:sha((d/n).read_bytes()) for n in inputs+receipts}
    keep_served_issue_clocks(d,bundle,d/'cache')
    assert first=={n:sha((d/n).read_bytes()) for n in inputs+receipts}
    # Modifying a computed forecast without updating its calculation receipt must be caught.
    (d/inputs[0]).write_bytes((d/inputs[0]).read_bytes()+b'\n')
    try:keep_served_issue_clocks(d,bundle,d/'cache')
    except ValueError as err:assert 'differs from scientific receipt' in str(err)
    else:raise AssertionError('Unauthenticated forecast accepted')
    proof.write_text(json.dumps(dict(result='PASS',table_checks=checks,changed_input_kept_new_issue=True,all_receipts_idempotent=True,altered_unverified_file_rejected=True),indent=2)+'\n')
print(proof.read_text())
