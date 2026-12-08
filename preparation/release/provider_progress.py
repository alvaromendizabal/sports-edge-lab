"""Report independently advancing league work, including idle and external service wait."""
import datetime as dt
import json
import os
import threading
import time
from pathlib import Path
from storage import save
from wait_metrics import values

class Progress:
    def __init__(self,path,league,capacity):
        self.path=Path(path);self.path.mkdir(parents=True,exist_ok=True)
        self.league=league;self.capacity=capacity;self.stats={};self.active=0;self.admitted=0;self.total=0
        self.num=0;self.sub=0;self.subtotal=1;self.done=0;self.reused=0;self.failed=0;self.description='initialization'
        self.last=0;self.started=time.monotonic();self.stage_started=self.started
        self.lock=threading.RLock();self.end=threading.Event()
        self.thread=threading.Thread(target=self.pulse,daemon=True);self.thread.start()
    def stage(self,n,s,title,total=0,subs=1):
        with self.lock:
            self.num=n;self.sub=s;self.description=title;self.total=total;self.subtotal=subs;self.done=self.reused=self.failed=self.active=0
            self.stage_started=time.monotonic();self.stats={};self.emit(True)
    def item(self,n,total=None,reused=0,failed=0,**kwargs):
        with self.lock:
            self.done=n;self.reused=reused;self.failed=failed
            if total is not None:self.total=total
            self.emit(n==self.total)
    def emit(self,force=False,*args,**kwargs):
        with self.lock:
            now=time.monotonic()
            if not force and now-self.last<4:return
            self.last=now
            try:waits=values()
            except Exception:waits={}
            r=dict(utc=dt.datetime.now(dt.timezone.utc).isoformat(),league=self.league,stage=self.num,stages=8,substage=self.sub,substages=self.subtotal,
                activity=self.description,completed=self.done,total=self.total,reused=self.reused,failed=self.failed,workers=self.active,worker_limit=self.capacity,
                stage_seconds=round(now-self.stage_started,1),elapsed_seconds=round(now-self.started,1),wait_seconds=waits,work=dict(self.stats))
            save(self.path/'progress.json',r)
            print('NCAA_PROGRESS '+json.dumps(r,sort_keys=True,default=str),flush=True)
    def pulse(self):
        while not self.end.wait(12):self.emit(True)
    def close(self):
        self.end.set();self.thread.join(timeout=1);self.emit(True)
