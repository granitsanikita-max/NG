const { chromium } = require('playwright'); const fs=require('fs'); const path=require('path');
(async()=>{const out=process.argv[2]; const b64=n=>fs.readFileSync(path.join(out,n)).toString('base64');
const L=b64('label-full-2268x2665.png'), B=b64('box-full-4133x5909.png');
const html=`<html><body style="margin:0;background:#E9E4DC;display:flex;gap:70px;align-items:flex-end;justify-content:center;height:900px;padding-bottom:60px;box-sizing:border-box;font-family:sans-serif">
<div style="position:relative;width:200px;height:700px">
 <div style="position:absolute;left:78px;top:0;width:44px;height:40px;background:#fafafa;border-radius:6px 6px 0 0;box-shadow:inset -6px 0 10px rgba(0,0,0,.08)"></div>
 <div style="position:absolute;left:55px;top:38px;width:90px;height:52px;background:#f6f6f6;border-radius:4px;box-shadow:inset -8px 0 12px rgba(0,0,0,.08)"></div>
 <div style="position:absolute;left:0;top:88px;width:200px;height:612px;border-radius:10px;overflow:hidden;background:url(data:image/png;base64,${L}) no-repeat;background-size:auto 612px;background-position:-${Math.round(606*612/2665)-100}px 0;box-shadow:inset -40px 0 50px rgba(0,0,0,.25), inset 30px 0 40px rgba(255,255,255,.08), 0 20px 40px rgba(0,0,0,.15)"></div>
</div>
<div style="position:relative;width:250px;height:780px;overflow:hidden;background:url(data:image/png;base64,${B}) no-repeat;background-size:${Math.round(4133*780/3619)}px auto;background-position:-${Math.round(2272*780/3619)}px -${Math.round(1151*780/3619)}px;box-shadow:inset -20px 0 30px rgba(0,0,0,.18), 0 25px 45px rgba(0,0,0,.18)"></div>
</body></html>`;
const b=await chromium.launch(); const p=await b.newPage({viewport:{width:800,height:900},deviceScaleFactor:2});
await p.setContent(html); await p.screenshot({path:path.join(out,'mockup-rosenwyn.png')}); await b.close();})();
