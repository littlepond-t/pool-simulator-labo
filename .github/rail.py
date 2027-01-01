import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
  opts={'viewport':{'width':920,'height':640}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  import sys
  group=sys.argv[2]
  version='base' if sys.argv[2].startswith('base') else 'candidate'
  p.add_init_script("let rpsSeed="+str(104061 if profile=='desktop' else 104062)+";window.draws=0;Math.random=()=>(++window.draws,(rpsSeed=(Math.imul(1664525,rpsSeed)+1013904223)>>>0)/4294967296)")
  seed=104187
  p.add_init_script("window.synthSeed=104187;window.rpsTime="+str(float(group.split('_')[0]))+';window.after41='+str(float(group.split('_')[1])))
  p.goto(pathlib.Path('candidate.html' if version=='candidate' else 'REAL_POOL_SIMULATOR_0.3.394-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  side=0 if profile=='desktop' else 1
  p.evaluate("""side=>{
   const a=window.__api,M=a.MATCH;
   window.__BILLIARD_HEADLESS_AUDIT__=true;window.__auditTimeScale=12;
   Object.assign(M,{mode:'spectator',spectatorPaused:false,aiBusy:false,fujiyamaRule:'osaka',fujiyamaStarter:side,raceTo:2,
     fujiyamaBaseSides:['low','high'],fujiyamaHandicap:[4,4],aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
   document.querySelector('#seedInput').value=window.synthSeed;
   a.configureGame('fujiyama',true);
   console.log('rack',a.ENV.cushE);
   const S=a.S,log=[];let mode=S.mode,num=M.shotNo;
   if(window.rpsTime!==1){
     const raw=performance.now.bind(performance);let anchor=null,shift=0;
     performance.now=()=>{const t=raw();if(log.length>=7&&log.length<56){if(anchor===null)anchor=t;
       if(log.length>=41&&window.after41){shift=(t-anchor)*(rpsTime-1);anchor=t;window.rpsTime=window.after41;window.after41=0}
       return shift+anchor+(t-anchor)*rpsTime}
      if(anchor!==null){shift+=(t-anchor)*(rpsTime-1);anchor=null}
      return t+shift};
   }
   window.samples=()=>log.filter(r=>r.judged).map(r=>[r.before,r.input,r.calls,r.kind,r.shaft,r.first,r.legal,r.bank,r.aligned,r.ticket===r.token]);window.shots=()=>log.map(r=>[r.h,r.t,...r.p,r.first,r.legal?1:0,r.bank?1:0,r.notice?1:0]);window.readStats=()=>{
     let stats={follow:0,hanger:0,openLine:0,eightCombo:0,notice:0,proof:0,n:log.length,judged:0,plans:0,aligned:0,oppScores:0,eight:0,lockFault:0,kept:0,nextScore:0,bank:0,exit:0,rail:0,guard:0,trim:0,pace:0,aggregate:0,missing:0};
     for(let i=0;i<log.length;i++){
      const r=log[i],s=log[i+1],own=r.t,opp=1-own;
      if(r.judged)stats.judged++;if(r.notice)stats.notice++;if(r.proof)stats.proof++;
      if(r.plan)stats.plans++;
      if(r.aligned)stats.aligned++;
      if(r.lockedFollow)stats.follow++;if(r.hanger)stats.hanger++;if(r.bank)stats.bank++;if(r.exit)stats.exit++;if(r.rail)stats.rail++;if(r.guard)stats.guard++;
      if(r.trim)stats.trim++;
      if(r.pace)stats.pace++;
      if(r.agg)stats.aggregate++;
      if(!r.judged||r.token!==r.ticket)stats.missing++;
      if(r.first===8){
       stats.eight++;if(r.hitOwn)stats.eightCombo++;if(r.hitNear)stats.openLine++;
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
   window.cases104=()=>log.map((r,i)=>r.snapshot?{index:i+1,pick:r.pick,board:r.before,frame:r.frame,kind:r.kind,first:r.first,ids:r.ids}:null).filter(Boolean);
   window.inspectTerminal=()=>{
    const metrics={opportunities:0,captured:0,converted:0,kept:0,replyPoint:0,probes:0,otherCenter:0,otherRobust:0,unresolved:0};
    const H=a.PH,D=Math.PI/180;
    for(let [i,r]of log.entries()){
     if(!r.snapshot)continue;
     metrics.opportunities++;
     const s=log[i+1],u=log[i+2],end=s?.p||M.fujiyamaHalfScores[1];
     if(end[r.t]>r.p[r.t]){metrics.converted++;continue}
     if(s?.t===r.t)metrics.kept++;
     if(s?.t===1-r.t&&(u?.p||M.fujiyamaHalfScores[1])[s.t]>s.p[s.t])metrics.replyPoint++;
     const balls=r.snapshot.map(b=>a.makeBall(...b)),cue=balls.find(b=>b.id===0);
     if(!cue||!r.ids.length)continue;
     metrics.captured++;let center=false,robust=false;
     const xsign=M.fujiyamaSides[r.t]==='low'?1:-1;
     objects:for(const ob of balls){
      if(!r.ids.includes(ob.id)||ob.id===8)continue;
      for(let y of [-1,1]){
       let X=xsign*H.HX,Y=y*H.HY;
       for(const [px,py] of [[X,Y],[X,-y*(3*H.HY-2*H.R)],[-xsign*(3*H.HX-2*H.R),Y]]){
        const vx=px-ob.p[0],vy=py-ob.p[1],len=Math.hypot(vx,vy);
        const gx=ob.p[0]-2*H.R*vx/len-cue.p[0],gy=ob.p[1]-2*H.R*vy/len-cue.p[1];
        if(gx*vx+gy*vy<=0)continue;
        for(let da of [0,.16,-.16,.08,-.08,.168,-.168])for(let speed of [3.8,2.6,4.0,4.3,1.9]){
         const phi=Math.atan2(gy,gx)+da*D;
         let ok=0;
         for(const [d,k] of [[0,1],[-.025,.99],[.025,.99],[-.025,1.01],[.025,1.01],[-.08,.97],[.08,1.03],[-.08,1],[.08,1],[0,.97],[0,1.03],[.08,.97],[-.08,1.03]]){
          const q={...r.input,aim:phi+d*D,speed:speed*k,elev:0,tipX:0,tipY:0};
          const sim=a.simulateShot(balls,q,{dt:H.DT,maxT:22,pathMode:'none'});metrics.probes++;
          if(!sim.stopped)break;
          const v=a.fujiyamaShotOutcome(balls,sim,r.t,r.ids);
          if(v.adverse||v.foul||v.first!==ob.id||!v.ownGoals.includes(ob.id)||v.opponentScores.length)break;
          ok++;center=true;
         }
         if(ok===13){(metrics.robustChoices??=[]).push([i+1,ob.id,da,speed,px===X?(py===Y?'direct':'long'):'short',r.kind,!!r.legal]);robust=true;break objects}
        }
       }
      }
     }
     (metrics.examined??=[]).push([i+1,r.t,r.first,center,robust]);if(center)metrics.otherCenter++;
     if(robust)metrics.otherRobust++;
     if(!center)metrics.unresolved++;
    }
    return metrics;
   };
   window.flow={attempts:0,episodes:[0,0],miss:0};
   Object.defineProperty(S,'mode',{configurable:true,enumerable:true,get(){return mode},set(v){
     if(v==='running'&&mode!==v){
      const plan=M.aiPlan,z=plan?.reducedBank556,prm=plan?.prm,t=M.turn,h=M.fujiyamaHalf,pre=M.fujiyamaHalfScores?.[0];
      const bank=!!z?.flatRead,trim=bank&&Math.abs(z.offset)>0,pace=bank&&z.offset===0&&prm?.speed===4;
      if(bank&&(!plan.winningShot||z.samples.filter(x=>x.matched&&x.score).length!==13))flow.miss++;
      const own=S.balls.filter(x=>x.id&&x.id!==8&&((M.fujiyamaSides[t]==='low')===(x.id<8))).map(x=>x.id);
      const near=S.balls.filter(x=>x.id&&x.id!==8&&!x.off&&!x.pocketed&&Math.hypot(Math.abs(x.p[0])-a.PH.HX,Math.abs(x.p[1])-a.PH.HY)<4*a.PH.R).map(x=>x.id);
      if(log.length===16){const tr=window.__fujiyamaCooperativeTrace;
       window.at17={elapsed:Math.round(performance.now()-tr.started),marks:tr.marks.map(x=>[x.label,Math.round(x.ms)]),guard:!!plan?.legalContactFloor,coarse:tr.coarse?.slice(0,3),target:plan?.targetId,role:plan?.kind,selection:plan?.selectionReason?.slice(0,125),names:Object.keys(tr)}}
      log.push({pick:!!plan?.aggregateDirect,lockedFollow:!!plan?.lockedFollow,hanger:!!plan?.crossMouth,before:S.balls.map(b=>[b.id,b.p[0],b.p[1],!!b.off,!!b.pocketed]),input:[prm?.aim,prm?.speed,prm?.tipX,prm?.tipY,prm?.elev],calls:window.draws,kind:plan?.kind,shaft:a.ENV.shaftKey,h,t,own,near,notice:M.aiDecision?.includes('9条件中')&&M.aiDecision?.includes('実際の確率は未測定'),proof:plan?.escapeSpread?.rows?.length===9,p:[...M.points],token:S.rules.judgeTokenAtShot,legal:S.rules.legalAtShot?.includes(8),plan:!!prm,
       aligned:!!prm&&['speed','aim'].every(k=>Math.abs(prm[k]-M.lastActual?.[k])<1e-7),bank,trim,pace,exit:!!plan?.lockedRail392?.exit,rail:!!plan?.lockedRail392,guard:!!plan?.legalContactFloor,
       agg:h===2&&M.points[t]+1<M.fujiyamaHandicap[t]&&pre[t]+M.points[t]===pre[1-t]+M.fujiyamaHandicap[1-t]});
      if(h===2&&pre&&M.points[t]+1<=M.fujiyamaHandicap[t]&&pre[t]+M.points[t]===pre[1-t]+M.fujiyamaHandicap[1-t]&&!S.rules.fujiyamaBS?.active){
       const frame={shot:M.shotNo,t,h,half:[...pre],points:[...M.points],sides:[...M.fujiyamaSides],starter:M.fujiyamaStarter,locked:M.fujiyamaEightLocked,handicap:[...M.fujiyamaHandicap],fouls:[...M.fouls],keys:S.balls.map(b=>b.pocketKey||null),restart:S.rules.fujiyamaRestart,opening:!!S.rules.fujiyamaOpeningContinuation,hand:S.rules.ballInHand,ENV:[a.ENV.cushE,a.ENV.chalkGrip,a.ENV.shaftKey,S.pivot]};
       Object.assign(log.at(-1),{frame,snapshot:S.balls.filter(b=>!b.pocketed&&!b.off).map(b=>[b.id,b.p[0],b.p[1]]),ids:[...S.rules.legalAtShot],input:{...M.lastActual}});
      }
      flow.attempts++;flow.episodes[h-1]++;
     }
     mode=v;
   }});
   Object.defineProperty(M,'shotNo',{configurable:true,enumerable:true,get(){return num},set(v){
     if(v===num+1&&log.length){
      const r=log.at(-1);r.judged=true;r.ticket=S.rules.judgeTokenAtShot;
      const hit=S.runEvents?.find(e=>e.type==='ball'&&(e.a===0||e.b===0));r.first=hit?.a||hit?.b;
      if(r.first===8){
       const near=r.near,own=r.own;
       const touched=(S.runEvents||[]).filter(e=>e.type==='ball'&&[0,8].includes(e.a)!==[0,8].includes(e.b)).map(e=>[0,8].includes(e.a)?e.b:e.a);
       r.hitOwn=touched.some(n=>own.includes(n));r.hitNear=touched.some(n=>near.includes(n));
      }
     }num=v;
   }})
  }""",side)
  import time
  print("CHECK",p.evaluate("()=>[document.querySelector('#seedInput').value,window.__api.ENV.cushE]"),flush=True)
  start=last=time.monotonic()
  expected={"8":"9a5ed597e082f47faa83cb1c","12":"47eb76714e8d7406b131d197","21":"f4258bdf1111078ffde1a0f9","31":"8b9012cec30f8134588b33ff","41":"4805a5eb4ad1215fa7cf4255","42":"e372c273599cbf514982b658","43":"1c1dda314a8221795d1238de","44":"7d36171d8797e2a11f29397d","45":"7dd5a6fcccb8e116039adbab","46":"b6fc492dfed475e30ace6d97","47":"161a73e7042563a9c1574457","48":"c040259206648cbf3c7873d4","49":"e4cc91f90b195a993c72925e","50":"80676e739497d1347b7c149c","51":"71bacb14b5fb2e489433c7a5","52":"de3b208156fc322efec55ff8","53":"2eff23e54beed52fd41d6c81","54":"473b104208dfc6ded296fd84","55":"69a0e7e1461ff8211f76cb87","56":"ea2d047e2dbe77bdf77d44bd"}
  import hashlib
  seen=-1
  completed=0
  while time.monotonic()-start<570:
   p.wait_for_timeout(2000)
   z=p.evaluate("""()=>{const {MATCH:m,S:s}=window.__api;
   return {over:m.rackOver,won:!!s.rules.won,lost:!!s.rules.lost,final:m.fujiyamaHalfScores,active:m.mode==='spectator'&&s.rules.game==='fujiyama'&&m.aiGrades.every(g=>g==='god'),paused:m.spectatorPaused,renderer:document.body.dataset.renderer, ...flow}}""")
   assert not errors and z['active'] and not z['miss']
   if z['attempts']>=9 and z['attempts']>seen:
    trace=p.evaluate("window.samples()")
    for idx in expected:
     if completed<int(idx)<=len(trace):
      k=hashlib.sha256(json.dumps(trace[:int(idx)],separators=(',',':')).encode()).hexdigest()[:24]
      print("PREFIX",idx,k==expected[idx],flush=True)
      if k!=expected[idx]:
       print("UNMATCHED",idx,flush=True)
       b.close()
       sys.exit(0)
      completed=int(idx)
   if z['over'] or z['attempts']>=100:break
   if z['attempts']!=seen:seen=z['attempts'];last=time.monotonic()
   if time.monotonic()-last>72:break
  import hashlib
  def key(v):return hashlib.sha256(json.dumps(v,separators=(',',':')).encode()).hexdigest()[:24]
  samples=p.evaluate("window.samples()")
  for i,(state,stroke,calls,kind,shaft,first,legal,bank,aligned,ticket) in enumerate(samples):
   assert aligned and ticket and (first!=8 or legal)
   if i+1 in [7,8,51,56]:print('PAIR',json.dumps([i+1,key(samples[:i+1])]),flush=True)
  print('OBS',json.dumps([len(samples),key([s[:2] for s in samples])]),flush=True)
  print("METRIC",json.dumps(p.evaluate("window.readStats()")),flush=True)
  print('PAIR',json.dumps([len(samples),key(samples)]),flush=True)
  print("RESULT",json.dumps({k:z[k] for k in ['over','won','lost','final','attempts','episodes']}),flush=True)
  assert len(samples)>0 and z['over'] and (z['won']!=z['lost']) and len(samples)==z['attempts']
  probe=p.evaluate("window.inspectTerminal()")
  print("GRID",json.dumps({k:v for k,v in probe.items() if type(v)==int}),flush=True)
  cases=p.evaluate("window.cases104()")
  checks=[]
  picks={c['index'] for c in cases if c['pick']}
  print('SUMMARY',len(picks),len(cases),flush=True)
  if completed==56:assert 57 in picks
  for index in sorted(picks|{r[0] for r in probe.get('robustChoices',[]) if r[4]=='direct'}):
   case=next(c for c in cases if c['index']==index)
   case['seed']=seed
   for source in ['REAL_POOL_SIMULATOR_0.3.394-preview.html','candidate.html']:
    page=b.new_page(**opts)
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.add_init_script("let rpsSeed=104062;window.draws=0;Math.random=()=>(++window.draws,(rpsSeed=(Math.imul(1664525,rpsSeed)+1013904223)>>>0)/4294967296)")
    page.goto(pathlib.Path(source).resolve().as_uri(),wait_until='domcontentloaded')
    page.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if page.locator('#guideModal').is_visible():page.locator('#btnGuideStart').click()
    init=page.evaluate("""c=>{
     window.__BILLIARD_HEADLESS_AUDIT__=true;window.__auditTimeScale=12;
     const a=window.__api,M=a.MATCH,S=a.S,f=c.frame;
     Object.assign(M,{mode:'spectator',spectatorPaused:true,aiBusy:true,fujiyamaRule:'osaka',fujiyamaStarter:1,raceTo:2,
      fujiyamaBaseSides:['low','high'],fujiyamaHandicap:[4,4],aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     document.querySelector('#seedInput').value=c.seed;
     a.configureGame('fujiyama',true);
     Object.assign(M,{turn:f.t,fujiyamaStarter:f.starter,fujiyamaHalf:2,fujiyamaHalfScores:[f.half,null],fujiyamaSides:f.sides,points:f.points,
      fujiyamaHandicap:f.handicap,fujiyamaEightLocked:f.locked,fouls:f.fouls,shotNo:f.shot,rackOver:false,optionPending:null,aiBusy:true,spectatorPaused:false});
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn:f.t,broken:true,ballInHand:!!f.hand,wasBreak:false,won:false,lost:false,fujiyamaOpeningContinuation:f.opening,fujiyamaRestart:f.restart};
     S.balls=c.board.map(([i,x,y,off,pocketed],k)=>Object.assign(a.makeBall(i,x,y),{off,pocketed,pocketKey:f.keys[k]}));
     const check=[a.ENV.cushE,a.ENV.chalkGrip,a.ENV.shaftKey,S.pivot],ids=a.fujiyamaPlanningLegalIds(S.balls,f.t);
     const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
     const sameEnv=eq(check,f.ENV),sameLegal=eq([...ids].sort(),[...c.ids].sort()),sameBoard=()=>eq(S.balls.map(b=>[b.id,b.p[0],b.p[1],!!b.off,!!b.pocketed]),c.board);
     let mode=S.mode,n=M.shotNo;
     window.witness={sameEnv,sameLegal,sameBoard:sameBoard(),open:f.opening,hand:!!f.hand,restart:f.restart};
     Object.defineProperty(S,'mode',{configurable:true,get(){return mode},set(v){
      if(v==='running'&&mode!=='running'&&!witness.kind){
       const p=M.aiPlan,r=p?.prm,u=M.lastActual,L=window.__fujiyamaCooperativeTrace;
       Object.assign(witness,{sameAtHit:sameBoard(),route:p?.aggregatePath,kind:p?.kind,target:p?.targetId,branch:L?.aggregateDirect,chosen:!!p?.aggregateDirect,
        standard:L?.directGoals,aligned:!!r&&['aim','speed','tipX','tipY','elev'].every(k=>Math.abs((u[k]||0)-(r[k]||0))<1e-7),speed:r?.speed,elev:r?.elev});
      }mode=v;
     }});
     Object.defineProperty(M,'shotNo',{configurable:true,get(){return n},set(v){
      if(v===n+1&&witness.kind&&!witness.judged){
       const e=S.runEvents.find(e=>e.type==='ball'&&(e.a===0||e.b===0));
       Object.assign(witness,{judged:true,first:e?.a||e?.b,goals:S.runEvents.filter(e=>e.type==='pocket').map(e=>e.id)});
      }n=v;
     }});
     M.aiBusy=false;a.scheduleAI(0);return witness;
    }""",case)
    print('INIT',index,key(case['board']),all(init.get(k) for k in ['sameEnv','sameLegal','sameBoard']),flush=True)
    page.wait_for_function('witness.judged===true',timeout=75000)
    val=page.evaluate("""()=>{const M=__api.MATCH,S=__api.S;return {...witness,over:M.rackOver,half:M.fujiyamaHalfScores[1],won:S.rules.won,lost:S.rules.lost}}""")
    print('TEST',index,source.startswith("candidate"),key(case['board']),val.get('kind'),val.get('first'),val.get('goals'),val.get('chosen'),val.get('over'),val.get('won'),val.get('lost'),[k for k in ['sameEnv','sameLegal','sameBoard','sameAtHit','aligned','judged'] if not val.get(k)],flush=True)
    checks.append(val)
    page.close()
  assert not errors
  if completed==56:assert checks and not checks[-2]['over'] and checks[-1]['over']
  for old,new in zip(checks[::2],checks[1::2]):
   for val in [old,new]:
    assert all(val.get(k) for k in ['sameEnv','sameLegal','sameBoard','sameAtHit','aligned','judged'])
   assert new['chosen'] and new['first']==new['target'] and new['goals']==[new['first']] and new['over'] and new['won']!=new['lost']
  print('TRANSITIONS',len(checks)//2,sum(not old['over'] and new['over'] for old,new in zip(checks[::2],checks[1::2])),flush=True)
  print('PASS',version,len(samples))
  b.close()
