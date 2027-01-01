import json,pathlib
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 for profile in (''+__import__('sys').argv[1]+'',):
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1364,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=b.new_page(**opts);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(pathlib.Path('REAL_POOL_SIMULATOR_0.3.388-preview.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  p.locator('#gameSelect').select_option('fujiyama',force=True)
  p.locator('#modeSeg [data-m="spectator"]').click(force=True)
  p.wait_for_function('window.__api.MATCH.mode==="spectator"',timeout=30000)
  p.wait_for_function('window.__api.MATCH.shotNo>0||window.__api.S.mode!=="idle"',timeout=45000)
  state=p.evaluate('()=>({title:document.title,mode:window.__api.MATCH.mode,game:window.__api.S.rules?.game,shotNo:window.__api.MATCH.shotNo,play:window.__api.S.mode,renderer:document.body.dataset.renderer})')
  assert '0.3.388-preview' in state['title'] and state['mode']=='spectator' and state['game']=='fujiyama' and not errors,(state,errors)

  rows=[]
  for ver in (387,388):
   src=pathlib.Path(f'REAL_POOL_SIMULATOR_0.3.{ver}-preview.html').read_text()
   hook='window.__api = { adjust40:'
   assert src.count(hook)==1
   path=pathlib.Path('readout-test.html')
   path.write_text(src)
   p.goto(path.resolve().as_uri(),wait_until='domcontentloaded')
   p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
   if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
   p.locator('#gameSelect').select_option('fujiyama',force=True)
   client=b.contexts[0].new_cdp_session(p)
   for flip in (1,):
    for sm in ('official','locked','firstHalf','noHill','single','opening'):
     client.send('Emulation.setCPUThrottlingRate',{'rate':3 if sm==0 else 6})
     r=p.evaluate('''async ([flip,sm,part])=>{

      const a=window.__api,M=a.MATCH,S=a.S,C=a.Coach,turn=0;
      Object.assign(M,{turn,raceTo:2,mode:'spectator',aiBusy:true,fujiyamaRule:'osaka',fujiyamaHalf:2,fujiyamaStarter:0,fujiyamaHalfScores:[[1,4],null],fujiyamaSides:['high','low'],points:[0,1],fujiyamaHandicap:[4,4],fujiyamaEightLocked:false,rackOver:false,shotNo:24,optionPending:null,aiGrades:['god','god'],aiStyles:['balanced','balanced'],matchTempo:'fast'});
      S.mode='idle';S.app='practice';S.rules={game:'fujiyama',turn,broken:true,ballInHand:false,ballInHandRestricted:false,wasBreak:false,won:false,lost:false};
      S.balls=[[[0, -0.7102765727, 0.4536824001], [8, -1.2027746929, -0.3108767665], [1, 0.673952249, -0.2986804599], [2, -0.9525, 0.606425], [3, -1.241425, 0.3175], [4, -1.241425, 0], [5, -1.0723128672, -0.1355144179], [6, -1.1524077174, -0.1898625284], [9, -1.1910516062, -0.4493751261], [10, 0.8562246075, 0.5573144013], [11, -1.2314006066, -0.3707399292], [12, 1.241425, 0], [13, 1.241425, -0.3175], [14, 0.9525, -0.606425], [15, 0.397117857, 0.5855100052]], [[0, -0.7102765727, 0.4476824001], [8, -1.2027746929, -0.3108767665], [1, 0.673952249, -0.2986804599], [2, -0.9525, 0.606425], [3, -1.241425, 0.3175], [4, -1.241425, 0], [5, -1.0723128672, -0.1355144179], [6, -1.1524077174, -0.1898625284], [9, -1.1910516062, -0.4493751261], [10, 0.8562246075, 0.5573144013], [11, -1.2314006066, -0.3707399292], [12, 1.241425, 0], [13, 1.241425, -0.3175], [14, 0.9525, -0.606425], [15, 0.397117857, 0.5855100052]]][part].map(([i,x,y])=>a.makeBall(i,x+(i===0&&sm!==99?sm:0),y*flip));
      if(sm==='official')M.fujiyamaRule='official';
      if(sm==='locked')M.fujiyamaEightLocked=true;
      if(sm==='firstHalf'){M.fujiyamaHalf=1;M.fujiyamaHalfScores=[null,null]}
      if(sm==='noHill')M.points=[0,0];
      if(sm==='single')M.raceTo=1;
      if(sm==='opening')S.rules.fujiyamaOpeningContinuation=true;
      const before=JSON.stringify(S.balls),ids=a.fujiyamaPlanningLegalIds(S.balls,turn);
      const start=performance.now(),token=++C.token;M.aiToken=token;
      Object.assign(C,{forAI:true,busy:true,cutoff:false,deadline:start+(sm===99?3872:2500),startedAt:start,maxMs:sm===99?3872:2500});
      const [r]=await a.planFujiyamaTurnSpectrumCooperative(S.balls,{turn,token,deadline:C.deadline});
      const ms=Math.round(performance.now()-start);
      if(!r)return {sm,empty:true,ms,still:before===JSON.stringify(S.balls),attempted:!!window.__fujiyamaCooperativeTrace?.homeCover,used:false};
      const audit=a.tournamentFinalPlanAudit(r,S.balls,turn);

      return {sm,still:before===JSON.stringify(S.balls),id:r.targetId,attempted:!!window.__fujiyamaCooperativeTrace?.homeCover,used:!!r.homeSafety388};
     }''',[flip,sm,int(__import__('sys').argv[2])])
     print('case',ver,r,flush=True)
     assert not errors and r['still'] and not r['attempted'] and not r['used']
     rows.append(r)
  assert len(rows)==12
  assert not any(r.get('empty') for r in rows)
  print('PASS controls',profile,flush=True)
  b.close()
