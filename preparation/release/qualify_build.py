"""Build, run qualification only, and commit a verified immutable executable and receipts."""
import argparse
import ast
import concurrent.futures
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

def digest(raw):return hashlib.sha256(raw).hexdigest()
def run(cmd,log):
    with log.open('w') as stream:
        child=subprocess.Popen(cmd,stdout=stream,stderr=subprocess.STDOUT)
        while child.poll() is None:time.sleep(1)
    if child.returncode:raise RuntimeError(f'qualification failed {log} code {child.returncode}: '+log.read_text()[-2800:])
    lines=[line for line in log.read_text().splitlines() if line.startswith('OWNER_RESULT')]
    if len(lines)!=1:raise ValueError('missing final durable owner result: '+str(log))
    return json.loads(lines[0].split(' ',1)[1])
def imm(client,bucket,key,b,ctype):
    from botocore.exceptions import ClientError
    try:client.put_object(Bucket=bucket,Key=key,Body=b,ContentType=ctype,IfNoneMatch='*')
    except ClientError as e:
        if e.response['ResponseMetadata']['HTTPStatusCode']!=412:raise
    if digest(client.get_object(Bucket=bucket,Key=key)['Body'].read())!=digest(b):raise RuntimeError('readback verification failed for '+key)
def source(config,name,remote,dest):
    task=config['preparation'];local=Path(task.get('local_checkout','/nonexistent'))/remote
    if local.is_file():b=local.read_bytes()
    else:
        url='https://raw.githubusercontent.com/'+task['repository']+'/'+task['ref']+'/'+remote
        with urllib.request.urlopen(url,timeout=20) as r:b=r.read()
    dest.write_bytes(b)
def inspect(base):
    with zipfile.ZipFile(base) as z:
        print('PACKAGE manifest',str(json.loads(z.read('RELEASE.json')))[:700])
        for k in ['__main__.py','owner_run.py','cache_store.py','runtime.py','wait_metrics.py','validation.py','qualification.py','storage.py','ncaa_pregame.py','delivery.py']:
            s=z.read(k).decode();print(k)
            if k in ('__main__.py','wait_metrics.py'):print(s[:14500] if k=='__main__.py' else s);continue
            for line in s.splitlines():
                if any(t in line for t in ['def pool','def data','def values','statefiles','science=','public_science','self.z=','self.lookup_count','FOLDERS','def verify_grading','def forecast_side','def clocked_issues','def statistics','def score_history','def probability','class Cloud','def current_targets','self.targets','def publish','cache_store.backup','pregame_snapshots','official_score_clocks','transfer_validation.csv','def item(','self.stats','def check','def actual','def attach_week','def render','def grade','def verify','def latest','def restore','def snapshot']):print(line[:550])
def main():
    p=argparse.ArgumentParser();p.add_argument('config');p.add_argument('--inspect',action='store_true');p.add_argument('--build-only',action='store_true');args=p.parse_args()
    conf=json.loads(Path(args.config).expanduser().read_bytes());base=Path(conf['base']).expanduser()
    if digest(base.read_bytes())!=conf['base_sha256']:raise ValueError('base digest mismatch')
    if args.inspect:inspect(base);return
    root=Path(conf['work']).expanduser();root.mkdir(exist_ok=True,parents=True);sources=root/'src';sources.mkdir(exist_ok=True)
    task=conf['preparation'];files={name:'preparation/release/'+name for name in ['build.py','provider_runner.py','provider_pipeline.py','provider_transport.py','provider_science.py','provider_progress.py']}
    files.update({'shared_provider.py':'preparation/women/shared_provider.py','model_history.py':task.get('model_history','preparation/research/model_history.py'),'archive_panel.py':task.get('archive_panel','preparation/research/archive_panel.py')})
    for name,remote in files.items():source(conf,name,remote,sources/name)
    for lg,path in conf['aliases'].items():shutil.copyfile(Path(path).expanduser(),sources/(lg+'_team_aliases.json'))
    (root/'runtime.json').write_text(json.dumps(conf['runtime']))
    candidate=root/'ncaa_v15_owner.pyz'
    subprocess.run([sys.executable,str(sources/'build.py'),'--base',str(base),'--base-sha',conf['base_sha256'],'--sources',str(sources),'--config',str(root/'runtime.json'),'--output',str(candidate)],check=True)
    if args.build_only:return
    import boto3
    s3=boto3.client('s3',region_name=conf.get('region','us-west-2'))
    sig=digest(candidate.read_bytes());logs=root/sig;logs.mkdir(exist_ok=True);meta={}
    for tag in ('interrupted','resumed','warm'):
        f=logs/(tag+'.log')
        cmd=[sys.executable,'-u',str(candidate),'--qualify','--owner','both','--follow-cutoffs','--cores','4','--max-workers','4','--max-hours','.5','--max-compute-cost-usd','2','--provider-credit-limit',str(conf.get('qualification_credit_limit',250))]
        if tag=='interrupted':cmd+=['--probe-interrupt']
        print('QUALIFICATION',tag,f,flush=True)
        meta[tag]=run(cmd,f)
        if meta[tag].get('main_launched') or len(meta[tag].get('owners',[]))!=2:raise ValueError('isolated independent owner check failed')
    seen={}
    for tag,res in meta.items():
        rows={r['league']:r for r in res['owners']};seen[tag]={}
        for lg,r in rows.items():
            if r['release']!=sig or r.get('native_queries')!=0:raise RuntimeError('owner lineage or quote acquisition failure '+tag+':'+lg)
            if tag=='interrupted':
                if 'INTERRUPT' not in r['status']:raise RuntimeError('interruption missing')
            elif not r['checks'].get('native_cache_grade') or 'verified_source_restore_count' not in r['checks']:raise RuntimeError('native or source restore qualification failed')
            seen[tag][lg]={k:r[k] for k in ('league','status','archive_sha256','provider_requests','scorecard_sha256','weekly_sha256')}
            if tag=='warm' and r['provider_requests']>0:raise RuntimeError('warm cache unexpectedly fetched new quotes '+lg)
    parent=Path(conf['release_dir']).expanduser();pub=parent/sig;pub.mkdir(parents=True,exist_ok=True)
    dest=pub/candidate.name
    if dest.exists() and digest(dest.read_bytes())!=sig:raise ValueError('Space immutable release collision')
    if not dest.exists():shutil.copyfile(candidate,dest)
    if digest(dest.read_bytes())!=sig:raise ValueError('Space release readback mismatch')
    prefix=conf['release_prefix'].rstrip('/')+'/'+sig;bucket=conf['bucket']
    imm(s3,bucket,prefix+'/'+dest.name,dest.read_bytes(),'application/octet-stream')
    report=dict(sha256=sig,bytes=dest.stat().st_size,scope='isolated shared executable qualification',stages=seen,utc=dt.datetime.now(dt.timezone.utc).isoformat(),source_parent_sha256=conf['base_sha256'],source_code_sha256={k:digest((sources/k).read_bytes()) for k in files},main_launched=False,source='The Odds API quoted Kalshi only, with prior native source cache replay')
    receipt=(json.dumps(report,sort_keys=True,indent=2)+'\n').encode();sha=digest(receipt);(pub/('QUALIFIED-'+sha+'.json')).write_bytes(receipt)
    if digest((pub/('QUALIFIED-'+sha+'.json')).read_bytes())!=sha:raise ValueError('Space receipt readback mismatch')
    imm(s3,bucket,prefix+'/QUALIFIED-'+sha+'.json',receipt,'application/json')
    print('QUALIFIED',json.dumps(dict(executable=str(dest),sha256=sig,receipt_sha256=sha,s3='s3://'+bucket+'/'+prefix,checks=seen)),flush=True)
if __name__=='__main__':main()
