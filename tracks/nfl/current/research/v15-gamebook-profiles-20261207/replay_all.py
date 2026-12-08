"""Replay four 2026 NFL validation studies on the archived owner return."""
import argparse
import gzip
import hashlib
import json
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OWNER_SHA256 = '7178b26c80e7513a392934e4bc98b0b1730d8681b2f70a1a4a73dd0655c55699'

class Inputs:
    def __init__(self, owner, folder):
        self.owner = owner
        self.folder = folder

    def read(self, name):
        if name == 'drive-profile/drive-profile-panel.json.gz':
            return (self.folder / name).read_bytes()
        return self.owner.read('data/' + name)

    def data(self, name):
        return json.loads(self.read(name))

def restore_public(destination):
    source = HERE / 'public-inputs'
    for compressed in source.rglob('*.gz'):
        path = destination / compressed.relative_to(source).with_suffix('')
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(gzip.decompress(compressed.read_bytes()))
    return destination

def replay(owner, public, out):
    if hashlib.sha256(owner.read_bytes()).hexdigest() != OWNER_SHA256:
        raise ValueError('Owner executable SHA-256 mismatch')
    sys.path.insert(1, str(owner.resolve()))
    import drive_profile
    import drive_agreement
    import gamebook_calibration
    import reprice_inverse
    with zipfile.ZipFile(owner) as archive:
        inputs = Inputs(archive, HERE)
        methods = (
            ('Gamebook profiles', drive_profile.run, (public, inputs, out)),
            ('Registered saved settings', drive_agreement.run, (public, inputs, out, out)),
            ('Earlier-season calibration', gamebook_calibration.run, (public, inputs, HERE, out)),
            ('Totals reversal diagnostic', reprice_inverse.run, (public, inputs, out)),
        )
        for number, (title, method, args) in enumerate(methods, start=1):
            method(*args)
            print(f'{number}/{len(methods)}  {title}', flush=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--owner', type=Path, required=True)
    parser.add_argument('--public', type=Path, help='Existing owner-return public directory')
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists() and any(args.out.iterdir()):
        parser.error('--out must be a new or empty directory')
    with tempfile.TemporaryDirectory() as tmp:
        replay(args.owner, args.public or restore_public(Path(tmp)), args.out)

if __name__ == '__main__':
    main()
