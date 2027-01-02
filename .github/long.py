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
  ver,group,variation=group.split('_')
  rate=4 if group=='slow' else 1
  for case in {'exclude':['level','open','official','early'],'finish':['low','high','swap','both'],'slow':['low','both']}[group]:
   dx=0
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
    r=p.evaluate('''async ([flip,dx,dy,name,extra])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=['swap','both'].includes(name)?0:1,rev=['both','high'].includes(name),cap=4;
     const pair=(x,y)=>turn===1?[x,y]:[y,x],go=(i)=>rev&&i!==0&&i!==8?(i<8?i+8:i-8):i;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:name==='official'?'official':'osaka',fujiyamaHalf:name==='early'?1:2,fujiyamaStarter:1-turn,fujiyamaHalfScores:[name==='early'?[0,0]:(extra?pair(2,6):pair(4,2)),null],fujiyamaSides:pair(rev?'low':'high',rev?'high':'low'),points:pair(1,3),fujiyamaHandicap:(extra?pair(7,6):pair(4,4)),fujiyamaEightLocked:name!=='open',rackOver:false,shotNo:32,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0, -0.65548, 0.065224], [8, 0, 0], [1, -0.635, 0.606425], [3, -0.393523, 0.471393], [4, -1.241425, 0], [6, -0.39483, -0.578722], [10, 0.856225, 0.557314], [11, -0.745174, 0.414795], [12, 1.241425, 0], [13, 1.241425, -0.3175], [14, 0.9525, -0.606425], [15, 0.397118, 0.58551]].map(([i,x,y])=>a.makeBall(go(i),rev?-x:x,flip*y));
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
     const checked=plan.prm.speed===3.9&&!!z?.flatRead&&z.samples.length===13&&z.samples.every(x=>x.matched&&x.score&&x.first===go(3));
     const rails=sim.events.filter(e=>e.id===go(3)&&e.feature==='cushion').map(e=>e.rail);
     const pk=sim.events.find(e=>e.id===go(3)&&e.type==='pocket')?.pocketKey;
     const route=rails.length===1&&rails[0]===(flip===1?'+y':'-y')&&pk===(rev?(flip===1?'tl':'bl'):(flip===1?'tr':'br'));
     const trim=z?.flatRead&&Math.abs(z.offset)>.0001&&plan.selectionReason.includes('微調整');
     const details={offset:z?.offset,adjusted:plan.selectionReason?.includes('微調整'),route,trim,ok:audit.ok,clean,checked,first:o.first,kind:plan.kind,locked:!ids.includes(8),active:ids.includes(o.first),scored:o.ownGoals.includes(go(3))};
     details.flat=!!z?.flatRead;details.ms=Math.round(performance.now()-start);
     details.win=!!plan.winningShot;
     details.bad=o.adverse||!!o.foul;
     details.hits=z?.samples?.filter(p=>p.matched).length||0;
     details.input=M.fujiyamaRule;details.extra=window.__fujiyamaCooperativeTrace?.aggregateDirect?.trials||0;
     const objective=sim.stopped&&!o.adverse&&!o.foul&&o.ownGoals.length>0;
     let mode=S.mode;
     Object.defineProperty(S,'mode',{configurable:true,get(){return mode},set(v){
      if(v==='running'&&mode!==v){
       const expected=go(3)+'番の長クッションバンク。狙いと強さの13条件で同じ経路から得点。実際の成功率は未測定。';
       const msg=document.querySelector('#advMsg').textContent;
       window.observed=[M.aiDecision?.includes(expected),msg.includes(expected),msg.includes('撞き誤差の許容幅は未確認'),M.lastActual?.speed];
      }mode=v;
     }});
     if(['low','high','swap','both'].includes(name))await a.executeAIPlan(plan,token,false,turn);
     return {...details,objective};
    }''',[flip,dx,dy,case,variation=='aggregate'])
    assert not errors and r.get('ok') and not r['bad'] and r['active']
    if r['flat']:assert r['hits']==13
    print('PLAN',ver,case,flip,r,flush=True)
    if group=='exclude':
     assert not r['flat'] and r['locked']==(case!='open')
     if case in ['level','early']:assert not r['win']
    else:
     p.wait_for_function('window.__api.MATCH.shotNo>=33||window.__api.MATCH.rackOver',timeout=45000)
     state=p.evaluate('()=>{const {S:s,MATCH:m}=window.__api;return [m.rackOver,m.fujiyamaHalfScores,!!s.rules.won,!!s.rules.lost]}')
     msg=p.evaluate('window.observed')
     print('CHECK',case,flip,msg,flush=True)
     print('RES',case,flip,state,flush=True)
     first=11 if case in ['both','high'] else 3
     swap=case in ['swap','both']
     assert r['objective'] and r['route'] and r['first']==first and r['win'] and r['hits']==13 and not errors
     pre=[2,6] if variation=='aggregate' else [4,2]
     if ver=='candidate':assert msg and msg[:3]==[True,True,False]
     assert r['checked'] and state==[True,[pre[::-1] if swap else pre,[4,1] if swap else [1,4]],swap,not swap]
    b.close()
  print('PASS',ver,flush=True)
