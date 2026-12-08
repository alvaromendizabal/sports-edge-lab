"""Restore the published NBA owner and versioned launcher from the project's private S3 release."""
from hashlib import sha256
from pathlib import Path
import os
import tempfile
import boto3

BUCKET = "sagemaker-sports-edge-lab-560403859723-us-west-2"
PACKAGE = "d991129eabe0773913664da1fc5ed749c3ff8344fdbbe74a5d490f94d81ef032"
GUARD = "c432bc0fd229dbb052af32e765336c62c3756c2b6d02748c22045b8603180aad"
PREFIX = "tracks/nba/v15/owner-r1/releases/sha256/" + PACKAGE + "/"
TOOLS = Path("/home/sagemaker-user/sports-edge-lab-work/nba/tools/v15")
LAUNCHER = "RUN_NBA_V15_" + PACKAGE[:12] + ".sh"

def digest(path):
    checksum = sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            checksum.update(chunk)
    return checksum.hexdigest()

def restore(s3, name, target, expected, executable):
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.is_file() and digest(target) == expected:
        if executable:
            target.chmod(target.stat().st_mode | 0o100)
        print("Verified existing", target, flush=True)
        return
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as output:
            temp = Path(output.name)
            s3.download_fileobj(BUCKET, PREFIX + name, output)
            output.flush()
            os.fsync(output.fileno())
        if digest(temp) != expected:
            raise ValueError("Downloaded file failed its SHA-256 check: " + name)
        if executable:
            temp.chmod(0o700)
        os.replace(temp, target)
        print("Restored and verified", target, flush=True)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)

if __name__ == "__main__":
    client = boto3.client("s3", region_name="us-west-2")
    restore(client, "nba_v15_owner_r1.pyz", TOOLS / PACKAGE / "nba_v15_owner_r1.pyz", PACKAGE, False)
    restore(client, LAUNCHER, TOOLS / LAUNCHER, GUARD, True)
    print("Ready to launch:", TOOLS / LAUNCHER, flush=True)
