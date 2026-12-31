import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.378-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.378-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)

  rows=[]
  for ver in (377,378):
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
      Object.assign(M,{turn,raceTo:2,mode:'spectator',aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[4,2],null],fujiyamaSides:['high','low'],points:[2,1],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,rackOver:false,shotNo:35,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
      S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
      S.balls=[[0,.041891,.124671],[8,.207974,-.039863],[1,-1.210213,.378909],[2,-.98367,.590052],[3,-1.112775,.548064],[5,-1.170264,.205052],[6,-1.021299,.476709],[7,1.023642,-.063333],[9,.680469,.315725],[11,.602957,-.390271],[12,1.241425,0],[13,1.241425,-.3175],[14,.9525,-.606425]].filter(b=>sm||b[0]!==9).map(([i,x,y])=>a.makeBall(i,x,y*flip));
      const before=JSON.stringify(S.balls),ids=a.fujiyamaPlanningLegalIds(S.balls,turn);
      const start=performance.now(),token=++C.token;M.aiToken=token;
      Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+3872,startedAt:start,maxMs:3872});
      const [r]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
      const ms=Math.round(performance.now()-start);
      if(!r)return {flip,empty:true,ms};
      const audit=a.tournamentFinalPlanAudit(r,S.balls,turn);
      const initial={flip,sm,ms,kind:r.kind,still:before===JSON.stringify(S.balls),audit:audit.ok,chosen:!!r.passBank378,win:!!r.winningShot,first:r.targetId,pot:r.potId};
      if(!r.passBank378&&!r.winningShot)return initial;
      let clean=0,shift=0,rails=[];
      const tests=[0,-.08,.08].flatMap(da=>[1,.97,1.03].map(sm=>[da,sm]));
      if(r.passBank378)for(const id of [8,11])for(const [x,y] of [[.0005,0],[-.0005,0],[0,.0005],[0,-.0005]])tests.push([0,1,id,x,y]);
      for(const [da,sm,id,x,y] of tests){
       const q=structuredClone(S.balls);
       if(id){const z=q.find(k=>k.id===id);z.p[0]+=x;z.p[1]+=y}
       const sim=a.simulateShot(q,{...r.prm,aim:r.prm.aim+da*Math.PI/180,speed:r.prm.speed*sm},{dt:a.PH.DT,maxT:22,pathMode:'none'});
       const o=a.fujiyamaShotOutcome(q,sim,turn,ids),hit=o.events.filter(k=>k.type==='ball')[1];
       if(!id&&!da&&sm===1)rails=o.events.filter(e=>e.type==='cushion'&&e.id===11&&e.feature==='cushion').map(e=>e.rail);
       if(!r.passBank378){if(sim.stopped&&o.first===r.targetId&&!o.foul&&!o.adverse&&o.ownGoals.length&&!o.opponentScores.length&&a.fujiyamaPlanIntentMatches(r,o))clean++;continue}
       if(sim.stopped&&o.first===8&&hit&&[hit.a,hit.b].sort((x,y)=>x-y).join(',')==='8,11'&&!o.foul&&!o.adverse&&!o.opponentScores.length&&o.ownGoals.join(',')==='11'&&a.fujiyamaPlanIntentMatches(r,o)){if(id)shift++;else clean++}
      }
      return {...initial,clean,shift,rails};
     }''',[flip,sm])
     print(ver,r,errors,flush=True)
     rows.append((ver,r,not errors))
  b.close()
  print(json.dumps(state,ensure_ascii=False))
  assert len(rows)==8
  for idx,(ver,r,ok) in enumerate(rows):
   assert ok and r.get('still') and r.get('audit')
   if ver==377:assert not r['chosen']
   else:
    base=rows[idx-4][1]
    assert r['chosen'] and r['clean']==9 and r['shift']==8 and r['first']==8 and r['pot']==11 and r['win'] and r['rails']==['+x','-y' if r['flip']==1 else '+y']
    assert r['clean']>=base.get('clean',0)
  assert any(not r['win'] for ver,r,_ in rows if ver==377)
