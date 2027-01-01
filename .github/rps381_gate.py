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
      Object.assign(M,{turn,raceTo:2,mode:'spectator',aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:1,fujiyamaHalfScores:[[4,3],null],fujiyamaSides:['high','low'],points:[3,2],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,rackOver:false,shotNo:72,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
      S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
      S.balls=[[0, 0.209639, 0.033531], [8, -1.220687, -0.622297], [1, -0.05862, 0.567273], [2, -0.948513, 0.297566], [4, -1.231406, -0.016763], [5, -1.120398, -0.605895], [6, -1.085467, -0.555764], [11, 1.241425, 0.3175], [12, 1.165692, -0.099649], [13, 1.207145, -0.24674], [15, 0.246947, -0.464695]].map(([i,x,y])=>a.makeBall(i,x,y*flip));
      const before=JSON.stringify(S.balls),ids=a.fujiyamaPlanningLegalIds(S.balls,turn);
      const start=performance.now(),token=++C.token;M.aiToken=token;
      Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+3872,startedAt:start,maxMs:3872});
      const [r]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
      const ms=Math.round(performance.now()-start);
      if(!r)return {flip,empty:true,ms};
      const audit=a.tournamentFinalPlanAudit(r,S.balls,turn);

      const replay=[];
      for(const [da,sm] of [[0,1],[-.025,.99],[.025,.99],[-.025,1.01],[.025,1.01],[-.08,1],[.08,1],[0,.97],[0,1.03],[-.08,.97],[.08,.97],[-.08,1.03],[.08,1.03],[-.12,1],[.12,1],[0,.96],[0,1.04]]){
       const sim=a.simulateShot(S.balls,{...r.prm,aim:r.prm.aim+da*Math.PI/180,speed:r.prm.speed*sm},{dt:a.PH.DT,maxT:22,pathMode:'none'});
       const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
       replay.push({first:o.first,stop:sim.stopped,clean:!o.adverse&&!o.foul,goals:o.ownGoals,rails:sim.events.filter(e=>e.type==='cushion'&&e.id===12&&e.rail!=='jaw').map(e=>e.rail)});
      }
      return {flip,ms,kind:r.kind,still:before===JSON.stringify(S.balls),audit:audit.ok,win:!!r.winningShot,first:r.targetId,v:r.prm.speed,replay};
     }''',[flip,sm])
     print(ver,r,errors,flush=True)
     assert not errors and r.get('still') and r['audit'] and r['replay'][0]['stop'] and r['replay'][0]['clean']
     rows.append((ver,r))
     if ver==381:assert r['first']==12 and r['win'] and all(x['stop'] and x['clean'] and x['first']==12 and x['goals']==[12] and x['rails']==['+x'] for x in r['replay'][:5]) and all(x['stop'] and x['clean'] and x['first']==12 for x in r['replay'])
     else: assert r['first']==12 and r['win'] and r['replay'][0]['goals']==[12] and any(not x['goals'] for x in r['replay'][1:5])
  assert len(rows)==4
  for flip in (1,-1):
   old,new=[r for v,r in rows if r['flip']==flip]
   counts=[sum(x['stop'] and x['clean'] and x['first']==12 and x['goals']==[12] for x in r['replay']) for r in [old,new]]
   print('STRESS',flip,counts,flush=True)
   assert counts[1]>counts[0] and counts[1]>=12
  b.close()
  print(json.dumps(state,ensure_ascii=False))
