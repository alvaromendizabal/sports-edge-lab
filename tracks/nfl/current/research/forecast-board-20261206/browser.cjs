const {chromium}=require(process.env.PLAYWRIGHT_MODULE_DIR||'playwright');
const assert=require('node:assert/strict');
const path=require('node:path');
const {pathToFileURL}=require('node:url');
(async()=>{
 const browser=await chromium.launch({headless:true});
 try {
  for(const width of [390,1280]){
   const page=await browser.newPage({viewport:{width,height:900}});
   const errors=[];page.on('pageerror',e=>errors.push(e.message));
   await page.goto(pathToFileURL(path.join(__dirname,'index.html')).href);
   assert.equal(await page.locator('#model tbody tr').count(),34);
   assert.equal(await page.locator('#market tbody tr').count(),27);
   assert.equal(await page.locator('#early tbody tr').count(),13);
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   assert.deepEqual(errors,[]);
   const data=await page.locator('body').innerText();
   assert.equal(await page.locator('#scores tbody tr').count(),27);
   assert(data.includes('not a complete feature refresh'));
   assert(data.includes('excluded from measured accuracy'));
   assert(data.includes('Full independent return-member reconstruction remains unverified'));
   await page.goto(pathToFileURL(path.join(__dirname,'all-27-dated-forecasts.html')).href);
   assert.equal(await page.locator('#consolidated tbody tr').count(),27);
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   assert((await page.locator('body').innerText()).includes('Original Dec 4 · as issued'));
   assert((await page.locator('body').innerText()).includes('New Dec 6 · retained inputs'));
   await page.close();
  }
  console.log('PASS: mobile/desktop forecast tables, caveats, coverage and no script errors');
 }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1});

