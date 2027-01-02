import pathlib,sys
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-webgl'])
 errors=[]
 for rule in ['osaka','official']:
  for case in ['intent','passive','miss','safe','lock','scratch','ahead','level']:
   p=b.new_page()
   p.on('pageerror',lambda e:errors.append(str(e)))
   p.goto(pathlib.Path('candidate.html').resolve().as_uri(),wait_until='domcontentloaded')
   p.wait_for_function('document.body.dataset.boot==="ready"&&!!window.__api?.scheduleAI')
   if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
   p.locator('#gameSelect').select_option('fujiyama',force=True)
   r=p.evaluate("""([rule,key])=>{
    const a=window.__api,m=a.MATCH,s=a.S,first=key==='miss'?null:key==='lock'?8:3;
    const shotGoal=['ahead','level'].includes(key),scratch=key==='scratch';
    Object.assign(m,{mode:'spectator',spectatorPaused:true,aiBusy:false,turn:0,optionPending:null,shotNo:32,raceTo:2,rackOver:false,fujiyamaSides:['low','high'],fujiyamaRule:rule,fujiyamaHalf:2,fujiyamaHandicap:[6,7],fujiyamaHalfScores:[[6,key==='level'?3:2],null],points:[3,1],fujiyamaEightLocked:true,fouls:[0,0]});
    s.mode='idle';s.balls=[a.makeBall(0,-.4,0),a.makeBall(3,.6,0),a.makeBall(8,0,0),a.makeBall(9,-.6,.2)];
    if(scratch)s.balls[0].pocketed=true;
    if(shotGoal)s.balls[1].pocketed=true;
    const R=s.rules={game:'fujiyama',turn:0,turnAtShot:0,broken:true,wasBreak:false,legalAtShot:[3],fujiyamaPassiveAtShot:key==='passive',intentionalFoulAtShot:key==='intent',ballInHand:false};
    const hits=shotGoal?[3]:scratch?[0]:[];
    const A={firstC:first,off:[],pocketed:hits,pocketEvents:hits.map(id=>({id,pocketKey:'tr'})),railAfter:true};
    a.rulesJudgeCore(R,A,[],scratch,false,0);
    const cue=s.balls.find(x=>x.id===0);
    return [m.turn,m.fouls[0],R.fujiyamaRestart||null,R.ballInHand,!!R.ballInHandRestricted,!cue.pocketed&&!cue.off,m.rackOver,m.points];
   }""",[rule,case])
   print('CHECK',rule,case,r,flush=True)
   assert not errors and r[5]
   if case in ('ahead','level'):
    assert r[6]==(case=='ahead') and r[7]==[4,1]
   else:
    foul=case in ('miss','lock','scratch') or (rule=='osaka' and case in ('intent','passive'))
    restart=None if not foul else ('direct' if case=='scratch' else 'indirect') if rule=='official' else 'direct' if case in ('miss','lock') else 'full'
    assert r[:5]==[1,int(foul),restart,foul,foul and restart!='full'] and not r[6] and r[7]==[3,1]
   p.close()
 b.close()
 print('PASS decisions')
