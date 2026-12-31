import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.376-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.376-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)

  for ver in (375,376):
   src=pathlib.Path(f'REAL_POOL_SIMULATOR_0.3.{ver}-preview.html').read_text()
   hook='window.__api = { adjust40:'
   assert src.count(hook)==1
   path=pathlib.Path('readout-test.html')
   path.write_text(src.replace(hook,'window.__api = { fujiyamaEarlyContactFloor388,adjust40:'))
   p.goto(path.resolve().as_uri(),wait_until='domcontentloaded')
   p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
   if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
   p.locator('#gameSelect').select_option('fujiyama',force=True)
   for flip in (1,-1):
    for sm in (1,):
     r=p.evaluate('''async ([flip,sm])=>{

      const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=0;
      Object.assign(M,{turn,raceTo:2,mode:'match',fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:1,fujiyamaHalfScores:[[4,2],null],fujiyamaSides:['high','low'],points:[1,2],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,rackOver:false,shotNo:50,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
      S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
      S.balls=[[0,.37054981,-.59694160],[8,0,0],[3,-.821576,.574783],[4,-1.003128,.512280],[5,-1.079373,-.503395],[6,.597079,-.195382],[7,1.246986,.609091],[9,-1.001186,.591088],[10,-.376151,-.430590],[11,.33992180,-.54854690],[12,.572697,-.533399],[13,.824731,-.535786],[14,.951370,-.605864]].map(([i,x,y])=>a.makeBall(i,x,y*flip));
      const before=JSON.stringify(S.balls),ids=a.fujiyamaPlanningLegalIds(S.balls,turn);
      const start=performance.now(),token=++C.token;M.aiToken=token;
      Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+3872,startedAt:start,maxMs:3872});
      const trace={},alive=()=>token===C.token;
      const r=await a.fujiyamaEarlyContactFloor388(S.balls,turn,ids,token,start+2400,alive,trace,true);
      if(!r)return {flip,empty:true,trace};
      const audit=a.tournamentFinalPlanAudit(r,S.balls,turn);
      const proof=r.earlyContactFloor388.samples;
      let clean=0;
      for(const x of proof){
       const p={...r.prm,aim:r.prm.aim+x.da*Math.PI/180,speed:r.prm.speed*x.sm};
       const sim=a.simulateShot(S.balls,p,{dt:a.PH.DT,maxT:22,pathMode:'none'});
       const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
       if(sim.stopped&&o.first===11&&!o.foul&&!o.adverse&&o.A.railAfter&&a.fujiyamaPlanIntentMatches(r,o))clean++;
      }
      const denied=await a.fujiyamaEarlyContactFloor388(S.balls,turn,ids,token,performance.now()+300,()=>false,{},true);
      C.deadline=performance.now()+3872;C.startedAt=performance.now();
      const [picked]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
      const check=picked?a.tournamentFinalPlanAudit(picked,S.balls,turn):null;
      return {flip,empty:false,clean,still:before===JSON.stringify(S.balls),cancel:!denied,audit:audit.ok,actual:picked?.targetId,actualOk:!!check?.ok&&!check.out?.foul,used:!!picked?.nearRail376};
     }''',[flip,sm])
     print(ver,r,errors,flush=True)
     assert not errors
     if ver==375:assert r['empty']
     else:assert not r['empty'] and r['clean']==9 and r['still'] and r['cancel'] and r['audit'] and r['actualOk']
  b.close()
  print(json.dumps(state,ensure_ascii=False))
