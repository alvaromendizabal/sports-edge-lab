const fs = require('node:fs');
const assert = require('node:assert/strict');
const path = require('node:path');
const vm = require('node:vm');
const src = fs.readFileSync(path.join(__dirname, 'college-host.js'), 'utf8');
const select = vm.runInNewContext(src + '\njanusDivision', {URLSearchParams});
for (const division of ['ncaam', 'ncaaw']) {
  const host = division + '.janusforecast.com';
  assert.equal(select(host, ''), division);
  assert.equal(select(host, '#division=unknown'), division);
  assert.equal(select(host, '#division=ncaaw&week=all'), 'ncaaw');
  assert.equal(select(host, '#division=ncaam&view=coverage'), 'ncaam');
}
console.log('Passed both default hosts, invalid values and shared links.');
