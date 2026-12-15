'use strict';
// Run from the repository root. Optional arguments replace the default HTML paths.
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const pages = process.argv.slice(2);
if (!pages.length) pages.push('docs/fbs/v17/index.html', 'docs/fbs/v17/editions/v194-prepared-20261212/index.html');

function extract(source, first, next) {
  const start = source.indexOf('function ' + first + '(');
  const end = source.indexOf('function ' + next + '(', start);
  assert(start >= 0 && end > start, 'Expected application functions: ' + first + ', ' + next);
  return source.slice(start, end);
}

function environment(models, limitation, source) {
  const elements = new Map(), rendered = [];
  const get = id => {
    if (!elements.has(id)) elements.set(id, {textContent: '', innerHTML: '', hidden: false, dataset: {}});
    return elements.get(id);
  };
  get('janus-model-input-details-registry').textContent = source.match(/<script[^>]+id="janus-model-input-details-registry"[^>]*>([\s\S]*?)<\/script>/)[1];
  const context = {
    view: {models, limitation},
    state: {market: 'winner', source: 'example', cutoff: 'T1H', track: 'example', mode: 'five'},
    provider: {sources: [{id: 'example', label: 'Example source'}], cutoffs: [{id: 'T1H', label: '1 hour'}], tracks: [{id: 'example', label: 'Example track'}]},
    title: {winner: 'Winner'}, $: get, H: String,
    document: {querySelectorAll() { return []; }},
    cardHTML(model, index) { rendered.push(model.publicId); return '<li>' + model.publicId + ':' + index + '</li>'; }
  };
  vm.createContext(context);
  return {context, get, rendered};
}

const missing = Array.from({length: 5}, (_, i) => ({publicId: 'example-policy-' + i, ownCall: {pick: null, state: 'missing'}}));
const withCall = model => ({...model, ownCall: {pick: 'Example Home', state: 'replay'}});
const cases = [
  {name: 'five policies with zero calls', models: missing, ranked: 5, calls: 0, missing: 5, policyGap: 0},
  {name: 'two calls and three missing calls', models: missing.map((m, i) => i < 2 ? withCall(m) : m), ranked: 5, calls: 2, missing: 3, policyGap: 0},
  {name: 'all five calls', models: missing.map(withCall), ranked: 5, calls: 5, missing: 0, policyGap: 0},
  {name: 'policy shortfall and call gap', models: missing.slice(0, 3).map((m, i) => i < 2 ? withCall(m) : m), ranked: 3, calls: 2, missing: 1, policyGap: 2},
  {name: 'no ranked policies', models: [], ranked: 0, calls: 0, missing: 0, policyGap: 5},
  {name: 'explicit limitation preserved', models: missing.map(withCall), ranked: 5, calls: 5, missing: 0, policyGap: 0, limitation: 'Example source clock is unresolved.'},
  {name: 'blank and absent call records', models: [{publicId: 'blank', ownCall: {pick: '  '}}, {publicId: 'absent'}, {publicId: 'valid', ownCall: {pick: 'Example Home'}}], ranked: 3, calls: 1, missing: 2, policyGap: 2}
];

let checked = 0;
for (const page of pages) {
  const source = fs.readFileSync(page, 'utf8');
  const code = extract(source, 'currentModels', 'chosenModel') + extract(source, 'renderModels', 'renderCoverage');
  const status = source.match(/const callCounts=ownCallCounts\(\);\$\('load-status'\)\.textContent=[^\n]+/);
  assert(status, 'Load status must count actual own calls');
  for (const test of cases) {
    const models = JSON.parse(JSON.stringify(test.models));
    for (const model of models) { if (model.ownCall) Object.freeze(model.ownCall); Object.freeze(model); }
    Object.freeze(models);
    const env = environment(models, test.limitation, source);
    vm.runInContext(code + ';renderModels();', env.context);
    assert.equal(env.get('model-count').textContent, test.calls + ' / ' + test.ranked + ' own calls', test.name);
    assert(env.get('model-basis').textContent.endsWith(test.ranked + ' / 5 ranked policies'), test.name);
    assert.equal(env.get('panel-limitation').hidden, !(test.missing || test.policyGap || test.limitation), test.name);
    const gap = env.get('panel-limitation').textContent;
    if (test.missing) assert(gap.includes(test.missing + ' ranked ' + (test.missing === 1 ? 'policy has' : 'policies have') + ' no own call'), test.name);
    if (test.policyGap) assert(gap.includes(test.policyGap + ' ranked policy ' + (test.policyGap === 1 ? 'slot is' : 'slots are') + ' unavailable'), test.name);
    if (test.limitation) assert(gap.startsWith(test.limitation), test.name);
    assert.deepEqual(env.rendered, models.map(model => model.publicId), 'Every policy card remains present and ordered');
    env.context.next = {limitation: test.limitation, fixture: {away: 'Example Away', home: 'Example Home'}};
    vm.runInContext(status[0], env.context);
    assert(env.get('load-status').textContent.startsWith(test.calls + ' / ' + test.ranked + ' own-policy calls · Example Away at Example Home.'), test.name);
    checked++;
  }
}
console.log(JSON.stringify({status: 'PASS', suite: 'own-call-counts', pages: pages.length, cases: checked}));
