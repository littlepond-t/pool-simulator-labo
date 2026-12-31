import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.377-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.377-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)

  for ver in (376,377):
   src=pathlib.Path(f'REAL_POOL_SIMULATOR_0.3.{ver}-preview.html').read_text()
   hook='window.__api = { adjust40:'
   assert src.count(hook)==1
   path=pathlib.Path('readout-test.html')
   path.write_text(src.replace(hook,'window.__api = { aiPoolDecisionReadout,coachChoiceLine,adjust40:'))
   p.goto(path.resolve().as_uri(),wait_until='domcontentloaded')
   p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
   if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
   p.locator('#gameSelect').select_option('fujiyama',force=True)
   for flip in (1,-1):
    for sm in (0,1):
     r=p.evaluate('''([flip,sm])=>{
      const a=window.__api,M=a.MATCH,S=a.S,turn=0;
      Object.assign(M,{turn,raceTo:2,mode:'match',fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:1,fujiyamaHalfScores:[[3,4],null],fujiyamaSides:['high','low'],points:[2,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,rackOver:false,shotNo:20,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
      S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
      const balls=sm?[[0,-1.23829,-.002363],[8,0,0],[4,-1.179706,-.070507],[5,-.890579,-.404081],[6,-.951746,-.605295],[7,-.253468,-.504079],[10,1.224413,-.619942],[11,.669705,-.054216],[12,1.222257,.104656],[13,1.241011,-.558458]]:[[0,.041891,.124671],[8,.207974,-.039863],[1,-1.210213,.378909],[2,-.98367,.590052],[3,-1.112775,.548064],[5,-1.170264,.205052],[6,-1.021299,.476709],[7,1.023642,-.063333],[9,.680469,.315725],[11,.602957,-.390271],[12,1.241425,0],[13,1.241425,-.3175],[14,.9525,-.606425]];
      M.points=sm?[3,3]:[2,1];M.fujiyamaHalfScores=[sm?[4,3]:[4,2],null];
      S.balls=balls.map(([i,x,y])=>a.makeBall(i,x,y*flip));
      const prm={speed:sm?2.99123:2.3538893,aim:(sm?-.0189693:-.869761)*flip,elev:0,tipX:0,tipY:sm?0:-.46,pivotLen:.2};
      const plan={kind:'fujiyama-eight',turn,targetId:8,prm,continuation:true,nextEightLocked:true};
      const before=JSON.stringify(S.balls),audit=a.tournamentFinalPlanAudit(plan,S.balls,turn);
      if(!audit.ok)return {fail:audit.reason};
      const out=audit.out;plan.returnChoices=out.returnChoices;
      const line=a.aiPoolDecisionReadout(plan,audit,turn),choice=a.coachChoiceLine(plan);
      const stale=a.aiPoolDecisionReadout({...plan,prm:{...prm,speed:2}},audit,turn);
      M.fujiyamaEightLocked=true;
      const lock=a.aiPoolDecisionReadout(plan,audit,turn);
      return {flip,sm,first:out.first,keep:out.continuation,locked:out.nextEightLocked,still:before===JSON.stringify(S.balls),line,choice,hidden:![stale,lock].some(t=>t.includes('8番復帰後'))}
     }''',[flip,sm])
     print(ver,r,errors,flush=True)
     assert not errors and r['first']==8 and r['keep'] and r['locked'] and r['still'] and r['hidden']
     if ver==376:assert '8番復帰後' not in r['line']
     elif sm:
      assert '8番復帰後の直線候補' in r['line'] and '入球は未確定' in r['line']
      assert ('11番→左下コーナー（カット約4°）' if flip==1 else '11番→左上コーナー（カット約4°）') in r['line']
     else:assert '8番復帰後は探索内に直線候補なし' in r['line']
  b.close()
  print(json.dumps(state,ensure_ascii=False))
