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
  ver,group=group.split('_')
  rate=4 if group=='slow' else 1
  for case in {'finish':['low','high','swap','both'],'slow':['low','both'],'exclude':['official','early','level','split']}[group]:
   dx=0
   dy=0
   for flip in (1,-1):
    errors=[]
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.395-preview.html' if ver=='base' else ver+'.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":rate})
    r=p.evaluate('''async ([flip,dx,dy,name,extra])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=['swap','both'].includes(name)?1:0,rev=['both','high'].includes(name),cap=4;
     const pair=(x,y)=>turn===0?[x,y]:[y,x],go=(i)=>rev&&i!==0&&i!==8?(i<8?i+8:i-8):i;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:name==='official'?'official':'osaka',fujiyamaHalf:name==='early'?1:2,fujiyamaStarter:1-turn,fujiyamaHalfScores:[name==='early'?[0,0]:(name==='level'?pair(4,4):pair(4,2)),null],fujiyamaSides:pair(rev?'low':'high',rev?'high':'low'),points:pair(2,1),fujiyamaHandicap:pair(4,4),fujiyamaEightLocked:['both','high'].includes(name),rackOver:false,shotNo:32,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.pivot=.2;S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0,-.407928,.313002],[8,0,0],[1,1.128323,.383825],[3,1.101593,.082629],[4,-1.22096,.023392],[5,1.147346,.45809],[6,-1.034589,-.294861],[7,-.825572,.449231],[9,1.240597,.536231],[10,1.171837,.343748],[12,1.125925,-.300941],[13,1.104301,-.247995],[15,1.225491,.610261]].map(([i,x,y])=>a.makeBall(go(i),rev?-x:x,flip*y));
     const ball=S.balls.find(x=>x.id===go(12));
     ball.p[0]+=name==="split"?.035:0;ball.p[1]+=dy*flip;
     a.ENV.shaftKey=M.aiShafts[turn];const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
     Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+3872,startedAt:start,maxMs:3872});
     const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
     if(!plan)return {empty:true};
     const audit=a.tournamentFinalPlanAudit(plan,S.balls,turn);
     const sim=a.simulateShot(S.balls,plan.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
     const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
     const clean=sim.stopped&&!o.adverse&&!o.foul&&o.first===plan.targetId;
     const z=plan.aggregatePath;
     const contacts=sim.events.filter(e=>e.type==='ball').map(e=>[e.a,e.b]);
     const rail=sim.events.find(e=>e.id===go(12)&&e.feature==='cushion');
     const checked=!!z&&z.contact===go(13)&&z.id===go(12)&&z.rows?.length===13&&z.rows.every(x=>x.contact===go(13)&&x.scorer===go(12));
     const route=contacts[0]?.includes(go(13))&&contacts[1]?.includes(0)&&contacts[1]?.includes(go(12))&&rail?.rail===(rev?'-x':'+x');
     const details={samples:window.__fujiyamaCooperativeTrace?.aggregateDirect,ok:audit.ok,checked,route,clean,kind:plan.kind,first:o.first,active:ids.includes(o.first),flat:!!z?.contact,win:!!plan.winningShot,bad:!!(o.adverse||o.foul),hits:z?.rows?.length||0,ms:Math.round(performance.now()-start)};
     const objective=sim.stopped&&!o.adverse&&!o.foul&&o.ownGoals.length>0;
     let mode=S.mode;
     Object.defineProperty(S,'mode',{configurable:true,get(){return mode},set(v){
      if(v==='running'&&mode!==v){
       const expected=go(13)+'番に当ててから手球で'+go(12)+'番を動かし、短クッション経由';
       const msg=document.querySelector('#advMsg').textContent;
       window.observed=[M.aiDecision?.includes(expected),msg.includes(expected),msg.includes('撞き誤差の許容幅は未確認'),M.lastActual?.speed];
      }mode=v;
     }});
     if(['low','high','swap','both'].includes(name))await a.executeAIPlan(plan,token,false,turn);
     return {...details,objective};
    }''',[flip,dx,dy,case,True])
    assert not errors and r.get('ok') and not r['bad'] and r['active']
    if r['flat']:assert r['hits']==13
    print('PLAN',ver,case,flip,r,flush=True)
    if group=='exclude':
     assert not r['flat']
     
    else:
     p.wait_for_function('window.__api.MATCH.shotNo>=33||window.__api.MATCH.rackOver',timeout=45000)
     state=p.evaluate('()=>{const {S:s,MATCH:m}=window.__api;return [m.rackOver,m.fujiyamaHalfScores,!!s.rules.won,!!s.rules.lost]}')
     msg=p.evaluate('window.observed')
     print('CHECK',case,flip,msg,flush=True)
     print('RES',case,flip,state,flush=True)
     swap=case in ['swap','both']
     if ver=='candidate':
      assert r['clean'] and r['objective'] and r['route'] and r['first']==(5 if case in ['high','both'] else 13) and r['checked'] and r['win'] and r['hits']==13 and not errors
      assert msg and msg[:3]==[True,True,False]
      assert state==[True,[[2,4] if swap else [4,2],[1,3] if swap else [3,1]],not swap,swap]
     else:assert not r['checked']
    b.close()
print('PASS',ver,group)
