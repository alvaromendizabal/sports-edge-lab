"""Publish a verified forward snapshot on the current main branch with a fast-forward push."""
import gzip
import hashlib
import io
import json
import re
from urllib.parse import urlsplit
from datetime import datetime,timezone
from pathlib import Path
import subprocess
import sys
import time

def git(*args,check=True):
    return subprocess.run(['git',*args],check=check,stdout=subprocess.PIPE)
def stamp(s):
    return datetime.fromisoformat(s.replace('Z','+00:00')).astimezone(timezone.utc)
def clock(d):
    for field in ('assessed_utc','issued_utc','published_utc','observed_utc'):
        if d.get(field):return stamp(d[field])
    raise ValueError('Unrecognized status clock')

def source_receipts(value):
    if isinstance(value,list):
        for entry in value:yield from source_receipts(entry)
    elif isinstance(value,dict):
        if all(k in value for k in ('url','sha256','bytes','observed_utc')):
            yield value
        else:
            for entry in value.values():yield from source_receipts(entry)


def public_raw(changes):
    # The project ignores raw directories. Admit only locally collected, named
    # public responses actually referenced by the staged fixture evidence.
    files={}
    for name,body in changes.items():
        if name.suffix!='.json' or len(name.parts)<7 or not name.parts[4].isdigit() or name.parts[5] not in ('preview','capture','settlement'):continue
        root=Path(*name.parts[:6])/'raw'
        for ref in source_receipts(json.loads(body)):
            u=urlsplit(ref['url']);h=ref['sha256'];n=ref['bytes']
            if u.scheme!='https' or u.netloc not in ('api.elections.kalshi.com','site.api.espn.com') or not re.fullmatch('[0-9a-f]{64}',h) or type(n)!=int or not 0<n<=16<<20:continue
            p=root/(h+'.json.gz')
            if p in files or not p.exists():continue
            if p.is_symlink():raise ValueError('Unexpected public raw symlink')
            blob=p.read_bytes()
            with gzip.GzipFile(fileobj=io.BytesIO(blob)) as stream:raw=stream.read(n+1)
            if len(raw)!=n or hashlib.sha256(raw).hexdigest()!=h:raise ValueError('Corrupt public source receipt '+h)
            files[p]=blob
    return files


def publish(message):
    entries=git('diff','--cached','--name-only','-z').stdout.split(b'\0')
    changes={}
    for e in entries:
        if not e:continue
        name=Path(e.decode())
        if name.parts[:3] not in [('docs','fbs','v14'),('docs','fbs','v15')] or name.parts[3]!='forward' or '..' in name.parts:raise ValueError('Unexpected publication path')
        changes[name]=name.read_bytes()
    if not changes:return
    extra=public_raw(changes);changes.update(extra)
    # The generated data is retained in memory for retries. Only the transient Actions checkout is reset.
    git('reset','--hard','HEAD')
    for attempt in range(5):
        git('fetch','origin','main');git('checkout','--detach','--force','origin/main')
        skip=set()
        for name,b in changes.items():
            if name.name=='latest.json' and name.is_file():
                desired=json.loads(b);existing=json.loads(name.read_bytes());a,c=clock(desired),clock(existing)
                if c>a:skip.add(name.parent)
                if c==a and desired!=existing:raise ValueError('Two records claim the same publication clock')
        for name,b in changes.items():
            if name.name in ('week.csv','week.md'):continue
            if name.name in ('latest.json','README.md') and name.parent in skip:continue
            if name.is_file() and name.read_bytes()!=b:
                if name.parent.name in ('raw','records','issues'):raise ValueError('Immutable receipt changed')
                if name.parent.name=='repairs':
                    old=json.loads(name.read_bytes());new=json.loads(b)
                    if old['scope']!=new['scope']:raise ValueError('Repair scope mismatch')
                    for k,v in old['entries'].items():
                        if k not in new['entries'] or stamp(v['attempt_utc'])>stamp(new['entries'][k]['attempt_utc']):new['entries'][k]=v
                    b=json.dumps(new,sort_keys=True,separators=(',',':')).encode()
            name.parent.mkdir(parents=True,exist_ok=True);name.write_bytes(b)
        subprocess.run([sys.executable,'tools/fbs/v15/weekly_board.py'],check=True)
        git('add','--','docs/fbs/v14/forward','docs/fbs/v15/forward')
        if extra:git('add','-f','--',*(str(name) for name in extra))
        if not git('diff','--cached','--name-only').stdout.strip():return
        git('commit','-m',message)
        if git('push','origin','HEAD:main',check=False).returncode==0:return
        time.sleep(1+attempt)
    raise RuntimeError('Repeated concurrent changes to the publication branch')

if __name__=='__main__':
    publish(sys.argv[1])
