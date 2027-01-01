import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  b.close()
  import sys,hashlib
  import random
  ver='candidate'
  rate=1
  for case in [5,6]:
   dx=.001 if case==5 else 0
   dy=0
   for flip in (1,-1):
    errors=[]
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.394-preview.html' if ver=='base' else ver+'.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":rate})
    r=p.evaluate('''async ([flip,dx,dy,cap])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=1;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[3,cap],null],fujiyamaSides:['high','low'],points:[1,3],fujiyamaHandicap:[cap,cap],fujiyamaEightLocked:true,rackOver:false,shotNo:32,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0, -0.65548, 0.065224], [8, 0, 0], [1, -0.635, 0.606425], [3, -0.392523, 0.471393], [4, -1.241425, 0], [6, -0.39483, -0.578722], [10, 0.856225, 0.557314], [11, -0.745174, 0.414795], [12, 1.241425, 0], [13, 1.241425, -0.3175], [14, 0.9525, -0.606425], [15, 0.397118, 0.58551]].map(([i,x,y])=>a.makeBall(i,x,flip*y));
     const ball=S.balls.find(x=>x.id===3);
     ball.p[0]+=dx;ball.p[1]+=dy*flip;
     const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
     Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+3872,startedAt:start,maxMs:3872});
     const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
     if(!plan)return {empty:true};
     const audit=a.tournamentFinalPlanAudit(plan,S.balls,turn);
     const sim=a.simulateShot(S.balls,plan.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
     const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
     const clean=sim.stopped&&!o.adverse&&!o.foul&&o.first===plan.targetId;
     const z=plan.reducedBank556;
     const checked=plan.prm.speed===4.0&&!!z?.flatRead&&z.samples.length===13&&z.samples.every(x=>x.matched&&x.score&&x.first===3);
     const rails=sim.events.filter(e=>e.id===3&&e.feature==='cushion').map(e=>e.rail);
     const pk=sim.events.find(e=>e.id===3&&e.type==='pocket')?.pocketKey;
     const route=rails.length===1&&rails[0]===(flip===1?'+y':'-y')&&pk===(flip===1?'tr':'br');
     const trim=z?.offset===0&&plan.selectionReason.includes('元の狙い');
     const details={route,trim,ok:audit.ok,clean,checked,first:o.first,kind:plan.kind,locked:!ids.includes(8),active:ids.includes(o.first),scored:o.ownGoals.includes(3)};
     details.flat=!!z?.flatRead;details.ms=Math.round(performance.now()-start);
     details.win=!!plan.winningShot;
     details.bad=o.adverse||!!o.foul;
     details.hits=z?.samples?.filter(p=>p.matched).length||0;
     details.input=M.fujiyamaRule;
     const objective=sim.stopped&&!o.adverse&&!o.foul&&o.ownGoals.length>0;
     const stress=[0,0,0,0,0];
     for(let u=-4;u<=4;u++)for(let v=-4;v<=4;v++){
      const q={...plan.prm,aim:plan.prm.aim+u*.02*Math.PI/180,speed:plan.prm.speed*(1+v*.0075)};
      const w=a.simulateShot(S.balls,q,{dt:a.PH.DT,maxT:22,pathMode:'none'});
      const result=a.fujiyamaShotOutcome(S.balls,w,turn,ids);
      stress[0]++;
      if(!w.stopped){stress[4]++;continue}
      if(result.foul||result.adverse||result.first!==3){stress[3]++;continue}
      if(result.ownGoals.includes(3)){
       stress[1]++;
       if(w.events.filter(e=>e.id===3&&e.feature==='cushion').length===1&&w.events.some(e=>e.id===3&&e.type==='pocket'&&e.pocketKey===(flip===1?'tr':'br')))stress[2]++;
      }
     }
     details.stress=stress;
     await a.executeAIPlan(plan,token,false,turn);
     return {...details,objective};
    }''',[flip,dx,dy,case])
    assert not errors and r.get('ok') and not r['bad'] and r['active']
    if r['flat']:assert r['hits']==13
    print('PLAN',ver,case,flip,r,flush=True)
    if r['objective']:
     p.wait_for_function("window.__api.MATCH.rackOver",timeout=45000)
     assert p.evaluate("()=>window.__api.MATCH.fujiyamaHalfScores")==[[3,case],[1,4]] and not errors
    else:
     p.wait_for_function("()=>window.__api.MATCH.shotNo>=33||window.__api.MATCH.rackOver",timeout=45000)

    obs=p.evaluate("()=>{const m=window.__api.MATCH;return [m.shotNo,m.turn,m.points,m.fujiyamaHalfScores,m.rackOver]}")
    assert not errors
    print('RES',ver,case,flip,r['objective'],r['route'],r['trim'],r['win'],r['first'],obs,flush=True)
    if ver=='candidate':assert r['route'] and r['win'] and r['first']==3 and r['hits']==13 and r['clean'] and obs[-1]
    b.close()
  print('PASS',ver,flush=True)