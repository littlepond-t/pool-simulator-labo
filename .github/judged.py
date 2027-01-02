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
  for case in (['low']):
   dx=0
   dy=0
   for flip in (1,-1):
    errors=[]
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.399-preview.html' if ver=='base' else ver+'.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":rate})
    r=p.evaluate('''async ([flip,dx,dy,name,extra])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=['swap','both'].includes(name)?1:0,rev=['both','high'].includes(name),cap=4;
     const pair=(x,y)=>turn===0?[x,y]:[y,x],go=(i)=>rev&&i!==0&&i!==8?(i<8?i+8:i-8):i;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:false,fujiyamaRule:'osaka',fujiyamaHalf:1,fujiyamaStarter:turn,fujiyamaHalfScores:[null,null],fujiyamaSides:pair(rev?'high':'low',rev?'low':'high'),points:pair(3,2),fujiyamaHandicap:pair(4,4),fujiyamaEightLocked:true,rackOver:false,shotNo:32,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.pivot=.2;S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0,-1.263216,-.592892],[8,0,0],[1,-.8134,.2354],[3,-1.1166,.078],[4,-1.241425,0],[6,-.893,.0831],[9,.82,.3456],[10,.9525,.606425],[11,1.226,.4347],[14,1.2271,.0502],[15,-1.2325,.0668]].map(([i,x,y])=>a.makeBall(go(i),rev?-x:x,flip*y));



     M.matchActive=true;M.judgeGeneration=M.lastJudgeToken=32;
     const t=performance.now();let mode=S.mode;
     Object.defineProperty(S,'mode',{configurable:true,get(){return mode},set(x){
       if(x==='running'&&mode!=='running'&&!window.firstRun){
        window.firstRun={search:window.__fujiyamaCooperativeTrace?.farKick,elapsed:performance.now()-t,turn:M.turn,shot:M.shotNo,actual:M.lastActual,decision:M.aiDecision,comment:document.querySelector('#advMsg')?.textContent};
       }
       mode=x;
     }});
     a.scheduleAI(0);
     return [M.aiBusy, M.shotNo, M.turn];
    }''',[flip,dx,dy,case,True])
    print('START',r,flush=True)
    assert r==[True,32,0]
    try:
     p.wait_for_function('window.__api.MATCH.shotNo>=33',timeout=60000)
    finally:
     state=p.evaluate('''()=>{const a=window.__api,{S:s,MATCH:m}=a;return {first:window.firstRun,shot:m.shotNo,pts:m.points,half:m.fujiyamaHalf,turn:m.turn,bih:s.rules.ballInHand,paused:m.spectatorPaused,busy:m.aiBusy,trace:window.__fujiyamaCooperativeTrace?.farKick}}''')
     print('END',profile,flip,state,errors,flush=True)
    assert not errors and not state['paused'] and state['shot']==33 and state['pts']==[3,2] and state['turn']==1 and state['half']==1 and not state['bih']
    assert state['first'] and state['first']['turn']==0
    if ver=='candidate':
     trace=state['first'].get('search') or {}
     if trace.get('incumbent') in (3,4):
      assert trace['loss']['foul'] and trace['loss']['scale']in (.97,1.018) and 21 in trace['passes']
      assert state['first']['actual']['speed']==5.45 and '21入力' in str(state['first'])
     if state['first']['actual']['speed']==5.45:
      assert trace['newLane']==0 and trace['firmExposure']<11 and '得点線が残ると推定' in str(state['first'])
     assert abs(abs(state['first']['actual']['aim'])-3.9706240482870996)>1e-8
    p.wait_for_function('window.__api.MATCH.shotNo>=34',timeout=60000)
    print('REPLY',p.evaluate("()=>{const {S:s,MATCH:m}=window.__api;return [m.shotNo,m.lastJudgeToken,m.judgeGeneration,m.turn,m.points,m.spectatorPaused]}"),flush=True)
    assert not errors
    b.close()
