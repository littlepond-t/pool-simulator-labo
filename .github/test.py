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
  for case in (['low','high'] if group=='finish' and ver=='candidate' else ['low']):
   dx=0
   dy=0
   for flip in (1,-1):
    errors=[]
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.397-preview.html' if ver=='base' else ver+'.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":rate})
    r=p.evaluate('''async ([flip,dx,dy,name,extra])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=['swap','both'].includes(name)?1:0,rev=['both','high'].includes(name),cap=4;
     const pair=(x,y)=>turn===0?[x,y]:[y,x],go=(i)=>rev&&i!==0&&i!==8?(i<8?i+8:i-8):i;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:1,fujiyamaStarter:turn,fujiyamaHalfScores:[null,null],fujiyamaSides:pair(rev?'high':'low',rev?'low':'high'),points:pair(3,2),fujiyamaHandicap:pair(4,4),fujiyamaEightLocked:true,rackOver:false,shotNo:32,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.pivot=.2;S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0,-1.263216,-.592892],[8,0,0],[1,-.8134,.2354],[3,-1.1166,.078],[4,-1.241425,0],[6,-.893,.0831],[9,.82,.3456],[10,.9525,.606425],[11,1.226,.4347],[14,1.2271,.0502],[15,-1.2325,.0668]].map(([i,x,y])=>a.makeBall(go(i),rev?-x:x,flip*y));


     a.ENV.shaftKey=M.aiShafts[turn];const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
     Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+3872,startedAt:start,maxMs:3872});
     const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
     if(!plan)return {empty:true};
     const audit=a.tournamentFinalPlanAudit(plan,S.balls,turn);
     const sim=a.simulateShot(S.balls,plan.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
     const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
     const clean=sim.stopped&&!o.adverse&&!o.foul&&o.first===plan.targetId;
     const details={ok:audit.ok,active:ids.includes(o.first),clean,first:o.first,kind:plan.kind,hits:plan.jumpRailEscape223?.passed,gear:plan.prm.kit39,rail:sim.events.find(e=>e.id===0&&e.type==='cushion')?.rail,ms:performance.now()-start};
     const objective=clean&&!o.ownGoals.length&&!o.opponentScores.length;
     let mode=S.mode;
     Object.defineProperty(S,'mode',{configurable:true,get(){return mode},set(v){
      if(v==='running'&&mode!==v){
       const expected='反対側の短クッション';
       const msg=document.querySelector('#advMsg').textContent;
       window.observed=[M.aiDecision?.includes(expected),msg.includes(expected),msg.includes('撞き誤差の許容幅は未確認'),M.lastActual?.speed];
      }mode=v;
     }});
     if(['low','high','swap','both'].includes(name))await a.executeAIPlan(plan,token,false,turn);
     return {...details,objective};
    }''',[flip,dx,dy,case,True])
    print('PLAN',ver,case,flip,r,flush=True)
    assert not errors
    if ver=='base':
     assert r.get('empty')
    else:
     assert r['ok'] and r['active'] and r['objective']
     if r.get('hits') in (13,21):assert r['first']==(14 if case=='high' else 6) and r['gear']=='play' and r['rail']==('-x' if case=='high' else '+x')
     else:assert group=='finish' and r['kind']=='fujiyama-safety' and r['rail']=='jaw'
     p.wait_for_function('window.__api.MATCH.shotNo>=33',timeout=45000)
     state=p.evaluate('()=>{const {S:s,MATCH:m}=window.__api;return [m.rackOver,m.points,m.turn,!!s.rules.ballInHand,m.shotNo,m.fujiyamaHalf]}')
     msg=p.evaluate('window.observed')
     print('RES',case,flip,state,msg,flush=True)
     assert state==[False,[3,2],1,False,33,1] and not errors
     if r.get('hits') in (13,21):assert msg and msg[0] and msg[1]
    b.close()
print('PASS',ver,group)
