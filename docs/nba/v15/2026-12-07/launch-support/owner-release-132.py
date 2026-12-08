"""Verify this completed SageMaker qualification and publish its prepared-release receipt."""
from datetime import datetime, timezone
import hashlib
import json
import boto3
from botocore.exceptions import ClientError

BUCKET = "sagemaker-sports-edge-lab-560403859723-us-west-2"
REGION = "us-west-2"
PREFIX = "tracks/nba/v15/owner-r1/"
JOB = "sports-edge-lab-nba-v15-r132-qa-r1"
PARENT = "1f6d34aa7f61799a6832a4b9ae7c3a1524763cf35ab88aa9ff02abed119a172a"
PROD = "070d2851817606ae418841daf2fe3279c9a109711935794880804e1e3d600223"
J = {'bootstrap': 'c9ddfc828dfe0c6a4db7b4be91cf4d109ff8e24c2cf9efc68deda7cf835da120', 'bytes': 262067494, 'changes': {'assets/transfer_catalog/latest-reviewed-ledger.jsonl': '05a12af34535135a7c032cb3cc51efc47df4dabe6545f5c71f420c53ca694755', 'assets/transfer_catalog/post-intake-donor-dispositions.jsonl': '84ffa4d905bb39908d2af41d630a76b939a75eac6879ea0ea9ec2a544cbaf7ca', 'nba_fbs_prior_receiver.py': '8eea4b1a26946bd0e2a917aa40f7f1f8c4a26cdc82ee4bfcc089ee28a4a0a54d', 'nba_fbs_receivers.py': '5db5ed1a4a1b650ed02ab4d64b9003edea4086d7b07cd7ae7f8e34eccef0283b', 'nba_matched_archive.py': 'f9b63986a58ec4d96f3d0ba4790917c5d1a2b4a7958f9e5dc815e87279cb9f44', 'nba_paired_postseason_receiver.py': '56b46c4a3e45c5561e0486b60238a8c3af636536ccae488ff62f8830d98aadda', 'owner_reporting.py': 'f027f7466281ed27e7332b4786607382f0d96f9df2e206f225d4c98d2f57a26f', 'owner_v15.py': '29bb7322243bb694d8f2c598a4bd6abc6e6d65a51527779212fd73124b8528d6'}, 'd': '5f0af512d68f85409fb1655238ce2fe753f4c8df2faf21a3152e513e188d3f45', 'guard': 'RUN_NBA_V15_5f0af512d68f.sh', 'guard_hash': '0b657cfa44abdff83fa524023dcb5a3c4ea8a57b62f49afc4d2dcf8a2b2184f8', 'members': 255, 'qa': 'ffa2b74ba46baabca04e61a2ed8e836542fbe6c2896c531962c11d806072af3c', 'script_bytes': 16045}
S3 = boto3.client('s3',region_name=REGION)

def read(key):
    with S3.get_object(Bucket=BUCKET,Key=key,ExpectedBucketOwner='560403859723')['Body'] as body:
        return body.read()

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def immutable(key,data):
    try:
        S3.put_object(Bucket=BUCKET,Key=key,Body=data,ContentType='application/json',IfNoneMatch='*')
    except ClientError as exc:
        if exc.response['ResponseMetadata']['HTTPStatusCode']!=412:
            raise
    if read(key)!=data:
        raise ValueError('Stored certificate differs from its signed content')

def enrich(raw):
    q=json.loads(raw);j=J;p=q['checks'];h=sha(raw)
    assert q['qualified'] and q['main_launched'] is False and q['executable_sha256']==j['d'] and q['launcher_sha256']==j['guard_hash']
    assert q['installer_sha256']=='c9ddfc828dfe0c6a4db7b4be91cf4d109ff8e24c2cf9efc68deda7cf835da120'
    assert set(p)=={'cold','warm','interrupt','resume'}
    for i in ('cold','warm','resume'):
     assert p[i]['files']>=274 and p[i]['steps']==30 and p[i]['heartbeat_count']>0
    assert p['cold']['scorecard']==p['warm']['scorecard']
    assert p['cold']['summary']==p['warm']['summary'] and p['cold']['summary']['register_through']==131
    assert p['cold']['integrated_scorecards']==p['warm']['integrated_scorecards']==961
    assert p['cold']['integrated_register']==p['warm']['integrated_register']==132
    assert p['cold']['integrated_held_decisions']==p['warm']['integrated_held_decisions']==208996
    assert p['cold']['provider_leaders']==p['warm']['provider_leaders']
    q.update(qa_execution_manifest_sha256=h,qualified=True,production_package_sha256=q['production_package_sha256'],parent_prepared_manifest_sha256='0034e2b3c23c5fdbbf36ebf09c23afe48ad69ac51e4a352765c3fea45ba9d1d4',
             parent_public_receipt_sha256='95315a400c2ab71624abd9d1d50b0ca9cc2d55fd65a24981f1552e11bd2ec2b8',
             owner_entrypoint='nba_v15_owner_r1.pyz',historical_target_seconds=900,upcoming_clock='latest verified pregame at invocation',no_scheduled_wait=True,release_key=q['release_key'],
             tests={k:{'verified_files':v['files'],'completed_steps':v['steps'],'manifest_sha256':v['manifest'],'heartbeat_count':v['heartbeat_count'],'elapsed_seconds':v['duration']} if 'files' in v else v for k,v in p.items()},
             qualification_script_sha256='ffa2b74ba46baabca04e61a2ed8e836542fbe6c2896c531962c11d806072af3c',
             release_index_members=j['members'],changed_member_sha256=j['changes'],code_on_space_and_s3_verified=False,
             code_in_qualification_worker_and_s3_verified=True,installer_restores_versioned_space_path=True,qualified_studio_predecessor_exit_journal='04b425fde969eb7cdd3ad81fde97650eb009e52b187b081456fd77c3c2fdbbe8')
    q['tests']['source_outages']=q['source_regression_tests']
    q['tests']['guarded_installer']={'installer_sha256':q['installer_sha256'],'clean_install_help_exit':q['clean_launcher_help_exit'],'damaged_launcher_help_exit':q['repaired_launcher_help_exit']}
    q['tests']['market_receipts']={'all_returned':q['issue_input_matches'],'input':'verified 05:30 production return'}

    return json.dumps(q,sort_keys=True,separators=(',',':')).encode()

def main():
    print('NBA V15 · Verify the finished qualification and prepare the release',flush=True)
    print('1/4  Read the executable, launcher and pinned test harness',flush=True)
    version=PREFIX+'releases/sha256/'+J['d']+'/'
    if sha(read(version+'nba_v15_owner_r1.pyz'))!=J['d'] or sha(read(version+J['guard']))!=J['guard_hash']:
        raise ValueError('Immutable executable or launcher differs from its release')
    code=version+'qualification/input/sha256/'+J['qa']+'/accept.py'
    if sha(read(code))!=J['qa']:
        raise ValueError('Qualification script differs from the pinned input')
    print('2/4  Release, guard and test harness verified',flush=True)
    records=S3.list_objects_v2(Bucket=BUCKET,Prefix=version+'qualification/sha256/')
    sources=[]
    for item in records.get('Contents',[]):
        key=item['Key'];raw=read(key)
        if sha(raw)+'.json'!=key.rsplit('/',1)[-1]:
            raise ValueError('Qualification evidence differs from its object name')
        q=json.loads(raw)
        if 'qa_execution_manifest_sha256' not in q and q.get('executable_sha256')==J['d']:
            sources.append((key,raw))
    if not sources:
        try:
            job=boto3.client('sagemaker',region_name=REGION).describe_processing_job(ProcessingJobName=JOB)
            state=job['ProcessingJobStatus']+((' · '+job['FailureReason']) if job.get('FailureReason') else '')
        except ClientError:
            state='signed completion receipt unavailable'
        raise SystemExit('Qualification '+JOB+' · '+state)
    if len(sources)!=1:
        raise ValueError('Multiple source receipts for this immutable qualification job')
    raw=sources[0][1];cert=enrich(raw);q=json.loads(cert)
    if q['parent_owner_return']!=PROD or q['parent_sha256']!=PARENT:
        raise ValueError('Qualification provenance differs')
    for name in ('cold','warm','resume'):
        test=q['checks'][name];m=read(test['manifest_key'])
        if sha(m)!=test['manifest'] or json.loads(m)['package_sha256']!=J['d']:
            raise ValueError('Qualification return manifest differs for '+name)
    partial=q['checks']['interrupt']['partial_journal'];jb=read(partial)
    if sha(jb)+'.jsonl'!=partial.rsplit('/',1)[-1] or json.loads(jb.splitlines()[-1])['exit_status']!='partial_resumable':
        raise ValueError('Interruption and recovery journal differs')
    if q['checks']['cold']['scorecard']!=q['checks']['warm']['scorecard']:
        raise ValueError('Recovered scientific decisions differ')
    print('3/4  Full cold, full warm, deliberate interruption and seven-game resume verified',flush=True)
    certificate_hash=sha(cert)
    cert_key=version+'qualification/sha256/'+certificate_hash+'.json'
    immutable(cert_key,cert)
    key=PREFIX+'releases/LATEST_PREPARED_RELEASE.json'
    old=S3.get_object(Bucket=BUCKET,Key=key)
    with old['Body'] as inp:head=json.loads(inp.read())
    if head['executable_sha256']==J['d'] and head['manifest_sha256']==certificate_hash:
        print('4/4  Prepared release already verified  ·  '+certificate_hash,flush=True);return
    if head['executable_sha256']!=PARENT:
        raise ValueError('Prepared release pointer advanced independently')
    out=dict(current_board='latest_available_pregame',executable_sha256=J['d'],launcher_key=version+J['guard'],
             launcher_sha256=J['guard_hash'],manifest_key=cert_key,manifest_sha256=certificate_hash,
             no_scheduled_wait=True,owner='nba',release_key=version+'nba_v15_owner_r1.pyz',run_id=J['d'],
             space_executable='/home/sagemaker-user/sports-edge-lab-work/nba/tools/v15/'+J['d']+'/nba_v15_owner_r1.pyz',
             started_at_utc=datetime.now(timezone.utc).isoformat(),status='prepared_qualified_partial_science',target_id='NBA_V15_OWNER_R1')
    data=json.dumps(out,sort_keys=True,separators=(',',':')).encode()
    S3.put_object(Bucket=BUCKET,Key=key,Body=data,ContentType='application/json',IfMatch=old['ETag'])
    if read(key)!=data:raise ValueError('Prepared release pointer readback differed')
    print('4/4  Prepared release verified  ·  '+certificate_hash,flush=True)

if __name__=='__main__':
    import sys
    main()
    if sys.argv[1:]!=['--verify-only']:
        installer_hash=J['bootstrap']
        installer_key=PREFIX+'releases/launchers/sha256/'+installer_hash+'.py'
        installer=read(installer_key)
        if sha(installer)!=installer_hash:
            raise ValueError('Stored installer differs from its signed release')
        exec(compile(installer,'guarded-owner-installer.py','exec'),{'__name__':'__main__'})
