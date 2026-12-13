'use strict';
// Run from the repository root. Optional arguments replace the default HTML paths.
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const pages = process.argv.slice(2);
if (!pages.length) pages.push('docs/fbs/v17/index.html', 'docs/fbs/v17/editions/v194-prepared-20261212/index.html');
const url = 'https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab/main/docs/fbs/v17/editions/example/data.json.gz';
const payload = new Uint8Array([1, 2, 3]);
const timeout = () => Object.assign(new Error('signal timed out'), {name: 'TimeoutError'});
const response = (body = async () => payload.buffer, status = 200) => ({status, ok: status >= 200 && status < 300, headers: {get: () => null}, arrayBuffer: body});

function setup(source, fetcher) {
  const calls = [], signals = [];
  const start = source.indexOf('  function createTransport('), end = source.indexOf('  function fallbackRegistry(', start);
  assert(start >= 0 && end > start, 'Expected the application transport');
  const declarations = ['HEX', 'PUBLIC_URL', 'EDITION_BASE'].map(name => {
    const matches = [...source.slice(0, start).matchAll(new RegExp('  const ' + name + '=[^\\n]+', 'g'))];
    assert(matches.length, 'Expected transport constant ' + name);
    return matches.at(-1)[0];
  }).join('\n');
  const context = {
    root: {}, URL, Uint8Array, Map, atob, Blob,
    need: (ok, message) => { if (!ok) throw Error(message); },
    sha: async raw => crypto.createHash('sha256').update(raw).digest('hex'),
    decodeJSON: () => { throw Error('JSON decoding is outside this test'); },
    AbortSignal: {timeout(ms) { assert.equal(ms, 20000); const signal = {id: signals.length}; signals.push(signal); return signal; }},
    config: {remoteEditionBaseURL: url.replace('data.json.gz', '')},
    options: {document: {getElementById() { return null; }}, baseURL: 'https://cfb.janusforecast.com/', async fetch(target, options) { calls.push({target, options}); return fetcher(calls.length); }}
  };
  vm.createContext(context);
  vm.runInContext(declarations + '\n' + source.slice(start, end) + '\nthis.transport=createTransport(config,options);', context);
  return {transport: context.transport, calls, signals};
}

async function run() {
  let checked = 0;
  for (const page of pages) {
    const source = fs.readFileSync(page, 'utf8');
    for (const stage of ['fetch', 'body']) {
      const env = setup(source, async count => count === 1 ? (stage === 'fetch' ? Promise.reject(timeout()) : response(async () => { throw timeout(); })) : response());
      const raw = await env.transport.publicBytes(url);
      assert.deepEqual([...raw], [1, 2, 3]); assert.equal(env.calls.length, 2); assert.equal(env.signals.length, 2); assert.notEqual(env.signals[0], env.signals[1]);
      for (const call of env.calls) { assert.equal(call.target, url); assert.equal(call.options.credentials, 'omit'); assert.equal(call.options.redirect, 'error'); assert.equal(call.options.cache, 'no-store'); }
      checked++;
    }
    {
      const env = setup(source, async () => { throw timeout(); });
      await assert.rejects(env.transport.publicBytes(url), {name: 'TimeoutError'}); assert.equal(env.calls.length, 2); checked++;
    }
    for (const name of ['TypeError', 'AbortError']) {
      const env = setup(source, async () => { throw Object.assign(new Error(name), {name}); });
      await assert.rejects(env.transport.publicBytes(url), {name}); assert.equal(env.calls.length, 1); checked++;
    }
    {
      const env = setup(source, async () => response(undefined, 503));
      await assert.rejects(env.transport.publicBytes(url), /temporarily unavailable/); assert.equal(env.calls.length, 1); checked++;
    }
    {
      const env = setup(source, async () => response(undefined, 404));
      assert.equal(await env.transport.publicBytes(url, 100, {allowNotFound: true}), null); assert.equal(env.calls.length, 1); checked++;
    }
    {
      const env = setup(source, async () => response());
      await assert.rejects(env.transport.bytes({src: 'data.json.gz', bytes: 3, sha256: '0'.repeat(64)}), /digest check/); assert.equal(env.calls.length, 1); checked++;
    }
    {
      const env = setup(source, async () => response());
      await assert.rejects(env.transport.publicBytes(url, 2), /bounded size/); assert.equal(env.calls.length, 1); checked++;
    }
    {
      const env = setup(source, async () => response());
      await assert.rejects(env.transport.publicBytes('https://example.com/data.json.gz'), /authorized public/); assert.equal(env.calls.length, 0); checked++;
    }
  }
  console.log(JSON.stringify({status: 'PASS', suite: 'public-timeout-retry', pages: pages.length, cases: checked, attemptsMaximum: 2, timeoutMillisecondsPerAttempt: 20000}));
}
run().catch(error => { console.error(error.stack); process.exitCode = 1; });
