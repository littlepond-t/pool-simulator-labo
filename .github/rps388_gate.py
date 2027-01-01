import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.388-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.388-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)

  rows=[]
  for ver in (387,388):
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
    for sm in (0,99):
     r=p.evaluate('''async ([flip,sm,part])=>{

      const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=0;
      Object.assign(M,{turn,raceTo:2,mode:'spectator',aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:1,fujiyamaHalfScores:[[3,4],null],fujiyamaSides:['high','low'],points:[3,1],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,rackOver:false,shotNo:69,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
      S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
      S.balls=[[[0, -0.41212837048292733, -0.3527668646586132], [8, 0, 0], [1, 0.9247317364592605, 0.16958637312479935], [3, -0.5172791060132881, 0.1709388085823064], [4, -0.9959882762150191, -0.5364242209306397], [5, -0.030592758045249382, -0.3754669067644636], [6, -1.0984811937031527, 0.5417665127737559], [7, -0.3948768133933248, 0.5945656449844385], [10, 0.9306519345188068, -0.5467046724271392], [11, -0.6973463864483457, 0.46907127504067303], [12, 0.9098142098277564, 0.3793003195138736], [14, 0.9524909281426978, -0.60642499]], [[0, -0.4182777836537815, -0.3487595187131413], [8, 0, 0], [1, 0.9247317364592605, 0.16958637312479935], [3, -0.5172791060132881, 0.1709388085823064], [4, -0.9959882762150191, -0.5364242209306397], [5, -0.030592758045249382, -0.3754669067644636], [6, -1.0984811937031527, 0.5417665127737559], [7, -0.3948768133933248, 0.5945656449844385], [10, 0.9306519345188068, -0.5467046724271392], [11, -0.7101115544963864, 0.4675818683524073], [12, 0.9098142098277564, 0.3793003195138736], [14, 0.9524909281426978, -0.60642499]]][part].map(([i,x,y])=>a.makeBall(i,x+(i===0&&sm!==99?sm:0),y*flip));
      const before=JSON.stringify(S.balls),ids=a.fujiyamaPlanningLegalIds(S.balls,turn);
      const start=performance.now(),token=++C.token;M.aiToken=token;
      Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+(sm===99?3872:2500),startedAt:start,maxMs:sm===99?3872:2500});
      const [r]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
      const ms=Math.round(performance.now()-start);
      if(!r)return {flip,empty:true,ms};
      const audit=a.tournamentFinalPlanAudit(r,S.balls,turn);

      const replay=[];
      for(const [da,factor] of [[0,1],[-.08,1],[.08,1],[0,.97],[0,1.03],[-.08,.97],[.08,.97],[-.08,1.03],[.08,1.03],[-.04,.985],[.04,.985],[-.04,1.015],[.04,1.015]]){
       const sim=a.simulateShot(S.balls,{...r.prm,aim:r.prm.aim+da*Math.PI/180,speed:r.prm.speed*factor},{dt:a.PH.DT,maxT:22,pathMode:'none'});
       const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
       const rails=sim.events.filter(e=>e.type==='cushion'&&e.id===11&&e.feature==='cushion').map(e=>e.rail);
       const pk=sim.events.find(e=>e.type==='pocket'&&e.id===11)?.pocketKey;
       replay.push({stop:sim.stopped,first:o.first,won:o.first===11&&o.ownGoals.includes(11)&&!o.adverse&&pk===(flip===1?'tl':'bl')&&rails[0]===(flip===1?'+y':'-y'),bad:o.adverse||o.foul||o.opponentScores.length>0,scratch:o.scratch,rails});
      }
      return {flip,sm,ms,audit:audit.ok,still:before===JSON.stringify(S.balls),kind:r.kind,refit:!!r.crossFinish?.refit,bank:!!r.crossFinish,n:r.verifiedTrials,exact:r.crossFinish?.exact,winner:!!r.winningShot,replay};
     }''',[flip,sm,int(__import__("sys").argv[2])])
     assert not errors and r.get('still') and r['audit'],r
     a=r.pop('replay')
     r.update(wins=sum(x['won'] for x in a),scratch=sum(x['scratch'] for x in a),bad=sum(x['bad'] for x in a),same=sum(x['rails']==a[0]['rails'] for x in a))
     print(ver,r,flush=True)
     assert len(a)==13 and all(x['stop'] for x in a)
     if ver in (387,388):
      assert r['refit'] and r['bank'] and r['winner'] and r['n']==13 and not r['bad'] and not r['scratch'] and r['wins']==13 and r['exact']==r['same']>=9
     else:assert not r['bank'] and not r['wins'] and not r['winner']
     rows.append(r)
  assert len(rows)==8 and all(q['wins']==p['wins']==13 for p,q in zip(rows[:4],rows[4:]))
  print('PASS',profile,len(rows),flush=True)
  b.close()

import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.388-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.388-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)

  rows=[]
  for ver in (387,388):
   src=pathlib.Path(f'REAL_POOL_SIMULATOR_0.3.{ver}-preview.html').read_text()
   hook='window.__api = { adjust40:'
   assert src.count(hook)==1
   path=pathlib.Path('readout-test.html')
   path.write_text(src)
   p.goto(path.resolve().as_uri(),wait_until='domcontentloaded')
   p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
   if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
   p.locator('#gameSelect').select_option('fujiyama',force=True)
   client=b.contexts[0].new_cdp_session(p)
   for flip in (1,):
    for sm in ('official','locked','firstHalf','noHill','single','opening'):
     client.send('Emulation.setCPUThrottlingRate',{'rate':2})
     r=p.evaluate('''async ([flip,sm,part])=>{

      const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=0;
      Object.assign(M,{turn,raceTo:2,mode:'spectator',aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[1,4],null],fujiyamaSides:['high','low'],points:[0,1],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,rackOver:false,shotNo:24,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
      S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
      S.balls=[[[0, -0.7102765727, 0.4536824001], [8, -1.2027746929, -0.3108767665], [1, 0.673952249, -0.2986804599], [2, -0.9525, 0.606425], [3, -1.241425, 0.3175], [4, -1.241425, 0], [5, -1.0723128672, -0.1355144179], [6, -1.1524077174, -0.1898625284], [9, -1.1910516062, -0.4493751261], [10, 0.8562246075, 0.5573144013], [11, -1.2314006066, -0.3707399292], [12, 1.241425, 0], [13, 1.241425, -0.3175], [14, 0.9525, -0.606425], [15, 0.397117857, 0.5855100052]], [[0, -0.7102765727, 0.4476824001], [8, -1.2027746929, -0.3108767665], [1, 0.673952249, -0.2986804599], [2, -0.9525, 0.606425], [3, -1.241425, 0.3175], [4, -1.241425, 0], [5, -1.0723128672, -0.1355144179], [6, -1.1524077174, -0.1898625284], [9, -1.1910516062, -0.4493751261], [10, 0.8562246075, 0.5573144013], [11, -1.2314006066, -0.3707399292], [12, 1.241425, 0], [13, 1.241425, -0.3175], [14, 0.9525, -0.606425], [15, 0.397117857, 0.5855100052]]][part].map(([i,x,y])=>a.makeBall(i,x,y*flip));
      if(sm==='official')M.fujiyamaRule='official';
      if(sm==='locked')M.fujiyamaEightLocked=true;
      if(sm==='firstHalf'){M.fujiyamaHalf=1;M.fujiyamaHalfScores=[null,null]}
      if(sm==='noHill')M.points=[0,0];
      if(sm==='single')M.raceTo=1;
      if(sm==='opening')S.rules.fujiyamaOpeningContinuation=true;
      if(!S.balls.every(b=>b.p.every(Number.isFinite)))throw Error('invalid coordinates');
      const before=JSON.stringify(S.balls),ids=a.fujiyamaPlanningLegalIds(S.balls,turn);
      const start=performance.now(),token=++C.token;M.aiToken=token;
      Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+(sm===99?3872:2500),startedAt:start,maxMs:sm===99?3872:2500});
      const [r]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
      const ms=Math.round(performance.now()-start);
      if(!r)return {sm,empty:true,ms,still:before===JSON.stringify(S.balls),attempted:!!window.__fujiyamaCooperativeTrace?.homeCover,used:false};
      const audit=a.tournamentFinalPlanAudit(r,S.balls,turn);

      return {sm,audit:audit.ok,still:before===JSON.stringify(S.balls),id:r.targetId,attempted:!!window.__fujiyamaCooperativeTrace?.homeCover,used:!!r.homeSafety388};
     }''',[flip,sm,int(__import__('sys').argv[2])])
     print('case',ver,r,flush=True)
     assert not errors and r['still'] and not r['attempted'] and not r['used']
     rows.append(r)
  assert len(rows)==12
  assert not any(r.get('empty') or not r.get('audit') for r in rows)
  print('PASS controls',profile,flush=True)
  b.close()
