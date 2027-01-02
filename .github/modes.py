"""RPS actual Chromium navigation/setting regression against exact HTML."""
import pathlib, json, sys, os
from playwright.sync_api import sync_playwright
version=int(os.environ['RPS_VERSION']);profile=os.environ['RPS_PROFILE'];game=os.environ['RPS_GAME']
r={'version':version,'profile':profile,'game':game,'checks':{},'pageerrors':[]}
base=pathlib.Path('candidate.html').resolve()
def state(p):
 return p.evaluate("""()=>{const a=window.__api,m=a.MATCH,s=a.S;return {mode:m.mode,game:s.rules?.game,order:m.breakOrder,racks:m.racks.slice(),serial:m.rackSerial,shotNo:m.shotNo,turn:m.turn,breaker:m.breaker,paused:m.spectatorPaused,ballCount:s.balls.length,balls:s.balls.map(b=>[b.id,...b.p]),pref:window.POOL_LABO.storage.getItem('billiard-break-order-'+s.rules?.game),modal:!!document.querySelector('#breakOrderStart306.show'),selected:document.querySelector('#modeSeg button.on')?.dataset.m}}""")
def check(name,ok,detail=None):
 r['checks'][name]={'ok':bool(ok),'detail':detail}
 print(name,bool(ok),'',flush=True)
 assert ok,name
def menu(p):
 p.locator('#btnMobileMenu').click(timeout=15000)
 p.locator('#mobileMenuDrawer [data-mobile-target="btnMatchSetup"]').click(timeout=15000)
 p.locator('#matchSetupModal').wait_for(state='visible',timeout=15000)
def close_setup(p):
 p.locator('#matchSetupModal [data-close="matchSetupModal"]').click()
def click_mode(p,mode):
 loc=p.locator(f'#modeSeg [data-m="{mode}"]')
 if profile=='mobile-emulated':loc.tap(timeout=15000)
 else:loc.click(timeout=15000)
def pause(p):
 if not state(p)['paused']:
  loc=p.locator('#btnSpectatorPause')
  if loc.is_visible():loc.click(timeout=15000)
  else:p.evaluate("document.querySelector('#btnSpectatorPause').click()")
 p.wait_for_function('window.__api.MATCH.spectatorPaused && window.__api.S.mode==="idle"',timeout=30000)
try:
 with sync_playwright() as pw:
  browser=pw.chromium.launch(headless=True,executable_path=os.getenv('RPS_CHROMIUM') or None,args=['--enable-unsafe-swiftshader'])
  opts={'viewport':{'width':1363,'height':936}} if profile=='desktop' else {'viewport':{'width':430,'height':932},'device_scale_factor':2,'is_mobile':True,'has_touch':True}
  p=browser.new_page(**opts);p.on('pageerror',lambda e:r['pageerrors'].append(str(e)))
  p.goto(base.as_uri(),wait_until='domcontentloaded',timeout=60000)
  p.wait_for_function('!!window.__api?.configureGame && document.body.dataset.boot==="ready"',timeout=60000)
  if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
  if version==400:
   p.locator('#gameSelect').select_option('set4',force=True)
   click_mode(p,'spectator')
   check('shot practice needs only discipline selection',p.locator('#laboHome').is_visible() and state(p)['mode']=='free' and '観戦する種目' in p.locator('#laboHome h2').inner_text() and not state(p)['modal'])
   p.screenshot(path='choose-discipline.png')
   p.locator('#laboHomeClose').click()
   check('discipline cancel retains practice',state(p)['mode']=='free' and p.locator('#gameSelect').input_value()=='set4')
   click_mode(p,'spectator')
   p.locator('#laboHomeContent button.labo-game-card').filter(has_text='9ボール' if game=='nine' else '10ボール').click()
   st=state(p)
   check('selected discipline directly starts spectator',st['mode']=='spectator' and st['game']==game and st['order']=='alternate' and not st['modal'],st)
   pause(p);click_mode(p,'practice')
  p.locator('#gameSelect').select_option(game,force=True)
  p.wait_for_function('(g)=>window.__api.S.rules?.game===g && window.__api.MATCH.mode==="free"',arg=game)
  check('initial free',state(p)['mode']=='free',state(p))
  if version==322:
   click_mode(p,'spectator')
   check('repro blocking modal',p.locator('#breakOrderStart306').is_visible() and state(p)['mode']=='free',state(p))
   p.screenshot(path='before.png')
   p.locator('#breakOrderStart306 [data-close]').click()
   check('old cancel returns free',state(p)['mode']=='free')
  else:
   menu(p);sel=p.locator('#mobileBreakOrder306')
   check('setting accessible in free',sel.is_visible() and sel.is_enabled() and sel.input_value()=='alternate')
   sel.select_option('winner')
   p.locator('#btnApplyMatchSetup').click()
   check('winner preference saved',state(p)['pref']=='winner',state(p))
   click_mode(p,'spectator')
   st=state(p)
   check('one tap spectator no modal',st['mode']=='spectator' and st['selected']=='spectator' and st['game']==game and st['order']=='winner' and not st['modal'],st)
   pause(p);p.screenshot(path='after.png')
   before=state(p)
   click_mode(p,'spectator')
   check('reclick retains active match',state(p)==before,{'before':before,'after':state(p)})
   menu(p)
   check('settings visible in spectator',sel.is_visible() and sel.is_enabled() and sel.input_value()=='winner' and '勝者ブレイク' in p.locator('#breakOrderNote306').inner_text())
   sel.select_option('alternate');p.screenshot(path='setting.png')
   p.locator('#btnApplyMatchSetup').click()
   after=state(p)
   check('next pref only; current unchanged',after['pref']=='alternate' and all(after[k]==before[k] for k in ['mode','game','order','racks','serial','shotNo','turn','breaker','balls']),{'before':before,'after':after})
   menu(p);sel.select_option('winner');close_setup(p)
   check('cancel retains saved preference',state(p)['pref']=='alternate')
   click_mode(p,'practice')
   check('return to free',state(p)['mode']=='free')
   click_mode(p,'match')
   st=state(p)
   check('direct match with normal banking',st['mode']=='match' and st['order']=='alternate' and not st['modal'] and p.locator('#lag45').is_visible(),st)
   p.locator('#lag45 header button').click()
   check('banking skip still works',not p.locator('#lag45').is_visible())
   click_mode(p,'practice')
   p.reload(wait_until='domcontentloaded');p.wait_for_function('!!window.__api?.configureGame && document.body.dataset.boot==="ready"',timeout=60000)
   if p.locator('#guideModal').is_visible():p.locator('#btnGuideStart').click()
   p.locator('#gameSelect').select_option(game,force=True)
   menu(p);check('reload persisted preference',sel.input_value()=='alternate');close_setup(p)
   # Other discipline must not expose this setting, and stays one-tap.
   p.locator('#gameSelect').select_option('eight',force=True)
   menu(p);check('eight hides break preference',not sel.is_visible());close_setup(p)
   click_mode(p,'spectator');check('eight spectator no break dialog',state(p)['mode']=='spectator' and state(p)['game']=='eight' and not state(p)['modal'])
   pause(p);click_mode(p,'practice');p.locator('#gameSelect').select_option('set4',force=True)
   click_mode(p,'spectator')
   p.locator('#laboHomeContent button.labo-game-card').filter(has_text='ワンポケット').click()
   check('trial discipline carries observation mode',p.locator('#disciplineArena').is_visible() and p.locator('#arenaMode').input_value()=='watch')
  check('no page errors',not r['pageerrors'],r['pageerrors'])
  r['ok']=True
  browser.close()
except Exception as e:
 r['ok']=False;r['failure']=str(e)
 raise
finally:
 pathlib.Path('browser_gate.json').write_text(json.dumps(r,ensure_ascii=False,indent=2))
print("PASS",game,profile,len(r['checks']))
