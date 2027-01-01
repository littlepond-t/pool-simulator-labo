import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  b.close()
  rate=int(__import__('sys').argv[2]);old={}
  for ver in ('test',):
   import random
   rng=random.Random(564357)
   for i in range(6):
    dx,dy=rng.uniform(-.00035,.00035),rng.uniform(-.00035,.00035)
    if i!=4:continue
    flip=1 if rate==1 else -1
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    errors=[];p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('control.html' if ver=='control' else 'probe.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":1})
    r=p.evaluate('''async ([flip,dx,dy])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=1;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:1,fujiyamaStarter:1,fujiyamaHalfScores:[null,null],fujiyamaSides:['low','high'],points:[2,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:true,rackOver:false,shotNo:42,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0, 0.9973914807+dx, 0.5938795689+dy], [8, 0, 0], [1, -1.1911349361, -0.0788148546], [2, 1.0340367357, -0.3722600363], [4, -1.2364700229, -0.0207734435], [5, -1.241425, 0.3175], [6, -1.1930294255, -0.588271499], [11, 1.241425, 0.3175], [12, 1.2313887595, -0.1134926397], [13, 1.0262207363, 0.5358990135], [15, 1.1906950096, 0.0512895113]].map(([i,x,y])=>a.makeBall(i,x,flip*y));
     const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
     Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+3872,startedAt:start,maxMs:3872});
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
     const cue=S.balls[0],ob=S.balls.find(b=>b.id===13),D=Math.PI/180;
     const at=sim.events.findIndex(e=>e.type==='ball'&&(!e.a||!e.b));
     const rails=sim.events.slice(0,at).filter(e=>e.type==='cushion'&&e.id===0).map(e=>[e.rail,e.feature,e.segment]);
     const dx1=ob.p[0]-cue.p[0],dy1=ob.p[1]-cue.p[1],line=Math.atan2(dy1,dx1);
     const set=[],fails={};let total=0;
     const min=(i,n)=>Math.round(i*n)/n;
     const stats=(ang,speed)=>{
      let count=0,risk=0,mean=0;
      for(const [d,k] of [[0,1],[-.08,1],[.08,1],[0,.97],[0,1.03],[-.08,.97],[.08,.97],[-.08,1.03],[.08,1.03]]){
       const q=a.ready37(cue,{speed:speed*k,aim:line+flip*(ang+d)*D,tipX:0,tipY:0,elev:0,pivotLen:S.pivot},S.balls);
       if(q.rail37?.blocked||!a.tournamentExecutableContact(q))return 'cue';
       const r=a.simulateShot(S.balls,q,{dt:a.PH.DT,maxT:22,pathMode:'none'});
       const w=a.fujiyamaShotOutcome(S.balls,r,turn,ids);
       if(!r.stopped||w.foul||w.adverse||w.first!==13||w.continuation||w.A.pocketed.length||w.A.off.length)return count?'err':'fail';
       const at=r.events.findIndex(e=>e.type==='ball'&&(!e.a||!e.b));
       if(at<0||r.events.slice(0,at).some(e=>e.type==='cushion'&&!e.id))return 'bank';
       const e=a.fujiyamaEndReply(w.normalized,turn,w.nextEightLocked);
       const u=a.fujiyamaThreatProfile(w.normalized,0,w.nextEightLocked).directThreat;
       const bad=Number(e.lane>0||e.eight||a.fujiyamaPassThreat(w.normalized,0,w.nextEightLocked).threat>0);
       if(!count&&(bad||u>=.12))return bad?'risk':'line';
       count++;risk+=bad;mean+=u;
      }
      set.push([min(ang,1e3),min(speed,1e3),risk,Math.round(1000*mean/9)]);
      return 'good'
     };
     const phi=Math.asin(2*a.PH.R/Math.hypot(dx1,dy1))/D;
     const alpha=-line*flip,ratio=Math.hypot(dx1,dy1)/(2*a.PH.R);
     const spans=[];
     for(let j=-16;j<=16;j++){
      const x=14.25+j*.05,theta=Math.PI/2-alpha-x*D;
      const ang=Math.atan2(Math.sin(theta),ratio-Math.cos(theta))/D;
      for(let z=-10;z<=10;z++){
       const speed=2+z*.025;
       const y=stats(ang,speed);fails[y]=(fails[y]||0)+1;total++;
       if(y==='good')spans.push([min(x,1000),speed,set.at(-1)[2]]);
      }
     }
     spans.sort((a,b)=>a[2]-b[2]);
     return [o.first,details.legal,rails,Math.round(plan.prm.aim/D*1e3),min(line*flip/D,1000),min(phi,1000),fails,spans.slice(0,12)];
    }''',[flip,dx,dy])
    print("OBS",i,r,flush=True)
    assert not errors
    b.close()
  print("PASS",profile,"angle probe")
