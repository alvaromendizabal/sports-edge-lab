"""Verify/cache the five public, SHA-pinned prerequisites of the FBS delta test.

The retained parts live on the public FBS site, not in the Git repository. This
test setup never obtains provider data, credentials or a mutable latest archive.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
import time
import urllib.request
from urllib.parse import urlsplit

BASE_SHA256 = 'c13b340b67c08e5c243bcbd91cc0c30e2666cc020949ef1d4b91976e64a23fa2'
BASE_BYTES = 86417783
MAX_PART = 20 * 1024 * 1024


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError('Public prerequisite redirect refused')


def checked_parts(manifest):
    assert manifest['schema'] == 'janus.fbs.verified-offline-delta-transport.v1'
    base = manifest['base']
    assert base['archive']['sha256'] == BASE_SHA256 and base['archive']['bytes'] == BASE_BYTES
    parts = base['parts']; assert len(parts) == 5
    offset = 0
    for i, part in enumerate(parts, 1):
        u = urlsplit(part['url'])
        assert u.scheme == 'https' and u.netloc == 'cfb.janusforecast.com'
        assert not u.query and not u.fragment
        expected = f'/offline/cutback53-20261212/parts/part-{i:02d}-{part["sha256"]}.bin'
        assert re.fullmatch(r'[0-9a-f]{64}', part['sha256']) and u.path == expected
        assert type(part['bytes']) is int and 0 < part['bytes'] <= MAX_PART
        assert type(part['offset']) is int and part['offset'] == offset
        offset += part['bytes']
    assert offset == BASE_BYTES
    return parts


def verified_file(path, part):
    assert not path.is_symlink() and path.stat().st_size == part['bytes'], 'Cached prerequisite size differs'
    with path.open('rb') as source:
        assert hashlib.file_digest(source, 'sha256').hexdigest() == part['sha256'], 'Cached prerequisite SHA-256 differs'


def bounded_body(response, output, part, started):
    assert response.status == 200 and response.geturl() == part['url'], 'Exact public response required'
    assert response.headers.get('Content-Encoding', 'identity') == 'identity'
    length = response.headers.get('Content-Length')
    assert length is None or length == str(part['bytes']), 'Response size differs'
    count = 0; digest = hashlib.sha256()
    while True:
        assert time.monotonic() - started <= 240, 'Public prerequisite time bound exceeded'
        block = response.read(min(65536, part['bytes'] + 1 - count))
        if not block: break
        count += len(block)
        assert count <= part['bytes'], 'Public prerequisite exceeds pinned size'
        output.write(block); digest.update(block)
    assert count == part['bytes'] and digest.hexdigest() == part['sha256'], 'Public prerequisite digest/size differs'


def prepare(manifest, output):
    parts = checked_parts(manifest); started = time.monotonic()
    opener = urllib.request.build_opener(NoRedirect())
    downloaded = 0; whole = hashlib.sha256()
    for part in parts:
        target = output / urlsplit(part['url']).path.lstrip('/')
        if target.exists():
            verified_file(target, part)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            fd, temporary = tempfile.mkstemp(prefix=target.name + '.', suffix='.partial', dir=target.parent)
            try:
                request = urllib.request.Request(part['url'], headers={'Accept-Encoding': 'identity'})
                with os.fdopen(fd, 'wb') as stream, opener.open(request, timeout=30) as response:
                    bounded_body(response, stream, part, started)
                    stream.flush(); os.fsync(stream.fileno())
                os.replace(temporary, target); downloaded += 1
            finally:
                if os.path.exists(temporary): os.unlink(temporary)
            verified_file(target, part)
        with target.open('rb') as stream:
            for block in iter(lambda: stream.read(65536), b''): whole.update(block)
    assert whole.hexdigest() == BASE_SHA256, 'Complete retained base digest differs'
    return {'verified_public_parts': 5, 'downloaded_parts': downloaded, 'bytes': BASE_BYTES,
            'sha256': BASE_SHA256, 'redirects_allowed': False}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    manifest = Path(__file__).resolve().parents[2] / 'docs/fbs/v17/offline/model-inputs-20261214/manifest.json'
    print(json.dumps(prepare(json.loads(manifest.read_bytes()), args.output), sort_keys=True))


if __name__ == '__main__': main()
