import pathlib,sys,json
from playwright.sync_api import sync_playwright
mobile=sys.argv[1]=='mobile'
group=int(sys.argv[2])
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
 for case in (['base','win'] if group==30 else ['win'] if group==31 else ['official','open','early']):
  for flip in [1,-1]:
   p=b.new_page(viewport={'width':430,'height':932} if mobile else {'width':1364,'height':936},device_scale_factor=2 if mobile else 1,is_mobile=mobile,has_touch=mobile)
   errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
   p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
   p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.400-preview.html' if case=='base' else 'candidate.html').resolve().as_uri(),wait_until='domcontentloaded')
   p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
   if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
   p.locator('#gameSelect').select_option('fujiyama',force=True)
   if group==31:p.context.new_cdp_session(p).send("Emulation.setCPUThrottlingRate",{"rate":4})
   r=p.evaluate("""async ([flip,name])=>{
    const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=0;
    Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:name==='official'?'official':'osaka',fujiyamaHalf:name==='early'?1:2,fujiyamaStarter:1,fujiyamaHalfScores:[name==='early'?null:[4,3],null],fujiyamaSides:['high','low'],points:[3,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:name!=='open',rackOver:false,shotNo:32,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
    S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
    S.balls=[[0,1.1848758,-.264778],[8,0,0],[4,-1.1713397,-.3175668],[5,-1.241425,-.3175],[6,-.9513276,-.6051402],[7,-.3721889,-.4727857],[11,1.241425,.3175],[12,1.2364019,.0063225],[13,1.1483815,-.481587],[15,.6659391,-.5992331]].map(([i,x,y])=>a.makeBall(i,x,flip*y));
    a.ENV.shaftKey=M.aiShafts[turn];const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
    Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+3872,startedAt:start,maxMs:3872});
    const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
    if(!plan)return {empty:true};
    const audit=a.tournamentFinalPlanAudit(plan,S.balls,turn);
    const sim=a.simulateShot(S.balls,plan.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
    const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids),z=plan.twoRailWin580;
    const rails=sim.events.filter(e=>e.id===13&&e.feature==='cushion').map(e=>e.rail);
    const result={ok:audit.ok&&sim.stopped&&!o.adverse&&!o.foul&&o.first===plan.targetId,first:o.first,goals:o.ownGoals,kind:plan.kind,win:!!plan.winningShot,rails,samples:z?.samples.filter(x=>x.ok).length||0,proof:z?.samples.slice(0,5).every(x=>x.clean),label:plan.selectionReason,ms:Math.round(performance.now()-start)};
    if(name==='win')await a.executeAIPlan(plan,token,false,turn);
    return result;
   }""",[flip,case])
   print('PLAN',case,flip,r,flush=True)
   assert not errors and r.get('ok')
   if case=='win':
    assert r['win'] and r['first']==13 and r['goals']==[13] and r['proof'] and r['samples']==13 and '反対側' in r['label']
    assert r['rails']==(['-y','+y'] if flip==1 else ['+y','-y'])
    p.wait_for_function('window.__api.MATCH.rackOver',timeout=45000)
    state=p.evaluate('()=>{const {S:s,MATCH:m}=window.__api;return [m.rackOver,m.fujiyamaHalfScores,!!s.rules.won,!!s.rules.lost]}')
    print('RESULT',state,flush=True)
    assert state==[True,[[4,3],[4,3]],True,False] and not errors
   else:
    assert not r['samples']
    if case=='base':assert not r['goals']
   p.close()
 b.close()
 print('PASS',group,flush=True)
