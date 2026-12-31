import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.375-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.375-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)

  for ver in (374,375):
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
    for sm in (1,1.24):
     r=p.evaluate('''([flip,sm])=>{
      const a=window.__api,M=a.MATCH,S=a.S,turn=1;
      Object.assign(M,{turn,raceTo:2,mode:'match',fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:1,fujiyamaHalfScores:[[3,4],null],fujiyamaSides:['high','low'],points:[2,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,rackOver:false,shotNo:20,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
      S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
      S.balls=[[0,-.048068,.436036],[8,.015364,.048293],[2,-.773308,-.59155],[4,-1.241425,0],[6,-.951746,-.605295],[7,-.635,-.606425],[10,1.224413,-.619942],[11,1.241425,.3175],[12,1.241425,0],[13,1.240056,-.335395],[15,.273624,.329068]].map(([i,x,y])=>a.makeBall(i,x,y*flip));
      const prm={speed:3.31*sm,aim:-1.53515*flip,elev:0,tipX:0,tipY:.22,pivotLen:.2};
      const plan={kind:'fujiyama-pass-reset',turn,targetId:8,potId:10,prm,resetIds:[10],continuation:true,nextEightLocked:true};
      const before=JSON.stringify(S.balls),audit=a.tournamentFinalPlanAudit(plan,S.balls,turn);
      if(!audit.ok)return {fail:audit.reason};
      const out=audit.out;plan.returnChoices=out.returnChoices;
      const line=a.aiPoolDecisionReadout(plan,audit,turn),choice=a.coachChoiceLine(plan);
      const stale=a.aiPoolDecisionReadout({...plan,prm:{...prm,speed:2}},audit,turn);
      M.fujiyamaEightLocked=true;
      const lock=a.aiPoolDecisionReadout(plan,audit,turn);
      return {flip,sm,first:out.first,reset:out.opponentReturns,keep:out.continuation,locked:out.nextEightLocked,still:before===JSON.stringify(S.balls),line,choice,hidden:![lock,stale].some(x=>x.includes('復帰後の直線'))}
     }''',[flip,sm])
     print(ver,r,errors,flush=True)
     assert not errors and r['first']==8 and r['reset']==[10] and r['keep'] and r['locked'] and r['still'] and r['hidden']
     if ver==374:
      assert '復帰後の直線' not in r['line'] and ' / 継続' in r['choice']
     else:
      assert '復帰後の直線' in r['line'] and '10番→' in r['line'] and '8番が長クッション経由で10番に接触' in r['line']
      assert ('候補なし' if sm==1 else '7番（カット') in r['line'] and '続行時' in r['choice']
  b.close()
  print(json.dumps(state,ensure_ascii=False))
