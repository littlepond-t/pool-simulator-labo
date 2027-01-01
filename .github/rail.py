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
  ver=group.split('_')[0]
  rate=4 if group=='slow' else 1
  for case in ['high' if profile=='desktop' else 'low']:
   dx=0 if group.endswith('center') else .0015
   dy=0
   for shift in [-.006]:
    dx=shift
    flip=-1 if group.endswith('mirror') else 1
    errors=[]
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    p.add_init_script('window.__auditTimeScale=10;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.394-preview.html' if ver=='base' else ver+'.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    p.locator('#modeSeg [data-m="spectator"]').click()
    p.wait_for_function('window.__api.MATCH.mode==="spectator"')
    if not p.evaluate('window.__api.MATCH.spectatorPaused'):p.evaluate("document.getElementById('btnSpectatorPause').click()")
    p.wait_for_function('window.__api.MATCH.spectatorPaused && window.__api.S.mode==="idle"',timeout=30000)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":rate})
    r=p.evaluate('''async ([flip,dx,dy,name])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=1,rev=['both','high'].includes(name),cap=6;
     const pair=(x,y)=>turn===1?[x,y]:[y,x],go=(i)=>rev&&i!==0&&i!==8?(i<8?i+8:i-8):i;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:name==='official'?'official':'osaka',fujiyamaHalf:name==='early'?1:2,fujiyamaStarter:1-turn,fujiyamaHalfScores:[name==='early'?[0,0]:pair(name==='level'?3:2,cap),null],fujiyamaSides:pair(rev?'low':'high',rev?'high':'low'),points:pair(1,3),fujiyamaHandicap:pair(7,cap),fujiyamaEightLocked:name!=='open',rackOver:false,shotNo:32,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     if(dx===0){M.fujiyamaHalfScores=[pair(4,2),null];M.fujiyamaHandicap=[4,4]}
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     Object.assign(M,{turn,fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[3,4],null],points:[3,1],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,shotNo:12});
     S.balls=[[0, 1.160681174, -0.395609103], [8, 1.178568921, -0.604343848], [1, -0.425969519, 0.536265508], [3, -1.143831129, 0.381312943], [4, -1.241425, 0], [5, -1.241425, -0.3175], [6, 0.868706873, 0.482260687], [7, 0.360053755, 0.351658448], [11, 1.126901813, 0.591116224], [12, 1.241425, 0], [14, 1.107029721, -0.491835131], [15, 0.634503538, -0.604860411]].map(([i,x,y])=>a.makeBall(go(i),rev?-x:x,flip*y));

     S.balls.find(b=>b.id===go(11)).p[0]+=rev?-dx:dx;
     const goal=[rev?-a.PH.HX:a.PH.HX,flip*a.PH.HY];
     const lanes=()=>{const blocker=S.balls.find(b=>b.id===go(11));
      return S.balls.filter(b=>go(b.id)>0&&go(b.id)<8&&!b.pocketed&&!b.off).filter(b=>{
        const dx=goal[0]-b.p[0],dy=goal[1]-b.p[1],len=Math.hypot(dx,dy);
        return !S.balls.some(c=>{if(c.id===b.id||!c.id||c.off||c.pocketed)return false;
         const u=Math.max(0,Math.min(1,((c.p[0]-b.p[0])*dx+(c.p[1]-b.p[1])*dy)/(len*len)));
         return Math.hypot(b.p[0]+u*dx-c.p[0],b.p[1]+u*dy-c.p[1])<2*a.PH.R})
      }).map(b=>b.id)};
     let n=12,mode=S.mode;window.traceAB=[];
     Object.defineProperty(S,'mode',{configurable:true,get(){return mode},set(v){
      if(v==='running'&&mode!=='running'&&n<28){
       const plan=M.aiPlan,tr=window.__fujiyamaCooperativeTrace?.crossMouth;
       if(n===13||n===14)(window.inputs??=[]).push({layout:S.balls.filter(b=>!b.off&&!b.pocketed).map(b=>[b.id,b.p[0],b.p[1]]),prm:{...plan.prm},own:S.rules.legalAtShot.filter(i=>i!==8),t:M.turn});
       traceAB.push({n,lanes:lanes(),back8:Math.hypot(...S.balls.find(b=>b.id===8).p.slice(0,2))<.001,proof:plan?.crossMouth,window:tr?.attempts.map(r=>[r.cut,r.speed,r.tipY,r.keep,r.goals]),choice:tr?.selected,compared:tr?.compared?.length,turn:M.turn,prm:!!plan,kind:plan?.kind,target:plan?.targetId,legal:S.rules.legalAtShot.includes(8),locked:M.fujiyamaEightLocked,pts:[...M.points],
       aligned:!!plan&&['speed','aim'].every(k=>Math.abs(plan.prm[k]-M.lastActual?.[k])<1e-7)});
      }
      mode=v
     }});
     Object.defineProperty(M,'shotNo',{configurable:true,get(){return n},set(v){
      if(v===n+1&&n<28&&traceAB.length){
       const hits=S.runEvents.filter(e=>e.type==='ball'&&(e.a===0||e.b===0)).map(e=>e.a||e.b);
       const ball=S.balls.find(b=>b.id===go(11));
       Object.assign(traceAB.at(-1),{pockets:S.runEvents.filter(t=>t.type==='pocket').map(t=>t.pocketKey),first:hits[0],touch:hits.includes(go(11)),displacement:Math.hypot(ball.p[0]-(rev?-1:1)*(1.126901813+dx),ball.p[1]-flip*.591116224),goals:S.runEvents.filter(e=>e.type==='pocket').map(e=>e.id)});
      }n=v;
     }});
     M.aiBusy=false;a.scheduleAI(0)
    }''',[flip,dx,dy,case])
    p.wait_for_function("()=>window.__api.MATCH.rackOver || traceAB.length>=4 && !!traceAB[3].goals",timeout=175000)
    result=p.evaluate("shift=>({shift,half:window.__api.MATCH.fujiyamaHalfScores[1],over:window.__api.MATCH.rackOver,won:window.__api.S.rules.lost,lost:window.__api.S.rules.won,renderer:document.body.dataset.renderer,trace:traceAB,points:window.__api.MATCH.points,cush:window.__api.ENV.cushE})",shift)
    print("RESULT",json.dumps(result),flush=True)
    assert not errors
    z=p.evaluate("""()=>{
     const a=window.__api,H=a.PH,D=Math.PI/180,[base,chosen]=inputs,side=base.own[0]<8?1:-1;
     const fire=(b,p,ids)=>{const sim=a.simulateShot(b,p,{dt:H.DT,maxT:22,pathMode:'none'});if(!sim.stopped)return null;
       const o=a.fujiyamaShotOutcome(b,sim,base.t,ids);
       return !o.adverse&&!o.foul&&!o.opponentScores.length&&o.ownGoals.includes(o.first)?o:null};
     const read=(b,ids)=>{
      const q=b.find(o=>!o.id);let best=0,num=0,what=null;
      for(const o of b.filter(o=>o.id===Math.max(...ids)&&ids.includes(o.id)&&!o.off&&!o.pocketed))for(const y of [1,-1]){
       for(const [x,z] of [[side*H.HX,y*H.HY]]){
        const dx=x-o.p[0],dy=z-o.p[1],l=Math.hypot(dx,dy),u=o.p[0]-q.p[0]-2*H.R*dx/l,v=o.p[1]-q.p[1]-2*H.R*dy/l;
        if(dx*u+dy*v<=0)continue;
        for(const da of [.16*side,.24*side,.32*side,.4*side,.48*side,.56*side,.64*side,.08*side,0,-.16*side,-.24*side])for(const speed of [2,3]){
         let hits=0;
         for(const [d,k] of [[0,1],[-.08,.97],[.08,1.03],[-.08,1.03],[.08,.97],[-.025,.99],[.025,.99],[-.025,1.01],[.025,1.01],[-.08,1],[.08,1],[0,.97],[0,1.03]]){
          num++;const prm={...base.prm,aim:Math.atan2(v,u)+(da+d)*D,speed:speed*k,elev:0,tipX:0,tipY:0};
          const r=fire(b,prm,ids);if(!r||r.first!==o.id)break;hits++;
         }
         if(hits>best){best=hits;what=[o.id,da,speed]}
         if(best===13)return {best,num,what}
        }
       }
      }return {best,num,what}
     };
     const b=base.layout.map(x=>a.makeBall(...x)),actual=read(chosen.layout.map(x=>a.makeBall(...x)),chosen.own);
     const grid=[[0,1],[-.08,.97],[.08,1.03],[-.08,1.03],[.08,.97],[-.025,.99],[.025,.99],[-.025,1.01],[.025,1.01],[-.08,1],[.08,1],[0,.97],[0,1.03]], rows=[];
     for(const [scale,tipY] of [[1,base.prm.tipY],[1.65,.5],[1.6,.5]]){
      const series=[];
      for(const [delta,ratio] of grid){
       const outcome=fire(b,{...base.prm,tipY,aim:base.prm.aim+delta*D,speed:base.prm.speed*scale*ratio},base.own);
       if(!outcome||outcome.first!==traceAB[1].first){series.push([delta,ratio,false]);continue}
       const live=outcome.normalized.filter(x=>!x.off&&!x.pocketed),ids=base.own.filter(i=>!outcome.ownGoals.includes(i));
       const next=read(live,ids);
       series.push([delta,ratio,true,next.best,next.what,live.find(x=>!x.id).p.slice(0,2),next.num]);
      }
      rows.push({scale,tipY,series,goals:series.filter(x=>x[2]).length,robust:series.filter(x=>x[3]===13).length});
     }
     return {actual,rows,baseSpeed:base.prm.speed}
    }""")
    print('GRID',json.dumps(z),flush=True)
    assert len(z['rows'])==3 and all(len(x['series'])==13 for x in z['rows'])
    assert z['rows'][0]['series'][0][3]==z['actual']['best']
    assert not errors and result['trace'][0]['choice'] and result['trace'][1]['aligned'] and result['trace'][1]['locked']
    b.close()
  print("PASS",profile,ver)
