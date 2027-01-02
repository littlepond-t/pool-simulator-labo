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
  ver,group=group.split('_')
  rate=4 if group=='slow' else 1
  for case in {'finish':['low','high','swap','both'],'slow':['low','both'],'exclude':['official','early','level','split']}[group]:
   dx=0
   dy=0
   for flip in (1,-1):
    errors=[]
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.396-preview.html' if ver=='base' else ver+'.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":rate})
    r=p.evaluate('''async ([flip,dx,dy,name,extra])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=['swap','both'].includes(name)?1:0,rev=['both','high'].includes(name),cap=4;
     const pair=(x,y)=>turn===0?[x,y]:[y,x],go=(i)=>rev&&i!==0&&i!==8?(i<8?i+8:i-8):i;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:name==='official'?'official':'osaka',fujiyamaHalf:name==='early'?1:2,fujiyamaStarter:1-turn,fujiyamaHalfScores:[name==='early'?[0,0]:(name==='level'?pair(2,4):(name==='split'?pair(1,4):pair(3,4))),null],fujiyamaSides:pair(rev?'low':'high',rev?'high':'low'),points:pair(3,2),fujiyamaHandicap:pair(4,4),fujiyamaEightLocked:true,rackOver:false,shotNo:32,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.pivot=.2;S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0,-1.104306,.325323],[8,0,0],[1,-1.1942,.2588],[4,-1.22,-.0548],[5,-1.241425,-.3175],[6,-1.1394,-.1041],[7,-1.1872,-.5954],[9,-1.2322,-.1468],[10,.4696,-.4556],[12,.8387,.5955],[15,-1.0548,-.1245]].map(([i,x,y])=>a.makeBall(go(i),rev?-x:x,flip*y));
     const ball=S.balls.find(x=>x.id===go(12));
     ball.p[1]+=dy*flip;
     a.ENV.shaftKey=M.aiShafts[turn];const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
     Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+3872,startedAt:start,maxMs:3872});
     const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
     if(!plan)return {empty:true};
     const audit=a.tournamentFinalPlanAudit(plan,S.balls,turn);
     const sim=a.simulateShot(S.balls,plan.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
     const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
     const clean=sim.stopped&&!o.adverse&&!o.foul&&o.first===plan.targetId;
     const z=plan.aggregatePath;
     const contacts=sim.events.filter(e=>e.type==='ball').map(e=>[e.a,e.b]);
     const rail=sim.events.find(e=>e.id===go(12)&&e.feature==='cushion');
     const checked=!!z&&z.id===go(15)&&z.rows?.length===13&&!z.straight;
     const route=contacts[0]?.includes(go(15))&&o.ownGoals[0]===go(15)&&contacts.some(v=>v.includes(go(7))&&v.includes(go(15)))&&sim.events.some(e=>e.type==="cushion"&&e.id===go(15)&&e.feature==="cushion");
     const details={samples:window.__fujiyamaCooperativeTrace?.aggregateDirect,ok:audit.ok,checked,route,clean,kind:plan.kind,first:o.first,active:ids.includes(o.first),flat:!!z,win:!!plan.winningShot,bad:!!(o.adverse||o.foul),hits:z?.rows?.length||0,ms:Math.round(performance.now()-start)};
     const objective=sim.stopped&&!o.adverse&&!o.foul&&o.ownGoals.length>0;
     let mode=S.mode;
     Object.defineProperty(S,'mode',{configurable:true,get(){return mode},set(v){
      if(v==='running'&&mode!==v){
       const expected='他球かクッションを使う';
       const msg=document.querySelector('#advMsg').textContent;
       window.observed=[M.aiDecision?.includes(expected),msg.includes(expected),msg.includes('撞き誤差の許容幅は未確認'),M.lastActual?.speed];
      }mode=v;
     }});
     if(['low','high','swap','both'].includes(name))await a.executeAIPlan(plan,token,false,turn);
     return {...details,objective};
    }''',[flip,dx,dy,case,True])
    assert not errors and r.get('ok') and not r['bad'] and r['active']
    if r['flat']:assert r['hits']==13
    print('PLAN',ver,case,flip,r,flush=True)
    if group=='exclude':
     assert not r['flat']
     
    else:
     p.wait_for_function('window.__api.MATCH.shotNo>=33||window.__api.MATCH.rackOver',timeout=45000)
     state=p.evaluate('()=>{const {S:s,MATCH:m}=window.__api;return [m.rackOver,m.fujiyamaHalfScores,!!s.rules.won,!!s.rules.lost]}')
     msg=p.evaluate('window.observed')
     print('CHECK',case,flip,msg,flush=True)
     print('RES',case,flip,state,flush=True)
     swap=case in ['swap','both']
     if ver=='candidate':
      assert r['clean'] and r['objective'] and r['route'] and r['first']==(7 if case in ['high','both'] else 15) and r['checked'] and r['win'] and r['hits']==13 and not errors
      assert msg and msg[:3]==[True,True,False]
      assert state==[True,[[4,3] if swap else [3,4],[2,4] if swap else [4,2]],not swap,swap]
     else:assert not r['checked']
    b.close()
print('PASS',ver,group)
