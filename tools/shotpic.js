const {chromium}=require('playwright');const [,,file,out]=process.argv;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1240,height:1000}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+file);await p.waitForTimeout(500);console.log('errors',JSON.stringify(errs));if(errs.length){await b.close();process.exit(1)}const el=await p.$('#cv');await el.screenshot({path:out});await b.close()})();
