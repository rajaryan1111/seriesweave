"use strict";
const $=id=>document.getElementById(id);
const icons={
left:"M3 4h18v16H3zM9 4v16",right:"M3 4h18v16H3zM15 4v16",
 x:"M6 6l12 12m0-12L6 18",down:"M6 9l6 6 6-6",
 settings:"M3 6h8m5 0h5M3 18h3m5 0h10M16 6a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0M11 18a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0",
 table:"M3 4h18v16H3zM3 9h18M3 14.5h18M10 9v11",
 diff:"M3 4h18v16H3zM12 4v16M5 12h5m4 0h5m-2.5-2.5v5",
 chart:"M3 3v17h18M6 14l4-5 4 3 6-8",
 graph:"M5 8a3 3 0 1 0 0-6 3 3 0 1 0 0 6M5 22a3 3 0 1 0 0-6 3 3 0 1 0 0 6M19 15a3 3 0 1 0 0-6 3 3 0 1 0 0 6M5 8v8M8 6l8 5M8 18l8-5",
 copy:"M8 8h12v13H8zM15 5V3H4v13h1",
 terminal:"M4 5l7 7-7 7M13 19h7",
 grid:"M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z",
 layers:"M2 7l10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5",
 pulse:"M2 12h5l3-8 4 16 3-8h5",help:"M21 12a9 9 0 1 0-18 0 9 9 0 1 0 18 0M9 9a3 3 0 1 1 4 3l-1 1v1m0 3v.1",
 sun:"M16 12a4 4 0 1 0-8 0 4 4 0 1 0 8 0M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1 1m12 12 1 1M5 19l1-1M18 6l1-1",
 moon:"M21 13A9 9 0 0 1 11 3a9 9 0 1 0 10 10Z",
 plus:"M12 5v14M5 12h14",desk:"M4 4h16v12H9l-5 4z M8 8h8m-8 4h5",library:"M4 4v16M9 4v16M13 5l5 15M3 20h18",bar:"M4 3v17h17M9 16V9m5 7V5m5 11v-4",
 db:"M4 6a8 3 0 1 0 16 0 8 3 0 1 0-16 0v12a8 3 0 0 0 16 0V6M4 12a8 3 0 0 0 16 0",
 search:"M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0M15 15l6 6",arrow:"M4 12h15m-6-6 6 6-6 6",
 calendar:"M4 5h16v16H4zM4 10h16M8 3v4m8-4v4",tick:"M3 12l6 6L21 6",
 time:"M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0M12 7v5l4 2",
 file:"M5 3h9l5 5v13H5zM14 3v6h5m-10 4h6m-6 4h4",download:"M12 3v12l-5-5m5 5 5-5M4 16v5h16v-5"
};
const icon=k=>'<i aria-hidden="true"><svg viewBox="0 0 24 24"><path d="'+icons[k]+'"/></svg></i>';
document.querySelectorAll("[data-icon]").forEach(el=>el.outerHTML=icon(el.dataset.icon));
const esc=x=>String(x).replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;").replaceAll('"',"&quot;");
const fmt=x=>Number(x).toLocaleString("en-US");
const signed=x=>(x>0?"+":"")+fmt(x);
const label=x=>esc(x.replaceAll("_"," "));
const show=x=>'<pre>'+esc(JSON.stringify(x,null,2))+'</pre>';
const box=x=>'<section class="panel">'+x+'</section>';

let queue=Promise.resolve();
const sessionKey="sw.demo.1";
$("restart").onclick=()=>{
 if(window.confirm("Reset this tab’s temporary approvals and restore all examples?")){
  sessionStorage.removeItem(sessionKey);location.reload();
 }
};
function api(request){
 const next=queue.then(async()=>{
  const session=sessionStorage.getItem(sessionKey)||"";
  const r=await fetch("/api/desk",{method:"POST",credentials:"omit",headers:{"Content-Type":"application/json","X-Desk":"workbench"},body:JSON.stringify({session,request}),signal:AbortSignal.timeout(20000)});
  if(r.status===401)sessionStorage.removeItem(sessionKey);
  if(!r.headers.get("content-type")?.includes("application/json"))throw Error("Service unavailable. Reload to retry.");
  const body=await r.json();
  if(!r.ok)throw Error(body.error||"Request refused");
  sessionStorage.setItem(sessionKey,body.session);
  return body.result;
 });
 queue=next.catch(()=>{});
 return next;
}
const months=["Jan","Feb","Mar","Apr","May","Jun"];
function trace(c){
 if(c.version>=2){
 const route=c.routing||{};
 const log=c.trace.map((step,i)=>{
 const actor=i===0?route.first:i===c.trace.length-1?"Comparison policy":
    c.version===2&&i===1&&c.decisions[0]?.tool===step.tool?"Qwen proposal":
    route.followup==="Qwen"&&c.decisions[1]?.tool===step.tool?"Qwen follow-up":"Evidence check";
 return '<details><summary>Step '+(i+1)+' · '+label(step.tool)+' <small> · '+esc(actor)+'</small></summary>'+show(step)+'</details>';
 }).join("");
 return box('<h2>Agent trace</h2><p>Qwen proposes a route and can direct extra reads. Only the comparison policy can authorize arithmetic.</p>'+
 '<div class="route"><div><small>Model proposal</small><b>'+label(c.decisions[0]?.tool||"No proposal")+'</b></div><div><small>Applied first read</small><b>'+label(c.trace[0]?.tool||"None")+'</b></div><div><small>Next evidence</small><b>'+esc(route.followup||"Stopped")+'</b></div></div>'+
 '<p class="quiet">Subject check · '+esc(route.entity||"No match")+(c.architecture?' · Router '+esc(c.architecture)+' · '+(c.decisions[0]?.tool===c.trace[0]?.tool?'First read matched':'Check applied read'):'')+'</p>'+log+
 '<details><summary>Model proposals and unverified drafts</summary>'+show(c.raw_route?{architecture:c.architecture,firstCalls:c.raw_route,decisions:c.decisions}:c.decisions)+'</details><details><summary>Retrieval and eligibility</summary>'+rankTable(c)+'</details><details><summary>Verification receipt</summary>'+show({proof:c.proof,journal:c.receipt,runtime:c.runtime})+'</details>');
 }
 return box('<h2>Agent trace</h2><p class="quiet">Actual model decisions and read-only tool receipts. Drafts outside the verification grammar are withheld.</p>'+
 (c.decisions||[]).map((v,i)=>'<details open><summary>Step '+(i+1)+' · '+(v.tool?label(v.tool):i===2?"Extract evidence":"Generate headline")+'</summary>'+show(i<2?{requested:v,executed:c.trace[i]||"Denied"}:i===2?c.claim||"Withheld":c.headline||"Withheld")+'</details>').join("")+
 '<details><summary>Retrieval scores · BM25, cosine, fusion</summary>'+show(c.retrieval||"No candidates")+'</details><details><summary>Receipt</summary>'+show({proof:c.proof,journal:c.receipt,runtime:c.runtime,elapsed_ms:c.ms})+'</details>');
}
function bridge(mapping){
 const rows=Object.entries(mapping).flatMap(([parent,children])=>
   Object.entries(children).map(([key,count])=>
    '<tr><td>'+esc(parent)+'</td><td>'+esc(key)+'</td><td>'+fmt(count)+'</td></tr>'));
 return '<table><thead><tr><th>Original</th><th>Revised group</th><th>Count</th></tr></thead><tbody>'+rows.join("")+'</tbody></table>';
}
function narrative(c){
 const citations=c.clauses.map(part=>'<div class="clause"><small>'+esc(part.kind)+'</small><p>'+esc(part.text)+'</p>'+
 part.sources.map(id=>action("cite-"+id,id,"","cite")).join(" ")+'</div>').join("");
 return box('<div class="split"><h2>Verified brief</h2><span class="badge">'+esc(c.confidence)+'</span></div>'+citations+
 '<details><summary>Check the arithmetic</summary><div class="formula">'+fmt(c.calculation.revised)+' − '+fmt(c.calculation.first)+' = '+signed(c.calculation.change)+' '+esc(c.calculation.unit)+'</div></details><small>Checks reflect evidence quality. No probability estimate. Source notes are quoted verbatim.</small>'+
 (c.version>=3?'<details><summary>Why this answer passed</summary><p>'+esc(c.generation.repaired?'The initial draft failed the exact evidence format. Only the constrained repair passed.':'The first draft matched the required number, direction, unit and source.')+' The definition and cutoff are checked separately. These checks cannot establish that the register itself is correct.</p></details>':'')+''+
 (c.calculation.mapping?'<details open><summary>Conserved groups</summary>'+bridge(c.calculation.mapping)+'</details>':'')+
 (c.calculation.without_effect!==undefined?'<p>Removing the recorded adjustment gives <strong>'+fmt(c.calculation.without_effect)+'</strong> '+esc(c.calculation.unit)+'. This is an accounting scenario.</p>':'')+
 '<details><summary>Arithmetic and verification</summary>'+show(c.calculation)+'</details>');
}
function comparison(){
 const release=data.evaluation.final7&&data.evaluation.legacy7?7:data.evaluation.final6&&data.evaluation.legacy6?6:data.evaluation.final5&&data.evaluation.legacy5?5:data.evaluation.final4&&data.evaluation.legacy4?4:data.evaluation.final3&&data.evaluation.legacy3?3:0;
 const panel=release?data.evaluation["final"+release]:data.evaluation.held;
 const replay=release?data.evaluation["legacy"+release]:data.evaluation.panel;
 if(!panel)return "";
 const rows={overall:"Task outcome",coverage:"Eligible coverage",accepted:"Accepted answers",holds:"Correct holds",numbers:"Exact numbers",citations:"Citations",tools:"Primary + terminal policy",steps:"Complete task paths",model_read:"Qwen first read¹",intent_control:"Intent rule",title:"Title BM25",bm25:"Alias BM25",dense:"Apple dense",fusion:"Fused rank",recall3:"Shortlist recall",free_headline:"First headline"};
 const fraction=v=>v?esc(v.join(" / ")):"—";
 return box('<div class="split"><h2>Fictional cases</h2></div><p>New panel and replayed questions with the '+(release===7?"final":release?release+".0":"2.0")+' engine. Familiar templates and recurring subjects limit generalization.</p><p class="notice">Independent first reads remain below the 95% requirement. The policy checks both the action and the subject before tools run.</p><table><tr><th>Measure</th><th>Fresh</th><th>Replay</th></tr>'+
 Object.entries(rows).map(([k,t])=>'<tr><td>'+t+'</td><td>'+fraction(panel.counts[k])+'</td><td>'+fraction(replay?.counts[k])+'</td></tr>').join("")+
 '</table><p>¹ Qwen proposals are scored before policy correction. Keyed holds without a proposal count as misses. Primary reads and final actions are rule-controlled.</p><small>Median investigation '+fmt(panel.investigation_ms[1])+' ms · p95 '+fmt(panel.investigation_ms[2])+' ms · warm model, including search</small>');
}
function metrics(){
 const labels={final:"Final decisions",accepted:"Accepted answers",numbers:"Numerical correctness",citations:"Exact citations",holds:"Required holds",coverage:"Answerable coverage",first:"First tool",second:"Second tool",steps:"Both steps and outcome",headline:"Generated headline accepted",fixed_first:"Always read counts",rule_second:"Direct rule, second tool",bm25:"BM25 top one",dense:"Dense top one",fusion:"Hybrid top one",pool:"Candidate recall at three",rerank:"Qwen series choice"};
 return comparison()+box('<h2>Original diagnostic</h2><p>14 fictional cases · developer-authored panel. A correct hold can still follow an incorrect tool request. This is a diagnostic, not independent validation.</p><table><tr><th>Metric</th><th>Result</th><th>Rate</th></tr>'+Object.entries(labels).map(([k,t])=>{const [a,b]=data.metrics.counts[k];return '<tr><td>'+t+'</td><td>'+a+' / '+b+'</td><td>'+Math.round(1000*a/b)/10+'%</td></tr>';}).join("")+'</table>');
}
// Workspace state. Only appearance and dimensions persist beyond navigation.
const prefs = {
  get(k,fallback){try{return JSON.parse(localStorage.getItem("sw."+k))??fallback;}catch{return fallback;}},
  set(k,v){try{localStorage.setItem("sw."+k,JSON.stringify(v));}catch{/* tab only */}}
};
const phone=matchMedia("(max-width:760px)"), narrow=matchMedia("(max-width:1100px)");
const $all=q=>[...document.querySelectorAll(q)];
const names={case:"Investigations",history:"History",library:"Sources",vintages:"Official revisions",ranks:"Retrieval lab",memory:"Memory",metrics:"Benchmarks",runtime:"Runtime"};
const views={table:"Table",diff:"Compare",chart:"Chart",graph:"Evidence graph",file:"Report"};
const tabs={trace:"Agent actions",log:"Execution trace",math:"Calculations",verify:"Verification",run:"Runtime",errors:"Errors"};
const rail={case:"desk",history:"time",library:"library",vintages:"table",ranks:"search",memory:"layers",metrics:"bar",runtime:"pulse"};
let data,active,dataset,view="table",page="case",drawer="",consoleTab="",busy=false,timer,serial=0,selection=0;
let month=5,sortBy="period",descending=false,subset="All records",range=0,lines=[true,true],node="",pan;
let dark=prefs.get("dark",false)===true, query="", notice="";
const filters=["All records","Changed","Unchanged","Increases","Decreases"];
const liveCase=()=>data?.items.find(x=>x.id===active);
const current=()=>dataset||liveCase();
const title=c=>c?.rows?.[0]?.title||c?.question||"Investigation";
const date=x=>new Date(x+"T00:00:00Z").toLocaleDateString("en-GB",{day:"numeric",month:"short",year:"numeric",timeZone:"UTC"});
const stamp=t=>new Date(t/1e6).toLocaleString();
const status=c=>!c?.id?"Source only":data.memory[c.id]?.correction?"Withdrawn":({approved:"Approved",declined:"Declined",pending:"Awaiting review",working:"Running"}[c.state]||"On hold");
const canExport=c=>status(c)==="Approved";
const origin=c=>!c.id?"Source register":!c.id.startsWith("sample-")?"Private case":c.version===7?"Final trial":"Sample "+c.id.slice(7);
const action=(act,text,symbol="",cls="",extra="")=>`<button class="${cls}" data-act="${esc(act)}" ${extra}>${symbol?icon(symbol):""}${esc(text)}</button>`;
const mini=(act,text,symbol)=>action(act,"",symbol,"",`aria-label="${esc(text)}" title="${esc(text)}"`);
const block=(heading,html)=>`<section><h2>${esc(heading)}</h2>${html}</section>`;
const fields=rows=>`<dl>${rows.map(([k,v])=>`<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join("")}</dl>`;
const options=(rows,v)=>rows.map(s=>`<option ${s===v?"selected":""}>${esc(s)}</option>`).join("");
const empty=text=>`<p class="empty">${esc(text)}</p>`;
const disclosure=(label,v)=>`<details><summary>${esc(label)}</summary>${show(v)}</details>`;
function alertUser(e){
 notice=e.message||"Workspace unavailable";
 $("message").innerHTML=esc(notice)+action("retry","Reload workspace")+mini("clear","Dismiss error","x");
 if(consoleTab==="errors")dock();
}
function clearError(){notice="";$("message").textContent="";}
function say(text){$("announce").textContent=text;}
function flag(c){return c?.flag||c?.calculation?.flag||c?.reason||"";}
const valid=c=>c?.id?c.status==="verified":["comparable","category split","scope changed"].includes(c?.flag);
function pct(delta,first){
 if(!first)return "—";
 const d=BigInt(delta),n=BigInt(first);
 const basis=((d<0n?-d:d)*10000n+n/2n)/n;
 return (d>0n?"+":d<0n?"−":"")+String(basis/100n)+"."+String(basis%100n).padStart(2,"0")+"%";
}
function points(c){
 const [a,b]=c.rows;
 return a.values.map((first,i)=>{
  const last=b.values[i],change=last-first;
  if(![first,last,change].every(Number.isSafeInteger))throw Error("Unsupported numeric range");
  return {period:i,first,last,change,rate:flag(c)==="scope changed"?"—":pct(change,first)};
 });
}
function resetGraph(){pan={x:0,y:0,k:1};node="";}
function selectCase(c,mode="table"){
 active=c?.id;dataset=c&&!active?c:null;
 selection++;month=5;subset=filters[0];range=0;lines=[true,true];resetGraph();
 view=mode;page="case";query="";
}
function choose(id,mode){selectCase(data.items.find(c=>c.id===id),mode);}
async function readDataset(key,day){
 const ticket=++selection;
 say("Reading dated sources");
 const result=await api({op:"editions",series:key,day});
 if(ticket!==selection)return;
 selectCase(result);paint();say(title(result)+" selected");
}
// One selection shared by the table, comparison and trend.
function visible(c){
 const rows=points(c).filter(r=>[true,r.change!==0,r.change===0,r.change>0,r.change<0][filters.indexOf(subset)]);
 return rows.sort((a,b)=>{
  const sign=descending?-1:1;
  if(sortBy==="rate"){
   if(!a.first||!b.first)return Number(!a.first)-Number(!b.first);
   const diff=BigInt(a.change)*BigInt(b.first)-BigInt(b.change)*BigInt(a.first);
   return sign*(diff>0n?1:diff<0n?-1:0)||a.period-b.period;
  }
  return sign*(a[sortBy]-b[sortBy])||a.period-b.period;
 });
}
function grid(c,diff){
 const [a,b]=c.rows,rows=visible(c),scope=flag(c)==="scope changed";
 const cols={period:"Period",first:"Original",last:"Revised",change:scope?"Raw Δ":"Change",rate:"Change %"};
 const th=Object.entries(cols).map(([key,text])=>{
  const sorted=key===sortBy;
  return `<th scope="col" aria-sort="${sorted?(descending?"descending":"ascending"):"none"}">${action("sort:"+key,text+(sorted?(descending?" ↓":" ↑"):""),"","sort")}</th>`;
 }).join("");
 const tr=rows.map(r=>{
  const dir=r.change>0?"Increase":r.change<0?"Decrease":"Unchanged";
  return `<tr data-month="${r.period}" class="${r.change?"changed":""}" aria-current="${month===r.period}">
  <th scope="row">${action("month:"+r.period,months[r.period]+" 2026","","period",`aria-pressed="${month===r.period}"`)}</th>
  <td>${fmt(r.first)}</td><td>${fmt(r.last)}</td><td class="delta" aria-label="${dir} ${signed(r.change)}">${signed(r.change)}</td><td>${r.rate}</td>
  <td class="kind">${r.change>0?"↗ ":r.change<0?"↘ ":"– "}${dir}</td></tr>`;
 }).join("");
 return `<div class="line"><h2>${diff?"Release diff":"Monthly observations"}</h2><span class="sub">${esc(a.unit)}</span><span class="push"></span>
 <select aria-label="Filter records" id="subset">${options(filters,subset)}</select>${rows.length?mini("copy","Copy selected row","copy"):""}</div>
 ${scope?'<p class="warning">Definition changed · raw differences only. Percentages withheld.</p>':""}
 <div class="scroll"><table class="grid ${diff?"comparison":""}"><caption class="sr">Monthly values in ${esc(a.unit)}. Use arrow keys on period buttons.</caption>
 <thead>${diff?`<tr class="dates"><th>Release</th><th>${date(a.date)}</th><th>${date(b.date)}</th><th colspan="3">Revised − original</th></tr>`:""}<tr>${th}<th scope="col">Direction</th></tr></thead><tbody>${tr}</tbody></table></div>
 ${!tr?empty("No matching months. Choose another filter."):""}
 <div class="strip">${rows.length} of ${a.values.length} records · ${rows.filter(r=>r.change).length} changed<span class="push"></span>${esc(flag(c))}</div>
 ${diff?methods(c):tr?chart(c,true):""}`;
}
function methods(c){
 const [a,b]=c.rows;
 return block("Release notes",`<div class="pair">${[a,b].map((r,i)=>`<div>${action("cite-"+r.id,r.id,"file","link")}<p>${esc(r.method)}</p>${r.note?`<p>${esc(r.note)}</p>`:""}</div>`).join("")}</div>`+
 (b.mapping?bridge(b.mapping):"")+(b.components?fields(Object.entries(b.components).map(([k,v])=>[k,signed(v)])):""));
}
function chart(c,small=false){
 const subsetRows=small?visible(c):[];
 const rows=points(c).filter(r=>small?subsetRows.some(x=>x.period===r.period):r.period>=range);
 const values=rows.flatMap(r=>[r.first,r.last]),base=Math.min(...values),top=Math.max(...values);
 const step=Math.max(1,Math.ceil((top-base)/4)),H=small?202:315,W=720;
 const x=i=>rows.length===1?W/2:75+i*(W-104)/(rows.length-1);
 const y=v=>H-32-(H-56)*(v-base)/(4*step);
 const ticks=Array.from({length:5},(_,i)=>{
  const v=base+i*step;
  return `<path class="rule" d="M69 ${y(v)}H702"/><text class="y" x="60" y="${y(v)+4}" text-anchor="end">${fmt(v)}</text>`;
 }).join("");
 const path=["first","last"].map((k,n)=>!lines[n]&&!small?"":`<g class="series s${n}">
 <path d="${rows.map((r,i)=>(i?"L":"M")+x(i)+" "+y(r[k])).join(" ")}"/>
 ${rows.map((r,i)=>`<circle cx="${x(i)}" cy="${y(r[k])}" r="${n?3.6:4.5}"/>`).join("")}</g>`).join("");
 const hit=rows.map((r,i)=>`<g class="hot" data-chart="${r.period}" tabindex="0" role="button" aria-label="${months[r.period]}, original ${fmt(r.first)}, revised ${fmt(r.last)}" aria-pressed="${month===r.period}">
 <rect x="${x(i)-27}" width="54" y="6" height="${H-6}"/><path d="M${x(i)} 7V${H-30}"/><text x="${x(i)}" y="${H-8}" text-anchor="middle">${months[r.period]}</text></g>`).join("");
 const legend=["Original","Revised"].map((k,n)=>`<button class="legend" data-act="line:${n}" aria-pressed="${lines[n]}" ${small?"disabled":""}><i class="sample s${n}"></i>${k}</button>`).join("");
 return `<section class="plot"><div class="line"><h2>Release trend</h2><span class="sub">${esc(c.rows[0].unit)} · 2026</span><span class="push"></span>${small?mini("view:chart","Expand chart","chart"):action("reset-chart","Reset")}</div>
 <div class="line legendrow">${small?legend.replaceAll(/<button[^>]+>/g,'<span class="legend">').replaceAll("</button>","</span>"):legend+`<select id="range" aria-label="First month">${options(months.slice(0,-1),months[range])}</select>`}</div>
 <div class="scroll"><svg class="plotarea" viewBox="0 0 ${W} ${H}" role="group" aria-label="Release trend. Exact values in Table.">${ticks+path+hit}</svg></div>
 <output id="pointer">${describe(c,month)}</output></section>${!small?methods(c):""}`;
}
function describe(c,i){
 const r=points(c)[i];
 return months[i]+" 2026   ·   Original "+fmt(r.first)+"   ·   Revised "+fmt(r.last)+"   ·   Δ "+signed(r.change);
}
// A compact drawing of the supplied edges. Rule nodes have no independent bulletin.
function graph(c){
 const edges=c.graph||[];
 if(!edges.length)return empty("No dated connections for this case.");
 const ids=[...new Set(edges.flatMap(([a,,b])=>[a,b]))];
 const locations=new Map();
 c.rows.forEach((r,i)=>locations.set(r.id,[155,68+i*111]));
 ids.filter(k=>!locations.has(k)).forEach((k,i)=>locations.set(k,[490,68+i*111]));
 const links=edges.map(([a,t,b],i)=>{
  const [x,y]=locations.get(a),[u,v]=locations.get(b);
  const shared=x===u, dx=shared?0:94,dy=shared?(v>y?25:-25):0;
  return `<g class="edge ${[a,b].includes(node)?"selected":""}"><path d="M${x+dx} ${y+dy} L${u-dx} ${v-dy}" marker-end="url(#arrow)"/>
  <text x="${(x+u)/2+(shared?14:0)}" y="${(y+v)/2+(shared?3:i===0?-6:16)}">${esc(t)}</text></g>`;
 }).join("");
 const nodes=ids.map(k=>{
  const [x,y]=locations.get(k);
  const ref=c.rows.find(r=>r.id===k);
  const connected=edges.some(([a,,b])=>a===node&&b===k||b===node&&a===k);
  return `<g role="button" tabindex="0" aria-pressed="${node===k}" aria-label="Inspect ${esc(k)}" data-node="${esc(k)}" class="vertex ${connected?"connected":""}" transform="translate(${x},${y})"><rect x="-91" y="-23" width="182" height="46" rx="4"/><text y="-3">${esc(k)}</text><text y="13">${ref?date(ref.date):"Definition"}</text></g>`;
 }).join("");
 return `<div class="line"><h2>Temporal evidence graph</h2><span class="push"></span>${action("minus","−","","",'aria-label="Zoom out"')}${action("reset-graph","Reset")}${action("plus","+","","",'aria-label="Zoom in"')}</div>
 <svg class="graph" viewBox="0 0 640 ${c.rows.length>2?345:255}" role="group" aria-label="Drag to pan. All links listed below.">
 <defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="currentColor"/></marker></defs>
 <g id="world">${links+nodes}</g></svg>`+
 block("Relationships",edges.map(([a,t,b])=>`<div class="line">${action("node:"+a,a,"","link")} ${esc(t)} → ${action("node:"+b,b,"","link")}</div>`).join(""))+
 block("Dated sources",c.rows.map(r=>`<details id="ref-${esc(r.id)}" ${node===r.id?"open":""}><summary>${esc(r.id)} · ${date(r.date)} · ${esc(r.title)}</summary>${show(r)}</details>`).join(""));
}
function transformGraph(){
 $("world")?.setAttribute("transform",`translate(${pan.x} ${pan.y}) translate(320 130) scale(${pan.k}) translate(-320 -130)`);
}
// Inspection never turns a register view into an approved case.
function sourceLinks(c){
 return (c.rows||[]).map(r=>action("cite-"+r.id,r.id+" · "+date(r.date),"file","source")).join("");
}
function review(c){
 const state=status(c);
 if(!c.id)return block("Investigation",action("draft:"+c.series,"Draft question","plus","regular"));
 const controls=state==="Awaiting review"?action("approved","Approve","tick","primary")+action("declined","Decline","","regular"):canExport(c)?action("download","Export report","download","regular"):"";
 return block("Review",`<p>${esc(state)} · June investigation</p>${controls?'<div class="line">'+controls+'</div>':""}`);
}
function memory(c){
 const m=data.memory[c.id];
 return block("Case memory", fields([["Recall",canExport(c)?"Approved at cutoff":status(c)],["Revision",m.revision],["Created",stamp(m.created)],["Updated",stamp(m.modified)]])+
 (m.parent?action("parent","← Previous investigation","","link")+`<p>Follow-up · ${esc(m.action)}</p>`:"")+
 (m.correction?`<p class="warning">Approval withdrawn · ${esc(m.correction)}</p>`:"")+
 (canExport(c)?action("anchor","Inspect context budget","","regular"):"")+
 (canExport(c)&&!data.recorded?`<h3>Start a live follow-up</h3>${action("follow-rules","Check counting rules","","source")}${action("follow-figures","Compare figures","","source")}${action("follow-source","Explain revision","","source")}`:"")+
 `<details><summary>Find approved evidence</summary><label>Exact source title<input id="recall" maxlength="180" value="${esc(c.rows?.[0]?.title||"")}"></label>${cutoff("recallDay",c.day)}${action("recall","Recall at cutoff","","regular")}</details>
 <details><summary>Manage memory</summary><label>Action<select id="correction">${canExport(c)?options(["dispute amount","dispute definition","withdraw"]):""}<option value="forget">Hide from this tab</option><option value="reset">Restore all demo cases</option></select></label>${action("revise","Review change","","regular")}</details>`);
}
function cutoff(id,value){return `<label>Evidence cutoff<select id="${id}">${data.days.map(day=>`<option value="${day}" ${day===value?"selected":""}>${date(day)}</option>`).join("")}</select></label>`;}
function inspector(){
 const c=current();
 let html="";
 if(page==="ranks"){
   const r=retrievalData?.[rankIndex];
   html=r?block("Target rank",fields([["Expected series",r.key],["Lexical",r.ranks.bm25],["Semantic",r.ranks.semantic],["Fusion",r.ranks.rrf],["After date filter",r.ranks.dated],["Reranked",r.ranks.rerank],["Elapsed",r.ms.toFixed(1)+" ms"]])+"<p>Developer-authored test. Only the displayed metadata was ranked. Source access also requires a corroborated subject.</p>"):empty("No verified ranks loaded.");
 }
 else if(page==="vintages")html=vintageInspector();
 else if(page==="metrics")html=block("Evaluation",'<p>Developer-authored fictional tasks. A correct decision can be a refusal.</p><p>First reads exclude policy corrections. P4 requires 95% on both panels.</p>');
 else if(page==="runtime")html=block("Execution limits",fields([["Context",fmt(data.window)+" tokens"],["Output cap","160 tokens"],["Response","45 seconds"],["Worker","One CPU process"]])+"<p>Stored history is separate from the model window. RSS is sampled during jobs.</p>");
 else if(page==="library")html=block("Aldermere",fields([["Fictional series",data.series.length],["Cutoff",date(data.days.at(-1))]])+"<p>Open a series to inspect its dated evidence. Selecting a series does not start inference.</p>");
 else if(!c)html=empty("Select a record to inspect its evidence.");
 else{
  const heading=`<h3>${esc(title(c))}</h3><span class="sub">${esc(origin(c))} · ${date(c.day)}</span>`;
  if(view==="graph"&&node&&page==="case"){
   const r=c.rows.find(x=>x.id===node);
   html=block("Selected evidence",`<h3>${esc(node)}</h3>`+(r?fields([["Release",date(r.date)],["Unit",r.unit]])+`<p>${esc(r.method||r.title)}</p><p>${esc(r.note||"")}</p>`+disclosure("Source record",r):`<p>${esc(c.rows.find(x=>c.graph.some(([a,,b])=>a===x.id&&b===node))?.method||"")}</p>`)+c.graph.filter(e=>e.includes(node)).map(e=>`<p>${e.map(esc).join(" → ")}</p>`).join(""));
  }else if(page==="case"&&valid(c)&&["table","diff"].includes(view)&&!visible(c).length){
   html=empty("No row selected. Clear the filter to inspect a record.");
  }else if(page==="case"&&valid(c)&&view!=="file"&&view!=="graph"){
   const r=points(c)[month];
   html=block("Selected record",`<div class="line"><h3 class="periodname">${months[month]} 2026</h3>${mini("copy","Copy observation","copy")}</div>`+
    fields([["Unit",c.rows[0].unit],["Original",fmt(r.first)],["Revised",fmt(r.last)],["Difference",signed(r.change)],["Change %",r.rate]])+
    `<div class="equation">${fmt(r.last)} − ${fmt(r.first)} = ${signed(r.change)}</div><p class="sub">${flag(c)==="scope changed"?"Definition changed · raw delta only":month===5&&c.id?"June calculation verified":"Calculated from source values"}</p>`);
  }else html=block("Investigation",heading+`<p>${esc(c.question||flag(c))}</p>`+(c.id&&page!=="case"?action("open:"+c.id,"Open investigation","arrow","link"):""));
  if(page==="memory"&&c.id)html+=memory(c);
  if(c.rows?.length)html+=block("Evidence",sourceLinks(c)+`<p class="${valid(c)?"good":"warning"}">${esc(flag(c))}</p>`+disclosure("Source receipt",c.receipt));
  if(c.state!=="working"){
   html+=review(c);
   if(c.id&&page!=="memory")html+=memory(c);
  }
 }
 $("properties").innerHTML=html;
 $("properties").scrollTop=0;
}
function report(c){
 const warnings=data.memory[c.id]?.correction?'<p class="warning">Approval withdrawn. Historical evidence only.</p>':"";
 const result=c.clauses?narrative(c):block("Verified arithmetic",`<p>${esc(c.headline||"Headline withheld")}</p><blockquote>${esc(c.claim.sentence)}</blockquote>${action("cite-"+c.claim.source,c.claim.source,"file","link")}`+disclosure("Calculation",c.calculation));
 return warnings+block("Question",`<p>${esc(c.question)}</p>`)+result+block("Dated evidence",sourceLinks(c))+review(c);
}
function runtimeRows(c){
 const r=c.runtime;
 if(!r?.calls?.length)return empty("No call measurements for this record.");
 const peak=Math.max(...r.calls.map(t=>t.input));
 return fields([["Elapsed",fmt(r.complete_ms)+" ms"],["Sampled worker peak",fmt(r.peak)+" MiB"],["Max input",fmt(peak)+" / "+fmt(r.window)+" tokens"]])+
 `<meter aria-label="Peak input tokens" value="${peak}" max="${Number(r.window)}"></meter><div class="scroll"><table><thead><tr><th>Call</th><th>Input</th><th>Reserved</th><th>Output</th><th>Memory records</th><th>ms</th></tr></thead><tbody>`+
 r.calls.map((x,i)=>`<tr><td>${i+1}</td><td>${fmt(x.input)}</td><td>${fmt(x.reserve)}</td><td>${fmt(x.tokens)}</td><td>${fmt(x.included)}</td><td>${fmt(x.ms)}</td></tr>`).join("")+"</tbody></table></div>";
}
function runtime(){
 const records=data.items.filter(x=>x.runtime?.calls?.length);
 return block("Recorded runtime",fields([["Mode",data.recorded?"Recorded only":"Live requests enabled"],["Investigation",data.items.some(c=>c.state==="working")?"In progress":"Idle"],["Configured model","Qwen2.5 Coder 1.5B · Q4_K_M"],["Context",fmt(data.window)+" tokens"]])+
 "<p>Recorded call measurements include startup in elapsed time. Live AI is unavailable here.</p>")+
 (records.length?records.map(c=>block(title(c)+" · "+origin(c),runtimeRows(c))).join(""):empty("No runtime receipts available."));
}
function dock(){
 if(["vintages","ranks"].includes(page)){
  $("console").hidden=true;
  $("dock").innerHTML=page==='ranks'?'<span>Recorded retrieval · fictional register</span>':'<span>Official historical releases · read only</span><span class="push"></span><span>Live arithmetic</span>';
  return;
 }
 const c=current();
 $("dock").innerHTML=`<button id="trace" data-act="console" aria-expanded="${!!consoleTab}" aria-controls="console">${icon("terminal")}Agent trace ${icon("down")}</button>
 <span class="wide">${esc(c?.id?status(c):"Read only")}</span><span class="push"></span><span id="mode">${data.recorded?"Recorded demo":"Live enabled"} · Fictional</span>`;
 $("console").hidden=!consoleTab;
 if(!consoleTab)return;
 const body=()=>{
  if(consoleTab==="errors")return empty(notice||(c?.status==="hold"&&c.reason)||"No current error or hold.");
  if(!c?.id)return empty("Open an investigation to see its execution details.");
  if(consoleTab==="run")return runtimeRows(c);
  if(consoleTab==="math")return c.calculation?show(c.calculation):empty("No verified calculation.");
  if(consoleTab==="verify")return fields([["Status",status(c)],["Result",c.reason||"Pending"],["Proof",c.proof||"Unavailable"],["Journal",c.receipt||"Pending"]]);
  if(consoleTab==="log")return c.trace?.length?show(c.trace):empty("No tools executed.");
  if(!c.trace?.length)return empty(c.reason||"Waiting for the first executed action.");
  return trace(c);
 };
 $("console").innerHTML=`<div class="tabs">${Object.entries(tabs).map(([k,t])=>action("tab:"+k,t,"","",`aria-pressed="${k===consoleTab}"`)).join("")}</div><div class="consoleBody">${body()}</div>`;
}
function seriesButtons(text){
 const hits=data.changes.filter(r=>(r.title+" "+r.series).toLowerCase().includes(text.toLowerCase()));
 return hits.map(r=>action("series:"+r.series,r.title,"table","item",`aria-current="${current()?.series===r.series&&page==="case"}"`)).join("")||empty("No matching series.");
}
function navigation(){
 for(const [id,keys] of [["nav",["case","history","library","memory","vintages"]],["tools",["metrics","ranks","runtime"]]]){
  $(id).innerHTML=keys.map(k=>action("page:"+k,names[k],rail[k],"item",`aria-current="${page===k}"`)).join("");
 }
 $("total").textContent=data.series.length;
 $("series").innerHTML=seriesButtons($("filter").value);
}
function library(){
 const rows=data.changes.filter(x=>(x.title+" "+x.unit+" "+x.flag).toLowerCase().includes(query));
 return `<div class="scroll"><table><thead><tr><th>Series</th><th>Definition check</th><th>Raw change</th><th>Draft</th></tr></thead><tbody>${rows.map(x=>`<tr><td>${action("series:"+x.series,x.title,"","link")}</td><td>${esc(x.flag)}</td><td>${x.change===null?"Hold":signed(x.change)+" "+esc(x.unit)}</td><td>${action("draft:"+x.series,"Ask")}</td></tr>`).join("")}</tbody></table></div>`+(!rows.length?empty("No matching series."):"");
}
function historyTable(memoryOnly){
 const count=s=>data.items.filter(c=>status(c)===s).length;
 const summary=memoryOnly?"":`<div class="strip">${data.items.length} investigations · ${count("Awaiting review")} pending · ${count("Approved")} approved</div>`;
 const list=data.items.filter(c=>(title(c)+" "+c.question+" "+origin(c)+" "+status(c)+" "+(c.rows||[]).map(r=>r.id).join(" ")).toLowerCase().includes(query.trim()));
 if(!list.length)return summary+empty("No matching records.");
 return summary+`<div class="scroll"><table><thead><tr><th>Investigation</th><th>Cutoff</th><th>${memoryOnly?"Recall state":"Review"}</th><th>${memoryOnly?"Updated":"Origin"}</th></tr></thead><tbody>${list.map(c=>{
  const m=data.memory[c.id];
  return `<tr aria-current="${c.id===active}" data-record="${esc(c.id)}"><td>${action((memoryOnly?"memory:":"open:")+c.id,title(c),"","link")}${c.rows?.length?`<small>${esc(c.question)}</small>`:""}</td><td>${date(c.day)}</td><td>${esc(m.correction||status(c))}</td><td>${esc(memoryOnly?stamp(m.modified):origin(c))}</td></tr>`;
 }).join("")}</tbody></table></div>`;
}
let retrievalData=null,rankIndex=0;
function rankings(){
 if(!retrievalData)return empty("Verifying the retrieval receipt…");
 const r=retrievalData[rankIndex];
 return `<article class="vintage">
 <label>Frozen fictional query<select id="rankQuery">${retrievalData.map((x,i)=>`<option value="${i}" ${rankIndex===i?"selected":""}>${i+1}. ${esc(x.q)}</option>`).join("")}</select></label>
 <h2>${esc(r.q)}</h2>
 <p>Recorded retrieval · ${date(data.days[1])} · one intended series</p>
 <div class="scroll"><table><thead><tr><th>Candidate</th><th>BM25</th><th>Cosine</th><th>Fusion</th><th>Rerank</th></tr></thead><tbody>
 ${r.top.map(t=>`<tr><th scope="row">${esc(t.key)}</th>${["bm25","cosine","rrf","rerank"].map(k=>`<td>${t[k]===null?"—":t[k].toFixed(4)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>
 <p>Fusion combines lexical and semantic ranks. A unique title adds one point. Without a lexical hit the reranker uses the semantic rank alone. Scores are not probabilities.</p>
 <h2>Evidence by cutoff</h2>
 ${fields([[date(data.days[0]),r.early.join(", ")||"No eligible documents"],[date(data.days[1]),r.selected.join(", ")||"No eligible documents"],["Outcome",r.hold||"Citation checked"],["Subject",r.subject||"Withheld"]])}
 <p>The first cutoff excludes the second bulletin and disputes. Other subjects stay outside the confirmed scope.</p>
 ${r.cited?block("Verified extract",`<p>${esc(r.cited.sentence)} · ${esc(r.cited.source)}</p>`)+disclosure("Bounded evidence context",r.context):empty("No answer released.")}
 </article>`;
}

let published=null,vintageIndex=0;
let officialReview=null, officialEpoch=0;
function resetOfficial(){
 officialReview=null;
 officialEpoch++;
}
function comparisonTools(s){
 const q=officialReview?.evidence.question||`How much did ${s.id} change in ${s.rows[0].period}?`;
 return `<section class="comparison" aria-label="Official comparison">
 <label for="officialQuestion">Investigate these two releases · live arithmetic on saved releases</label>
 <div><input id="officialQuestion" maxlength="150" autocomplete="off" value="${esc(q)}">
 ${action("previewOfficial","Compare","","primary")}${action("peakOfficial","Largest revision","","regular")}</div>
 <div class="issues">Inspect one release ${s.released.map(day=>action("issueOfficial:"+day,date(day),"","link")).join(" ")}</div>
 <small>Use the selected ID and a quarter from the table. Session review only. No model access.</small>
 <div id="officialAnswer" role="status" tabindex="-1">${officialResult()}</div></section>`;
}
function officialResult(){
 if(!officialReview)return "";
 const {evidence:b,digest,state}=officialReview;
 return `<strong>${esc(b.scope)} · ${esc(b.id)}</strong>
 ${b.rows.map(r=>`<p>${esc(r.period)} · ${"value" in r?"":fmt(r.revised)+" − "+fmt(r.first)+" = "}<strong>${"value" in r?fmt(r.value):signed(r.delta)} ${esc(b.unit)}</strong></p>`).join("")}
 <p>${esc(b.interpretation)}</p>
 ${disclosure("Review evidence", {digest, releases:b.released, sources:b.sources, attribution:b.attribution})}
 ${state==="pending"?action("approveOfficial","Approve comparison","tick","primary")+action("declineOfficial","Decline comparison","","regular"):
 state==="approved"?action("exportOfficial","Export comparison","download","regular"):"Comparison declined. No export."}`;
}
function saveJSON(file,verified){
 const a=document.createElement("a");
 a.href=URL.createObjectURL(new Blob([JSON.stringify(verified,null,2)],{type:"application/json"}));
 a.download=file;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),3000);
}
async function reviewOfficial(op){
 const input=$("officialQuestion"),result=$("officialAnswer");
 if(!input||!result||!published)return;
 const epoch=++officialEpoch;
 const series=published[vintageIndex].id;
 if(op==="peak")input.value=`Which quarter had the largest absolute revision for ${series}?`;
 const preview=op==="preview"||op==="peak";
 if(preview)officialReview=null;
 if(!preview&&!officialReview)return;
 const request=preview?{op:"official-preview",series,question:input.value}:
 {op:"official-"+op,ticket:officialReview.ticket,digest:officialReview.digest};
 result.textContent="Checking both releases…";
 try{
  const receipt=await api(request);
  if(epoch!==officialEpoch||!result.isConnected)return;
  if(preview)officialReview=receipt;
  else if(op==="export")saveJSON("Revision-"+series+".json",receipt);
  else officialReview.state=receipt.state;
  result.innerHTML=officialResult();
  result.focus();
 }catch(error){
  if(epoch!==officialEpoch||!result.isConnected)return;
  resetOfficial();result.textContent=error.message;input.focus();
 }
}
function vintagePanel(){
 if(!published)return empty("Verifying the published snapshots…");
 const s=published[vintageIndex],maximum=Math.max(1,...s.rows.map(r=>r.absolute));
 return `<div class="vintage">
 <label>Official series<select id="vintage">${published.map((v,i)=>`<option value="${i}" ${i===vintageIndex?"selected":""}>${esc(v.publisher+" · "+v.id+" · "+v.name)}</option>`).join("")}</select></label>
 <h2>${esc(s.name)}</h2><p>${esc(s.basis)} · ${esc(s.unit)} · ${s.n} periods</p>
 ${comparisonTools(s)}
 <div class="scroll"><table><thead><tr><th>Period</th><th>${date(s.released[0])}</th><th>${date(s.released[1])}</th><th>Revision</th><th>Relative</th></tr></thead><tbody>
 ${s.rows.map(r=>`<tr><th scope="row">${esc(r.period)}</th><td>${fmt(r.first)}</td><td>${fmt(r.revised)}</td><td>${signed(r.delta)}</td><td>${esc(r.first?(100*r.delta/r.first).toFixed(4)+"%":"—")}</td></tr>`).join("")}</tbody></table></div>
 <h2>Revision by quarter</h2>
 ${s.rows.map(r=>`<div class="delta"><span>${esc(r.period)}</span><svg viewBox="0 0 400 16" role="img" aria-label="${esc(r.period+" change "+signed(r.delta))}"><path d="M200 0V16" stroke="currentColor"/><rect x="${200+Math.min(0,r.delta)*198/maximum}" y="2" width="${198*r.absolute/maximum}" height="12" rx="2" fill="var(${r.delta<0?"--warn":"--blue"})"/></svg><strong>${signed(r.delta)}</strong></div>`).join("")}
 <p>Change equals the later value minus the earlier one. Percentages use the earlier value as denominator. Both are archived estimates.</p>
 ${disclosure("Period evidence fingerprints",s.rows.map(r=>[r.period,r.evidence]))}
 </div>`;
}
function vintageInspector(){
 if(!published)return empty("Reading sources…");
 const s=published[vintageIndex];
 return block("Within this series",fields([["Mean change",s.mean],["Median",s.median],["Mean absolute",s.meanAbs],["RMS",s.rms],["Population SD",s.sd],["Median absolute deviation",s.mad],["Beyond 3 MAD",s.flags?s.flags.join(", ")||"None":"Undefined"]])+"<p>Descriptive only. Fractions are exact. Roots are rounded to six decimal places.</p>")+
 block("Release evidence",s.sources.map((src,i)=>disclosure(date(s.released[i]),src)).join("")+
 `<p>${s.publisher==="ONS"?"Source · Office for National Statistics, QNA. Contains public sector information licensed under OGL v3.0.":"Adapted from Australian Bureau of Statistics, Australian National Accounts. CC BY 4.0. Local series IDs."}</p><p>Revisions computed locally. No forecasting or model access. Local review only.</p>`);
}
function rankTable(c){
 const r=c.retrieval;
 if(!r?.pool?.length)return empty("No eligible shortlist.");
 return '<p>Only evidence available by '+date(c.day)+' is shown. Ranking is advisory. A dash means no score was recorded.</p>'+
 '<div class="scroll"><table><thead><tr><th>Series</th><th>BM25</th><th>Cosine</th><th>Fusion</th><th>Eligible IDs</th><th>Decision</th></tr></thead><tbody>'+
 r.pool.map(k=>`<tr><td>${esc(k)}</td>${[0,1,2].map(i=>`<td>${esc(r.scores?.[k]?.[i]??"—")}</td>`).join("")}<td>${esc(r.eligible?.[k]?.join(", ")||"None")}</td><td>${c.series===k?esc(c.status==="verified"?"Verified":c.reason||"Held"):"Outside confirmed subject"}</td></tr>`).join("")+'</tbody></table></div>'+disclosure("Raw ranks",r);
}

function surface(){
 switch(page){
  case "ranks":return rankings();
  case "vintages":return vintagePanel();
  case "metrics":return metrics();
  case "runtime":return runtime();
  case "library":return library();
  case "memory":return historyTable(true);
  case "history":return historyTable(false);
 }
 const c=current();
 if(!c)return empty("No investigation selected. Choose a series or start a new investigation.");
 if(c.state==="working")return block("Investigating locally…",`<p>${esc(c.question)}</p><p>Checking admission and evidence. Completed tools appear in Agent trace.</p>`+action("cancel","Cancel investigation","","regular"));
 if(view==="graph")return graph(c);
 if(!valid(c))return block("Answer withheld",`<p class="warning">${esc(flag(c))}</p><p>Check the source, cutoff and units. No report can be approved.</p>`+sourceLinks(c)+(c.runtime?disclosure("Worker status",c.runtime):"")+
 (c.retrieval?.pool||[]).filter(k=>c.retrieval.scores?.[k]?.[0]>0).map(k=>action("draft:"+k,"Draft · "+data.changes.find(x=>x.series===k)?.title,"","regular")).join(""));
 if(view==="file")return report(c);
 return view==="chart"?chart(c):grid(c,view==="diff");
}
function heading(){
 if(page!=="case")return `<div class="title"><h1>${names[page]}</h1>${["history","memory","library"].includes(page)?`<label class="field">${icon("search")}<input type="search" id="lookup" aria-label="Search ${names[page]}" placeholder="Filter records" value="${esc(query)}"></label>`:""}</div>`;
 const c=current();
 if(!c)return '<div class="title"><h1>Investigations</h1></div>';
 const can=valid(c);
 return `<div class="title"><div><h1>${esc(title(c))}</h1><small>Aldermere · ${esc(origin(c))} · as of ${date(c.day)}</small></div>
 ${c.id?action("question","Draft question","desk","regular"):cutoff("asof",c.day)}</div>
 <div class="tabs">${Object.entries(views).filter(([k])=>k==="table"||k==="graph"&&c.graph?.length||can&&(k!=="file"||c.id)).map(([k,t])=>action("view:"+k,t,k,"",`aria-pressed="${k===view}"`)).join("")}</div>`;
}
function paint(){
 if(!data)return;
 navigation();
 $("pick").title="Select dataset · "+(title(current()));
 $("pick").querySelector("span").textContent=["vintages","ranks"].includes(page)?"Aldermere":current()?.rows?.[0]?.title||"Aldermere";
 $("head").innerHTML=heading();
 $("content").innerHTML=surface();
 if(view==="graph")transformGraph();
 inspector();dock();
 const allowed=canExport(current())&&!data.storage_error&&["case","memory"].includes(page);
 $("export").disabled=!allowed;
 $("export").title=allowed?"Export approved investigation":"Select an approved investigation to export";
 if(data.storage_error)alertUser(Error("Storage unavailable. Restart to recover the journal."));
}
// Local preferences never contain questions, case IDs or credentials.
function layout(){
 const l=narrow.matches?drawer==="left":prefs.get("left",true)!==false;
 const r=phone.matches?drawer==="right":prefs.get("right",true)!==false;
 $("side").hidden=!l;$("inspector").hidden=!r;
 $("left").hidden=!l||narrow.matches;$("right").hidden=!r||phone.matches;
 $("menu").setAttribute("aria-expanded",l);$("info").setAttribute("aria-expanded",r);
 $("shade").hidden=!drawer;
 for(const id of ["main","bar","dock","console","side","inspector"])$(id).inert=(!data&&id==="bar")||!!drawer&&id!==(drawer==="left"?"side":"inspector");
 document.documentElement.dataset.theme=dark?"dark":"light";
 $("theme").setAttribute("aria-pressed",String(dark));$("theme").innerHTML=icon(dark?"sun":"moon");
 for(const k of ["left","right"])resize(k,prefs.get(k+"Width",null));
}
function resize(k,n){
 const left=k==="left",min=left?182:244,max=left?Math.min(318,innerWidth*.24):Math.min(400,innerWidth*.30);
 const w=Math.max(min,Math.min(Math.round(max),Number(n)|| (left?218:286)));
 document.documentElement.style.setProperty("--"+k,w+"px");
 for(const [attr,v] of Object.entries({min,max:Math.max(min,Math.round(max)),now:w}))$(k).setAttribute("aria-value"+attr,v);
 return w;
}
function toggle(k,open){
 if(k==="left"?narrow.matches:phone.matches)drawer=(open??(drawer!==k))?k:"";
 else prefs.set(k,open??$(k==="left"?"side":"inspector").hidden);
 layout();
 if(drawer)$(drawer==="left"?"side":"inspector").querySelector("button").focus();
}
function dismiss(){
 const k=drawer;drawer="";layout();
 if(k)$(k==="left"?"menu":"info").focus();
}
window.addEventListener("resize",()=>{if(!narrow.matches||drawer==="right"&&!phone.matches)drawer="";layout();});
$("shade").onclick=dismiss;
function dialog(title,html){
 $("dialog").innerHTML=`<div class="cap"><h2 id="dialogTitle">${esc(title)}</h2>${mini("close","Close","x")}</div><div class="inside">${html}<p id="problem" role="alert"></p></div>`;
 if(!$("dialog").open)$("dialog").showModal();
}
function searchDialog(){
 dialog("Search workspace",'<input id="search" type="search" aria-label="Search workspace" placeholder="Find a series or saved question"><div id="results"></div>');
 $("search").focus();$("search").oninput=()=>{
  const q=$("search").value.toLowerCase();
  const list=data.items.filter(r=>(title(r)+" "+r.question+" "+origin(r)).toLowerCase().includes(q));
  $("results").innerHTML=block("Datasets",seriesButtons(q))+block("Investigations",list.map(r=>action("open:"+r.id,r.question+" · "+origin(r),"time","item")).join("")||empty("No matching investigations."));
 };
 $("search").oninput();
}
function guide(){
 const c=data.items.find(r=>r.id.startsWith("sample-")&&r.version===7)||data.items.find(r=>valid(r));
 dialog("Workbench guide",`<p>Explore the fictional Aldermere register. Selecting a dataset opens its published values. History opens a saved investigation.</p>
 ${c?action("open:"+c.id,"Open recorded example · "+title(c),"arrow","primary"):""}
 <ol><li>Select a month in Table. Compare filters differences, Chart tracks both releases.</li>
 <li>Open Evidence graph and select a source. Check the inspector before using Report.</li>
 <li>Expand Agent trace to compare proposals with actual reads. A withheld answer cannot be approved.</li>
 <li>Filter History by “awaiting review” for the queue. Approval enables JSON export and temporary recall. A dispute withdraws access. Live follow-ups are unavailable online.</li></ol>
 <h3>Shortcuts</h3>${fields([["⌘ / Ctrl K","Search workspace"],["/","Filter this view"],["↑ ↓","Choose row"],["← →","Resize focused divider"],["Escape","Close dialog or drawer"]])}`);
}
function compose(key){
 const x=data.changes.find(x=>x.series===key);
 dialog("New investigation",`<form id="ask"><p>${data.recorded?"Recorded demo · live inference is disabled. Use only fictional text. Draft a question or inspect a saved case.":"One authorized local job starts only when you select Investigate."}</p>
 <label>June revision question<input id="q" maxlength="180" required placeholder="How did June rail ridership change?"></label>
 <label>Example<select id="example"><option value="">Choose a series</option>${data.changes.map(x=>`<option value="${esc(x.series)}">${esc(x.title)}</option>`).join("")}</select></label>
 ${cutoff("day",current()?.day||data.days.at(-1))}
 <div class="line">${action("history","Browse history","time","",'type="button"')}<button id="go" class="primary" ${data.recorded||data.storage_error||data.items.some(r=>r.state==="working")?"disabled":""}>Investigate</button></div></form>`);
 $("example").onchange=()=>{const s=data.changes.find(x=>x.series===$("example").value);$("q").value=s?"How did "+s.title+" change?":"";};
 if(x){$("example").value=x.series;$("example").onchange();}
 $("q").focus();
 $("ask").onsubmit=async e=>{
  e.preventDefault();
  if(data.recorded||busy||$("go").disabled)return;
  busy=true;$("go").disabled=true;
  try{await start({op:"ask",question:$("q").value,day:$("day").value});}
  catch(err){if($("dialog").open)$("problem").textContent=err.message;else alertUser(err);}
  finally{busy=false;if($("dialog").open&&$("go"))$("go").disabled=false;}
 };
}
async function refresh(first=false,id){
 const ticket=++serial, snapshot=await api({op:"state"});
 if(ticket!==serial)return;
 data=snapshot;$("bar").inert=false;$("bar").setAttribute("aria-busy","false");
 if(first||id)choose(id||data.items[0]?.id);
 else if(active&&!liveCase())selectCase(null);
 paint();clearTimeout(timer);
 if(!data.storage_error&&data.items.some(r=>r.state==="working"))timer=setTimeout(()=>refresh().catch(alertUser),1000);
 else if(current())say(status(current()));
}
async function start(body){
 const result=await api(body);
 $("dialog").close();
 consoleTab="trace";
 await refresh(false,result.id);
}
function focusMain(){ $("main").focus({preventScroll:true});$("content").scrollTop=0; }
function setMonth(i,focus=false){
 month=i;
 $("content").innerHTML=surface();inspector();
 if(focus)$("content").querySelector(focus==="chart"?`[data-chart="${i}"]`:`[data-month="${i}"] button`)?.focus();
 say(describe(current(),i));
}
function moveNode(id,open){
 node=id;view="graph";page="case";paint();
 if(open){const el=$("ref-"+id);if(el){el.open=true;el.querySelector("summary").focus();}}
 else if(phone.matches)toggle("right",true);
 else{
  if($("inspector").hidden)toggle("right",true);
  $all("[data-node]").find(el=>el.dataset.node===id)?.focus({preventScroll:true});
 }
}
function searchHere(){
 if(drawer)dismiss();
 const field=$("lookup")||$("filter");
 if(field===$("filter")){$("datasets").open=true;toggle("left",true);}
 field.focus();
}
function reviewAction(op,c){
 return {op,id:c.id,digest:data.memory[c.id].digest};
}
async function click(act){
 const c=current(),[k,v]=act.split(":");
 if(k==="new"||k==="draft"||k==="pick")selection++;
 if(act==="close")return $("dialog").close();
 if(act==="dismiss")return dismiss();
 if(k==="left"||k==="right")return toggle(k);
 if(act==="theme"){dark=!dark;prefs.set("dark",dark);layout();return;}
 if(act==="clear")return clearError();
 if(act==="retry"){clearError();return refresh(!data);}
 if(!data)return;
 if(drawer&&k!=="revise"&&k!=="recall"&&k!=="approved"&&k!=="declined")dismiss();
 if(["page","history","series","open","guide"].includes(k))$("dialog").close();
 if(k==="console"||k==="tab"){
  consoleTab=k==="tab"?v:consoleTab?"":"trace";dock();
  (k==="tab"?$("console").querySelector('[aria-pressed=true]'):$("trace")).focus();return;
 }
 clearError();
 switch(k){
 case "issueOfficial":
  $("officialQuestion").value=`What did ${published[vintageIndex].id} report on ${v}?`;
  return reviewOfficial("preview");
 case "previewOfficial":case "peakOfficial":case "approveOfficial":case "declineOfficial":case "exportOfficial":
  return reviewOfficial(k.slice(0,-8));
 case "pick":return searchDialog();
 case "new":return compose();
 case "question":return compose(c.series);
 case "draft":return compose(v);
 case "guide":return guide();
 case "settings":return dialog("Settings",`<p>Appearance is saved on this device. Demo approvals are temporary (one hour, this tab). Enter only public example questions. Reset demo to start over.</p>${action("theme","Switch theme","moon","regular")} ${action("defaults","Reset layout","","regular")}${action("guide","Guide and shortcuts","help","link")}`);
 case "defaults":
  for(const s of ["left","right"]){prefs.set(s,true);prefs.set(s+"Width",null);}
  $("dialog").close();consoleTab="";dock();layout();return;
 case "anchor":{
   const a=await api({...reviewAction("context",c),day:c.day});
   if(current()?.id!==c.id)return;
   return dialog("Context budget",fields([["Native window",a.native_window+" tokens"],["Routing notes",a.routing_notes],["Optional evidence",a.bytes+" bytes"],["Body space with note",a.remaining_body_bytes+" bytes"],["Ancestors checked and excluded",a.excluded_ancestors]])+
   "<p>One compact record may accompany the evidence check. Actual token and output limits can exclude it. Earlier prompts stay out.</p>"+disclosure("Approved evidence",a.evidence)+disclosure("Approval chain",a.chain));
 }
 case "view":
  if(v==="chart"&&month<range)range=0;
  if(valid(c)&&(v==="table"||v==="diff")&&!visible(c).some(r=>r.period===month))subset=filters[0];
  view=v;paint();$("head").querySelector('[aria-pressed=true]')?.focus({preventScroll:true});$("content").scrollTop=0;return;
 case "series":await readDataset(v,data.days.at(-1));focusMain();return;
 case "page":case "history":
  selection++;page=v||"history";query="";consoleTab="";
  if(page==="vintages"||page==="ranks"){
   const op=page;
   published=null;retrievalData=null;paint();
   const ticket=selection;
   const answer=await api({op}).catch(err=>{
    if(ticket===selection&&page===op){$("content").innerHTML=empty("Verified evidence unavailable.")+action("page:"+op,"Try again","","regular");$("properties").textContent="Check local evidence files.";}
    throw err;
   });
   if(ticket!==selection||page!==op)return;
   if(op==="ranks")retrievalData=answer.rows;else published=answer.series;
  }
  if(page==="case"&&!current())choose(data.items[0]?.id);
  if(page==="memory"&&!active){choose(data.items[0]?.id);page="memory";}
  break;
 case "open":choose(v);break;
 case "memory":{
  const previous=query, y=$("content").scrollTop;
  choose(v);page="memory";query=previous;paint();$("content").scrollTop=y;
  toggle("right",true);
  if(!drawer)$("content").querySelector('[aria-current=true] button')?.focus({preventScroll:true});
  return;}
 case "sort":
  descending=sortBy===v?!descending:false;sortBy=v;
  $("content").innerHTML=surface();$("content").querySelector('[aria-sort]:not([aria-sort=none]) button').focus();return;
 case "month":return setMonth(+v,true);
 case "line":
  if(lines[1-Number(v)])lines[v]=!lines[v];else return say("At least one release must stay visible.");
  $("content").innerHTML=surface();$all(".legend")[+v].focus();return;
 case "reset-chart":lines=[true,true];range=0;break;
 case "node":return moveNode(v,false);
 case "minus":case "plus":pan.k=Math.min(2.5,Math.max(.6,pan.k+(k==="plus"?.2:-.2)));transformGraph();return;
 case "reset-graph":resetGraph();break;
 case "copy":
  {const r=points(c)[month];await navigator.clipboard.writeText([title(c),months[month]+" 2026",r.first,r.last,r.change,r.rate,c.rows[0].unit].join("\t"));say("Copied observation");return;}
 case "approved":case "declined":
  await api({op:"review",id:c.id,decision:k,receipt:c.receipt});return refresh();
 case "cancel":await api({op:"cancel",id:c.id});return refresh();
 case "parent":choose(data.memory[c.id].parent);break;
 case "recall":{
  const result=await api({op:"recall",question:$("recall").value,day:$("recallDay").value});
  await refresh(false,result.id);focusMain();return;}
 case "revise":{
  const reason=$("correction").value;
  if(!window.confirm("Apply "+reason+" to "+(reason==="reset"?"ALL investigations":"this case and its follow-ups")+"? This cannot be undone."))return;
  await api({...reviewAction("memory",c),reason});return refresh();}
 case "download":{
  if(!canExport(c))return;
  const verified=await api(reviewAction("export",c));
  saveJSON("Aldermere-"+c.series+".json",verified);return;}
 default:
  if(k.startsWith("cite-"))return moveNode(k.slice(5),true);
  if(k.startsWith("follow-")&&!data.recorded&&!busy){
   busy=true;
   try{await start({...reviewAction("continue",c),action:k.slice(7),day:$("recallDay").value});}finally{busy=false;}
  }
  return;
 }
 paint();focusMain();
}
document.addEventListener("click",e=>{
 const el=e.target.closest("button[data-act]");
 if(el){click(el.dataset.act).catch(e=>{if(drawer)dismiss();alertUser(e);});return;}
 const mark=e.target.closest("[data-chart],[data-node]");
 if(mark){if(mark.dataset.node)moveNode(mark.dataset.node,false);else setMonth(+mark.dataset.chart,"chart");return;}
 const row=e.target.closest("[data-month],[data-record]");
 if(row?.dataset.record)row.querySelector("button").click();
 else if(row)setMonth(+row.dataset.month,true);
});
document.addEventListener("change",e=>{
 const {id,value}=e.target;
 if(id==="rankQuery"){rankIndex=Number(value);paint();$("rankQuery").focus();return;}
 if(id==="vintage"){resetOfficial();vintageIndex=Number(value);paint();$("vintage").focus();return;}
 if(id==="subset"){
  subset=value;const rows=visible(current());
  if(rows.length&&!rows.some(r=>r.period===month))month=rows[0].period;
  paint();$("subset").focus();
 }else if(id==="range"){
  range=months.indexOf(value);setMonth(Math.max(month,range));$("range").focus();
 }else if(id==="asof")readDataset(dataset.series,value).catch(alertUser);
});
document.addEventListener("input",e=>{
 if(e.target.id==="officialQuestion"){resetOfficial();$("officialAnswer").replaceChildren();return;}
 if(e.target.id==="filter")$("series").innerHTML=seriesButtons(e.target.value);
 if(e.target.id==="lookup"){query=e.target.value.toLowerCase();$("content").innerHTML=surface();}
});
document.addEventListener("keydown",e=>{
 if($("dialog").open){
  if(["ArrowDown","ArrowUp"].includes(e.key)&&($("search")===e.target||e.target.closest("#results"))){
   const list=[$("search"),...$all("#results button")];
   e.preventDefault();
   list[list.indexOf(e.target)+(e.key==="ArrowDown"?1:-1)]?.focus();
  }
  return;
 }
 if(e.key==="Escape"){
  if(drawer)dismiss();else if(consoleTab){consoleTab="";dock();$("trace").focus();}
  return;
 }
 if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==="k"){e.preventDefault();if(data){if(drawer)dismiss();searchDialog();}return;}
 if(e.target.id==="officialQuestion"&&e.key==="Enter"&&!e.isComposing){
  e.preventDefault();reviewOfficial("preview").catch(alertUser);return;
 }
 if(e.target.matches("input,select,textarea"))return;
 if(e.key==="/"&&data){e.preventDefault();searchHere();return;}
 const vertex=e.target.closest("[data-node],[data-chart]");
 if(vertex&&["Enter"," "].includes(e.key)){e.preventDefault();vertex.dispatchEvent(new MouseEvent("click",{bubbles:true}));return;}
 const sep=e.target.closest(".handle");
 if(sep&&["ArrowLeft","ArrowRight"].includes(e.key)){
  e.preventDefault();const k=sep.id;
  prefs.set(k+"Width",resize(k,Number(sep.getAttribute("aria-valuenow"))+(e.key==="ArrowRight"?10:-10)*(k==="left"?1:-1)));return;
 }
 if(!["ArrowUp","ArrowDown"].includes(e.key))return;
 const row=e.target.closest("tbody tr");
 const nav=e.target.closest("#series,nav");
 if(!row&&!nav)return;
 e.preventDefault();
 const all=row?[...row.parentNode.rows]:[...nav.querySelectorAll("button")];
 const dest=all[all.indexOf(row||e.target)+(e.key==="ArrowUp"?-1:1)];
 if(!dest)return;
 if(dest.dataset.month!==undefined)setMonth(+dest.dataset.month,true);
 else (row?dest.querySelector("button"):dest)?.focus();
});
$("content").addEventListener("pointerover",e=>{
 const mark=e.target.closest("[data-chart]");
 if(mark&&$("pointer"))$("pointer").textContent=describe(current(),+mark.dataset.chart);
});
$("content").addEventListener("pointerout",e=>{
 if(e.target.closest("[data-chart]")&&$("pointer"))$("pointer").textContent=describe(current(),month);
});
document.addEventListener("pointerdown",e=>{
 const el=e.target.closest(".handle,.graph");
 if(!el||e.button!==0||e.target.closest(".vertex"))return;
 const k=el.id,scale=el.classList.contains("graph")?640/el.getBoundingClientRect().width:1;
 const {x,y}=pan||{},w=Number(el.getAttribute("aria-valuenow"));
 el.setPointerCapture(e.pointerId);
 el.onpointermove=evt=>{
  const dx=evt.clientX-e.clientX;
  if(k)resize(k,w+dx*(k==="left"?1:-1));
  else{pan.x=x+dx*scale;pan.y=y+(evt.clientY-e.clientY)*scale;transformGraph();}
 };
 el.onlostpointercapture=()=>{el.onpointermove=null;if(k)prefs.set(k+"Width",Number(el.getAttribute("aria-valuenow")));};
});
layout();
refresh(true).catch(err=>{$("content").textContent=err.message+" Reload or reset demo to retry.";alertUser(err);});
