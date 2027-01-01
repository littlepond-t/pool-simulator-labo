import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
  opts={'viewport':{'width':920,'height':640}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('candidate.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  side=int(__import__('sys').argv[2])
  p.evaluate("""side=>{
   const a=window.__api,M=a.MATCH;
   window.__BILLIARD_HEADLESS_AUDIT__=true;window.__auditTimeScale=12;
   Object.assign(M,{mode:'spectator',spectatorPaused:false,aiBusy:false,fujiyamaRule:'osaka',fujiyamaStarter:side,raceTo:2,
     fujiyamaBaseSides:['low','high'],fujiyamaHandicap:[4,4],aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
   a.configureGame('fujiyama',true);
   window.flow={attempts:0,episodes:[0,0],corrections:0,miss:0};
   let before=false,plan=null;
   setInterval(()=>{
    if(M.aiPlan?.prm) plan=M.aiPlan;
    if(a.S.mode==='running'&&!before){
     ++flow.attempts;
     ++flow.episodes[M.fujiyamaHalf-1];
     if(plan?.reducedBank556?.flatRead&&plan?.reducedBank556?.offset){
      ++flow.corrections;
      if(!plan.winningShot||plan.reducedBank556.samples.filter(s=>s.matched).length!==13)++flow.miss;
     }
     plan=null;
    }
    before=a.S.mode==='running';
   },30)
  }""",side)
  import time
  start=last=time.monotonic()
  seen=-1
  while time.monotonic()-start<940:
   p.wait_for_timeout(2000)
   z=p.evaluate("""()=>{const {MATCH:m,S:s}=window.__api;
   return {over:m.rackOver,won:!!s.rules.won,lost:!!s.rules.lost,final:m.fujiyamaHalfScores,active:m.mode==='spectator'&&s.rules.game==='fujiyama'&&m.aiGrades.every(g=>g==='god'),paused:m.spectatorPaused,renderer:document.body.dataset.renderer, ...flow}}""")
   assert not errors and z['active'] and not z['miss']
   if z['over']:break
   if z['attempts']!=seen:seen=z['attempts'];last=time.monotonic()
   if time.monotonic()-last>72:break
  print('METRIC',side,z['renderer'],z['over'],z['attempts'],z['episodes'],z['corrections'],z['paused'],flush=True)
  assert z['over'] and (z['won']!=z['lost']) and min(z['episodes'])>0
  assert len(z['final'])==2 and all(isinstance(f,list) and len(f)==2 for f in z['final'])
  a,c=[sum(f[i] for f in z['final']) for i in (0,1)]
  if a!=c:assert z['won']==(a>c)
  print('PASS',side,'starterWon',z['won'] if side==0 else z['lost'],'tie',a==c,flush=True)
  b.close()
