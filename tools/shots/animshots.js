// Records the homepage animations from the real app: a series of states of one box, each a 2x picture, plus how to get from one to the next.
// animpack.py turns them into one atlas (first picture and the patches that change) and a timeline. node animshots.js [scene ...]
const {chromium}=require('playwright');const fonts=require('./localfonts');const fs=require('fs');const only=process.argv.slice(2);
(async()=>{const b=await chromium.launch();
async function pg(mode,vw,vh,hash,phone){const c=await b.newContext({viewport:{width:vw,height:vh},deviceScaleFactor:2,reducedMotion:'reduce'});await fonts(c);const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));if(hash==='#calendar')await p.clock.setFixedTime(new Date('2026-12-07T16:30:00Z'));await p.goto('http://localhost:8770/');await p.evaluate(m=>localStorage.setItem('r9-theme',m),mode);await p.goto('http://localhost:8770/app/?demo'+hash);await p.waitForTimeout(1300);await p.evaluate(ph=>{const d=document.querySelector('.demobar');if(d)d.style.display='none';S.settings.hide={timerIntro:true};if(!ph)S.settings.noDim=true;/* a card on its own: no dark page behind its corners; the phone shows the lights going down */scrollTo(0,0)},!!phone);await p.evaluate(()=>document.fonts.ready);
 await p.addStyleTag({content:'*{transition:none!important;animation:none!important;caret-color:transparent!important}'+(phone?'footer{visibility:hidden!important}#netpill,.demotag{visibility:hidden!important}':'#view .session h2.topic{max-width:300px}'.repeat(vw===390)+'.pfoot,.sbtns,.aifoot,.spanel > *{position:static!important}#mainnav{visibility:hidden!important}')});return p}
const learn=n=>`(()=>{const c=Object.values(CARD).find(c=>c.n===${JSON.stringify(n)});current={type:'learn',cards:[c.id],mins:45,phase:'work',ratings:{},pr:{}};resetTimer();render();const t=document.querySelector('.jlast');if(t)t.remove();scrollTo(0,0)})()`;
const SEC=[0,1,2,3,4,6,9,14,21,30,42,58,78,102,130,162,198,238,282,328,376,424,472,518,562,602,638,668,694,714,729,740,747,751,753,754];
const setT=(p,s)=>p.evaluate(s=>{document.getElementById('clock').textContent=String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');document.getElementById('barfill').style.width=(s/2700*100)+'%'},s);
const running=(p,s)=>p.evaluate(s=>{timer.used=timer.base=s;timer.t0=Date.now();timer.running=true;render();timer.running=false;const t=document.querySelector('.jlast');if(t)t.remove();scrollTo(0,0)},s);

class Rec{constructor(p,name,mode){Object.assign(this,{p,name,mode,steps:[],k:0})}
 async box(a,z){const r=await this.p.evaluate(([a,z])=>{const q=s=>typeof s==='string'?document.querySelector(s):[...document.querySelectorAll(s[0])][s[1]];const x=q(a).getBoundingClientRect(),y=q(z||a).getBoundingClientRect();return {x:x.left+scrollX,y:x.top+scrollY,width:Math.max(x.right,y.right)-x.left,height:y.bottom-x.top}},[a,z]);for(const k in r)r[k]=Math.round(r[k]);this.clip=r}
 async snap(){await this.p.screenshot({path:`A/${this.name}-${this.mode}-${this.k++}.png`,fullPage:this.name!=='h-phone',clip:this.clip})}
 // centre of an element, as a share of the picture
 async at(sel,i=0,dx=.5,dy=.5){return this.p.evaluate(([s,i,c,dx,dy])=>{const e=[...document.querySelectorAll(s)][i];const r=e.getBoundingClientRect();return [(r.left+scrollX+r.width*dx-c.x)/c.width,(r.top+scrollY+r.height*dy-c.y)/c.height]},[sel,i,this.clip,dx,dy])}
 async rects(sels){return this.p.evaluate(([sels,c])=>sels.flatMap(s=>{const [q,pad=0]=Array.isArray(s)?s:[s];return [...document.querySelectorAll(q)].map(e=>e.getBoundingClientRect()).filter(r=>r.width&&r.height).map(r=>[r.left+scrollX-c.x-pad,r.top+scrollY-c.y-pad,r.width+2*pad,r.height+2*pad]).filter(r=>r[0]<c.width&&r[1]<c.height&&r[0]+r[2]>0&&r[1]+r[3]>0)}),[sels,this.clip])}
 // a step: optional tap at a point, the change, and how it comes in. wait = pause before it (ms)
 async step(o,change){const s={wait:0,fx:'fade',d:220,stagger:0,...o};if(change)await change();await this.p.waitForTimeout(30);if(o.boxes)s.boxes=await this.rects(o.boxes);await this.snap();this.steps.push(s)}
 async end(){fs.writeFileSync(`A/${this.name}-${this.mode}.json`,JSON.stringify({w:this.clip.width,h:this.clip.height,steps:this.steps}));console.log(this.name,this.mode,this.k,'pictures',this.clip.width+'x'+this.clip.height);await this.p.context().close()}}

const SC={
 // Start is tapped, the timer runs
 async session(mode,k){const h=k==='h',p=await pg(mode,h?860:390,1600,'#study'),n=h?'Transport (3/5)':'Variety of living organisms';const r=new Rec(p,k+'-session',mode);
  await p.evaluate(learn(n));await running(p,754);await p.waitForTimeout(200);await r.box('#view .session');const H=r.clip.height;
  await p.evaluate(learn(n));await p.addStyleTag({content:`#view .session{min-height:${H}px;display:flex;flex-direction:column}#view .session .sbtns{margin-top:auto}`});await p.evaluate(()=>{const h=document.querySelector('#view .session');scrollTo(0,0)});await p.waitForTimeout(100);
  const s0=await p.evaluate(()=>{const x=document.querySelector('#view .session').getBoundingClientRect();return {x:Math.round(x.left+scrollX),y:Math.round(x.top+scrollY)}});const fin={...r.clip};r.clip={...r.clip,...s0};await r.snap();
  const tap=await r.at('#tgo');r.clip=fin;
  await r.step({wait:700,tap,d:260,whole:true},async()=>{await running(p,0);await setT(p,0)});
  for(const s of SEC.slice(1))await r.step({wait:s<4?170:s>740?120:62,fx:'cut',d:0,boxes:['.sbtns .timer']},()=>setT(p,s));await r.end()},
 // the days fill up, card by card
 async week(mode,k){const h=k==='h',p=await pg(mode,h?1160:390,h?1600:4000,'#calendar');const r=new Rec(p,k+'-week',mode);if(h)await r.box('#view section.panel:has(.wk-day)');else await r.box(['.wk-day',0],['.wk-day',1]);
  const st=await p.addStyleTag({content:'.wk-s,.wk-sum{visibility:hidden!important}'});await r.snap();const N=h?4:2;const bx=[];for(let i=0;i<N;i++)bx.push([`:nth-match`,i]);
  const boxes=await p.evaluate(([N,c])=>[...document.querySelectorAll('.wk-day')].slice(0,N).flatMap(d=>[...d.querySelectorAll('.wk-s'),d.querySelector('.wk-sum')].filter(Boolean).map(e=>{const r=e.getBoundingClientRect();return [r.left+scrollX-c.x-1,r.top+scrollY-c.y-1,r.width+2,r.height+2]})),[N,r.clip]);
  await st.evaluate(e=>e.remove());await r.step({wait:350,fx:'rise',d:420,stagger:h?130:190,fixed:boxes});await r.end()},
 // three spec points get their colour, then a note
 async rate(mode,k){const h=k==='h',p=await pg(mode,h?860:390,1600,'#study');const r=new Rec(p,k+'-rate',mode);await p.evaluate(learn(h?'Variety of living organisms':'Level of organisation'));await p.evaluate(()=>{current.tab='rate';render()});await p.waitForTimeout(150);await r.box('#view .spanel');await r.snap();
  const vs=['2','2.5','1.5'],n=await p.evaluate(()=>document.querySelectorAll('#view .spanel .pr[data-k]').length);
  for(let i=0;i<n;i++){const v=vs[i%3],q=`#view .spanel .pr[data-k] button[data-v="${v}"]`;const tap=await r.at(q,i);await r.step({wait:i?640:900,tap,d:160},()=>p.evaluate(([q,i])=>{document.querySelectorAll(q)[i].click();document.activeElement.blur()},[q,i]))}
  const type=(sel,t)=>p.evaluate(([sel,t])=>{const e=document.querySelector(sel);if(!e)return;e.value=t;e.dispatchEvent(new Event('input',{bubbles:true}))},[sel,t]);
  const N='Drew it from memory, then 5 exam questions (17/20).',T='Redo Q4 on pathogens';
  for(let i=3;i<=N.length+2;i+=3)await r.step({wait:i===3?(await r.at('#note'),500):45,fx:'cut',d:0,...(i===3?{tap:await r.at('#note',0,.8,.5)}:{})},()=>type('#note',N.slice(0,i)));
  if(await p.evaluate(()=>!!document.querySelector('#view [data-todo]')))for(let i=3;i<=T.length+2;i+=3)await r.step({wait:i===3?400:45,fx:'cut',d:0,...(i===3?{tap:await r.at('#view [data-todo]',0,.8,.5)}:{})},()=>type('#view [data-todo]',T.slice(0,i)));
  await r.end()},
 // the answer comes up, then every bar grows
 async stats(mode,k){const h=k==='h',p=await pg(mode,h?940:390,3000,'#stats');await p.waitForFunction(()=>/Yes/.test(document.querySelector('#track').textContent));await p.evaluate(()=>{const m=document.querySelector('#mpanel');if(m)m.remove()});await p.waitForTimeout(200);const r=new Rec(p,k+'-stats',mode);await r.box(h?'#track':'#view .homecol','#view .homecol');
  const st=await p.addStyleTag({content:'#track .tkh,#track .tkbar,#track .tkv,#track .tks,#view .homecol .stack i,#view .homecol .pp{visibility:hidden!important}'});await r.snap();
  if(h){const s2=await p.addStyleTag({content:'#track .tkh,#track .tkbar,#track .tkv,#track .tks{visibility:visible!important}'});await r.step({wait:350,fx:'wipe',d:900,boxes:[['#track .tkbar',12]]});
   // the same picture again: only the words are still missing on screen
   await r.step({wait:-350,fx:'rise',d:420,stagger:110,boxes:[['#track .tkh',1],['#track .tkv',1],['#track .tkbar .out span',1],['#track .tks',1]]})}
  await st.evaluate(e=>e.remove());const rows=await p.evaluate(c=>[...document.querySelectorAll('#view .homecol .sp')].map(x=>['.stack','.pp'].map(q=>{const r=x.querySelector(q).getBoundingClientRect();return [r.left+scrollX-c.x-1,r.top+scrollY-c.y-1,r.width+2,r.height+2]})),r.clip);
  await r.step({wait:h?-250:350,fx:'wipe',d:800,stagger:110,fixed:rows.map(x=>x[0]),with:rows.map(x=>x[1])});await r.end()},
 // grey squares turn into the colours of how well you know each point
 async topics(mode,k){if(k!=='h')return;for(const [s,id,todo] of [['bio','bio-2.30','Draw the digestive system and label it'],['maths','maths-1.7.1','Two past paper questions on ratio'],['hist','hist-2A.8','Who did what: Fleming, Florey and Chain']]){const p=await pg(mode,420,9000,'#study');await p.evaluate(([id,t])=>{setTodo(id,[t]);location.hash=subjHref(CARD[id].sid,id)},[id,todo]);await p.waitForTimeout(500);
  await p.addStyleTag({content:'#sjdet .pfoot{display:none!important}#sjdet{padding-bottom:16px!important}'});const r=new Rec(p,'h-topics-'+s,mode);await r.box('#sjdet');
  const st=await p.addStyleTag({content:'#sjdet .sjtl .rag,#sjdet .sjn .rag{visibility:hidden!important}#sjdet .cell{background:transparent!important;border:0!important;box-shadow:inset 0 0 0 1.5px var(--line)!important}'});await r.snap();await st.evaluate(e=>e.remove());
  const f=await p.evaluate(c=>{const R=e=>{const r=e.getBoundingClientRect();return [r.left+scrollX-c.x-1,r.top+scrollY-c.y-1,r.width+2,r.height+2]},q=s=>[...document.querySelectorAll('#sjdet '+s)].map(R);return {tl:q('.sjtl .rag'),no:q('.sjn .rag'),ce:q('.cell')}},r.clip);
  await r.step({wait:400,fx:'pop',d:340,total:1100,fixed:f.tl});if(f.no.length)await r.step({wait:-100,fx:'pop',d:300,total:300,fixed:f.no});await r.step({wait:-100,fx:'pop',d:340,total:800,fixed:f.ce});await r.end()}},
 // one switch goes on, and off again
 async privacy(mode,k){const h=k==='h',p=await pg(mode,h?860:390,1800,'#groups');await p.waitForTimeout(500);await p.waitForTimeout(200);await p.evaluate(()=>document.activeElement.blur());const r=new Rec(p,k+'-privacy',mode);await r.box('#gshare');await r.snap();
  for(const [q,w] of h?[['#gshowstudy',700],['#gshowfeel',900],['#gshowfeel',1300],['#gshowstudy',500]]:[['#gshowstudy',800],['#gshowstudy',1500]]){const tap=await r.at(q);await r.step({wait:w,tap,d:180},async()=>{await p.evaluate(q=>{document.querySelector(q).click();document.activeElement.blur()},q);await p.waitForTimeout(300);const o=r.clip;await r.box('#gshare');if(r.clip.height!==o.height)console.log('height',o.height,r.clip.height);r.clip={...r.clip,height:o.height}})}await r.end()},
 // a day on the phone: calendar, study, start
 async phone(mode,k){if(k!=='h')return;const p=await pg(mode,390,780,'#calendar',true);const r=new Rec(p,'h-phone',mode);r.clip={x:0,y:0,width:390,height:780};await r.snap();const nav=await r.at('#mainnav a, #mainnav button',0);
  await r.step({wait:900,tap:nav,d:240,whole:true},async()=>{await p.evaluate(()=>{location.hash='study'});await p.waitForTimeout(500);await p.evaluate(learn('Level of organisation'));await p.waitForTimeout(150)});
  const tap=await r.at('#tgo');await r.step({wait:900,tap,d:280,whole:true},async()=>{await running(p,0);await setT(p,0);await p.waitForTimeout(100)});   // the lights go down
  for(const s of SEC.slice(1))await r.step({wait:s<4?170:s>740?120:62,fx:'cut',d:0,boxes:['.sbtns .timer']},()=>setT(p,s));await r.end()}
};
for(const mode of ['night','day'])for(const s of Object.keys(SC)){if(only.length&&!only.includes(s))continue;for(const k of ['h','m'])await SC[s](mode,k)}
await b.close()})()
