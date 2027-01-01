import sys,pathlib,json
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
 width,height={'mobile':(430,932),'landscape':(932,430),'desktop':(1364,936)}[sys.argv[2]]
 p=b.new_page(viewport={'width':width,'height':height},is_mobile=width<1000,has_touch=width<1000,device_scale_factor=2 if width<1000 else 1)
 err=[]
 p.on("pageerror",lambda e:err.append(str(e)))
 p.goto(pathlib.Path('candidate.html').resolve().as_uri(),wait_until='domcontentloaded')
 p.wait_for_function("document.body.dataset.boot==='ready' && !!window.LaboArena && !!window.__api?.pickTable")
 if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
 rows=p.evaluate("""async ()=>{
 const a=__api,m=a.MATCH,s=a.S,el=id=>document.getElementById(id),wait=ms=>new Promise(r=>setTimeout(r,ms)),rows=[];
 const body='狙いと強さの13条件で得点、うち直接は5条件。実際の成功率は未測定。'.repeat(5);
 async function inspect(g,extra){
   if(extra){el('arenaMode').value='manual';LaboArena.open(g)}
   else{Object.assign(m,{mode:'spectator',spectatorPaused:true,aiBusy:true});a.configureGame(g,true);m.spectatorPaused=true}
   await wait(680);
   const rect=()=>{
    const b=el(extra?'arenaCanvas':'stage').getBoundingClientRect();
    const row=[b.x,b.y,b.width,b.height];
    if(!extra)for(const [x,y] of [[.35,.35],[.5,.55],[.65,.4]])row.push(...(a.pickTable({clientX:b.x+b.width*x,clientY:b.y+b.height*y})||[null,null]));
    return row;
   };
   let initial=rect(),frames=0,diff=0,nan=false,changed=0;
   for(const long of [true,false,true,false]){
    const msg=long?body:'次の一打';
    if(!extra)for(let i=0;i<8;i++)POOL_LABO.bridge.log(msg,'AI');
    const status=el(extra?'arenaMessage':'advMsg');status.textContent=msg;
    for(let i=0;i<7;i++){
      await new Promise(r=>requestAnimationFrame(r));frames++;
      if(status.textContent===msg)changed++;
      const q=rect();if(!q.every(Number.isFinite))nan=true;
      diff=Math.max(diff,...q.map((v,j)=>Math.abs(v-initial[j])));
    }
   }
   const current=extra?LaboArena.getState().state.game:s.rules.game;
   rows.push([g,current,initial.slice(0,4),frames,changed,diff,nan,extra?'arena':s.view]);
   if(extra){el('arenaExit').click();await wait(200)}
 }
 for(const g of ['nine','ten','eight','rotation','straight','kairun','fujiyama'])await inspect(g,false);
 for(const g of Object.keys(LaboDisciplines.profiles))await inspect(g,true);
 return rows;
 }""")
 print('GEOMETRY',json.dumps(rows),flush=True)
 print('CHECK',err,flush=True)
 assert not err and len(rows)>=11 and all(x[0]==x[1] and min(x[2][2:])>0 and x[3]==28 and x[4]>0 and x[5]==0 and not x[6] for x in rows)
 print("PASS",sys.argv[2],len(rows))
 b.close()