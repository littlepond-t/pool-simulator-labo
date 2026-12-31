import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.379-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.379-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)

  rows=[]
  for ver in (378,379):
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
    for sm in (1,0):
     r=p.evaluate('''async ([flip,sm])=>{

      const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=0;
      Object.assign(M,{turn,raceTo:2,mode:'spectator',aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:1,fujiyamaHalfScores:[[1,4],null],fujiyamaSides:['high','low'],points:[3,1],fujiyamaHandicap:[4,4],fujiyamaEightLocked:true,rackOver:false,shotNo:49,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
      S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
      S.balls=[[0, 0.177355, -0.352295], [8, 0, 0], [1, -1.142708, 0.516452], [2, -1.190094, 0.419665], [4, -1.241425, 0], [5, -1.173064, -0.233567], [6, -0.922331, -0.464382], [7, -0.659889, 0.279177], [11, 1.241425, 0.3175], [12, 1.241425, 0], [13, 1.207145, -0.24674], [15, 0.635, -0.606425]].filter(b=>sm||b[0]!==2).map(([i,x,y])=>a.makeBall(i,x,y*flip));
      const before=JSON.stringify(S.balls),ids=a.fujiyamaPlanningLegalIds(S.balls,turn);
      const start=performance.now(),token=++C.token;M.aiToken=token;
      Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+3872,startedAt:start,maxMs:3872});
      const [r]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
      const ms=Math.round(performance.now()-start);
      if(!r)return {flip,empty:true,ms};
      const audit=a.tournamentFinalPlanAudit(r,S.balls,turn);
      const e=r.shortReturn597;
      const initial={flip,sm,ms,kind:r.kind,still:before===JSON.stringify(S.balls),audit:audit.ok,chosen:!!e,first:r.targetId,pot:r.potId,ids};
      if(!e){
       let oldGoals=0,fouls=0,matchIntent=0;
       for(const [da,sm] of [[0,1],[-.025,.99],[.025,.99],[-.025,1.01],[.025,1.01],[-.08,1],[.08,1],[0,.97],[0,1.03],[-.08,.97],[.08,.97],[-.08,1.03],[.08,1.03],[-.12,1],[.12,1],[0,.96],[0,1.04]]){
        const sim=a.simulateShot(S.balls,{...r.prm,aim:r.prm.aim+da*Math.PI/180,speed:r.prm.speed*sm},{dt:a.PH.DT,maxT:22,pathMode:'none'});
        const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
        if(!sim.stopped)throw Error('unstopped');
        if(o.foul)fouls++;
        if(o.ownGoals.length&&!o.adverse&&!o.foul)oldGoals++;
        if(a.fujiyamaPlanIntentMatches(r,o))matchIntent++;
       }
       return {...initial,oldGoals,fouls,matchIntent};
      }
      let clean=0,strict=0;
      for(const [i,v] of e.samples.entries()){
       const sim=a.simulateShot(S.balls,{...r.prm,aim:r.prm.aim+v.da*Math.PI/180,speed:r.prm.speed*v.sm},{dt:a.PH.DT,maxT:22,pathMode:'none'});
       const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
       const rails=o.events.filter(x=>x.type==='cushion'&&x.id===13&&x.feature==='cushion').map(x=>x.rail);
       if(sim.stopped&&o.first===13&&o.ownGoals.join(',')==='13'&&!o.adverse&&!o.foul&&a.fujiyamaPlanIntentMatches(r,o)){
        clean++;
        if(i<5&&v.clean&&rails.join(',')==='+x,'+(flip===1?'-y':'+y'))strict++;
       }
      }
      return {...initial,clean,strict};
     }''',[flip,sm])
     print(ver,r,errors,flush=True)
     rows.append((ver,r,not errors))
  b.close()
  print(json.dumps(state,ensure_ascii=False))
  assert len(rows)==8
  for idx,(ver,r,ok) in enumerate(rows):
   assert ok and r.get('still') and r.get('audit')
   assert 8 not in r['ids']
   if ver==378:assert not r['chosen']
   else:assert r['chosen'] and r['first']==13 and r['pot']==13 and r['clean']==17 and r['strict']==5
