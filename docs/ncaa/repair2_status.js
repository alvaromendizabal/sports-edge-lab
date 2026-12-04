/* NCAA presentation only: retain saved data, provenance and binary selections. */
(function(root,factory){'use strict';const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;if(root)root.NCAARepair2Status=api;})(typeof globalThis==='object'?globalThis:this,function(){
  'use strict';
  const esc=value=>String(value??'Unavailable').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  function validateStatus(value){
    if(value?.schema!=='sel.ncaa.repair2.public_engineering_status.v1'||value?.owner!=='ncaa_basketball'||value?.product!=='Spread & Totals'||value?.repair_release!=='B063R58_REPAIR2')throw new Error('NCAA_REPAIR2_STATUS_SCOPE');
    if(value.science?.new_owner_fits!==0||value.science?.new_forecasts!==0||value.science?.main_run_launched!==false||value.native?.qualification_status!=='BLOCKED_AUTOMATIC_APPROVAL_REVIEW'||value.native?.installation_readback_verified!==false)throw new Error('NCAA_REPAIR2_STATUS_REQUIRES_NEW_RECEIPT');
    if(value.snapshot?.capture_completed_at!=='2026-12-01T19:15:30.818881Z'||value.snapshot?.data_refreshed_by_this_update!==false)throw new Error('NCAA_SAVED_SNAPSHOT_CLOCK_CHANGED');
    if(value.canonical_source_sha256!==null&&!/^[0-9a-f]{64}$/.test(value.canonical_source_sha256))throw new Error('NCAA_REPAIR2_SOURCE_HASH');
    return value;
  }
  function decorateCardSvg(svg,status){
    const value=validateStatus(status);
    if(typeof svg!=='string'||!svg.startsWith('<svg ')||!svg.includes('viewBox="0 0 1080 1920"')||!svg.endsWith('</svg>'))throw new Error('NCAA_PHONE_SVG_SCOPE');
    if(svg.includes('id="ncaa-repair2-stale-banner"'))throw new Error('NCAA_REPAIR2_CARD_ALREADY_DECORATED');
    const metadata={repair_release:value.repair_release,canonical_source_sha256:value.canonical_source_sha256,
      source_snapshot_preserved:true,data_refreshed:false,new_forecasts:0,new_owner_fits:0,
      snapshot_capture_completed_at:value.snapshot.capture_completed_at,native_qualification:value.native.qualification_status,
      original_saved_clock_metadata_unchanged:true};
    const badge='<metadata id="ncaa-repair2-display-status">'+esc(JSON.stringify(metadata))+'</metadata>'+
      '<g id="ncaa-repair2-stale-banner" font-family="Arial,Helvetica,sans-serif">'+
      '<rect x="48" y="1670" width="984" height="64" rx="8" fill="#263044" stroke="#efbd77"/>'+
      '<text x="64" y="1697" fill="#efbd77" font-size="20">Saved source: Dec 1, 2026 · 11:15 a.m. PT · not refreshed</text>'+
      '<text x="64" y="1722" fill="#e4eaf8" font-size="19">Repair2: local engineering verified · native qualification blocked</text></g>';
    // Reserve the release banner's space without covering the original binary
    // scoring statement immediately below it. This changes layout only.
    const laidOut=svg.replace(/(<text[^>]* y=")1740("[^>]*>Exact YES \/ NO choices · integer correct \/ settled<\/text>)/,
      '$11760$2');
    return laidOut.slice(0,-6)+badge+'</svg>';
  }
  return Object.freeze({validateStatus,decorateCardSvg});
});
