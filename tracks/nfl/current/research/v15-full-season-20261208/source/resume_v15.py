"""Restore immutable native-recovery checkpoints from a verified NFL V15 return."""
import io
import json
from pathlib import Path, PurePosixPath
import re
import zipfile

import durable
from t15_support import atomic, digest, read_small

HASH = re.compile(r"[0-9a-f]{64}")
RUN = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,100}")
MEMBER = re.compile(r"checkpoints/(qb-empirical|recovered|source-objects|saved-weekly|qb-weekly-score|close-gate|frontier|native-curve|epa-validation|team-fits|historical-jobs|validation-settlements|score-witnesses|forward-slates|cross-sport|season-score-fits)/([0-9a-f]{64})\.json")


def checkpoint_path(root, filename):
    name = PurePosixPath(filename)
    if str(name) != filename or name.is_absolute() or ".." in name.parts or "\\" in filename:
        raise ValueError("Invalid return member path")
    if not filename.startswith("checkpoints/"):
        return None
    extra=re.fullmatch(r'checkpoints/odds-api-v1/([a-f0-9]{64})\.json\.gz',filename)
    if extra:
        target=root/'odds-api-bodies'/(extra[1]+'.json.gz')
        if root.is_symlink() or target.parent.is_symlink() or target.is_symlink():raise ValueError('Unsafe Odds API checkpoint path')
        return target
    study=re.fullmatch(r'checkpoints/current-studies/([a-f0-9]{64})\.json\.gz',filename)
    if study:
        dest=root/'current-studies'/(study[1]+'.json.gz')
        if root.is_symlink() or dest.parent.is_symlink() or dest.is_symlink():
            raise ValueError('Unsafe study checkpoint path')
        return dest
    followup=re.fullmatch(r'checkpoints/registered-followup/([a-f0-9]{64})\.json\.gz',filename)
    if followup:
        dest=root/'registered-followup'/(followup[1]+'.json.gz')
        if root.is_symlink() or dest.parent.is_symlink() or dest.is_symlink():
            raise ValueError('Unsafe registered-study checkpoint path')
        return dest
    experts=re.fullmatch(r'checkpoints/expert-studies/([a-f0-9]{64})\.json\.gz',filename)
    if experts:
        dest=root/'expert-studies'/(experts[1]+'.json.gz')
        if root.is_symlink() or dest.parent.is_symlink() or dest.is_symlink():
            raise ValueError('Unsafe expert-study checkpoint path')
        return dest
    receiving=re.fullmatch(r'checkpoints/receiving-studies/([a-f0-9]{64})\.json\.gz',filename)
    if receiving:
        dest=root/'receiving-studies'/(receiving[1]+'.json.gz')
        if root.is_symlink() or dest.parent.is_symlink() or dest.is_symlink():
            raise ValueError('Unsafe receiving study checkpoint path')
        return dest
    transfer=re.fullmatch(r'checkpoints/asof-transfers/([a-f0-9]{64})\.json\.gz',filename)
    if transfer:
        target=root/'asof-transfers'/(transfer[1]+'.json.gz')
        if root.is_symlink() or target.parent.is_symlink() or target.is_symlink():raise ValueError('Unsafe transfer checkpoint')
        return target
    archive=re.fullmatch(r'checkpoints/archive-representatives/([a-f0-9]{64})\.json\.gz',filename)
    if archive:
        target=root/'archive-representatives'/(archive[1]+'.json.gz')
        if root.is_symlink() or target.parent.is_symlink() or target.is_symlink():
            raise ValueError('Unsafe archive representative checkpoint path')
        return target
    final=re.fullmatch(r'checkpoints/settled-contracts/([a-f0-9]{64})\.json',filename)
    if final:
        target=root/'settled-contracts'/(final[1]+'.json')
        if root.is_symlink() or target.parent.is_symlink() or target.is_symlink():raise ValueError('Unsafe finalized metadata checkpoint')
        return target
    match = MEMBER.fullmatch(filename)
    if not match:
        raise ValueError("Unrecognized checkpoint path")
    dest = root / match[1] / (match[2] + ".json")
    if root.is_symlink() or dest.parent.is_symlink() or dest.is_symlink():
        raise ValueError("Checkpoint restore path is a symbolic link")
    return dest


def checkpoint_bytes(dest, data):
    """Check the scientific writer's own payload/recipe envelope on restoration."""
    family = dest.parent.name
    if family=='current-studies':
        from current_studies import verify_checkpoint
        verify_checkpoint(data,dest.name.split('.')[0])
        return
    if family=='registered-followup':
        from registered_followup import verify_checkpoint
        verify_checkpoint(data,dest.name.split('.')[0])
        return
    if family=='expert-studies':
        from expert_validation import verify_cache
        verify_cache(data,dest.name.split('.')[0])
        return
    if family=='receiving-studies':
        from receiving_validation import verify_cache
        verify_cache(data,dest.name.split('.')[0])
        return
    if family=='asof-transfers':
        import gzip
        obj=json.loads(gzip.decompress(data))
        from nba_ensemble_audit import SCORES,FREEZES
        if (obj['receipt']['fingerprint']!=dest.name.split('.')[0] or
            obj['receipt']['outputs']!={n:digest(obj[n].encode()) for n in (SCORES,FREEZES)}):
            raise ValueError('Restored challenger checkpoint differs')
        return
    if family=='archive-representatives':
        import gzip
        from nfl_archive_pool import REGISTRATION,SCORES,FREEZES
        packet=json.loads(gzip.decompress(data))
        receipt=packet['receipt']
        scores={n:digest(packet[n].encode()) for n in (SCORES,FREEZES)}
        if (receipt['fingerprint']!=dest.name.split('.')[0] or receipt['registration_sha256']!=REGISTRATION or receipt['outputs']!=scores):
            raise ValueError('Restored archive representative evidence checksum differs')
        return
    if family=='settled-contracts':
        from settled_contracts import validate
        if digest(data)!=dest.stem:raise ValueError('Finalized metadata checkpoint digest differs')
        validate(json.loads(data))
        return
    if family=='odds-api-bodies':
        from nfl_odds_source import unpack
        if digest(data)!=dest.name.split('.')[0]:raise ValueError('Restored Odds API content address differs')
        unpack(data)
        return
    if family in ("source-objects", "validation-settlements","forward-slates","score-witnesses"):
        if digest(data) != dest.stem:
            raise ValueError("Native object content address differs")
        return
    obj = json.loads(data)
    packed = lambda o: json.dumps(o,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
    if family == "saved-weekly":
        from saved_weekly_live import validate_checkpoint
        validate_checkpoint(obj,dest.stem)
        return
    if family == "qb-empirical":
        from qb_error_v15 import verify_checkpoint
        verify_checkpoint(obj, dest.stem)
        return
    if family == "frontier":
        valid = obj.get("task_sha256") == dest.stem and obj.get("payload_sha256") == digest(packed(obj["payload"]))
    elif family == "native-curve":
        valid = obj["result"]["fingerprint"]==dest.stem and digest(packed(obj["result"]))==obj["sha256"]
    elif family == "epa-validation":
        valid = digest(packed([obj[k] for k in ("registration","panel_sha256","decision_sha256","validation_sha256")])) == dest.stem
    elif family == "qb-weekly-score":
        valid = obj["fingerprint"] == dest.stem == digest(packed([obj[k] for k in ("decision_sha256","validated_sha256","input_sha256","source_sha256","registration_sha256","code_sha256")]))
    elif family == "close-gate":
        valid = obj["identity"] == dest.stem == digest(packed([obj[k] for k in ("code_sha256","helper_sha256","registration_sha256","provenance_sha256","decision_sha256","validation_sha256")]))
    elif family == "cross-sport":
        valid = obj.get("key") == dest.stem and obj.get("sha256") == digest(packed(obj["payload"]))
    elif family == "season-score-fits":
        valid = obj.get("identity") == dest.stem and obj.get("model_sha256") == digest(packed(obj["model"]))
    elif family == "team-fits":
        valid = obj.get("identity") == dest.stem and obj.get("digest") == digest(packed(obj["weights"]))
    elif family in ("recovered", "historical-jobs"):
        expected = obj.pop("sha256", None)
        valid = obj.get("key") == dest.stem and expected == digest(packed(obj))
    else:
        raise ValueError("Unexpected scientific checkpoint family")
    if not valid:
        raise ValueError(f"Restored {family} checkpoint fails its science envelope")


def restore_return(client, cache_root, head, launch_guard, progress=None):
    run = head["run_id"]
    prefix = f"{durable.PREFIX}/returns/{run}/"
    if (
        head["owner"] != "NFL" or not RUN.fullmatch(run)
        or head["manifest_key"] != prefix + "RETURN_PARTS.json"
        or not HASH.fullmatch(head["manifest_sha256"])
    ):
        raise ValueError("V15 NFL return pointer identity mismatch")
    launch_guard()
    raw, _ = durable.get(client, head["manifest_key"])
    if digest(raw) != head["manifest_sha256"]:
        raise ValueError("V15 NFL return manifest digest mismatch")
    manifest = durable.strict_json(raw)
    if (manifest["owner"] != "NFL" or manifest["run_id"] != run
        or manifest.get("reconstruction_verified") is not True
        or manifest["status"] != head["status"]):
        raise ValueError("V15 NFL return not verified")
    parts = manifest["parts"]
    sized = "member_bytes" in manifest
    all_members = {}
    for part in parts:
        if set(all_members).intersection(part["members"]):
            raise ValueError("Duplicate immutable return member")
        all_members.update(part["members"])
        if ("member_bytes" in part) != sized:
            raise ValueError("Inconsistent return member byte-map schema")
        if sized:
            durable.validate_sizes(part["members"], part["member_bytes"])
            if sum(part["member_bytes"].values()) > durable.LIMIT:
                raise ValueError("Oversize declared uncompressed part")
    if sized:
        durable.validate_sizes(all_members, manifest["member_bytes"])
        if any(manifest["member_bytes"][n] != size for p in parts for n,size in p["member_bytes"].items()):
            raise ValueError("Global and per-part member sizes differ")
        qual = '/qualifications/' in durable.PREFIX
        if (manifest.get("qualification_only") is not qual
            or manifest.get("return_scope") != ("qualification" if qual else "production")
            or manifest.get("terminal_status_sha256") != all_members.get("TERMINAL_STATUS.json")
            or manifest.get("publication_request_sha256") != all_members.get("PUBLICATION_REQUEST.json")
            or manifest.get("publication_ready") is not (not qual and "PUBLICATION_REQUEST.json" in all_members)):
            raise ValueError("Return scope or publication binding differs")
    root = Path(cache_root)
    local_parent=Path('/home/sagemaker-user/sports-edge-lab-work/nfl/research/NFL_V15_T15_MAXIMIN/production/invocations')/run
    carry={"public/asof-t15-ledger.csv","public/season-score-receipt.json","public/season-census/all-upcoming-score-projections.csv","public/season-census/season-picks.json","native-source-queue.json","schedule-refresh.json","public/fresh-future-previews.json","public/weekly-picks.csv","public/extension-fixtures.csv","public/owner-validation-summary.json"}
    seen = set()
    restored = reused = retained = downloaded = 0
    examined = 0
    if progress:progress("Review members",0,len(all_members))
    for index, part in enumerate(manifest["parts"], 1):
        launch_guard()
        if (part["key"] != prefix + f"NFL_V15_RETURN.part{index:03}.zip"
            or not 0 < part["bytes"] <= durable.LIMIT or not HASH.fullmatch(part["sha256"])):
            raise ValueError("Invalid immutable part record")
        members = part["members"]
        if seen.intersection(members):
            raise ValueError("Duplicate immutable return member")
        seen.update(members)
        needed = {}
        for name, sha in members.items():
            if progress:progress("Review members",examined,len(all_members))
            examined += 1
            if not HASH.fullmatch(sha):
                raise ValueError("Invalid immutable member digest")
            dest = root/"owner-returns"/run/name if name in carry else checkpoint_path(root, name)
            if dest is None:
                continue
            if dest.parent.name in ("source-objects", "validation-settlements","forward-slates","score-witnesses") and dest.stem != sha:
                raise ValueError("Checkpoint source content address mismatch")
            if dest.exists():
                local = read_small(dest, durable.LIMIT)
                if digest(local) == sha:
                    if sized and len(local) != part["member_bytes"][name]:
                        raise ValueError("Local checkpoint byte count differs from manifest")
                    if name not in carry:checkpoint_bytes(dest, local)
                    reused += 1
                elif name in carry or dest.parent.name in ("source-objects", "validation-settlements","forward-slates","score-witnesses"):
                    raise ValueError("Local source object differs from its content address")
                else:
                    checkpoint_bytes(dest, local)
                    retained += 1
                continue
            # A complete return already present on the Space can be independently checked
            # against its authenticated manifest without downloading its immutable part.
            local_file=local_parent/name
            if local_file.is_file() and not local_file.is_symlink():
                local=read_small(local_file,durable.LIMIT)
                if digest(local)==sha:
                    if sized and len(local) != part["member_bytes"][name]:
                        raise ValueError("Local return byte count differs from manifest")
                    if name not in carry:checkpoint_bytes(dest,local)
                    atomic(dest,local,immutable=True)
                    restored+=1
                    continue
            needed[name] = dest
        if not needed:
            continue
        body, _ = durable.get(client, part["key"])
        downloaded += 1
        if len(body) != part["bytes"] or digest(body) != part["sha256"]:
            raise ValueError("V15 return part fails readback")
        # The signed part digest covers the full ZIP. Verify each member restored,
        # reject duplicate entries, and limit decompression to the publication cap.
        with zipfile.ZipFile(io.BytesIO(body)) as z:
            items = z.infolist()
            if (len(items) != len(members) or set(z.namelist()) != set(members)
                or sum(zi.file_size for zi in items) > durable.LIMIT
                or (sized and {zi.filename:zi.file_size for zi in items} != part["member_bytes"])):
                raise ValueError("Invalid reconstructed V15 ZIP directory")
            for name, dest in needed.items():
                launch_guard()
                data = z.read(name)
                if digest(data) != members[name]:
                    raise ValueError("Native evidence checkpoint digest mismatch")
                if name not in carry:checkpoint_bytes(dest, data)
                atomic(dest, data, immutable=True)
                restored += 1
    if progress:progress("Review members",examined,len(all_members))
    return dict(status="verified prior V15 return", run_id=run,
                manifest_sha256=head["manifest_sha256"], restored=restored,
                reused=reused, retained_local=retained, downloaded_parts=downloaded)


def restore_latest(client, cache_root, launch_guard, progress=None):
    launch_guard()
    head, etag = durable.pointer(client, durable.PREFIX + "/LATEST_VERIFIED.json")
    if head is None:
        return dict(status="no prior V15 return", run_id=None, restored=0,
                    reused=0, retained_local=0, downloaded_parts=0,
                    manifest_sha256=None, prior_pointer_etag=None)
    status = restore_return(client, cache_root, json.loads(head), launch_guard, progress)
    return dict(status, prior_pointer_etag=etag)
