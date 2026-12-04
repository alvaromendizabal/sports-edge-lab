/* Render one immutable public example per owner from the first issued game
   with a primary market selection; use the same SVG as the card download. */
'use strict';
const fs=require('node:fs'),path=require('node:path'),{createHash}=require('node:crypto');
const docs=path.resolve(__dirname,'../../docs/ncaa');
const status=JSON.parse(fs.readFileSync(path.join(docs,'owner_execution_status.json')));
const ref=status.observed_board;
if(ref){
  const bytes=fs.readFileSync(path.join(docs,ref.path));
  if(bytes.length!==ref.bytes||createHash('sha256').update(bytes).digest('hex')!==ref.sha256)throw Error('Invalid observed-board pin');
  globalThis.NCAAShareCardPresentation=require(path.join(docs,'share_cards_presentation.js'));
  const boards=require(path.join(docs,'owner_boards.js')),data=JSON.parse(ref.encoding==='gzip'?require('node:zlib').gunzipSync(bytes):bytes);
  boards.validateObservedPayload(data,ref);
  for(const owner of ['ncaam','ncaaw']){
    const current=boards.withWeeklyMarkets(boards.withScheduleRevisions(data,status.schedule_revisions,ref.sha256),status.weekly_market_updates,ref.sha256);
    const issued=current.games.filter(g=>g.league===owner&&g.research_context?.pregame_issue?.as_issued);
    if(!issued.length)continue;
    issued.sort((a,b)=>a.event_time.localeCompare(b.event_time)||String(a.event_id).localeCompare(String(b.event_id)));
    const game=issued.find(g=>g.research_context.primary_market_selections?.spread?.additional_issue&&g.research_context.primary_market_selections?.total?.additional_issue)||issued.find(g=>g.research_context.primary_market_selections?.spread&&g.research_context.primary_market_selections?.total)||issued[0];
    fs.writeFileSync(path.join(docs,owner+'_weekly_issue.svg'),boards.gameSvg(game,data,owner));
  }
}
