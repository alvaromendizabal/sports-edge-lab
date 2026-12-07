"""Stage the original standalone report for its dated checks in the Actions checkout."""
import hashlib
import os
import shutil
from html.parser import HTMLParser
from pathlib import Path


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = set()

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.hrefs.add(dict(attrs).get("href"))


def main():
    checkout = Path(__file__).resolve().parents[3]
    if os.environ.get("GITHUB_ACTIONS") != "true" or Path(os.environ["GITHUB_WORKSPACE"]).resolve() != checkout:
        raise SystemExit("This fixture setup requires the disposable GitHub Actions checkout.")
    folder = checkout / "tracks/nba/reports"
    archive = folder / "archived_research_outputs_dec04.html"
    landing = folder / "latest_research_outputs.html"
    links = Links()
    links.feed(landing.read_text())
    if archive.name not in links.hrefs:
        raise ValueError("The published landing page has lost its link to the historical report.")
    expected = "1ea529e0293d5adb357f2628c11ad335e752705c3f807c205414945cac27b1c0"
    if hashlib.sha256(archive.read_bytes()).hexdigest() != expected:
        raise ValueError("Historical report bytes differ from the archived fixture.")
    shutil.copyfile(archive, landing)


if __name__ == "__main__":
    main()
