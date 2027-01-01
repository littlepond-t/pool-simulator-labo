import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.380-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.380-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)

  for ver in (379,380):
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
      Object.assign(M,{turn,raceTo:2,mode:'match',fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:1,fujiyamaHalfScores:[[4,3],null],fujiyamaSides:['high','low'],points:[2,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:true,aiGrades:['god','god']});
      S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
      const balls=[[0,0.457284,-0.397157],[8,0,0],[2,-0.773308,-0.59155],[4,-1.241425,0],[6,-0.916968,-0.603942],[7,0.800162,0.458684],[10,0.9525,0.606425],[11,1.03361,0.521927],[12,1.241425,0],[13,1.240056,-0.335395],[15,0.273624,0.329067]];
      S.balls=balls.map(([i,x,y])=>a.makeBall(i,x,y*flip));
      const prm={speed:1.65,aim:(sm?1.840935:1.796063)*flip,elev:0,tipX:(sm?.26:-.26)*flip,tipY:.18,pivotLen:.2};
      const plan={kind:sm?'fujiyama-safety':'fujiyama-position',turn,targetId:15,prm,continuation:false,phase:{opponentOnHill:true},replyLaneRisk:0};
      const before=JSON.stringify(S.balls),audit=a.tournamentFinalPlanAudit(plan,S.balls,turn);
      if(!audit.ok)return {fail:audit.reason};
      plan.plannedFinal=audit.out.final;
      const line=a.aiPoolDecisionReadout(plan,audit,turn),choice=a.coachChoiceLine(plan);
      const stale=a.aiPoolDecisionReadout({...plan,prm:{...prm,speed:2}},audit,turn);
      return {flip,sm,first:audit.out.first,keep:audit.out.continuation,still:before===JSON.stringify(S.balls),line,choice,hidden:!stale.includes('キスの可能性')}
     }''',[flip,sm])
     print(ver,r,errors,flush=True)
     assert not errors and r['first']==15 and not r['keep'] and r['still'] and r['hidden']
     for txt in [r['line'],r['choice']]:
      assert ('キスの可能性' in txt)==(ver==380 and not sm)
      if ver==380 and not sm:assert all(k in txt for k in ['7番','11番','得点未確認'])
  b.close()
  print(json.dumps(state,ensure_ascii=False))
