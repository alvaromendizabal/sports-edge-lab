"""Replay the NFL joint score study from the signed owner and verified public return."""
import argparse,json,sys,zipfile
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
for arg in ('owner','public','out'):p.add_argument('--'+arg,type=Path,required=True)
args=p.parse_args()
sys.path[:0]=[str(Path(__file__).resolve().parent),str(args.owner.resolve())]
from joint_score_menu import run
class Bundle:
    def read(self,name):return archive.read('data/'+name)
    def data(self,name):return json.loads(self.read(name))
with zipfile.ZipFile(args.owner) as archive:
    print(json.dumps(run(args.public,Bundle(),args.out),indent=2))
