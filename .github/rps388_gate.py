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

      const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=1;
      Object.assign(M,{turn,raceTo:2,mode:'spectator',aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:1,fujiyamaHalfScores:[[3,4],null],fujiyamaSides:['high','low'],points:[3,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:true,rackOver:false,shotNo:77,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
      S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
      S.balls=[[0, -0.4211055, -0.3680263], [8, 0, 0], [2, -0.9485128, 0.2975658], [4, -1.2314061, -0.0167633], [5, -1.1775709, -0.6022495], [6, -1.1397377, -0.4446699], [11, 1.196538, 0.3868508], [12, 1.1954012, 0.3052324], [13, 1.2071451, -0.2467396], [15, 0.9862536, -0.3707384]].map(([i,x,y])=>a.makeBall(i,x-(i===0?part*.0006:0),(y+(i===0?part*.0008:0))*flip));
      const before=JSON.stringify(S.balls),ids=a.fujiyamaPlanningLegalIds(S.balls,turn);
      const start=performance.now(),token=++C.token;M.aiToken=token;
      Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+(sm===99?3872:2500),startedAt:start,maxMs:sm===99?3872:2500});
      const [r]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
      const ms=Math.round(performance.now()-start);
      if(!r)return {flip,empty:true,ms};
      const audit=a.tournamentFinalPlanAudit(r,S.balls,turn);

      const replay=[];
      for(const [da,factor] of [[0,1],[-.025,.99],[.025,.99],[-.025,1.01],[.025,1.01],[-.08,1],[.08,1],[0,.97],[0,1.03],[-.08,.97],[.08,.97],[-.08,1.03],[.08,1.03],[-.12,1],[.12,1],[0,.96],[0,1.04]]){
       const sim=a.simulateShot(S.balls,{...r.prm,aim:r.prm.aim+da*Math.PI/180,speed:r.prm.speed*factor},{dt:a.PH.DT,maxT:22,pathMode:'none'});
       const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
       const rails=sim.events.filter(e=>e.type==='cushion'&&e.id===2&&e.feature==='cushion').map(e=>e.rail);
       const pk=sim.events.find(e=>e.type==='pocket'&&e.id===2)?.pocketKey;
       replay.push({stop:sim.stopped,first:o.first,won:o.first===2&&o.ownGoals.includes(2)&&!o.adverse&&pk===(flip===1?'br':'tr')&&o.ownGoals.length===1,bad:o.adverse||o.foul||o.opponentScores.length>0,scratch:o.scratch,rails});
      }
      return {flip,sm,ms,audit:audit.ok,still:before===JSON.stringify(S.balls),kind:r.kind,draw:r.prm.tipY,bank:!!r.shortReturn597,n:r.verifiedTrials,exact:r.shortReturn597?.samples.filter(x=>x.clean).length,winner:!!r.winningShot,replay};
     }''',[flip,sm,int(__import__("sys").argv[2])])
     assert not errors and r.get('still') and r['audit'],r
     a=r.pop('replay')
     r.update(rail=a[0]['rails'],wins=sum(x['won'] for x in a),scratch=sum(x['scratch'] for x in a),bad=sum(x['bad'] for x in a),same=sum(x['rails']==a[0]['rails'] for x in a))
     print(ver,r,flush=True)
     assert len(a)==17 and all(x['stop'] for x in a)
     if ver==388:
      assert r['bank'] and r['winner'] and r['n']==17 and not r['bad'] and not r['scratch'] and r['wins']==17 and r['exact']>=5 and r['draw']==-.15 and r['rail']==['-x','+y' if flip==1 else '-y']
     else:assert r['wins']<17 and (not r['winner'] or a[0]['won'])
     rows.append(r)
  assert len(rows)==8 and all(q['wins']>p['wins'] for p,q in zip(rows[:4],rows[4:]))
  print('PASS',profile,len(rows),flush=True)
  b.close()
