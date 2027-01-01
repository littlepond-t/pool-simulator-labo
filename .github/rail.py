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
   rng=random.Random([17113,817591,694531,117031,587731,902187][rate-1])
   for i in range(2):
    dx,dy=rng.uniform(-.00035,.00035),rng.uniform(-.00035,.00035)
    flip=[1,-1][i%2]
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    errors=[];p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('probe.html' if ver=='control' else 'probe.html').resolve().as_uri(),wait_until='domcontentloaded')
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
     const original=S.balls;
     const stats={first:o.first,guided:!!proof?.exit,speed:plan.prm.speed,cases:[],ms:details.ms,forecast:proof.exposed,differences:0,n:0,reply:0,errors:[0,0,0],riskBy:[0,0,0],elevChanged:0,eight:0,foul:0,noPlan:0,unsafe:0,other:0,risk:0};
     const shot={...plan.prm};
     if(!clean||!audit.ok||!checked)return {observed:details};
      for(const [da,sm]of [[0,1],[-.08,1],[.08,1],[0,.97],[0,1.03],[-.08,.97],[.08,.97],[-.08,1.03],[.08,1.03]]){
       S.balls=original;M.turn=S.rules.turn=1;M.fujiyamaEightLocked=true;M.shotNo=42;
       const prm={...shot,aim:shot.aim+da*Math.PI/180,speed:shot.speed*sm};
       const row=proof.samples.find(v=>v.da===da&&v.scale===sm),cue=S.balls[0];
       const raised=a.ready37(cue,prm,S.balls),zero=a.ready37(cue,{...prm,elev:0},S.balls);
       if(Math.abs(zero.elev-raised.elev)>1e-8)stats.elevChanged++;
       for(const [n,x] of [prm,raised,zero].entries()){
        const sim=a.simulateShot(S.balls,x,{dt:a.PH.DT,maxT:22,pathMode:'none'});
        const v=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
        const e=a.fujiyamaEndReply(v.normalized,turn,v.nextEightLocked);
        const u=a.fujiyamaThreatProfile(v.normalized,0,v.nextEightLocked).directThreat;
        const risk=Number(e.lane>0||e.eight||a.fujiyamaPassThreat(v.normalized,0,v.nextEightLocked).threat>0);
        if(!sim.stopped||v.adverse||v.foul||v.first!==13||x.rail37?.blocked||Math.abs(row.reply-u)>1e-5||risk!==row.risk)stats.errors[n]++;
        stats.riskBy[n]+=risk;
       }
       stats.n++;stats.other++;
      }
     return stats;
    }''',[flip,dx,dy])
    print("OBS",i,{**r,'arm':ver},flush=True)
    assert not errors
    assert 'n' in r and r['n']==9 and r['noPlan']==0 and r['unsafe']==0 and r['reply']+r['eight']+r['foul']+r['other']==9
    b.close()
  print("PASS",profile,rate,"measured")
