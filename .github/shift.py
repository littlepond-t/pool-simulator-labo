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
  group=sys.argv[2]
  ver='base' if group=='base' else 'candidate'
  rate=4 if group=='slow' else 1
  rng=random.Random(317911 if profile=='desktop' else 728957)
  for idx in range(8 if group=='slow' else 16):
   case=['low','both'][idx%2]
   dx,dy=rng.uniform(-.0015,.0015),rng.uniform(-.0015,.0015)
   if idx>=8:dx,dy=4*dx,4*dy
   for flip in (1 if idx%4<2 else -1,):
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
    r=p.evaluate('''async ([flip,dx,dy,name])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=['swap','both'].includes(name)?0:1,rev=['both','high'].includes(name),cap=6;
     const pair=(x,y)=>turn===1?[x,y]:[y,x],go=(i)=>rev&&i!==0&&i!==8?(i<8?i+8:i-8):i;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:name==='official'?'official':'osaka',fujiyamaHalf:name==='early'?1:2,fujiyamaStarter:1-turn,fujiyamaHalfScores:[name==='early'?[0,0]:pair(name==='level'?3:2,cap),null],fujiyamaSides:pair(rev?'low':'high',rev?'high':'low'),points:pair(1,3),fujiyamaHandicap:pair(7,cap),fujiyamaEightLocked:name!=='open',rackOver:false,shotNo:32,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0, -0.65548, 0.065224], [8, 0, 0], [1, -0.635, 0.606425], [3, -0.392523, 0.471393], [4, -1.241425, 0], [6, -0.39483, -0.578722], [10, 0.856225, 0.557314], [11, -0.745174, 0.414795], [12, 1.241425, 0], [13, 1.241425, -0.3175], [14, 0.9525, -0.606425], [15, 0.397118, 0.58551]].map(([i,x,y])=>a.makeBall(go(i),rev?-x:x,flip*y));
     const ball=S.balls.find(x=>x.id===go(3));
     ball.p[0]+=rev?-dx:dx;ball.p[1]+=dy*flip;
     a.ENV.shaftKey=M.aiShafts[turn];
     const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
     Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+3872,startedAt:start,maxMs:3872});
     const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
     if(!plan)return {empty:true};
     const think=Math.round(performance.now()-start);
     const audit=a.tournamentFinalPlanAudit(plan,S.balls,turn);
     const sim=a.simulateShot(S.balls,plan.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
     const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
     const clean=sim.stopped&&!o.adverse&&!o.foul&&o.first===plan.targetId;
     const z=plan.reducedBank556;
     const checked=!!z?.flatRead&&z.samples.length===13&&z.samples.every(x=>x.matched&&x.score&&x.first===go(3));
     const rails=sim.events.filter(e=>e.id===go(3)&&e.feature==='cushion').map(e=>e.rail);
     const pk=sim.events.find(e=>e.id===go(3)&&e.type==='pocket')?.pocketKey;
     const route=rails.length===1&&rails[0]===(flip===1?'+y':'-y')&&pk===(rev?(flip===1?'tl':'bl'):(flip===1?'tr':'br'));
     const test=[...[[0,1],[-.025,.99],[.025,.99],[-.025,1.01],[.025,1.01],[-.08,.97],[.08,1.03],[-.08,1],[.08,1],[0,.97],[0,1.03],[.08,.97],[-.08,1.03]],...[-.04,.04].flatMap(d=>[.985,1,1.015].map(k=>[d,k])),[0,.985],[0,1.015]];
     const sweep=test.map(([da,m])=>{
      const q={...plan.prm,aim:plan.prm.aim+da*Math.PI/180,speed:plan.prm.speed*m};
      const r=a.simulateShot(S.balls,q,{dt:a.PH.DT,maxT:22,pathMode:'none'});
      if(!r.stopped)return -1;
      const v=a.fujiyamaShotOutcome(S.balls,r,turn,ids);
      if(v.adverse||v.foul||v.first!==go(3)||!v.ownGoals.includes(go(3)))return 0;
      const steps=r.events.filter(e=>e.type==='cushion'&&e.feature==='cushion'&&e.id===go(3));
      return steps.length===1&&steps[0].rail===rails[0]&&r.events.some(e=>e.type==='pocket'&&e.id===go(3)&&e.pocketKey===pk)?2:1
     });
     const trim=z?.flatRead&&Math.abs(z.offset)>.0001&&plan.selectionReason.includes('微調整');
     const details={think,offset:z?.offset,adjusted:plan.selectionReason?.includes('微調整'),shaft:a.ENV.shaftKey,sweep,speed:plan.prm.speed,route,trim,ok:audit.ok,clean,checked,first:o.first,kind:plan.kind,locked:!ids.includes(8),active:ids.includes(o.first),scored:o.ownGoals.includes(go(3))};
     details.flat=!!z?.flatRead;details.ms=Math.round(performance.now()-start);
     details.win=!!plan.winningShot;
     details.bad=o.adverse||!!o.foul;
     details.hits=z?.samples?.filter(p=>p.matched).length||0;
     details.input=M.fujiyamaRule;
     const objective=sim.stopped&&!o.adverse&&!o.foul&&o.ownGoals.length>0;
     if(['low','high','swap','both'].includes(name))await a.executeAIPlan(plan,token,false,turn);
     return {...details,objective};
    }''',[flip,dx,dy,case])
    assert not errors and r.get('ok') and not r['bad'] and r['active']
    if r['flat']:assert r['hits']==13
    print("PLAN",json.dumps([idx,r['first'],r['speed'],r.get('offset'),r['flat'],r['hits'],r['sweep'].count(2),r['objective'],r['think'],r['kind']]),flush=True)
    if group=='exclude':
     assert not r['flat'] and r['locked']==(case!='open')
     if case in ['level','early']:assert not r['win']
    else:
     p.wait_for_function('window.__api.MATCH.shotNo>=33||window.__api.MATCH.rackOver',timeout=45000)
     state=p.evaluate('()=>{const {S:s,MATCH:m}=window.__api;return [m.rackOver,m.fujiyamaHalfScores,!!s.rules.won,!!s.rules.lost]}')
     print('RES',idx,int(state[0] and state[2:]==[case=='both',case!='both']),flush=True)
     first=11 if case in ['both','high'] else 3
     swap=case in ['swap','both']
     assert not errors and r['clean']
     if r['objective']:
      assert state[0] and state[2:]==[swap,not swap]
     if r['flat']:
      assert r['checked'] and r['objective'] and r['route'] and r['sweep'][:13]==[2]*13
    b.close()
  print('PASS',ver,flush=True)