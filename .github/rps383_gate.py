import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.383-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.383-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)

  rows=[]
  for ver in (382,383):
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
    for sm in (0,-.002,.002,99):
     r=p.evaluate('''async ([flip,sm])=>{

      const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=1;
      Object.assign(M,{turn,raceTo:2,mode:'spectator',aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[1,4],null],fujiyamaSides:['high','low'],points:[0,1],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,rackOver:false,shotNo:34,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
      S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
      S.balls=[[0, 0.71670093, 0.03185452], [8, -1.11282766, 0.4676196], [1, -0.00317893, 0.40575262], [2, -1.05651353, -0.11498004], [3, -1.10229947, 0.31724571], [4, -1.21314421, -0.06097632], [5, -1.1819315, -0.12072349], [6, -1.21829256, -0.58473278], [9, -0.49819889, 0.35008374], [10, 1.23438768, -0.46134685], [11, 1.24116478, 0.31805563], [12, 1.12281817, 0.41845676], [13, 1.21814085, 0.59228005], [14, -0.16553231, -0.30843807], [15, -0.16233484, 0.34133738]].map(([i,x,y])=>a.makeBall(i,x+(i===0&&sm!==99?sm:0),y*flip));
      const before=JSON.stringify(S.balls),ids=a.fujiyamaPlanningLegalIds(S.balls,turn);
      const start=performance.now(),token=++C.token;M.aiToken=token;
      Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+(sm===99?3872:2750),startedAt:start,maxMs:sm===99?3872:2750});
      const [r]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
      const ms=Math.round(performance.now()-start);
      if(!r)return {flip,empty:true,ms};
      const audit=a.tournamentFinalPlanAudit(r,S.balls,turn);

      const replay=[];
      for(const da of [0,-.08,.08])for(const factor of [1,.97,1.03]){
       const sim=a.simulateShot(S.balls,{...r.prm,aim:r.prm.aim+da*Math.PI/180,speed:r.prm.speed*factor},{dt:a.PH.DT,maxT:22,pathMode:'none'});
       const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
       const rail=sim.events.find(e=>e.type==='cushion'||e.type==='ball');
       replay.push({foul:o.foul,first:o.first,stop:sim.stopped,clean:!o.adverse&&!o.foul&&!o.continuation&&!o.A.pocketed.length&&rail?.type==='ball'});
      }
      const tr=globalThis.__fujiyamaCooperativeTrace;
      return {flip,sm,ms,info:[r.prm,r.replyThreat,tr.cutLeave?.attempts.map(a=>a.samples.length),tr.replyLanes,tr.exact?.length, S.pivot],kind:r.kind,still:before===JSON.stringify(S.balls),audit:audit.ok,first:r.targetId,v:r.prm.speed,checked:r.verifiedTrials,kick:!!r.cutLeave,replay};
     }''',[flip,sm])
     print(ver,r,errors,flush=True)
     assert not errors and r.get('still') and r['audit']
     assert r['replay'][0]['stop'] and not r['replay'][0]['foul']
     if r['kick']:
      assert ver==383 and r['kind']=='fujiyama-safety' and r['first']==1 and r['checked']==9 and r['v']==1.05
      assert all(q['first']==1 and q['stop'] and q['clean'] for q in r['replay'])
      assert 9 in r['info'][2] and r['info'][3][0]['risk']==0
     rows.append(r)
  assert len(rows)==16
  assert any(q['kick'] and not p['kick'] and p['info'][3] and p['info'][3][0]['risk']>0 for p,q in zip(rows[:8],rows[8:]))
  b.close()
