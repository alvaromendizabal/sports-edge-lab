(() => {
  const frame = document.querySelector('[data-nba-board]');
  if (!frame) return;
  const status = frame.querySelector('[data-board-clock]');
  const cards = frame.querySelector('[data-board-fixtures]');
  const markets = ['winner', 'spread', 'total'];
  const ptClock = new Intl.DateTimeFormat('en-US', {timeZone: 'America/Los_Angeles', hour: 'numeric', minute: '2-digit', second: '2-digit', timeZoneName: 'short'});
  const localDay = new Intl.DateTimeFormat('en-US', {timeZone: 'America/Los_Angeles', weekday: 'long', month: 'short', day: 'numeric'});
  const make = (tag, value, cls) => {
    const e = document.createElement(tag);
    if (value !== null && value !== undefined) e.textContent = value;
    if (cls) e.className = cls;
    return e;
  };
  const clock = s => s && Number.isFinite(Date.parse(s)) ? ptClock.format(new Date(s)) : '';
  const pl = n => n === 1 ? 'fixture' : 'fixtures';
  const percentage = n => Number.isFinite(Number(n)) && n !== '' && n != null ? (100 * n).toFixed(1) + '%' : '';
  const prettyPrice = s => s != null && s !== '' && Number.isFinite(Number(s)) ? '$' + Number(s).toFixed(2) : '';
  function parseCsv(text) {
    const rows = []; let fields = [], field = '', quoted = false;
    for (let i = 0; i < text.length; i++) {
      const c = text[i];
      if (c === '"') {
        if (quoted && text[i+1] === '"') { field += '"'; i++; } else { quoted = !quoted; }
      } else if (!quoted && c === ',') { fields.push(field); field = ''; }
      else if (!quoted && c === '\n') { fields.push(field); rows.push(fields); fields = []; field = ''; }
      else if (c !== '\r' || quoted) field += c;
    }
    if (field || fields.length) { fields.push(field); rows.push(fields); }
    const columns = rows.shift() || [];
    return rows.map(cells => Object.fromEntries(columns.map((name, i) => [name, cells[i]])));
  }
  const conditional = new Map();
  function marketRow(r, m) {
    const wrapper = make('div');
    wrapper.append(make('dt', m[0].toUpperCase() + m.slice(1)));
    const detail = make('dd');
    if (r[m + '_pick'] && r[m + '_buy_ask'] !== '' && r[m + '_buy_ask'] != null) {
      detail.append(make('strong', r[m + '_pick']));
      detail.append(make('span', [percentage(r[m + '_probability']), prettyPrice(r[m + '_buy_ask'])].filter(Boolean).join(' · '), 'board-number'));
      detail.append(make('small', ['Quote ' + clock(r[m + '_quote_utc']), 'issued ' + clock(r[m + '_issue_utc'])].join(' · ')));
      if ((r[m + '_status'] || '').startsWith('Best observed at this quote time')) detail.append(make('small', r[m + '_status']));
    } else {
      if (m === 'winner' && r.sport_winner) detail.append(make('strong', [r.sport_winner, percentage(r.sport_win_probability), 'team forecast'].filter(Boolean).join(' · ')));
      detail.append(make('small', r[m + '_status'] || 'Input not recorded for this fixture.'));
      const note = conditional.get(r.game_id + '/' + m);
      if (note) detail.append(make('small', note.conditional_outlook + ' Forecast issued ' + clock(note.conditional_issued_utc) + '.'));
    }
    wrapper.append(detail);
    return wrapper;
  }
  function show(board) {
    const rows = board?.windows?.upcoming;
    if (!Array.isArray(rows) || rows.some(r => typeof r !== 'object' || !r.date_pt || !r.game_id)) return;
    const dayGroups = new Map();
    for (const r of rows) {
      if (!dayGroups.has(r.date_pt)) dayGroups.set(r.date_pt, []);
      dayGroups.get(r.date_pt).push(r);
    }
    const result = document.createDocumentFragment();
    for (const [day, group] of [...dayGroups].sort(([a], [b]) => a.localeCompare(b))) {
      const block = make('details'); block.open = !result.childElementCount;
      const title = make('summary', localDay.format(new Date(day + 'T19:00:00Z')));
      title.append(make('span', group.length + ' ' + pl(group.length)));block.append(title);
      const grid = make('div', null, 'cards');
      for (const r of group) {
        const card = make('article');
        card.append(make('p', r.scheduled_start_pt || clock(r.scheduled_start_utc), 'time'));
        card.append(make('h4', [r.away_team || 'Away team TBD', r.home_team || 'Home team TBD'].join(' at ')));
        const picks = make('dl'); markets.forEach(m => picks.append(marketRow(r,m))); card.append(picks); grid.append(card);
      }
      block.append(grid);result.append(block);
    }
    const issue = board.board_clock || board.board_generated_utc || board.issue_utc || rows[0]?.board_generated_utc;
    const counts = markets.map(m => rows.filter(r => r[m+'_pick'] && r[m+'_buy_ask'] != null && r[m+'_buy_ask'] !== '').length);
    status.textContent = 'Published ' + (clock(issue) || issue || '') + ' · ' + rows.length + ' official fixtures · ' + counts[0] + ' winner / ' + counts[1] + ' spread / ' + counts[2] + ' total executable picks';
    if (!rows.length) result.append(make('p', 'No fixtures in this eight-day board.'));
    cards.replaceChildren(result);
    frame.dataset.loaded = 'true';
  }
  Promise.all([
    fetch('board-status.json', {cache: 'no-store'}).then(r => r.ok ? r.json() : undefined),
    fetch('upcoming-markets.csv', {cache: 'no-store'}).then(r => r.ok ? r.text() : '').catch(() => '')
  ]).then(([board, marketCsv]) => {
    const clock = board?.board_generated_utc;
    for (const detail of parseCsv(marketCsv)) {
      if (detail.board_generated_utc === clock && detail.conditional_outlook)
        conditional.set(detail.game_id + '/' + detail.market, detail);
    }
    show(board);
  }).catch(() => {});
})();
