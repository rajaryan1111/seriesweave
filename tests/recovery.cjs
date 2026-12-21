const {chromium}=require("playwright"),assert=require("node:assert/strict");
(async()=>{
 const browser=await chromium.launch({channel:"chrome"});
 try{
  const page=await browser.newPage();
  page.setDefaultTimeout(10000);
  await page.route("**/api/desk",async r=>r.fulfill({status:503,contentType:"application/json",body:'{"error":"Service unavailable"}'}),{times:1});
  await page.goto("https://seriesweave-ultimate.vercel.app");
  await page.getByText("Reload workspace",{exact:true}).waitFor();
  assert(await page.locator("#bar").evaluate(x=>x.inert));
  await page.getByText("Reload workspace",{exact:true}).click();
  await page.locator("[data-month]").first().waitFor();
  assert.equal(await page.locator("[data-month]").count(),6);
  assert(!await page.locator("#bar").evaluate(x=>x.inert));
  console.log("PASS browser-local 503 interception, error display, reload from hosted API");
  for (const width of [320,375,390,768,1440]){
   await page.setViewportSize({width,height:830});
   await page.waitForFunction(()=>document.body.scrollWidth<=innerWidth);
   console.log("PASS fits",width);
  }
 } finally { await browser.close() }
})().catch(e=>{console.error(e.message);process.exitCode=1});
