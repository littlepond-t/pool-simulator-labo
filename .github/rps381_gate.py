import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.381-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.381-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)

  rows=[]
  rate=int(__import__("sys").argv[2]);p.context.new_cdp_session(p).send("Emulation.setCPUThrottlingRate",{"rate":rate})
  for ver in (380,381):
   src=pathlib.Path(f'REAL_POOL_SIMULATOR_0.3.{ver}-preview.html').read_text()
   hook='window.__api = { adjust40:'
   assert src.count(hook)==1
   path=pathlib.Path('readout-test.html')
   path.write_text(src)
   p.goto(path.resolve().as_uri(),wait_until='domcontentloaded')
   p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
   if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
   p.locator('#gameSelect').select_option('fujiyama',force=True)
   for flip in (1,-1):
    for sm in (1,):
     r=p.evaluate('''async ([flip,sm])=>{

      const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=0;
      Object.assign(M,{turn,raceTo:2,mode:'spectator',aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:1,fujiyamaHalfScores:[[4,3],null],fujiyamaSides:['high','low'],points:[2,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,rackOver:false,shotNo:71,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
      S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
      S.balls=[[0, 1.080735, -0.426933], [8, 1.199974, -0.485919], [2, -1.090028, 0.376037], [4, -1.241425, 0], [6, -1.229193, 0.47806], [7, 0.919067, 0.391613], [10, 1.139199, -0.43532], [11, 1.036152, -0.388949], [12, 1.241425, 0], [13, 1.240056, 0.335395], [15, 0.410183, 0.218124]].map(([i,x,y])=>a.makeBall(i,x,y*flip));
      const before=JSON.stringify(S.balls),ids=a.fujiyamaPlanningLegalIds(S.balls,turn);
      const start=performance.now(),token=++C.token;M.aiToken=token;
      Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+3872,startedAt:start,maxMs:3872});
      const [r]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
      const ms=Math.round(performance.now()-start);
      if(!r)return {flip,empty:true,ms};
      const audit=a.tournamentFinalPlanAudit(r,S.balls,turn);
      const e=r.earlyContactFloor388;
      let clean=0;
      for(const v of e?.samples||[]){
       const sim=a.simulateShot(S.balls,{...r.prm,aim:r.prm.aim+v.da*Math.PI/180,speed:r.prm.speed*v.sm},{dt:a.PH.DT,maxT:22,pathMode:'none'});
       const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
       if(sim.stopped&&!o.adverse&&!o.foul&&o.first===r.targetId&&!o.continuation&&a.fujiyamaPlanIntentMatches(r,o))clean++;
      }
      return {flip,ms,kind:r.kind,still:before===JSON.stringify(S.balls),audit:audit.ok,chosen:!!e,first:r.targetId,clean};
     }''',[flip,sm])
     print(rate,ver,r,errors,flush=True);rows.append(r)
     assert not errors
     if rate==1:assert r.get('still') and r['audit'] and r['first']==11 and r['kind']=='fujiyama-position' and not r['chosen']
     if rate>1 and ver==381:assert r.get('still') and r['audit'] and r['first'] in (10,11) and r['clean']==9 and r['ms']<8000
  if rate>1: assert any(x.get('empty') for x in rows[:2]),rows
  b.close()
  print(json.dumps(state,ensure_ascii=False))
