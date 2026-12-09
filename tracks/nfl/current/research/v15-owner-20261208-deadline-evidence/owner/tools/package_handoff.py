"""Export the signed owner, editable execution sources and linked validation for a private handoff."""
import hashlib
import json
import shutil
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

work=Path(__file__).resolve().parents[2]
out=work/'delivery'
release=work/'owner/release'
manifest=json.loads((release/'release-manifest.json').read_bytes())
archive=work/'owner/superseded-handoffs'
for old in [*out.glob('NFL_V15_FULL_OWNER_*.pyz'),*out.glob('launch-nfl-owner-*.sh')]:
    if old.name not in (manifest['name'],manifest['launcher']):
        archive.mkdir(exist_ok=True)
        old.replace(archive/old.name)
for name in (manifest['name'],manifest['launcher'],'release-manifest.json'):
    shutil.copyfile(release/name,out/name)
assert hashlib.sha256((out/manifest['name']).read_bytes()).hexdigest()==manifest['sha256']
with ZipFile(out/'execution-source.zip','w',ZIP_DEFLATED,compresslevel=8) as code, ZipFile(out/manifest['name']) as program:
    for n in sorted(program.namelist()):
        if n.endswith('.py') and not n.startswith('data/'):code.writestr('owner/'+n,program.read(n))
    for p in sorted((work/'owner/frozen/scripts').glob('*.py')):code.write(p,'research/'+p.name)
    for base,folder in [(work/'owner/tools','release'),(work/'quotes','historical-acquisition'),(work/'boards','current-board')]:
        for p in sorted(base.glob('*.py')):
            if p.name in ('prepare_issue.py','decode.py') and folder=='current-board':continue
            code.write(p,folder+'/'+p.name)
    code.write(out/manifest['launcher'],manifest['launcher'])
for name in ('expected.json','checks/final-progress-test.json','checks/latest-production-final-progress.json','checks/score-error-counterfactual.json','checks/forecast-issue-custody-test.json','checks/forward-continuity.json','checks/decision-recount.json'):
    src=work/'owner'/name;shutil.copyfile(src,out/src.name)
for name in ('champion-picks.csv','champion-receipt.json','current-team-winner-picks.csv','current-team-winner-receipt.json'):
    shutil.copyfile(work/'boards/issued'/name,out/name)
for name in ('pre-fit-saved-repricing.json','pre-fit-saved-repricing.csv'):
    shutil.copyfile(work/'quotes/repriced'/name,out/name)
for name in ('paid-window-delta.json','archived-native-delta.json','n198-audit.json'):
    if (work/'owner/frozen/quotes'/name).is_file():
        shutil.copyfile(work/'owner/frozen/quotes'/name,out/name)
with ZipFile(out/'validation.zip','w',ZIP_DEFLATED,compresslevel=3) as evidence:
    for p in sorted((work/'owner/reference').iterdir()):
        if p.suffix in ('.csv','.json','.gz','.md'):evidence.write(p,p.name)
    for p in sorted((work/'base/release/research').glob('*')):
        if p.is_file():evidence.write(p,'previous-checkpoint/cross-sport/'+p.name)
    with ZipFile(work/'quotes/production.zip') as z:
        for n in z.namelist():
            if n.startswith(('public/strict-forward','public/transfer-','public/asof-transfer-','public/leader-forward-validation','public/season-census/','public/weekly-validation','public/forward-commitments','public/paired-review/comparison','public/projection-sources/original-forecast-roles')):evidence.writestr('signed-production/'+n,z.read(n))
latest_board=work/'boards/published/latest-available-picks.csv'
if latest_board.is_file():
    shutil.copyfile(latest_board,out/latest_board.name)
if __name__=='__main__' and (out/'qualification.json').is_file() and (out/'offline-proof.json').is_file() and (out/'dashboard.zip').is_file() and (out/'README.md').is_file():
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in out.iterdir() if p.is_file() and p.name!='SHA256.json'}
    (out/'SHA256.json').write_text(json.dumps(hashes,sort_keys=True,indent=2)+'\n')
    archive=work.parent/('NFL_2026_Deadline_Validation_and_Owner_'+manifest['sha256'][:12]+'.zip')
    with ZipFile(archive,'w',ZIP_DEFLATED,compresslevel=1) as z:
        for p in sorted(out.iterdir()):
            if p.is_file():z.write(p,p.name)
    with ZipFile(archive) as z:
        assert json.loads(z.read('SHA256.json'))=={n:hashlib.sha256(z.read(n)).hexdigest() for n in sorted(z.namelist()) if n!='SHA256.json'}
    print(archive,archive.stat().st_size,hashlib.sha256(archive.read_bytes()).hexdigest())
