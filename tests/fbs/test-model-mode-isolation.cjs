'use strict';
// Run from the repository root. Inputs are actual renderer pages; models are invented.
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const pages = process.argv.slice(2);
if (!pages.length) pages.push('docs/fbs/v17/index.html', 'docs/fbs/v17/editions/v194-prepared-20261212/index.html');

function extract(source, name) {
  const start = source.indexOf('function ' + name + '(');
  assert(start >= 0, 'Expected application function: ' + name);
  const rest = source.slice(start);
  const next = rest.slice(1).search(/\n\s*(?:async )?function /);
  assert(next >= 0, 'Expected following function: ' + name);
  return rest.slice(0, next + 1);
}

function environment(source) {
  const elements = new Map();
  const get = id => {
    if (!elements.has(id)) elements.set(id, {hidden: false, innerHTML: '', textContent: '', dataset: {}});
    return elements.get(id);
  };
  get('janus-model-input-details-registry').textContent = source.match(/<script[^>]+id="janus-model-input-details-registry"[^>]*>([\s\S]*?)<\/script>/)[1];
  const buttons = ['five', 'pinned', 'split'].map(mode => ({dataset: {mode}, setAttribute(key, value) { this[key] = value; }}));
  const models = Array.from({length: 5}, (_, index) => Object.freeze({
    publicId: 'example-policy-' + (index + 1), alias: 'Example policy ' + (index + 1),
    policyVersion: 'example-v1', headVersion: 'example-h1', direction: 'example-direction',
    ownCall: Object.freeze({pick: 'Example own pick ' + (index + 1), state: 'example'}),
    stats: Object.freeze({correct: index + 1, graded: 10})
  }));
  const context = {
    $: get, document: {querySelectorAll: () => buttons, querySelector: () => null},
    state: {season: 2026, game: 'example-fixture', market: 'winner', source: 'example', product: 'example', cutoff: 'T1H', track: 'example', mode: 'five', pinned: null, compare: []},
    view: {models, scope: {season: 2026}, fixture: {away: 'Example Away', home: 'Example Home'}},
    provider: {sources: [{id: 'example', label: 'Example'}], cutoffs: [{id: 'T1H', label: '1 hour'}], tracks: [{id: 'example', label: 'Example'}], meta: {registryDigest: 'example-digest'}},
    root: {JanusProvider: {contractProvenance: () => null}}, title: {winner: 'Winner'},
    H: value => String(value ?? '').replace(/[&<>\"]/g, char => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[char])),
    N: value => value === null || value === undefined ? null : Number(value),
    ratio: (a, b) => a + '/' + b, pct: (a, b) => 100 * a / b + '%', when: String, signed: String,
    gradeLabel: () => ['example', 'Example grade'], evidenceLabel: record => record.state,
    observationLabel: () => '', quoteAgeLabel: () => '', continuityLabel: () => '',
    badges: () => '', receipt: () => '',
    scoreHTML: () => '', theme: {boardSkin() {}}, bindImages() {}, saveURL() {},
    CSS: {escape: String}, historyState: {open: true, pin: null}, historyEpoch: 0, historyReturnFocus: null
  };
  vm.createContext(context);
  const inputDetailsProgram = source.match(/<script data-janus-presentation="model-input-details">([\s\S]*?)<\/script>/)[1];
  vm.runInContext(inputDetailsProgram, context);
  context.root.JanusModelInputDetails = context.JanusModelInputDetails;
  const immutable = source.match(/^\s*const immutableKey=q=>[^\n]+/m);
  assert(immutable, 'Expected actual immutable policy key');
  const functions = ['baseScope', 'currentModels', 'inputDetails', 'inputDetailHTML', 'editionMeta', 'ownCallCounts', 'chosenModel', 'cardPin', 'cardHTML', 'renderModels', 'closeHistory'].map(name => extract(source, name)).join('\n');
  const controls = ['mode', 'pinModel', 'splitModel'].map(name => {
    const line = source.split('\n').find(item => item.trimStart().startsWith('if(d.' + name + ')'));
    assert(line, 'Expected actual control: ' + name);
    return line;
  }).join('\n');
  vm.runInContext(immutable[0] + '\nroot.JanusProvider.immutableKey=immutableKey;\n' + functions + '\nfunction click(d){' + controls + '\n}', context);
  return {context, get, buttons, models,
    run: code => vm.runInContext(code, context),
    visible: () => [get('model-cards'), get('model-comparison')].filter(element => !element.hidden).flatMap(element => Array.from(element.innerHTML.matchAll(/data-policy="([^"]+)"/g), match => match[1]))
  };
}

let checked = 0;
for (const page of pages) {
  const source = fs.readFileSync(page, 'utf8');
  assert(source.includes('[hidden]{display:none!important}'), 'Hidden state must actually suppress display');
  const env = environment(source), {context, get} = env;
  const ids = env.models.map(model => model.publicId);
  env.run('renderModels();');
  assert.deepEqual(env.visible(), ids, 'All five must show all five ranked policies');
  checked++;
  for (let index = 0; index < 5; index++) {
    context.selectedId = ids[index];
    env.run('click({pinModel:selectedId});');
    assert.deepEqual(env.visible(), [ids[index]], 'Pin control must isolate the exact chosen policy');
    assert(get('model-comparison').innerHTML.includes('Example own pick ' + (index + 1)), 'The chosen card must retain its own call');
    assert.equal(env.buttons.find(button => button.dataset.mode === 'pinned')['aria-pressed'], 'true');
    assert.equal(get('model-count').textContent, '5 / 5 own calls', 'Mode changes do not alter coverage');
    checked++;
  }
  env.run("click({mode:'five'});");
  assert.deepEqual(env.visible(), ids, 'All five restores the original ranked order');
  assert.equal(get('model-comparison').hidden, true);
  checked++;
  env.run("click({mode:'pinned'});");
  assert.deepEqual(env.visible(), [ids[4]], 'Pinned mode retains the fifth policy selection');
  checked++;
  env.run("click({splitModel:'example-policy-5'});");
  assert.deepEqual(env.visible(), [ids[4], ids[0]], 'Compare control shows exactly two distinct policies');
  assert.equal(new Set(env.visible()).size, 2);
  checked++;
  env.run("state.compare=['example-policy-2','example-policy-2'];renderModels();");
  assert.equal(env.visible().length, 2);
  assert.equal(new Set(env.visible()).size, 2, 'A duplicated split selection is corrected to a distinct policy');
  checked++;
  env.run("view.models=view.models.map((model,index)=>index===4?{...model,headVersion:'different-head'}:model);state.mode='pinned';renderModels();");
  assert.deepEqual(env.visible(), [], 'An unavailable exact pin must not borrow the leader');
  assert.match(get('model-comparison').innerHTML, /exact pinned policy, version and head are unavailable/);
  checked++;
  context.view.models = env.models;
  env.run("click({pinModel:'example-policy-5'});closeHistory();");
  assert.equal(context.state.mode, 'five');
  assert.deepEqual(env.visible(), ids, 'Back to all five from history restores the list');
  checked++;
  env.run("view.models=view.models.map((model,index)=>index===4?{...model,ownCall:{pick:null,reason:'Example own call missing'}}:model);click({pinModel:'example-policy-5'});");
  assert.deepEqual(env.visible(), [ids[4]]);
  assert.match(get('model-comparison').innerHTML, /Unavailable/);
  assert.match(get('model-comparison').innerHTML, /Example own call missing/);
  assert(!get('model-comparison').innerHTML.includes('Example own pick '), 'A missing call must not borrow another policy call');
  checked++;
  for (const mode of ['five', 'pinned', 'split']) {
    context.emptyMode = mode;
    env.run('view.models=[];click({mode:emptyMode});');
    assert.equal(get('model-cards').hidden, false, 'An empty scope must remain visible');
    assert.match(get('model-cards').innerHTML, /no admitted model records/);
    assert.deepEqual(env.visible(), []);
    checked++;
  }
}
console.log(JSON.stringify({status: 'PASS', suite: 'model-mode-isolation', pages: pages.length, cases: checked}));
