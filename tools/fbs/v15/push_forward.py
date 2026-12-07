"""Publish a verified forward snapshot on the current main branch with a fast-forward push."""
import json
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

def publish(message):
    entries=git('diff','--cached','--name-only','-z').stdout.split(b'\0')
    changes={}
    for e in entries:
        if not e:continue
        name=Path(e.decode())
        if name.parts[:3] not in [('docs','fbs','v14'),('docs','fbs','v15')] or name.parts[3]!='forward' or '..' in name.parts:raise ValueError('Unexpected publication path')
        changes[name]=name.read_bytes()
    if not changes:return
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
        if not git('diff','--cached','--name-only').stdout.strip():return
        git('commit','-m',message)
        if git('push','origin','HEAD:main',check=False).returncode==0:return
        time.sleep(1+attempt)
    raise RuntimeError('Repeated concurrent changes to the publication branch')

if __name__=='__main__':
    publish(sys.argv[1])
