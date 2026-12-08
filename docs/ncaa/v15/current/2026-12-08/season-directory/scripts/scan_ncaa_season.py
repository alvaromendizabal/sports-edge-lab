"""Fetch both NCAA Division I scoreboards and keep the original clock and digest for every date."""
import argparse
import concurrent.futures
import datetime as dt
import gzip
import hashlib
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

QUERY = "7287cda610a9326931931080cb3a604828febe6fe3c9016a7e4a36db99efdb7c"
EAST = ZoneInfo("America/New_York")


def status(raw):
    value = str(raw or "").casefold().strip().removeprefix("status_")
    if value in {"f","final","post","completed","forfeit"} or value.startswith("final/"):
        return "completed"
    for word, result in (("cancel","canceled"),("postpon","postponed"),("suspend","suspended"),("delay","delayed")):
        if word in value:
            return result
    if value in {"p","pre","scheduled"}:
        return "upcoming"
    if value in {"i","in","live","in_progress","halftime","end_period"}:
        return "in_progress"
    return "unknown"


def page_url(division, day):
    variables = {"sportCode":{"ncaam":"MBB","ncaaw":"WBB"}[division], "division":1,
                 "seasonYear":day.year if day.month>=7 else day.year-1,"contestDate":day.strftime("%Y/%m/%d")}
    data = {"extensions":{"persistedQuery":{"version":1,"sha256Hash":QUERY}},"variables":variables}
    return "https://sdataprod.ncaa.com/?" + urllib.parse.urlencode(
        {k:json.dumps(v,separators=(",",":"),sort_keys=True) for k,v in data.items()})


def normalize(division, day, contests):
    rows = []
    for contest in contests:
        if contest.get('sportUrl') and contest['sportUrl']!={'ncaam':'basketball-men','ncaaw':'basketball-women'}[division]:
            raise ValueError('NCAA scoreboard returned a different competition')
        state = status(contest.get('statusCodeDisplay') or contest.get('gameState'))
        teams = {}
        for side, home in (("away", False), ("home", True)):
            choices = [t for t in contest.get('teams',[]) if t.get('isHome') is home]
            team = choices[0] if len(choices)==1 else {}
            token, score = team.get("seoname"), team.get("score")
            teams[side] = {"label":team.get("nameShort"),"id":f"{division}:ncaa:team:seoname:{token}" if token else None,
                           "score":int(score) if state=='completed' and str(score).isdigit() else None}
        tip = None
        if contest.get('hasStartTime') is True and contest.get('tba') is False and isinstance(contest.get('startTimeEpoch'),int) and len(str(contest['startTimeEpoch']))==10:
            t = dt.datetime.fromtimestamp(contest["startTimeEpoch"],dt.timezone.utc)
            if t.astimezone(EAST).date()==day:
                tip = t.isoformat().replace("+00:00","Z")
        contest_id = contest.get("contestId")
        rows.append({"id": f"{division}:ncaa:contest:{contest_id}" if contest_id else None,
                     "teams":teams,"tip":tip,"status":state})
    return rows


def acquire(division, day, output, reuse):
    prefix = division+"-"+day.isoformat()
    raw_path, rows_path = output/(prefix+".json.gz"), output/(prefix+"-rows.json")
    if reuse and raw_path.is_file() and rows_path.is_file():
        previous = json.loads(rows_path.read_bytes())
        if hashlib.sha256(gzip.decompress(raw_path.read_bytes())).hexdigest()==previous["sha256"]:
            return
    url = page_url(division,day)
    for attempt in range(4):
        try:
            request = urllib.request.Request(url,headers={"Accept":"application/json","User-Agent":"Sports Edge Lab NCAA date census"})
            with urllib.request.urlopen(request,timeout=30) as response:
                raw = response.read()
                observed = dt.datetime.now(dt.timezone.utc).isoformat()
                http_date = response.headers.get("Date")
            payload = json.loads(raw)
            if payload.get("errors") or not isinstance(payload["data"]["contests"],list):
                raise ValueError(f"Missing NCAA contests on {division} {day}")
            break
        except (OSError,ValueError,KeyError):
            if attempt==3:
                raise
            time.sleep(1.4*(attempt+1))
    result = {"league":division,"day":day.isoformat(),"url":url,"source_http_date":http_date,"observed_at":observed,
              "sha256":hashlib.sha256(raw).hexdigest(),"rows":normalize(division,day,payload["data"]["contests"])}
    raw_path.write_bytes(gzip.compress(raw,mtime=0))
    rows_path.write_text(json.dumps(result))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start",type=dt.date.fromisoformat,default=dt.date(2026,10,7))
    parser.add_argument("--end",type=dt.date.fromisoformat,default=dt.date(2027,4,20))
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--workers",type=int,default=8)
    parser.add_argument("--resume",action="store_true",help="Reuse paired, digest-verified pages already in this capture directory")
    args = parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    dates = [args.start+dt.timedelta(days=i) for i in range(1+(args.end-args.start).days)]
    jobs = [(league,day,args.out,args.resume) for day in dates for league in ("ncaam","ncaaw")]
    with concurrent.futures.ThreadPoolExecutor(args.workers) as pool:
        results = [pool.submit(acquire,*job) for job in jobs]
        for index, future in enumerate(concurrent.futures.as_completed(results),1):
            future.result()
            if index%20==0 or index==len(jobs):
                print(f"Official date pages {index}/{len(jobs)}",flush=True)

if __name__=="__main__":
    main()
