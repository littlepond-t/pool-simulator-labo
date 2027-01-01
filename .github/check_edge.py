import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
  opts={'viewport':{'width':920,'height':640}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  import sys
  version=sys.argv[2]
  p.goto(pathlib.Path('candidate.html' if version=='candidate' else 'REAL_POOL_SIMULATOR_0.3.394-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  side=0 if profile=='desktop' else 1
  p.evaluate("""side=>{
   const a=window.__api,M=a.MATCH;
   window.__BILLIARD_HEADLESS_AUDIT__=true;window.__auditTimeScale=12;
   Object.assign(M,{mode:'spectator',spectatorPaused:false,aiBusy:false,fujiyamaRule:'osaka',fujiyamaStarter:side,raceTo:2,
     fujiyamaBaseSides:['low','high'],fujiyamaHandicap:[5,5],aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
   a.configureGame('fujiyama',true);
   const S=a.S,log=[];let mode=S.mode,num=M.shotNo;
   window.readStats=()=>{
     let stats={n:log.length,judged:0,plans:0,aligned:0,oppScores:0,eight:0,lockFault:0,kept:0,nextScore:0,bank:0,trim:0,pace:0,aggregate:0,missing:0};
     for(let i=0;i<log.length;i++){
      const r=log[i],s=log[i+1],own=r.t,opp=1-own;
      if(r.judged)stats.judged++;
      if(r.plan)stats.plans++;
      if(r.aligned)stats.aligned++;
      if(r.bank)stats.bank++;
      if(r.trim)stats.trim++;
      if(r.pace)stats.pace++;
      if(r.agg)stats.aggregate++;
      if(!r.judged||r.token!==r.ticket)stats.missing++;
      if(r.first===8){
       stats.eight++;
       if(!r.legal)stats.lockFault++;
       if(s&&s.h===r.h&&s.t===own){
        stats.kept++;
        const u=log[i+2],after=u?.h===s.h?u.p:M.fujiyamaHalfScores?.[s.h-1];
        if(after?.[own]>s.p[own])stats.nextScore++;
       }
      }
      if(s&&s.h===r.h&&s.t===opp){
       const u=log[i+2],after=u?.h===s.h?u.p:M.fujiyamaHalfScores?.[s.h-1];
       if(after?.[opp]>s.p[opp])stats.oppScores++;
      }
     }
     return stats;
   };
   window.flow={attempts:0,episodes:[0,0],miss:0};
   Object.defineProperty(S,'mode',{configurable:true,enumerable:true,get(){return mode},set(v){
     if(v==='running'&&mode!==v){
      const plan=M.aiPlan,z=plan?.reducedBank556,prm=plan?.prm,t=M.turn,h=M.fujiyamaHalf,pre=M.fujiyamaHalfScores?.[0];
      const bank=!!z?.flatRead,trim=bank&&Math.abs(z.offset)>0,pace=bank&&z.offset===0&&prm?.speed===4;
      if(bank&&(!plan.winningShot||z.samples.filter(x=>x.matched&&x.score).length!==13))flow.miss++;
      log.push({h,t,p:[...M.points],token:S.rules.judgeTokenAtShot,legal:S.rules.legalAtShot?.includes(8),plan:!!prm,
       aligned:!!prm&&['speed','aim'].every(k=>Math.abs(prm[k]-M.lastActual?.[k])<1e-7),bank,trim,pace,
       agg:h===2&&M.points[t]+1<M.fujiyamaHandicap[t]&&pre[t]+M.points[t]===pre[1-t]+M.fujiyamaHandicap[1-t]});
      flow.attempts++;flow.episodes[h-1]++;
     }
     mode=v;
   }});
   Object.defineProperty(M,'shotNo',{configurable:true,enumerable:true,get(){return num},set(v){
     if(v===num+1&&log.length){
      const r=log.at(-1);r.judged=true;r.ticket=S.rules.judgeTokenAtShot;
      const hit=S.runEvents?.find(e=>e.type==='ball'&&(e.a===0||e.b===0));r.first=hit?.a||hit?.b;
     }num=v;
   }})
  }""",side)
  import time
  start=last=time.monotonic()
  seen=-1
  while time.monotonic()-start<940:
   p.wait_for_timeout(2000)
   z=p.evaluate("""()=>{const {MATCH:m,S:s}=window.__api;
   return {over:m.rackOver,won:!!s.rules.won,lost:!!s.rules.lost,final:m.fujiyamaHalfScores,active:m.mode==='spectator'&&s.rules.game==='fujiyama'&&m.aiGrades.every(g=>g==='god'),paused:m.spectatorPaused,renderer:document.body.dataset.renderer, ...flow}}""")
   assert not errors and z['active'] and not z['miss']
   if z['over']:break
   if z['attempts']!=seen:seen=z['attempts'];last=time.monotonic()
   if time.monotonic()-last>72:break
  print('METRIC',side,z['renderer'],z['over'],z['attempts'],z['episodes'],p.evaluate('window.readStats()'),z['paused'],flush=True)
  stats=p.evaluate('window.readStats()')
  assert stats['n']==stats['judged'] and not stats['missing'] and not stats['lockFault']
  assert z['over'] and (z['won']!=z['lost']) and min(z['episodes'])>0
  assert len(z['final'])==2 and all(isinstance(f,list) and len(f)==2 for f in z['final'])
  a,c=[sum(f[i] for f in z['final']) for i in (0,1)]
  if a!=c:assert z['won']==(a>c)
  print('PASS',side,'starterWon',z['won'] if side==0 else z['lost'],'tie',a==c,flush=True)
  b.close()
