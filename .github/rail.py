import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  b.close()
  rate=int(__import__('sys').argv[2]);old={}
  angle=int(__import__("sys").argv[2])*.1
  for ver in ("test",):
   for flip in (1,-1):
    b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
    p=b.new_page(**opts)
    errors=[];p.add_init_script('window.__auditTimeScale=10;window.__BILLIARD_HEADLESS_AUDIT__=true;')
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.394-preview.html' if ver=='public' else 'probe.html').resolve().as_uri(),wait_until='domcontentloaded')
    p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
    if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
    p.locator('#gameSelect').select_option('fujiyama',force=True)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":rate})
    r=p.evaluate('''async ([flip,angle])=>{
     const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=1;
     Object.assign(M,{turn,raceTo:2,mode:'spectator',spectatorPaused:false,aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:1,fujiyamaStarter:1,fujiyamaHalfScores:[null,null],fujiyamaSides:['low','high'],points:[2,3],fujiyamaHandicap:[4,4],fujiyamaEightLocked:true,rackOver:false,shotNo:42,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
     S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
     S.balls=[[0, 0.9973914807, 0.5938795689], [8, 0, 0], [1, -1.1911349361, -0.0788148546], [2, 1.0340367357, -0.3722600363], [4, -1.2364700229, -0.0207734435], [5, -1.241425, 0.3175], [6, -1.1930294255, -0.588271499], [11, 1.241425, 0.3175], [12, 1.2313887595, -0.1134926397], [13, 1.0262207363, 0.5358990135], [15, 1.1906950096, 0.0512895113]].map(([i,x,y])=>a.makeBall(i,x,flip*y));
     const ids=a.fujiyamaPlanningLegalIds(S.balls,turn),start=performance.now(),token=++C.token;M.aiToken=token;
     const cue=S.balls[0],ob=S.balls.find(b=>b.id===13),base=Math.atan2(ob.p[1]-cue.p[1],ob.p[0]-cue.p[0]),D=Math.PI/180;
     const original=S.balls;
     const stats={n:0,reply:0,eight:0,foul:0,noPlan:0,unsafe:0,other:0,risk:0};
     const speed=2.1;
      for(const [da,sm]of [[0,1],[-.08,1],[.08,1],[0,.97],[0,1.03],[-.08,.97],[.08,.97],[-.08,1.03],[.08,1.03]]){
       S.balls=original;M.turn=S.rules.turn=1;M.fujiyamaEightLocked=true;M.shotNo=42;
       const prm=a.ready37(cue,{speed:speed*sm,aim:base+flip*(angle+da)*D,tipX:0,tipY:0,elev:0,pivotLen:S.pivot},S.balls);
       if(prm.rail37?.blocked||!a.tournamentExecutableContact(prm))break;
       const sim=a.simulateShot(S.balls,prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});stats.n++;
       if(!sim.stopped)break;
       const o=a.fujiyamaShotOutcome(S.balls,sim,turn,ids);
       if(o.first!==13||o.adverse||o.foul||o.continuation||o.A.pocketed.length||o.A.off.length)break;
       const at=o.events.findIndex(e=>e.type==='ball'&&(e.a===0||e.b===0));
       if(at<0||o.events.slice(0,at).some(e=>e.type==='cushion'&&e.id===0))break;
       const q=a.fujiyamaEndReply(o.normalized,turn,o.nextEightLocked);
       const p=a.fujiyamaPassThreat(o.normalized,1-turn,o.nextEightLocked);
       const reply=a.fujiyamaThreatProfile(o.normalized,1-turn,o.nextEightLocked).directThreat;
       const risk=Number(q.lane>0||q.eight||p.threat>0);
       stats.risk+=risk;
       S.balls=o.normalized;M.turn=S.rules.turn=0;M.fujiyamaEightLocked=o.nextEightLocked;M.shotNo=43;
       const now=performance.now(),next=++C.token;M.aiToken=next;
       Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:now+3872,startedAt:now,maxMs:3872});
       const legal=a.fujiyamaPlanningLegalIds(S.balls,0);
       const [plan]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn:0,token:next,deadline:C.deadline});
       if(!plan){stats.noPlan++;continue}
       if(!a.tournamentFinalPlanAudit(plan,S.balls,0)?.ok){stats.unsafe++;continue}
       const counter=a.simulateShot(S.balls,plan.prm,{dt:a.PH.DT,maxT:22,pathMode:'none'});
       if(!counter.stopped){stats.unsafe++;continue}
       const result=a.fujiyamaShotOutcome(S.balls,counter,0,legal);
       if(result.foul||result.adverse)stats.foul++;
       else if(result.ownGoals.length)stats.reply++;
       else if(result.first===8&&result.continuation)stats.eight++;
       else stats.other++;
      }
     return stats;
    }''',[flip,angle])
    print("OBS",angle,flip,r,flush=True)
    assert not errors and r['n']==9 and sum(r[k] for k in ('reply','eight','foul','other'))==9
    b.close()
  print("PASS",profile,"response audit")
