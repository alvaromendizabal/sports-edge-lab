"use strict";
(() => {
 const book=window.NFL_WEEKS,db=window.NFL_SEASON, ids=new Set(db.stringFields);
 const rows=db.rows.map(a=>Object.fromEntries(db.fields.map((f,i)=>[f,ids.has(i)?db.strings[a[i]]:a[i]])));
 const markets=["winner","spread","total"], money={winner:"Winner",spread:"Spread",total:"Total"};
 const names={"T-5d":"5 days","T-1d":"1 day","T-1h":"1 hour","T-15m":"15 minutes","T-15m at/before":"At or just before 15 minutes","T-15m exact":"Exact 15 minutes","T-15m certified":"Certified exact 15 minutes"};
 const by=id=>document.getElementById(id), make=(tag,text,cls)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e;};
 const fmt=new Intl.DateTimeFormat("en-US",{timeZone:"America/Los_Angeles",month:"short",day:"numeric",hour:"numeric",minute:"2-digit",second:"2-digit",timeZoneName:"short"});
 const time=x=>x?fmt.format(new Date(x)):"No recorded clock";
 const params=new URLSearchParams(location.search);
 function previewPanel(r){
  const five=r.view==="five-day-preview",horizon=five?"Five-day":"One-day",early=new Date(r.issue)<=new Date(r.target);
  const box=make("section",undefined,"preview-ticket"),heading=make("div",undefined,"preview-heading");
  heading.append(make("b",horizon+" spread preview"),make("span",early?"Before target":"After target","pill "+(early?"green":"amber")));
  const choice=make("div",undefined,"preview-choice");choice.append(make("strong",r.pick),make("span",r.gross+"×"));
  box.append(heading,choice,make("p",horizon+" reviewed policy · "+r.validation_correct+"/"+r.validation_graded+" historical; matched control "+r.control_correct+"/"+r.validation_graded+".","small"),make("p","Issued "+time(r.issue),"preview-clock"));
  const detail=make("details");detail.append(make("summary","Preview model, source and target clocks"));const source=make("div",undefined,"sourceentry");
  for(const [label,value] of [["Model",r.model],["Quote",time(r.quote)],["Received",time(r.received)],["Quote disposition",r.quote_status],[horizon+" target",time(r.target)],["Shorter-payout control",r.control],["Estimate",(100*Number(r.probability)).toFixed(1)+"% · earlier-week conditional estimate"]])source.append(make("span",label+" · "+value));
  source.append(make("span",early?"Issued before the nominal target; not an exact-cutoff quote. Independent settled grades: 0.":"Issued after the five-day target and before kickoff. This is a later current preview, not an on-time five-day observation. Independent settled grades: 0."));detail.append(source);box.append(detail);
  if(/retained|older|prior/i.test(r.quote_status))box.append(make("p","New policy issue uses an earlier authenticated quote. "+r.quote_status,"retained-note"));return box;
 }
 function available(previous){const sel=by("horizon"),v=by("basis").value;sel.replaceChildren();Object.entries(names).filter(([k])=>v==="strict"?k!=="T-15m":!k.includes(" ")).forEach(([k,n])=>sel.add(new Option(n,k)));sel.value=Array.from(sel.options).some(o=>o.value===previous)?previous:v==="strict"?"T-15m exact":"T-15m";}
 function draw(){
  const week=Number(by("weekno").value),view=by("basis").value,h=by("horizon").value,future=by("future").value,rm=by("rank-market").value;
  const fixtures=book.schedule.filter(x=>x.week===week).sort((a,b)=>a.kickoff.localeCompare(b.kickoff));
  const history=rows.filter(r=>r.week===week&&r.view===view&&r.deadline===h),lookup=new Map(history.map(r=>[r.game+"|"+r.market,r]));
  const futureMap=new Map(book.issues.filter(r=>r.view===future).map(r=>[r.game+"|"+r.market,r]));
  const previews=new Map(book.issues.filter(r=>r.view==="one-day-preview").map(r=>[r.game,r]));
  const fivePreviews=new Map(book.issues.filter(r=>r.view==="five-day-preview").map(r=>[r.game,r]));
  const finalCount=fixtures.filter(r=>book.finals[r.game]).length;
  by("title").textContent="Week "+week;by("caption").textContent=fixtures.length+" fixtures · "+finalCount+" final · "+(fixtures.length-finalCount)+" upcoming · Pacific time";
  by("metrics").hidden=!finalCount;
  by("metrics").replaceChildren(...markets.map(m=>{const a=history.filter(r=>r.market===m&&r.correct!==null),n=a.reduce((s,r)=>s+r.correct,0),c=a.reduce((s,r)=>s+r.control_correct,0),card=make("article",undefined,"metric "+(a.length&&10*n>=7*a.length?"goal":""));card.append(make("span",money[m]),make("strong",n+"/"+a.length),make("small","Kalshi "+c+"/"+a.length));return card;}));
  by("cards").replaceChildren(...fixtures.map(f=>{
   const done=book.finals[f.game],score=book.projections[f.game],card=make("article",undefined,"wcard"),head=make("div",undefined,"cardtop");
   head.append(make("h3",f.away+" at "+f.home),make("span",done?"Final":"Scheduled","small"));card.append(head,make("div",time(f.kickoff),"small"));
   if(done)card.append(make("div","Final score · "+f.away+" "+done[0]+" – "+f.home+" "+done[1]));
   const tt=make("div",undefined,"tickets"),det=make("details");det.append(make("summary","Models, contracts and clocks"));
   for(const m of !done&&["one-day-preview","five-day-preview"].includes(future)?[]:markets){const r=(done?lookup:futureMap).get(f.game+"|"+m),tr=make("div",undefined,"ticketrow");const grade=done&&r&&r.correct!==null;
    let result=done?(grade?(r.correct?"Correct":"Miss"):"Ungraded"):(r?"Issued":"");const miss=done?r?.status:(window.NFL_PROVENANCE?.missing(f.game,m,future)||"No issued decision supplied for this view");
    tr.append(make("span",money[m],"small"),make("b",r?.pick||miss||"No verified quote"),make("span",result,grade?(r.correct?"resultgood":"resultmiss"):"small"));tt.append(tr);
    if(r){const part=make("div",undefined,"sourceentry");part.append(make("b",money[m]+" · "+(r.model||db.ranks[[view,h,m].join("|")][0][1])));
    const lines=done?[["Control",r.control||r.status],["Payouts",[r.offer_a,r.offer_b].filter(Boolean).join(" / ")],["Decision target",time(r.target)],["Quote",time(r.quote)],["Original model issue",time(r.model_issue)],["Original side issue",time(r.side_issue)]]:[["Quote",time(r.quote)],["Issued",time(r.issue)],["Nominal deadline",r.target?time(r.target):"Latest-price board"]];
    for(const [label,val] of lines)if(val)part.append(make("span",label+" · "+val));if(r.ticker)part.append(make("span",r.ticker));if(!done&&future==="latest"&&window.NFL_PROVENANCE)part.append(window.NFL_PROVENANCE.details(r));det.append(part);}
   }
   if(tt.childElementCount)card.append(tt);if(!done&&future==="latest"){const inputSummary=window.NFL_PROVENANCE?.summary(markets.map(m=>futureMap.get(f.game+"|"+m)).filter(Boolean));if(inputSummary)card.append(inputSummary);}if(det.childElementCount>1)card.append(det);
   if(!done&&["latest","one-day-preview"].includes(future)){const preview=previews.get(f.game);if(preview)card.append(previewPanel(preview));else if(future==="one-day-preview")card.append(make("p","No issued one-day preview for this fixture.","small"));}
   if(!done&&["latest","five-day-preview"].includes(future)){const preview=fivePreviews.get(f.game);if(preview)card.append(previewPanel(preview));else if(future==="five-day-preview")card.append(make("p","No issued five-day model preview for this fixture.","small"));}
   return card;
  }));
  const weekly=book.weeklyRanks||[],options=weekly.filter(r=>r.population===view&&r.deadline===h&&r.market===rm&&Number(r.week)===week);
  by("ranks").hidden=!finalCount||!options.length;
  if(options.length){const ranked=db.ranks[[view,h,rm].join("|")];by("weekly-rank").replaceChildren(...options.sort((a,b)=>+a.rank-+b.rank).map(r=>{const tr=make("tr"),td=make("td"),season=ranked[+r.rank-1];td.append(make("strong",season[1]),make("small",season[5]));tr.append(make("td",r.rank),td,make("td",r.correct+"/"+r.graded),make("td",r.control_correct+"/"+r.graded),make("td",season[2]+"/"+season[3]));return tr;}));}
  const [a,b]=by("pair").value.split(","),scope=by("contracts").value,panel=book.timing.filter(r=>r.view===view&&r.earlier===a&&r.later===b&&r.contracts===scope);
  by("comparison").replaceChildren(...panel.map(r=>{const tr=make("tr");for(const v of [money[r.market],r.paired,r.early_correct+"/"+r.paired,r.late_correct+"/"+r.paired,r.early_kalshi+" / "+r.late_kalshi,r.gains+" / "+r.losses])tr.append(make("td",v));return tr;}));
  const q=new URLSearchParams({week:String(week),basis:view,horizon:h,future:future});if(location.protocol!=="file:")window.history.replaceState(null,"","?"+q.toString());
 }
 for(let i=1;i<=18;i++)by("weekno").add(new Option("Week "+i,String(i)));
 function set(id,param,def){const n=by(id),v=params.get(param);n.value=Array.from(n.options).some(o=>o.value===v)?v:def;}
 set("weekno","week","14");set("basis","basis","strict");set("future","future","latest");available(params.get("horizon")||"T-15m exact");
 by("basis").addEventListener("change",()=>{available(by("horizon").value);draw();});
 for(const id of ["weekno","horizon","future","rank-market","pair","contracts"])by(id).addEventListener("change",draw);draw();
})();
