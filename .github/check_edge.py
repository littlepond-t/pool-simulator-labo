import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
  w,h={'mobile':(320,568),'desktop':(1364,936),'portrait':(375,812),'landscape':(844,390)}[profile]
  opts={'viewport':{'width':w,'height':h}}
  if profile!='desktop':opts.update(device_scale_factor=2,is_mobile=True,has_touch=True)
  b.close()
  rate=int(__import__('sys').argv[2]);old={}
  for ver in ('control','test'):
   shown=0
   import random
   rng=random.Random([457901,718211,931523,231741,564357,316173][4])
   span=.00035
   for i in range(6):
    dx,dy=rng.uniform(-span,span),rng.uniform(-span,span)
    if i not in ([4] if profile=='landscape' else [1,4]):continue
    flip=1 if profile=="mobile" else -1
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    errors=[];p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('baseline.html' if ver=='control' else 'candidate.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    if profile=='landscape':p.locator('#rpLandscapeAdjust').click()
    p.locator('#modeSeg [data-m="spectator"]').click(timeout=15000)
    p.evaluate("()=>{if(!window.__api.MATCH.spectatorPaused)document.getElementById('btnSpectatorPause').click()}")
    p.wait_for_function("window.__api.MATCH.spectatorPaused && document.body.classList.contains('v6-mode-spectator') && window.__api.S.mode==='idle'", timeout=20000)
    if profile=='landscape':p.wait_for_timeout(500)
    if profile=='landscape' and not p.locator('#rpLandscapeSheet').is_visible():p.locator('#rpLandscapeAdjust').click()
    if profile=='landscape':p.locator('#shotReviewDock').scroll_into_view_if_needed()
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":4 if rate==4 else 1})
    r=p.evaluate('''async ([flip,dx,dy,idx])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=1;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:1,fujiyamaStarter:1,fujiyamaHalfScores:[null,null],fujiyamaSides:['low','high'],points:[2,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:true,rackOver:false,shotNo:42,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0, 0.9973914807+dx, 0.5938795689+dy], [8, 0, 0], [1, -1.1911349361, -0.0788148546], [2, 1.0340367357, -0.3722600363], [4, -1.2364700229, -0.0207734435], [5, -1.241425, 0.3175], [6, -1.1930294255, -0.588271499], [11, 1.241425, 0.3175], [12, 1.2313887595, -0.1134926397], [13, 1.0262207363, 0.5358990135], [15, 1.1906950096, 0.0512895113]].map(([i,x,y])=>a.makeBall(i,x,flip*y));
     const prev=a.ENV.shaftKey;a.ENV.shaftKey=M.aiShafts[turn];
     const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
     Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+(idx===4?5600:3872),startedAt:start,maxMs:idx===4?5600:3872});
     const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
     if(!plan)return {empty:true};
     const think=Math.round(performance.now()-start);const audit=a.tournamentFinalPlanAudit(plan,S.balls,turn);
     const sim=a.simulateShot(S.balls,plan.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
     const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
     const clean=sim.stopped&&!o.adverse&&!o.foul&&o.first===plan.targetId;
     const proof=plan.lockedRail392;
     const checked=proof?.samples?.length===9&&proof.exposed===proof.samples.filter(x=>x.risk).length;
     const details={ok:audit.ok,clean,checked,first:o.first,kind:plan.kind,locked:!ids.includes(8),active:ids.includes(o.first),passed:!o.continuation,risk:proof?.exposed};
     details.think=think;details.ms=Math.round(performance.now()-start);
     details.offered=o.continuation;
     details.clear=o.ownGoals.length;
     details.flags=[!!plan.legalContactFloor,plan.verifiedTrials,plan.escapeContactTrials,!!plan.emergencyResolved,!!plan.earlyContactFloor388,!!plan.screenedThinDefence386];
     details.steps=window.__fujiyamaCooperativeTrace?.marks?.slice(-3).map(m=>m.label);
     details.bad={};details.fouled=0;details.legal=0;details.cold=0;
     for(const d of [0,-.08,.08])for(const k of [1,.97,1.03]){
      const q={...plan.prm,aim:plan.prm.aim+d*Math.PI/180,speed:plan.prm.speed*k};
      const w=a.simulateShot(S.balls,q,{dt:a.PH.DT,maxT:22,pathMode:'none'});
      const v=a.fujiyamaShotOutcome(S.balls,w,turn,ids);
      if(v.foul||v.adverse||!w.stopped){
       details.fouled++;
       const key=v.foulReasons?.join(',')||'adverse';details.bad[key]=1+(details.bad[key]||0);
      }
      if(w.stopped&&!v.foul&&!v.adverse&&v.first===o.first){details.legal++;if(!v.continuation&&!v.A.pocketed.length)details.cold++}
     }
     details.reject=window.__fujiyamaCooperativeTrace?.railFallbackFouls;
     details.reason=plan.selectionReason?.includes('最初の守備');
     details.exit=!!proof?.exit;
     const at=sim.events.findIndex(e=>e.type==='ball'&&(!e.a||!e.b));
     details.rails=sim.events.slice(0,at).filter(e=>e.type==='cushion'&&e.id===0).map(e=>e.rail);
     details.explain=plan.selectionReason?.includes('球間');
     
     const has=x=>x.includes('9条件中'+details.fouled+'件がファウル');
     details.proof=plan.escapeSpread?.rows?.length||0;
     const view=document.getElementById('shotReviewDecision');window.checkView=[];
     const table=()=>[...document.querySelectorAll('canvas')].map(x=>x.getBoundingClientRect()).sort((x,y)=>y.width*y.height-x.width*x.height).slice(0,1).map(x=>[x.x,x.y,x.width,x.height])[0];
     window.beginBox=table();
     window.track={frames:0,diff:0,start:window.beginBox};const watchTable=()=>{
      const now=table();track.frames++;
      if(JSON.stringify(now)!==JSON.stringify(window.beginBox)){track.diff++;track.last=now;}
      if(M.shotNo<44)requestAnimationFrame(watchTable)
     };requestAnimationFrame(watchTable);
     window.aDetail=[];let value=M.shotNo;
     Object.defineProperty(M,'shotNo',{configurable:true,get:()=>value,set:n=>{
       if(n===value+1){let hit=S.runEvents?.find(e=>e.type==='ball'&&(!e.a||!e.b));window.aDetail.push([n,M.turn,hit?.a||hit?.b,!!S.rules.legalAtShot?.includes(8)])}
       value=n;
     }});
     const measure=(el)=>{
       const g=el.getBoundingClientRect(),mark='9条件中5件がファウル',f=el.textContent.indexOf(mark);
       const row={box:[g.x,g.y,g.width,g.height],screen:[innerWidth,innerHeight],full:el.scrollHeight,shown:el.checkVisibility({opacityProperty:true,visibilityProperty:true})};
       if(f>=0&&el.firstChild.nodeType===3){
        const r=document.createRange();r.setStart(el.firstChild,f);r.setEnd(el.firstChild,f+mark.length);
        row.spans=Array.from(r.getClientRects(),q=>[q.left,q.top,q.right,q.bottom,document.elementFromPoint((q.left+q.right)/2,(q.top+q.bottom)/2)?.id]);
        row.fit=row.spans.length>0&&row.spans.every(([l,t,x,y])=>l>=Math.max(0,g.left)&&x<=Math.min(innerWidth,g.right)&&t>=Math.max(0,g.top)&&y<=Math.min(innerHeight,g.bottom));
       }
       return row
     };
     window.sizes={};const panel=document.getElementById('advMsg');
     new MutationObserver(()=>{
      const box=view.getBoundingClientRect();
      if(has(view.textContent))sizes.review=measure(view);
      if(view.textContent.includes('15番'))window.checkView.push([has(view.textContent),box.width,box.height,view.scrollHeight,view.textContent.slice(0,230),table(),window.beginBox,box.y,innerHeight,getComputedStyle(view).overflowY]);
     }).observe(view,{childList:true,subtree:true,characterData:true});
     await a.executeAIPlan(plan,token,false,turn);
     sizes.note=measure(view);sizes.title=document.getElementById('shotReviewTitle').textContent;requestAnimationFrame(()=>{sizes.frame=measure(view);sizes.phase=S.mode;sizes.table=table();sizes.fixed=JSON.stringify(table())===JSON.stringify(beginBox)});details.shaft=[prev,M.aiShafts[turn],a.ENV.shaftKey];details.shown=has(M.aiDecision||'');details.dom=has(document.getElementById('advMsg').textContent);details.lbl=document.getElementById('advMsg').textContent.slice(0,145);details.mode=S.mode;details.history=view.textContent.slice(0,110);details.lock=M.fujiyamaEightLocked;details.saved=!!M.aiPlan?.escapeSpread;details.log=has(document.getElementById('eventLog').textContent);
     details.excerpt=M.aiDecision?.slice(0,240);
     return details;
    }''',[flip,dx,dy,i])
    shown+=int(r.get('shown',False))
    print("PLAN",i,flip,r,flush=True)
    assert not errors and r['ok'] and r['clean'] and r['active'] and r['locked']
    assert r['first']==15 and r['fouled']==5 and (not r['shown'] or ver=='test')
    assert r['log']==r['shown'] and r['proof']==(9 if r['shown'] else 0)
    if r.get('checked'):assert r['legal']==9 and r['first']==13 and not r['rails'] and r['passed']
    if r.get('exit'):assert r['explain'] and r['checked']
    def watch(where):
     print('VIEW',ver,where,p.evaluate("""()=>{const {S:s,MATCH:m}=window.__api;return [m.shotNo,s.mode,m.turn,m.aiBusy,m.spectatorPaused,!!m.judgePending,document.getElementById('rpLandscapeSheet').hidden,document.getElementById('rpLandscapePrimary').textContent,document.getElementById('shotReviewTitle').textContent,window.sizes]}"""),flush=True)
    if profile=='landscape':watch('ready')
    p.wait_for_function('()=>window.__api.MATCH.shotNo>=43',timeout=25000)
    if profile=='landscape':watch('after')
    p.wait_for_timeout(1000)
    if profile=='landscape':watch('reply')
    if profile=='landscape' and p.evaluate("()=>window.__api.MATCH.spectatorPaused"):
     p.locator('#rpLandscapePrimary').click(timeout=4000)
     watch('resume')
    p.wait_for_function('()=>window.__api.MATCH.shotNo>=44||window.__api.MATCH.fujiyamaHalf!==1',timeout=25000)
    state=p.evaluate("()=>{let m=window.__api.MATCH;return [m.shotNo,m.turn,m.points,m.fujiyamaHalfScores[0]]}")
    print("BOX",ver,json.dumps(p.evaluate('window.sizes'),separators=(',',':')),flush=True)
    assert not errors
    detail=p.evaluate('()=>window.aDetail')
    print("CHECK observed",ver,state,detail,flush=True)
    track=p.evaluate("()=>window.track")
    print("METRIC",ver,i,track,flush=True)
    assert track['frames']>1 and track['diff']==0
    if ver=='control':old[i]=[state,detail]
    assert state[0]==44 and state[2:]==[[2,3],None] and len(detail)==2 and detail[0][2]==15 and detail[1][1]==0
    assert [state,detail]==old[i]
    assert '9条件中5件がファウル' not in p.locator('#advMsg').text_content()
    snap=p.evaluate("()=>window.checkView.slice(0,2)")
    print('CHECK history',ver,snap,flush=True)
    assert snap and snap[0][5]==snap[0][6]
    if profile!='landscape':assert snap and any(v[0]==r['shown'] and v[1]>0 and v[2]>0 and v[5]==v[6] and v[5][2]>0 for v in snap)
    sizes=p.evaluate('window.sizes')
    if ver=='test' and not r['shown']:
     assert i==1 and not sizes['title'].startswith('構え中') and '許容幅は未確認' in r['excerpt'] and not sizes['frame'].get('fit')
    if ver=='test' and r['shown']:
     assert sizes['fixed'] and all(v[-1]=='shotReviewDecision' for v in sizes['frame']['spans'])
     assert sizes['title'].startswith('構え中') and sizes['frame']['shown'] and sizes['frame']['fit'] and (profile=='landscape' or sizes['review']['fit'])
     assert p.evaluate("()=>!document.getElementById('shotReviewTitle').textContent.includes('構え中')&&!document.getElementById('shotReviewDecision').textContent.includes('9条件中')")
     assert snap and snap[0][5]==snap[0][6]
     assert '無接触1件、接触後ノークッション4件' in snap[0][4]
    if ver=='test' and i==4:assert r['shown']
    if r['shown']:assert '9条件中5件がファウル' in snap[0][4][:60]
    b.close()
   if ver=="test":assert shown>=1
  print("PASS",profile,rate,"measured")
