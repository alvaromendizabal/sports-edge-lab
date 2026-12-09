(function () {
  'use strict';
  const review = window.SEASON_REVIEW;

  const byId = id => document.getElementById(id);
  const esc = value => String(value ?? '').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const label = market => ({winner:'Winner',spread:'Spread',total:'Total'})[market];
  const rate = (n,d) => d ? (100*Number(n)/Number(d)).toFixed(2)+'%' : '—';
  const fraction = (n,d) => esc(n)+'/'+esc(d);
  const rankTable = rs => '<div class="scroll"><table class="study-table"><thead><tr><th>Rank and model</th><th>Correct / graded</th><th>Fixed Kalshi</th><th>Direct / fallback</th><th>Independent grades</th></tr></thead><tbody>'+rs.map(r=>'<tr><th scope="row"><span class="study-rank">'+r.rank+'</span>'+esc(r.candidate)+'<details><summary>Features and model information</summary><p>'+esc(r.family)+'. '+esc(r.feature_set)+'</p></details></th><td><b>'+fraction(r.correct,r.graded)+'</b><small>'+rate(r.correct,r.graded)+'</small></td><td>'+fraction(r.control_correct,r.graded)+'</td><td>'+esc(r.direct)+' / '+esc(r.fallback)+'</td><td>'+esc(r.independent_graded)+'</td></tr>').join('')+'</tbody></table></div>';
  function render() {
    const horizon=byId('study-horizon').value, mode=byId('study-mode').value;
    byId('population-wrap').hidden=horizon!=='T-15m'||mode!=='strict';
    const lane=mode==='strict'?(horizon==='T-15m'?byId('study-lane').value:'observed'):'actual';
    const match=r=>r.horizon===horizon&&r.lane===lane;
    const records=review.rows.filter(match);
    const timed=mode==='strict';
    byId('study-timing').textContent=timed? (lane==='certified'?'Exact target with evidence sufficient to verify the selected pair against the market menu.':lane==='exact'?'The snapshot matches kickoff minus 15 minutes exactly.':'Only quotes captured at or before the selected cutoff count. A later quote cannot fill a strict historical grade.') : (mode==='nearest'?'Quotes on either side of the target can qualify. All were available before kickoff.':'An on-time quote has priority. If one is unavailable, the earliest documented later pregame quote can qualify.');
    const unpack = (market) => records.filter(r=>r.design===mode&&r.market===market).sort((a,b)=>Number(a.rank)-Number(b.rank));
    const native = unpack('winner');
    const two=records.filter(r=>r.design===mode+' team YES'&&r.market==='winner').sort((a,b)=>Number(a.rank)-Number(b.rank));
    const alternate = horizon!=='T-15m' && two.length && Number(two[0].graded)>Number(native[0]?.graded||0);
    const ticketRows=review.rows.filter(r=>r.design==='winner ticket '+mode && r.horizon===horizon && r.lane==='actual').sort((a,b)=>Number(a.rank)-Number(b.rank));
    const showTickets=ticketRows.length && !['exact','certified'].includes(lane);
    const primary = Object.fromEntries(['winner','spread','total'].map(m=>[m,m==='winner'&&showTickets?ticketRows:m==='winner'&&alternate?two:unpack(m)]));
    const title = r => r?.design.startsWith('winner ticket ')?'Matched winner tickets':r?.design.endsWith('team YES')?'Two team YES tickets':'Same native ticker';
    byId('study-summary').innerHTML=Object.entries(primary).map(([m,rs])=>{
      const r=rs[0];if(!r)return '<article><span>'+label(m)+'</span><strong>0 graded</strong></article>';
      const origin=review.origins[[r.design,r.horizon,r.lane,m].join('|')]||{};
      const accessible=Number(r.direct)===0 && origin ? '<small>'+Object.entries(origin).map(([k,v])=>esc(v)+' '+esc(k.toLowerCase())).join(' · ')+'</small>' : '';
      const evidence='<small><b>'+esc(r.direct)+' direct · '+esc(r.fallback)+' fallback</b></small>'+accessible;
      const gap=Math.max(0,Math.ceil(Number(r.graded)*.7-1e-10)-Number(r.correct));
      return '<article><span>'+label(m)+'</span><strong>'+rate(r.correct,r.graded)+'</strong><p>'+fraction(r.correct,r.graded)+' picks correct · Kalshi '+fraction(r.control_correct,r.graded)+'</p><div class="cv-leading"><small>'+esc(title(r))+'</small><b>'+esc(r.candidate)+'</b>'+evidence+'<small>'+(gap?gap+' more correct needed for 70%':'Reached the 70% accuracy target')+'</small></div></article>';
    }).join('');
    const other=showTickets?native:alternate?native:two;
    const tickets=(review.ticket_census||[]).find(r=>r.rule===mode && r.horizon===horizon);
    byId('study-native').innerHTML=(showTickets&&tickets?'<div class="cv-team-highlight"><b>Winner source · '+fraction(tickets.priced,tickets.fixtures)+' fixtures</b><p>'+esc(tickets.two_team)+' two-team YES books · '+esc(tickets.native)+' same-ticker YES/NO books · '+esc(tickets.on_time)+' on time · '+esc(tickets.later_pregame)+' later pregame · '+esc(tickets.unpriced)+' unavailable · '+esc(tickets.ties)+' tie</p><a href="coverage.html">Open the individual purchased tickets and timing</a></div>':'')+(other.length?'<details class="study-alt"><summary>Winner comparison on '+esc(title(other[0]).toLowerCase())+' · '+fraction(other[0].correct,other[0].graded)+'</summary><p>The paired scope and fixed control follow these particular purchased contracts.</p>'+rankTable(other)+'</details>':'');
    byId('study-ranked').innerHTML=Object.entries(primary).map(([m,rs])=>{
      const first=rs[0];if(!first)return '';
      const matchLeader=r=>r.horizon===first.horizon&&r.lane===first.lane;
      const gain=review.improvements.find(r=>matchLeader(r)&&r.design===first.design&&r.market===m);
      const scope=review.scope.find(r=>matchLeader(r)&&r.design===first.design&&r.market===m);
      const context=scope?esc(first.graded)+' binary grades across 193 completed games · '+esc(scope.settings)+' new challenger settings':'';
      const weekly=gain&&gain.frozen_weekly_correct!==''?'Earlier-settled weekly challenger selection '+fraction(gain.frozen_weekly_correct,gain.graded)+'. ':'';
      const previous=gain?'New study leader '+fraction(gain.new_best,gain.graded)+' and prior leader '+fraction(gain.previous_best,gain.graded)+'.':'';
      return '<section class="study-market"><header><h2>'+label(m)+'</h2><p>'+context+'</p></header>'+rankTable(rs)+'<p>'+weekly+previous+'</p></section>';
    }).join('');
    const future=review.future.filter(r=>match(r)&&r.design===mode);
    const unique=new Map(future.map(r=>[[r.game_id,r.market].join('|'),r]));
    const forwardRows=Array.from(unique.values());
    const atDeadline=forwardRows.filter(r=>Date.parse(r.issue_utc)<=Date.parse(r.target_utc)).length;
    byId('study-future').innerHTML=unique.size?'<section class="study-market"><h2>Upcoming picks from a new leading policy</h2><p>'+atDeadline+'/'+unique.size+' were issued by the selected target. '+(unique.size-atDeadline)+' used historical cutoff quotes and were issued later, while the games were still upcoming.</p><div class="scroll"><table><thead><tr><th>Game</th><th>Market and pick</th><th>Target UTC</th><th>Quoted UTC</th><th>Issued UTC</th></tr></thead><tbody>'+Array.from(unique.values(),r=>'<tr><th>'+esc(r.game_id.split('_').slice(-2).join(' at '))+'</th><td>'+label(r.market)+' · '+esc(r.pick)+'</td><td>'+esc(r.target_utc)+'</td><td>'+esc(r.quote_utc)+'</td><td>'+esc(r.issue_utc)+'</td></tr>').join('')+'</tbody></table></div></section>':'';
  }
  ['study-mode','study-horizon','study-lane'].forEach(id=>byId(id).addEventListener('change',render));
  const requested=new URLSearchParams(location.search).get('horizon');
  if(requested && [...byId('study-horizon').options].some(o=>o.value===requested))byId('study-horizon').value=requested;
  render();
}());
