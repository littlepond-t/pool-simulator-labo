import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.372-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.372-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)
  for ver in (371,372):
   p.goto(pathlib.Path(f'REAL_POOL_SIMULATOR_0.3.{ver}-preview.html').resolve().as_uri(),wait_until='domcontentloaded')
   p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
   if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
   p.locator('#gameSelect').select_option('fujiyama',force=True)
   case=p.evaluate("""()=>{
    const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,all=[];
    for(const pass of [true,false])for(const flip of [1,-1])for(const score of [3,2,1]){
     Object.assign(M,{turn:1,raceTo:2,mode:'match',fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[4,3],null],fujiyamaSides:['high','low'],points:[score===2?3:2,score===1?1:3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,rackOver:false,shotNo:20});
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn:1,broken:true,ballInHand:false};
     S.balls=[[0,.45,.225],[8,...(pass?[.7,.35]:[0,0])],[5,1,.5],[12,-.7,-.4]].map(([id,x,y])=>a.makeBall(id,x,y*flip));
     const prm={aim:flip*Math.atan(.5),speed:1.1,tipX:0,tipY:0,elev:0,pivotLen:.2};
     const sim=a.simulateShot(S.balls,prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
     const o=a.fujiyamaShotOutcome(S.balls,sim,1,a.fujiyamaPlanningLegalIds(S.balls,1));
     const r={kind:pass?'fujiyama-pass-goal':'fujiyama-score',turn:1,first:o.first,tid:o.first,targetId:o.first,potId:5,goalCount:1,goalIds:[5],prm,final:sim.final,pkN:'右下',continuation:true,robust:1,winProb:1,verifiedTrials:5,nextAttack:.55};
     Object.assign(C,{active:true,busy:false,forAI:false,ctx:{targetId:o.first},recs:[r],selected:0});
     const quick=document.getElementById('quickCoach');quick.innerHTML='<button data-qc="0">test</button>';quick.querySelector('button').click();
     const msg=quick.querySelector('.qcLead')?.textContent;
     quick.querySelector('[data-qc-detail]')?.click();const line=document.getElementById('coachPickerGrid').textContent;
     all.push({pass,flip,score,msg,line,first:o.first,goals:o.ownGoals,foul:o.foulReasons,stop:sim.stopped})
    }return all
   }""")
   assert len(case)==12 and not errors,errors
   for r in case:
    print(ver,r,flush=True)
    assert r['stop'] and r['first']==(8 if r['pass'] else 5) and r['goals']==[5] and not r['foul']
    if ver==372 and r['score']>1:
     for s in [r['msg'],r['line']]:
      assert ('6-7）・試合終了' if r['score']==3 else '7-7）・合計同点、BSへ') in s and not any(w in s for w in ['次打評価','手番を継続','次打は自球'])
    else:
     assert '次打評価' in r['line'] and '試合終了' not in r['msg']
  b.close()
  print(json.dumps(state,ensure_ascii=False))
