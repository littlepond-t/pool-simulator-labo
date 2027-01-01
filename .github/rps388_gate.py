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
   path.write_text(src.replace(hook,'window.__api = { fujiyamaRepairReadout348, adjust40:'))
   p.goto(path.resolve().as_uri(),wait_until='domcontentloaded')
   p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
   if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
   p.locator('#gameSelect').select_option('fujiyama',force=True)
   client=b.contexts[0].new_cdp_session(p)
   for flip in (1,-1):
    for sm in (0,):
     client.send('Emulation.setCPUThrottlingRate',{'rate':3 if sm==0 else 6})
     r=p.evaluate('''async ([flip,sm,part])=>{

      const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=0;
      Object.assign(M,{turn,raceTo:2,mode:'spectator',aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[1,4],null],fujiyamaSides:['high','low'],points:[0,1],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,rackOver:false,shotNo:24,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
      S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
      S.balls=[[[0, -0.7102765727, 0.4536824001], [8, -1.2027746929, -0.3108767665], [1, 0.673952249, -0.2986804599], [2, -0.9525, 0.606425], [3, -1.241425, 0.3175], [4, -1.241425, 0], [5, -1.0723128672, -0.1355144179], [6, -1.1524077174, -0.1898625284], [9, -1.1910516062, -0.4493751261], [10, 0.8562246075, 0.5573144013], [11, -1.2314006066, -0.3707399292], [12, 1.241425, 0], [13, 1.241425, -0.3175], [14, 0.9525, -0.606425], [15, 0.397117857, 0.5855100052]], [[0, -0.7102765727, 0.4476824001], [8, -1.2027746929, -0.3108767665], [1, 0.673952249, -0.2986804599], [2, -0.9525, 0.606425], [3, -1.241425, 0.3175], [4, -1.241425, 0], [5, -1.0723128672, -0.1355144179], [6, -1.1524077174, -0.1898625284], [9, -1.1910516062, -0.4493751261], [10, 0.8562246075, 0.5573144013], [11, -1.2314006066, -0.3707399292], [12, 1.241425, 0], [13, 1.241425, -0.3175], [14, 0.9525, -0.606425], [15, 0.397117857, 0.5855100052]]][part].map(([i,x,y])=>a.makeBall(i,x+(i===0&&sm!==99?sm:0),y*flip));
      const before=JSON.stringify(S.balls),ids=a.fujiyamaPlanningLegalIds(S.balls,turn);
      const start=performance.now(),token=++C.token;M.aiToken=token;
      Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+(sm===99?3872:2500),startedAt:start,maxMs:sm===99?3872:2500});
      const [r]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
      const ms=Math.round(performance.now()-start);
      if(!r)return {flip,empty:true,ms};
      const audit=a.tournamentFinalPlanAudit(r,S.balls,turn);

      let reason='',invalid='';
      const replay=[];
      for(const [da,factor] of [[0,1],[-.12,1],[.12,1],[0,.96],[0,1.04]]){
       const sim=a.simulateShot(S.balls,{...r.prm,aim:r.prm.aim+da*Math.PI/180,speed:r.prm.speed*factor},{dt:a.PH.DT,maxT:22,pathMode:'none'});
       const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
       if(!da&&factor===1&&r.homeSafety388){
         const commit={ok:true,sim,out:o};
         reason=a.fujiyamaRepairReadout348(r,commit,turn);
         invalid=a.fujiyamaRepairReadout348(r,{...commit,out:{...o,first:15}},turn);
       }
       replay.push({stop:sim.stopped,first:o.first,bad:!!(o.adverse||o.foul||o.opponentScores.length||o.scratch||o.continuation||o.A.pocketed.length||o.A.off.length),after:o.normalized});
      }
      const t=window.__fujiyamaCooperativeTrace,prior=t.replyLanes?.map(x=>[x.id,x.risk]);const still=before===JSON.stringify(S.balls);
      M.turn=S.rules.turn=1;M.shotNo++;
      const replies=[];
      for (const d of replay){
       if(!d.stop||d.bad){replies.push({invalid:true,stop:d.stop,first:d.first});continue}
       S.balls=d.after;
       const saved=JSON.stringify(S.balls),go=performance.now(),next=++C.token;M.aiToken=next;
       Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:go+3872,startedAt:go,maxMs:3872});
       const [q]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn:1,token:next,deadline:C.deadline});
       if(!q||saved!==JSON.stringify(S.balls)||!a.tournamentFinalPlanAudit(q,S.balls,1).ok){replies.push({invalid:true,stop:false});continue}
       const sim=a.simulateShot(S.balls,q.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
       const o=a.fujiyamaShotOutcome(S.balls,sim,1,a.fujiyamaPlanningLegalIds(S.balls,1));
       replies.push({first:o.first,stop:sim.stopped,goal:o.ownGoals,win:!!(o.ownGoals.length&&!o.adverse&&!o.foul),foul:!!o.foul,opp:o.opponentScores,keep:o.continuation});
      }
      return {still,flip,first:replay[0].first,guard:!!r.homeSafety388,audit:audit.ok,reason:reason.includes('⑧')&&reason.includes('14番'),invalid:!!invalid,replies};
     }''',[flip,sm,int(__import__("sys").argv[2])])
     print('response',ver,r,flush=True)
     rows.append(r)
  assert len(rows)==4 and not errors
  for r in rows:
   assert r['still'] and r['audit'] and len(r['replies'])==5 and all(x['stop'] for x in r['replies'])
  for r in rows[2:]:
   if r['guard']:assert r['reason'] and not r['invalid'] and not any(x.get('invalid') or x.get('win') for x in r['replies'])
  print('PASS',profile,flush=True)
  b.close()
