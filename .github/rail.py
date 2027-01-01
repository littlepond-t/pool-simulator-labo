import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  b.close()
  rate=int(__import__('sys').argv[2]);old={}
  for ver in ('control','test','firm'):
   import random
   rng=random.Random([615247,135711,885511,332887][rate-1])
   span=.00035 if rate==1 else .0006
   for i in range(2):
    dx,dy=rng.uniform(-span,span),rng.uniform(-span,span)
    flip=[1,-1][i%2]
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    errors=[];p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('control.html' if True else 'probe.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":1})
    r=p.evaluate('''async ([flip,dx,dy,pace,inner])=>{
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
     const stats={first:o.first,guided:!!proof?.exit,speed:plan.prm.speed,cases:[],ms:details.ms,forecast:proof?.exposed,differences:0,aim:plan.prm.aim,elev:plan.prm.elev,nextPoint:0,second:0,n:0,reply:0,eight:0,foul:0,noPlan:0,unsafe:0,other:0,risk:0};
     const shot={...plan.prm,aim:plan.prm.aim+(pace?flip*.08*Math.PI/180:0),speed:plan.prm.speed+pace};stats.actual=shot.speed;
     if(!clean||!audit.ok)return {observed:details};stats.verified=checked;stats.flags=details.flags;stats.ownFoul=0;stats.bad=0;stats.safe=0;stats.explanation=plan.selectionReason;
      for(const [da,sm]of (inner?[[0,1],[-.04,1],[.04,1],[0,.985],[0,1.015],[-.04,.985],[.04,.985],[-.04,1.015],[.04,1.015]]:[[0,1],[-.08,1],[.08,1],[0,.97],[0,1.03],[-.08,.97],[.08,.97],[-.08,1.03],[.08,1.03]])){
       S.balls=original;M.turn=S.rules.turn=1;M.fujiyamaEightLocked=true;M.shotNo=42;
       const prm=a.ready37(S.balls[0],{...shot,aim:shot.aim+da*(Math.PI/180),speed:shot.speed*sm},S.balls);
       if(prm.rail37?.blocked||!a.tournamentExecutableContact(prm))break;
       const sim=a.simulateShot(S.balls,prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});stats.n++;
       if(!sim.stopped)break;
       const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
       if(o.foul||o.adverse||o.continuation||o.A.pocketed.length||o.A.off.length){stats.ownFoul+=Number(o.foul);stats.bad++;stats.cases.push([da,sm,'bad',o.first,!!o.foul,!!o.adverse]);continue}
       stats.safe++;
       const q=a.fujiyamaEndReply(o.normalized,turn,o.nextEightLocked);
       const p=a.fujiyamaPassThreat(o.normalized,1-turn,o.nextEightLocked);
       const reply=a.fujiyamaThreatProfile(o.normalized,1-turn,o.nextEightLocked).directThreat;
       const risk=Number(q.lane>0||q.eight||p.threat>0);
       
       stats.risk+=risk;
       const proofRow=proof?.samples.find(row=>row.da===da&&row.scale===sm);
       if(proof&&(!proofRow||proofRow.risk!==risk||Math.abs(proofRow.reply-reply)>1e-5))stats.differences++;
       
       S.balls=o.normalized;M.turn=S.rules.turn=0;M.fujiyamaEightLocked=o.nextEightLocked;M.shotNo=43;
       const now=performance.now(),next=++C.token;M.aiToken=next;
       Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:now+3872,startedAt:now,maxMs:3872});
       const legal=a.fujiyamaPlanningLegalIds(S.balls,0);
       const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn:0,token:next,deadline:C.deadline});
       if(!plan){stats.noPlan++;continue}
       if(!a.tournamentFinalPlanAudit(plan,S.balls,0)?.ok){stats.unsafe++;continue}
       const counter=a.simulateShot(S.balls,plan.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
       if(!counter.stopped){stats.unsafe++;continue}
       const result=a.fujiyamaShotOutcome(S.balls,counter,0,legal);
       stats.cases.push([da,sm,risk,Math.round(reply*100),result.first,result.ownGoals.length,plan.kind]);
       if(result.foul||result.adverse)stats.foul++;
       else if(result.ownGoals.length)stats.reply++;
       else if(result.first===8&&result.continuation){
        stats.eight++;
        S.balls=result.normalized;M.fujiyamaEightLocked=result.nextEightLocked;M.shotNo=44;
        const st=performance.now(),tk=++C.token;M.aiToken=tk;
        Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:st+3872,startedAt:st,maxMs:3872});
        const legal2=a.fujiyamaPlanningLegalIds(S.balls,0);
        const [p2]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn:0,token:tk,deadline:C.deadline});
        if(!p2||!a.tournamentFinalPlanAudit(p2,S.balls,0)?.ok||legal2.includes(8)){stats.unsafe++;continue}
        const s2=a.simulateShot(S.balls,p2.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
        if(!s2.stopped){stats.unsafe++;continue}
        const w2=a.fujiyamaShotOutcome(S.balls,s2,0,legal2);
        stats.second++;stats.cases.at(-1).push(w2.first,w2.ownGoals.length,!!w2.foul,!!w2.adverse);
        if(!w2.adverse&&!w2.foul&&w2.ownGoals.length)stats.nextPoint++;
       }
       else stats.other++;
      }
     return stats;
    }''',[flip,dx,dy,{'control':0,'test':.04,'firm':.06}[ver],rate>2])
    print("OBS",i,json.dumps({**r,'arm':ver},ensure_ascii=False),flush=True)
    assert not errors
    assert 'n' in r and r['n']==9 and r['noPlan']==0 and r['unsafe']==0 and r['reply']+r['eight']+r['foul']+r['other']+r['bad']==9
    b.close()
  print("PASS",profile,rate,"measured")
