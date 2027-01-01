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
  rate=3 if group.endswith('load') else 1
  for case in ['high' if profile=='desktop' else 'low']:
   dx=0 if group.endswith('center') else .0015
   dy=0
   for shift in ([1,2] if group.endswith('match') else [3,4]):
    dx=shift
    flip=-1 if shift%2==0 else 1
    errors=[]
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    p.add_init_script('window.__auditTimeScale=10;let seed=105562; Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);')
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
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=0,rev=name==='high',cap=6;
     const pair=(x,y)=>turn===1?[x,y]:[y,x],go=(i)=>rev&&i!==0&&i!==8?(i<8?i+8:i-8):i;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:name==='official'?'official':'osaka',fujiyamaHalf:name==='early'?1:2,fujiyamaStarter:1-turn,fujiyamaHalfScores:[name==='early'?[0,0]:pair(name==='level'?3:2,cap),null],fujiyamaSides:pair(rev?'low':'high',rev?'high':'low'),points:pair(1,3),fujiyamaHandicap:pair(7,cap),fujiyamaEightLocked:name!=='open',rackOver:false,shotNo:32,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     if(dx===0){M.fujiyamaHalfScores=[pair(4,2),null];M.fujiyamaHandicap=[4,4]}
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     Object.assign(M,{turn,fujiyamaHalf:2,fujiyamaRule:'osaka',fujiyamaStarter:1,fujiyamaHalfScores:[[4,2],null],points:[2,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:dx>2,shotNo:12});
     const H=a.PH,dist=.19,x=dx>2?.96:1,y=dx>2?.36:.45,hx=H.HX-x,hy=H.HY-y,d=Math.hypot(hx,hy);
     const u=Math.atan2(y-.28-2*H.R*hy/d,x-.56-2*H.R*hx/d),padding=(dx>2?-1:1)*2.034*H.R;
     const X=.56+dist*Math.cos(u)-padding*Math.sin(u),Y=.28+dist*Math.sin(u)+padding*Math.cos(u);
     S.balls=[[0,.56+(dx>2?.001:0),.28],[8,-1.12,-.043],[5,x,y],[4,-1.232,-.18],[1,-1.232,.15],[6,-1.232,.03],[7,-1.232,-.09],[11,-1.13,.248],[13,-1.13,-.154],[14,X,Y],[15,-1.127,.042]].map(([i,x,y])=>a.makeBall(go(i),rev?-x:x,flip*y));
     for(const id of [2,3,9,10,12]){
      const b=a.makeBall(go(id),0,0);
      b.pocketed=true;b.off=false;b.pocketKey=b.id<8?'tr':'tl';S.balls.push(b);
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
       traceAB.push({n,reference:go(5),board:S.balls.map(b=>[b.id,...b.p,!!b.pocketed,b.pocketKey]),legalSet:S.rules.legalAtShot,close:!!plan?.aggregateDirect,details:window.__fujiyamaCooperativeTrace?.aggregateDirect,lf:window.__fujiyamaCooperativeTrace?.lockedFollow,phase:plan?.phase?.needed,next:plan?.nextGoalId,shot:[plan?.prm?.speed,plan?.prm?.tipY],lanes:lanes(),back8:Math.hypot(...S.balls.find(b=>b.id===8).p.slice(0,2))<.001,proof:plan?.crossMouth,window:tr?.attempts.map(r=>[r.cut,r.speed,r.tipY,r.keep,r.goals]),choice:tr?.selected,compared:tr?.compared?.length,turn:M.turn,prm:!!plan,kind:plan?.kind,target:plan?.targetId,legal:S.rules.legalAtShot.includes(8),locked:M.fujiyamaEightLocked,pts:[...M.points],
       aligned:!!plan&&['speed','aim','tipX','tipY'].every(k=>Math.abs(plan.prm[k]-M.lastActual?.[k])<1e-7)});
      }
      mode=v
     }});
     Object.defineProperty(M,'shotNo',{configurable:true,get(){return n},set(v){
      if(v===n+1&&n<28&&traceAB.length){
       const hits=S.runEvents.filter(e=>e.type==='ball'&&(e.a===0||e.b===0)).map(e=>e.a||e.b);
       const ball=S.balls.find(b=>b.id===go(11));
       const ev=S.runEvents,i=ev.findIndex(e=>e.type==='ball'&&(!e.a||!e.b)),j=ev.findIndex(e=>e.type==='pocket'&&e.id===go(5));
       Object.assign(traceAB.at(-1),{clean:i>=0&&j>i&&!ev.slice(0,i).some(e=>e.type==='cushion'&&!e.id)&&!ev.slice(i+1,j).some(e=>(e.type==='ball'&&(e.a===go(5)||e.b===go(5)))||(e.type==='cushion'&&e.feature==='cushion'&&e.id===go(5))),pockets:S.runEvents.filter(t=>t.type==='pocket').map(t=>t.pocketKey),first:hits[0],touch:hits.includes(go(11)),displacement:Math.hypot(ball.p[0]-(rev?-1:1)*(1.126901813+dx),ball.p[1]-flip*.591116224),goals:S.runEvents.filter(e=>e.type==='pocket').map(e=>e.id)});
      }n=v;
     }});
     M.aiBusy=false;a.scheduleAI(0)
    }''',[flip,dx,dy,case])
    for tick in range(168):
     p.wait_for_timeout(1250)
     status=p.evaluate("""()=>{const m=__api.MATCH,s=__api.S;return [traceAB.length,m.shotNo,s.mode,m.turn,m.points,m.rackOver,m.aiBusy,m.spectatorPaused,!!s.rules.fujiyamaBS?.active,m.fujiyamaHalfScores,!!m.optionPending,s.rules.fujiyamaBS?.attempts,s.rules.fujiyamaBS?.targetId,s.balls.length]}""")
     if status[5] or status[1]>=32:break
    result=p.evaluate("shift=>({shift,half:window.__api.MATCH.fujiyamaHalfScores[1],over:window.__api.MATCH.rackOver,bs:window.__api.S.rules.fujiyamaBS?.attempts,won:window.__api.S.rules.lost,lost:window.__api.S.rules.won,renderer:document.body.dataset.renderer,trace:traceAB,points:window.__api.MATCH.points,cush:window.__api.ENV.cushE})",shift)
    one=result['trace'][0]
    print('FINISH',shift,len(result['trace']),result['over'],result['won'],result['lost'],result['bs'],flush=True)
    print('TEST',shift,hashlib.sha256(json.dumps([one.pop('board'),one.pop('legalSet'),result['cush']]).encode()).hexdigest()[:24],one.get('kind'),one.get('first'),one.get('goals'),one.get('clean'),one['close'],one['aligned'],[(t.get('turn'),t.get('first'),t.get('goals')) for t in result['trace'][1:3]],result['over'],result['half'],flush=True)
    result['errors']=errors
    result['status']=status
    if errors: print('FAIL',errors)
    
    
    rows.append(result)
    b.close()
  print('TOTAL',json.dumps([[v['shift'],v['half'],len(v['trace'])] for v in rows]))
  assert len(rows)==2
  for v in rows:
   assert not v['errors'] and v['renderer']=='2d' and v['trace']
   one=v['trace'][0]
   assert one['aligned'] and v['over'] and v['won']!=v['lost']
   if ver=='candidate':
    assert one['close'] and one['clean'] and one['details']['choice']==one['first']==one['target']==one['reference']
    assert one['goals']==[one['first']] and v['lost'] and not v['won'] and v['over'] and v['half']==[3,3] and len(v['trace'])==1
  print('PASS',profile,ver)
