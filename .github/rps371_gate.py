import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.371-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.371-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)
  for scene,flip in [('corner',1),('corner',-1),('auto',1),('auto',-1),('tight',1),('tight',-1),('setup',1),('setup',-1),('bankplay',1),('bankplay',-1),('escape',1),('escape',-1),('handover',1),('handover',-1),('close',1),('close',-1),('play',1),('play',-1),('reset',1),('reset',-1),('jump',1),('jump',-1),('live',1),('live',-1),('screen',1),('leave',1),('leave',-1),('across',1),('across',-1),('pace',1),('pace',-1),('resumePace',1),('full',1),('full',-1),('unlock',1),('unlock',-1),('mouth',1),('mouth',-1),('frozen',1),('frozen',-1),('cross',1),('cross',-1),('cluster',1),('cluster',-1),('draw',1),('draw',-1),('slice',1),('slice',-1),('fine',1),('fine',-1),('near',1),('near',-1),('finishrail',1),('finishrail',-1),('longrail',1),('longrail',-1),('railturn',1),('railturn',-1),('drawbank',1),('drawbank',-1),('kiss',1),('kiss',-1),('oldClock',1),('oldClock',-1),('lateClock',1),('lateClock',-1),('expiredClock',1),('expiredClock',-1),('abortClock',1),('abortClock',-1),('shifted',1),('shifted',-1),('priorTotal',1),('priorTotal',-1),('clinch',1),('clinch',-1),('notYet',1),('notYet',-1),('totalShift',1),('totalShift',-1)][int(__import__('sys').argv[2])::10]:
   ver=369 if scene=='oldClock' else 370 if scene=='priorTotal' else 371
   p.goto(pathlib.Path(f'REAL_POOL_SIMULATOR_0.3.{ver}-preview.html').resolve().as_uri(),wait_until='domcontentloaded')
   p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
   if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
   p.locator('#gameSelect').select_option('fujiyama',force=True)
   case=p.evaluate("""async ([scene,flip])=>{
    const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach;
    if(a.AI_RUNTIME_CONTROL.cancelled)throw Error('cancelled before start');
    Object.assign(M,{turn:0,mode:'spectator',fujiyamaRule:'osaka',fujiyamaHalf:1,fujiyamaStarter:1,
     fujiyamaHalfScores:[null,null],fujiyamaSides:['low','high'],points:[2,2],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,
     aiGrades:['god','god'],aiStyles:['balanced','balanced'],rackOver:false,optionPending:null,shotNo:18,matchTempo:'fast'});
    S.app='practice';S.mode='idle';S.rules={game:'fujiyama',turn:0,broken:true,ballInHand:false,fujiyamaOpeningContinuation:false};
    if(['priorTotal','clinch','notYet','totalShift'].includes(scene)||scene==='kiss'||scene.endsWith('Clock')||scene==='shifted'){
     Object.assign(M,{turn:1,raceTo:2,fujiyamaHalf:2,fujiyamaStarter:1,fujiyamaHalfScores:[[4,3],null],fujiyamaSides:['high','low'],fujiyamaHandicap:[4,4],points:[2,3],shotNo:32,judgeGeneration:32,lastJudgeToken:32,spectatorPaused:true,fujiyamaEightLocked:false});
     S.rules.turn=1;
     S.balls=[[0,.52763388,.24438017],[8,0,0],[2,-.78,-.58],[4,-1.2,.04],[6,-.94,-.59],[7,.80016196,.45868432],[10,.9525,.606425],[11,1.03360956,.52192663],[12,1.21,-.06],[13,1.17,-.31],[15,-.59,-.15]].map(([id,x,y])=>a.makeBall(id,x,y*flip));
     if(['priorTotal','clinch','notYet','totalShift'].includes(scene)){
      M.fujiyamaHandicap=[6,6];M.fujiyamaHalfScores=[[scene==='notYet'?4:3,6],null];
      if(scene==='totalShift')S.balls.find(b=>b.id===11).p[0]+=.001;
      if(scene!=='clinch'){
       const now=performance.now.bind(performance),start=now(),deadline=start+4400;
       C.token++;M.aiToken=C.token;Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline,startedAt:start,maxMs:4400});
       const token=C.token,[plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{token,turn:1,deadline});
       const trace=window.__fujiyamaCooperativeTrace?.kissFinish369;
       return {scene,flip,title:document.title,ms:now()-start,trace,target:plan?.targetId,ok:!!plan&&!plan.kissFinish369&&!trace?.selected&&a.tournamentFinalPlanAudit(plan,S.balls,1).ok&&(scene==='totalShift'?!!trace:!trace)};
      }
     }
     if(scene!=='kiss'&&scene!=='clinch'){
      if(scene==='shifted')S.balls.find(b=>b.id===11).p[0]+=.001;
      const now=performance.now.bind(performance),start=now(),deadline=start+4400;
      C.token++;M.aiToken=C.token;Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline,startedAt:start,maxMs:4400});
      const token=C.token;
      let fired=false,extra=0,plan;
      performance.now=()=>{
       const t=now();
       if(!fired&&scene!=='shifted'&&window.__fujiyamaCooperativeTrace?.kissFinish369?.positionChecks===3){
        fired=true;
        if(scene==='abortClock')C.token++;
        else extra=Math.max(0,start+(scene==='expiredClock'?3560:3020)-t);
       }
       return t+extra;
      };
      try{[plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{token,turn:1,deadline});}
      finally{delete performance.now;}
      if(window.__rpsPositionChecks||window.__rpsFujiSparseBusy)throw Error("pending position check");
      const ms=now()-start+extra,trace=window.__fujiyamaCooperativeTrace?.kissFinish369;
      const ok=scene==='shifted'?(!trace?.selected&&plan?.targetId===8&&a.tournamentFinalPlanAudit(plan,S.balls,1).ok):
        fired&&(scene==='abortClock'?(!plan&&C.token!==token):
         extra>0&&(scene==='lateClock'?(plan?.targetId===7&&plan?.winningShot&&trace?.positionChecks===4&&trace?.trials===9&&trace?.selected===7&&a.tournamentFinalPlanAudit(plan,S.balls,1).ok&&ms<4400):
          (!trace?.selected&&trace?.positionChecks===3&&!plan?.kissFinish369)));
      return {scene,flip,title:document.title,ms,extra,trace,last:window.__FUJIYAMA_OPENING_TRACE__?.filter(x=>x.seedIds?.length===2&&x.seedIds[1]===11).slice(-4),target:plan?.targetId,ok:!!ok};
     }
     document.getElementById('btnSpectatorPause').click();
     const end=performance.now()+50000;
     while(performance.now()<end){
      await new Promise(r=>setTimeout(r,30));
      if(M.lastJudgeToken>32||M.rackOver||M.spectatorPaused){
       const hit=S.runEvents.find(e=>e.type==='ball'&&(e.a===0||e.b===0)),first=hit?.a||hit?.b;
       const contact=S.runEvents.some(e=>e.type==='ball'&&((e.a===7&&e.b===11)||(e.a===11&&e.b===7)));
       const trace=window.__fujiyamaCooperativeTrace?.kissFinish369;
       return {scene,flip,first,contact,over:!!M.rackOver,shot:M.shotNo,score:M.points.slice(),trace,ok:trace?.positionChecks===4&&first===7&&contact&&M.shotNo===33&&M.rackOver&&M.points.join()==='2,4'&&!M.fouls[1]&&trace?.selected===7};
      }
     }
     throw Error('carom pending');
    }
    if(scene==='drawbank'){
     Object.assign(M,{turn:1,raceTo:2,fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[6,7],null],fujiyamaSides:['high','low'],fujiyamaHandicap:[7,7],points:[4,6],shotNo:27,judgeGeneration:27,lastJudgeToken:27,spectatorPaused:true,fujiyamaEightLocked:true});
     S.rules.turn=1;
     S.balls=[[0,-.25,.181],[1,-.481,.05+.0015*Math.sin(6)],[8,.65,-.42],[9,.82,-.23],[10,.45,-.46],[11,-.97,-.43]].map(([id,x,y])=>a.makeBall(id,x,y*flip));
     document.getElementById('btnSpectatorPause').click();
     const end=performance.now()+50000;
     while(performance.now()<end){
      await new Promise(r=>setTimeout(r,30));
      if(M.lastJudgeToken>27||M.rackOver||M.spectatorPaused){
       const hit=S.runEvents.find(e=>e.type==='ball'&&(e.a===0||e.b===0)),first=hit?.a||hit?.b;
       const rail=S.runEvents.some(e=>e.type==='cushion'&&e.id===1&&e.rail==='-x');
       return {scene,flip,first,rail,over:!!M.rackOver,shot:M.shotNo,score:M.points.slice(),trace:window.__fujiyamaCooperativeTrace?.drawFinish368,ok:first===1&&rail&&M.shotNo===28&&M.rackOver&&M.points.join()==='4,7'&&!M.fouls[1]};
      }
     }
     throw Error('draw bank pending');
    }
    if(scene==='railturn'){
     Object.assign(M,{"turn": 1, "raceTo": 2, "fujiyamaHalf": 2, "fujiyamaStarter": 1, "fujiyamaHalfScores": [[3, 4], null], "fujiyamaSides": ["high", "low"], "points": [1, 0], "shotNo": 41, "judgeGeneration": 41, "lastJudgeToken": 41, "spectatorPaused": true, "fujiyamaEightLocked": true});
     S.rules.turn=1;
     S.balls=[[0, -0.6422589663378822, 0.5496054551393885], [8, 0, 0], [1, -0.6349962204746153, 0.6064150632948209], [2, -0.9525, 0.606425], [3, -1.241425, 0.3175], [4, -1.241425, 0], [5, -1.241425, -0.3175], [6, -0.9525, -0.606425], [7, -0.635, -0.606425], [9, -0.897069378215987, -0.025494986132495758], [10, 0.9525, 0.606425], [11, 1.241425, 0.3175], [12, 1.241425, 0], [13, 1.207145136517372, -0.2467396101825983], [15, 0.635, -0.606425]].map(([id,x,y])=>a.makeBall(id,x,y*flip));
     document.getElementById('btnSpectatorPause').click();
     const end=performance.now()+55000;
     while(performance.now()<end){
      await new Promise(r=>setTimeout(r,40));
      if(M.lastJudgeToken>41||M.spectatorPaused){
       const hit=S.runEvents.find(e=>e.type==='ball'&&(e.a===0||e.b===0)),first=hit?.a||hit?.b;
       return {scene,flip,first,shot:M.shotNo,score:M.points.slice(),trace:window.__fujiyamaCooperativeTrace?.long367,ok:(first===1)&&M.shotNo===42&&M.lastJudgeToken===42&&M.points.join()==="1,0"&&M.turn===0&&!M.fouls[1]&&!S.rules.ballInHand&&!M.spectatorPaused};
      }
     }
     throw Error('tangent pending');
    }
    if(scene==='longrail'){
     Object.assign(M,{turn:0,points:[0,1],shotNo:4,judgeGeneration:4,lastJudgeToken:4,spectatorPaused:true,fujiyamaEightLocked:true});
     S.balls=[[0, -0.6422589663378822, 0.5496054551393885], [8, 0, 0], [1, -0.6349962204746153, 0.6064150632948209], [2, -0.9525, 0.606425], [3, -1.241425, 0.3175], [4, -1.241425, 0], [5, -1.241425, -0.3175], [6, -0.9525, -0.606425], [7, -0.635, -0.606425], [9, -0.897069378215987, -0.025494986132495758], [10, 0.9525, 0.606425], [11, 1.241425, 0.3175], [12, 1.241425, 0], [13, 1.207145136517372, -0.2467396101825983], [15, 0.635, -0.606425]].map(([id,x,y])=>a.makeBall(id,x,y*flip));
     document.getElementById('btnSpectatorPause').click();
     const end=performance.now()+55000;
     while(performance.now()<end){
      await new Promise(r=>setTimeout(r,40));
      if(M.lastJudgeToken>4||M.spectatorPaused){
       const hit=S.runEvents.find(e=>e.type==='ball'&&(e.a===0||e.b===0)),first=hit?.a||hit?.b;
       return {scene,flip,first,shot:M.shotNo,score:M.points.slice(),trace:window.__fujiyamaCooperativeTrace?.long367,ok:first===1&&M.shotNo===5&&M.lastJudgeToken===5&&M.turn===1&&M.points.join()==='0,1'&&!M.fouls[0]&&!S.rules.ballInHand&&!M.spectatorPaused};
      }
     }
     throw Error('long rail pending');
    }
    if(scene==='finishrail'){
     Object.assign(M,{turn:1,raceTo:2,fujiyamaHalf:2,fujiyamaHalfScores:[[1,4],null],fujiyamaSides:['high','low'],points:[2,1],shotNo:30,judgeGeneration:30,lastJudgeToken:30,spectatorPaused:true,fujiyamaEightLocked:true});
     S.rules.turn=1;
     S.balls=[[0, -1.2109312296719037, 0.420799389822746], [8, 0, 0], [1, -0.635, 0.606425], [2, -0.9525, 0.606425], [3, -1.2402042443681125, 0.32589956387553976], [4, -1.241425, 0], [6, -1.227074778919285, -0.4616775447133708], [7, -1.057800923600072, -0.5955630872693126], [9, 0.62173322879983, 0.5862934115539502], [10, 0.9525, 0.606425], [11, 1.241425, 0.3175], [12, 1.1036287414944903, 0.41870369132112395], [15, 0.635, -0.606425]].map(([id,x,y])=>a.makeBall(id,x,y*flip));
     document.getElementById('btnSpectatorPause').click();
     const end=performance.now()+50000;
     while(performance.now()<end){
      await new Promise(r=>setTimeout(r,30));
      if(M.lastJudgeToken>30||M.rackOver||M.spectatorPaused){
       const hit=S.runEvents.find(e=>e.type==='ball'&&(e.a===0||e.b===0)),first=hit?.a||hit?.b;
       const rail=S.runEvents.some(e=>e.type==='cushion'&&e.id===2&&e.rail===(flip===1?'+y':'-y'));
       return {scene,flip,first,rail,over:!!M.rackOver,shot:M.shotNo,score:M.points.slice(),ok:first===2&&rail&&M.shotNo===31&&M.rackOver&&M.points.join()==='2,2'&&!M.fouls[1]};
      }
     }
     throw Error('cross finish pending');
    }
    if(['slice','fine','near'].includes(scene)){
     Object.assign(M,{turn:1,raceTo:2,fujiyamaStarter:0,points:[2,0],shotNo:9,judgeGeneration:9,lastJudgeToken:9,spectatorPaused:true});
     S.rules.turn=1;
     S.balls={"slice": [[0, -0.94801125, 0.23707769], [8, 0, 0], [1, -1.15802401, 0.36803895], [4, -0.96049993, -0.40425125], [5, -1.241425, -0.3175], [6, -0.9525, -0.606425], [7, -0.61615249, -0.59154486], [9, 1.2287261, 0.39220428], [10, -0.95647325, 0.35852141], [11, 0.94588575, -0.44795061], [12, 1.241425, 0], [13, 1.24020424, -0.32589956], [14, 0.9525, -0.606425], [15, 0.5078511, -0.506872]], "fine": [[0, -0.94801125, 0.23707769], [8, 0, 0], [1, -1.15802401, 0.36803895], [4, -0.96608657, -0.40971542], [5, -1.241425, -0.3175], [6, -0.9525, -0.606425], [7, -0.61615249, -0.59154486], [9, 1.2287261, 0.39220428], [10, -0.95346808, 0.35939733], [11, 0.94588575, -0.44795061], [12, 1.241425, 0], [13, 1.24020424, -0.32589956], [14, 0.9525, -0.606425], [15, 0.5078511, -0.506872]], "near": [[0, -0.94801125, 0.23707769], [8, 0, 0], [1, -1.15802401, 0.36803895], [4, -0.95501538, -0.39874497], [5, -1.241425, -0.3175], [6, -0.9525, -0.606425], [7, -0.61615249, -0.59154486], [9, 1.2287261, 0.39220428], [10, -0.95951841, 0.35761558], [11, 0.94588575, -0.44795061], [12, 1.241425, 0], [13, 1.24020424, -0.32589956], [14, 0.9525, -0.606425], [15, 0.5078511, -0.506872]]}[scene].map(([id,x,y])=>a.makeBall(id,x,y*flip));
     document.getElementById('btnSpectatorPause').click();
     const end=performance.now()+50000;
     while(performance.now()<end){
      await new Promise(r=>setTimeout(r,40));
      if(M.lastJudgeToken>9||M.spectatorPaused){
       const hit=S.runEvents.find(e=>e.type==='ball'),first=hit?.a||hit?.b;
       return {scene,flip,first,shot:M.shotNo,score:M.points.slice(),ok:first===10&&M.shotNo===10&&M.lastJudgeToken===10&&M.turn===1&&M.points.join()==='2,1'&&!M.fouls[1]};
      }
     }
     throw Error('thin goal pending');
    }
    if(scene==='draw'){
     Object.assign(M,{raceTo:2,fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[4,1],null],fujiyamaSides:['high','low'],points:[1,2],shotNo:40,judgeGeneration:40,lastJudgeToken:40,fujiyamaEightLocked:true,spectatorPaused:true});
     S.balls=[[0, 0.8997336470469248, -0.22837828492856044], [8, 0, 0], [1, 0.39388886059745554, 0.32493440416703423], [2, -1.0149738507281496, 0.4044508195366454], [4, -1.241425, 0], [5, -1.241425, -0.3175], [6, -0.9525, -0.606425], [9, 0.635, 0.606425], [10, 0.9525, 0.606425], [11, 1.241425, 0.3175], [12, 0.6065367038502408, 0.5349073845361403], [14, 1.0447743669721175, -0.5550237907495617], [15, 0.2743315898119143, -0.48477128851755946]].map(([id,x,y])=>a.makeBall(id,x,y*flip));
     document.getElementById('btnSpectatorPause').click();
     const end=performance.now()+50000;
     while(performance.now()<end){
      await new Promise(r=>setTimeout(r,40));
      if(M.rackOver||M.lastJudgeToken>40||M.spectatorPaused){
       const hits=S.runEvents.filter(e=>e.type==='ball'),first=hits[0]?.a||hits[0]?.b,
       pair=hits.some(e=>(e.a===9&&e.b===12)||(e.b===9&&e.a===12));
       return {scene,flip,first,pair,shot:M.shotNo,points:M.points.slice(),won:S.rules.won,ok:!!(M.rackOver&&S.rules.won&&first===9&&pair&&M.shotNo===41&&M.lastJudgeToken===41&&M.points.join()==='2,2'&&!M.fouls[0])};
      }
     }
     throw Error('finish pending');
    }
    if(scene==='full'||scene==='pace'||scene==='resumePace'){
     Object.assign(M,{fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[4,3],null],fujiyamaSides:['high','low'],points:[2,3],shotNo:76,judgeGeneration:76,lastJudgeToken:76,fujiyamaEightLocked:true});
     S.balls=[[0, 1.1900209485001276, 0.023207379931895752], [8, 0, 0], [1, -1.1909688777289607, -0.40036361665601095], [2, -1.1307643452329752, -0.5721558887268416], [4, -1.1390779930986565, 0.03819896674737722], [6, -1.2338283066486884, -0.5555648790077209], [9, 1.2362513620576256, -0.012890032091440217], [10, 1.0223854604088984, 0.07563301965889277], [11, 1.181965262750246, 0.23164898295472794], [13, -0.02164997281869223, 0.13114664396445944], [14, 1.229335739312443, 0.17263366754680678]].map(([id,x,y])=>a.makeBall(id,x,y*flip));
     if(scene==='resumePace'){
      M.spectatorPaused=true;
      document.getElementById('btnSpectatorPause').click();
      const end=performance.now()+55000;
      while(performance.now()<end){
       await new Promise(r=>setTimeout(r,40));
       if(M.spectatorPaused)throw Error('stopped '+M.aiReplanReason);
       if(M.lastJudgeToken>76&&S.mode==='idle'){
        const ev=S.runEvents.find(e=>e.type==='ball'&&(e.a===0||e.b===0)),first=ev?.a||ev?.b;
        return {scene,flip,first,score:M.points.slice(),shot:M.shotNo,ok:first===14&&M.shotNo===77&&M.lastJudgeToken===77&&M.turn===1&&!M.fouls[0]&&M.points.join()==='2,3'&&!window.__fujiyamaCooperativeTrace?.leave366?.selected};
       }
      }
      throw Error('no restart');
     }
     const t=performance.now(),deadline=t+(scene==='pace'?710:3872);
     C.token++; M.aiToken=C.token; Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline,startedAt:t,maxMs:3872});
     const [p]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{token:C.token,turn:0,deadline});
     const ms=Math.round(performance.now()-t),trace=window.__fujiyamaCooperativeTrace?.leave366;
     let hits=0,originalLosses=0,controls=0;
     let negative=false;
     if(scene==='full'){
      const scratch=a.simulateShot(S.balls,{speed:2.45,aim:(1.1801067666062497+.08*Math.PI/180)*flip,tipX:-.18*flip,tipY:.22,elev:0,pivotLen:.2},{dt:a.PH.DT,maxT:22,pathMode:'none'});
      const miss=a.fujiyamaShotOutcome(S.balls,scratch,0,a.fujiyamaPlanningLegalIds(S.balls,0));
      negative=scratch.stopped&&miss.first===14&&miss.foul&&!!miss.scratch;
     }
     const samples=p.repair348?.samples||[];
     const covered=scene==='full'&&p.prm.speed===1.3&&p.repair348?.locked===true&&
      p.repair348.first===14&&samples.length===5&&p.verifiedTrials>=5&&p.replyLaneRisk===0&&
      samples.every(t=>t.legal&&t.first===14&&t.lane===0&&t.reply===0&&!t.eightOpen)&&
      Math.abs(p.prm.aim-flip*1.2925782091602196)<1e-10&&p.prm.tipX===-.35*flip&&p.prm.tipY===0;

     const expected=scene==='full'?14:10;
     for(const da of [-.08,0,.08])for(const sm of [.97,1,1.03]){
      const sim=a.simulateShot(S.balls,{...p.prm,aim:p.prm.aim+da*Math.PI/180,speed:p.prm.speed*sm},{dt:a.PH.DT,maxT:22,pathMode:'none'});
      const o=a.fujiyamaShotOutcome(S.balls,sim,0,a.fujiyamaPlanningLegalIds(S.balls,0));
      if(sim.stopped&&!o.adverse&&!o.foul&&o.first===expected&&!o.continuation&&!o.opponentScores.length)hits++;
      if(scene==='full'){
       for(const [speed,aim,tipX,tipY] of [[1.65,1.0551305959915176,-.26,.18],[2.45,1.4469375537620535,.18,.22],[1.3,1.2925782091602196,-.35,0]]){
        const c=a.simulateShot(S.balls,{speed:speed*sm,aim:aim*flip+da*Math.PI/180,tipX:tipX*flip,tipY,elev:0,pivotLen:.2},{dt:a.PH.DT,maxT:22,pathMode:'none'});
        const q=a.fujiyamaShotOutcome(S.balls,c,0,a.fujiyamaPlanningLegalIds(S.balls,0));
        if(c.stopped&&q.first===14&&!q.foul&&!q.adverse&&!q.continuation&&!q.opponentScores.length&&!q.ownGoals.length)controls++;
       }
      }
      if(scene==='pace'){
       const orig=a.simulateShot(S.balls,{...p.prm,aim:p.prm.aim+da*Math.PI/180,speed:1.65*sm},{dt:a.PH.DT,maxT:22,pathMode:'none'});
       const pre=a.fujiyamaShotOutcome(S.balls,orig,0,a.fujiyamaPlanningLegalIds(S.balls,0));
       if(orig.stopped&&pre.first===10&&pre.opponentScores.includes(2))originalLosses++;
      }
     }
     return {scene,flip,ms,hits,trace,controls,negative,covered,originalLosses,id:p.targetId,speed:p.prm.speed,ok:hits===9&&p.targetId===expected&&a.tournamentFinalPlanAudit(p,S.balls,0).ok&&(scene==='full'?(!p.avoidedGift366&&controls===27&&negative&&[2.45,1.65].includes(p.prm.speed)):flip===1?originalLosses===3&&trace?.selected&&trace.trials===9&&p.avoidedGift366?.[0]===2&&p.prm.speed===1.188&&p.selectionReason.includes('未確認'):originalLosses===0&&!p.avoidedGift366&&p.prm.speed===1.65)};
    }
    if(['unlock','mouth','frozen','cross','cluster'].includes(scene)){
     const [turn,starter,points,n,h,xyz]={"unlock": [0, 0, [2, 3], 79, [4, 3], [[0, -1.1816086330563071, -0.5462033333017684], [8, 0.7347606542678202, -0.4893274189496173], [1, -1.1909688777289607, -0.40036361665601095], [2, -1.1302108134875006, -0.5724298648070926], [4, -1.1390779930986565, 0.03819896674737722], [6, -1.2320294235072635, -0.5911599926749306], [9, 1.2362513620576256, -0.012890032091440217], [10, 0.7459479230818284, 0.3922046175985732], [11, 1.181965262750246, 0.23164898295472794], [13, 1.241425, 0.3175], [14, 1.229335739312443, 0.17263366754680678]]], "mouth": [1, 0, [3, 3], 83, [4, 3], [[0, 1.2393583968811808, 0.2746828205590792], [8, -0.7821886887367395, -0.40801450900024594], [1, -1.1907711647634123, -0.40014233395370125], [2, -0.03831713749240297, -0.052769585947567026], [4, -1.1390779930986565, 0.03819896674737722], [6, -1.2338283066486884, -0.5555648790077209], [9, 1.2362513620576256, -0.012890032091440217], [11, 1.2123889581245797, 0.21633528793484832], [13, 0.8065842592372053, 0.5812611705580106], [14, 1.2140661003996223, 0.10310987601853176]]], "frozen": [1, 1, [1, 0], 45, [4, 1], [[0, 1.1950110406588168, 0.352209608704744], [8, 0.1500354651137941, -0.5492443098598766], [1, -0.36617817389728885, 0.5450924317185909], [2, -0.8083267179063132, 0.34740219603799044], [3, -1.1732825692206408, 0.28220784359739587], [4, 1.1642227307443391, 0.40083509163444186], [5, -1.2405770161218101, -0.31413079487183965], [6, 1.0905882632920552, -0.0707634912504749], [7, -0.967817379067183, 0.583835303969819], [9, 1.2361262639799098, 0.462916410178091], [11, 1.2351944833398312, 0.40484534472625205], [12, 0.5234491490823117, 0.2882304766658796], [13, 1.241425, -0.3175], [14, 1.2411219745745024, -0.37676316417512007], [15, 1.0314800820566206, -0.06492211444099662]]], "cross": [1, 0, [2, 3], 77, [4, 3], [[0, 1.2319228711820183, 0.21802376821799394], [8, 0, 0], [1, -1.1909688777289607, -0.40036361665601095], [2, -1.1307643452329752, -0.5721558887268416], [4, -1.1390779930986565, 0.03819896674737722], [6, -1.2338283066486884, -0.5555648790077209], [9, 1.2362513620576256, -0.012890032091440217], [10, 1.0223854604088984, 0.07563301965889277], [11, 1.1771527768875814, 0.2348587764400981], [13, -0.02164997281869223, 0.13114664396445944], [14, 1.0792709090551047, 0.2185297830717931]]], "cluster": [0, 0, [2, 3], 81, [4, 3], [[0, 1.164285339622119, -0.1806489207840141], [8, 0.21054120821151917, 0.2974467277780664], [1, -0.7191498709280904, 0.5318748143820882], [2, -1.1307643452329752, 0.5721558887268416], [4, -1.1390779930986565, -0.03819896674737722], [6, -1.2338283066486884, 0.5555648790077209], [9, 1.1153966955718706, -0.1395082416830088], [10, -0.300924569448441, -0.24360230254132248], [11, 1.1841972480856768, -0.244254888212461], [13, -0.07348487113509579, -0.41177195757259943], [14, 1.2302095853372526, -0.17347254251261635]]]}[scene];
     Object.assign(M,{turn,raceTo:2,fujiyamaHalf:2,fujiyamaStarter:starter,fujiyamaHalfScores:[h,null],fujiyamaSides:['high','low'],points,shotNo:n,judgeGeneration:n,lastJudgeToken:n,fujiyamaEightLocked:false,spectatorPaused:true});
     S.rules.turn=turn;
     S.balls=xyz.map(([id,x,y])=>a.makeBall(id,x,y*flip));
     const legal=a.fujiyamaPlanningLegalIds(S.balls,turn),before=M.points.join();
     document.getElementById('btnSpectatorPause').click();
     const end=performance.now()+55000;
     while(performance.now()<end){
      await new Promise(r=>setTimeout(r,40));
      if(M.spectatorPaused)throw Error('stopped '+M.aiReplanReason);
      if(M.lastJudgeToken>n&&S.mode==='idle'){
       const at=S.runEvents.findIndex(e=>e.type==='ball'&&(e.a===0||e.b===0)),ev=S.runEvents[at],first=ev?.a||ev?.b;
       const rail=S.runEvents.slice(0,at).filter(e=>e.type==='cushion'&&e.id===0).map(e=>e.rail);
       return {scene,flip,first,rail,score:M.points.slice(),shot:M.shotNo,exit:window.__fujiyamaCooperativeTrace?.exit366,ok:legal.includes(first)&&M.shotNo===n+1&&M.lastJudgeToken===n+1&&!M.fouls[turn]&&M.points[1-turn]===Number(before.split(',')[1-turn])};
      }
     }
     throw Error('no restart');
    }
    if(scene==='across'){
     Object.assign(M,{fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[4,3],null],fujiyamaSides:['high','low'],points:[2,3],shotNo:69,judgeGeneration:69,lastJudgeToken:69,spectatorPaused:true});
     S.balls=[[0, -1.1700571385788898, 0.5303774703621926], [8, 1.2120829117519538, 0.3734604363852791], [1, -0.8452333670699334, 0.2801862278570479], [2, -1.1307643452329752, 0.5721558887268416], [4, -1.1958236179785942, -0.07401441269999157], [6, -1.2338283066486884, 0.5555648790077209], [9, 1.2396517697177527, 0.053733068653054564], [10, 1.1200729475590556, 0.5406379874133295], [11, 1.241316699788023, 0.3178461316780505], [13, 1.1384275154401684, 0.20831509230761497], [14, 1.228664318265078, -0.17263320881135652]].map(([id,x,y])=>a.makeBall(id,x,y*flip));
     document.getElementById('btnSpectatorPause').click();
     const end=performance.now()+52000;
     while(performance.now()<end){
      await new Promise(r=>setTimeout(r,40));
      if(M.spectatorPaused)throw Error('stopped '+M.aiReplanReason);
      if(M.lastJudgeToken>69&&S.mode==='idle'){
       const at=S.runEvents.findIndex(e=>e.type==='ball'&&(e.a===0||e.b===0)),ev=S.runEvents[at],first=ev?.a||ev?.b;
       const rail=S.runEvents.slice(0,at).filter(e=>e.type==='cushion'&&e.id===0).map(e=>e.rail);
       return {scene,flip,first,rail,score:M.points.slice(),shot:M.shotNo,ok:[9,10,11,13,14].includes(first)&&rail.length>0&&M.shotNo===70&&M.lastJudgeToken===70&&M.turn===1&&!M.fouls[0]&&M.points.join()==='2,3'};
      }
     }
     throw Error('no restart');
    }
    if(scene==='leave'){
     M.points=[1,0]; M.shotNo=12;
     S.balls=[[0, 1.1100753, 0.4693389], [8, 1.1848233, -0.4442526], [1, -1.0075983, -0.0812389], [2, 0.9177454, 0.5685886], [3, -1.241425, 0.3175], [4, -1.0949837, 0.2202489], [5, -0.791977, -0.5660275], [7, -1.0581428, 0.3053398], [9, 0.3299547, -0.5498891], [10, 0.9655944, 0.5998422], [11, 1.0890962, 0.5872613], [12, 1.1931456, -0.5763135], [13, 0.7431099, -0.3210573], [14, 0.9525, -0.606425], [15, 1.0277146, 0.5375834]].map(([id,x,y])=>a.makeBall(id,x,y*flip));
     const t=performance.now(),deadline=t+1;
     C.token++; M.aiToken=C.token; Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline,startedAt:t,maxMs:1});
     const plans=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{token:C.token,turn:0,deadline});
     const p=plans[0],ms=Math.round(performance.now()-t),mark=window.__fujiyamaCooperativeTrace?.clearLeave364;
     if(!mark||!p?.prm||p.kind!=='fujiyama-safety'||!a.tournamentFinalPlanAudit(p,S.balls,0).ok||!p.selectionReason.includes('未確認'))throw Error('missing audited recovery '+JSON.stringify([ms,mark,p?.kind,p?.selectionReason]));
     let hits=0;
     for(const da of [-.08,0,.08])for(const sm of [.97,1,1.03]){
      const sim=a.simulateShot(S.balls,{...p.prm,aim:p.prm.aim+da*Math.PI/180,speed:p.prm.speed*sm},{dt:a.PH.DT,maxT:22,pathMode:'none'});
      const o=a.fujiyamaShotOutcome(S.balls,sim,0,a.fujiyamaPlanningLegalIds(S.balls,0));
      if(sim.stopped&&!o.adverse&&!o.foul&&o.first===8&&!o.continuation)hits++;
     }
     return {scene,flip,ms,hits,first:p.targetId,ok:hits===9&&p.targetId===8&&p.prm.speed===2.9};
    }
    if(['corner','auto','tight'].includes(scene)){
    Object.assign(M,{turn:0,mode:'spectator',fujiyamaRule:'osaka',fujiyamaHalf:1,fujiyamaStarter:0,
     fujiyamaHalfScores:[null,null],fujiyamaSides:['low','high'],points:[6,4],fujiyamaHandicap:[7,7],fujiyamaEightLocked:true,
     aiGrades:['god','god'],aiStyles:['balanced','balanced'],rackOver:false,optionPending:null,shotNo:35,matchTempo:'fast',judgeGeneration:35,lastJudgeToken:35,spectatorPaused:scene!=="auto",aiRescueCount:scene==="auto"?0:2,aiReplanCount:scene==="auto"?0:2});
    S.app='practice';S.mode='idle';S.rules={game:'fujiyama',turn:0,broken:true,ballInHand:false,fujiyamaOpeningContinuation:false};
    S.balls=[[0,1.1891702,.5812653],[5,-.552,.606425],[8,1.241425,.558],[9,1.241425,.3175],[10,1.241425,0],[11,1.1631702,scene==="tight"?.53036086:.5283029]].map(([id,x,y])=>a.makeBall(id,x,y*flip));
    if(scene==='auto')a.scheduleAI(0);
    else {
     document.getElementById('btnSpectatorPause').click();
     if(M.spectatorPaused||M.aiRescueCount||M.aiReplanCount)throw Error('resume did not reset');
    }
    const end=performance.now()+50000;
    while(performance.now()<end){
     await new Promise(r=>setTimeout(r,30));
     if(M.spectatorPaused)throw Error('repaused '+M.aiReplanReason);
     if(M.lastJudgeToken>35&&S.mode==='idle'){
      const at=S.runEvents.findIndex(e=>e.type==='ball'&&(e.a===0||e.b===0)),first=S.runEvents[at],
       rail=S.runEvents.slice(0,at).filter(e=>e.type==='cushion'&&e.id===0&&e.feature==='cushion').map(e=>e.rail);
      const res={scene,flip,ok:!!first&&(first.a||first.b)===5&&rail.length>0&&M.points.join()==='6,4'&&!M.fouls[0]&&!M.fujiyamaEightLocked&&M.turn===1&&M.lastJudgeToken===36&&M.shotNo===36,first:first?.a||first?.b,rail,turn:M.turn,judge:M.lastJudgeToken,lock:M.fujiyamaEightLocked,ms:null};
      if(scene!=='corner'||!res.ok)return res;
      const deadline=performance.now()+55000;
      while(performance.now()<deadline){
       await new Promise(r=>setTimeout(r,40));
       if(M.spectatorPaused)throw Error('reply paused');
       if(M.lastJudgeToken===37&&S.mode==='idle'){
        const hit=S.runEvents.find(e=>e.type==='ball'&&(!e.a||!e.b));
        return {...res,reply:hit?.a||hit?.b,score:M.points.slice(),next:M.turn,ok:!!hit&&M.shotNo===37&&M.points.join()==='6,4'&&!M.fouls[1]&&M.turn===0};
       }
      }
      throw Error('reply did not finish');
     }
    }
    throw Error('no next turn');
    }
    if(scene==='setup'||scene==='bankplay'){
     Object.assign(M,{raceTo:2,turn:1,fujiyamaHalf:2,fujiyamaStarter:1,fujiyamaHalfScores:[[2,4],null],fujiyamaSides:['high','low'],points:[3,1],fujiyamaEightLocked:false,shotNo:34,lastJudgeToken:34,judgeGeneration:34,spectatorPaused:false});
     S.rules.turn=1;
     S.balls=[[0, 1.0916224816288127, -0.5160732346678646], [8, -0.4875142163424042, -0.13491153003472964], [1, -0.9551098751544592, 0.07461246466302135], [3, -1.2302753647418185, 0.25981389387487247], [4, -1.241425, 0], [5, -1.2205867593508037, -0.15859448148897257], [6, -0.9525, -0.606425], [7, -0.9441237171703575, -0.40209670084837235], [10, 0.9525, 0.606425], [11, 1.18855472609999, 0.4296276350020392], [12, 1.24076017984754, 0.00038886076653645966], [13, 1.241425, -0.3175]].map(([id,x,y])=>a.makeBall(id,x,y*flip));
     if(scene==='bankplay'){
      a.scheduleAI(0);
      const limit=performance.now()+40000;
      while(performance.now()<limit){
       await new Promise(r=>setTimeout(r,40));
       const first=S.runEvents?.find(e=>e.type==='ball'&&(!e.a||!e.b));
       if(M.shotNo>=35&&first&&S.mode==='idle')return {scene,flip,ok:!M.fouls?.[1]&&M.shotNo===35&&M.lastJudgeToken===35&&(first.a||first.b)===5&&M.turn===1&&M.points.join()==='3,2',first:first.a||first.b,turn:M.turn,ms:null};
      }
      throw Error('no legal transition '+JSON.stringify([M.shotNo,M.turn,S.mode,M.aiBusy,M.judgeGeneration,M.lastJudgeToken,S.runEvents?.length,M.spectatorPaused]));
     }
     const start=performance.now(),deadline=start+3872;
     C.token++;M.aiToken=C.token;Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline,startedAt:start,maxMs:3872});
     const list=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{token:C.token,turn:1,deadline});
     const ms=Math.round(performance.now()-start),r=list[0];
     if(r?.setupBank?.hits!==9||r.targetId!==5||!a.tournamentFinalPlanAudit(r,S.balls,1).ok)throw Error('setup '+JSON.stringify([ms,flip,r?.targetId,r?.setupBank,window.__fujiyamaCooperativeTrace?.verticalBank]));
     let exact=0;
     for(const da of [-.025,0,.025])for(const sm of [.99,1,1.01]){
      const sim=a.simulateShot(S.balls,{...r.prm,aim:r.prm.aim+da*Math.PI/180,speed:r.prm.speed*sm},{dt:a.PH.DT,maxT:22,pathMode:'none'});
      const o=a.fujiyamaShotOutcome(S.balls,sim,1,a.fujiyamaPlanningLegalIds(S.balls,1));
      if(!sim.stopped||o.adverse||o.foul||o.first!==5||!o.continuation||!o.ownGoals.includes(5))throw Error('missed bank');
      if(a.fujiyamaPlanIntentMatches(r,o))exact++;
     }
     return {scene,flip,ms,ok:exact===r.setupBank.exact&&exact>=6,aim:r.prm.aim,speed:r.prm.speed,checks:9,exact};
    }
    if(scene==='escape'||scene==='handover'){
     Object.assign(M,{turn:1,fujiyamaHalf:2,fujiyamaStarter:1,fujiyamaHalfScores:[[1,4],null],fujiyamaSides:['high','low'],points:[0,0],fujiyamaEightLocked:true,shotNo:29,lastJudgeToken:29,judgeGeneration:29,spectatorPaused:false});
     S.rules.turn=1;
     S.balls=[[0, 0.9348313760764183, 0.5985748107129766], [8, 0, 0], [1, -0.635, 0.606425], [2, -0.9525, 0.606425], [3, -1.241425, 0.3175], [4, -1.241425, 0], [5, -1.241425, -0.3175], [6, -0.9525, -0.606425], [7, -0.635, -0.606425], [9, 0.635, 0.606425], [10, 1.135719704966753, 0.4480707876072045], [11, 1.241425, 0.3175], [12, 1.241425, 0], [13, 1.241425, -0.3175], [14, 0.9525, -0.606425], [15, -0.5627624572556695, 0.46181354893618204]].map(([id,x,y])=>a.makeBall(id,x,y*flip));
     if(scene==='handover'){
      a.scheduleAI(0);
      const limit=performance.now()+40000;
      while(performance.now()<limit){
       await new Promise(r=>setTimeout(r,40));
       const first=S.runEvents?.find(e=>e.type==='ball'&&(!e.a||!e.b));
       if(M.shotNo>=30&&first&&S.mode==='idle')return {scene,flip,ok:!M.fouls?.[1]&&M.shotNo===30&&M.lastJudgeToken===30&&(first.a||first.b)===6&&M.turn===0&&M.points.join()==='0,0',first:first.a||first.b,turn:M.turn,ms:null};
      }
      throw Error('no legal transition '+JSON.stringify([M.shotNo,M.turn,S.mode,M.aiBusy,M.judgeGeneration,M.lastJudgeToken,S.runEvents?.length,M.spectatorPaused]));
     }
     const start=performance.now(),deadline=start+3872;
     C.token++;M.aiToken=C.token;Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline,startedAt:start,maxMs:3872});
     const list=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{token:C.token,turn:1,deadline});
     const ms=Math.round(performance.now()-start),r=list[0];
     if(r?.jumpWindow?.samples?.length!==17||r.targetId!==6||!a.tournamentFinalPlanAudit(r,S.balls,1).ok)throw Error('ground '+JSON.stringify([ms,flip,S.pivot,list.map(p=>[p.kind,p.targetId,p.legalReturnSamples,p.verifiedTrials,p.robust,p.prm,p.ownReturnIds,p.opponentReturnIds,p.continuation,p.goalCount]),window.__fujiyamaCooperativeTrace?.jumpWindow]));
     for(const {da,sm} of [...r.jumpWindow.samples,{da:flip*(-.014281911007128657),sm:.9909019242180511}]){
      const sim=a.simulateShot(S.balls,{...r.prm,aim:r.prm.aim+da*Math.PI/180,speed:r.prm.speed*sm},{dt:a.PH.DT,maxT:22,pathMode:'none'});
      const o=a.fujiyamaShotOutcome(S.balls,sim,1,a.fujiyamaPlanningLegalIds(S.balls,1));
      if(!sim.stopped||o.adverse||o.foul||o.first!==6||!a.fujiyamaPlanIntentMatches(r,o))throw Error('bad contact');
     }
     return {scene,flip,ms,ok:true,aim:r.prm.aim,speed:r.prm.speed,checks:18};
    }
    if(scene==='close'||scene==='play'){
     Object.assign(M,{turn:1,fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[4,2],null],fujiyamaSides:['high','low'],points:[1,3],fujiyamaEightLocked:true,shotNo:34,lastJudgeToken:34,judgeGeneration:34,spectatorPaused:false});
     S.rules.turn=1;
     S.balls=[[0, -0.6537681593894099, -0.6029723172292577], [8, 0, 0], [1, -1.2102129085425024, 0.3789088663536964], [2, -0.9525, 0.606425], [3, -1.2020927270275716, 0.27558674825441715], [6, -0.6759562745733962, -0.5359142600049648], [9, 0.805591251875016, 0.2843459482344775], [11, 0.6029571082312237, -0.3902707332706227], [12, 0.7913267541158286, -0.4089507351493185], [13, 1.2397567805099312, -0.3214020432193603], [14, 0.9525, -0.606425], [15, 0.34188679100402714, -0.3607237071269668]].map(([id,x,y])=>a.makeBall(id,x,y*flip));
     if(scene==='play'){
      a.scheduleAI(0);
      const limit=performance.now()+40000;
      while(performance.now()<limit){
       await new Promise(r=>setTimeout(r,40));
       const first=S.runEvents?.find(e=>e.type==='ball'&&(!e.a||!e.b));
       if(M.shotNo>=35&&first&&S.mode==='idle')return {scene,flip,ok:!M.fouls?.[1]&&M.shotNo===35&&M.lastJudgeToken===35&&(first.a||first.b)===6&&M.turn===0&&M.points.join()==='1,3',first:first.a||first.b,turn:M.turn,ms:null};
      }
      throw Error('no legal transition '+JSON.stringify([M.shotNo,M.turn,S.mode,M.aiBusy,M.judgeGeneration,M.lastJudgeToken,S.runEvents?.length,M.spectatorPaused]));
     }
     const start=performance.now(),deadline=start+3872;
     C.token++;M.aiToken=C.token;Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline,startedAt:start,maxMs:3872});
     const [r]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{token:C.token,turn:1,deadline});
     const ms=Math.round(performance.now()-start);
     if(!r?.earlyContactFloor388?.complete||r.targetId!==6||!a.tournamentFinalPlanAudit(r,S.balls,1).ok)throw Error('close '+JSON.stringify([r?.kind,r?.targetId,ms,r?.selectionReason]));
     for(const da of [0,-.08,.08])for(const sm of [1,.97,1.03]){
      const sim=a.simulateShot(S.balls,{...r.prm,aim:r.prm.aim+da*Math.PI/180,speed:r.prm.speed*sm},{dt:a.PH.DT,maxT:22,pathMode:'none'});
      const o=a.fujiyamaShotOutcome(S.balls,sim,1,a.fujiyamaPlanningLegalIds(S.balls,1));
      if(!sim.stopped||o.adverse||o.foul||o.first!==6||!a.fujiyamaPlanIntentMatches(r,o))throw Error('bad contact');
     }
     return {scene,flip,ms,ok:true};
    }
    if(scene==='reset'){
     M.turn=S.rules.turn=1;M.points=[3,3];M.shotNo=M.lastJudgeToken=M.judgeGeneration=34;
     S.balls=[[0, -1.245614005, -0.582272891], [8, -0.816489808, -0.366947594], [2, 0.819195294, 0.301349518], [3, -1.241425, 0.3175], [4, -0.467319479, 0.13127607], [6, 0.514782881, 0.274395446], [10, 1.136142164, -0.575520842], [11, 0.221871255, 0.597400516], [13, 0.881067677, 0.185300355], [14, 0.8051294, 0.17433066]].map(([id,x,y])=>a.makeBall(id,x,y*flip));
     const start=performance.now(),deadline=start+3872;
     C.token++;M.aiToken=C.token;Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline,startedAt:start,maxMs:3872});
     const [r]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{token:C.token,turn:1,deadline});
     const ms=Math.round(performance.now()-start);
     if(r?.kind!=='fujiyama-pass-reset'||r.resetIds.join()!=2)throw Error('unexpected reset '+JSON.stringify([r?.kind,r?.resetIds,ms]));
     const k={...r,prm:{...r.prm,aim:r.prm.aim+flip*.64*Math.PI/180}};
     const audit=a.tournamentFinalPlanAudit(r,S.balls,1),bad=a.tournamentFinalPlanAudit(k,S.balls,1);
     const test=p=>{
      const sim=a.simulateShot(S.balls,p.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
      const o=a.fujiyamaShotOutcome(S.balls,sim,1,a.fujiyamaPlanningLegalIds(S.balls,1));
      if(!sim.stopped||o.foul||o.first!==8||!o.continuation||!o.nextEightLocked)throw Error('illegal or lost turn');
      return [o.opponentReturns.join(),a.fujiyamaPlanIntentMatches(r,o)];
     };
     const center=test(r),other=test(k);
     return {scene,flip,ms,center,other,ok:audit.ok&&!bad.ok&&center[0]==='2'&&center[1]&&other[0]==='4'&&!other[1]};
    }
    const layout=scene==="screen"?[[0,.99195,.5673],[8,0,0],[1,.96883,.51369],[3,-1.241425,.3175],[4,-1.241425,0],[5,-1.241425,-.3175],[6,-.9525,-.606425],[10,.94272,.60109],[11,.90791,.36708],[12,1.241425,0],[13,1.22823,-.30154],[14,.9525,-.606425]]:[[0, 1.18514075, -0.05601503], [8, -1.17908083, 0.16406423], [1, -0.96285068, 0.59958883], [2, -1.03501179, 0.56757964], [3, -1.08740636, -0.50521839], [4, -1.241425, 0], [5, -1.24102203, -0.31721897], [6, -0.9525, -0.606425], [7, 0.69401432, -0.60126627], [9, -0.50506493, 0.42883968], [10, 0.9525, 0.606425], [11, 1.23864461, 0.31158263], [12, 1.23943067, 0.11949891], [13, 1.240872, -0.03670734], [14, 0.9525, -0.606425], [15, -0.34488118, -0.37132729]];
    S.balls=layout.map(([id,x,y])=>a.makeBall(id,x,y*flip));
    if(scene!=='screen'){
     Object.assign(M,{points:[0,0],shotNo:9,lastJudgeToken:9,judgeGeneration:9,spectatorPaused:false});
     if(scene==='live'){
      if(M.judgeGeneration!==M.lastJudgeToken)throw Error('inconsistent fixture');a.scheduleAI(0);
      const limit=performance.now()+40000;
      while(performance.now()<limit){
       await new Promise(r=>setTimeout(r,40));
       const first=S.runEvents?.find(e=>e.type==='ball'&&(!e.a||!e.b));
       if(M.shotNo>=10&&first&&S.mode==='idle')return {scene,flip,ok:!M.fouls?.[0]&&M.shotNo===10&&M.lastJudgeToken===10&&(first.a||first.b)===4&&M.turn===1,first:first.a||first.b,turn:M.turn,ms:null};
      }
      throw Error('live did not settle '+JSON.stringify([M.shotNo,M.turn,S.mode,M.aiBusy,M.judgeGeneration,M.lastJudgeToken,S.runEvents?.length,M.spectatorPaused,window.__AI_COMMIT_TRACE__?.slice(-1)]));
     }
    }
    const start=performance.now(),deadline=start+3872;
    C.token++;M.aiToken=C.token;Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline,startedAt:start,maxMs:3872});
    const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{token:C.token,turn:0,deadline});
    if(!plan?.prm)throw Error('no plan '+JSON.stringify([flip,S.mode,S.rules.game,C.token,M.aiToken,performance.now()-start,window.__fujiyamaCooperativeTrace?.marks,window.__fujiyamaCooperativeTrace?.floorWhy,window.__FUJIYAMA_OPENING_TRACE__?.slice(-2)]));
    const audit=a.tournamentFinalPlanAudit(plan,S.balls,0),ms=performance.now()-start;
    const sim=a.simulateShot(S.balls,plan.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
    const o=a.fujiyamaShotOutcome(S.balls,sim,0,a.fujiyamaPlanningLegalIds(S.balls,0));
    if(scene==='jump'){
     if(plan.targetId!==4||plan.jumpWindow?.samples?.length!==17)throw Error('unexpected '+JSON.stringify([plan.kind,plan.targetId,ms,window.__fujiyamaCooperativeTrace?.jumpWindow?.tests?.length]));
     for(const z of plan.jumpWindow.samples){
      const g=a.simulateShot(S.balls,{...plan.prm,aim:plan.prm.aim+z.da*Math.PI/180,speed:plan.prm.speed*z.sm},{dt:a.PH.DT,maxT:22,pathMode:'none'});
      const t=a.fujiyamaShotOutcome(S.balls,g,0,a.fujiyamaPlanningLegalIds(S.balls,0));
      if(!g.stopped||t.continuation||t.A.pocketed.length||t.first!==4||t.foul||t.adverse||!a.fujiyamaPlanIntentMatches(plan,t))throw Error('bad window');
     }
    }
    return {scene,flip,ok:audit.ok&&sim.stopped&&!o.foul&&a.fujiyamaPlanIntentMatches(plan,o),ms:Math.round(ms),first:o.first};
   }""",[scene,flip])
   if 'title' in case:assert f'0.3.{ver}-preview' in case['title']
   print(profile,case,flush=True,file=__import__('sys').stderr)
   assert case['ok'] and (scene in ('priorTotal','clinch','notYet','totalShift','oldClock','lateClock','expiredClock','abortClock','shifted','kiss','drawbank','railturn','longrail','finishrail','slice','fine','near','draw','unlock','mouth','frozen','cross','cluster','pace','resumePace','across','corner','tight','auto','play','live','handover','bankplay') or case['ms']<=3872) and not errors,(case,errors)
   rows.append({'profile':profile,'state':state,'case':case})
  b.close()
print(json.dumps({'ok':True,'cases':len(rows),'rows':rows},ensure_ascii=False))
