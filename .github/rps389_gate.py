import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.389-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.389-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)


  b.close()
  for ver in (388,389):
   for flip in (1,-1):
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
    p=b.new_page(**opts)
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path(f'REAL_POOL_SIMULATOR_0.3.{ver}-preview.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    r=p.evaluate('''async flip=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=1;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:1,fujiyamaStarter:0,fujiyamaHalfScores:[null,null],fujiyamaSides:['low','high'],points:[1,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:true,rackOver:false,shotNo:18,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0, 0.3017632, 0.3828291], [8, 0, 0], [1, 0.9146625, 0.312186], [3, -0.7777655, 0.1828654], [4, -1.241425, 0], [5, -1.0759056, 0.0016523], [6, 0.8687069, 0.4822607], [7, -1.2319469, 0.5961198], [11, 1.1269018, 0.5911162], [12, 0.7950049, -0.596355], [14, 1.0821992, -0.5169402], [15, 0.854992, 0.6053047]].map(([i,x,y])=>a.makeBall(i,x,flip*y));
     const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
     Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+7800,startedAt:start,maxMs:7800});
     const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
     if(!plan)return {empty:true};
     const audit=a.tournamentFinalPlanAudit(plan,S.balls,turn);
     const grid=[[0,1],[-.08,1],[.08,1],[0,.97],[0,1.03]];
     const hits=grid.map(([da,sm])=>{
      const sim=a.simulateShot(S.balls,{...plan.prm,aim:plan.prm.aim+da*Math.PI/180,speed:plan.prm.speed*sm},{dt:a.PH.DT,maxT:22,pathMode:'none'});
      const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
      return sim.stopped&&!o.adverse&&o.first===14&&o.ownGoals.includes(14);
     });
     await a.executeAIPlan(plan,token,false,turn);
     return {vertical:plan.verticalBank,ok:audit.ok,hits,why:M.aiDecision,visible:document.getElementById('eventLog').textContent};
    }''',flip)
    p.wait_for_function("window.__api.S.mode==='running'",timeout=30000)
    r['launch']=p.locator('#advMsg').text_content()
    print(ver,flip,r,errors,flush=True)
    assert not errors and r.get('ok') and r.get('vertical') and r['hits']==[True,False,False,True,True]
    for msg in [r['why'],r['visible'],r['launch']]:
     if ver==388:assert '撞き誤差の許容幅は未確認' in msg
     else:assert all(x in msg for x in ['合法得点3/5','狙いだけ±0.08°で0/2','強さだけ±3%で2/2','同時変動は集計外']) and '撞き誤差の許容幅は未確認' not in msg
    b.close()
  print('PASS',profile,flush=True)
