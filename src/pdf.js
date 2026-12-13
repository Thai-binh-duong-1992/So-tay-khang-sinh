const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch(); const pg=await b.newPage();
 await pg.goto('file://'+__dirname+'/sotay.html'); await pg.waitForLoadState('networkidle');
 const over=await pg.evaluate(()=>[...document.querySelectorAll('section.page')].map((s,i)=>{const bd=s.querySelector('.body');if(!bd)return null;const f=s.querySelector('.pf').getBoundingClientRect();let m=0;bd.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();if(q.height>0)m=Math.max(m,q.bottom)});const r=bd.getBoundingClientRect();if(bd.scrollWidth>bd.clientWidth+1)return [i+1,'ngang'];return [i+1,Math.round(m-f.top)]}).filter(x=>x&&(x[1]==='ngang'||x[1]>-3)));
 console.log('TRAN:',JSON.stringify(over));
 const free=await pg.evaluate(()=>[...document.querySelectorAll('section.page')].map((s,i)=>{const bd=s.querySelector('.body');if(!bd)return null;const f=s.querySelector('.pf').getBoundingClientRect();let m=0;bd.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();if(q.height>0)m=Math.max(m,q.bottom)});return [i+1,Math.round(f.top-m)]}).filter(Boolean));
 console.log('CON TRONG(px):',JSON.stringify(free));
 await pg.pdf({path:__dirname+'/so-tay-khang-sinh.pdf',preferCSSPageSize:true,printBackground:true});
 await b.close();
})();
