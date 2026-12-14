"""Package a compact single-file edition and an on-demand lossless export."""
import base64
import concurrent.futures
import functools
import gzip
import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path

CHUNKS = ('nfl17-0.js', 'nfl17-1.js', 'nfl17-marks.js')


def _pack(data):
    return base64.b64encode(data).decode('ascii')


def _collect(book):
    for story in book['stories']:
        if story.get('cover'):
            yield story['cover'], story['cover_sha256'], 0
        for edition in story['editions']:
            for card in edition['cards']:
                yield card['path'], card['sha256'], 960
                yield card['thumb'], card['thumb_sha256'], 144


@functools.lru_cache(maxsize=128)
def _resize(program, src, sha, width):
    result = subprocess.run(
        [program, '-limit', 'thread', '1', src, '-resize', str(width) + 'x>',
         '-strip', '-define', 'webp:method=3', '-quality', '80', 'webp:-'],
        check=True, stdout=subprocess.PIPE, timeout=50,
    )
    if result.stdout[:4] != b'RIFF' or result.stdout[8:12] != b'WEBP':
        raise ValueError('Expected a WebP reader image')
    return result.stdout


def _compact(root, book):
    program = shutil.which('magick') or shutil.which('convert')
    if not program:
        raise RuntimeError('Install ImageMagick with WebP support to export Stories')
    media = (Path(root) / 'stories').resolve(strict=True)

    def render(spec):
        path, expected, width = spec
        if not re.fullmatch(r'[A-Za-z0-9_/-]+\.(?:png|webp)', path):
            raise ValueError(f'Invalid media name {path}')
        src = media / path
        if not src.resolve(strict=True).is_relative_to(media):
            raise ValueError('Media outside the story collection')
        data = src.read_bytes()
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError(f'Artwork changed at {path}')
        if width:
            data = _resize(program, str(src), expected, width)
        return json.dumps(path) + ':"data:image/webp;base64,' + _pack(data) + '"'

    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        entries = list(pool.map(render, _collect(book)))
    return '<script>window.janusStoryFiles={"full":false,\n' + ',\n'.join(entries) + '};\n</script>'


def portable(template: str, root: Path, book: dict):
    """Return index.html, Janus-NFL-V17.html and nfl17-offline.js as bytes."""
    if template.count('##CHUNKS##') != 1 or 'function storyMedia(' not in template:
        raise ValueError('Unexpected NFL template or missing portable.js')
    chunks = ''.join('<script>' + (Path(root) / name).read_text(encoding='utf8').rstrip()
                     + '\n</script>' for name in CHUNKS)
    offjs = 'window.offlineTemplate="' + _pack(gzip.compress(template.encode(), compresslevel=8, mtime=0)) + '";\n'
    index = template.replace('##CHUNKS##', chunks + '<script>' + offjs + '</script>').encode()
    companion = template.replace('##CHUNKS##', chunks + _compact(root, book)).encode()
    if max(len(companion), len(index)) >= 25 * 1024 * 1024:
        raise ValueError('Companion exceeds hosting limit. Split the static collection by season before release.')
    return index, companion, offjs.encode()
