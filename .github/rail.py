import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
  w,h={'mobile':(320,568),'desktop':(1364,936),'portrait':(375,812),'landscape':(844,390)}[profile]
  opts={'viewport':{'width':w,'height':h}}
  if profile!='desktop':opts.update(device_scale_factor=2,is_mobile=True,has_touch=True)
  b.close()
  rate=int(__import__('sys').argv[2]);old={}
  orig=pathlib.Path('candidate.html').read_text()
  assert orig.count("// Distinguish a legal centre hit from a reliable escape. Keep the chosen stroke.\nif(!expired(35)&&!pick.rails&&!pick.contactTrials&&!placement&&cue&&MATCH.fujiyamaRule==='osaka'&&\n shooterGradeKey(turn)==='god'&&MATCH.fujiyamaEightLocked&&!legalIds.includes(8)&&\n S.rules.broken&&!S.rules.ballInHand&&!S.rules.fujiyamaRestart&&!openingContinuation&&!fujiyamaBSActive()&&\n PH.HY-Math.abs(cue.p[1])<=1.5*PH.R&&working.some(b=>legalIds.includes(b.id)&&!b.off&&!b.pocketed&&\n  Math.hypot(b.p[0]-cue.p[0],b.p[1]-cue.p[1])<2.5*PH.R)){\n const until=Math.min(deadline-25,performance.now()+750),rows=[],p=pick.prm;\n let source;\n // Cooperative snapshots only retain the final positions. Check the full\n // input and the swept component before using them for the spread.\n const covered=(sim,q)=>{\n  const expected=aiPhysicsInputCertificate(working,q,PH.DT),actual=sim?.inputCertificate;\n  return !!(expected&&actual&&sim.stopped&&sim.sparseComponentCertificate?.complete&&\n   sim.sparseComponentCertificate.sweptClearance&&actual.schema===expected.schema&&\n   actual.engineVersion===expected.engineVersion&&actual.dt===expected.dt&&\n   actual.strokeKey===expected.strokeKey&&actual.stateKey===expected.stateKey&&\n   sim.final.length===working.length&&working.every(b=>sim.final.some(v=>v.id===b.id&&v.p?.length===3&&v.p.every(Number.isFinite))));\n };\n for(const [d,m] of [[0,1],[-.08,1],[.08,1],[0,.97],[0,1.03],[-.08,.97],[.08,.97],[-.08,1.03],[.08,1.03]]){\n  if(!alive())return [];\n  if(performance.now()>=until)break;\n  const q=ready37(cue,{...p,aim:p.aim+d*D2R,speed:p.speed*m},working);\n  if(q.rail37?.blocked||!tournamentExecutableContact(q))break;\n  const sim=await fujiyamaOpeningShotPromise(working,q,[pick.first],token,null,until,true,.25);\n  if(!alive())return [];\n  if(!sim?.stopped||!covered(sim,q))break;\n  if(!rows.length){\n   if(!covered(pick.sim,p))break;\n   source=sim.inputCertificate;\n  }\n  const o=fujiyamaShotOutcome(working,sim,turn,legalIds);\n  if(!rows.length&&(o.first!==pick.first||o.adverse||o.continuation||o.A.pocketed.length))break;\n  rows.push({d,m,first:o.first,foul:!!o.foul,noRail:o.foulReasons.includes('接触後ノークッション')});\n }\n if(performance.now()<until&&rows.length===9&&rows.some(x=>x.foul)&&!rows[0].foul){\n  const failures=rows.filter(x=>x.foul).length;\n  let follow=null;\n  if(failures>=5&&Math.abs(Math.cos(p.aim))>.95&&Math.abs(p.tipX||0)<.01&&Math.abs(p.tipY||0)<.01&&\n     performance.now()+200<until){\n   const side=-Math.sign(Math.cos(p.aim)*cue.p[1]);\n   const shifted={...p,aim:p.aim+side*.32*D2R,speed:p.speed*1.05,tipY:.12,elev:0};\n   const samples=[];\n   let center=null;\n   for(const [d,m] of [...rows.map(x=>[x.d,x.m]),[-.04,1],[.04,1],[0,.985],[0,1.015],[-.04,.985],[.04,.985],[-.04,1.015],[.04,1.015]]){\n    if(!alive())return [];\n    if(performance.now()>=until)break;\n    const q=ready37(cue,{...shifted,aim:shifted.aim+d*D2R,speed:shifted.speed*m},working);\n    if(q.rail37?.blocked||!tournamentExecutableContact(q))break;\n    const sim=await fujiyamaOpeningShotPromise(working,q,[pick.first],token,null,until,true,.25);\n    if(!alive())return [];\n    if(!sim?.stopped||!covered(sim,q))break;\n    const v=fujiyamaShotOutcome(working,sim,turn,legalIds);\n    if(v.first!==pick.first||v.foul||v.adverse||v.continuation||v.A.pocketed.length||v.A.off.length)break;\n    const hit=v.events.findIndex(e=>e.type==='ball'&&(e.a===0||e.b===0));\n    const rails=v.events.slice(0,hit).filter(e=>e.type==='cushion'&&e.id===0);\n    if(hit<0||rails.length!==1||rails[0].rail!==(Math.cos(p.aim)<0?'-x':'+x'))break;\n    const threat=fujiyamaThreatProfile(v.normalized,1-turn,v.nextEightLocked).directThreat;\n    if(!Number.isFinite(threat)||(!samples.length&&threat>.25))break;\n    samples.push({d,m,threat});\n    if(!center)center={q,v,sim,threat};\n   }\n   if(samples.length===17&&performance.now()<until&&samples.filter(x=>x.threat>.25).length<=1)\n     follow={...center,samples};\n  }\n  if(follow){\n   const {q,v,sim,threat,samples}=follow;\n   Object.assign(pick,{prm:q,sim,reply:threat,out:v,contactTrials:17});\n   Object.assign(r,{prm:q,lineAim:q.aim,final:v.final,plannedFinal:v.final,cueRest:v.final.find(b=>!b.id)?.p.slice(),\n    homeQuality:v.home.homeQuality,shortRailGap:v.home.shortRailGap,replyThreat:threat,twoWay:1-threat,\n    followEscape:{samples,failures},selectionReason:'短クッションからの脱出で、少し上を撞き強さも調整。17条件で合法接触。相手の得点は未確認。'});\n   out=v;\n  }else{\n  const e={rows};r.escapeSpread=e;\n  const msg='試算では9条件中'+rows.filter(x=>x.foul).length+'件がファウル（無接触'+rows.filter(x=>x.first==null).length+'件、接触後ノークッション'+rows.filter(x=>x.noRail).length+'件）。角度±0.08°・強さ±3%と仮定。実際の確率は未測定';\n  r.selectionReason=pick.first+'番への中心の狙いは合法。'+msg;\n  escapeSpreadProof.set(e,{snapshot:JSON.stringify(e),actor:turn,id:pick.first,msg,source});\n  }\n }\n}\nif(pick.lockedRail392){\n r.lockedRail392=pick.lockedRail392;")==1
  pathlib.Path('probe.html').write_text(orig.replace("// Distinguish a legal centre hit from a reliable escape. Keep the chosen stroke.\nif(!expired(35)&&!pick.rails&&!pick.contactTrials&&!placement&&cue&&MATCH.fujiyamaRule==='osaka'&&\n shooterGradeKey(turn)==='god'&&MATCH.fujiyamaEightLocked&&!legalIds.includes(8)&&\n S.rules.broken&&!S.rules.ballInHand&&!S.rules.fujiyamaRestart&&!openingContinuation&&!fujiyamaBSActive()&&\n PH.HY-Math.abs(cue.p[1])<=1.5*PH.R&&working.some(b=>legalIds.includes(b.id)&&!b.off&&!b.pocketed&&\n  Math.hypot(b.p[0]-cue.p[0],b.p[1]-cue.p[1])<2.5*PH.R)){\n const until=Math.min(deadline-25,performance.now()+750),rows=[],p=pick.prm;\n let source;\n // Cooperative snapshots only retain the final positions. Check the full\n // input and the swept component before using them for the spread.\n const covered=(sim,q)=>{\n  const expected=aiPhysicsInputCertificate(working,q,PH.DT),actual=sim?.inputCertificate;\n  return !!(expected&&actual&&sim.stopped&&sim.sparseComponentCertificate?.complete&&\n   sim.sparseComponentCertificate.sweptClearance&&actual.schema===expected.schema&&\n   actual.engineVersion===expected.engineVersion&&actual.dt===expected.dt&&\n   actual.strokeKey===expected.strokeKey&&actual.stateKey===expected.stateKey&&\n   sim.final.length===working.length&&working.every(b=>sim.final.some(v=>v.id===b.id&&v.p?.length===3&&v.p.every(Number.isFinite))));\n };\n for(const [d,m] of [[0,1],[-.08,1],[.08,1],[0,.97],[0,1.03],[-.08,.97],[.08,.97],[-.08,1.03],[.08,1.03]]){\n  if(!alive())return [];\n  if(performance.now()>=until)break;\n  const q=ready37(cue,{...p,aim:p.aim+d*D2R,speed:p.speed*m},working);\n  if(q.rail37?.blocked||!tournamentExecutableContact(q))break;\n  const sim=await fujiyamaOpeningShotPromise(working,q,[pick.first],token,null,until,true,.25);\n  if(!alive())return [];\n  if(!sim?.stopped||!covered(sim,q))break;\n  if(!rows.length){\n   if(!covered(pick.sim,p))break;\n   source=sim.inputCertificate;\n  }\n  const o=fujiyamaShotOutcome(working,sim,turn,legalIds);\n  if(!rows.length&&(o.first!==pick.first||o.adverse||o.continuation||o.A.pocketed.length))break;\n  rows.push({d,m,first:o.first,foul:!!o.foul,noRail:o.foulReasons.includes('接触後ノークッション')});\n }\n if(performance.now()<until&&rows.length===9&&rows.some(x=>x.foul)&&!rows[0].foul){\n  const failures=rows.filter(x=>x.foul).length;\n  let follow=null;\n  if(failures>=5&&Math.abs(Math.cos(p.aim))>.95&&Math.abs(p.tipX||0)<.01&&Math.abs(p.tipY||0)<.01&&\n     performance.now()+200<until){\n   const side=-Math.sign(Math.cos(p.aim)*cue.p[1]);\n   const shifted={...p,aim:p.aim+side*.32*D2R,speed:p.speed*1.05,tipY:.12,elev:0};\n   const samples=[];\n   let center=null;\n   for(const [d,m] of [...rows.map(x=>[x.d,x.m]),[-.04,1],[.04,1],[0,.985],[0,1.015],[-.04,.985],[.04,.985],[-.04,1.015],[.04,1.015]]){\n    if(!alive())return [];\n    if(performance.now()>=until)break;\n    const q=ready37(cue,{...shifted,aim:shifted.aim+d*D2R,speed:shifted.speed*m},working);\n    if(q.rail37?.blocked||!tournamentExecutableContact(q))break;\n    const sim=await fujiyamaOpeningShotPromise(working,q,[pick.first],token,null,until,true,.25);\n    if(!alive())return [];\n    if(!sim?.stopped||!covered(sim,q))break;\n    const v=fujiyamaShotOutcome(working,sim,turn,legalIds);\n    if(v.first!==pick.first||v.foul||v.adverse||v.continuation||v.A.pocketed.length||v.A.off.length)break;\n    const hit=v.events.findIndex(e=>e.type==='ball'&&(e.a===0||e.b===0));\n    const rails=v.events.slice(0,hit).filter(e=>e.type==='cushion'&&e.id===0);\n    if(hit<0||rails.length!==1||rails[0].rail!==(Math.cos(p.aim)<0?'-x':'+x'))break;\n    const threat=fujiyamaThreatProfile(v.normalized,1-turn,v.nextEightLocked).directThreat;\n    if(!Number.isFinite(threat)||(!samples.length&&threat>.25))break;\n    samples.push({d,m,threat});\n    if(!center)center={q,v,sim,threat};\n   }\n   if(samples.length===17&&performance.now()<until&&samples.filter(x=>x.threat>.25).length<=1)\n     follow={...center,samples};\n  }\n  if(follow){\n   const {q,v,sim,threat,samples}=follow;\n   Object.assign(pick,{prm:q,sim,reply:threat,out:v,contactTrials:17});\n   Object.assign(r,{prm:q,lineAim:q.aim,final:v.final,plannedFinal:v.final,cueRest:v.final.find(b=>!b.id)?.p.slice(),\n    homeQuality:v.home.homeQuality,shortRailGap:v.home.shortRailGap,replyThreat:threat,twoWay:1-threat,\n    followEscape:{samples,failures},selectionReason:'短クッションからの脱出で、少し上を撞き強さも調整。17条件で合法接触。相手の得点は未確認。'});\n   out=v;\n  }else{\n  const e={rows};r.escapeSpread=e;\n  const msg='試算では9条件中'+rows.filter(x=>x.foul).length+'件がファウル（無接触'+rows.filter(x=>x.first==null).length+'件、接触後ノークッション'+rows.filter(x=>x.noRail).length+'件）。角度±0.08°・強さ±3%と仮定。実際の確率は未測定';\n  r.selectionReason=pick.first+'番への中心の狙いは合法。'+msg;\n  escapeSpreadProof.set(e,{snapshot:JSON.stringify(e),actor:turn,id:pick.first,msg,source});\n  }\n }\n}\nif(pick.lockedRail392){\n r.lockedRail392=pick.lockedRail392;","// Distinguish a legal centre hit from a reliable escape. Keep the chosen stroke.\nif(!expired(35)&&!pick.rails&&!pick.contactTrials&&!placement&&cue&&MATCH.fujiyamaRule==='osaka'&&\n shooterGradeKey(turn)==='god'&&MATCH.fujiyamaEightLocked&&!legalIds.includes(8)&&\n S.rules.broken&&!S.rules.ballInHand&&!S.rules.fujiyamaRestart&&!openingContinuation&&!fujiyamaBSActive()&&\n PH.HY-Math.abs(cue.p[1])<=1.5*PH.R&&working.some(b=>legalIds.includes(b.id)&&!b.off&&!b.pocketed&&\n  Math.hypot(b.p[0]-cue.p[0],b.p[1]-cue.p[1])<2.5*PH.R)){\n const until=Math.min(deadline-25,performance.now()+750),rows=[],p=pick.prm;\n let source;\n // Cooperative snapshots only retain the final positions. Check the full\n // input and the swept component before using them for the spread.\n const covered=(sim,q)=>{\n  const expected=aiPhysicsInputCertificate(working,q,PH.DT),actual=sim?.inputCertificate;\n  return !!(expected&&actual&&sim.stopped&&sim.sparseComponentCertificate?.complete&&\n   sim.sparseComponentCertificate.sweptClearance&&actual.schema===expected.schema&&\n   actual.engineVersion===expected.engineVersion&&actual.dt===expected.dt&&\n   actual.strokeKey===expected.strokeKey&&actual.stateKey===expected.stateKey&&\n   sim.final.length===working.length&&working.every(b=>sim.final.some(v=>v.id===b.id&&v.p?.length===3&&v.p.every(Number.isFinite))));\n };\n for(const [d,m] of [[0,1],[-.08,1],[.08,1],[0,.97],[0,1.03],[-.08,.97],[.08,.97],[-.08,1.03],[.08,1.03]]){\n  if(!alive())return [];\n  if(performance.now()>=until)break;\n  const q=ready37(cue,{...p,aim:p.aim+d*D2R,speed:p.speed*m},working);\n  if(q.rail37?.blocked||!tournamentExecutableContact(q))break;\n  const sim=await fujiyamaOpeningShotPromise(working,q,[pick.first],token,null,until,true,.25);\n  if(!alive())return [];\n  if(!sim?.stopped||!covered(sim,q))break;\n  if(!rows.length){\n   if(!covered(pick.sim,p))break;\n   source=sim.inputCertificate;\n  }\n  const o=fujiyamaShotOutcome(working,sim,turn,legalIds);\n  if(!rows.length&&(o.first!==pick.first||o.adverse||o.continuation||o.A.pocketed.length))break;\n  rows.push({d,m,first:o.first,foul:!!o.foul,noRail:o.foulReasons.includes('接触後ノークッション')});\n }\n if(performance.now()<until&&rows.length===9&&rows.some(x=>x.foul)&&!rows[0].foul){\n  const failures=rows.filter(x=>x.foul).length;\n  let follow=null;const diag=window.__followDiag={time:until-performance.now(),p:[p.aim,p.tipX,p.tipY,p.elev],rows:nRows(),threats:[]};function nRows(){return rows.length}\n  if(failures>=5&&Math.abs(Math.cos(p.aim))>.95&&Math.abs(p.tipX||0)<.01&&Math.abs(p.tipY||0)<.01&&\n     performance.now()+200<until){\n   const side=-Math.sign(Math.cos(p.aim)*cue.p[1]);\n   const shifted={...p,aim:p.aim+side*.32*D2R,speed:p.speed*1.05,tipY:.12,elev:0};\n   const samples=[];\n   let center=null;\n   for(const [d,m] of [...rows.map(x=>[x.d,x.m]),[-.04,1],[.04,1],[0,.985],[0,1.015],[-.04,.985],[.04,.985],[-.04,1.015],[.04,1.015]]){\n    if(!alive())return [];\n    if(performance.now()>=until)break;\n    const q=ready37(cue,{...shifted,aim:shifted.aim+d*D2R,speed:shifted.speed*m},working);\n    if(q.rail37?.blocked||!tournamentExecutableContact(q))break;\n    const sim=await fujiyamaOpeningShotPromise(working,q,[pick.first],token,null,until,true,.25);\n    if(!alive())return [];\n    if(!sim?.stopped||!covered(sim,q)){diag.missing=[!!sim,sim?.stopped,sim?.sparseComponentCertificate];break;}\n    const v=fujiyamaShotOutcome(working,sim,turn,legalIds);\n    if(v.first!==pick.first||v.foul||v.adverse||v.continuation||v.A.pocketed.length||v.A.off.length)break;\n    diag.n=samples.length;const hit=v.events.findIndex(e=>e.type==='ball'&&(e.a===0||e.b===0));\n    const rails=v.events.slice(0,hit).filter(e=>e.type==='cushion'&&e.id===0);\n    diag.rails=rails.map(x=>x.rail);if(hit<0||rails.length!==1||rails[0].rail!==(Math.cos(p.aim)<0?'-x':'+x'))break;\n    const threat=fujiyamaThreatProfile(v.normalized,1-turn,v.nextEightLocked).directThreat;\n    diag.threats.push(threat);if(!Number.isFinite(threat)||(!samples.length&&threat>.25))break;\n    samples.push({d,m,threat});\n    if(!center)center={q,v,sim,threat};\n   }\n   diag.end=until-performance.now();diag.length=samples.length;if(samples.length===17&&performance.now()<until&&samples.filter(x=>x.threat>.25).length<=1)\n     follow={...center,samples};\n  }\n  if(follow){\n   const {q,v,sim,threat,samples}=follow;\n   Object.assign(pick,{prm:q,sim,reply:threat,out:v,contactTrials:17});\n   Object.assign(r,{prm:q,lineAim:q.aim,final:v.final,plannedFinal:v.final,cueRest:v.final.find(b=>!b.id)?.p.slice(),\n    homeQuality:v.home.homeQuality,shortRailGap:v.home.shortRailGap,replyThreat:threat,twoWay:1-threat,\n    followEscape:{samples,failures},selectionReason:'短クッションからの脱出で、少し上を撞き強さも調整。17条件で合法接触。相手の得点は未確認。'});\n   out=v;\n  }else{\n  const e={rows};r.escapeSpread=e;\n  const msg='試算では9条件中'+rows.filter(x=>x.foul).length+'件がファウル（無接触'+rows.filter(x=>x.first==null).length+'件、接触後ノークッション'+rows.filter(x=>x.noRail).length+'件）。角度±0.08°・強さ±3%と仮定。実際の確率は未測定';\n  r.selectionReason=pick.first+'番への中心の狙いは合法。'+msg;\n  escapeSpreadProof.set(e,{snapshot:JSON.stringify(e),actor:turn,id:pick.first,msg,source});\n  }\n }\n}\nif(pick.lockedRail392){\n r.lockedRail392=pick.lockedRail392;"))
  for ver in ('test',):
   shown=0
   import random
   rng=random.Random([457901,718211,931523,231741,564357,316173][4])
   span=.00035
   for i in range(6):
    dx,dy=rng.uniform(-span,span),rng.uniform(-span,span)
    if i not in [1,4]:continue
    flip=1 if rate==5 else -1
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    errors=[];p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('baseline.html' if ver=='control' else 'probe.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    if profile=='landscape':p.locator('#rpLandscapeAdjust').click()
    p.locator('#modeSeg [data-m="spectator"]').click(timeout=15000)
    p.evaluate("()=>{if(!window.__api.MATCH.spectatorPaused)document.getElementById('btnSpectatorPause').click()}")
    p.wait_for_function("window.__api.MATCH.spectatorPaused && document.body.classList.contains('v6-mode-spectator') && window.__api.S.mode==='idle'", timeout=20000)
    if profile=='landscape' and not p.locator('#rpLandscapeSheet').is_visible():p.locator('#rpLandscapeAdjust').click()
    if profile=='landscape':p.locator('#shotReviewDock').scroll_into_view_if_needed()
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":4 if rate==4 else 1})
    r=p.evaluate('''async ([flip,dx,dy,idx])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=1;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:1,fujiyamaStarter:1,fujiyamaHalfScores:[null,null],fujiyamaSides:['low','high'],points:[2,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:true,rackOver:false,shotNo:42,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0, 0.9973914807+dx, 0.5938795689+dy], [8, 0, 0], [1, -1.1911349361, -0.0788148546], [2, 1.0340367357, -0.3722600363], [4, -1.2364700229, -0.0207734435], [5, -1.241425, 0.3175], [6, -1.1930294255, -0.588271499], [11, 1.241425, 0.3175], [12, 1.2313887595, -0.1134926397], [13, 1.0262207363, 0.5358990135], [15, 1.1906950096, 0.0512895113]].map(([i,x,y])=>a.makeBall(i,x,flip*y));
     const prev=a.ENV.shaftKey;a.ENV.shaftKey=M.aiShafts[turn];
     const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
     Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+(idx===4?5600:3872),startedAt:start,maxMs:idx===4?5600:3872});
     const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
     if(!plan)return {empty:true};
     const think=Math.round(performance.now()-start);const audit=a.tournamentFinalPlanAudit(plan,S.balls,turn);
     const sim=a.simulateShot(S.balls,plan.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
     const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
     const clean=sim.stopped&&!o.adverse&&!o.foul&&o.first===plan.targetId;
     const proof=plan.lockedRail392;
     const checked=proof?.samples?.length===9&&proof.exposed===proof.samples.filter(x=>x.risk).length;
     const details={ok:audit.ok,clean,checked,first:o.first,kind:plan.kind,locked:!ids.includes(8),active:ids.includes(o.first),passed:!o.continuation,risk:proof?.exposed};
     details.diag=window.__followDiag;details.alt=plan.followEscape?.samples?.length===17;details.tip=plan.prm.tipY;details.speed=plan.prm.speed;details.think=think;details.ms=Math.round(performance.now()-start);
     details.offered=o.continuation;
     details.clear=o.ownGoals.length;
     details.flags=[!!plan.legalContactFloor,plan.verifiedTrials,plan.escapeContactTrials,!!plan.emergencyResolved,!!plan.earlyContactFloor388,!!plan.screenedThinDefence386];
     details.steps=window.__fujiyamaCooperativeTrace?.marks?.slice(-3).map(m=>m.label);
     details.bad={};details.fouled=0;details.legal=0;details.cold=0;
     for(const d of [0,-.08,.08])for(const k of [1,.97,1.03]){
      const q={...plan.prm,aim:plan.prm.aim+d*Math.PI/180,speed:plan.prm.speed*k};
      const w=a.simulateShot(S.balls,q,{dt:a.PH.DT,maxT:22,pathMode:'none'});
      const v=a.fujiyamaShotOutcome(S.balls,w,turn,ids);
      if(v.foul||v.adverse||!w.stopped){
       details.fouled++;
       const key=v.foulReasons?.join(',')||'adverse';details.bad[key]=1+(details.bad[key]||0);
      }
      if(w.stopped&&!v.foul&&!v.adverse&&v.first===o.first){details.legal++;if(!v.continuation&&!v.A.pocketed.length)details.cold++}
     }
     details.reject=window.__fujiyamaCooperativeTrace?.railFallbackFouls;
     details.reason=plan.selectionReason?.includes('最初の守備');
     details.exit=!!proof?.exit;
     const at=sim.events.findIndex(e=>e.type==='ball'&&(!e.a||!e.b));
     details.rails=sim.events.slice(0,at).filter(e=>e.type==='cushion'&&e.id===0).map(e=>e.rail);
     details.explain=plan.selectionReason?.includes('球間');
     
     const has=x=>x.includes('9条件中'+details.fouled+'件がファウル');
     details.proof=plan.escapeSpread?.rows?.length||0;
     const view=document.getElementById('shotReviewDecision');window.checkView=[];
     const table=()=>[...document.querySelectorAll('canvas')].map(x=>x.getBoundingClientRect()).sort((x,y)=>y.width*y.height-x.width*x.height).slice(0,1).map(x=>[x.x,x.y,x.width,x.height])[0];
     window.beginBox=table();
     window.aDetail=[];let value=M.shotNo;
     Object.defineProperty(M,'shotNo',{configurable:true,get:()=>value,set:n=>{
       if(n===value+1){let hit=S.runEvents?.find(e=>e.type==='ball'&&(!e.a||!e.b));window.aDetail.push([n,M.turn,hit?.a||hit?.b,!!S.rules.legalAtShot?.includes(8)])}
       value=n;
     }});
     const measure=(el)=>{
       const g=el.getBoundingClientRect(),mark='9条件中5件がファウル',f=el.textContent.indexOf(mark);
       const row={box:[g.x,g.y,g.width,g.height],screen:[innerWidth,innerHeight],full:el.scrollHeight,shown:el.checkVisibility({opacityProperty:true,visibilityProperty:true})};
       if(f>=0&&el.firstChild.nodeType===3){
        const r=document.createRange();r.setStart(el.firstChild,f);r.setEnd(el.firstChild,f+mark.length);
        row.spans=Array.from(r.getClientRects(),q=>[q.left,q.top,q.right,q.bottom,document.elementFromPoint((q.left+q.right)/2,(q.top+q.bottom)/2)?.id]);
        row.fit=row.spans.length>0&&row.spans.every(([l,t,x,y])=>l>=Math.max(0,g.left)&&x<=Math.min(innerWidth,g.right)&&t>=Math.max(0,g.top)&&y<=Math.min(innerHeight,g.bottom));
       }
       return row
     };
     window.sizes={};const panel=document.getElementById('advMsg');
     new MutationObserver(()=>{
      const box=view.getBoundingClientRect();
      if(has(view.textContent))sizes.review=measure(view);
      if(view.textContent.includes('15番'))window.checkView.push([has(view.textContent),box.width,box.height,view.scrollHeight,view.textContent.slice(0,230),table(),window.beginBox,box.y,innerHeight,getComputedStyle(view).overflowY]);
     }).observe(view,{childList:true,subtree:true,characterData:true});
     await a.executeAIPlan(plan,token,false,turn);
     sizes.note=measure(view);sizes.title=document.getElementById('shotReviewTitle').textContent;requestAnimationFrame(()=>{sizes.frame=measure(view);sizes.phase=S.mode});details.shaft=[prev,M.aiShafts[turn],a.ENV.shaftKey];details.shown=has(M.aiDecision||'');details.dom=has(document.getElementById('advMsg').textContent);details.lbl=document.getElementById('advMsg').textContent.slice(0,145);details.mode=S.mode;details.history=view.textContent.slice(0,110);details.lock=M.fujiyamaEightLocked;details.saved=!!M.aiPlan?.escapeSpread;details.log=has(document.getElementById('eventLog').textContent);
     details.excerpt=M.aiDecision?.slice(0,240);
     return details;
    }''',[flip,dx,dy,i])
    shown+=int(r.get('shown',False))
    print("PLAN",i,flip,r,flush=True)
    assert not errors and r['ok'] and r['clean'] and r['active'] and r['locked']
    assert r['first']==15 and r['fouled']==(0 if r['alt'] else 5)
    assert not r['alt'] or (ver=='test' and r['tip']==.12 and not r['shown'] and r['rails']==['-x'])
    assert r['log']==r['shown'] and r['proof']==(9 if r['shown'] else 0)
    if r.get('checked'):assert r['legal']==9 and r['first']==13 and not r['rails'] and r['passed']
    if r.get('exit'):assert r['explain'] and r['checked']
    p.wait_for_function('()=>window.__api.MATCH.shotNo>=44||window.__api.MATCH.fujiyamaHalf!==1',timeout=85000)
    state=p.evaluate("()=>{let m=window.__api.MATCH;return [m.shotNo,m.turn,m.points,m.fujiyamaHalfScores[0]]}")
    print("BOX",ver,json.dumps(p.evaluate('window.sizes'),separators=(',',':')),flush=True)
    assert not errors
    detail=p.evaluate('()=>window.aDetail')
    print("CHECK observed",ver,state,detail,flush=True)
    if ver=='control':old[i]=[state,detail]
    assert state[0]==44 and state[2:]==[[2,3],None] and len(detail)==2 and detail[0][2]==15 and detail[1][1]==0
    assert r.get('diag') or i==1
    assert '9条件中5件がファウル' not in p.locator('#advMsg').text_content()
    snap=p.evaluate("()=>window.checkView.slice(0,2)")
    print('CHECK history',ver,snap,flush=True)
    assert snap and any(v[0]==r['shown'] and v[1]>0 and v[2]>0 and v[5]==v[6] and v[5][2]>0 for v in snap)
    if i==4:assert r['diag']['rows']==9
    b.close()
  print("PASS",profile,rate,"measured")