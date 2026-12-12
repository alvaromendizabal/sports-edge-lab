(function(root){
  'use strict';
  const CUTOFFS=[['T5D','T−5d',7200],['T2D','T−2d',2880],['T1D','T−1d',1440],['T2H','T−2h',120],['T1H','T−1h',60],['T45M','T−45m',45],['T30M','T−30m',30],['T15M','T−15m',15],['T10M','T−10m',10],['T5M','T−5m',5]];
  const TRACKS={historical_validation:'Historical validation',season_selected_replay:'Season-selected replay',earlier_only_locks:'Earlier-only locks',earlier_only_replay:'Earlier-only lock reconstruction',verified_forward:'Verified forward issues',nearest_observation_replay:'Nearest-observation replay',preview:'Preview'};
  const EXACT=['model_id','model_version','market','source','cutoff','track','season','product','contract_design','grading_rules','timing_basis'];
  const time=v=>v?Date.parse(v):NaN;
  const hasGrade=r=>typeof r.correct==='boolean' && !['push','void','pending','ungraded','missing'].includes(r.grade_status);
  const meaningful=v=>v!==null && v!==undefined && v!=='';
  function sameIdentity(r,q){return EXACT.every(k=>meaningful(q[k]) && r[k]===q[k]);}
  const hasPick=r=>r.grade_status!=='missing'&&(meaningful(r.pick)||meaningful(r.selected_team_id));
  function splitSide(r,team){if(r.market==='total'){const s=String(r.total_direction||r.side||r.pick||'').toLowerCase();return /\bover\b/.test(s)?'over':/\bunder\b/.test(s)?'under':'unresolved';}return r.selected_team_id?r.selected_team_id===team?'for':'against':'unresolved';}
  function stats(rows,allCount){
    const graded=rows.filter(hasGrade),wins=graded.filter(r=>r.correct).length,matched=graded.filter(r=>typeof r.control_correct==='boolean');
    const picks=rows.filter(hasPick).length;
    return {picks,rows:rows.length,frequency:allCount?picks/allCount:null,correct:wins,graded:graded.length,losses:graded.length-wins,accuracy:graded.length?wins/graded.length:null,direct:rows.filter(r=>r.route==='direct').length,fallback:rows.filter(r=>r.route==='fallback').length,direct_graded:graded.filter(r=>r.route==='direct').length,direct_correct:graded.filter(r=>r.route==='direct'&&r.correct).length,fallback_graded:graded.filter(r=>r.route==='fallback').length,fallback_correct:graded.filter(r=>r.route==='fallback'&&r.correct).length,control_correct:matched.filter(r=>r.control_correct).length,control_graded:matched.length,matched_model_correct:matched.filter(r=>r.correct).length,pushes:rows.filter(r=>r.grade_status==='push').length,voids:rows.filter(r=>r.grade_status==='void').length,pending:rows.filter(r=>r.grade_status==='pending'||r.prediction_state==='pending').length,missing:rows.filter(r=>!hasPick(r)).length,ungraded:rows.filter(r=>!hasGrade(r)&&!['push','void','pending','missing'].includes(r.grade_status)).length};
  }
  function history(records,games,query){
    const gm=games instanceof Map?games:new Map(games.map(g=>[g.id,g]));
    const asof=time(query.as_of),selected=String(query.selected_game_id||''),exclude={selected_game:0,future_game:0,result_unavailable:0,invalid_issue:0,identity:0,other_team:0,duplicates:0,superseded:0,ambiguous_target:0};
    const rows=[],candidates=[];
    for(const r of records){
      if(r.sport && r.sport!=='ncaaw'){exclude.identity++;continue;}
      if(!sameIdentity(r,query)){exclude.identity++;continue;}
      const g=gm.get(r.game_id); if(!g || ![g.away_id,g.home_id].includes(query.team_id)){exclude.other_team++;continue;}
      if(String(r.game_id)===selected){exclude.selected_game++;continue;}
      if(Number.isFinite(asof) && (!Number.isFinite(time(g.start_utc))||time(g.start_utc)>=asof)){exclude.future_game++;continue;}
      const forward=['verified_forward','earlier_only_locks'].includes(r.track);
      const resultAt=time(r.result_known_utc||g.result_known_utc);
      const visible={...r,_game:g};
      if(Number.isFinite(asof)&&Number.isFinite(resultAt)&&resultAt>asof){exclude.result_unavailable++;continue;}
      if(forward){
        if(!r.issue_verified || !r.original_receipt_verified || !r.issue_utc || !r.policy_frozen_utc || !r.calculated_utc || !r.input_available_utc || !r.quote_utc || !Number.isFinite(resultAt) || !(time(r.policy_frozen_utc)<=time(r.calculated_utc)&&time(r.input_available_utc)<=time(r.calculated_utc)&&time(r.quote_available_utc||r.quote_utc)<=time(r.calculated_utc)&&time(r.quote_utc)<=time(r.calculated_utc)&&time(r.calculated_utc)<=time(r.issue_utc)&&time(r.issue_utc)<=time(r.deadline_utc)&&time(r.issue_utc)<time(g.start_utc)&&time(r.issue_utc)<resultAt)){exclude.invalid_issue++;continue;}
      }else if(hasGrade(r)&&!Number.isFinite(resultAt)){visible._replay_result_clock=true;}
      candidates.push(visible);
    }
    // Exact target identity is independent of current rank. Corrections known after
    // the as-of clock cannot displace a prior grade. A missing revision clock is
    // displayed only as an explicitly labelled reconstruction.
    const unique=new Map(),ambiguous=new Set();
    for(const r of candidates){
      if(r.revision_known_utc && Number.isFinite(asof)&&time(r.revision_known_utc)>asof){exclude.superseded++;continue;}
      if(query.target_id && r.target_id!==query.target_id)continue;
      const key=[r.game_id,...EXACT.map(k=>r[k]||'')].join('|');
      if(ambiguous.has(key)){exclude.ambiguous_target++;continue;}
      const previous=unique.get(key);
      if(!previous){unique.set(key,r);continue;}
      if((previous.target_id||'')!==(r.target_id||'')){unique.delete(key);ambiguous.add(key);exclude.ambiguous_target+=2;continue;}
      const newClock=time(r.revision_known_utc||r.quote_utc),oldClock=time(previous.revision_known_utc||previous.quote_utc);
      if(Number.isFinite(newClock)&&(!Number.isFinite(oldClock)||newClock>oldClock))unique.set(key,r);
      exclude.duplicates++;
    }
    rows.push(...unique.values()); rows.sort((a,b)=>time(b._game.start_utc)-time(a._game.start_utc)||String(a.game_id).localeCompare(String(b.game_id)));
    const splits=query.market==='total'?['over','under']:['for','against'];
    const totalPicks=rows.filter(hasPick).length;
    const all=stats(rows,totalPicks),bySide=Object.fromEntries(splits.map(s=>[s,stats(rows.filter(r=>splitSide(r,query.team_id)===s),totalPicks)]));
    bySide.unresolved=stats(rows.filter(r=>splitSide(r,query.team_id)==='unresolved'),totalPicks);
    const eligible=[...gm.values()].filter(g=>[g.away_id,g.home_id].includes(query.team_id)&&String(g.id)!==selected&&(!Number.isFinite(asof)||time(g.start_utc)<asof)&&(!query.season||g.season===query.season||(!g.season&&query.season==='2026-27')));
    const seen=new Set(rows.map(r=>r.game_id));const missing=eligible.filter(g=>!seen.has(g.id));
    return {rows,all,bySide,excluded:exclude,invalid_query_fields:EXACT.filter(k=>!meaningful(query[k])),prior_fixtures:eligible.length,missing_fixtures:missing,replay_result_clock_count:rows.filter(r=>r._replay_result_clock).length};
  }
  const api={CUTOFFS,TRACKS,EXACT,time,meaningful,sameIdentity,hasGrade,splitSide,stats,history};
  root.JanusHistory=api;if(typeof module!=='undefined'&&module.exports)module.exports=api;
})(typeof globalThis!=='undefined'?globalThis:this);
