'use strict';
// Executes the actual compiled scripts with a minimal DOM. This verifies data,
// filters and export wiring; PNG rasterization/visual layout need a real browser.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const html = fs.readFileSync(process.argv[2], 'utf8');
const scripts = [...html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)].map(m => m[1]).filter(Boolean);
const nodes = new Map(), initial = {league: 'all', view: 'week', search: '', sort: 'time'};
const downloads = [], blobs = new Map();
class OfflineURL extends URL {
  static createObjectURL(blob) { const id = 'blob:saved-' + blobs.size; blobs.set(id, blob); return id; }
  static revokeObjectURL() {}
}
const document = {
  getElementById(id) {
    if (!nodes.has(id)) nodes.set(id, {value: initial[id] || '', innerHTML: '', textContent: '', handlers: {}, option: {},
      addEventListener(name, callback) { this.handlers[name] = callback; }, querySelector() { return this.option; }});
    return nodes.get(id);
  },
  body: {append() {}},
  createElement(type) {
    assert.equal(type, 'a');
    return {style: {}, remove() {}, click() { downloads.push({name: this.download, blob: blobs.get(this.href)}); }};
  }
};
const context = vm.createContext({document, URL: OfflineURL, Blob, setTimeout: fn => fn(),
  location: {origin: 'null', pathname: '/saved.html'}});
for (const script of scripts) vm.runInContext(script, context);
const count = () => Number(nodes.get('count').textContent.split(' ')[0]);
assert.equal(count(), 712);
assert.match(nodes.get('serving-context').textContent, /Downloaded review.*deployment not asserted/);
nodes.get('league').value = 'ncaam'; vm.runInContext('render()', context); assert.equal(count(), 364);
nodes.get('league').value = 'ncaaw'; vm.runInContext('render()', context); assert.equal(count(), 348);
nodes.get('league').value = 'all'; nodes.get('view').value = 'all'; vm.runInContext('render()', context); assert.equal(count(), 3990);
nodes.get('view').value = 'completed'; vm.runInContext('render()', context); assert.equal(count(), 3274);
nodes.get('view').value = 'week'; nodes.get('search').value = 'TBD'; vm.runInContext('render()', context); assert.equal(count(), 3);
assert.match(nodes.get('cards').innerHTML, /401929278/);
assert.match(nodes.get('cards').innerHTML, /401929279/);
assert.match(nodes.get('cards').innerHTML, /401929280/);
assert.match(nodes.get('cards').innerHTML, /Unavailable/);
assert.equal(nodes.get('sort').option.disabled, true);
const currentData = vm.runInContext('JSON.stringify(D)', context);
nodes.get('download-review-data').handlers.click();
const status = {textContent: ''}, button = {disabled: false, textContent: 'Download SVG',
  dataset: {downloadCard: 'ncaam:espn:event:401929278', exportFormat: 'svg'},
  closest() { return {querySelector() { return status; }}; }};
(async () => {
  assert.equal(await downloads[0].blob.text(), currentData);
  await nodes.get('cards').handlers.click({target: {closest() { return button; }}});
  assert.match(downloads[1].name, /401929278\.svg$/);
  const svg = await downloads[1].blob.text();
  assert.match(svg, /La Salle Explorers/); assert.match(svg, /at TBD/);
  assert.match(svg, /width="1080" height="1920"/);
  assert.match(svg, /Unavailable/); assert.match(status.textContent, /SVG prepared/);
  assert.match(svg, /R58 · main run failed/);
  assert.equal(vm.runInContext('JSON.stringify(D)', context), currentData);
  const display = JSON.parse(vm.runInContext('JSON.stringify(currentCardDisplay())', context));
  const saved = JSON.parse(currentData);
  assert.equal(display.source_projection.release_label, 'R58 · main run failed');
  display.source_projection.release_label = saved.source_projection.release_label;
  assert.deepEqual(display, saved);
  const metadata = JSON.parse(svg.match(/<metadata(?:\s[^>]*)?>([\s\S]*?)<\/metadata>/)[1]
    .replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&'));
  const expected = saved.games.find(c => c.event_id === button.dataset.downloadCard);
  assert.equal(metadata.event_time, expected.event_time);
  assert.equal(metadata.source_observed_at, expected.source_observed_at);
  assert.equal(metadata.forecast_data_asof_utc, saved.asof_utc);
  assert.equal(button.disabled, false);
  console.log(JSON.stringify({status: 'PASS_ACTUAL_COMPILED_SCRIPT_AND_SVG_DOWNLOAD',
    visible: 3990, week: 712, completed: 3274, menWeek: 364, womenWeek: 348,
    unresolved: 3, exactJsonDownload: true, svgDownload: true,
    pngRasterizationVerified: false, browserVisualReview: false}));
})().catch(error => { console.error(error); process.exitCode = 1; });
