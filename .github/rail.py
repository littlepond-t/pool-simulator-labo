import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  b.close()
  rate=int(__import__('sys').argv[2]);old={}
  for ver in ('control',):
   import random
   rng=random.Random(564357)
   span=.00035
   for i in range(5):
    dx,dy=rng.uniform(-span,span),rng.uniform(-span,span)
    if i!=[1,4][rate-1]:continue
    flip=[-1,1][rate-1]
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    errors=[];p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('probe.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    p.locator('#modeSeg [data-m="spectator"]').click(timeout=15000)
    p.evaluate("()=>{if(!window.__api.MATCH.spectatorPaused)document.getElementById('btnSpectatorPause').click()}")
    p.wait_for_function("window.__api.MATCH.spectatorPaused && document.body.classList.contains('v6-mode-spectator') && window.__api.S.mode==='idle'", timeout=20000)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":1})
    r=p.evaluate('''async ([flip,dx,dy])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=1;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:1,fujiyamaStarter:1,fujiyamaHalfScores:[null,null],fujiyamaSides:['low','high'],points:[2,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:true,rackOver:false,shotNo:42,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0, 0.9973914807+dx, 0.5938795689+dy], [8, 0, 0], [1, -1.1911349361, -0.0788148546], [2, 1.0340367357, -0.3722600363], [4, -1.2364700229, -0.0207734435], [5, -1.241425, 0.3175], [6, -1.1930294255, -0.588271499], [11, 1.241425, 0.3175], [12, 1.2313887595, -0.1134926397], [13, 1.0262207363, 0.5358990135], [15, 1.1906950096, 0.0512895113]].map(([i,x,y])=>a.makeBall(i,x,flip*y));
     a.ENV.shaftKey=M.aiShafts[turn];const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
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
     const original=S.balls;
     const stats={first:o.first,guided:!!proof?.exit,speed:plan.prm.speed,cases:[],ms:details.ms,forecast:proof?.exposed,differences:0,aim:plan.prm.aim,elev:plan.prm.elev,nextPoint:0,second:0,n:0,reply:0,eight:0,foul:0,noPlan:0,unsafe:0,other:0,risk:0};
     const results=[],cue=original[0],b=original.find(v=>v.id===13),line=Math.atan2(b.p[1]-cue.p[1],b.p[0]-cue.p[0]),sign=Math.sign(cue.p[1]);
     const alpha=Math.atan2(Math.abs(cue.p[1]-b.p[1]),b.p[0]-cue.p[0]),ratio=Math.hypot(cue.p[1]-b.p[1],b.p[0]-cue.p[0])/(2*a.PH.R);
     for(const tip of [.08,.12,.14,.16,.18,.2,.22,.24,.26,.28])for(const exit of [.245,.25,.255,.26,.265,.27,.275,.28,.285,.29])for(const speed of [2.16,2.18,2.2,2.22,2.24,2.26]){
      const shot=a.ready37(cue,{...plan.prm,tipY:tip,elev:0,aim:plan.prm.aim+sign*exit*Math.PI/180,speed},original);
      let bad=0,inside=0,n=0,hits=0,peak=0,heavy=0,ss=0,leaks=0,earliest=0;
      for(const [da,sm]of [[0,1],[-.08,1],[.08,1],[0,.97],[0,1.03],[-.08,.97],[.08,.97],[-.08,1.03],[.08,1.03],[-.04,1],[.04,1],[0,.985],[0,1.015],[-.04,.985],[.04,.985],[-.04,1.015],[.04,1.015]]){
       S.balls=original;M.turn=S.rules.turn=1;M.fujiyamaEightLocked=true;M.shotNo=42;
       const prm=a.ready37(S.balls[0],{...shot,aim:shot.aim+da*(Math.PI/180),speed:shot.speed*sm},S.balls);
       if(prm.rail37?.blocked||!a.tournamentExecutableContact(prm))break;
       const sim=a.simulateShot(S.balls,prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});stats.n++;
       if(!sim.stopped)break;
       const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
       if(o.first!==15||o.foul||o.adverse||o.continuation||o.A.pocketed.length||o.A.off.length){
        break;
        if(n>=9)inside++;n++;continue;
       }
       const at=o.events.findIndex(e=>e.type==='ball'&&(e.a===0||e.b===0));
       if(at<0)break;
       const q=a.fujiyamaEndReply(o.normalized,turn,o.nextEightLocked);
       const p=a.fujiyamaPassThreat(o.normalized,1-turn,o.nextEightLocked);
       const reply=a.fujiyamaThreatProfile(o.normalized,1-turn,o.nextEightLocked).directThreat;
       const risk=Number(q.lane>0||q.eight||p.threat>0);
       

       if((!n||heavy)&&reply>.25)break;
       const ob=o.normalized.find(x=>x.id===2),white=o.normalized.find(x=>!x.id),H=a.PH;
       let free=false;
       for(let side of [-1,1]){
        const x=H.HX-ob.p[0],y=H.HY*side-ob.p[1],d=Math.hypot(x,y);
        const dx=ob.p[0]-white.p[0]-2*H.R*x/d,dy=ob.p[1]-white.p[1]-2*H.R*y/d,l=Math.hypot(dx,dy);
        if((x*dx+y*dy)/(d*l)<.1)continue;
        if(o.normalized.some(v=>{
          if(v.off||v.pocketed||v.id===2||!v.id)return false;
          let ax=v.p[0]-white.p[0],ay=v.p[1]-white.p[1],t=Math.max(0,Math.min(1,(ax*dx+ay*dy)/(l*l)));
          return Math.hypot(ax-t*dx,ay-t*dy)<2*H.R-.0005;
        }))continue;
        free=true;
       }
       if(free){leaks++;if(!n)earliest=1}
       if(leaks>4||earliest)break;
       n++;hits+=risk;peak=Math.max(peak,reply);heavy+=+(reply>.25);ss+=reply;
      }
      if(n===17)results.push([exit,speed,tip,leaks,heavy,Math.round(peak*1000),hits,earliest]);
     }
     return {first:o.first,aim:plan.prm.aim,shaft:a.ENV.shaftKey,pivot:plan.prm.pivotLen,env:[M.aiShafts,S.pivot,plan.prm.shaftKey,a.PH.DT],elev:plan.prm.elev,count:results.length,samples:stats.n,tipY:plan.prm.tipY,results:results.sort((a,b)=>a[7]-b[7]||a[3]-b[3]||a[4]-b[4]||a[6]-b[6]||a[5]-b[5]).slice(0,12)};
    }''',[flip,dx,dy])
    print("OBS",i,json.dumps({**r,'arm':ver},ensure_ascii=False),flush=True)
    assert not errors
    assert r['first']==15
    b.close()
  print("PASS",profile,rate,"measured")
