"use strict";
(() => {
  const data=window.NFL_MODEL_REVIEW;
  if(!data||!document.querySelector("#model-ranks"))return;
  const $=id=>document.getElementById(id);
  const node=(tag,text,cls)=>{const x=document.createElement(tag);if(text!==undefined)x.textContent=text;if(cls)x.className=cls;return x;};
  const pct=value=>(100*Number(value)).toFixed(2)+"%";
  const fraction=value=>{const p=String(value).split("/").map(Number);return p.length===2?p[0]/p[1]:p[0];};
  const date=new Intl.DateTimeFormat("en-US",{timeZone:"America/Los_Angeles",month:"short",day:"numeric",hour:"numeric",minute:"2-digit",second:"2-digit",timeZoneName:"short"});
  const clock=value=>value?date.format(new Date(value)):"Not recorded";
  const names={winner:"Winner",spread:"Spread",total:"Total"};
  const algorithms={huber_ridge:"Huber/Ridge",ridge:"Ridge",extra_trees:"Extra Trees",hist_gradient:"Histogram gradient boosting"};
  const arms={football_control:"Football control",football_market:"Football + market",football_roster:"Football + roster",football_drives:"Football + drives",market_only:"Market only",full_history:"Full history"};
  const title=model=>(algorithms[model.algorithm]||model.algorithm)+" · "+(arms[model.feature_arm]||model.feature_arm);
  const family=row=>row.head==="team_residual"?"Team residual · earlier settlements":title(data.models[row.model_information_id]);
  const addLink=(parent,text,href)=>{const a=node("a",text);a.href=href;parent.append(a);return a;};
  const writeClock=(cell,value)=>{cell.append(node("span",clock(value)));if(value)cell.append(node("small",value,"utc-clock"));};
  const summary=data.summary;
  for(const [value,label] of [[summary.original_fits,"Saved original fits"],[summary.variants,"Raw / calibrated variants"],[summary.candidate_settings.toLocaleString(),"Registered settings replayed"],[summary.panels,"Matched T−15 populations"]]){
    const box=node("div");box.append(node("strong",value),node("span",label));$("model-review-counts").append(box);
  }
  $("model-review-scope").textContent="Retrospective selection across the current season · 0 new base-model fits · 0 independent forward grades. The replay covers the recovered N202 models and registered settings. Other project families remain separate evidence. All 42 archived deadline populations are preserved.";
  const recipeText=row=>row.head==="team_residual"?"Earlier-settled residual rule, frozen each week":(row.head.endsWith("/calibrated")?"Calibrated":"Raw")+" · "+(/^invert|^inverse/.test(row.direction.toLowerCase())?"reversed direction":"original direction")+" · model weight "+pct(fraction(row.weight))+" · decision threshold "+pct(fraction(row.threshold));
  function modelDetails(model,compact=false){
    const details=node("details",undefined,"model-details");
    details.append(node("summary",model.selected_feature_count+" selected features · "+(compact?"model details":title(model))));
    details.append(node("p",model.training_label_seasons.join(" + ")+" labels; "+model.training_rows_2024+" earlier-season rows and "+model.training_rows_2025+" following-season rows. "+model.selected_feature_count+" selected / "+model.eligible_feature_count+" eligible / "+model.candidate_feature_count+" candidate features.","small"));
    details.append(node("p","Calibration reference season "+model.calibration_fit_season+"; "+model.forward_residual_count+" saved forward residuals. Raw and calibrated variants use the same bound original fit.","small"));
    const list=node("ul",undefined,"feature-list");for(const feature of model.selected_features)list.append(node("li",feature.replaceAll("_"," ")));details.append(list);
    for(const [label,value] of [["Model",model.model_id],["Fitted-state SHA-256",model.fit_state_sha256],["Feature-schema SHA-256",model.feature_schema_sha256],["Training-game identity SHA-256",model.full_training_ids_sha256]])details.append(node("code",label+" · "+value,"provenance-hash"));
    return details;
  }
  function renderRanks(){
    const market=$("model-market").value,population=$("model-population").value;
    const rows=data.top_five.filter(r=>r.market===market&&r.population===population).sort((a,b)=>a.rank-b.rank);
    const note=market==="winner"?"This winner comparison buys native YES/NO sides of one ticker. The current two-team-YES design has its separate observed 132/183 record on the forecast desk. Those populations are not combined.":"Every policy and the fixed shorter-payout control buy the same selected native contract. Each record includes its own input-admission and registered fallback decisions.";
    $("model-population-note").textContent=note;
    const selected=$("model-selected");selected.replaceChildren();
    if(market==="winner"){
      selected.append(node("h3","Winner recipe retained; purchase designs stay separate"),node("p","The native replay retains the team-residual rule. It does not turn the current two-team-YES audit into exact or certified evidence. The forecast desk binds that observed audit to the current issued identity."));
      addLink(selected,"Open the issued winner comparison","index.html#live-models");
    }else{
      const active=data.selection.models[market],correct=active[population+"_correct"],graded=active[population+"_graded"],control=active[population+"_control_correct"];
      const issued=(window.NFL_DESK?.issues||[]).filter(r=>r.market===market&&r.model_validation_identity===active.model_validation_identity);
      selected.append(node("span",issued.length?"CURRENT ISSUED RECIPE":"REVIEWED RECIPE SELECTION","eyebrow"));
      selected.append(node("h3",active.name),node("p",correct+"/"+graded+" correct ("+pct(correct/graded)+") · matched control "+control+"/"+graded+" · "+active[population+"_direct"]+" direct / "+active[population+"_fallback_count"]+" fallback"));
      selected.append(node("p","Selected for exact-T−15 performance at "+clock(data.selection.selection_utc)+". The selected recipe remains fixed when viewing another population; its score can differ from that population’s highest-ranked policy.","small"));
      selected.append(node("code",active.id,"provenance-hash"));
      if(!issued.length)selected.append(node("p","A matching future issue is not present in this displayed board. Recipe selection and issuance are separate records.","small"));
    }
    const body=$("model-ranks");body.replaceChildren();
    for(const row of rows){
      const tr=node("tr");
      const identity=node("td");identity.append(node("span","#"+row.rank,"rank-badge"),node("strong",family(row)),node("small",recipeText(row)));
      identity.append(node("small",row.head==="team_residual"?"Fixed chronological residual recipe":"Use the model when the stronger normalized market probability is at most "+pct(row.confidence)+"; otherwise use "+row.fallback+"."));
      identity.append(node("small",row.actionable?"Fallback supported by the execution path":"Historical fallback comparison; not the active issued recipe",row.actionable?"supported-recipe":"historical-recipe"));
      const record=node("td");record.append(node("strong",row.correct+"/"+row.graded,"review-record"),node("small",pct(row.accuracy)),node("small","95% Wilson "+row.wilson_95_percent.map(x=>x.toFixed(1)).join("–")+"%"),node("small",row.additional_correct_for_70?row.additional_correct_for_70+" more correct for 70%":"70% reached on this panel"));
      const control=node("td");control.append(node("strong",row.control_correct+"/"+row.graded),node("small",row.model_only+" model-only / "+row.control_only+" control-only correct"),node("small",row.both_correct+" both correct / "+row.both_wrong+" both wrong"));
      const branches=node("td");branches.append(node("strong",row.direct+" / "+row.fallback_count),node("small",row.independent_forward_graded+" independent forward grades"));
      const features=node("td");if(row.model_information_id)features.append(modelDetails(data.models[row.model_information_id],true));else features.append(node("p","Earlier settled team outcomes relative to paired market probabilities. Each historical week uses only its eligible earlier settlements.","small"));
      const details=node("details",undefined,"model-details");details.append(node("summary","Recipe and ballot identities"));for(const [label,value]of [["Recipe",row.id],["Decision vector SHA-256",row.side_vector_sha256],["Population SHA-256",row.population_sha256]])details.append(node("code",label+" · "+value,"provenance-hash"));features.append(details);
      tr.append(identity,record,control,branches,features);body.append(tr);
    }
    $("model-ranking-note").textContent="Five distinct side vectors, ranked by correct count, fewer disagreements with the control, then stable recipe ID. Confidence intervals describe the fixed panel and are not adjusted for the 19,537-setting search. All results retain current-season selection exposure.";
    const missing=rows[0]?.ungraded_game_ids||[];
    $("model-missing-summary").textContent=rows[0].graded+" graded / 193 completed fixtures · "+missing.length+" ungraded";
    $("model-missing-detail").textContent=population==="certified"?"Certification establishes the best native contract across its menu. Games without that proof stay outside this population; a winner tie has no binary team-winner grade.":population==="exact"?"Dallas–Seattle has a valid earlier quote but no exact-T−15 quote in this population. The Giants–Washington tie also has no binary team-winner grade.":"All completed fixtures remain accounted for. The Giants–Washington tie is ungraded for binary team-winner accuracy.";
    $("model-missing-games").replaceChildren(...missing.map(game=>node("li",game.replaceAll("_"," "))));
    const url=new URL(location.href);url.searchParams.set("market",market);url.searchParams.set("population",population);history.replaceState(null,"",url);
  }
  const admission=data.admission;
  $("admission-proof-clock").textContent="Proof generated "+clock(admission.generated_utc)+" · "+admission.generated_utc+". Zero outcome fields consumed; zero input differences; no original issue times invented.";
  for(const row of admission.rows){
    const tr=node("tr"),id=node("td"),original=node("td"),proved=node("td"),dependency=node("td"),proof=node("td");
    id.append(node("strong",row.game_id.replaceAll("_"," ")),node("small",row.target+" · "+row.head));
    writeClock(original,row.original_feature_cutoff_utc);writeClock(proved,row.proved_feature_available_utc);writeClock(dependency,row.source_max_available_utc);
    proof.append(node("strong",row.full_feature_columns_compared+" full columns / "+row.model_feature_columns_compared+" selected"),node("small","Maximum input difference "+row.maximum_input_difference));
    const d=node("details",undefined,"model-details");d.append(node("summary","Authenticated identities"));for(const [label,value]of [["Full source",row.original_full_control_sha256],["Censored source",row.censored_full_control_sha256],["Model input",row.original_model_input_sha256],["Fitted state",row.fit_state_sha256]])d.append(node("code",label+" · "+value,"provenance-hash"));proof.append(d);tr.append(id,original,proved,dependency,proof);$("model-admission-rows").append(tr);
  }
  function renderCatalog(){
    const target=$("catalog-target").value,query=$("catalog-search").value.trim().toLowerCase();
    const rows=Object.values(data.models).filter(r=>(target==="all"||r.target===target)&&(!query||(title(r)+" "+r.model_id+" "+r.selected_features.join(" ")).toLowerCase().includes(query))).sort((a,b)=>a.model_id.localeCompare(b.model_id));
    $("catalog-count").textContent=rows.length+" / 48 saved fits shown; each has raw and calibrated variants.";
    $("model-catalog").replaceChildren();
    for(const model of rows){const card=node("article",undefined,"panel model-info-card");card.append(node("span",model.target==="margin"?"MARGIN MODEL":"TOTAL MODEL","eyebrow"),node("h3",title(model)),node("p",model.selected_feature_count+" selected features · "+model.training_label_seasons.join(" + ")+" training labels","small"),modelDetails(model));$("model-catalog").append(card);}
  }
  const params=new URLSearchParams(location.search);
  if(["winner","spread","total"].includes(params.get("market")))$("model-market").value=params.get("market");
  if(["observed","exact","certified"].includes(params.get("population")))$("model-population").value=params.get("population");
  $("model-market").addEventListener("change",renderRanks);$("model-population").addEventListener("change",renderRanks);
  $("catalog-target").addEventListener("change",renderCatalog);$("catalog-search").addEventListener("input",renderCatalog);
  renderRanks();renderCatalog();
})();
