"""Publish a post-commit progress receipt bound to the immutable owner return."""
import json
from pathlib import PurePosixPath

import durable
from t15_support import atomic, digest, put_verified_immutable


def publish_final_progress(client, out, run, package, terminal, roadmap):
    manifest_key = terminal['s3_publication']['manifest']
    parent = PurePosixPath(manifest_key).parent
    if parent.name != run or not roadmap.closed:
        raise ValueError('The completed invocation and published return must match')
    progress = (out/'progress-live.json').read_bytes()
    view = json.loads(progress)
    if not view['complete'] or view['remaining_steps'] or view['remaining_stages']:
        raise ValueError('Terminal progress must close all registered execution stages')
    manifest, _ = durable.get(client, manifest_key)
    info = json.loads(manifest)
    if info.get('run_id') != run or info.get('package_sha256') != package or not info.get('reconstruction_verified'):
        raise ValueError('Terminal progress cannot be bound to this return')
    key = str(parent/'FINAL_PROGRESS.json')
    record = dict(schema='nfl.v15.owner.final-progress/1',run_id=run,package_sha256=package,
                  manifest_key=manifest_key,manifest_sha256=digest(manifest),
                  terminal_status=terminal['status'],run_execution=terminal['run_execution'],
                  completed_steps=view['completed_steps'],total_steps=view['total_steps'],
                  completed_stages=view['completed_stages'],total_stages=view['stage_total'],
                  stage_plan=view['stage_plan'],progress_sha256=digest(progress),progress=view)
    raw = json.dumps(record,sort_keys=True,separators=(',',':')).encode()
    atomic(out/'FINAL_PROGRESS.json',raw)
    put_verified_immutable(client,key,raw)
    if durable.get(client,key)[0] != raw:
        raise ValueError('Final owner progress receipt failed readback')
    return key
