import argparse
import json
import sys
import zipfile
from pathlib import Path

p=argparse.ArgumentParser(description="Reproduce the NFL weekly expert validation.")
p.add_argument("--study",choices=["weights","calibration"],default="weights")
p.add_argument("--owner",required=True,type=Path)
p.add_argument("--public-data",required=True,type=Path)
p.add_argument("--output",required=True,type=Path)
a=p.parse_args()
sys.path.insert(0,str(a.owner.resolve()))
sys.path.insert(0,str(Path(__file__).resolve().parent))
if a.study == "weights":
    from weekly_experts import run
else:
    from weekly_probability import run

class Bundle:
    def data(self,key):
        return json.loads(self.read(key))

    def read(self,key):
        return archive.read("data/"+key)

with zipfile.ZipFile(a.owner) as archive:
    print(json.dumps(run(a.public_data,Bundle(),a.output),indent=2))
