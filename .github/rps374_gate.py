import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.374-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.374-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)
  for ver,flip,locked in [(373,1,False),(374,1,False),(374,-1,False),(374,1,True)]:
   p.goto(pathlib.Path(f'REAL_POOL_SIMULATOR_0.3.{ver}-preview.html').resolve().as_uri(),wait_until='domcontentloaded')
   p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
   if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
   p.locator('#gameSelect').select_option('fujiyama',force=True)
   r=p.evaluate("""async ([flip,locked])=>{
    const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=1;
    Object.assign(M,{turn,raceTo:2,mode:'match',fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[3,4],null],fujiyamaSides:['high','low'],points:[1,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:locked,rackOver:false,shotNo:32,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
    S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
    S.balls=[[0,.5293,-.4132],[8,0,0],[1,.83,.198],[2,-.95,.606],[3,-1.226,.171],[5,.795,.6036],[9,.806,.284],[11,.603,-.39],[12,.786,-.496],[13,.738,.178],[14,.99,-.308],[15,.342,-.361]].map(([i,x,y])=>a.makeBall(i,x,y*flip));
    const start=performance.now(),maxMs=4400,deadline=start+maxMs;
    C.token++;M.aiToken=C.token;Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline,startedAt:start,maxMs});
    const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token:C.token,deadline});
    if(!plan)return {empty:true};
    const play=(balls,prm,ids)=>{
      const sim=a.simulateShot(balls,prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
      if(!sim.stopped)throw Error("unsettled");
      return a.fujiyamaShotOutcome(balls,sim,turn,ids);
    };
    const ids=a.fujiyamaPlanningLegalIds(S.balls,turn);
    const o=play(S.balls,plan.prm,ids),proof=plan.eightPosition95;
    const result={flip,locked,first:o.first,legal:ids.includes(o.first),foul:o.foul,keep:o.continuation,lock:o.nextEightLocked,proof:!!proof,kind:plan.kind,speed:plan.prm.speed,ms:performance.now()-start};
    if(proof&&plan.nextGoalPlan?.prm){
      M.fujiyamaEightLocked=true;
      const after=o.normalized,legal=a.fujiyamaPlanningLegalIds(after,turn);
      const q=play(after,plan.nextGoalPlan.prm,legal);
      Object.assign(result,{joint:proof.jointFirstTrials.length,chain:proof.chainSuccesses,next:q.first,goals:q.ownGoals,ok:!legal.includes(8)&&!q.adverse&&!q.foul&&q.first===plan.nextGoalId&&q.ownGoals.includes(plan.nextGoalId)});
    }
    return result;
   }""",[flip,locked])
   print(ver,r,errors,flush=True);assert not errors and r['legal'] and not r['foul']
   if locked:assert r['first']!=8
   if ver==374 and not locked:assert r['first']==8 and r['keep'] and r['lock'] and r['proof'] and r['joint']==11 and r['chain']>=4 and r['ok'] and r['next']==5
  b.close()
  print(json.dumps(state,ensure_ascii=False))
