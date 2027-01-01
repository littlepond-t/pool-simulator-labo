import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.385-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.385-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)

  rows=[]
  for ver in (384,385):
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
     r=p.evaluate('''async ([flip,sm])=>{

      const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=0;
      Object.assign(M,{turn,raceTo:2,mode:'spectator',aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:1,fujiyamaHalfScores:[[4,3],null],fujiyamaSides:['high','low'],points:[3,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:true,rackOver:false,shotNo:87,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
      S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
      S.balls=[[0, 0.8991987023958323, 0.5294600650025069], [8, 0, 0], [1, 0.07408334296794687, -0.40487615757811524], [4, -1.018276228612903, -0.2915935917301827], [6, -0.9517457679941508, -0.6052947960884704], [7, -0.6350818020649611, -0.6062602765582401], [10, 1.2244133992238044, -0.6199417621417114], [11, 1.241425, 0], [12, 1.2050231241388554, 0.1033027535068737], [13, 1.2410105151521533, -0.5584575567219744]].map(([i,x,y])=>a.makeBall(i,x+(i===0&&sm!==99?sm:0),y*flip));
      const before=JSON.stringify(S.balls),ids=a.fujiyamaPlanningLegalIds(S.balls,turn);
      const start=performance.now(),token=++C.token;M.aiToken=token;
      Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+(sm===99?3872:2500),startedAt:start,maxMs:sm===99?3872:2500});
      const [r]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
      const ms=Math.round(performance.now()-start);
      if(!r)return {flip,empty:true,ms};
      const audit=a.tournamentFinalPlanAudit(r,S.balls,turn);

      let confirmed=null;
      const replay=[];
      for(const [da,factor] of [[0,1],[-.025,.99],[.025,.99],[-.025,1.01],[.025,1.01],[0,.97],[0,1.03],[-.08,1],[.08,1],[-.08,.97],[.08,.97],[-.08,1.03],[.08,1.03]]){
       const sim=a.simulateShot(S.balls,{...r.prm,aim:r.prm.aim+da*Math.PI/180,speed:r.prm.speed*factor},{dt:a.PH.DT,maxT:22,pathMode:'none'});
       const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
       const risk=r.aggregateBank?.samples.find(q=>q.da===da&&q.sm===factor)?.risk;
       if(risk?.counter?.goals?.length){
        const k=risk.counter,after=o.normalized;
        const t=a.simulateShot(after,{aim:k.aim,speed:k.speed,elev:0,tipX:0,tipY:0,pivotLen:.2},{dt:a.PH.DT,maxT:22,pathMode:'none'});
        const result=a.fujiyamaShotOutcome(after,t,1,[1,4,6,7,8]);
        if(t.stopped&&!result.foul&&!result.adverse&&result.first===k.first&&result.ownGoals.includes(k.goals[0]))confirmed=[k.first,k.goals[0],k.tested];
       }
       replay.push({stop:sim.stopped,first:o.first,won:o.ownGoals.includes(12)&&!o.adverse,bad:o.adverse||o.foul,scratch:o.scratch});
      }
      const afterCombo=[[0, 0.7804336284524926, 0.006922642162309573], [8, 0, 0], [1, 0.07408334296794687, -0.40487615757811524], [4, -1.018276228612903, -0.2915935917301827], [6, -1.1183554586996203, -0.26766529539031186], [7, -0.6350818020649611, -0.6062602765582401], [10, 1.2244133992238044, -0.6199417621417114], [11, 1.241425, 0], [12, -0.6568310570718947, 0.09962671781941021], [13, 1.2410105151521533, -0.5584575567219744]].map(([i,x,y])=>a.makeBall(i,x,flip*y));
      const replayCombo=a.simulateShot(afterCombo,{aim:flip*(-3.009528590362236),speed:5.5,elev:0,tipX:0,tipY:0,pivotLen:.2},{dt:a.PH.DT,maxT:22,pathMode:'none'});
      const check=a.fujiyamaShotOutcome(afterCombo,replayCombo,1,[1,4,6,7,8]);
      const combo=[replayCombo.stopped,check.first,check.ownGoals,!check.foul&&!check.adverse];
      return {flip,sm,ms,combo,confirmed,audit:audit.ok,still:before===JSON.stringify(S.balls),kind:r.kind,follow:!!r.aggregateBank,counter:!!r.aggregateBank?.samples.some(x=>x.risk?.counter?.first===6&&x.risk.counter.goals.length),n:r.verifiedTrials,v:r.prm.speed,winner:r.winningShot,replay};
     }''',[flip,sm])
     assert not errors and r.get('still') and r['audit'],r
     a=r.pop('replay')
     r.update(wins=sum(x['won'] for x in a),scratch=sum(x['scratch'] for x in a),bad=sum(x['bad'] for x in a))
     print(ver,r,flush=True)
     assert len(a)==13 and all(x['stop'] for x in a)
     if ver==385:
      assert r['follow'] and r['counter'] and r['confirmed'] and r['combo']==[True,6,[1],True] and r['winner'] and r['n']==13 and not r['bad'] and r['wins']>=10
      assert all(x['first']==12 for x in a) and all(x['won'] for x in a[:7])
     rows.append(r)
  assert len(rows)==8 and all(q['wins']>p['wins'] or p['bad'] for p,q in zip(rows[:4],rows[4:]))
  print('PASS',profile,len(rows),flush=True)
  b.close()
