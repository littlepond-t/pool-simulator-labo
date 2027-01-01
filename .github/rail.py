import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  b.close()
  import sys,hashlib
  import random
  group=sys.argv[2]
  ver='candidate'
  rate=4 if group=='slow' else 1
  for case in (['low'] if profile=='mobile' else ['both']):
   dx=0 if group=='half' else .001
   dy=0
   for flip in (-1,):
    errors=[]
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.394-preview.html' if ver=='base' else ver+'.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    p.evaluate("document.querySelector('#seedInput').value=865047")
    p.locator('#modeSeg [data-m="spectator"]').click()
    p.wait_for_function('window.__api.MATCH.mode==="spectator"')
    if not p.evaluate('window.__api.MATCH.spectatorPaused'):p.evaluate("document.getElementById('btnSpectatorPause').click()")
    p.wait_for_function('window.__api.MATCH.spectatorPaused && window.__api.S.mode==="idle"',timeout=30000)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":rate})
    r=p.evaluate('''async ([flip,dx,dy,name])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=['swap','both'].includes(name)?0:1,rev=['both','high'].includes(name),cap=6;
     const pair=(x,y)=>turn===1?[x,y]:[y,x],go=(i)=>rev&&i!==0&&i!==8?(i<8?i+8:i-8):i;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:name==='official'?'official':'osaka',fujiyamaHalf:name==='early'?1:2,fujiyamaStarter:1-turn,fujiyamaHalfScores:[name==='early'?[0,0]:pair(name==='level'?3:2,cap),null],fujiyamaSides:pair(rev?'low':'high',rev?'high':'low'),points:pair(1,3),fujiyamaHandicap:pair(7,cap),fujiyamaEightLocked:name!=='open',rackOver:false,shotNo:32,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     if(dx===0){M.fujiyamaHalfScores=[pair(4,2),null];M.fujiyamaHandicap=[4,4]}
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0, -0.65548, 0.065224], [8, 0, 0], [1, -0.635, 0.606425], [3, -0.392523, 0.471393], [4, -1.241425, 0], [6, -0.39483, -0.578722], [10, 0.856225, 0.557314], [11, -0.745174, 0.414795], [12, 1.241425, 0], [13, 1.241425, -0.3175], [14, 0.9525, -0.606425], [15, 0.397118, 0.58551]].map(([i,x,y])=>a.makeBall(go(i),rev?-x:x,flip*y));
     const ball=S.balls.find(x=>x.id===go(3));
     ball.p[0]+=rev?-dx:dx;ball.p[1]+=dy*flip;
     a.ENV.shaftKey=M.aiShafts[turn];const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
     Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+3872,startedAt:start,maxMs:3872});
     const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
     if(!plan)return {empty:true};
     const audit=a.tournamentFinalPlanAudit(plan,S.balls,turn);
     const sim=a.simulateShot(S.balls,plan.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
     const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
     const clean=sim.stopped&&!o.adverse&&!o.foul&&o.first===plan.targetId;
     const z=plan.reducedBank556;
     const checked=plan.prm.speed===4.0&&!!z?.flatRead&&z.samples.length===13&&z.samples.every(x=>x.matched&&x.score&&x.first===3);
     const rails=sim.events.filter(e=>e.id===go(3)&&e.feature==='cushion').map(e=>e.rail);
     const pk=sim.events.find(e=>e.id===go(3)&&e.type==='pocket')?.pocketKey;
     const route=rails.length===1&&rails[0]===(flip===1?'+y':'-y')&&pk===(rev?(flip===1?'tl':'bl'):(flip===1?'tr':'br'));
     const trim=z?.flatRead&&Math.abs(z.offset)>.0001&&plan.selectionReason.includes('微調整');
     const details={offset:z?.offset,adjusted:plan.selectionReason?.includes('微調整'),route,trim,ok:audit.ok,clean,checked,first:o.first,kind:plan.kind,locked:!ids.includes(8),active:ids.includes(o.first),scored:o.ownGoals.includes(go(3))};
     details.flat=!!z?.flatRead;details.ms=Math.round(performance.now()-start);
     details.win=!!plan.winningShot;
     details.bad=o.adverse||!!o.foul;
     details.hits=z?.samples?.filter(p=>p.matched).length||0;
     details.input=M.fujiyamaRule;
     const objective=sim.stopped&&!o.adverse&&!o.foul&&o.ownGoals.length>0;
     const trace=window.__fujiyamaCooperativeTrace.reducedBank556;
     const alt=trace?.probes?.find(x=>x.flatRead&&x.id===go(3));
     const trials=[];
     if(alt)for(const speed of [3.9,3.8,4,4.1,3.6])for(const d of Array.from({length:25},(_,i)=>(i-12)*.004)){
      let count=0,fail=null;
      for(const [da,m] of [[0,1],[-.08,.97],[.08,1.03],[.08,.97],[-.08,1.03],[-.08,1],[.08,1],[0,.97],[0,1.03],[-.025,.99],[.025,.99],[-.025,1.01],[.025,1.01]]){
       const sim=a.simulateShot(S.balls,{...alt.prm,aim:alt.prm.aim+(da+d)*Math.PI/180,speed:speed*m},{dt:a.PH.DT,maxT:22,pathMode:'none'});
       const v=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
       const seq=sim.events.filter(e=>e.feature==='cushion'&&e.id===go(3)).map(e=>e.rail);
       const pot=sim.events.find(e=>e.type==='pocket'&&e.id===go(3));
       if(!sim.stopped||v.adverse||v.first!==go(3)||!v.ownGoals.includes(go(3))||seq.length!==1||seq[0]!== (flip===1?'+y':'-y')||pot?.pocketKey!==(rev?(flip===1?'tl':'bl'):(flip===1?'tr':'br'))){fail=[da,m,seq,pot?.pocketKey];break}
       count++;
      }
      trials.push([speed,d,count,fail])
     }
     return {profile:a.ENV.cushE,first:o.first,won:objective,seen:trace?.probes?.filter(t=>t.flatRead).map(t=>[t.id,t.prm.speed,t.offset,t.samples.length,t.samples.at(-1)?.da,t.samples.at(-1)?.score]),alt:alt?.samples?.length,orig:trials[0],best:trials.sort((x,y)=>y[2]-x[2]).slice(0,4),full:trials.filter(t=>t[2]===13).length};
    }''',[flip,dx,dy,case])
    print("PROBE",json.dumps(r),flush=True)
    assert not errors and r.get('alt')
    b.close()
  print("PASS",profile)
