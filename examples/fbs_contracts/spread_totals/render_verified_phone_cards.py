"""Render accurate phone graphics from the reviewed public JSON, never raw feeds."""
from __future__ import annotations
import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import textwrap
from zoneinfo import ZoneInfo

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

from build_verified_return_board import validate

BG, PANEL, INK, MUTED, MINT, AMBER, LINE = "#08111f", "#111e30", "#f1f6fb", "#b5c5d6", "#a1ebcb", "#ffd18b", "#2a3b50"
WIDTH, HEIGHT, DPI = 1290, 2796, 200

def wrap(text, width=49):
    return "\n".join(textwrap.wrap(text, width=width, break_long_words=False, break_on_hyphens=False))

def label(fig, y, text, size=13, color=INK, weight="normal", x=.065, width=None):
    if width:
        text = wrap(text, width)
    fig.text(x, y, text, ha="left", va="top", size=size, color=color, weight=weight,
             fontfamily="DejaVu Sans", linespacing=1.4)

def background(title, subtitle, page):
    fig = plt.figure(figsize=(WIDTH / DPI, HEIGHT / DPI), dpi=DPI, facecolor=BG)
    label(fig, .96, "SPORTS EDGE LAB  /  FBS", 11, MINT, "bold")
    label(fig, .925, title, 28, INK, "bold", width=22)
    label(fig, .838, subtitle, 12, MUTED, width=49)
    label(fig, .053, "V124 · NOV 30 · 2:21 PM PST / 22:21 UTC", 10, MINT, "bold")
    label(fig, .032, f"Dated research snapshot · {page}", 9, MUTED)
    return fig

def box(fig, y, height, color=PANEL):
    fig.add_artist(FancyBboxPatch((.055,y-height),.89,height,boxstyle="round,pad=0.008,rounding_size=.012",
                                facecolor=color,edgecolor=LINE,linewidth=.8,transform=fig.transFigure,zorder=0))

def save(fig, output, name, title, alt):
    path = output / name
    fig.savefig(path, dpi=DPI, facecolor=BG)
    plt.close(fig)
    raw = path.read_bytes()
    return {"file": "graphics/"+name, "title": title, "alt": alt, "width": WIDTH, "height": HEIGHT,
            "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw)}

def pct(value):
    return f"{100*value:.1f}%" if value is not None else "unavailable"

def render(data, output):
    validate(data)
    output.mkdir(parents=True, exist_ok=True)
    pages = []
    models = {m["alias"]: m for m in data["models"]}
    fig=background("Current spreads:\nwithheld.","Read-only audit · Nov 30, 3:23 PM PST (23:23 UTC). Historical accuracy is unchanged.","current forecast audit")
    for text in fig.texts:
        if text.get_text().startswith("V124 ·"):
            text.set_text("AUDIT · NOV 30 · 3:23 PM PST / 23:23 UTC")
    label(fig,.75,"0 ranked spread probabilities",21,AMBER,"bold",width=32)
    label(fig,.688,"274 spread alternatives withheld. All nine previously qualified primary spreads are affected; the remaining game already had an input fallback.",12,MUTED,width=49)
    box(fig,.564,.188)
    label(fig,.542,"Fresh timing, unfamiliar inputs",18,INK,"bold",width=32)
    label(fig,.48,"All 10 saved margin distributions were reproduced exactly. Quote ages lie far outside the archived cadence seen during training.",12,MUTED,width=49)
    label(fig,.342,"10.1–21.9 points",27,MINT,"bold")
    label(fig,.295,"Age-only diagnostic shifts in raw margin. These are not replacement forecasts and are not used for model selection.",12,MUTED,width=49)
    label(fig,.212,"431 / 772 historical spread result",16,INK,"bold",width=37)
    label(fig,.165,"55.83% remains the exposed-2026 result. Current winner probabilities are also withheld. The 190 remaining total probabilities pass contract checks; their early horizon is unvalidated.",11,AMBER,width=51)
    label(fig,.09,"Zero new fits or published owner predictions.",11,MUTED)
    pages.append(save(fig,output,"fbs_v124_verified_timing_audit.png","Current spread probabilities withheld","The November 30 3:23 PM PST audit withholds 274 current spread probabilities and all nine previously qualified primary spreads. Ten saved margin distributions exactly reproduced; changing quote ages diagnostically shifts raw margins 10.1 to 21.9 points. No replacement forecast; historical 431 of 772 unchanged."))
    preparation=data["source_preparation"]
    fig=background("Source coverage\nexpanded.","Later V125 preparation · Nov 30, 3:04 PM PST (23:04 UTC). Source retrieval only: zero fits, scoring or model selection.","preparation / sources")
    for text in fig.texts:
        if text.get_text().startswith("V124 ·"):
            text.set_text("V125 PREP · NOV 30 · 3:04 PM PST / 23:04 UTC")
    label(fig,.752,"2,698 / 2,756",29,MINT,"bold")
    label(fig,.704,"97.90% reconstructed weather coverage",13,INK,"bold")
    ax=fig.add_axes([.17,.54,.69,.115],facecolor=BG)
    ax.barh([1,0],[100,100],color=LINE,height=.34)
    ax.barh([1,0],[100*923/2756,100*2698/2756],color=[MUTED,MINT],height=.34)
    ax.set_xlim(0,100);ax.set_xticks([]);ax.set_yticks([1,0],["V124\nreturn","Later\nsource run"],color=INK,fontsize=11)
    for spine in ax.spines.values():spine.set_visible(False)
    ax.tick_params(length=0,pad=8)
    label(fig,.512,"2024: 897/920 · 2025: 912/934 · 2026: 889/902",11,MUTED,width=50)
    label(fig,.474,"Later archive retrieval keeps its actual clocks. Original pregame possession remains unproved.",11,MUTED,width=51)
    box(fig,.39,.174)
    label(fig,.369,"10 / 11 upcoming advisories",18,MINT,"bold")
    label(fig,.325,"Extended weather outlooks are descriptive. They are not fitted T60 features or substitutes for the model’s weather representation.",12,MUTED,width=49)
    label(fig,.193,"Availability: 39 games in 2025",16,INK,"bold")
    label(fig,.157,"T60 qualifies at least one side; 36 games qualify both. Zero 2026 games qualify. Availability selection remains blocked. The V124 forecasts and fitted models are unchanged.",11,AMBER,width=50)
    pages.append(save(fig,output,"fbs_v124_verified_source_progress.png","Later preparation: source coverage expanded","November 30 at 23:04 UTC: reconstructed weather improves from 923 to 2698 of 2756 games. Ten of eleven upcoming extended advisories. Availability qualifies 39 games in 2025 at T60 but zero in 2026. No new fits or forecasts."))
    fig = background("What the evidence\nsupports.", "Exposed 2026 selection · sportsbook thresholds. These are not historical Kalshi results.", "1 / research")
    ax = fig.add_axes([.15,.56,.72,.17],facecolor=BG)
    for y,alias,color in [(1,"M01",MINT),(0,"M06",AMBER)]:
        m=models[alias];p=m["metrics"]["accuracy"]*100;lo,hi=[x*100 for x in m["accuracy_interval"]["percentile_95_interval"]]
        ax.errorbar(p,y,xerr=[[p-lo],[hi-p]],fmt="o",color=color,markersize=8,capsize=6,linewidth=2)
        ax.text(p,y+.21,f"{p:.2f}% · {m['metrics']['correct']}/{m['metrics']['settled_games']}",color=color,ha="center",fontsize=12,weight="bold")
    ax.axvline(50,color=LINE,lw=1.5);ax.axvline(70,color=MUTED,lw=1,ls="--")
    ax.set_xlim(45,73);ax.set_ylim(-.55,1.55);ax.set_yticks([0,1],["Totals","Spread"],color=INK,fontsize=12)
    ax.set_xticks([45,50,55,60,65,70],["45%","50%","55%","60%","65%","70%"],color=MUTED,fontsize=9)
    for s in ax.spines.values():s.set_visible(False)
    ax.tick_params(length=0,pad=8)
    label(fig,.535,"70% is the target, not an achieved result.",13,AMBER,"bold",width=44)
    box(fig,.485,.175)
    label(fig,.462,"+4 correct on identical rows",19,MINT,"bold")
    label(fig,.42,"416 vs 412 / 782 settled totals",15,INK,"bold")
    label(fig,.385,"174 improved decisions · 170 regressed",12,MUTED)
    label(fig,.353,"95% difference interval: −6.02 to +7.45 pp",12,AMBER)
    label(fig,.27,"Uncertainty, honestly stated",16,INK,"bold")
    label(fig,.232,"10,000 resamples of 14 week clusters. Intervals are conditional on already selected models; they are not corrected for the 261-candidate search. Future improvement is unproved.",12,MUTED,width=49)
    label(fig,.132,"782 primary sportsbook games. Spread excludes 10 push refunds; 772 settled. All 891 completed games remain in the point-forecast population.",11,MUTED,width=51)
    pages.append(save(fig,output,"fbs_v124_verified_evidence.png","Evidence and uncertainty","Spread 431 of 772, 55.83 percent. Totals 416 of 782, 53.20 percent. Four additional correct totals on identical rows; conditional difference interval includes zero."))

    fig=background("Completed work.\nUnfinished work.","The return is verified. The science campaign is partial, with valid completed work preserved.","2 / execution")
    for y,value,title,body in [(.755,"2 + 4","New fits + calibration components","77 fit states reused. Zero failed model fits. Reused work is not counted as newly fitted."),(.57,"0 / 72","Weather jobs dispatched","A stale source-admission guard refused the registered branch before fitting. No weather effect was evaluated by that branch."),(.37,"13 → 53","Stage numbers identify branches","Stages 14–51 were deferred by the priority route. A larger stage number does not mean every earlier branch completed.")]:
        box(fig,y,.164);label(fig,y-.018,value,26,MINT,"bold");label(fig,y-.068,title,13,INK,"bold");label(fig,y-.1,body,11,MUTED,width=53)
    label(fig,.16,"22.91 minutes · estimated host compute $0.327",12,INK,"bold",width=46)
    label(fig,.118,"This is an invocation estimate, not a cloud invoice. A prepared V125 replacement is not a new scientific result.",11,MUTED,width=51)
    pages.append(save(fig,output,"fbs_v124_verified_run.png","Completed and unfinished work","Verified partial V124 return: two new base fits, four calibration components, 77 reused fit states, zero of 72 weather jobs dispatched, and deferred intermediate stages."))

    fig=background("Weather and\navailability gaps.","Source coverage must be measured before a missing feature can be judged unhelpful.","3 / sources")
    label(fig,.755,"923 / 2,756",29,MINT,"bold");label(fig,.708,"Reconstructed weather rows · 33.49%",13,INK,"bold")
    ax=fig.add_axes([.13,.52,.75,.145],facecolor=BG)
    for i,r in enumerate(reversed(data["coverage"]["weather"])):
        ax.barh(i,100,color=LINE,height=.38);ax.barh(i,100*r["weather_forecast_available"]/r["full_manifest_games"],color=MINT,height=.38)
        ax.text(101,i,f"{r['weather_forecast_available']}/{r['full_manifest_games']}",color=INK,fontsize=10,va="center")
    ax.set_xlim(0,124);ax.set_yticks([0,1,2],["2026","2025","2024"],color=MUTED,fontsize=11);ax.set_xticks([])
    for s in ax.spines.values():s.set_visible(False)
    ax.tick_params(length=0)
    label(fig,.494,"Later archive retrieval; original pregame possession unproved. Six-hour release-lag assumption. Structural venue is not actual roof position.",11,MUTED,width=51)
    box(fig,.382,.19);label(fig,.36,"0 eligible availability rows",20,AMBER,"bold",width=32)
    label(fig,.3,"No current or historical qualified player-availability cohort. Missing reports remain unknown; they do not mean healthy players.",12,MUTED,width=48)
    label(fig,.166,"Every selected model currently has zero weather-value and zero player-availability inputs. All 11 upcoming games lack qualified weather in this V124 snapshot.",12,AMBER,width=48)
    pages.append(save(fig,output,"fbs_v124_verified_sources.png","V124 return source gaps, before later expansion","At the V124 return cutoff, weather reconstruction covers 923 of 2756 games and availability has no qualified rows. Later source preparation is reported separately. Selected V124 models have zero weather-value and availability features."))

    fig=background("Different roles.\nDifferent models.","Five fitted states, six saved variants and twelve objective roles. Feature counts include missingness inputs.","4 / model roles")
    rows=[("M01","Spread accuracy + probabilities"),("M02","Margin point error + CRPS"),("M03","Totals probabilities"),("M04","Totals CRPS"),("M05","Totals point error"),("M06","Totals side accuracy")]
    y=.765
    for alias,title in rows:
        m=models[alias];box(fig,y,.093);label(fig,y-.014,alias+" · "+m["family"].replace("_"," "),12,MINT,"bold")
        label(fig,y-.041,title,12,INK,"bold");label(fig,y-.067,f"{m['retained_values']:,} retained values + {m['missingness_indicators']:,} missingness inputs",10,MUTED);y-=.108
    label(fig,.105,"M04 / M05 share one fit. M06 is market-free. Current M01 spread probabilities are withheld for quote timing. M03 totals remain early-horizon research.",10.5,AMBER,width=53)
    pages.append(save(fig,output,"fbs_v124_verified_models.png","Selected model roles","Six selected variants: TensorFlow spread probabilities, Extra Trees point and total-probability models, and linear opponent-network totals accuracy. No selected weather or injury inputs."))

    upcoming=[g for g in data["games"] if not g["completed"]]
    primary={(c["game_id"],c["target"]):c for c in data["contracts"] if c["primary"]}
    for page_index in range(0,len(upcoming),3):
        chosen=upcoming[page_index:page_index+3]
        fig=background("Early game\noutlooks.","Inputs: Nov 30, 2:13 PM PST (22:13 UTC). Current winner and spread probabilities withheld. Horizon unvalidated.",f"games {page_index+1}–{page_index+len(chosen)} / 11")
        y=.76
        for g in chosen:
            box(fig,y,.192)
            kickoff=datetime.fromisoformat(g["kickoff_utc"].replace("Z","+00:00")).astimezone(ZoneInfo("America/Los_Angeles")).strftime("%a %b %-d · %-I:%M %p %Z")
            label(fig,y-.012,kickoff,10,MUTED)
            title=g["away"]+" at "+g["home"]
            label(fig,y-.036,title,13,INK,"bold",width=44)
            extra=.015 if len(title)>44 else 0
            label(fig,y-.067-extra,f"Point: {g['named_point_favorite']} by {abs(g['home_minus_away_margin']):.1f} · Total {g['expected_total']:.1f}",11,MINT,"bold",width=52)
            label(fig,y-.092-extra,"Winner probability: withheld",11,AMBER,width=52)
            for offset,target in enumerate(["margin","total"]):
                c=primary.get((g["game_id"],target))
                if c:
                    subject="Total" if target=="total" else g[c["team_side"]]
                    operator={"GT":">","GE":"≥","LT":"<","LE":"≤"}[c["operator"]]
                    choice=c["chosen_side"]+" "+pct(c["chosen_probability"])+" (research)" if c["qualified_probability"] else "withheld" if c.get("probability_publication_status")=="WITHHELD_QUOTE_TIMING_EXTRAPOLATION_UNVALIDATED" else "unavailable"
                    text=f"Kalshi {subject} {operator} {c['strike']}: {choice}"
                else:
                    text="Kalshi "+("spread" if target=="margin" else "total")+": unavailable"
                label(fig,y-.12-extra-offset*.022,text,10,MUTED,width=56)
            warnings=[]
            if g["quote_timing_extrapolation_status"]=="QUOTE_TIMING_EXTRAPOLATION_UNVALIDATED":warnings.append("Quote-timing extrapolation unvalidated")
            if g["market_fallback"]:warnings.append("Missing-market prior fallback")
            if warnings:label(fig,y-.166-extra," · ".join(warnings),10,AMBER,width=55)
            y-=.212
        label(fig,.105,"Early horizon unvalidated. Spread and winner probabilities withheld. Point forecasts and research totals remain. No live-price or return claim.",10.5,AMBER,width=53)
        pages.append(save(fig,output,f"fbs_v124_verified_games_{page_index//3+1:02d}.png",f"Upcoming games {page_index+1}–{page_index+len(chosen)}", "Dated early point forecasts for "+", ".join(g['away']+" at "+g['home'] for g in chosen)+". Winner and spread probabilities withheld; remaining totals are research comparisons with an unvalidated early horizon."))
    return pages

def main():
    parser=argparse.ArgumentParser();parser.add_argument("--data",required=True,type=Path);parser.add_argument("--output",required=True,type=Path);args=parser.parse_args()
    data=json.loads(args.data.read_text());data["graphics"]=render(data,args.output)
    args.data.write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps({"status":"PASS","phone_graphics":len(data["graphics"]),"width":WIDTH,"height":HEIGHT}))

if __name__=="__main__":main()
