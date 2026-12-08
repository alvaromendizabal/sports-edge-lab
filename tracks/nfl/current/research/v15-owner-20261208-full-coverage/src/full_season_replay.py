"""Rebuild all-game and new frontier evaluations inside the authenticated NFL owner."""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase',choices=('coverage_books','complete_models','frontier_trials'))
    for key in ('root','quotes','ledger','output','decisions','live','fixtures'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--as-of',required=True)
    a=parser.parse_args()
    scripts=a.root/'scripts'
    def count(name,done,total):
        print('NFL_PROGRESS '+json.dumps(dict(name=name,done=done,total=total)),flush=True)
    if a.phase=='coverage_books':
        from closest_books import collect
        full=a.root/'quotes';frames=[a.quotes/'frames'] if (a.quotes/'frames').is_dir() else []
        count('Select authenticated native pairs across four kickoff deadlines',0,4)
        collect(full,a.ledger,a.decisions,a.output,frames,[a.quotes])
        count('Select authenticated native pairs across four kickoff deadlines',4,4)
        from closest_team_books import run
        run(full,a.quotes,a.output,a.root/'assets.json.gz',a.ledger,frames)
    elif a.phase=='complete_models':
        from closest_models import run
        for strategy in ('ontime-first','nearest'):
            run(a.output,a.root/'assets.json.gz',a.root/'ranking-input.json.gz',a.ledger,a.output,strategy)
    else:
        from datetime import datetime,timezone
        rules=json.loads((a.root/'configuration.json').read_bytes())
        fixed=a.quotes.resolve()==(a.root/'quotes').resolve()
        issue=rules['release_issued_at_utc'] if fixed else datetime.now(timezone.utc).isoformat()
        subprocess.run([sys.executable,'-u',str(scripts/'frontier.py'),'--base-code',str(scripts),
                        '--previous',str(a.root/'previous'),'--assets',str(a.root/'assets.json.gz'),
                        '--ranking',str(a.root/'ranking-input.json.gz'),'--ledger',str(a.ledger),
                        '--quotes-dir',str(a.quotes),'--fixtures',str(a.fixtures),'--live',str(a.live),
                        '--nearest',str(a.output/'nearest-coverage.csv'),'--output',str(a.output),
                        '--as-of',a.as_of,'--issued-at',issue],check=True)
        from issued_scores import bind
        bind(a.root,a.output,a.as_of,issue)
        from combined_review import combine
        combine(a.output)


if __name__=='__main__':
    main()
