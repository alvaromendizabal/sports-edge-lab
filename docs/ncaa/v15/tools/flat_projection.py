"""Project an issued NCAA owner week into the flat schema used by the shared owner."""
import argparse
import csv
from pathlib import Path

MARKETS = ('winner', 'spread', 'total')
BASIS = {'provider_observed': 'latest pregame provider quote',
         'last_known': 'last known pregame issue',
         'original_pregame_issue': 'original pregame issue'}
META = {'final_away':'away_final', 'final_home':'home_final', 'board_as_of':'as_of_utc',
        'forecast_time':'pregame_forecast_issued_at','forecast_route':'point_forecast_policy',
        'home_margin':'predicted_home_margin','projected_total':'predicted_total'}
QUOTE = {'pick':'model_pick','gross':'provider_gross','issue_utc':'side_issued_at',
         'quote_utc':'quote_observed_at','received_utc':'quote_received_at','probability':'side_probability',
         'gap':'refresh_issue','current_gap':'refresh_issue','observed_pairs':'quote_menu_observed_pairs',
         'supersedes_issue_utc':'prior_side_issued_at'}

def project(week, previous, output):
    with previous.open(newline='') as source:
        old = csv.DictReader(source)
        fields = list(old.fieldnames)
        previous_rows = {r['game_id']:r for r in old}
    with week.open(newline='') as source:
        current = list(csv.DictReader(source))
    rendered = []
    for row in current:
        base = {key:row.get(key,'') for key in ('game_id','league','away','home','date_pacific',
                                                'scheduled_start','cutoff_utc','cutoff_pacific','status')}
        base.update({dst:row.get(src,'') for dst,src in META.items()})
        prior = previous_rows.get(row['game_id'], {})
        if prior and (row['home'],row['away'],row['scheduled_start']) != (prior['home'],prior['away'],prior['scheduled_start']):
            prior = {}
        for market in MARKETS:
            src = 'pregame_'+market+'_'
            dst = market+'_'
            for public, signed in QUOTE.items():
                base[dst+public] = row.get(src+signed,'')
            for name in ('source_sha256','provider_contract_id','ticker','yes_gross','no_gross',
                         'source_market','identity_class','native_order_side','native_order_for_yes_label',
                         'native_order_for_no_label','lower_gross','yes_label','no_label','threshold'):
                base[dst+name] = row.get(src+name,'')
            base[dst+'basis'] = BASIS.get(row.get(src+'state'),'')
            for name in ('quote_utc','issue_utc','ticker','provider_contract_id','gross','pick'):
                if (base.get(dst+name) or '') != (prior.get(dst+name) or ''):break
            else:
                for name in ('source_sha256','original_archive_sha256','original_issue_member_sha256',
                             'archived_price_refetched_at','shorter_side'):
                    if prior.get(dst+name) and not base.get(dst+name):base[dst+name]=prior[dst+name]
            if market=='winner' and not base[dst+'pick']:
                base[dst+'pick']=row.get(src+'pick') or row.get('winner_score_projection_pick','')
                base[dst+'issue_utc']=row.get('pregame_forecast_issued_at') or row.get('winner_score_projection_side_issue_clock','')
                base[dst+'basis']='score projection without verified price'
        base['latest_market_issue_utc']=max((base.get(m+'_issue_utc','') for m in MARKETS if base.get(m+'_gross')),default='')
        fields.extend(k for k in base if k not in fields)
        rendered.append(base)
    output.parent.mkdir(parents=True,exist_ok=True)
    with output.open('w',newline='') as target:
        writer = csv.DictWriter(target,fieldnames=fields,lineterminator='\n')
        writer.writeheader()
        writer.writerows(rendered)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for option in ('week','previous','output'):
        parser.add_argument('--'+option,type=Path,required=True)
    args=parser.parse_args()
    project(args.week,args.previous,args.output)
