"use strict";
(() => {
  const data=window.NFL_EARLY_MODELS,models=window.NFL_MODEL_REVIEW?.models;
  if(!data||!models||!document.getElementById("early-ranks"))return;
  const $=id=>document.getElementById(id);
  const el=(tag,text,cls)=>{const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n;};
  const pct=(c,n)=>n?(100*c/n).toFixed(2)+"%":"No graded contracts";
  const fraction=x=>{const a=String(x).split("/").map(Number);return a.length===2?a[0]/a[1]:a[0];};
  const date=new Intl.DateTimeFormat("en-US",{timeZone:"America/Los_Angeles",month:"short",day:"numeric",hour:"numeric",minute:"2-digit",second:"2-digit",timeZoneName:"short"});
  const clock=x=>x?date.format(new Date(x)):"Not recorded";
  const algorithms={huber_ridge:"Huber/Ridge",ridge:"Ridge",extra_trees:"Extra Trees",hist_gradient:"Histogram gradient boosting"};
  const horizonName={"T-5d":"T−5 days","T-1d":"T−1 day","T-1h":"T−1 hour"};
  const name=r=>r.head==="team_residual"?"Earlier-settled team residual":(algorithms[models[r.model_information_id].algorithm]||models[r.model_information_id].algorithm)+" · "+models[r.model_information_id].feature_arm.replaceAll("_"," ");
  const link=(parent,label,href)=>{const a=el("a",label);a.href=href;parent.append(a);};
  const hashes=(parent,items)=>{for(const [label,value]of items)if(value)parent.append(el("code",label+" · "+value,"provenance-hash"));};
  const writeClock=(cell,value)=>{cell.append(el("span",clock(value)));if(value)cell.append(el("small",value,"utc-clock"));};
  for(const [value,label]of [["13,057","Saved settings per deadline"],["39,171","Setting / deadline combinations"],["13","Nonempty ranking populations"],["0","New overall leader records"]]){const c=el("div");c.append(el("strong",value),el("span",label));$("early-study-counts").append(c);}

  function modelDetails(row){
    const d=el("details",undefined,"model-details");d.append(el("summary","Features and exact recipe"));
    if(row.model_information_id){
      const m=models[row.model_information_id];d.append(el("p",m.selected_feature_count+" selected features; "+m.training_rows_2024+" games from 2024 + "+m.training_rows_2025+" from 2025. Calibration reference: "+m.calibration_fit_season+".","small"));
      const list=el("ul",undefined,"feature-list");for(const f of m.selected_features)list.append(el("li",f.replaceAll("_"," ")));d.append(list);
      hashes(d,[["Fitted state SHA-256",m.fit_state_sha256],["Feature schema SHA-256",m.feature_schema_sha256]]);
    }else d.append(el("p","Market-relative team results from eligible earlier settlements, with its own saved weekly state. This residual recipe does not require the N202 football snapshot.","small"));
    hashes(d,[["Recipe",row.id],["Decision vector SHA-256",row.ballot_sha256],["Population SHA-256",row.population_sha256]]);return d;
  }

  function render(){
    const horizon=$("early-horizon").value,market=$("early-market").value,population=$("early-population").value;
    const cov=data.coverage.find(r=>r.horizon===horizon&&r.market===market&&r.population===population);
    const ranks=data.top_five.filter(r=>r.horizon===horizon&&r.market===market&&r.population===population).sort((a,b)=>a.rank-b.rank);
    const weekly=data.weekly_scorecards.find(r=>r.horizon===horizon&&r.market===market&&r.population===population);
    const comparison=data.incumbent_comparison.find(r=>r.horizon===horizon&&r.market===market);
    const best=ranks[0],stats=$("early-metrics");stats.replaceChildren();
    for(const [title,value,detail]of [["Companion best observed",best?best.correct+"/"+best.graded:"0 graded",best?pct(best.correct,best.graded):"No ranking for this source population"],["Matched shorter-payout control",cov.control_correct+"/"+cov.graded,cov.graded?pct(cov.control_correct,cov.graded):"No accuracy assigned to an empty panel"],["Price and grade coverage",cov.priced+" / 193 priced",cov.graded+" graded · "+cov.missing+" missing prices · "+cov.excluded_from_population+" priced outside this population"]]){const card=el("article",undefined,"scorecard");card.append(el("span",title),el("div",value,"metric-main smaller"),el("p",detail));stats.append(card);}
    $("early-scope-note").textContent=(market==="winner"?"Native same-ticker YES/NO winner contracts: "+cov.priced+" of 193 priced. The broader two-team-YES winner audit is a separate purchase design. Sixteen retained native winner rows differ from the maximum-lower-payout pair in their retained menu; the source ticker is preserved. ":"Spread and total selections use the highest lower payout across both sides in the retained same-clock native menu, with no floor or cap. ")+(population==="observed"?"Every admitted quote is at or before this exact deadline.":population==="exact"?"This subset contains only quotes at the exact deadline; the earlier observed prices are excluded.":"No early-deadline menu-wide certification is established; the zero graded population is retained explicitly.")+" Independent forward grades: 0. All model rankings are retrospective and selection-exposed.";
    const bridge=$("early-incumbent");bridge.replaceChildren();
    if(population==="observed"&&comparison.identical_full_population){
      const delta=comparison.full_population_correct_delta;
      bridge.append(el("span",delta===0?"TIES THE EXISTING LEADER":"EXISTING LEADER RETAINED","eyebrow"),el("h3",delta===0?"Equal correct count on the same contracts":"The broader archive still leads this panel"),el("p","Existing leader "+comparison.old_correct+"/"+comparison.old_graded+" · recovered-model companion "+comparison.companion_correct+"/"+comparison.companion_graded+" · matched control "+comparison.matched_control_correct+"/"+comparison.matched_contracts+". "+(delta===0?"No new overall record.":Math.abs(delta)+" fewer correct in this companion.")));
      bridge.append(el("p","The bridge verifies every game, ticker, source hash, quote, target, payout, settlement, outcome and control.","small"));
    }else if(market==="winner"){
      bridge.append(el("span","SEPARATE WINNER CONTRACT POPULATION","eyebrow"),el("h3","Keep the small native panel in context"),el("p","This companion’s "+cov.priced+" priced native contracts do not match the broader archive winner population. There are zero fully identical contract/source bindings in that comparison. A 73.33% result on 30 games does not establish 70% across the 193-game season."));
      link(bridge,"View the broader issued two-team-YES evidence","index.html#live-models");
    }else{
      bridge.append(el("span","EXACT EARLY-DEADLINE SUBSET","eyebrow"),el("h3",population==="exact"?"A narrower source population":"Certification evidence is not present"),el("p",population==="exact"?"These exact-source subsets can exceed 70% on small denominators. They remain separate from the full observed spread/total panels, none of which reaches 70% in this companion.":"The study preserves every observed and exact source record, but does not infer menu-wide certification from a partial retained menu."));
    }
    link(bridge,"Compare the preserved all-family archive","all-deadlines.html?"+new URLSearchParams({basis:"strict",deadline:horizon,market}));
    const body=$("early-ranks");body.replaceChildren();
    for(const r of ranks){
      const tr=el("tr"),recipe=el("td"),record=el("td"),control=el("td"),branches=el("td"),features=el("td");
      recipe.append(el("span","#"+r.rank,"rank-badge"),el("strong",name(r)));
      if(r.head!=="team_residual")recipe.append(el("small",(r.head.endsWith("/calibrated")?"Calibrated":"Raw")+" · "+(/invert|inverse/i.test(r.direction)?"reversed":"original")+" · model weight "+pct(fraction(r.weight),1)+" · threshold "+pct(fraction(r.threshold),1)),el("small","Direct-head market-confidence limit "+pct(Number(r.confidence),1)+"; fallback: "+r.fallback+"."));
      else recipe.append(el("small","Fixed earlier-settled learning rule; weekly states stay chronological."));
      record.append(el("strong",r.correct+"/"+r.graded,"review-record"),el("small",pct(r.correct,r.graded)),el("small","95% Wilson "+r.wilson_95_percent.map(x=>x.toFixed(1)).join("–")+"%"),el("small",r.additional_correct_for_70?r.additional_correct_for_70+" more correct for 70%":"70% on this stated subset only"));
      control.append(el("strong",r.control_correct+"/"+r.graded),el("small",r.model_only+" model-only / "+r.control_only+" control-only correct"));
      branches.append(el("strong",r.direct+" direct / "+r.fallback_count+" fallback"),el("small",r.curve_fallback_count+" alternate-curve / "+r.fixed_fallback_count+" fixed-control fallbacks"));features.append(modelDetails(r));
      tr.append(recipe,record,control,branches,features);body.append(tr);
    }
    if(!ranks.length){const tr=el("tr"),td=el("td","There are no graded contracts in this population. No accuracy or ranked model is invented.","empty");td.colSpan=5;tr.append(td);body.append(tr);}
    $("early-ranking-note").textContent=ranks.length?"Showing "+ranks.length+" distinct decision vectors. "+(ranks.length<5?"Only "+ranks.length+" distinct vectors exist on this native winner panel; duplicates are not added to reach five. ":"")+"Ranking uses correct count, fewer control disagreements, then stable recipe ID. Wilson intervals are not adjusted for the model search.":"The complete 193-game census remains available below. Empty exact/certified populations represent absent source evidence, not a failed replay.";
    $("early-weekly-score").textContent=weekly.graded?"Earlier-week selector: "+weekly.correct+"/"+weekly.graded+" ("+pct(weekly.correct,weekly.graded)+") · same-contract control "+weekly.control_correct+"/"+weekly.graded:"No graded weekly-selector decisions in this population.";
    const freezeRows=data.weekly_freezes.filter(r=>r.horizon===horizon&&r.market===market).sort((a,b)=>a.week-b.week);const freezeBody=$("early-freezes");freezeBody.replaceChildren();
    for(const r of freezeRows){const tr=el("tr"),w=el("td","Week "+r.week),lock=el("td"),training=el("td"),policy=el("td");writeClock(lock,r.freeze_utc);training.append(el("strong",r.earlier_graded+" earlier grades"),el("small",r.held_graded+" held observed games"));writeClock(training,r.latest_training_settlement_utc);policy.append(el("span",r.selected_recipe));const d=el("details",undefined,"model-details");d.append(el("summary","Training population identity"));hashes(d,[["SHA-256",r.training_population_sha256]]);d.append(el("p",r.training_games.length?r.training_games.join(", "):"No earlier training games; fixed-control warmup.","small"));policy.append(d);tr.append(w,lock,training,policy);freezeBody.append(tr);}
    const census=data.fixture_census.filter(r=>r.horizon===horizon&&r.market===market);
    const isGraded=r=>r.graded&&(population==="observed"||population==="exact"&&r.exact||population==="certified"&&r.certified);
    const filter=$("early-census-filter").value,query=$("early-census-search").value.trim().toLowerCase();
    const shown=census.filter(r=>(filter==="all"||!isGraded(r))&&(!query||[r.game_id,r.yes_label,r.no_label,r.missing_reason].join(" ").toLowerCase().includes(query))).sort((a,b)=>a.week-b.week||a.game_id.localeCompare(b.game_id));
    $("early-census-count").textContent=shown.length+" of 193 fixture records shown · "+horizonName[horizon]+" · "+market;
    const censusBody=$("early-census");censusBody.replaceChildren();
    for(const r of shown){
      const tr=el("tr"),game=el("td"),status=el("td"),quote=el("td"),target=el("td"),source=el("td");game.append(el("strong",r.game_id.split("_").slice(2).join(" at ")),el("small","Week "+r.week));
      status.append(el("span",isGraded(r)?"Graded":r.missing_reason||(population==="exact"?"Valid earlier quote; not exact":"Native-menu certification absent")));writeClock(quote,r.quote_utc);writeClock(target,r.target_utc);
      const d=el("details",undefined,"model-details");d.append(el("summary","Contract and source evidence"));if(r.ticker)d.append(el("p",r.ticker+" · YES "+r.yes_label+" / NO "+r.no_label,"small"));if(r.yes_gross)d.append(el("p","YES gross "+r.yes_gross+" / NO gross "+r.no_gross,"small"));d.append(el("p","Original source issue: "+(r.original_source_issue_utc||"not recorded")+". Retrospective replay; no original forecast issue invented.","small"));hashes(d,[["Source SHA-256",r.source_sha256],["Terms SHA-256",r.terms_sha256],["Settlement SHA-256",r.settlement_sha256]]);source.append(d);tr.append(game,status,quote,target,source);censusBody.append(tr);
    }
    const url=new URL(location.href);for(const [k,v]of Object.entries({horizon,market,population}))url.searchParams.set(k,v);history.replaceState(null,"",url);
  }
  const params=new URLSearchParams(location.search);
  for(const [id,key,values]of [["early-horizon","horizon",["T-5d","T-1d","T-1h"]],["early-market","market",["winner","spread","total"]],["early-population","population",["observed","exact","certified"]]]){if(values.includes(params.get(key)))$(id).value=params.get(key);$(id).addEventListener("change",render);}
  $("early-census-filter").addEventListener("change",render);$("early-census-search").addEventListener("input",render);
  render();
})();
