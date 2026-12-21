const {chromium}=require('playwright'), assert=require('node:assert/strict'), fs=require('node:fs');
const [url,folder]=process.argv.slice(2);
(async()=>{
 const browser=await chromium.launch({channel:"chrome"});
 const ctx=await browser.newContext({viewport:{width:1440,height:935}});
 const page=await ctx.newPage(), errors=[];
 page.setDefaultTimeout(9000);
 page.on("pageerror",err=>errors.push(err.message));
 page.on("console",msg=>{if(msg.type()==="error")console.error(msg.text().slice(0,100))});
 const shot=async name=>page.screenshot({path:folder+"/"+name+".png"});
 const button=name=>page.getByRole("button",{name,exact:true}).first();
 const download=async el=>{
   const file=page.waitForEvent("download");await el.click();
   return JSON.parse(fs.readFileSync(await (await file).path(),"utf8"));
 };
 try{
 console.log("Chrome",browser.version());
 await page.goto(url);
 await button("Guide").click();await page.locator("dialog .primary").click();
 await button("Approve").waitFor();await shot("desktop");
 for (const label of ["Chart","Evidence graph","Table","Agent trace"]){
   await button(label).click();await shot(label.replace(" ","-"));
 }
 await button("Approve").click();
 await button("Inspect context budget").click();
 await page.getByText("Optional evidence",{exact:true}).waitFor();
 await page.keyboard.press("Escape");
 const report=await download(page.locator("#export"));
 assert.equal(report.math.change,1800);
 await page.reload();await button("Guide").click();await page.locator("dialog .primary").click();
 await button("Inspect context budget").waitFor();
 const other=await browser.newPage();
 await other.goto(url);await other.locator('[data-act="guide"]').click();
 await other.locator("dialog .primary").click();await other.locator('[data-act="approved"]').first().waitFor({timeout:6000});await other.close();
 console.log("PASS recorded review, arithmetic, graph, trace, memory, export, reload and isolation");
 await button("Official revisions").click();
 const sel=page.locator("#vintage");await sel.waitFor();
 assert.equal(await sel.locator("option").count(),10);
 let rows=0;
 for(const i of [1,2,3,4,5,6,7,8,9,0]){
   await sel.selectOption(String(i)); rows+=await page.locator(".vintage tbody tr").count();
 }
 assert.equal(rows,44);
 await page.locator('[data-act="issueOfficial:2025-09-30"]').click();
 await button("Approve comparison").waitFor();
 const answer=page.locator("#officialAnswer");
 assert.match(await answer.innerText(),/691,387/);assert.doesNotMatch(await answer.innerText(),/691,198/);
 await page.locator("#officialQuestion").fill("Explain why ABMI fell in London.");
 await button("Compare").click();await answer.getByText(/Use a displayed question/).waitFor();
 await page.locator("#officialQuestion").fill("How much did ABMI change in 2024 Q1?");
 await button("Compare").click();await button("Approve comparison").click();
 const official=await download(button("Export comparison"));
 assert.equal(official.evidence.rows[0].delta,-189);
 assert.equal(official.evidence.sources.length,2);
 await shot("official");await button("Dark theme").click();await shot("dark");
 await page.setViewportSize({width:390,height:844});
 await page.waitForFunction(()=>document.body.scrollWidth<=innerWidth,null,{timeout:1000}).catch(async()=>console.log(await page.evaluate(()=>[document.body.scrollWidth,...Array.from(document.body.children).map(x=>[x.id,x.getBoundingClientRect().right])])));
 assert(await page.evaluate(()=>document.body.scrollWidth<=innerWidth));
 await shot("mobile");
 await page.setViewportSize({width:1440,height:935});
 console.log("PASS 10 series, 44 rows, date exclusion, errors, official approval, citation, export and mobile");
 await button("Retrieval lab").click();await page.locator("#content table").first().waitFor();await shot("retrieval");
 await button("Investigation history").click();await page.locator("#lookup").fill("rail");
 await page.locator("[data-record]").first().waitFor();
 assert.deepEqual(errors,[]);
 console.log("PASS retrieval and filtered history");
 } catch(e){await shot("failure");console.error((await page.locator("body").innerText()).slice(0,520));throw e;}
 finally{await browser.close()}
})().catch(err=>{console.error(err.message);process.exitCode=1});
