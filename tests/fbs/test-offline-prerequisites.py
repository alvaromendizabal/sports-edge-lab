"""Focused prerequisite-cache controls; injected transport makes no network calls."""
import copy
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import time
import unittest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('offline_cache', HERE / 'cache-offline-prerequisites.py')
cache = importlib.util.module_from_spec(spec); spec.loader.exec_module(cache)
MANIFEST = json.loads((HERE.parents[1] / 'docs/fbs/v17/offline/model-inputs-20261214/manifest.json').read_bytes())


class CacheControls(unittest.TestCase):
    def test_exact_manifest_is_admitted_but_foreign_origin_offsets_and_unknown_bytes_reject(self):
        self.assertEqual(len(cache.checked_parts(MANIFEST)), 5)
        for edit in (lambda m: m['base']['parts'][0].update(url='https://other.invalid/part.bin'),
                     lambda m: m['base']['parts'][1].update(offset=1),
                     lambda m: m['base']['parts'][0].update(bytes=cache.MAX_PART+1),
                     lambda m: m['base']['archive'].update(sha256='0'*64)):
            changed = copy.deepcopy(MANIFEST); edit(changed)
            with self.assertRaises(AssertionError): cache.checked_parts(changed)

    def test_matching_cached_bytes_are_verified_and_altered_cache_fails(self):
        part = {'bytes':3,'sha256':hashlib.sha256(b'abc').hexdigest()}
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'part'; path.write_bytes(b'abc'); cache.verified_file(path,part)
            path.write_bytes(b'abd')
            with self.assertRaisesRegex(AssertionError,'SHA-256'): cache.verified_file(path,part)
            path.write_bytes(b'ab')
            with self.assertRaisesRegex(AssertionError,'size'): cache.verified_file(path,part)

    def test_bounded_stream_rejects_oversize_corruption_encoding_redirect_and_late_body(self):
        class Response(io.BytesIO):
            status=200; headers={}
            def geturl(self): return 'https://cfb.janusforecast.com/example'
        part={'url':'https://cfb.janusforecast.com/example','bytes':3,'sha256':hashlib.sha256(b'abc').hexdigest()}
        out=io.BytesIO();cache.bounded_body(Response(b'abc'),out,part,time.monotonic());self.assertEqual(out.getvalue(),b'abc')
        for body in (b'abcd',b'abd',b'ab'):
            with self.assertRaises(AssertionError):cache.bounded_body(Response(body),io.BytesIO(),part,time.monotonic())
        response=Response(b'abc');response.headers={'Content-Encoding':'gzip'}
        with self.assertRaises(AssertionError):cache.bounded_body(response,io.BytesIO(),part,time.monotonic())
        response=Response(b'abc');response.geturl=lambda:'https://other.invalid/example'
        with self.assertRaises(AssertionError):cache.bounded_body(response,io.BytesIO(),part,time.monotonic())
        with self.assertRaises(AssertionError):cache.bounded_body(Response(b'abc'),io.BytesIO(),part,time.monotonic()-241)

    def test_redirect_handler_refuses_before_following(self):
        with self.assertRaisesRegex(ValueError,'redirect refused'):
            cache.NoRedirect().redirect_request(None,None,302,'redirect',{},'https://other.invalid')


if __name__ == '__main__': unittest.main()
