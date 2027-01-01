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
  group='target';ver=sys.argv[2]
  rate=4 if group=='target' else 1
  rng=random.Random(880013 if group!='fresh' else 400177)
  for i in range(14):
   case=6
   dx=rng.uniform(-.012,.012)
   dy=rng.uniform(-.012,.012)
   if group=='target' and i!=10:continue
   for flip in ((1,-1) if group=='target' else ((1,-1)[i%2],)):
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
     const ball=S.balls.find(x=>x.id===0);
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
     const trace=window.__fujiyamaCooperativeTrace?.reducedBank556;
     const checked=plan.prm.speed===4.3&&plan.selectionReason.includes('補正を倍')&&!!z?.flatRead&&z.samples.length===13&&z.samples.every(x=>x.matched&&x.score&&x.first===3);
     const rails=sim.events.filter(e=>e.id===3&&e.feature==='cushion').map(e=>e.rail);
     const pk=sim.events.find(e=>e.id===3&&e.type==='pocket')?.pocketKey;
     const route=rails.length===1&&rails[0]===(flip===1?'+y':'-y')&&pk===(flip===1?'tr':'br');
     const trim=z?.offset===0&&plan.selectionReason.includes('元の狙い');
     const details={route,trim,ok:audit.ok,clean,checked,first:o.first,kind:plan.kind,locked:!ids.includes(8),active:ids.includes(o.first),scored:o.ownGoals.includes(3)};
     details.flat=!!z?.flatRead;details.ms=Math.round(performance.now()-start);
     details.win=!!plan.winningShot;
     details.bad=o.adverse||!!o.foul;
     details.hits=z?.samples?.filter(p=>p.matched).length||0;
     details.probes=trace?.probes?.slice(0,5).map(p=>[p.prm.speed,p.samples.length,p.samples.at(-1)?.da]);
     details.full=!!z&&new Set(z.samples.map(p=>p.da+'_'+p.sm)).size===13;
     details.input=M.fujiyamaRule;
     const objective=sim.stopped&&!o.adverse&&!o.foul&&o.ownGoals.length>0;
     const h=a.PH,ob=S.balls.find(b=>b.id===3),vx=h.HX-ob.p[0],vy=flip*(3*h.HY-2*h.R)-ob.p[1],len=Math.hypot(vx,vy);
     const flat=Math.atan2(ob.p[1]-2*h.R*vy/len-ball.p[1],ob.p[0]-2*h.R*vx/len-ball.p[0]);
     const D=Math.PI/180;
     details.proof=null;
     if(false)outer:for(const off of [.160,.164,.156,.168,.152,.172,.148])next:for(const pace of [3.8,3.9,4]){
      for(const [d,f] of [[0,1],[-.025,.99],[.025,.99],[-.025,1.01],[.025,1.01],[-.08,.97],[.08,1.03],[-.08,1],[.08,1],[0,.97],[0,1.03],[.08,.97],[-.08,1.03]]){
       const q={...plan.prm,aim:flat+(-off*flip+d)*D,speed:pace*f,elev:0,tipX:0,tipY:0};
       const r=a.simulateShot(S.balls,q,{dt:h.DT,maxT:22,pathMode:'none'});
       const u=a.fujiyamaShotOutcome(S.balls,r,turn,ids);
       const walls=r.events.filter(e=>e.id===3&&e.feature==='cushion');
       if(!r.stopped||u.adverse||u.foul||u.first!==3||!u.ownGoals.includes(3)||!u.continuation||walls.length!==1||walls[0].rail!==(flip===1?'+y':'-y')||!r.events.some(e=>e.id===3&&e.type==='pocket'&&e.pocketKey===(flip===1?'tr':'br')))continue next;
      }
      details.proof=[off,pace];break outer;
     }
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
     p.wait_for_function("()=>window.__api.MATCH.shotNo>=34||window.__api.MATCH.rackOver",timeout=45000)

    obs=p.evaluate("()=>{const m=window.__api.MATCH;return [m.shotNo,m.turn,m.points,m.fujiyamaHalfScores,m.rackOver]}")
    assert not errors
    print('RES',ver,i,flip,r['proof'],r['objective'],r['route'],r['trim'],r['win'],r['first'],obs,flush=True)
    if r['objective']:assert r['clean'] and obs[-1]
    if ver=='new':assert r['checked'] and r['full']
    if ver=='new':assert r['objective'] and r['route'] and r['win'] and r['hits']==13 and r['first']==3
    b.close()
  print('PASS',ver,flush=True)