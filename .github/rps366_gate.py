import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.366-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.366-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)
  for n in range(0,12):
   scene,flip='pace',1 if n%2==0 else -1
   p.reload(wait_until='domcontentloaded')
   p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
   if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
   p.locator('#gameSelect').select_option('fujiyama',force=True)
   case=p.evaluate("""async ([scene,flip,n])=>{
    const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach;
    if(a.AI_RUNTIME_CONTROL.cancelled)throw Error('cancelled before start');
    Object.assign(M,{turn:0,mode:'spectator',fujiyamaRule:'osaka',fujiyamaHalf:1,fujiyamaStarter:1,
     fujiyamaHalfScores:[null,null],fujiyamaSides:['low','high'],points:[2,2],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,
     aiGrades:['god','god'],aiStyles:['balanced','balanced'],rackOver:false,optionPending:null,shotNo:18,matchTempo:'fast'});
    S.app='practice';S.mode='idle';S.rules={game:'fujiyama',turn:0,broken:true,ballInHand:false,fujiyamaOpeningContinuation:false};
    if(scene==='pace'||scene==='resumePace'){
     Object.assign(M,{fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[4,3],null],fujiyamaSides:['high','low'],points:[2,3],shotNo:76,judgeGeneration:76,lastJudgeToken:76,fujiyamaEightLocked:true});
     S.balls=[[0, 1.1900209485001276, 0.023207379931895752], [8, 0, 0], [1, -1.1909688777289607, -0.40036361665601095], [2, -1.1307643452329752, -0.5721558887268416], [4, -1.1390779930986565, 0.03819896674737722], [6, -1.2338283066486884, -0.5555648790077209], [9, 1.2362513620576256, -0.012890032091440217], [10, 1.0223854604088984, 0.07563301965889277], [11, 1.181965262750246, 0.23164898295472794], [13, -0.02164997281869223, 0.13114664396445944], [14, 1.229335739312443, 0.17263366754680678]].map(([id,x,y])=>a.makeBall(id,x,y*flip));
     if(n>=2&&n<10)S.balls.find(b=>b.id===14).p[0]-=[0,.25,.51,1,1.5][Math.floor(n/2)];
     if(scene==='resumePace'){
      M.spectatorPaused=true;
      document.getElementById('btnSpectatorPause').click();
      const end=performance.now()+55000;
      while(performance.now()<end){
       await new Promise(r=>setTimeout(r,40));
       if(M.spectatorPaused)throw Error('stopped '+M.aiReplanReason);
       if(M.lastJudgeToken>76&&S.mode==='idle'){
        const ev=S.runEvents.find(e=>e.type==='ball'&&(e.a===0||e.b===0)),first=ev?.a||ev?.b;
        return {scene,flip,first,score:M.points.slice(),shot:M.shotNo,ok:first===10&&M.shotNo===77&&M.lastJudgeToken===77&&M.turn===1&&!M.fouls[0]&&M.points.join()==='2,3'&&window.__fujiyamaCooperativeTrace?.leave366?.selected===true};
       }
      }
      throw Error('no restart');
     }
     const t=performance.now(),deadline=t+(n>=10?710:3872);
     C.token++; M.aiToken=C.token; Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline,startedAt:t,maxMs:3872});
     const plans=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{token:C.token,turn:0,deadline});const p=plans[0];if(!p)return {n,none:true};
     const ms=Math.round(performance.now()-t),trace=window.__fujiyamaCooperativeTrace?.leave366;
     let hits=0,firsts=[];
     for(const da of [-.08,0,.08])for(const sm of [.97,1,1.03]){
      const sim=a.simulateShot(S.balls,{...p.prm,aim:p.prm.aim+da*Math.PI/180,speed:p.prm.speed*sm},{dt:a.PH.DT,maxT:22,pathMode:'none'});
      const o=a.fujiyamaShotOutcome(S.balls,sim,0,a.fujiyamaPlanningLegalIds(S.balls,0));
      firsts.push([o.first,o.opponentScores,o.ownGoals,!!o.foul]);if(sim.stopped&&!o.adverse&&!o.foul&&o.first===10&&!o.continuation&&!o.opponentScores.length)hits++;
     }
     return {n,flip,ms,trace,firsts,prm:p.prm,pivot:S.pivot,plans:plans.map(x=>[x.kind,x.targetId,x.robust])};
    }
   }""",[scene,flip,n])
   print('measure',case,flush=True)
  b.close()
raise SystemExit('observation only')
