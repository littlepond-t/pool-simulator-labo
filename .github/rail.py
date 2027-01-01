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
  ver=group.split('_')[0]
  rate=4 if group=='slow' else 1
  for case in ['low','both']:
   dx=0 if False else .001
   dy=0
   for flip in (-1,):
    errors=[]
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
    p=b.new_page(**opts)
    p.add_init_script('window.__auditTimeScale=10;')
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
     let mode=S.mode,n=M.shotNo;
     const a0=document.querySelector('#shotReviewDecision'),box=window.measure102=()=>{let e=[...document.querySelectorAll('#app canvas')].sort((a,b)=>b.clientWidth*b.clientHeight-a.clientWidth*a.clientHeight)[0];return e&&[e.getBoundingClientRect().x,e.getBoundingClientRect().y,e.getBoundingClientRect().width,e.getBoundingClientRect().height]};
     window.hitLog={renderer:document.body.dataset.renderer,box:box(),start:M.shotNo,cush:a.ENV.cushE};
     Object.defineProperty(S,'mode',{configurable:true,get(){return mode},set(v){
      if(v==='running'&&mode!=='running'&&!window.hitLog.plan){
       const plan=M.aiPlan,z=plan?.reducedBank556;
       const tr=window.__fujiyamaCooperativeTrace;
       Object.assign(window.hitLog,{time:Math.round(performance.now()-tr.started),marks:tr.marks,attempts:tr.reducedBank556?.probes?.filter(x=>x.flatRead).map(x=>[x.id,x.offset,x.samples.length]),atRun:box(),plan:!!plan,target:plan?.targetId,bank:!!z?.flatRead,offset:z?.offset,hits:z?.samples?.filter(x=>x.score&&x.matched).length,
        same:!!plan&&['aim','speed'].every(k=>Math.abs(plan.prm[k]-M.lastActual?.[k])<1e-7),shaft:a.ENV.shaftKey,read:M.aiDecision?.slice(0,65)});
      }mode=v;
     }});
     Object.defineProperty(M,'shotNo',{configurable:true,get(){return n},set(v){
      if(v===n+1&&n===32){
       const e=S.runEvents.find(t=>t.type==='ball'&&(t.a===0||t.b===0));
       Object.assign(window.hitLog,{first:e?.a||e?.b,goals:S.runEvents.filter(t=>t.type==='pocket').map(t=>t.id),rails:S.runEvents.filter(t=>t.id===go(3)&&t.feature==='cushion').map(t=>t.rail)});
      }n=v;
     }});
     M.aiBusy=false;a.scheduleAI(0);
    }''',[flip,dx,dy,case])
    p.wait_for_function('window.__api.MATCH.shotNo>32',timeout=55000)
    state=p.evaluate("""()=>{let m=window.__api.MATCH,s=window.__api.S;return {...hitLog,finish:window.measure102(),won:!!s.rules.won,lost:!!s.rules.lost,end:m.rackOver,pts:m.fujiyamaHalfScores}}""")
    print("RESULT",json.dumps(state,ensure_ascii=False),flush=True)
    assert not errors and state['plan'] and state['same'] and state['first']==state['target']
    assert state['renderer']=='webgl' and state['box'][2]>200 and state['box']==state['atRun']==state['finish']
    if ver=='candidate':
     i=3 if case=='low' else 11
     assert state['bank'] and state['hits']==13 and state['first']==i and i in state['goals'] and state['rails']==(['+y'] if flip==1 else ['-y'])
     assert state['end'] and state['won']==(case=='both') and state['lost']==(case=='low') and '試算13/13' in state['read']
    b.close()
  print("PASS",ver,profile)
