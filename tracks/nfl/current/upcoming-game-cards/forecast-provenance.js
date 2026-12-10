"use strict";
(() => {
  const data = window.NFL_DESK || {};
  const formatter = new Intl.DateTimeFormat("en-US", {timeZone:"America/Los_Angeles",month:"short",day:"numeric",hour:"numeric",minute:"2-digit",second:"2-digit",timeZoneName:"short"});
  const make = (tag,text,cls) => {const node=document.createElement(tag);if(text!==undefined)node.textContent=text;if(cls)node.className=cls;return node;};
  const clock = value => value ? formatter.format(new Date(value)) : "Not recorded in the sealed source";
  const truth = value => value===true || String(value).toLowerCase()==="true";
  const contract = value => ({same_native_ticker_yes_no_pair:"Single native YES/NO contract",two_independently_purchasable_team_yes_contracts:"Two independently purchasable team YES offers"})[value]||value||"Contract design not recorded";
  function branch(row) {
    if(["earlier_settled_residual_two_team_yes","chronological_residual_state"].includes(row.availability_lane)) return "Earlier-settled residual model";
    if(row.direct_forecast!=="" && row.direct_forecast!==undefined && row.direct_forecast!==null) return truth(row.direct_forecast)?"Direct frozen forecast":"Registered market fallback";
    return "Decision branch not recorded";
  }
  function summary(rows) {
    const box=make("div",undefined,"input-clock-summary");
    const clocks=[...new Set(rows.filter(r=>truth(r.direct_forecast)&&r.feature_cutoff_utc).map(r=>r.feature_cutoff_utc))];
    const fallback=rows.filter(r=>r.direct_forecast!==""&&r.direct_forecast!==undefined&&!truth(r.direct_forecast)).length;
    if(clocks.length) box.append(make("span",clocks.length===1?"Frozen football inputs · "+clock(clocks[0]):"Distinct football-input clocks are shown in the details"));
    if(fallback) box.append(make("span",fallback+" market decision"+(fallback===1?" uses":"s use")+" a registered fallback"));
    if(!clocks.length) {
      const settlements=[...new Set(rows.map(r=>r.last_training_settlement_utc).filter(Boolean))];
      if(settlements.length===1) box.append(make("span","Training settlements through · "+clock(settlements[0])));
    }
    return box.childElementCount?box:null;
  }
  function details(row) {
    const box=make("section",undefined,"provenance-block");
    box.append(make("strong",branch(row),"provenance-branch"));
    if(row.decision_source) box.append(make("p",row.decision_source,"small"));
    const list=make("dl",undefined,"provenance-grid");
    const items=[
      ["Recipe ID",row.model_id||"Not supplied in this issued record",false],
      ["Input-availability rule",row.availability_lane||"Not supplied in this issued record",false],
      ["Feature policy",row.feature_policy_id||"Not supplied in this issued record",false],
      ["Contract design",contract(row.contract_design),false],
      ["Football feature cutoff",row.feature_cutoff_utc,true],
      ["Input admission clock",row.feature_admission_utc,true],
      ["Decision inputs available",row.feature_available_utc,true],
      ["Latest feature dependency available",row.feature_max_dependency_available_utc,true],
      ["Original forecast issued",row.original_forecast_issue_utc,true],
      ["Original forecast available",row.original_forecast_available_utc||row.original_forecast_availability_utc,true],
      ["Model selected",row.model_selection_utc,true],
      ["Last training settlement",row.last_training_settlement_utc,true],
      ["Weekly policy freeze",row.week_lock_utc,true],
      ["Current policy selected",row.selection_utc,true]
    ];
    let recipe=row.model_validation_recipe||{};
    if(typeof recipe==="string"){try{recipe=JSON.parse(recipe);}catch{recipe={};}}
    const percentage=value=>{const parts=String(value).split("/").map(Number);const number=parts.length===2?parts[0]/parts[1]:parts[0];return Number.isFinite(number)?(100*number).toFixed(1)+"%":String(value);};
    if(recipe.weight!==undefined)items.push(["Model weight",percentage(recipe.weight),false]);
    if(recipe.threshold!==undefined)items.push(["Decision threshold",percentage(recipe.threshold),false]);
    if(recipe.confidence!==undefined)items.push(["Maximum stronger market probability for direct model",percentage(recipe.confidence),false]);
    if(recipe.direction)items.push(["Model direction",recipe.direction,false]);
    if(recipe.fallback_recipe_id)items.push(["Registered fallback",recipe.fallback_recipe_id,false]);
    if(truth(row.early_input_proof_used)||row.feature_clock_proof_generated_utc)items.push(["Input equality proof generated",row.feature_clock_proof_generated_utc,true]);
    for(const [label,value,isClock] of items) {
      const item=make("div"),term=make("dt",label),definition=make("dd",isClock?clock(value):value);
      if(isClock&&value)definition.append(make("small",value,"utc-clock"));
      item.append(term,definition);list.append(item);
    }
    box.append(list);
    if(truth(row.early_input_proof_used))box.append(make("p","This historical input was admitted by a model-specific equality witness. The original source cutoff remains unchanged. The later proof-generation time does not establish an original forecast issue.","small"));
    if(row.feature_clock_proof_sha256)box.append(make("code","Input-clock witness SHA-256 · "+row.feature_clock_proof_sha256,"provenance-hash"));
    for(const [label,value] of [["Validation recipe identity",row.model_validation_identity],["Model artifact SHA-256",row.model_artifact_sha256],["Fitted state SHA-256",row.fitted_state_sha256],["Feature entry SHA-256",row.feature_entry_sha256],["Projection provenance SHA-256",row.projection_input_provenance_sha256],["Issued input identity",row.input_identity]])if(value)box.append(make("code",label+" · "+value,"provenance-hash"));
    if(row.provenance_note)box.append(make("p",row.provenance_note,"small"));
    return box;
  }
  function missing(game,market,view="latest") {
    const row=(data.future_dispositions||[]).find(r=>r.game_id===game&&r.market===market);
    if(row) return row.reason||row.status||"No issued decision in the authenticated capture";
    return view==="latest"?"No current decision supplied for this fixture and market; market absence has not been inferred.":"No original issue exists in this saved horizon view.";
  }
  window.NFL_PROVENANCE=Object.freeze({summary,details,branch,missing,contract});
})();
