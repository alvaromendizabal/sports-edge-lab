"""Build a deterministic shared owner zip from a SHA-verified private parent release and audited source modules."""
import argparse
import ast
import hashlib
import json
import os
import re
import zipfile
from pathlib import Path

def digest(data):return hashlib.sha256(data).hexdigest()
def encoded(value):return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def replace(s,old,new,required=True):
    if required and old not in s:raise ValueError('Expected source anchor missing: '+old[:100])
    return s.replace(old,new)
def build(args):
    base=Path(args.base);src=Path(args.sources);out=Path(args.output)
    if digest(base.read_bytes())!=args.base_sha:raise ValueError('parent release digest mismatch')
    with zipfile.ZipFile(base) as z:files={k:z.read(k) for k in z.namelist()}
    def get(k):return files[k].decode()
    def assign(k,v):files[k]=v.encode()
    for k in ('provider_runner','provider_transport','provider_science','provider_pipeline','provider_progress','shared_provider','model_history','archive_panel'):
        if not (src/(k+'.py')).exists():raise FileNotFoundError('required integration module '+k)
        files[k+'.py']=(src/(k+'.py')).read_bytes()
    conf=json.loads(Path(args.config).read_bytes());files['provider/settings.json']=encoded(conf)
    for lg in ('ncaam','ncaaw'):
        data=json.loads((src/(lg+'_team_aliases.json')).read_bytes())
        if isinstance(data,list) or not ('by_native_team' in data or 'teams' in data):
            rows=data if isinstance(data,list) else list(data.values())
            teams={}
            for f in rows:
                for side in ('home','away'):
                    ident=f.get(side+'_native_id');labels=f.get(side+'_aliases',[])
                    if ident and labels:teams.setdefault(ident,set()).update(labels)
            data=dict(teams={t:{'aliases':sorted(v)} for t,v in teams.items()})
        if len(data.get('teams',data.get('by_native_team',{})))<100:raise ValueError('incomplete team crosswalk '+lg)
        files['provider/'+lg+'_team_aliases.json']=encoded(data)
    m=get('__main__.py')
    m=replace(m,'args=ap.parse_args()',"ap.add_argument('--provider-credit-limit',type=int,default=None);args=ap.parse_args()\n    if args.provider_credit_limit is not None and args.provider_credit_limit<0:ap.error('negative provider budget')")
    start=m.index("            progress.stage(2,1,'recover scoped")
    end=m.index("            print('OWNER_RESULT'",start)
    m=m[:start]+"            from provider_runner import execute\n            results=execute(leagues,cap,archive,code,args,client,guard,progress,pool)\n"+m[end:]
    assign('__main__.py',m)
    own=get('owner_run.py')
    own=replace(own,'def publish(self,force=False):\n        with self.mutex:self.grade()', 'def publish(self,force=False,pregraded=False):\n        if not pregraded:\n            with self.mutex:self.grade()')
    own=replace(own,'from delivery import public_science',"from provider_science import historical\n        from model_history import evaluate as compare_models\n        from archive_panel import evaluate as compare_archives\n        self.provider_history=getattr(self,'provider_history',data(self.state/'provider_history.json',{}))\n        historical(self);compare_models(self);compare_archives(self)\n        from delivery import public_science")
    own=replace(own,"list((self.state/'pregame_snapshots').glob('*.json'))","list((self.state/'pregame_snapshots').glob('*.json'))+list((self.state/'provider_issues').glob('*.json'))")
    own=replace(own,"'official_score_clocks.json','asset_updates.json'","'official_score_clocks.json','asset_updates.json','provider_history.json','provider_acquisition.json'")
    own=replace(own,"'transfer_validation.csv')","'transfer_validation.csv','provider_validation.json','provider_validation_rows.csv','model_history.json','model_history_rows.csv.gz','archive_panel.json','archive_panel_rows.csv.gz')",False)
    assign('owner_run.py',own)
    s=get('source_admission.py');tree=ast.parse(s);f=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='fetch')
    lines=s.splitlines(keepends=True);lines[f.body[0].lineno-1:f.end_lineno]=["    raise RuntimeError('Use The Odds API with the Kalshi bookmaker for new quotes')\n"];assign('source_admission.py',''.join(lines))
    s=get('odds_provider.py')
    if 'bookmakers' in s or 'api.the-odds-api.com' in s:
        tree=ast.parse(s)
        # This legacy module is outside the live owner stage graph. Disable its independent transport.
        lines=s.splitlines(keepends=True)
        for f in reversed([n for n in tree.body if isinstance(n,ast.FunctionDef) and ('urlopen' in ast.unparse(n) or 'requests.get' in ast.unparse(n))]):
            lines[f.body[0].lineno-1:f.end_lineno]=["    raise RuntimeError('Use provider_transport.Provider for new market observations')\n"]
        assign('odds_provider.py',''.join(lines))
    s=get('cache_store.py')
    s=re.sub(r'(?m)^(FOLDERS\s*=\s*)\(',r"\g<1>('provider_quotes/objects','provider_quotes/index','provider_quotes/receipts',",s)
    if "'provider_quotes/objects'" not in s:raise ValueError('source cache folder schema missing')
    assign('cache_store.py',s)
    s=get('wait_metrics.py')
    if "'provider_quotes'" not in s:s=s.replace("'native_candles':0.","'provider_quotes':0.,'native_candles':0.")
    assign('wait_metrics.py',s)
    if 'ncaa_pregame.py' in files:
        s=get('ncaa_pregame.py')
        s=s.replace('"seconds_to_earliest_start","last_known"','"seconds_to_earliest_start","last_known","provider_gross","source_kind"')
        s=s.replace('"winner_quote_scope"):','"winner_quote_scope","yes_gross","no_gross","provider_contract_id"):')
        assign('ncaa_pregame.py',s)
    s=get('provider_runner.py').replace('from runtime import Progress','from provider_progress import Progress')
    s=s.replace('parent.path,parent.rate,price_pool', "run_dir,parent.rate,price_pool")
    s=s.replace('    parallel=min(cap,len(leagues))',"    run_dir=Path.home()/'ncaa_v15_progress'/digest/dt.datetime.now(UTC).strftime('%Y%m%dT%H%M%S%fZ')\n    parallel=min(cap,len(leagues))")
    s=s.replace("o=Owner(z,lg,digest,args,client);","o=Owner(z,lg,digest,args,client);o.z=z;")
    assign('provider_runner.py',s)
    s=get('provider_science.py').replace("forecast_side(m,p['home_margin'],p['predicted_total'],f,c)","forecast_side(m,p['home_margin'],p['predicted_total'],f,dict(c,threshold=float(Fraction(c['threshold']))) if c and m!='winner' else c)")
    assign('provider_science.py',s)
    for name,v in files.items():
        if name.endswith('.py'):compile(v,name,'exec')
    manifest=json.loads(files['RELEASE.json'])
    manifest['files']={k:digest(v) for k,v in sorted(files.items()) if k!='RELEASE.json'}
    manifest['source_parent_sha256']=args.base_sha
    manifest['fresh_quote_provider']='The Odds API for Kalshi only'
    files['RELEASE.json']=encoded(manifest)
    out.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for k,v in sorted(files.items()):
            i=zipfile.ZipInfo(k,(2020,1,1,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED;i.external_attr=0o644<<16;z.writestr(i,v)
    print('BUILT',digest(out.read_bytes()),out,flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('base','base-sha','sources','config','output'):p.add_argument('--'+k,required=True)
    build(p.parse_args())
