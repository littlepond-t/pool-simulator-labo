import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  b.close()
  rate=int(__import__('sys').argv[2]);old={}
  for ver in (('control',) if rate<3 else ('test',)):
   import random
   rng=random.Random([615247,694531,135711,718211,152131,884921][rate-1])
   span=.00035
   adopted=0
   for idx in range(9):
    i=(rate-1)%2
    rng=random.Random(564357)
    for _ in range([1,4][i]):rng.random();rng.random()
    dx,dy=rng.uniform(-span,span),rng.uniform(-span,span)
    flip=[-1,1][i%2]
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    errors=[];p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    path=pathlib.Path('baseline.html' if ver=='control' else 'candidate.html')
    key='fujiyamaShotOutcome,fujiyamaPlanIntentMatches,fujiyamaPlanningLegalIds,'
    s=path.read_text()
    assert s.count(key)==1
    pathlib.Path('probe.html').write_text(s.replace(key,'ready37,tournamentExecutableContact,'+key))
    p.goto(pathlib.Path('probe.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    p.locator('#modeSeg [data-m="spectator"]').click(timeout=15000)
    p.evaluate("()=>{if(!window.__api.MATCH.spectatorPaused)document.getElementById('btnSpectatorPause').click()}")
    p.wait_for_function("window.__api.MATCH.spectatorPaused && document.body.classList.contains('v6-mode-spectator') && window.__api.S.mode==='idle'", timeout=20000)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":1})
    r=p.evaluate('''async ([flip,dx,dy,idx,alt])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=1;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:1,fujiyamaStarter:1,fujiyamaHalfScores:[null,null],fujiyamaSides:['low','high'],points:[2,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:true,rackOver:false,shotNo:42,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0, 0.9973914807+dx, 0.5938795689+dy], [8, 0, 0], [1, -1.1911349361, -0.0788148546], [2, 1.0340367357, -0.3722600363], [4, -1.2364700229, -0.0207734435], [5, -1.241425, 0.3175], [6, -1.1930294255, -0.588271499], [11, 1.241425, 0.3175], [12, 1.2313887595, -0.1134926397], [13, 1.0262207363, 0.5358990135], [15, 1.1906950096, 0.0512895113]].map(([i,x,y])=>a.makeBall(i,x,flip*y));
     M.aiShafts=['carbon','ldwood'];a.ENV.shaftKey=M.aiShafts[turn];const shaft=a.ENV.shaftKey;const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
     Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+5600,startedAt:start,maxMs:5600});
     const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
     if(!plan)return {empty:true};
     const audit=a.tournamentFinalPlanAudit(plan,S.balls,turn);
     const sim=a.simulateShot(S.balls,plan.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
     const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
     const clean=sim.stopped&&!o.adverse&&!o.foul&&o.first===plan.targetId;
     const proof=plan.lockedRail392;
     const checked=proof?.samples?.length===9&&proof.exposed===proof.samples.filter(x=>x.risk).length;
     const details={ok:audit.ok,clean,checked,first:o.first,kind:plan.kind,locked:!ids.includes(8),active:ids.includes(o.first),passed:!o.continuation,risk:proof?.exposed};
     details.ms=Math.round(performance.now()-start);
     details.offered=o.continuation;
     details.clear=o.ownGoals.length;
     details.flags=[!!plan.legalContactFloor,plan.verifiedTrials,plan.escapeContactTrials,!!plan.emergencyResolved,!!plan.earlyContactFloor388,!!plan.screenedThinDefence386];
     details.steps=window.__fujiyamaCooperativeTrace?.marks?.slice(-3).map(m=>m.label);
     const original=S.balls;
     const stats={first:o.first,guided:!!proof?.exit,speed:plan.prm.speed,cases:[],ms:details.ms,forecast:proof?.exposed,differences:0,aim:plan.prm.aim,elev:plan.prm.elev,nextPoint:0,second:0,n:0,reply:0,eight:0,foul:0,noPlan:0,unsafe:0,other:0,risk:0};
     if(!clean||!audit.ok||o.first!==15||!M.fujiyamaEightLocked)return {invalid:true};
     const shot=plan.prm;alt=plan.followEscape?.samples?.length===17;
     if(!clean||!audit.ok)return {observed:details};stats.verified=checked;stats.flags=details.flags;stats.ownFoul=0;stats.bad=0;stats.safe=0;stats.explanation=plan.selectionReason;
      for(const [da,sm]of [[0,1],[-.08,1],[.08,1],[0,.97],[0,1.03],[-.08,.97],[.08,.97],[-.08,1.03],[.08,1.03]].slice(idx,idx+1)){
       S.balls=original;M.turn=S.rules.turn=1;M.fujiyamaEightLocked=true;M.shotNo=42;
       const prm=a.ready37(S.balls[0],{...shot,aim:shot.aim+da*(Math.PI/180),speed:shot.speed*sm},S.balls);
       if(prm.rail37?.blocked||!a.tournamentExecutableContact(prm))break;
       const sim=a.simulateShot(S.balls,prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});stats.n++;
       if(!sim.stopped)break;
       const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
       const R=S.rules;
       Object.assign(R,{turnAtShot:1,legalAtShot:ids,positionsAtShot:Object.fromEntries(original.map(b=>[b.id,b.p.slice()])),double39:o.foulReasons.includes('二度撞き（推定）')});
       Object.assign(M,{fouls:[0,0],aiBusy:false,shotNo:43,spectatorPaused:false});
       S.balls=o.final;
       a.judgeFujiyamaPro(R,o.A,o.scratch);
       const q=a.cueBall();
       return {alt,shaft,tip:shot.tipY,aim:shot.aim,speed:shot.speed,plan:plan.targetId,angle:da,scale:sm,first:o.first,foul:!!o.foul,reason:o.foulReasons,turn:M.turn,restart:R.fujiyamaRestart,hand:R.ballInHand,restrict:R.ballInHandRestricted,live:!!q&&!q.off&&!q.pocketed,points:M.points.slice(),paused:M.spectatorPaused};
      }
    }''',[flip,dx,dy,idx,ver=='test'])
    print("CHECK",i,idx,ver,r,flush=True)
    assert not errors and not r.get('invalid') and r['shaft']=='ldwood' and (ver=='test' or not r['alt']) and r['turn']==0 and r['live'] and r['points']==[2,3]
    adopted+=int(r['alt'])
    if r['alt']:assert not r['foul'] and r['first']==15
    if r['foul']:assert r['restart']=='direct' and r['hand'] and r['restrict']
    p.wait_for_function("()=>window.__api.MATCH.shotNo>=44&&window.__api.S.mode==='idle'&&!window.__api.MATCH.judgePending",timeout=60000)
    state=p.evaluate("()=>{let m=window.__api.MATCH;return [m.shotNo,m.turn,m.points,m.fujiyamaHalfScores[0],m.fujiyamaEightLocked,window.__api.S.runEvents?.filter(e=>e.type==='ball'&&(e.a===0||e.b===0)).map(e=>e.a||e.b)[0]]}")
    print("RES",i,idx,ver,state,flush=True)
    assert not errors and state[0]==44 and state[5] is not None
    if state[1]==0 and state[4]:
     p.wait_for_function("()=>window.__api.MATCH.shotNo>=45&&window.__api.S.mode==='idle'&&!window.__api.MATCH.judgePending",timeout=60000)
     second=p.evaluate("()=>{let m=window.__api.MATCH;return [m.shotNo,m.turn,m.points,m.fujiyamaHalfScores[0],m.fujiyamaEightLocked]}")
     second.append(p.evaluate("()=>window.__api.S.runEvents?.find(e=>e.type==='ball'&&(e.a===0||e.b===0))?.a||window.__api.S.runEvents?.find(e=>e.type==='ball'&&(e.a===0||e.b===0))?.b"))
     print("RESULT",i,idx,ver,second,flush=True)
     assert not errors and second[0]==45
    b.close()
   print("AUDIT",ver,"adopted",adopted,flush=True)
   assert adopted==(9 if ver=='test' else 0)
  print("PASS",profile,rate,"measured")
