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
  ver=sys.argv[2]
  follow=ver=='response'
  if follow:ver='base'
  rate=1
  rng=random.Random(810317 if follow else 170909)
  for case in range(12 if follow else 16):
   dx=rng.uniform(-.003,.003)
   dy=rng.uniform(-.0015,.0015)
   if follow and case not in (0,2,4,5,7,11):continue
   if not follow:dx*=2;dy*=2
   if case!=9:continue
   for flip in (1,-1):
    errors=[]
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.394-preview.html' if ver=='base' else 'candidate.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":rate})
    r=p.evaluate('''async ([flip,dx,dy])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=1;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[4,2],null],fujiyamaSides:['high','low'],points:[1,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:true,rackOver:false,shotNo:32,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0, -0.65548, 0.065224], [8, 0, 0], [1, -0.635, 0.606425], [3, -0.392523, 0.471393], [4, -1.241425, 0], [6, -0.39483, -0.578722], [10, 0.856225, 0.557314], [11, -0.745174, 0.414795], [12, 1.241425, 0], [13, 1.241425, -0.3175], [14, 0.9525, -0.606425], [15, 0.397118, 0.58551]].map(([i,x,y])=>a.makeBall(i,x,flip*y));
     const ball=S.balls.find(x=>x.id===3);
     ball.p[0]+=dx;ball.p[1]+=dy*flip;
     const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
     Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+3872,startedAt:start,maxMs:3872});
     const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
     if(!plan)return {empty:true};
     const h=a.PH,ob=ball,cue=S.balls.find(b=>b.id===0);
     const vx=h.HX-ob.p[0],vy=flip*(3*h.HY-2*h.R)-ob.p[1],len=Math.hypot(vx,vy);
     const flat=Math.atan2(ob.p[1]-2*h.R*vy/len-cue.p[1],ob.p[0]-2*h.R*vx/len-cue.p[0]);
     const table=[],D=Math.PI/180;
     for(const speed of [3.8,3.9,4.0]){
      for(const off of [.16,.156,.152,.148,.144,.14,.164,.168,.172,.176,.18,-.16,-.156,-.152,-.148,-.144,-.14,-.164,-.168,-.172,-.176,-.18]){
       let hit=0,exact=0,bad=0;
       for(const [d,f] of [[0,1],[-.025,.99],[.025,.99],[-.025,1.01],[.025,1.01],[-.08,.97],[.08,1.03],[-.08,1],[.08,1],[0,.97],[0,1.03],[.08,.97],[-.08,1.03]]){
        const q={...plan.prm,aim:flat+(off*flip+d)*D,speed:speed*f,elev:0,tipX:0,tipY:0};
        const sim=a.simulateShot(S.balls,q,{dt:h.DT,maxT:22,pathMode:'none'});
        const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
        if(!sim.stopped||o.adverse||o.foul||o.first!==3)bad++;
        else if(o.ownGoals.includes(3)&&o.continuation){
         hit++;
         const rails=sim.events.filter(e=>e.id===3&&e.feature==='cushion');
         if(rails.length===1&&rails[0].rail===(flip===1?'+y':'-y')&&sim.events.some(e=>e.id===3&&e.type==='pocket'&&e.pocketKey===(flip===1?'tr':'br')))exact++;
        }
        if(!hit)break;
       }
       if(hit>=1)table.push([speed,off,hit,exact,bad]);
      }
     }
     return {table,first:plan.targetId};
    }''',[flip,dx,dy])
    print("RES",case,flip,r,flush=True)
    assert not errors and r['table'] and r['first'] in (3,4)
    b.close()
  print('PASS',ver,flush=True)
