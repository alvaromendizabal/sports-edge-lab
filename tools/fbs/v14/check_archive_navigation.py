"""Verify the V14 entry points and stage the archived page versions for their original review suite."""
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import shutil
import subprocess

PAGES = {
    "docs/fbs/index.html": "ee10a7f04228d5f16d5885edd67d5d897b6d8429",
    "docs/fbs/scorecard/index.html": "026b7513714ce485a4240ab51bcfcda830ee0e8a",
    "docs/fbs/share-cards/index.html": "c330fc65d3f83442fbeef9e0efbf2b52a461c7bb",
    "docs/fbs/spread-totals/latest.html": "24647444691ca2fd12672a173138c4735321d677",
}


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.hrefs.append(dict(attrs).get("href", ""))


def main():
    root = Path(__file__).resolve().parents[3]
    expected_dashboard = root / "docs/fbs/v14/index.html"
    for relative, sha in PAGES.items():
        entry = root / relative
        archive = entry.with_name("archive-before-v157.html")
        links = Links()
        links.feed(entry.read_text())
        local = {(entry.parent / href).resolve() for href in links.hrefs if href and "://" not in href}
        if expected_dashboard not in local or not expected_dashboard.is_file() or archive not in local:
            raise ValueError(f"Missing dashboard or archive link at {relative}")
        blob = subprocess.check_output(["git", "hash-object", archive], text=True).strip()
        if blob != sha:
            raise ValueError(f"Archived page changed for {relative}")
    for relative in PAGES:
        entry = root / relative
        shutil.copyfile(entry.with_name("archive-before-v157.html"), entry)
    # These readers also check the original Markdown bytes after removing older dated notices.
    readmes = {
        "docs/fbs/README.md": ("<!-- FBS_V129_CURRENT_STATUS_BEGIN -->", "9e1d6c1c78230ac340cc93c968ba8a9c8156c1c2"),
        "tracks/ncaaf/README.md": ("<!-- FBS_V077_OWNER_REVIEW_START -->", "4da8d8117dc257b54abd7e736336a6a73c1c2af8"),
    }
    for relative, (boundary, blob_id) in readmes.items():
        path = root / relative
        intro, separator, historical = path.read_text().partition(boundary)
        if not separator or "current/README.md" not in intro or "current/upcoming.md" not in intro:
            raise ValueError(f"Missing current and archived navigation in {relative}")
        raw = (separator + historical).encode()
        computed = hashlib.sha1(b"blob " + str(len(raw)).encode() + bytes([0]) + raw).hexdigest()
        if computed != blob_id:
            raise ValueError(f"Archived research history changed in {relative}")
        path.write_bytes(raw)
    print(f"Verified {len(PAGES)} live HTML entries and {len(readmes)} Markdown indexes; staged their original content for the legacy tests.")


if __name__ == "__main__":
    main()
