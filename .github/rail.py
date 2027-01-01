import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  b.close()
  rate=int(__import__('sys').argv[2]);old={}
  for ver in ('control','test'):
   for flip in (1,-1):
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    errors=[];p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('control.html' if ver=='control' else 'candidate.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":rate})
    r=p.evaluate('''async flip=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=1;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:1,fujiyamaStarter:1,fujiyamaHalfScores:[null,null],fujiyamaSides:['low','high'],points:[2,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:true,rackOver:false,shotNo:42,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0, 0.9973914807, 0.5938795689], [8, 0, 0], [1, -1.1911349361, -0.0788148546], [2, 1.0340367357, -0.3722600363], [4, -1.2364700229, -0.0207734435], [5, -1.241425, 0.3175], [6, -1.1930294255, -0.588271499], [11, 1.241425, 0.3175], [12, 1.2313887595, -0.1134926397], [13, 1.0262207363, 0.5358990135], [15, 1.1906950096, 0.0512895113]].map(([i,x,y])=>a.makeBall(i,x,flip*y));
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
     details.speed=plan.prm.speed;
     details.reject=window.__fujiyamaCooperativeTrace?.railFallbackFouls;
     details.reason=plan.selectionReason?.includes('最初の守備');
     await a.executeAIPlan(plan,token,false,turn);
     return details;
    }''',flip)
    print("PLAN",ver,flip,r,flush=True)
    assert r.get('ok') and r['clean'] and r['locked'] and r['active'] and not errors
    if r['checked']:assert r['first']==13 and r['passed'] and 0<=r['risk']<=9
    p.wait_for_function('()=>window.__api.MATCH.shotNo>=44||window.__api.MATCH.fujiyamaHalf!==1',timeout=85000)
    state=p.evaluate("()=>{let m=window.__api.MATCH;return [m.shotNo,m.turn,m.points,m.fujiyamaHalfScores[0]]}")
    print("RES",ver,flip,state,flush=True)
    assert not errors
    if ver=='test':
     assert r['checked'] and r['risk']<=5 and r['legal']==9 and r['fouled']==0 and state==[44,1,[2,3],None]
     if r.get('reject'):assert r['reason'] and r['reject']>=5
    b.close()
  print("PASS",profile,"strict")
