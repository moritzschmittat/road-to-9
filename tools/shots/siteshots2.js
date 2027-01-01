// Website pictures from the test drive, Night and Day, at 2x. Usage: node siteshots2.js [name ...]
const {chromium}=require('playwright'); const fonts=require('./localfonts'); const fs=require('fs');
const OUT='/home/claude/road-to-9/img/'; const only=process.argv.slice(2); const sizes={};
const SUBJS='bio chem cs englang englit fm fre geog ger grk hist lat maths pe phys rs spa bio8461 chem8462 phys8463 maths1ma1 addm6993 hist1hi0 rsedqb englit1et0 englang1en0 fre8652 spa8692 dt8552 mus1mu0'.split(' ');
(async()=>{ const b=await chromium.launch();
 async function page(mode, vw, vh, hash){ const ctx=await b.newContext({viewport:{width:vw,height:vh}, deviceScaleFactor:2}); await fonts(ctx); const p=await ctx.newPage(); if (hash==='#calendar') await p.clock.setFixedTime(new Date('2026-12-07T16:30:00Z')); /* WEEKDATE: a normal school week */
   p.on('pageerror',e=>console.log('ERR',e.message));
   await p.goto('http://localhost:8770/'); await p.evaluate(m=>localStorage.setItem('r9-theme',m),mode);
   await p.goto('http://localhost:8770/app/?demo'+hash); await p.waitForTimeout(1300);
   await p.evaluate(()=>{ const d=document.querySelector('.demobar'); if (d) d.style.display='none'; S.settings.hide = {timerIntro:true}; S.settings.noDim = true; window.scrollTo(0,0); });
   await p.evaluate(()=>document.fonts.ready); await p.addStyleTag({content:'.pfoot,.sbtns,.aifoot,.spanel > *{position:static!important}'}); return {ctx,p}; }
 async function shotEl(p, name, mode, sel, pad=0, opts={}){ await p.evaluate(()=>{ const d=document.querySelector('.demobar'); if (d) d.style.display='none'; });
   const box = await p.evaluate(([sel,o])=>{ const els=[...document.querySelectorAll(sel)]; const e=o.nth!=null?els[o.nth]:els[0]; if(!e) return null; const r=e.getBoundingClientRect(); const top=(o.fromSel? document.querySelector(o.fromSel).getBoundingClientRect().top : r.top); return {x:r.left+scrollX, y:top+scrollY, w:o.w||r.width, h:o.h||((o.toSel?document.querySelector(o.toSel).getBoundingClientRect().bottom:r.bottom)-top)}; }, [sel,opts]);
   if (!box){ console.log('MISSING', name, sel); return; }
   const clip={x:Math.max(0,box.x-pad), y:Math.max(0,box.y-pad), width:Math.round(box.w+2*pad), height:Math.round(box.h+2*pad)};
   const png=__dirname+`/s-${name.replace('/','_')}-${mode}.png`; await p.screenshot({path:png, fullPage:true, clip});
   sizes[name]=[clip.width*2, clip.height*2]; return png; }
 const learnOf = n => `(()=>{ const c=Object.values(CARD).find(c=>c.n===${JSON.stringify(n)}); current={type:'learn', cards:[c.id], mins:${'45'}, phase:'work', ratings:{}, pr:{}}; resetTimer(); return c.id; })()`;
 const want = n => !only.length || only.includes(n) || (n.startsWith('subjects/') && only.includes('subjects'));
 const jobs=[];
 for (const mode of ['night','day']){
  if (want('session')){ const {ctx,p}=await page(mode,990,1000,'#study'); await p.evaluate(learnOf('Transport (3/5)')); await p.evaluate(()=>{ current.tab='timer'; timer.used=timer.base=754; timer.t0=Date.now(); timer.running=true; render(); const t=document.querySelector('.jlast'); if(t) t.remove(); }); await p.waitForTimeout(300); jobs.push(await shotEl(p,'session',mode,'#view .session',16)); await ctx.close(); }
  if (want('rate')){ const {ctx,p}=await page(mode,990,1200,'#study'); await p.evaluate(learnOf('Transport (3/5)')); await p.evaluate(()=>{ current.tab='rate'; render(); }); await p.waitForTimeout(200);
    await p.evaluate(()=>{ const vs=['2','1.5','2.5','1.5']; document.querySelectorAll('#view .spanel .pr[data-k]').forEach((r,i)=>{ const b=r.querySelector(`button[data-v="${vs[i%vs.length]}"]`); if(b) b.click(); }); });
    await p.waitForTimeout(150); await p.evaluate(()=>{ const t=document.querySelector('#view [data-todo]'); if(t){ t.value='Redo Q4 on haemoglobin'; t.dispatchEvent(new Event('input',{bubbles:true})); } const n=document.getElementById('note'); if(n){ n.value='Drew the circulatory system from memory, then 5 exam questions (17/20). Mixed up plasma and platelets once.'; n.dispatchEvent(new Event('input',{bubbles:true})); } });
    jobs.push(await shotEl(p,'rate',mode,'#view .session',16,{})); await ctx.close(); }
  if (want('week')){ const {ctx,p}=await page(mode,980,1000,'#calendar'); jobs.push(await shotEl(p,'week',mode,'#view section.panel:has(.wk-day)',16)); await ctx.close(); }
  if (want('topics')){ const {ctx,p}=await page(mode,1300,1000,'#study-bio'); await p.click('#openall'); await p.waitForTimeout(200); jobs.push(await shotEl(p,'topics',mode,'#view .board',6,{h:800})); await ctx.close(); }
  if (want('stats')){ const {ctx,p}=await page(mode,1000,1000,'#stats'); await p.waitForFunction(()=>/Yes/.test(document.querySelector('#track').textContent)); await p.evaluate(()=>{ document.querySelector('#mpanel').remove(); }); jobs.push(await shotEl(p,'stats',mode,'#track',16,{toSel:'#view .homecol'})); await ctx.close(); }
  if (want('pick')){ const {ctx,p}=await page(mode,1080,1000,'#settings'); await p.evaluate(()=>setShow('subjects')); jobs.push(await shotEl(p,'pick',mode,'#view section.panel:has(.subjpick)',16)); await ctx.close(); }
  if (want('data')){ const {ctx,p}=await page(mode,1080,1000,'#settings'); await p.evaluate(()=>setShow('account')); jobs.push(await shotEl(p,'data',mode,'#backup',16)); await ctx.close(); }
  if (want('privacy')){ const {ctx,p}=await page(mode,1080,1000,'#groups'); await p.waitForTimeout(500); await p.click('#gsharebtn'); await p.waitForTimeout(200); jobs.push(await shotEl(p,'privacy',mode,'#gshare',16)); await ctx.close(); }
  if (want('groupstatus')){ const {ctx,p}=await page(mode,760,1000,'#study'); await p.evaluate(()=>{ S.settings.shareStudying=true; S.settings.shareFeeling=true; S.settings.shareSubjects=true; S.settings.feel={v:'good', d:todayStr()}; S.settings.name='Sam'; location.hash='#groups'; }); await p.waitForTimeout(900); await p.evaluate(()=>render()); await p.waitForTimeout(300); jobs.push(await shotEl(p,'groupstatus',mode,'#view .gcard',16)); await ctx.close(); }
  if (want('phone')){ const {ctx,p}=await page(mode,390,664,'#study'); await p.evaluate(learnOf('Transport (3/5)')); await p.evaluate(()=>{ render(); scrollTo(0,0); const n=document.getElementById('netpill'); if(n) n.style.visibility='hidden'; }); await p.waitForTimeout(300); const png=__dirname+`/s-phone-${mode}.png`; await p.screenshot({path:png}); sizes.phone=[780,1328]; jobs.push(png); await ctx.close(); }
  if (want('ai')){ const {ctx,p}=await page(mode,900,1200,'#study'); await p.evaluate(learnOf('Transport (3/5)')); await p.evaluate(()=>{ current.tab='ai'; aiKind='exam'; aiSee=true; timer.used=60; render(); }); await p.waitForTimeout(300); await p.evaluate(()=>{ document.getElementById('aitext').rows=13; });
    jobs.push(await shotEl(p,'ai',mode,'#view .popwrap .spanel',16)); await ctx.close(); }
  if (want('multi')){ const {ctx,p}=await page(mode,900,1200,'#study'); await p.evaluate(()=>{ current=null; mtOpen(); mt.sid='chem'; render(); }); await p.waitForTimeout(200);
    await p.evaluate(()=>{ const names=['Atomic structure','Periodic table (1/2)','Periodic table (2/2)','Ionic bonding (1/2)','Group 7 - halogens','Reactivity series (1/2)','Reactivity series (2/2)','Rates of reaction (1/2)','Energetics (1/2)','Elements, compounds and mixtures (2/2)']; document.querySelectorAll('.mtrow').forEach(r=>{ if (names.includes(r.querySelector('span').textContent)) r.querySelector('input').click(); });
      document.querySelector('.mtsecs').style.cssText='max-height:none;overflow:visible;columns:3'; document.querySelector('.mtbar').style.position='static'; document.activeElement.blur(); window.scrollTo(0,0); }); await p.waitForTimeout(200);
    jobs.push(await shotEl(p,'multi',mode,'#view .mtp',16)); await ctx.close(); }
  if (want('multirate')){ const {ctx,p}=await page(mode,900,1200,'#study'); await p.evaluate(()=>{ const names=['Atomic structure','Periodic table (1/2)','Ionic bonding (1/2)','Group 7 - halogens','Reactivity series (1/2)','Rates of reaction (1/2)','Alkanes']; const ids=SUBJ.chem.cards.filter(c=>names.includes(c.n)).map(c=>c.id);
      current={type:'review',multi:true,cards:ids,mins:45,nolimit:true,phase:'work',ratings:{},pr:{},lv:{},off:{},tick:{},actual:70,tab:'rate',note:'Test with 14 questions, 38 out of 52. Lost marks on halogen displacement.'}; [1,1.5,2,2,1.5,2.5].forEach((v,i)=>current.lv[ids[i]]=v); current.off[ids[6]]=1; render(); }); await p.waitForTimeout(300); jobs.push(await shotEl(p,'multirate',mode,'#view .session',16)); await ctx.close(); }
  if (want('refresher')){ const {ctx,p}=await page(mode,990,1200,'#study'); await p.evaluate(()=>{ const c=Object.values(CARD).find(c=>c.n==='Variety of living organisms'); current={type:'review',cards:[c.id],mins:5,cm:{[c.id]:5},phase:'work',ratings:{},pr:{},tab:'timer'}; resetTimer(); current.tab='timer'; timer.used=timer.base=140; timer.t0=Date.now(); timer.running=true; render(); }); await p.waitForTimeout(300); jobs.push(await shotEl(p,'refresher',mode,'#view .session',16)); await ctx.close(); }
  if (want('step-session')){ const {ctx,p}=await page(mode,620,900,'#study'); await p.evaluate(learnOf('Periodic table (1/2)')); await p.evaluate(()=>{ current.mins=30; current.tab='timer'; timer.total=30*60; timer.used=754; timer.running=false; render(); document.querySelectorAll('#view .session .points > li').forEach((l,i)=>{ if(i>1) l.style.display='none'; }); }); await p.waitForTimeout(300);
    await p.evaluate(()=>{ document.querySelectorAll('#view .session .points > li').forEach((l,i)=>{ if(i>1) l.style.display='none'; }); const td=document.querySelector('.jlast'); if(td) td.remove(); }); jobs.push(await shotEl(p,'step-session',mode,'#view .session',10,{h:456-20})); await ctx.close(); }
  if (want('step-rate')){ const {ctx,p}=await page(mode,420,1200,'#study'); await p.evaluate(learnOf('Periodic table (1/2)')); await p.evaluate(()=>{ current.tab='rate'; render(); }); await p.waitForTimeout(200);
    await p.evaluate(()=>{ const vs=['2','1.5','2.5']; document.querySelectorAll('#view .spanel .pr[data-k]').forEach((r,i)=>{ const b=r.querySelector(`button[data-v="${vs[i%vs.length]}"]`); if(b) b.click(); }); });
    const h = await p.evaluate(()=>{ const sp=document.querySelector('#view .spanel'), rows=sp.querySelectorAll('.rategrid .points > li'); const last=rows[Math.min(1, rows.length-1)]; return Math.round((last.closest('li')||last).getBoundingClientRect().bottom - sp.getBoundingClientRect().top + 4); });
    jobs.push(await shotEl(p,'step-rate',mode,'#view .spanel',10,{h})); await ctx.close(); }
  if (want('step-refresh')){ const {ctx,p}=await page(mode,430,1200,'#study-bio'); await p.waitForTimeout(400);
    const idx = await p.evaluate(()=>{ const cs=[...document.querySelectorAll('.bchunk')]; return cs.findIndex(c=>/Variety of living organisms/.test(c.querySelector('.nm').textContent)); });
    await p.evaluate(i=>document.querySelectorAll('.bchunk')[i].querySelector('[data-topen]').click(), idx); await p.waitForTimeout(200); await p.evaluate(i=>{ const c=document.querySelectorAll('.bchunk')[i]; const h=[...c.querySelectorAll('button,a')].find(x=>/History/.test(x.textContent)); if(h) h.click(); }, idx); await p.waitForTimeout(400);
    jobs.push(await shotEl(p,'step-refresh',mode,'.bchunk',8,{nth:idx})); await ctx.close(); }
  for (const sid of SUBJS){ if (!want('subjects/'+sid)) continue;
    const {ctx,p}=await page(mode,1080,900,'#study');
    await p.evaluate(sid=>{ const had = S.settings.subjects.includes(sid);
      S.settings.subjects = [sid]; applySubjects();   // one subject only, so the 'Next' dates look like a normal plan
      if (!had){ const sb=SUBJ[sid]; let h=sid.length*977+13; const rnd=()=>{ h=(h*9301+49297)%233280; return h/233280; }; const today=todayStr();
        sb.cards.forEach((c,i)=>{ const done=rnd()<0.5; const base= done ? 1+rnd()*1.1 : 1.8+rnd()*1.2;
          c.p.forEach((_,j)=>{ S.pts[pk(c.id,j)] = Math.min(3, Math.max(1, Math.round((base+(rnd()-0.5)*1.2)*2)/2)); });
          const r=deriveR(c.p.map((_,j)=>S.pts[pk(c.id,j)])); S.cards[c.id] = done && r<=2 ? {st:'review', lvl:r, n:2, stg:1, due:addDays(today, 1+Math.floor(rnd()*12))} : {st:'new', lvl:r, n:0}; S.rh[c.id]=[{d:addDays(today,-25), v:r}]; }); }
      window.__npCache = null; location.hash='#study-'+sid; }, sid);
    await p.waitForTimeout(900); await p.click('#openall'); await p.waitForTimeout(150); await p.evaluate(()=>{ window.scrollTo(0,0); const d=document.querySelector('.demobar'); if (d) d.style.display='none'; });
    const box = await p.evaluate(()=>{ const h=document.querySelector('#view h1'); const board=document.querySelector('.board'); const cols=[...board.querySelectorAll(':scope > .bstack')]; const br=board.getBoundingClientRect(); const last=cols.filter(c=>c.getBoundingClientRect().right<=br.right+1).pop(); const top=(h||board).getBoundingClientRect().top - 4;
       return {x:br.left, y:top+scrollY-8, w:last.getBoundingClientRect().right-br.left}; });
    const clip={x:box.x-8, y:box.y, width:Math.round(box.w+16), height:620}; const png=__dirname+`/s-subjects_${sid}-${mode}.png`; await p.screenshot({path:png, fullPage:true, clip}); sizes['subjects/'+sid]=[clip.width*2, clip.height*2]; jobs.push(png); await ctx.close(); }
 }
 fs.writeFileSync(__dirname+'/sizes.json', JSON.stringify(sizes,null,1)); console.log(JSON.stringify(sizes)); await b.close(); })();
