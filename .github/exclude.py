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
  ver=group.split('_')[0]
  rate=4 if group=='slow' else 1
  for case in ['low']:
   dx=0 if group.endswith('center') else .0015
   dy=0
   for condition in ['locked','official','level','early']:
    shift=.0015
    dx=shift
    flip=-1 if profile=='mobile' else 1
    errors=[]
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.394-preview.html' if ver=='base' else ver+'.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    p.locator('#modeSeg [data-m="spectator"]').click()
    p.wait_for_function('window.__api.MATCH.mode==="spectator"')
    if not p.evaluate('window.__api.MATCH.spectatorPaused'):p.evaluate("document.getElementById('btnSpectatorPause').click()")
    p.wait_for_function('window.__api.MATCH.spectatorPaused && window.__api.S.mode==="idle"',timeout=30000)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":rate})
    r=p.evaluate('''async ([flip,dx,dy,name,condition])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=0,rev=['both','high'].includes(name),cap=6;
     const pair=(x,y)=>turn===1?[x,y]:[y,x],go=(i)=>rev&&i!==0&&i!==8?(i<8?i+8:i-8):i;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:name==='official'?'official':'osaka',fujiyamaHalf:name==='early'?1:2,fujiyamaStarter:1-turn,fujiyamaHalfScores:[name==='early'?[0,0]:pair(name==='level'?3:2,cap),null],fujiyamaSides:pair(rev?'low':'high',rev?'high':'low'),points:pair(1,3),fujiyamaHandicap:pair(7,cap),fujiyamaEightLocked:name!=='open',rackOver:false,shotNo:32,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     if(dx===0){M.fujiyamaHalfScores=[pair(4,2),null];M.fujiyamaHandicap=[4,4]}
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     Object.assign(M,{turn:0,fujiyamaHalf:1,fujiyamaStarter:0,fujiyamaHalfScores:[null,null],fujiyamaSides:['low','high'],points:[1,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,shotNo:12});
     S.balls=[[0, 1.160681174, -0.395609103], [8, 1.178568921, -0.604343848], [1, -0.425969519, 0.536265508], [3, -1.143831129, 0.381312943], [4, -1.241425, 0], [5, -1.241425, -0.3175], [6, 0.868706873, 0.482260687], [7, 0.360053755, 0.351658448], [11, 1.126901813, 0.591116224], [12, 1.241425, 0], [14, 1.107029721, -0.491835131], [15, 0.634503538, -0.604860411]].map(([i,x,y])=>a.makeBall(i,x,flip*y));

     S.balls.find(b=>b.id===11).p[0]+=dx;
     if(condition==='locked'){M.fujiyamaEightLocked=true;S.balls.find(x=>x.id===8).p=[0,0,a.PH.R]}
     if(condition==='official')M.fujiyamaRule='official';
     if(condition==='level')M.points=[3,3];
     if(condition==='early')M.points=[1,1];
     let n=12,mode=S.mode;window.traceAB=[];
     Object.defineProperty(S,'mode',{configurable:true,get(){return mode},set(v){
      if(v==='running'&&mode!=='running'&&n<15){
       const plan=M.aiPlan,tr=window.__fujiyamaCooperativeTrace?.crossMouth;
       traceAB.push({n,window:tr?.attempts.map(r=>[r.cut,r.speed,r.tipY,r.keep,r.goals]),choice:tr?.selected,compared:tr?.compared?.length,turn:M.turn,prm:!!plan,kind:plan?.kind,target:plan?.targetId,legal:S.rules.legalAtShot.includes(8),locked:M.fujiyamaEightLocked,pts:[...M.points],
       aligned:!!plan&&['speed','aim'].every(k=>Math.abs(plan.prm[k]-M.lastActual?.[k])<1e-7)});
      }
      mode=v
     }});
     Object.defineProperty(M,'shotNo',{configurable:true,get(){return n},set(v){
      if(v===n+1&&n<15&&traceAB.length){
       const hits=S.runEvents.filter(e=>e.type==='ball'&&(e.a===0||e.b===0)).map(e=>e.a||e.b);
       const ball=S.balls.find(b=>b.id===11);
       Object.assign(traceAB.at(-1),{first:hits[0],touch:hits.includes(11),displacement:Math.hypot(ball.p[0]-1.126901813-dx,ball.p[1]-flip*.591116224),goals:S.runEvents.filter(e=>e.type==='pocket').map(e=>e.id)});
      }n=v;
     }});
     M.aiBusy=false;a.scheduleAI(0)
    }''',[flip,dx,dy,case,condition])
    p.wait_for_function("()=>window.traceAB.length>=1 && !!traceAB[0].goals || window.__api.MATCH.rackOver",timeout=95000)
    result=p.evaluate("shift=>({shift,trace:traceAB,points:window.__api.MATCH.points,cush:window.__api.ENV.cushE})",shift)
    result['condition']=condition
    print("RESULT",json.dumps(result),flush=True)
    assert not errors and result["trace"] and all(x["aligned"] and (x.get("first")!=8 or (x["legal"] and not x["locked"])) for x in result["trace"])
    one=result['trace'][0]
    assert not one.get('choice') and not one.get('window')
    if condition=='locked':assert one['first']!=8 and not one['legal']
    b.close()
  print("PASS",profile,ver)
