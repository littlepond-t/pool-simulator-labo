import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
  opts={'viewport':{'width':920,'height':640}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  import sys
  version='base' if sys.argv[2].startswith('base') else 'candidate'
  p.add_init_script("let rpsSeed="+str(5749371 if profile=='desktop' else 1489213)+";window.draws=0;Math.random=()=>(++window.draws,(rpsSeed=(Math.imul(1664525,rpsSeed)+1013904223)>>>0)/4294967296)")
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
   window.samples=()=>log.filter(r=>r.judged).map(r=>[r.before,r.input,r.calls,r.kind,r.shaft,r.first,r.legal,r.bank,r.aligned,r.ticket===r.token]);window.shots=()=>log.map(r=>[r.h,r.t,...r.p,r.first,r.legal?1:0,r.bank?1:0,r.notice?1:0]);window.readStats=()=>{
     let stats={openLine:0,eightCombo:0,notice:0,proof:0,n:log.length,judged:0,plans:0,aligned:0,oppScores:0,eight:0,lockFault:0,kept:0,nextScore:0,bank:0,exit:0,rail:0,guard:0,trim:0,pace:0,aggregate:0,missing:0};
     for(let i=0;i<log.length;i++){
      const r=log[i],s=log[i+1],own=r.t,opp=1-own;
      if(r.judged)stats.judged++;if(r.notice)stats.notice++;if(r.proof)stats.proof++;
      if(r.plan)stats.plans++;
      if(r.aligned)stats.aligned++;
      if(r.bank)stats.bank++;if(r.exit)stats.exit++;if(r.rail)stats.rail++;if(r.guard)stats.guard++;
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
         if(ok===13){robust=true;break objects}
        }
       }
      }
     }
     if(center)metrics.otherCenter++;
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
      if(log.length===16){
       window.cut17={balls:S.balls.map(b=>[b.id,b.p[0],b.p[1],!!b.off,!!b.pocketed]),side:t,shaft:a.ENV.shaftKey,
       fields:Object.fromEntries(['turn','raceTo','fujiyamaRule','fujiyamaHalf','fujiyamaStarter','fujiyamaHalfScores','fujiyamaSides','points','fujiyamaHandicap','fujiyamaEightLocked','shotNo','aiGrades','aiStyles','aiShafts','matchTempo'].map(k=>[k,structuredClone(M[k])])),
       legal:S.rules.legalAtShot,prm:{...prm},hand:!!S.rules.ballInHand,first:plan.targetId};
      }
      log.push({before:S.balls.map(b=>[b.id,b.p[0],b.p[1],!!b.off,!!b.pocketed]),input:[prm?.aim,prm?.speed,prm?.tipX,prm?.tipY,prm?.elev],calls:window.draws,kind:plan?.kind,shaft:a.ENV.shaftKey,h,t,own,near,notice:M.aiDecision?.includes('9条件中')&&M.aiDecision?.includes('実際の確率は未測定'),proof:plan?.escapeSpread?.rows?.length===9,p:[...M.points],token:S.rules.judgeTokenAtShot,legal:S.rules.legalAtShot?.includes(8),plan:!!prm,
       aligned:!!prm&&['speed','aim'].every(k=>Math.abs(prm[k]-M.lastActual?.[k])<1e-7),bank,trim,pace,exit:!!plan?.lockedRail392?.exit,rail:!!plan?.lockedRail392,guard:!!plan?.legalContactFloor,
       agg:h===2&&M.points[t]+1<M.fujiyamaHandicap[t]&&pre[t]+M.points[t]===pre[1-t]+M.fujiyamaHandicap[1-t]});
      if(h===2&&pre&&M.points[t]+1<=M.fujiyamaHandicap[t]&&pre[t]+M.points[t]===pre[1-t]+M.fujiyamaHandicap[1-t]&&!S.rules.fujiyamaBS?.active){
       Object.assign(log.at(-1),{snapshot:S.balls.filter(b=>!b.pocketed&&!b.off).map(b=>[b.id,b.p[0],b.p[1]]),ids:[...S.rules.legalAtShot],input:{...M.lastActual}});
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
  start=last=time.monotonic()
  seen=-1
  while time.monotonic()-start<940:
   p.wait_for_timeout(2000)
   z=p.evaluate("""()=>{const {MATCH:m,S:s}=window.__api;
   return {over:m.rackOver,won:!!s.rules.won,lost:!!s.rules.lost,final:m.fujiyamaHalfScores,active:m.mode==='spectator'&&s.rules.game==='fujiyama'&&m.aiGrades.every(g=>g==='god'),paused:m.spectatorPaused,renderer:document.body.dataset.renderer, ...flow}}""")
   assert not errors and z['active'] and not z['miss']
   if z['attempts']>=18:break
  data=p.evaluate('window.cut17')
  data['actual']=p.evaluate("window.samples()[16][5]")
  print("OBS",data['first'],data['actual'],flush=True)
  import hashlib
  key=hashlib.sha256(json.dumps(data['balls'],separators=(',',':')).encode()).hexdigest()[:24]
  print("CHECK",key,data['first'],data['legal'],data['hand'],flush=True)
  assert key=='5c60676f093a3560d26a7438' and not data['hand']
  p.close()
  p=b.new_page(**opts);p.on("pageerror",lambda e:errors.append(str(e)))
  p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
  p.goto(pathlib.Path('candidate.html' if version=='candidate' else 'REAL_POOL_SIMULATOR_0.3.394-preview.html').resolve().as_uri(),wait_until='domcontentloaded')
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  for ms in (1600,3872,6000,3872,1600,6000):
   result=p.evaluate("""async ([d,ms])=>{
    const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=d.side,H=a.PH;
    Object.assign(M,d.fields,{mode:'spectator',spectatorPaused:false,aiBusy:true,rackOver:false,optionPending:null});
    S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
    S.balls=d.balls.map(([id,x,y,off,pocketed])=>Object.assign(a.makeBall(id,x,y),{off,pocketed}));
    a.ENV.shaftKey=d.shaft;const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
    Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+ms,startedAt:start,maxMs:ms});
    const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
    const tr=window.__fujiyamaCooperativeTrace,elapsed=Math.round(performance.now()-start);
    if(!plan)return {empty:true,elapsed,ms};
    const test=(prm)=>{
     const sim=a.simulateShot(S.balls,prm,{dt:H.DT,maxT:22,pathMode:'none'}),o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
     return [o.first,sim.stopped,o.foul,o.continuation,o.ownGoals.length,o.opponentScores.length]
    };
    return {ms,elapsed,ids,same:ids.slice().sort().join()==d.legal.slice().sort().join(),observed:d.actual,expected:d.first,orig:test(d.prm),out:test(plan.prm),target:plan.targetId,kind:plan.kind,guard:!!plan.legalContactFloor,marks:tr.marks.map(x=>[x.label,Math.round(x.ms)]).slice(-6),why:plan.selectionReason?.slice(0,85)};
   }""",[data,ms])
   print("TRACE",json.dumps(result,ensure_ascii=False),flush=True)
   assert result.get('same') and result['out'][1] and not result['out'][2] and not errors
  b.close()
  print("PASS",version)
