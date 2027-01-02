import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('candidate.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.400-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)


  b.close()
  for ver in (391,):
   for flip in (1,-1):
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    p.add_init_script("window.__auditTimeScale=8;window.__BILLIARD_HEADLESS_AUDIT__=true;")
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('candidate.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    r=p.evaluate('''async flip=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=0;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:1,fujiyamaStarter:0,fujiyamaHalfScores:[null,null],fujiyamaSides:['low','high'],points:[1,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,rackOver:false,shotNo:12,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0, 1.160681174, -0.395609103], [8, 1.178568921, -0.604343848], [1, -0.425969519, 0.536265508], [3, -1.143831129, 0.381312943], [4, -1.241425, 0], [5, -1.241425, -0.3175], [6, 0.868706873, 0.482260687], [7, 0.360053755, 0.351658448], [11, 1.126901813, 0.591116224], [12, 1.241425, 0], [14, 1.107029721, -0.491835131], [15, 0.634503538, -0.604860411]].map(([i,x,y])=>a.makeBall(i,x,flip*y));
     const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
     Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+3872,startedAt:start,maxMs:3872});
     const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
     if(!plan)return {empty:true};
     const audit=a.tournamentFinalPlanAudit(plan,S.balls,turn);
     const sim=a.simulateShot(S.balls,plan.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
     const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
     const clean=sim.stopped&&!o.adverse&&!o.foul&&o.first===plan.targetId;
     const hit=o.events.some(e=>e.type==='ball'&&((e.a===0&&e.b===11)||(e.b===0&&e.a===11)));
     const keep=o.first===8&&o.nextEightLocked&&o.continuation&&o.eightPotted&&hit;
     const proof=plan.crossMouth;
     window.track=[];let count=M.shotNo;
     Object.defineProperty(M,'shotNo',{configurable:true,enumerable:true,get(){return count},set(v){
      if(v===count+1){
       const hits=S.runEvents.filter(e=>e.type==='ball'&&(e.a===0||e.b===0)).map(e=>e.a||e.b);
       const goals=S.runEvents.filter(e=>e.type==='pocket').map(e=>e.id);
       track.push([v,hits[0],hits.includes(11),goals]);
      }
      count=v
     }});
     await a.executeAIPlan(plan,token,false,turn);
     return {ok:audit.ok,clean,keep,proved:proof?.keep===9&&proof?.hits>=4&&proof?.reads===5&&proof?.blocker===11,kind:plan.kind};
    }''',flip)
    p.wait_for_function("window.__api.S.mode==='running'",timeout=30000)
    print('CHECK',ver,flip,r.get('first'),r.get('keep'),r.get('checked'),flush=True)
    assert not errors and r.get('ok') and r['clean']
    if ver==391:assert r['keep'] and r['proved'] and r['kind']=='fujiyama-eight'
    else:assert not r['keep']
    p.wait_for_function("()=>window.__api.MATCH.shotNo>=13 && window.__api.S.mode==='idle'",timeout=60000)
    nextState=p.evaluate("""()=>{const {MATCH:m,S:s}=window.__api,ball=s.balls.find(b=>b.id===8),block=s.balls.find(b=>b.id===11);return {
    locked:m.fujiyamaEightLocked,turn:m.turn,returned:!!ball&&!ball.pocketed&&!ball.off&&Math.hypot(...ball.p.slice(0,2))<.001,clear:!!block&&Math.hypot(block.p[0]-1.126901813,Math.abs(block.p[1])-.591116224)>.05715}}""")
    print('CHECK',flip,nextState,flush=True)
    assert nextState==dict(locked=True,turn=0,returned=True,clear=True) and not errors
    p.wait_for_function("()=>{const m=window.__api.MATCH;return m.turn!==0||m.fujiyamaHalf!==1||m.shotNo>=15}",timeout=85000)
    state=p.evaluate("""()=>{const {MATCH:m,S:s}=window.__api;return {same:m.turn===0&&m.fujiyamaHalf===1,pts:m.points,count:m.shotNo,goals:s.balls.filter(b=>[6,7].includes(b.id)&&b.pocketed&&!b.off).map(b=>b.id)}}""")
    order=p.evaluate("window.track")
    print('RES',flip,state,order,flush=True)
    assert len(order)==3 and order[0][1:3]==[8,True] and 8 in order[0][3]
    assert sorted(i for e in order[1:] for i in e[3] if i in [6,7])==[6,7]
    assert not errors and state['same'] and state['pts']==[3,3] and sorted(state['goals'])==[6,7]
    b.close()
  print('PASS',profile,flush=True)
