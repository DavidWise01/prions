// node shot.js FILE OUTSTEM canvasId1 canvasId2 : full-page png + each canvas, report page errors and ELI5 length
const {chromium}=require('playwright');const [,,file,out,...ids]=process.argv;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:900}});const errs=[];
p.on('pageerror',e=>errs.push(e.message));await p.goto('file://'+file);await p.waitForTimeout(1200);
for(const id of ids){const el=await p.$('#'+id);if(el)await el.screenshot({path:`${id}.png`})}
await p.screenshot({path:out+'.png',fullPage:true});
const eli=await p.evaluate(()=>{const e=document.querySelector('.eli');return e?e.innerText.length:-1});
console.log('errors',JSON.stringify(errs),'eli chars',eli);await b.close();if(errs.length||eli<1000){console.log('REFUSED: page errors or ELI5 under 1000 characters');process.exit(1)}})();
