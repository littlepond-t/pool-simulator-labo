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
   rng=random.Random(457901 if rate==1 else 718211)
   for i in range(6):
    dx,dy=rng.uniform(-.00035,.00035),rng.uniform(-.00035,.00035)
    flip=[1,-1][i%2]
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
     const cue=S.balls[0],ob=S.balls.find(b=>b.id===15),D=Math.PI/180;
     let delta=Math.atan2(ob.p[1]-cue.p[1],ob.p[0]-cue.p[0])-plan.prm.aim;
     delta=Math.atan2(Math.sin(delta),Math.cos(delta));
     const set=[];
     if(o.first===15)for(const cut of [0,.04,.08,.12,.16,.20,.24,.32,.48,.64,.8,1,1.5,2,3,4,-.12,-.24])for(const speed of [2.2,2.4,2.0,2.6,1.8]){
      let count=0,risk=0,mean=0,center=null,foul=0;
      for(const [d,k] of [[0,1],[-.08,1],[.08,1],[0,.97],[0,1.03],[-.08,.97],[.08,.97],[-.08,1.03],[.08,1.03]]){
       let q={...plan.prm,aim:plan.prm.aim+(Math.sign(delta)*cut+d)*D,speed:speed*k};
       if(!a.tournamentExecutableContact(q))break;
       const r=a.simulateShot(S.balls,q,{dt:a.PH.DT,maxT:22,pathMode:'none'});
       const w=a.fujiyamaShotOutcome(S.balls,r,turn,ids);
       if(!r.stopped||w.foul||w.adverse||w.first!==15||w.continuation||w.A.pocketed.length)break;
       const e=a.fujiyamaEndReply(w.normalized,turn,w.nextEightLocked);
       const u=a.fujiyamaThreatProfile(w.normalized,0,w.nextEightLocked).directThreat;
       const bad=Number(e.lane>0||e.eight||a.fujiyamaPassThreat(w.normalized,0,w.nextEightLocked).threat>0);
       if(!count)center=[bad,Math.round(u*1000)];
       if(bad&&count===0)break;
       count++;risk+=bad;mean+=u;
      }
      if(count===9)set.push([cut,speed,risk,Math.round(1000*mean/9),center[1]]);
     }
     set.sort((a,b)=>a[2]-b[2]||a[3]-b[3]);
     return [o.first,details.legal,Math.round(delta/D*1000),set.length,set.slice(0,3)];
    }''',[flip,dx,dy])
    print("OBS",i,r,flush=True)
    assert not errors
    b.close()
  print("PASS",profile,"angle probe")
