const { chromium } = require('playwright'); const fs=require('fs'); const path=require('path');
(async()=>{const b=await chromium.launch(); const out=process.argv[2];
 const jobs=[['label-full-2268x2665',2268,2665,1,true],['box-full-4133x5909',4133,5909,1,true],
  ['label-preview-on-chalk',2268,2665,0.3,false],['box-preview-on-chalk',4133,5909,0.17,false],['logo-lockup-green',2000,900,0.5,false]];
 for(const [n,w,h,s,t] of jobs){const p=await b.newPage({viewport:{width:Math.round(w*s),height:Math.round(h*s)}});
  const svg=fs.readFileSync(path.join(out,n+'.svg'),'utf8');
  await p.setContent(`<html><body style="margin:0;background:transparent"><img src="data:image/svg+xml;base64,${Buffer.from(svg).toString('base64')}" style="width:${Math.round(w*s)}px;height:${Math.round(h*s)}px;display:block"></body></html>`);
  await p.screenshot({path:path.join(out,n+(s<1?'-small':'')+'.png'),omitBackground:t}); await p.close();}
 await b.close();})();
