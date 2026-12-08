"""Attach original forecast issue clocks to saved and newly computed horizon forecasts."""
import hashlib,json
from pathlib import Path
from cutoff_rank import clock,iso,issue_key,read_csv,save


def bind(root,output,as_of,issued_at):
    receipt_path=output/'cutoffs-verification.json'
    receipt=json.loads(receipt_path.read_bytes())
    for name in ('cutoffs-future.csv','team-yes-future.csv'):
        p=output/name
        if not p.is_file():continue
        old=root/'previous'/name;original={}
        if old.is_file():
            for row in read_csv(old):
                if row['issue_utc']:
                    k=issue_key(row);t=clock(row['issue_utc'])
                    original[k]=min(t,original.get(k,t))
        rows=read_csv(p)
        for row in rows:
            t=clock(row['issue_utc'])
            if t==clock(as_of):t=clock(issued_at)
            t=min(t,original.get(issue_key(row),t))
            if clock(row['quote_utc'])>t:raise ValueError('Issue precedes its selected quote')
            row.update(issue_utc=iso(t),issued_by_target=t<=clock(row['target_utc']))
        save(p,rows);receipt['outputs'][name]=hashlib.sha256(p.read_bytes()).hexdigest()
    receipt['new_forecast_issue_utc']=issued_at
    receipt_path.write_text(json.dumps(receipt,indent=2)+'\n')
