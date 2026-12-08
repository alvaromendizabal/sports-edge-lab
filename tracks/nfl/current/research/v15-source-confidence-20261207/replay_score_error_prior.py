"""Reproduce the registered NFL source-confidence study from the owner archive and return."""
import argparse,json,sys,zipfile
from pathlib import Path
parser=argparse.ArgumentParser(description=__doc__)
for name in ("owner","public","output"):parser.add_argument("--"+name,type=Path,required=True)
a=parser.parse_args()
sys.path.insert(0,str(a.owner.resolve()));sys.path.insert(0,str(Path(__file__).resolve().parent))
from score_error_prior import run
class Bundle:
    def read(self,name):return z.read("data/"+name)
    def data(self,name):return json.loads(self.read(name))
with zipfile.ZipFile(a.owner) as z:
    print(json.dumps(run(a.public,Bundle(),a.output),indent=2))
