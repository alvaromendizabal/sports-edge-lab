/* Adds owner navigation without reading or rewriting embedded game records. */
(function(){'use strict';
  if(typeof document==='undefined')return;
  const esc=x=>String(x).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  async function install(){
    if(document.getElementById('ncaa-separate-owner-navigation'))return;
    const section=document.createElement('section');section.id='ncaa-separate-owner-navigation';section.className='ncaa-owner-navigation';section.setAttribute('aria-label','Separate NCAA owner dashboards');
    let status;try{const r=await fetch('owner_execution_status.json',{cache:'no-store'});if(r.ok)status=await r.json();}catch(error){/* Missing status remains pending. */}
    const state=owner=>{const row=status?.owners?.[owner],q=row?.qualification;return status?.schema==='sel.ncaa.separate_owner.execution_status.v1'&&row?.owner===owner&&q?.source_sha256===status?.canonical_source_sha256&&q?.status==='PASS'&&/^[0-9a-f]{64}$/.test(q?.receipt_sha256||'')&&q?.interruption_recovery_verified===true?'Runtime qualified · owner main awaiting launch':'Qualification receipt pending · main not launched';};
    section.innerHTML='<h2>Separate men’s and women’s Spread &amp; Totals boards</h2><p>The older R58 attempt and source snapshot below remain historical evidence. Runtime qualification is separate from a completed owner campaign or new forecasts.</p><div class="ncaa-owner-links">'+[['ncaam','men','NCAA men'],['ncaaw','women','NCAA women']].map(([owner,route,label])=>'<a href="'+route+'.html">'+label+'<span class="ncaa-owner-state">'+esc(state(owner))+'</span></a>').join('')+'</div>';
    (document.querySelector('main')||document.body).prepend(section);
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',install,{once:true});else install();
})();
