const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const m={'p1':'bs27-0105-zapis-si','p2-1':'bs27-0107-loni-1','p2-2':'bs27-0107-loni-2','p2-3':'bs27-0107-loni-3','p2-4':'bs27-0107-loni-4'};
for(const n in m){const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});await p.goto('file://'+__dirname+'/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:m[n]+'.jpg',type:'jpeg',quality:90});await p.close();}
await b.close();})();
