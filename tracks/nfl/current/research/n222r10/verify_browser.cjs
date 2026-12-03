'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const {pathToFileURL}=require('node:url');
module.exports=async function verify({browser,output,url=null,reportLabel='n222r10-source'}){
  const destination=path.join(output,reportLabel);fs.mkdirSync(destination,{recursive:true});
  const report={status:'RUNNING',kind:url?'ANONYMOUS_HOSTED_R10':'LOCAL_COMMITTED_R10',viewports:[1440,390,375],checks:[],errors:[]};
  try{
    for(const width of report.viewports){
      const context=await browser.newContext({viewport:{width,height:900},timezoneId:'America/Los_Angeles'});
      const page=await context.newPage();page.on('pageerror',error=>report.errors.push(String(error)));
      await page.goto(url||pathToFileURL(path.join(__dirname,'index.html')).href,{waitUntil:'load'});
      assert(await page.locator('main#r10-status').isVisible());
      const text=(await page.locator('body').innerText()).replace(/\s+/g,' ');
      for(const phrase of ['61.14','57.31','107 correct / 175 graded','98 correct / 171 graded','59.78–62.01%','54.75–59.22%','not yet been rescored','selection-exposed','2,039','0 R10 owner launches','125 MiB','PARTIAL_RESUMABLE','179 of 179 source pairs'])assert(text.includes(phrase),`${width}: ${phrase}`);
      assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),`${width}: horizontal overflow`);
      assert(await page.locator('body').evaluate(e=>parseFloat(getComputedStyle(e).fontSize)>=16));
      assert((await page.locator('a').evaluateAll(es=>es.map(e=>parseFloat(getComputedStyle(e).fontSize)))).every(s=>s>=14));
      await page.screenshot({path:path.join(destination,`overview-${width}.png`),fullPage:false});
      await page.locator('#results').scrollIntoViewIfNeeded();
      await page.screenshot({path:path.join(destination,`results-${width}.png`),fullPage:false});
      const details=page.locator('details');await details.locator('summary').focus();await page.keyboard.press('Enter');
      assert(await details.evaluate(e=>e.open));assert.match(await details.innerText(),/canonical registry is unchanged/);
      assert.equal(await page.locator('#boards a[href="../n222r8/#print"]').count(),1);
      const hrefs=await page.locator('a[href]').evaluateAll(es=>es.map(e=>e.getAttribute('href')));
      assert(hrefs.every(h=>!/^s3:|sagemaker|\.pyz/.test(h)));
      report.checks.push(`${width}: correct denominators and caveats, no overflow, readable controls, keyboard disclosure and saved-board links`);
      await context.close();
    }
    const context=await browser.newContext({viewport:{width:390,height:844},javaScriptEnabled:false});
    const page=await context.newPage();await page.goto(url||pathToFileURL(path.join(__dirname,'index.html')).href,{waitUntil:'load'});
    assert(await page.locator('main#r10-status').isVisible());assert.match(await page.locator('#results').innerText(),/61\.14/);
    await context.close();assert.deepEqual(report.errors,[]);report.status='PASS';
  }catch(error){report.status='FAIL';report.error=String(error.stack||error);throw error;}
  finally{fs.writeFileSync(path.join(destination,'browser-report.json'),JSON.stringify(report,null,2)+'\n');}
  return report;
};
