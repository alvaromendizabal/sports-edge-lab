"use strict";
(() => {
  const data = window.NFL_DESK;
  if (!data) return;
  const by = id => document.getElementById(id);
  const make = (tag, text, cls) => {
    const node = document.createElement(tag);
    if (text !== undefined && text !== null) node.textContent = text;
    if (cls) node.className = cls;
    return node;
  };
  const formatter = new Intl.DateTimeFormat("en-US", {timeZone:"America/Los_Angeles",month:"short",day:"numeric",hour:"numeric",minute:"2-digit",second:"2-digit",timeZoneName:"short"});
  const dateFormatter = new Intl.DateTimeFormat("en-US", {timeZone:"America/Los_Angeles",weekday:"long",month:"short",day:"numeric"});
  const shortFormatter = new Intl.DateTimeFormat("en-US", {timeZone:"America/Los_Angeles",month:"short",day:"numeric",hour:"numeric",minute:"2-digit",timeZoneName:"short"});
  const time = value => value ? formatter.format(new Date(value)) : "Unavailable";
  const shortTime = value => value ? shortFormatter.format(new Date(value)) : "Unavailable";
  const pct = (correct, graded) => +graded ? (100 * +correct / +graded).toFixed(2) + "%" : "Unavailable";
  const markets = ["winner", "spread", "total"];
  const marketNames = {winner:"Winner", spread:"Spread", total:"Total"};
  const names = {"T-5d":"T−5 days", "T-1d":"T−1 day", "T-1h":"At or before T−1 hour", "T-15m":"T−15 minutes", "T-15m at/before":"At or just before T−15", "T-15m exact":"Exact T−15", "T-15m certified":"Certified exact T−15"};
  const percentScore = row => row.decision_score !== "" && row.decision_score !== undefined ? (100 * Number(row.decision_score)).toFixed(1) + "%" : null;
  const retained = row => Array.isArray(data.quote_refresh?.retained)
    ? data.quote_refresh.retained.some(saved=>saved.game_id===row.game_id && saved.market===row.market && saved.issue_utc===row.issue_utc)
    : /retained|last known/i.test(row.source_status || "");
  const digestPattern = /^[a-f0-9]{64}$/i;
  const ownerFilename = /^[A-Za-z0-9][A-Za-z0-9_.-]*$/;

  function deliveredFiles(qualification, delivery) {
    const files = new Map();
    const sources = [qualification.delivery_files, qualification.installed_execution_files, delivery.files];
    if (delivery.executable) sources.push([delivery.executable]);
    for (const source of sources) {
      if (!Array.isArray(source)) continue;
      for (const item of source) {
        const file = typeof item === "string" ? {name:item} : item;
        if (!file || !ownerFilename.test(file.name || "")) continue;
        const earlier = files.get(file.name) || {name:file.name};
        const merged = {...earlier};
        if (file.bytes !== undefined && Number.isFinite(Number(file.bytes)) && Number(file.bytes) >= 0) merged.bytes = Number(file.bytes);
        if (digestPattern.test(file.sha256 || "")) merged.sha256 = file.sha256;
        if (file.role) merged.role = String(file.role);
        files.set(file.name, merged);
      }
    }
    return [...files.values()].sort((a,b)=>Number(!a.name.endsWith(".pyz"))-Number(!b.name.endsWith(".pyz")) || a.name.localeCompare(b.name));
  }

  function guardedOwnerCommand(qualification, delivery, files) {
    if (delivery.guarded_command) return String(delivery.guarded_command);
    if (qualification.guarded_command) return String(qualification.guarded_command);
    // The delivered run_nfl launcher authenticates the executable internally.
    // Its --run-owner mode is part of the verified owner launcher interface.
    const launcher = files.find(file=>/^run_nfl_[a-f0-9]{12}\.py$/i.test(file.name) && digestPattern.test(file.sha256 || ""));
    if (!launcher) return null;
    const path = '"$HOME/' + launcher.name + '"';
    return "printf '%s  %s\\n' '" + launcher.sha256 + "' " + path + " | sha256sum -c - &&\npython3 -u " + path + " --run-owner";
  }

  function receiptLink(label, href, cls="text-link") {
    const link = make("a", label, cls);
    link.href = href;
    return link;
  }

  const wilson = (c, n) => {
    c = +c; n = +n;
    if (!n) return "Unavailable";
    const z = 1.95996398454, p = c/n, d = 1+z*z/n, center = (p+z*z/2/n)/d, radius = z*Math.sqrt(p*(1-p)/n+z*z/4/n/n)/d;
    return (100*(center-radius)).toFixed(1)+"–"+(100*(center+radius)).toFixed(1)+"%";
  };

  function previewTicket(row) {
    const five=row.validation_horizon==="T-5d", horizon=five?"Five-day":"One-day", early=new Date(row.issue_utc)<=new Date(row.target_utc);
    const box=make("section",null,"preview-ticket"), header=make("div",null,"preview-heading");
    header.append(make("b",horizon+" spread preview"),make("span",early?"Before target":"After target","pill "+(early?"green":"amber")));
    const choice=make("div",null,"preview-choice");choice.append(make("strong",row.pick),make("span",row.pick_gross+"×"));
    box.append(header,choice,make("p",horizon+" reviewed policy · "+row.validation_correct+"/"+row.validation_graded+" historical; matched control "+row.matched_control_correct+"/"+row.validation_graded+".","small"));
    box.append(make("p","Issued "+time(row.issue_utc),"preview-clock"));
    const details=make("details");details.append(make("summary","Preview model, source and target clocks"));
    const info=make("div",null,"ticket-detail");
    for(const [label,value] of [["Model",row.model_name],["Inputs","Joint-score and native-residual weekly choices; earlier-settled disagreement reliability"],["Estimate",(100*Number(row.model_probability)).toFixed(1)+"% · "+row.probability_basis],["Shorter-payout control",row.fixed_control],["Quote",time(row.quote_utc)],["Received",time(row.quote_available_utc)],["Quote disposition",row.quote_status],["Selected",time(row.selection_utc)],[horizon+" target",time(row.target_utc)],["Feature freeze",time(row.feature_freeze_utc)],["Earlier eligible settlements",row.prior_settled]]) info.append(make("span",label+" · "+value));
    info.append(make("span",early?"Issued before the nominal target. This is not an exact-cutoff quote or an independently settled grade.":"Issued after the five-day target and before kickoff. This is a current application of the five-day model, not an on-time five-day observation. Independent settled grades: 0."));
    details.append(info);box.append(details);
    if(/retained|older|prior/i.test(row.quote_status)) box.append(make("p","New policy issue uses an earlier authenticated quote. "+row.quote_status,"retained-note"));
    return box;
  }

  function gameCard(entry) {
    const group = entry.issues, first = group[0] || entry.fixture, card = make("article", null, "game-card");
    card.dataset.game = first.game_id;
    const top = make("div", null, "game-top");
    top.append(make("span", shortTime(first.kickoff_utc), "game-time"));
    const older = group.some(retained);
    top.append(make("span", older ? "Earlier quote used" : group.length ? "Issued pregame" : "No verified issue", "pill " + (older || !group.length ? "amber" : "green")));
    const title = make("h3");
    title.append(make("b",first.away),make("span","at"),make("b",first.home));
    card.append(top,title);
    const score = data.projections[first.game_id];
    const tickets = make("div", null, "ticket-list"), details = make("details");
    details.append(make("summary","Models, estimates and original clocks"));
    for (const market of markets) {
      const row = group.find(r=>r.market===market), line = make("div", null, "ticket-row");
      const choice=make("div",null,"ticket-pick");choice.append(make("strong",row?.pick||"No verified issue"));
      if(row&&percentScore(row))choice.append(make("small",(row.probability_basis||"Model decision estimate")+" · "+percentScore(row)));
      line.append(make("span",marketNames[market],"label"),choice,make("span",row?.gross ? row.gross+"×" : "—","price"));
      tickets.append(line);
      if (!row) {
        const gap=make("div",null,"ticket-detail");
        gap.append(make("b",marketNames[market]+" · no issued decision"),make("span",window.NFL_PROVENANCE?.missing(first.game_id,market)||"No source disposition was supplied for this market."));
        details.append(gap);continue;
      }
      const detail = make("div", null, "ticket-detail");
      detail.append(make("b",marketNames[market]+" · "+row.model_name));
      const probability = percentScore(row);
      if (probability) detail.append(make("span",(row.probability_basis || "Model decision estimate")+" · "+probability));
      detail.append(make("span","Shorter-payout control · "+row.fixed_control));
      if (row.contract_design) detail.append(make("span",window.NFL_PROVENANCE?.contract(row.contract_design)||row.contract_design));
      detail.append(make("span","Quote · "+time(row.quote_utc)),make("span","Received · "+time(row.receipt_utc)),make("span","Issued · "+time(row.issue_utc)));
      if (window.NFL_PROVENANCE) detail.append(window.NFL_PROVENANCE.details(row));
      if (retained(row)) detail.append(make("span","Source disposition · "+row.source_status));
      const cutoff = new Date(new Date(row.kickoff_utc).getTime()-900000).toISOString();
      detail.append(make("span","Historical T−15 reference · "+time(cutoff)),make("span","Reference UTC · "+cutoff));
      details.append(detail);
    }
    const quotes = new Set(group.map(r=>r.quote_utc)), issues = new Set(group.map(r=>r.issue_utc));
    const clocks = make("p", null, "card-clock");
    clocks.append(make("span",quotes.size===1 ? "Quote "+shortTime(first.quote_utc) : group.length ? "Separate quote clocks shown below" : "No issued model decision for this fixture"),make("br"),make("span",issues.size===1 ? "Issued "+shortTime(first.issue_utc) : group.length ? "Separate original issue clocks shown below" : "The official fixture and available market evidence remain visible"));
    card.append(tickets,clocks);
    const inputSummary=window.NFL_PROVENANCE?.summary(group);
    if(inputSummary)card.append(inputSummary);
    card.append(details);
    const preview=(data.previews||[]).find(r=>r.game_id===first.game_id);
    if(preview) card.append(previewTicket(preview));
    const fivePreview=(data.five_day_previews||[]).find(r=>r.game_id===first.game_id);
    if(fivePreview) card.append(previewTicket(fivePreview));
    if (score?.archived_reference_provenance) {
      const source=score.archived_reference_provenance,reference=make("details",null,"archived-score-reference");
      reference.append(make("summary","Archived N231 point-score reference"));
      reference.append(make("p",first.away+" "+Number(score.projected_away_points).toFixed(1)+" / "+first.home+" "+Number(score.projected_home_points).toFixed(1)+" · margin "+Number(score.away_minus_home).toFixed(1)+" · total "+Number(score.projected_total).toFixed(1),"point-score"));
      reference.append(make("p","These dated distribution means belong to the archived score model. The current winner, spread and total selections above use their own reviewed policy estimates, blends, gates and fallbacks.","small"));
      reference.append(make("p","Original score forecast issued · "+time(source.original_forecast_issue_utc)+" · "+source.original_forecast_issue_utc,"small"));
      for(const [label,value]of [["Margin model",source.margin_model_id],["Total model",source.total_model_id],["Source document SHA-256",source.source_document_sha256]])reference.append(make("code",label+" · "+value,"provenance-hash"));
      card.append(reference);
    }
    if (older) card.append(make("p",(data.quote_refresh?.retained_clock_note||"Original quote and issue clocks retained.")+" Latest capture checked "+shortTime(data.quote_refresh?.capture_checked_utc || data.snapshot.quote_capture_utc || data.snapshot.latest_issue)+". "+(data.quote_refresh?.retained_reason || "No replacement issue was admitted for these retained selections."),"retained-note"));
    return card;
  }

  function drawDesk() {
    const groups = new Map();
    for (const fixture of data.schedule || []) groups.set(fixture.game_id,{fixture,issues:[]});
    for (const issue of data.issues) {
      if (!groups.has(issue.game_id)) groups.set(issue.game_id,{fixture:issue,issues:[]});
      groups.get(issue.game_id).issues.push(issue);
    }
    const values = [...groups.values()].sort((a,b)=>new Date(a.fixture.kickoff_utc)-new Date(b.fixture.kickoff_utc));
    const dates = [...new Set(values.map(g=>dateFormatter.format(new Date(g.fixture.kickoff_utc))))];
    for (const date of dates) by("desk-day").add(new Option(date,date));
    if (by("today-status")) by("today-status").textContent = data.snapshot.today_fixtures ? data.snapshot.today_fixtures+" fixture"+(data.snapshot.today_fixtures===1?"":"s")+" scheduled today. The board covers "+data.snapshot.window_label+" Pacific." : "No games are scheduled today. This board covers every fixture from "+data.snapshot.window_label+" Pacific, with each original quote and issue clock.";
    function render() {
      const day = by("desk-day").value, q = by("desk-search").value.trim().toLowerCase();
      const matches = values.filter(g=>(day==="all"||dateFormatter.format(new Date(g.fixture.kickoff_utc))===day)&&(!q||[g.fixture.away,g.fixture.home,g.fixture.game_id,...g.issues.map(r=>r.pick)].join(" ").toLowerCase().includes(q)));
      by("desk-picks").replaceChildren(...matches.map(gameCard));
      if (!matches.length) by("desk-picks").append(make("p","No matchups match these filters.","empty"));
      const picks = matches.reduce((s,g)=>s+g.issues.length,0);
      const previews=(data.previews||[]).filter(r=>matches.some(g=>g.fixture.game_id===r.game_id)).length;
      by("pick-count").textContent=matches.length+(matches.length===1?" game · ":" games · ")+picks+(picks===1?" current pick":" current picks")+(previews?" + "+previews+" one-day preview"+(previews===1?"":"s"):"")+((data.five_day_previews||[]).length?" + "+(data.five_day_previews||[]).filter(r=>matches.some(g=>g.fixture.game_id===r.game_id)).length+" five-day model previews":"");
    }
    by("desk-day").addEventListener("change",render);
    by("desk-search").addEventListener("input",render);
    render();
    drawQuotedFuture();
    const runtime = data.runtime.filter(r=>r.season==="2026"&&r.population==="observed");
    by("runtime-policy").replaceChildren(...markets.map(m=>{
      const r=runtime.find(v=>v.market===m), tr=make("tr");
      if (!r) {tr.append(make("td",marketNames[m]),make("td","Not available in this receipt"));return tr;}
      for (const v of [marketNames[m],r.correct+"/"+r.graded,pct(r.correct,r.graded),r.matched_control_correct+"/"+r.graded,wilson(r.correct,r.graded)]) tr.append(make("td",v));
      return tr;
    }));
    const execution = by("execution-summary"), p=data.production || {};
    execution.append(make("span","LATEST COMPLETED OWNER RUN","eyebrow"),make("h3",p.run_id||data.snapshot.source_run||"See verified owner receipt"));
    if (Object.keys(p).length) {
      const values = [
        [p.stages_done ?? p.completed_stages ?? p.stages_completed ?? (typeof p.stages === "number" ? p.stages : undefined), p.stages_total ?? p.total_stages,"Stages"],
        [p.substages_done ?? p.completed_substages ?? p.substages_completed ?? p.substages, p.substages_total ?? p.total_substages,"Substages"],
        [p.scientific_done ?? p.scientific_tasks_completed, p.scientific_total ?? p.scientific_tasks_total,"Scientific tasks"]
      ];
      const metrics = make("div",null,"progress-metrics");
      for (const [done,total,label] of values) if (done !== undefined) { const node=make("div");node.append(make("strong",total!==undefined?Number(done).toLocaleString("en-US")+" / "+Number(total).toLocaleString("en-US"):Number(done).toLocaleString("en-US")),make("span",label));metrics.append(node); }
      if (metrics.childElementCount) execution.append(metrics);
      const completed=Number(values[1][0]), total=Number(values[1][1]);
      if (Number.isFinite(completed) && Number.isFinite(total) && total > 0) {
        const track=make("div",null,"progress-track"), fill=make("i");
        track.setAttribute("role","progressbar");track.setAttribute("aria-label","Completed production substages");
        track.setAttribute("aria-valuemin","0");track.setAttribute("aria-valuemax",String(total));track.setAttribute("aria-valuenow",String(completed));
        fill.style.width=Math.max(0,Math.min(100,100*completed/total))+"%";
        track.append(fill);execution.append(track);
      }
      execution.append(make("p",p.summary||"Available scientific work completed. Outstanding source evidence is preserved for a later invocation."));
      const science=data.progress?.science || p.scientific_counts;
      if (science) execution.append(make("p",Number(science.new||0).toLocaleString("en-US")+" newly recorded scientific tasks · "+Number(science.reused||0).toLocaleString("en-US")+" reused · "+Number(p.new_estimator_fits||0).toLocaleString("en-US")+" new estimator fits.","small"));
      const invocation=data.progress?.invocation || p.invocation_counts;
      if (invocation) {
        const account=make("div",null,"task-accounting"), totalTasks=Number(invocation.tasks||0);
        const rows=[["Completed",Number(invocation.done||0),"complete"],["Source evidence unavailable",Number(invocation.blocked||0),"source"],["Deferred source tasks",Number(invocation.deferred||0),"deferred"],["Execution failures",Number(invocation.failed||0),"failure"]];
        const accounted=rows.reduce((sum,row)=>sum+row[1],0);
        account.append(make("h4","Invocation accounting · "+accounted.toLocaleString("en-US")+" / "+totalTasks.toLocaleString("en-US")));
        const counts=make("div",null,"task-counts");
        for(const [label,count,cls] of rows){const item=make("div",null,"task-count "+cls);item.append(make("strong",count.toLocaleString("en-US")),make("span",label));counts.append(item);}
        account.append(counts,make("p","These are task dispositions. Every registered task is accounted for; source evidence gaps remain separate from completed science and execution failures.","small"));
        execution.append(account);
      }
      if (Array.isArray(p.stages)) {
        const stages=make("div",null,"deadline-counts");
        p.stages.forEach((stage,i)=>stages.append(make("span",(i+1)+". "+stage.stage+" · "+stage.done+"/"+stage.total_substages)));
        execution.append(stages);
      }
      const progress = data.progress;
      if (progress?.run_id===p.run_id && Array.isArray(progress.steps)) {
        const detail=make("details",null,"stage-history");
        detail.append(make("summary","Inspect all "+progress.completed_substages+" / "+progress.total_substages+" completed substages"));
        detail.append(make("p","A dated record of the completed production invocation. The current quote capture and new research study have their own clocks.","small"));
        for (const [index,stage] of progress.stages.entries()) {
          const group=make("details",null,"stage-group");
          group.append(make("summary",(index+1)+". "+stage.stage+" · "+stage.done+" / "+stage.total_substages+" complete"));
          for (const step of progress.steps.filter(s=>s.stage_index===index+1)) {
            const row=make("div",null,"completed-step");
            row.append(make("span",String(step.index).padStart(2,"0")+" / "+progress.total_substages,"step-number"),make("span",step.substage),make("span",shortTime(step.completed_utc),"step-clock"));
            group.append(row);
          }
          detail.append(group);
        }
        const link=make("a","Download completed stage and counter evidence","text-link");link.href="current-stage-progress.json";detail.append(link);
        execution.append(detail);
      }
      if (p.source_evidence_gaps!==undefined) execution.append(make("p","Source recovery queue · "+p.source_evidence_gaps+" evidence gaps and "+p.source_deferred+" deferred jobs. These archived source tasks are counted separately from current-season fixture coverage; they do not indicate a failed invocation.","small"));
      if (Array.isArray(p.historical_coverage)) {
        const details=make("details");details.append(make("summary","Earlier-season target coverage and the proven-best limit"));
        details.append(make("p","2024 has no verified Kalshi targets in the recovered panel. 2025 remains partial. The independent two-season model ranking therefore remains provisional.","small"));
        for(const year of ["2024","2025"]) {
          const line=markets.map(m=>{const r=p.historical_coverage.find(v=>String(v.season)===year&&v.market===m);return marketNames[m]+" "+(r?r.graded+"/"+r.rows:"unavailable");}).join(" · ");
          details.append(make("p",year+" · "+line,"small"));
        }
        execution.append(details);
      }
      if (p.completed_utc||p.verified_utc) execution.append(make("p","Completed / verified · "+time(p.completed_utc||p.verified_utc),"small"));
      if (p.package_sha256) execution.append(make("p","Executable used · "+p.package_sha256,"delivery-hash"));
    } else execution.append(make("p","The recovered production return is byte-verified. Its published historical ballots and already-issued picks are bound to this dashboard’s evidence receipt."));
    const productionLinks=make("div",null,"delivery-links");
    productionLinks.append(receiptLink("Completed run receipt","current-production-receipt.json"),receiptLink("Stage and substage log","current-stage-progress.json"));
    execution.append(productionLinks);

    const q=data.qualification || {}, delivery=data.delivery || {}, release=by("release-summary");
    const files=deliveredFiles(q,delivery), command=guardedOwnerCommand(q,delivery,files);
    release.append(make("span","QUALIFIED PACKAGE FOR OWNER LAUNCH","eyebrow"),make("h3","Executable, source and launch command"));
    if (p.package_sha256 && q.sha256) release.append(make("p",p.package_sha256===q.sha256 ? "The completed owner run above used these exact executable bytes. Use this package for the next invocation." : "The completed owner run above used a different executable. This is the qualified replacement for the next invocation.","small"));
    if (delivery.qualification_summary || q.summary) release.append(make("p",delivery.qualification_summary || q.summary));
    if (q.sha256) release.append(make("p", "Executable SHA-256 · "+q.sha256,"delivery-hash"));
    if (q.verified_utc) release.append(make("p","Qualification verified · "+time(q.verified_utc),"small"));
    const installedAt=delivery.verified_utc || q.space_installation_utc;
    if (installedAt) release.append(make("p","Owner Space readback · "+time(installedAt),"small"));
    if (files.length) {
      release.append(make("h4","Files in your Space"));
      const list=make("ul",null,"delivery-files");
      for (const file of files) {
        const item=make("li"), heading=make("div",null,"delivery-file-heading");
        heading.append(make("code",file.name));
        if (file.bytes !== undefined) heading.append(make("span",file.bytes.toLocaleString("en-US")+" bytes","small"));
        item.append(heading);
        if (file.role) item.append(make("span",file.role,"small"));
        if (file.sha256) item.append(make("code","SHA-256 · "+file.sha256,"delivery-hash"));
        list.append(item);
      }
      release.append(list);
    }
    if (command) {
      const launch=make("section",null,"owner-launch");
      launch.append(make("h4","Run in your SageMaker Space terminal"),make("p","This checks the guarded launcher’s SHA-256. The launcher verifies the executable before starting the next main run.","small"));
      const pre=make("pre"), code=make("code",command);pre.append(code);launch.append(pre);
      const copy=make("button","Copy launch command","button dark");copy.type="button";
      const status=make("span","","copy-status");status.setAttribute("role","status");status.setAttribute("aria-live","polite");
      copy.addEventListener("click",async()=>{
        try {await navigator.clipboard.writeText(command);status.textContent="Command copied.";}
        catch {status.textContent="Select and copy the command above.";}
      });
      launch.append(copy,status);release.append(launch);
    }
    const links=make("div",null,"delivery-links");
    links.append(receiptLink("Qualification receipt","qualified-owner.json"));
    const deliveryUrl=delivery.report_url || q.delivery_report_url || data.cycle?.delivery_report_url;
    if (deliveryUrl) links.append(receiptLink("Execution files and delivery details",deliveryUrl));
    else links.append(receiptLink("Installed file hashes","qualified-owner.json"));
    links.append(receiptLink("Latest completed run status","current-production-receipt.json"));
    release.append(links);
  }

  function drawQuotedFuture() {
    const target=by("future-picks");
    if(!target)return;
    const groups=new Map((data.future_schedule||[]).map(f=>[f.game_id,{fixture:f,issues:[]}]));
    for(const row of data.future_issues||[]) {
      if(!groups.has(row.game_id))groups.set(row.game_id,{fixture:row,issues:[]});
      groups.get(row.game_id).issues.push(row);
    }
    const values=[...groups.values()].sort((a,b)=>new Date(a.fixture.kickoff_utc)-new Date(b.fixture.kickoff_utc));
    const filter=by("future-search");
    const draw=()=>{
      const q=(filter?.value||"").trim().toLowerCase();
      const shown=values.filter(g=>!q||[g.fixture.away,g.fixture.home,g.fixture.game_id].join(" ").toLowerCase().includes(q));
      target.replaceChildren(...shown.map(gameCard));
      if(!shown.length)target.append(make("p",values.length?"No additional fixtures match this filter.":"This edition contains no additional quoted fixture outside the eight-date board. Every later scheduled fixture remains in the all-weeks view.","empty"));
      by("future-count").textContent=shown.length+" additional fixtures · "+shown.reduce((sum,g)=>sum+g.issues.length,0)+" issued selections";
    };
    filter?.addEventListener("input",draw);draw();
  }

  function drawDeadlines() {
    const selected = new URLSearchParams(location.search);
    if (["strict","ontime-first","nearest"].includes(selected.get("basis"))) by("deadline-rule").value=selected.get("basis");
    if (markets.includes(selected.get("market"))) by("deadline-market").value=selected.get("market");
    function horizons(previous) {
      const rule=by("deadline-rule").value, options=[...new Set(data.coverage.filter(r=>r.price_rule===rule).map(r=>r.deadline))];
      const order=["T-5d","T-1d","T-1h","T-15m at/before","T-15m exact","T-15m certified","T-15m"];
      options.sort((a,b)=>order.indexOf(a)-order.indexOf(b));
      by("deadline-time").replaceChildren(...options.map(v=>new Option(names[v],v)));
      by("deadline-time").value=options.includes(previous)?previous:rule==="strict"?"T-15m exact":"T-15m";
    }
    horizons(selected.get("deadline"));
    function draw() {
      const rule=by("deadline-rule").value,horizon=by("deadline-time").value,market=by("deadline-market").value;
      const row=data.coverage.find(r=>r.price_rule===rule&&r.deadline===horizon&&r.market===market);
      const ranks=data.ranks.filter(r=>r.population===rule&&r.deadline===horizon&&r.market===market).sort((a,b)=>+a.rank-+b.rank);
      const note=rule==="strict"?"Only observations meeting the deadline are admitted. Exact T−15 requires that instant; certified exact also proves the menu-wide choice. Every model uses the same target contracts as its matched control.":rule==="ontime-first"?"The latest qualifying price at or before the target is preferred. The first later pregame observation is used only when no timely pair exists. Later quotes retain their signed distance and do not become exact-cutoff evidence.":"The closest recorded pregame observation may fall before or after the target. A later price can change the comparison; its distance remains visible in the per-game ledger.";
      by("deadline-note").textContent=note;
      const c=+row.correct,n=+row.graded,k=+row.matched_control_correct,gap=Math.max(0,Math.ceil(.7*n)-c);
      const cards=[
        ["Best observed policy",pct(c,n),c+"/"+n+" correct",gap?gap+" more correct for 70%":"70% reached on this panel",row.leader],
        ["Matched shorter-payout control",pct(k,n),k+"/"+n+" correct","95% Wilson interval "+wilson(c,n)+" for the model","Each policy buys a side of the same selected contract."],
        ["Verified price coverage",row.priced+"/"+row.fixtures,row.graded+" graded · "+row.ungraded+" ungraded",row.later+" later pregame prices",row.missing_price+" fixtures without a qualifying price"]
      ];
      by("deadline-metrics").replaceChildren(...cards.map(([title,value,count,note,detail])=>{const card=make("article",null,"scorecard");card.append(make("span",title),make("div",value,"metric-main smaller"),make("p",count),make("p",note,"small"),make("p",detail,"model-name"));return card;}));
      by("deadline-ranks").replaceChildren(...ranks.map(r=>{const tr=make("tr"),rank=make("td"),model=make("td");rank.append(make("span",r.rank,"rank-badge"));model.append(make("strong",r.model),make("small",r.inputs),make("small","Distinct vote record · "+r.vote_record));const description=data.model_details?.ranked_ballots?.[r.vote_record];if(description){const detail=make("details",null,"model-details");detail.append(make("summary","Feature families and weekly training"));for(const field of ["inputs","smoothing","history","training","selection"])if(description[field])detail.append(make("small",description[field]));model.append(detail);}tr.append(rank,model,make("td",r.correct+"/"+r.graded),make("td",pct(r.correct,r.graded)),make("td",r.control_correct+"/"+r.graded),make("td",r.independent_graded));return tr;}));
      by("deadline-ledger").href="season-review.html?"+new URLSearchParams({basis:rule,deadline:horizon,market:market}).toString();
      const params=new URLSearchParams({basis:rule,deadline:horizon,market:market});
      if (location.protocol!=="file:") history.replaceState(null,"","?"+params.toString()+location.hash);
    }
    by("deadline-rule").addEventListener("change",()=>{horizons(by("deadline-time").value);draw();});
    by("deadline-time").addEventListener("change",draw);by("deadline-market").addEventListener("change",draw);draw();
    const hs=["T-5d","T-1d","T-1h","T-15m at/before","T-15m exact","T-15m certified"];
    by("coverage-summary").replaceChildren(...hs.map(h=>{const tr=make("tr");tr.append(make("td",names[h]));for(const m of markets){const r=data.coverage.find(x=>x.price_rule==="strict"&&x.deadline===h&&x.market===m),td=make("td",null,"coverage-cell");td.append(make("b",r.correct+"/"+r.graded+" · "+pct(r.correct,r.graded)),make("small","Kalshi "+r.matched_control_correct+"/"+r.graded),make("small",r.priced+"/193 priced · "+r.ungraded+" ungraded"));tr.append(td);}return tr;}));
    by("early-gaps").replaceChildren(...data.gaps.map(r=>{const tr=make("tr");for(const v of [r.game_id.split("_").slice(-2).join(" at "),marketNames[r.market],names[r.deadline],r.finding])tr.append(make("td",v));return tr;}));
    if(by("variant-catalog")) by("variant-catalog").replaceChildren(...(data.model_details?.variants||[]).map(r=>{const tr=make("tr");for(const value of [r.label,r.inputs,r.smoothing,r.history])tr.append(make("td",value));return tr;}));
  }
  if (document.body.dataset.page==="desk") drawDesk();
  if (document.body.dataset.page==="deadlines") drawDeadlines();
})();

