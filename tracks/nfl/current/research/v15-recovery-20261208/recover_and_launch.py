#!/usr/bin/env python3
"""Verify, restore and launch the qualified NFL owner. Python 3.9+."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
from urllib.parse import urlparse
from zipfile import ZipFile

OWNER_HOME = Path("/home/sagemaker-user")
RELEASE = "7178b26c80e7513a392934e4bc98b0b1730d8681b2f70a1a4a73dd0655c55699"
SIZE = 22_651_926
DELIVERY = "bad7765c7831dde3ed757bdb649d20ef67cbde0da65d33d88eb8d3e58716dda6"
DELIVERY_SIZE = 84_541_101
ROOT_PREFIX = "projects/nfl/v15/three-market/"

def package_name():
    return f"NFL_V15_T15_THREE_MARKET_{RELEASE[:12]}.pyz"

def progress(step, status):
    print(f"[{step}/4] {status}", flush=True)

def verified(data, size, digest):
    return len(data) == size and hashlib.sha256(data).hexdigest() == digest

def unpack(data):
    if verified(data, SIZE, RELEASE):
        return data
    if not verified(data, DELIVERY_SIZE, DELIVERY):
        raise ValueError("SHA-256 or byte count differs from the qualification receipt")
    with ZipFile(io.BytesIO(data)) as archive:
        members = [m for m in archive.infolist() if Path(m.filename).name == package_name()]
        if len(members) != 1 or members[0].file_size != SIZE:
            raise ValueError("Unexpected executable member in owner delivery")
        result = archive.read(members[0])
    if not verified(result, SIZE, RELEASE):
        raise ValueError("Executable inside the delivery failed its SHA-256 check")
    return result

def owner_bucket(home):
    navigation = home / "SPORTS_EDGE_LAB_STORAGE_START_HERE.json"
    try:
        nav = json.loads(navigation.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ValueError(f"Cannot read the owner's storage navigation at {navigation}: {e}") from e
    for field in ("bucket", "s3_navigation_pointer", "catalog_pointer"):
        value = nav.get(field)
        if not isinstance(value, str):
            continue
        if value.startswith("s3://"):
            return urlparse(value).netloc
        if field == "bucket" and value and "/" not in value:
            return value
    raise ValueError("The owner storage navigation does not name its S3 bucket")

def download(remote, bucket):
    # Qualification receipts determine identity; listing discovers the actual key.
    paginator = remote.get_paginator("list_objects_v2")
    seen = set()
    prefixes = (
        ROOT_PREFIX + "executables/" + RELEASE + "/",
        ROOT_PREFIX + "executables/" + DELIVERY + "/",
        ROOT_PREFIX + "executables/",
        ROOT_PREFIX + "provenance/odds-next/qualification/" + RELEASE + "/",
    )
    for prefix in prefixes:
        for page in paginator.paginate(Bucket=bucket, Prefix=prefix):
            for item in page.get("Contents", ()):
                key, size = item["Key"], item["Size"]
                if key in seen or size not in (SIZE, DELIVERY_SIZE):
                    continue
                seen.add(key)
                response = remote.get_object(Bucket=bucket, Key=key)
                body = response["Body"]
                try:
                    if response["ContentLength"] != size:
                        continue
                    data = body.read(size + 1)
                finally:
                    body.close()
                try:
                    return unpack(data)
                except ValueError:
                    continue
    raise ValueError("The indexed NFL executable objects contained no copy with the pinned SHA-256. "
                     "Use --file with the qualified NFL owner PYZ or its matching private delivery ZIP.")

def install_verified(home, data):
    # A distinct cache avoids overwriting an existing installed file of another identity.
    directory = home / ".cache" / "sports-edge-lab" / "nfl" / RELEASE
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / package_name()
    with tempfile.NamedTemporaryFile(dir=directory, delete=False) as out:
        temporary = Path(out.name)
        try:
            out.write(data)
            out.flush()
            os.fsync(out.fileno())
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise
    try:
        if not verified(temporary.read_bytes(), SIZE, RELEASE):
            raise ValueError("Local restore failed its full SHA-256 readback")
        os.replace(temporary, target)
    finally:
        temporary.unlink(missing_ok=True)
    return target

def resolve(home, explicit):
    name = package_name()
    cached = home / ".cache" / "sports-edge-lab" / "nfl" / RELEASE / name
    if explicit is None:
        locations = [home / name, cached, Path(sys.argv[0]).resolve().parent / name,
                     home / f"NFL_V15_Owner_Deliverables_{RELEASE[:12]}.zip"]
    else:
        locations = [explicit]
    for candidate in dict.fromkeys(locations):
        if not candidate.is_file():
            if explicit:
                raise ValueError(f"Specified owner file is missing: {candidate}")
            continue
        try:
            if candidate.stat().st_size not in (SIZE, DELIVERY_SIZE):
                raise ValueError("Unexpected byte count")
            data = unpack(candidate.read_bytes())
        except ValueError as exc:
            if explicit:
                raise
            print(f"Skipping {candidate.name}: {exc}. Checking the other verified copies.", flush=True)
            continue
        if candidate.name == name and candidate.stat().st_size == SIZE:
            return candidate.resolve()
        return install_verified(home, data)
    progress(2, "Checking the private owner executable store")
    import boto3
    from botocore.config import Config
    bucket = owner_bucket(home)
    remote = boto3.client("s3", region_name="us-west-2",
                          config=Config(connect_timeout=5, read_timeout=60,
                                        retries={"total_max_attempts": 3, "mode": "standard"}))
    return install_verified(home, download(remote, bucket))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--run-owner", action="store_true", help="start research in the owner SageMaker Space")
    modes.add_argument("--check", action="store_true", help="verify or restore the owner and exit")
    modes.add_argument("--report", metavar="DIRECTORY", help="export the packaged validation report only")
    parser.add_argument("--file", type=Path, help="optional exact private PYZ or delivery ZIP")
    args = parser.parse_args()
    if args.run_owner and not OWNER_HOME.is_dir():
        parser.error("Open a terminal in the installed owner SageMaker Space to start research.")
    home = OWNER_HOME if OWNER_HOME.is_dir() else Path.home()
    progress(1, f"Locating qualified NFL release {RELEASE[:12]}")
    progress(2, "Checking installed executable and recovery copies")
    path = resolve(home, args.file)
    if not verified(path.read_bytes(), SIZE, RELEASE):
        raise ValueError("Resolved executable failed its final SHA-256 check")
    progress(3, f"Verified {SIZE:,} bytes · SHA-256 {RELEASE}")
    if args.check:
        progress(4, f"Ready · {path}")
        return
    if args.report:
        params = ["--validation-only", "--export-report", str(Path(args.report).resolve())]
        progress(4, "Exporting the saved validation report")
    else:
        params = ["--cores", "auto", "--max-workers", "42", "--max-compute-cost-usd", "200",
                  "--max-wall-minutes", "1380"]
        progress(4, "Starting the qualified owner · 7 stages · 45 substages · 42-worker ceiling")
        os.chdir(home)
    os.execv(sys.executable, [sys.executable, "-u", str(path), *params])

if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"NFL owner launch stopped: {type(error).__name__}: {error}", file=sys.stderr)
        sys.exit(1)
