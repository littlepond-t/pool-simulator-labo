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
  rate=1
  for case in ['high' if profile=='desktop' else 'low']:
   dx=0 if group.endswith('center') else .0015
   dy=0
   for shift in [10,15,21]:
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
    p.locator('#gameSelect').select_option('eight',force=True)
    p.locator('#modeSeg [data-m="spectator"]').click()
    p.wait_for_function('window.__api.MATCH.mode==="spectator"')
    if not p.evaluate('window.__api.MATCH.spectatorPaused'):p.evaluate("document.getElementById('btnSpectatorPause').click()")
    p.wait_for_function('window.__api.MATCH.spectatorPaused && window.__api.S.mode==="idle"',timeout=30000)
    cdp=p.context.new_cdp_session(p)
    cdp.send("Emulation.setCPUThrottlingRate",{"rate":rate})
    check=p.evaluate("""idx=>{
      const a=__api,m=a.MATCH,s=a.S;
      Object.assign(m,{mode:'spectator',turn:0,raceTo:1,groups:['solid','stripe'],spectatorPaused:true,aiBusy:true,rackOver:false,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],shotNo:16,matchTempo:'fast',fouls:[0,0]});
      s.app='practice';s.mode='idle';s.rules={...s.rules,game:'eight',turn:0,group:'solid',broken:true,wasBreak:false,ballInHand:false,lost:false,won:false};
      let seed=104,coords;
      const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
      for(let i=0;i<=idx;i++){
       coords=[];while(coords.length<4){let x=(rand()-.5)*2.15,y=(rand()-.5)*1.02;
        if(coords.every(([u,v])=>Math.hypot(x-u,y-v)>.13))coords.push([x,y])}
      }
      s.balls=Array.from({length:16},(_,id)=>{
       const [x,y]=coords[id]||[-1.15,.49],b=a.makeBall(id,x,y);if(id>=4&&id!==8)b.pocketed=true;return b;
      });
      const l=a.legalTargets();
      const read=()=>a.proReadBankCandidates(s.balls,0,l,performance.now()+6000).map(t=>[t.tid,t.bankRails,t.pocket,t.center.kind,!!t.center.foul]);
      const banks=read();
      let n=m.shotNo,mode=s.mode;
      window.rows=[];
      Object.defineProperty(s,'mode',{configurable:true,get(){return mode},set(v){
        if(v==='running'&&mode!==v){
         const q=m.aiPlan,p=q?.prm,u=m.lastActual;
         rows.push({turn:m.turn,id:q?.targetId??q?.tid??q?.ball,kind:q?.kind,bank:!!q?.bank,legal:[...s.rules.legalAtShot],aligned:!!p&&['aim','speed','tipX','tipY'].every(k=>Math.abs(p[k]-u[k])<1e-7)})
        }mode=v
      }});
      Object.defineProperty(m,'shotNo',{configurable:true,get(){return n},set(v){
        if(v===n+1&&rows.length){
         const e=s.runEvents,r=rows.at(-1),hit=e.find(t=>t.type==='ball'&&(!t.a||!t.b)),first=hit?.a||hit?.b;
         Object.assign(r,{first,rails:e.filter(t=>t.type==='cushion'&&t.feature==='cushion'&&t.id===first).map(k=>k.rail),pots:e.filter(t=>t.type==='pocket').map(t=>t.id)});
        }n=v
      }});
      m.spectatorPaused=false;m.aiBusy=false;a.scheduleAI(0);
      return {legal:l,banks};
    }""",shift)
    print('BANK',shift,json.dumps(check),flush=True)
    assert check['legal']==[1,2,3]
    for i in range(120):
     p.wait_for_timeout(1000)
     v=p.evaluate("()=>[__api.MATCH.rackOver,!!__api.S.rules.won,!!__api.S.rules.lost,rows.filter(t=>t.pots),__api.MATCH.shotNo]")
     if v[0] or len(v[3])>=10:break
    print("PLAY",shift,json.dumps(v),flush=True)
    assert not errors and v[3] and all(r['aligned'] for r in v[3]) and len(v[3])==v[4]-16
    rows.append(v)
    b.close()
  assert len(rows)==3
  print('PASS',profile,ver)
