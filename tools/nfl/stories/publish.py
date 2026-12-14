"""NFL Stories catalog importer. Python 3.10+, ImageMagick with WebP only for new thumbnails."""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import gzip
import hashlib
import http.client
import ipaddress
import json
import os
from pathlib import Path
import re
import shutil
import socket
import ssl
import struct
import subprocess
import tempfile
from urllib.parse import urljoin, urlsplit
from zoneinfo import ZoneInfo
import zlib

PT = ZoneInfo("America/Los_Angeles")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
PRIVATE = re.compile(r"(?i)\b(?:localhost|sagemaker|chatgpt\.com|amazonaws\.com|bearer |file_id=|x-amz-|access_token=|api[_-]?key=|password=|token=|session=)|(?:^|/)(?:admin|private|internal|handoff)(?:/|\b)|[\w.+-]+@[\w.-]+\.[a-z]{2,}")
STORY = set("slug title summary season week type teams fixture game_date_pt edition_date_pt coverage_through_week sources editions cover_graphic status".split())
EDITION = set("id label note cards".split())
CARD = set("position title alt context sources sha256".split())


class Invalid(ValueError):
    """A validation error with the first offending record or file."""


def require(ok, message):
    if not ok:
        raise Invalid(message)


def read_json(path):
    def unique(items):
        obj = {}
        for k, v in items:
            require(k not in obj, f"{path}: duplicate key {k}")
            obj[k] = v
        return obj
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def fields(obj, allowed, required, tag):
    require(isinstance(obj, dict), f"{tag}: expected an object")
    require(not (set(obj) - allowed), f"{tag}: unsupported fields {sorted(set(obj)-allowed)}")
    require(not (required - set(obj)), f"{tag}: required fields {sorted(required-set(obj))}")


def array(items, label, minimum=1):
    require(isinstance(items, list) and len(items) >= minimum, f"{label}: invalid list")
    return items


def string(value, label, empty=False):
    require(isinstance(value, str) and (empty or value.strip()), f"{label}: missing text")
    require(not re.search(r"[<>\x00-\x08\x0b-\x1f]", value) and not PRIVATE.search(value), f"{label}: unsupported or private text")
    return value


def slug(value, label):
    s = string(value, label)
    require(len(s) <= 96 and SLUG.fullmatch(s), f"{label}: invalid identifier")
    return s


def number(n, first, last, label):
    require(type(n) is int and first <= n <= last, f"{label}: expected integer {first}–{last}")
    return n


def date(s, label):
    try:
        result = dt.date.fromisoformat(s)
    except (ValueError, TypeError):
        raise Invalid(f"{label}: expected YYYY-MM-DD") from None
    require(result.isoformat() == s, f"{label}: use YYYY-MM-DD")
    return result


def validate_url(url):
    string(url, "source")
    require(not re.search(r"[\s\\]|%(?![a-fA-F0-9]{2})", url), "invalid source URL")
    u = urlsplit(url)
    host = u.hostname or ""
    require(u.scheme == "https" and u.netloc.lower() == host and
            re.fullmatch(r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}", host)
            and not host.endswith((".local", ".internal", ".test", ".invalid", ".example", ".lan")),
            "expected a public HTTPS source without credentials or a port")
    return u


def probe(url, redirects=4):
    """Optional live check. Only connect to resolved public addresses, even on redirects."""
    u = validate_url(url)
    host = u.hostname
    addrs = [ipaddress.ip_address(i[4][0]) for i in socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)]
    require(addrs and all(a.is_global and not a.is_multicast for a in addrs), "non-public source")
    addr = next((a for a in addrs if a.version == 4), addrs[0])
    target = (u.path or "/") + (("?" + u.query) if u.query else "")
    conn = http.client.HTTPSConnection(host, timeout=10)
    try:
        # Resolve once. TLS still authenticates the original host.
        with socket.create_connection((str(addr), 443), timeout=10) as raw:
            conn.sock = ssl.create_default_context().wrap_socket(raw, server_hostname=host)
            conn.request("GET", target, headers={"User-Agent": "JanusForecast-LinkCheck/1.0",
                                                 "Range": "bytes=0-511", "Connection": "close"})
            response = conn.getresponse()
            code, location = response.status, response.getheader("Location")
    finally:
        conn.close()
    if code in (301, 302, 303, 307, 308):
        require(location and redirects, "redirect limit or missing Location")
        return probe(urljoin(url, location), redirects-1)
    require(200 <= code < 300, f"HTTP {code}")


def sources(pairs, urls):
    for pair in array(pairs, "sources", 0):
        require(isinstance(pair, list) and len(pair) == 2, "sources must contain [label, URL] pairs")
        string(pair[0], "source label")
        validate_url(pair[1])
        urls.add(pair[1])


def digest(b):
    return hashlib.sha256(b).hexdigest()


def png(b, name):
    require(b.startswith(b"\x89PNG\r\n\x1a\n") and b[12:16] == b"IHDR", f"{name}: invalid PNG")
    require(len(b) > 32, f"{name}: truncated PNG")
    w, h = struct.unpack(">II", b[16:24])
    require(w and h and w*h <= 48000000, f"{name}: unsupported image dimensions")
    pos, ids = 8, []
    while pos < len(b):
        require(pos+12 <= len(b), f"{name}: damaged PNG")
        n, kind = struct.unpack(">I4s", b[pos:pos+8])
        end = pos+8+n
        require(end+4 <= len(b) and zlib.crc32(b[pos+4:end]) == int.from_bytes(b[end:end+4], "big"),
                f"{name}: PNG checksum failure")
        require(kind in (b"IHDR", b"PLTE", b"IDAT", b"IEND", b"sRGB", b"tRNS", b"sBIT",
                         b"gAMA", b"cHRM", b"pHYs", b"iTXt", b"bKGD"),
                f"{name}: unreviewed metadata or animation, export a plain PNG")
        if kind == b"iTXt":
            content = b[pos+8:end]
            key, _, value = content.partition(b"\0")
            require(key in (b"Title", b"Edition", b"Sources", b"Art", b"As of") and value.startswith(b"\0"*4),
                    f"{name}: unexpected PNG text")
            public = string(value[4:].decode("utf-8"), name)
            if key == b"Sources":
                for line in public.splitlines():
                    validate_url(line)
        ids.append(kind)
        pos = end+4
    require(ids.count(b"IHDR")==1 and b"IDAT" in ids and ids.count(b"IEND")==1 and ids[-1]==b"IEND",
            f"{name}: incomplete PNG")
    return w, h


def webp(b, name):
    require(len(b) >= 30 and b[:4] == b"RIFF" and b[8:12] == b"WEBP"
            and int.from_bytes(b[4:8], "little")+8 == len(b), f"{name}: broken WebP")
    i, canvas = 12, None
    while i < len(b):
        kind, n = struct.unpack("<4sI", b[i:i+8])
        s = b[i+8:i+8+n]
        require(len(s)==n and kind in (b"VP8 ",b"VP8X",b"VP8L",b"ALPH"), f"{name}: unsupported WebP layer")
        if kind == b"VP8 ":
            require(s[3:6] == b"\x9d\x01\x2a", f"{name}: broken WebP keyframe")
            canvas = tuple(x & 16383 for x in struct.unpack("<HH", s[6:10]))
        if kind == b"VP8L":
            require(s[:1] == b"\x2f", f"{name}: broken lossless WebP")
            v = int.from_bytes(s[1:5], "little")
            canvas = (1+(v&16383), 1+((v>>14)&16383))
        i += n + 8 + n%2
    require(i==len(b) and canvas and min(canvas)>0, f"{name}: incomplete WebP")
    return canvas


def registry(site):
    """Read exactly the same compressed fixture records and club marks as the game desk."""
    files = sorted((f for f in site.glob("nfl17-*.js") if f.stem[6:].isdigit()),
                   key=lambda f: int(f.stem[6:]))
    require(files, "missing NFL forecast data chunks")
    payload = "".join(json.JSONDecoder().raw_decode(p.read_text().split("window.nfl17.push(",1)[1])[0] for p in files)
    data = json.loads(gzip.decompress(base64.b64decode(payload, validate=True)))
    teams = read_json(site/"team-assets.json")["versioned_teams"]
    marks = json.JSONDecoder().raw_decode((site/"nfl17-marks.js").read_text().split("window.logos=", 1)[1])[0]
    for k, club in teams.items():
        require(k in data["teams"] and k in marks and club["name"] == data["teams"][k]["name"]
                and digest(base64.b64decode(marks[k].split(",")[1], validate=True)) == club["webp_sha256"],
                f"missing or mismatched club mark for {k}")
    return with_history(data["fixtures"]), teams


def with_history(active, folder=None):
    # Do not use an old fixture to override a current reschedule or conceal a broken current ID.
    merged = dict(active)
    live_years = {game.split("_")[0] for game in active}
    folder = folder or Path(__file__).resolve().parent / "history"
    for p in sorted(folder.glob("????.json")):
        if p.stem in live_years:
            continue
        for game, value in read_json(p).items():
            require(game.startswith(p.stem + "_") and game not in merged, f"bad historical ID {game}")
            merged[game] = value
    return merged


def archive_fixtures(site, season, folder=None):
    """Take a season-end routing snapshot before replacing that season's forecast registry."""
    root = Path(site)
    book = validate(root)
    current, _ = registry(root)
    games = {s["fixture"] for s in book["stories"] if s["season"] == season and s["fixture"]}
    require(games, "no fixtures referenced in that season")
    records = {g: {k:current[g][k] for k in ("week_key","away","home","kickoff_utc")} for g in sorted(games)}
    folder = folder or Path(__file__).resolve().parent/"history"
    folder.mkdir(exist_ok=True)
    output = folder/f"{season}.json"
    output.write_text(json.dumps(records,indent=2)+"\n", encoding="utf-8")
    return output


def route(s):
    return f"#tab=stories&season={s['season']}&week={s['week']}&story={s['slug']}"


def paths(key, edition_id, pos):
    stem = f"{key}/{edition_id}/{pos:02d}"
    return f"graphics/{stem}.png", f"thumbs/{stem}.webp"


def check(catalog, fixture_data, media, check_links=False):
    """Check the entire candidate before placing any artwork or updating the catalog."""
    fixtures, teams = fixture_data
    fields(catalog, {"schema","sport","timezone","season","week","stories"},
           {"schema","sport","timezone","season","week","stories"}, "catalog")
    require((catalog["schema"],catalog["sport"],catalog["timezone"]) == (1,"NFL","America/Los_Angeles"), "wrong catalog")
    slugs, hashes, linked, urls = set(), set(), set(), set()
    def asset(name, expected):
        require(name not in linked, f"reused image {name}")
        linked.add(name)
        b = media(name)
        require(expected == digest(b), f"{name}: SHA-256 mismatch")
        return b
    stamps = []
    for s in array(catalog["stories"], "stories"):
        fields(s, STORY|{"cover","cover_sha256","route"}, STORY|{"route"}, "story")
        key = slug(s["slug"], "slug")
        require(key not in slugs, f"duplicate story {key}")
        slugs.add(key)
        season = number(s["season"], 1920, 9998, "season")
        week = number(s["week"], 1, 22, "week")
        stamps.append((season,week))
        require(s["route"] == route(s), f"{key}: broken story route")
        kind = slug(s["type"], "type")
        string(s["title"], "title")
        string(s["summary"], "summary")
        sources(s["sources"], urls)
        issued = date(s["edition_date_pt"], "edition date")
        require(issued.year == season or (issued.year == season+1 and issued.month <= 3), f"{key}: wrong edition season")
        tags = array(s["teams"], "team IDs")
        require(all(isinstance(t,str) and t in teams for t in tags) and len(set(tags)) == len(tags),
                f"{key}: invalid or duplicate team")
        g = s["fixture"]
        if g is not None:
            require(isinstance(g, str) and g in fixtures and g.startswith(str(season)+"_"), f"{key}: unknown fixture")
            f = fixtures[g]
            require(f["week_key"].split("-")[-1] == str(week) and tags == [f["away"],f["home"]],
                    f"{key}: fixture tags or week mismatch")
            kickoff = dt.datetime.fromisoformat(f["kickoff_utc"].replace("Z","+00:00")).astimezone(PT)
            require(kickoff.date() == date(s["game_date_pt"],"game date"), f"{key}: game date mismatch")
        else:
            require(s["game_date_pt"] is None, f"{key}: game date without a fixture")
        if kind == "game-preview":
            require(g and issued <= kickoff.date() and s["status"] == "archived-pregame"
                    and s["coverage_through_week"] is None, f"{key}: invalid archive status, date or game")
        else:
            require(s["status"] == "retrospective", f"{key}: invalid analysis status")
            number(s["coverage_through_week"], 1, week, "coverage through week")
        if "cover" in s:
            require(s["cover"] == f"covers/{key}.webp", f"{key}: bad cover path")
            webp(asset(s["cover"],s.get("cover_sha256")), s["cover"])
        else:
            require("cover_sha256" not in s, f"{key}: cover digest without a cover")
        seen = set()
        for e in array(s["editions"], "editions"):
            fields(e, EDITION, EDITION, f"{key} edition")
            ed = slug(e["id"], "edition")
            require(ed not in seen, f"{key}: duplicate edition")
            seen.add(ed)
            string(e["label"], "edition label")
            string(e["note"], "edition note", empty=True)
            last_id = 0
            for pos,c in enumerate(array(e["cards"], "cards"),1):
                tag = f"{key}/{ed}/{pos}"
                ck = CARD | {"path","thumb","thumb_sha256","width","height"}
                fields(c, ck | {"share_id"}, ck, tag)
                # Keep old links and file names stable after an editorial withdrawal.
                share_id = c.get("share_id", pos)
                require(type(share_id) is int and last_id < share_id <= 9999, f"{tag}: invalid graphic ID")
                last_id = share_id
                require(type(c["position"]) is int and c["position"] == pos, f"{tag}: invalid card order")
                for field in ["title","alt","context"]:
                    string(c[field], f"{tag} {field}", empty=(field=="context"))
                sources(c["sources"], urls)
                p,t = paths(key,ed,share_id)
                require((p,t)==(c["path"],c["thumb"]),f"{tag}: broken image or thumbnail path")
                image = asset(p,c["sha256"])
                require(c["sha256"] not in hashes, f"{tag}: duplicate PNG")
                hashes.add(c["sha256"])
                w,h = png(image,p)
                require((w,h)==(c["width"],c["height"]), f"{tag}: incorrect PNG dimensions")
                tw,th = webp(asset(t,c["thumb_sha256"]),t)
                require(tw==min(480,w) and abs(th-tw*h/w)<=1, f"{tag}: thumbnail dimensions")
        number(s["cover_graphic"],1,len(s["editions"][0]["cards"]),f"{key}: cover graphic")
    require(max(stamps)==(catalog["season"],catalog["week"]), "catalog season or week mismatch")
    if check_links:
        failures = []
        for url in sorted(urls):
            try:
                probe(url)
            except (ValueError, OSError, http.client.HTTPException) as exc:
                failures.append(f"{url} ({exc})")
        require(not failures, "source links unavailable or unverified:\n"+"\n".join(failures))
    return linked


def regular(path, root):
    require(path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(root.resolve()),
            f"missing or unsafe image {path}")
    return path.read_bytes()


def ingest(path, fixtures):
    """One public JSON record plus its ordered PNG files, optionally a cover.webp."""
    executable = shutil.which("magick") or shutil.which("convert")
    require(executable,"install ImageMagick with WebP support to add graphics")
    s = read_json(path)
    fields(s, STORY-{"status"}, {"slug","title","summary","season","week","type","teams","edition_date_pt","editions"}, "new story")
    key = slug(s["slug"], "slug")
    require(date(s["edition_date_pt"],"edition date") <= dt.datetime.now(PT).date(),
            "an original edition cannot be dated after publication")
    s["route"] = route(s)
    s.setdefault("sources",[])
    s.setdefault("cover_graphic",1)
    s.setdefault("fixture",None)
    is_preview = s["type"] == "game-preview"
    s["status"] = "archived-pregame" if is_preview else "retrospective"
    s.setdefault("coverage_through_week", None if is_preview else s["week"])
    if s["fixture"] is not None:
        game = s["fixture"]
        require(isinstance(game,str) and game in fixtures, "unknown game ID")
        when = dt.datetime.fromisoformat(fixtures[game]["kickoff_utc"].replace("Z","+00:00"))
        require(not is_preview or when < dt.datetime.now(PT),"cannot archive a future game")
        s.setdefault("game_date_pt",when.astimezone(PT).date().isoformat())
    else:
        s.setdefault("game_date_pt",None)
    folder = path.parent
    media = {}
    expected = set()
    if (folder/"cover.webp").exists():
        b = regular(folder/"cover.webp",folder)
        s["cover"] = f"covers/{key}.webp"
        s["cover_sha256"] = digest(b)
        media[s["cover"]] = b
    editions = array(s["editions"], "editions")
    for e in editions:
        fields(e, EDITION, EDITION-{"note"}, "new edition")
        e.setdefault("note","")
        ed = slug(e["id"], "edition")
        origin = folder/ed if len(editions)>1 else folder
        for pos,c in enumerate(array(e["cards"],"cards"),1):
            fields(c,CARD,{"position","title","alt"},"new card")
            require(c["position"]==pos,"invalid card order")
            string(c["alt"], "alt")
            path = origin/f"{pos:02d}.png"
            expected.add(path)
            b = regular(path,folder)
            w,h = png(b,str(path))
            if "sha256" in c:
                require(c["sha256"]==digest(b), f"{path}: original checksum mismatch")
            # Pipe a validated PNG through ImageMagick. Never pass user-supplied filenames to its parser.
            thumb = subprocess.run([executable,"png:-","-resize","480x>","-strip","-quality","84",
                                    "-define","webp:method=5","webp:-"],input=b,stdout=subprocess.PIPE,
                                   env={**os.environ,"MAGICK_THREAD_LIMIT":"1"},timeout=45,check=True).stdout
            p,t = paths(key,ed,pos)
            c.update(path=p,thumb=t,width=w,height=h,sha256=digest(b),thumb_sha256=digest(thumb))
            c.setdefault("sources",[])
            c.setdefault("context","")
            media[p] = b
            media[t] = thumb
    require(expected=={p for p in folder.rglob("*") if p.suffix.lower()==".png"},
            "the story folder must contain exactly the numbered PNGs in the record")
    return s,media


def publish(site, add=None, check_links=False, *, registry_dir=None):
    """Validate originals, then add only new files. Replace catalog.json last."""
    site = Path(site).resolve()
    root = site/"stories"
    require(root.is_dir() and root.resolve()==root, "expected the site's stories/ directory")
    data = registry(Path(registry_dir or site))
    path = root/"catalog.json"
    require(path.is_file() and not path.is_symlink(), "missing catalog.json")
    before = path.read_bytes()
    catalog = read_json(path)
    def read(name):
        return regular(root/name,root)
    linked = check(catalog,data,read,check_links and not add)
    for directory in ["graphics","thumbs","covers"]:
        for item in (root/directory).rglob("*"):
            require(not item.is_symlink(),f"symlink in public artwork directory {item}")
            if item.is_file():
                require(item.relative_to(root).as_posix() in linked, f"unreferenced media file {item}")
    if not add:
        return catalog
    s, incoming = ingest(Path(add).resolve(),data[0])
    catalog["stories"].insert(0,s)
    catalog["season"],catalog["week"] = max((r["season"],r["week"]) for r in catalog["stories"])
    check(catalog,data,lambda name: incoming[name] if name in incoming else read(name),check_links)
    created = []
    with tempfile.TemporaryDirectory(prefix=".story-",dir=root.parent) as temp:
        staged = Path(temp)/"catalog.json"
        staged.write_text(json.dumps(catalog,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
        require(read_json(staged)==catalog,"could not verify staged catalog")
        try:
            for name,blob in incoming.items():
                dest = root/name
                require(dest.resolve()==dest,f"unsafe path {name}")
                dest.parent.mkdir(parents=True,exist_ok=True)
                with dest.open("xb") as out:
                    created.append(dest)
                    out.write(blob)
                require(read(name)==blob,f"readback error for {dest}")
            require(path.read_bytes()==before,"catalog changed during import")
            os.replace(staged,path)
        except BaseException:
            for f in created:
                f.unlink(missing_ok=True)
            raise
    return catalog


def validate(site, check_links=False, *, registry_dir=None):
    return publish(site, check_links=check_links,registry_dir=registry_dir)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("site",type=Path,help="The NFL V17 publication tree")
    action = ap.add_mutually_exclusive_group()
    action.add_argument("--archive-season",type=int,help="Save the retiring schedule links before a season rollover")
    action.add_argument("--add",type=Path,metavar="story.json",help="Validate and append a new story before rebuilding")
    ap.add_argument("--check-links",action="store_true",help="Also check third-party public HTTPS source availability")
    args = ap.parse_args()
    try:
        if args.archive_season is not None:
            print(archive_fixtures(args.site,args.archive_season))
            raise SystemExit(0)
        book = publish(args.site,args.add,args.check_links)
    except (ValueError,KeyError,OSError,subprocess.SubprocessError) as e:
        ap.error(str(e))
    print(f"{len(book['stories'])} NFL stories validated")
