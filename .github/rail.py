import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  b.close()
  import sys,hashlib
  import random
  group=sys.argv[2]
  ver='candidate'
  rate=4 if group=='slow' else 1
  for case in ['low','both']:
   dx=0 if group=='half' else .001
   dy=0
   for flip in (-1,):
    errors=[]
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
    p=b.new_page(**opts)
    p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.394-preview.html' if ver=='base' else ver+'.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    p.evaluate("document.querySelector('#seedInput').value=865047")
    p.locator('#modeSeg [data-m="spectator"]').click()
    p.wait_for_function('window.__api.MATCH.mode==="spectator"')
    if not p.evaluate('window.__api.MATCH.spectatorPaused'):p.evaluate("document.getElementById('btnSpectatorPause').click()")
    p.wait_for_function('window.__api.MATCH.spectatorPaused && window.__api.S.mode==="idle"',timeout=30000)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":rate})
    r=p.evaluate('''async ([flip,dx,dy,name])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=['swap','both'].includes(name)?0:1,rev=['both','high'].includes(name),cap=6;
     const pair=(x,y)=>turn===1?[x,y]:[y,x],go=(i)=>rev&&i!==0&&i!==8?(i<8?i+8:i-8):i;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:name==='official'?'official':'osaka',fujiyamaHalf:name==='early'?1:2,fujiyamaStarter:1-turn,fujiyamaHalfScores:[name==='early'?[0,0]:pair(name==='level'?3:2,cap),null],fujiyamaSides:pair(rev?'low':'high',rev?'high':'low'),points:pair(1,3),fujiyamaHandicap:pair(7,cap),fujiyamaEightLocked:name!=='open',rackOver:false,shotNo:32,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     if(dx===0){M.fujiyamaHalfScores=[pair(4,2),null];M.fujiyamaHandicap=[4,4]}
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0, -0.65548, 0.065224], [8, 0, 0], [1, -0.635, 0.606425], [3, -0.392523, 0.471393], [4, -1.241425, 0], [6, -0.39483, -0.578722], [10, 0.856225, 0.557314], [11, -0.745174, 0.414795], [12, 1.241425, 0], [13, 1.241425, -0.3175], [14, 0.9525, -0.606425], [15, 0.397118, 0.58551]].map(([i,x,y])=>a.makeBall(go(i),rev?-x:x,flip*y));
     const ball=S.balls.find(x=>x.id===go(3));
     ball.p[0]+=rev?-dx:dx;ball.p[1]+=dy*flip;
     a.ENV.shaftKey=M.aiShafts[turn];const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
     Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+3872,startedAt:start,maxMs:3872});
     const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
     if(!plan)return {empty:true};
     const audit=a.tournamentFinalPlanAudit(plan,S.balls,turn);
     const sim=a.simulateShot(S.balls,plan.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
     const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
     const clean=sim.stopped&&!o.adverse&&!o.foul&&o.first===plan.targetId;
     const z=plan.reducedBank556;
     const checked=plan.prm.speed===4.0&&!!z?.flatRead&&z.samples.length===13&&z.samples.every(x=>x.matched&&x.score&&x.first===3);
     const rails=sim.events.filter(e=>e.id===go(3)&&e.feature==='cushion').map(e=>e.rail);
     const pk=sim.events.find(e=>e.id===go(3)&&e.type==='pocket')?.pocketKey;
     const route=rails.length===1&&rails[0]===(flip===1?'+y':'-y')&&pk===(rev?(flip===1?'tl':'bl'):(flip===1?'tr':'br'));
     const trim=z?.flatRead&&Math.abs(z.offset)>.0001&&plan.selectionReason.includes('微調整');
     const details={offset:z?.offset,adjusted:plan.selectionReason?.includes('微調整'),route,trim,ok:audit.ok,clean,checked,first:o.first,kind:plan.kind,locked:!ids.includes(8),active:ids.includes(o.first),scored:o.ownGoals.includes(go(3))};
     details.flat=!!z?.flatRead;details.ms=Math.round(performance.now()-start);
     details.win=!!plan.winningShot;
     details.bad=o.adverse||!!o.foul;
     details.hits=z?.samples?.filter(p=>p.matched).length||0;
     details.input=M.fujiyamaRule;
     const objective=sim.stopped&&!o.adverse&&!o.foul&&o.ownGoals.length>0;
     if(['low','high','swap','both'].includes(name))await a.executeAIPlan(plan,token,false,turn);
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
     
     return {offset:z?.offset,span:sweep.filter(x=>x===2).length,first:o.first,route,ok:audit.ok,good:clean&&objective,flat:!!z?.flatRead,hits:details.hits,extra:z?.wide351?.length,read:M.aiDecision?.slice(0,300),phase:S.mode};
    }''',[flip,dx,dy,case])
    assert p.evaluate('document.body.dataset.renderer')=='webgl'
    print('PLAN',json.dumps(r,ensure_ascii=False),flush=True)
    assert not errors and r['ok'] and r['good'] and r['route'] and r['flat'] and r['hits']==13
    p.wait_for_function("window.__api.MATCH.rackOver",timeout=35000)
    state=p.evaluate("""()=>{const {S:s,MATCH:m}=window.__api;return [m.fujiyamaHalfScores,!!s.rules.won,!!s.rules.lost,document.getElementById('shotReviewDecision')?.textContent?.slice(0,175)]}""")
    p.wait_for_timeout(350)
    box=p.evaluate("""()=>{
     const e=document.getElementById('shotReviewDecision'),b=e.getBoundingClientRect(),s=getComputedStyle(e);
     const i=e.textContent.indexOf('試算13/13'),r=document.createRange();
     r.setStart(e.firstChild,i);r.setEnd(e.firstChild,i+7);
     const g=r.getBoundingClientRect();
     let visible=e.checkVisibility({opacityProperty:true,visibilityProperty:true})&&g.width>0&&g.height>0&&g.top>=0&&g.bottom<=innerHeight&&g.left>=0&&g.right<=innerWidth;
     let l=0,t=0,h=innerHeight,w=innerWidth;
     for(let p=e;p;p=p.parentElement){let a=p.getBoundingClientRect(),c=getComputedStyle(p);
      if(c.overflowY!=='visible'){t=Math.max(t,a.top);h=Math.min(h,a.bottom)}
      if(c.overflowX!=='visible'){l=Math.max(l,a.left);w=Math.min(w,a.right)}
     }
     visible=visible&&g.top>=t&&g.bottom<=h&&g.left>=l&&g.right<=w;
     const top=document.elementFromPoint(g.left+g.width*.5,g.top+g.height*.5);
     return [document.body.classList.contains("v6-mode-spectator"),i,visible,!!top&&e.contains(top),...[b.x,b.y,b.width,b.height,g.top,g.bottom].map(Math.round),s.overflow,s.webkitLineClamp,top?.id]
    }""")
    print("BOX",json.dumps(box),flush=True)
    assert box[0] and box[2] and box[3],box
    print("RES",json.dumps(state,ensure_ascii=False),flush=True)
    assert state[1:3]==[case=='both',case=='low'] and not errors
    assert '試算13/13' in r['read'] and '試算13/13' in state[-1] and '未確認' not in r['read'] and not r.get('extra')
    assert '微調整' in r['read'] and r['span']==21 and abs(r['offset'])==.012
    b.close()
  print('PASS',ver,flush=True)
