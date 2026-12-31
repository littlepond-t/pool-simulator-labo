import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.373-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.373-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)
  for ver,turn,rd,role in [(372,1,4,'close'),(373,1,4,'close'),(373,1,5,'close'),(373,0,4,'close'),(373,0,5,'close'),(373,1,3,'early'),(373,0,5,'lead'),(373,1,5,'short')]:
   p.goto(pathlib.Path(f'REAL_POOL_SIMULATOR_0.3.{ver}-preview.html').resolve().as_uri(),wait_until='domcontentloaded')
   p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
   if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
   p.locator('#gameSelect').select_option('fujiyama',force=True)
   r=p.evaluate("""async ([turn,rd,role])=>{
    const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,id=turn?1:9,first=role==='lead',x=turn?.8:-.8;
    Object.assign(M,{turn,raceTo:2,mode:'match',fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:1,fujiyamaHalfScores:[[1,4],[4,1]],fujiyamaSides:['high','low'],points:[4,1],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,rackOver:false,shotNo:53,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
    const scores=[rd,rd];if(!first)scores[1-turn]++;
    S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:true,ballInHandRestricted:true,fujiyamaBS:{active:true,awaitingShot:true,starter:first?turn:1-turn,total:[5,5],targetId:id,scores,attempts:scores.slice(),history:[]}};
    S.balls=[a.makeBall(0,x,0),a.makeBall(id,0,0)];
    const start=performance.now(),maxMs=role==='short'?100:3872,deadline=start+maxMs;
    C.token++;M.aiToken=C.token;Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline,startedAt:start,maxMs});
    const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token:C.token,deadline});
    const ms=performance.now()-start;
    if(!plan)return {role,ms,empty:true};
    const q=plan.bsClosingComparison375,at=plan.fujiyamaCuePlacement;
    if(!at||!a.fujiyamaCuePlacementLegal(at[0],turn))throw Error('placement');
    S.balls[0]=a.makeBall(0,...at);
    const sim=a.simulateShot(S.balls,plan.prm,{dt:a.PH.DT,maxT:13,pathMode:'none'}),out=a.fujiyamaBSAttemptOutcome(sim.events,sim.final,turn);
    let winner=null;
    if(role==='close'&&out.points===3){
      S.rules.turnAtShot=turn;S.balls=sim.final;S.runEvents=sim.events;a.judgeFujiyamaBS(S.rules,{},false);
      winner=S.rules.won?0:S.rules.lost?1:null;
    }
    return {role,turn,rd,ms,stopped:sim.stopped,out,winner,counts:q?.counts,prev:q?.previous,
      full:q?.samples.length===9&&q?.previousSamples.length===9,points:plan.bsPoints}
   }""",[turn,rd,role])
   print(ver,r,errors,flush=True);assert not errors
   if role=='short':
    assert not r.get('counts')
    continue
   assert r['stopped'] and r['out']['points']==r['points'] and not r['out']['foul']
   if role=='close' and ver==373:
    assert r['winner']==turn and r['points']==3 and r['full'] and r['counts']['win']>=5 and r['counts']['loss']<=r['prev']['loss'] and not r['counts']['foul']
   if role in ('early','lead'):assert r['points']==1 and not r.get('counts')
  b.close()
  print(json.dumps(state,ensure_ascii=False))
