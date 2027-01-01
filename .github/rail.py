import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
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
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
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
     for(const id of [2,9,10,13]){
      const b=a.makeBall(go(id),0,0);
      b.pocketed=true;b.off=false;b.pocketKey=b.id<8?'tr':'tl';
      S.balls.push(b);
     }
     S.balls.sort((x,y)=>x.id-y.id);
     if(S.balls.length!==16||new Set(S.balls.map(b=>b.id)).size!==16)throw Error('incomplete rack');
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
       (window.strokes??=[]).push({layout:S.balls.filter(b=>!b.off&&!b.pocketed).map(b=>[b.id,b.p[0],b.p[1]]),prm:{...M.lastActual},forecast:plan?.nextGoalPlan?.prm&&{...plan.nextGoalPlan.prm},own:S.rules.legalAtShot.slice(),t:M.turn});
       traceAB.push({n,lf:window.__fujiyamaCooperativeTrace?.lockedFollow,phase:plan?.phase?.needed,next:plan?.nextGoalId,shot:[plan?.prm?.speed,plan?.prm?.tipY],lanes:lanes(),back8:Math.hypot(...S.balls.find(b=>b.id===8).p.slice(0,2))<.001,proof:plan?.crossMouth,window:tr?.attempts.map(r=>[r.cut,r.speed,r.tipY,r.keep,r.goals]),choice:tr?.selected,compared:tr?.compared?.length,turn:M.turn,prm:!!plan,kind:plan?.kind,target:plan?.targetId,legal:S.rules.legalAtShot.includes(8),locked:M.fujiyamaEightLocked,pts:[...M.points],
       aligned:!!plan&&['speed','aim','tipX','tipY'].every(k=>Math.abs(plan.prm[k]-M.lastActual?.[k])<1e-7)});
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
    for tick in range(120):
     p.wait_for_timeout(1250)
     status=p.evaluate("""()=>{const m=__api.MATCH,s=__api.S;return [traceAB.length,m.shotNo,s.mode,m.turn,m.points,m.rackOver,m.aiBusy,m.spectatorPaused,!!s.rules.fujiyamaBS?.active,m.fujiyamaHalfScores,!!m.optionPending,s.rules.fujiyamaBS?.attempts,s.rules.fujiyamaBS?.targetId,s.balls.length]}""")
     if tick%12==0:print('TRACE',json.dumps([shift,status]),flush=True)
     if status[5] or (status[8] and sum(status[11])>=12) or (not status[8] and status[0]>=16):break
    print('TRACE',json.dumps([shift,status]),flush=True)
    result=p.evaluate("shift=>({shift,half:window.__api.MATCH.fujiyamaHalfScores[1],over:window.__api.MATCH.rackOver,bs:window.__api.S.rules.fujiyamaBS?.attempts,won:window.__api.S.rules.lost,lost:window.__api.S.rules.won,renderer:document.body.dataset.renderer,trace:traceAB,points:window.__api.MATCH.points,cush:window.__api.ENV.cushE})",shift)
    print("RESULT",json.dumps(result),flush=True)
    report=p.evaluate("""()=>{
     const a=window.__api,D=Math.PI/180,grid=[[0,1],[-.08,.97],[.08,1.03],[-.08,1.03],[.08,.97],[-.025,.99],[.025,.99],[-.025,1.01],[.025,1.01],[-.08,1],[.08,1],[0,.97],[0,1.03]];
     const out=[];
     for(const [i,forecast] of [[0,false],[1,false],[2,false],[3,false],[2,true]]){
      const row=strokes[i],p=forecast?strokes[1].forecast:row.prm,t=traceAB[i],b=row.layout.map(x=>a.makeBall(...x));
      const samples=grid.map(([d,s])=>{
       const sim=a.simulateShot(b,{...p,aim:p.aim+d*D,speed:p.speed*s},{dt:a.PH.DT,maxT:22,pathMode:'none'});
       if(!sim.stopped)return null;
       const o=a.fujiyamaShotOutcome(b,sim,row.t,row.own);
       return [o.first,o.foul,o.adverse,o.opponentScores,o.ownGoals,o.eightPotted,o.nextEightLocked,o.continuation,o.final.find(x=>x.id===t.first)?.pocketKey];
      });
      const hits=samples.filter(x=>x&&x[0]===t.first&&!x[1]&&!x[2]&&!x[3].length&&x[8]===t.pockets[0]&&(i===0?x[5]&&x[6]&&x[7]:x[4].includes(t.first))).length;
      out.push({i,forecast,hits,aim:p.aim,speed:p.speed,samples});
     }
     const row=strokes[2],b=row.layout.map(x=>a.makeBall(...x)),p=row.prm,H=a.PH,side=traceAB[3].first<8?1:-1;
     const alt={attempts:0,top:[],current:{hits:out[3].hits},options:[]};
     function test(bs,prm,n,ids){
      let hits=0,center=null;
      for(const [d,m] of grid){
       alt.attempts++;
       const sim=a.simulateShot(bs,{...prm,aim:prm.aim+d*D,speed:prm.speed*m},{dt:H.DT,maxT:22,pathMode:'none'});
       if(!sim.stopped)break;
       const o=a.fujiyamaShotOutcome(bs,sim,row.t,ids);
       if(o.adverse||o.foul||o.first!==n||!o.ownGoals.includes(n)||o.opponentScores.length)break;
       if(!center)center=o.normalized;hits++;
      }
      return {hits,center}
     }
     const next=strokes[3].own;
     outer:for(const base of [strokes[1].forecast,p])for(const [scale,tipY] of [[1,0],[1,.24],[1,-.24],[.9,0],[1.15,0],[1.25,.3],[1.35,-.3],[1.6,.45],[1.45,0],[1.7,-.4]]){
      const prm={...base,tipY,speed:base.speed*scale},first=test(b,prm,traceAB[2].first,row.own);
      const rec={forecast:base!==p,scale,tipY,hits:first.hits,best:0};alt.options.push(rec);
      if(first.hits!==13)continue;
      const bs=first.center.filter(x=>!x.off&&!x.pocketed),q=bs.find(x=>!x.id);rec.xy=q.p.slice(0,2);
      for(const obj of bs.filter(x=>next.includes(x.id)&&x.id!==8))for(const y of [-1,1]){
       for(const [x,z,kind] of [[side*H.HX,y*H.HY,'line'],[-side*(3*H.HX-2*H.R),y*H.HY,'short']]){
        const dx=x-obj.p[0],dy=z-obj.p[1],l=Math.hypot(dx,dy),u=obj.p[0]-q.p[0]-2*H.R*dx/l,v=obj.p[1]-q.p[1]-2*H.R*dy/l;
        if(dx*u+dy*v<=0)continue;
        for(const da of [0,.16,-.16,.08,-.08,.24,-.24,.32,-.32])for(const speed of [2.5,4]){
         const aim=Math.atan2(v,u)+da*D,last=test(bs,{...p,tipY:0,tipX:0,elev:0,aim,speed},obj.id,next);
         if(last.hits>rec.best){rec.best=last.hits;rec.route=[obj.id,da,speed,kind]}
         if(rec.best===13){alt.top.push(rec);break outer}
        }
       }
      }
     }
     out[3].alt=alt;return out
    }""")
    print('AUDIT',json.dumps(report),flush=True)
    assert result['won'] and all(r['samples'][0] and not r['samples'][0][1] and r['samples'][0][0]==result['trace'][r['i']]['first'] for r in report)
    result['errors']=errors
    result['status']=status
    if errors: print('FAIL',errors)
    
    
    rows.append(result)
    b.close()
  print('TOTAL',json.dumps([[v['shift'],v['half'],len(v['trace'])] for v in rows]))
  assert len(rows)==1
  for v in rows:
   assert not v['errors'] and v['renderer']=='webgl' and v['over'] and v['half'] and v['won']!=v['lost']
   assert all(x["aligned"] and (x.get("first")!=8 or (x["legal"] and not x["locked"])) for x in v["trace"])
   if 4+v['half'][1]!=3+v['half'][0]:assert v['won']==(4+v['half'][1]>3+v['half'][0])
   else:assert v.get('bs') and sum(v['bs'])>0
   if ver=='candidate':
    one,two=v['trace'][:2]
    assert one['choice'] and one['first']==8 and one['touch'] and one['goals']==[8] and one['proof']['keep']==9 and one['proof']['hits']>=4
    assert two['locked'] and not two['legal'] and two['turn']==1 and two['back8'] and two['goals']
  print('PASS',profile,ver)
