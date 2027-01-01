import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.384-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.384-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)

  rows=[]
  for ver in (383,384):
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

      const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=1;
      Object.assign(M,{turn,raceTo:2,mode:'spectator',aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[1,4],null],fujiyamaSides:['high','low'],points:[3,1],fujiyamaHandicap:[4,4],fujiyamaEightLocked:true,rackOver:false,shotNo:41,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
      S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
      S.balls=[[0, 0.634785755, 0.548469619], [8, 0, 0], [1, -1.172930537, 0.381475015], [2, -1.056513525, -0.114980038], [3, -1.225906891, 0.186085181], [4, -1.21314421, -0.06097632], [5, -1.181931502, -0.120723487], [6, -1.218292557, -0.584732784], [10, 1.234387681, -0.46134685], [11, 1.241164779, 0.318055634], [13, 1.218140852, 0.592280045], [14, 0.369312281, -0.49517339]].map(([i,x,y])=>a.makeBall(i,x+(i===0&&sm!==99?sm:0),y*flip));
      const before=JSON.stringify(S.balls),ids=a.fujiyamaPlanningLegalIds(S.balls,turn);
      const start=performance.now(),token=++C.token;M.aiToken=token;
      Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+(sm===99?3872:2500),startedAt:start,maxMs:sm===99?3872:2500});
      const [r]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
      const ms=Math.round(performance.now()-start);
      if(!r)return {flip,empty:true,ms};
      const audit=a.tournamentFinalPlanAudit(r,S.balls,turn);

      const replay=[];
      for(const [da,factor] of [[0,1],[-.025,.99],[.025,.99],[-.025,1.01],[.025,1.01],[0,.97],[0,1.03],[-.08,1],[.08,1],[-.08,.97],[.08,.97],[-.08,1.03],[.08,1.03]]){
       const sim=a.simulateShot(S.balls,{...r.prm,aim:r.prm.aim+da*Math.PI/180,speed:r.prm.speed*factor},{dt:a.PH.DT,maxT:22,pathMode:'none'});
       const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
       replay.push({stop:sim.stopped,first:o.first,won:o.ownGoals.includes(3)&&!o.adverse,bad:o.adverse||o.foul,scratch:o.scratch});
      }
      return {flip,sm,ms,audit:audit.ok,still:before===JSON.stringify(S.balls),kind:r.kind,follow:!!r.followClinch,n:r.verifiedTrials,v:r.prm.speed,winner:r.winningShot,replay};
     }''',[flip,sm])
     assert not errors and r.get('still') and r['audit'],r
     a=r.pop('replay')
     r.update(wins=sum(x['won'] for x in a),scratch=sum(x['scratch'] for x in a),bad=sum(x['bad'] for x in a))
     print(ver,r,flush=True)
     assert len(a)==13 and all(x['stop'] for x in a)
     if ver==384:
      assert r['follow'] and r['winner'] and r['n']==13 and not r['bad'] and r['wins']>=9
      assert all(x['first']==3 for x in a) and all(x['won'] for x in a[:7])
     rows.append(r)
  assert len(rows)==8 and all(q['wins']>p['wins'] or p['bad'] for p,q in zip(rows[:4],rows[4:]))
  print('PASS',profile,len(rows),flush=True)
  b.close()
