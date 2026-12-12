from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',args=['--enable-unsafe-swiftshader'])
 page=b.new_page(viewport={'width':1250,'height':820})
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(Path('Toto.html').resolve().as_uri(),timeout=90000)
 def js(s):return page.evaluate(s)
 def click(k):page.locator('#'+k).click(timeout=18000)
 def snap(k):page.wait_for_timeout(350);page.screenshot(path='work/web_'+k+'.png')
 def select(n):page.select_option('#tool',n)
 print('JS',errors,flush=True)
 snap('desktop');assert js("tool==='Large' && frame===182 && pieces.Large_L_carrier.visible")
 click('whole');click('home');snap('park');assert js("frame===0&&pieces.main_web.visible")
 click('play');page.wait_for_timeout(900);click('play');assert js("!on && frame>0 && frame<182")
 for name in ['Medium','Small','Hook','Bare','Phone','Camera','Tablet','Large']:
  select(name);assert js("tool")==name
  assert js("D.tools[tool].every(k=>pieces[k].visible)&&[...tk].every(k=>!pieces[k].visible||D.tools[tool].includes(k))")
  assert js("el('play').disabled")== (name in ['Phone','Camera','Tablet'])
  if name=='Tablet':snap('screen')
  if name=='Phone':assert js("pieces.MAG_case_tether.visible")
  if name=='Bare':assert js("frame===182&&F[frame][1][2]===0")
  if name in ['Large','Medium','Small']:assert js("Object.keys(pieces).filter(k=>k.startsWith('Vision_insert')&&pieces[k].visible).length===4")
  print(name,'OK',flush=True)
 click('brake');assert js("pieces.W_brake_strap.visible && !pieces.W_RS00.visible")
 click('jig');assert js("frame===0 && pieces.Clocking_bridge.visible")
 page.set_viewport_size({'width':390,'height':844})
 select('Phone');click('jaw');click('split');assert js("spread && pieces.K_change_01.visible")
 click('right');snap('phone');select('Large');click('arm');click('lift');snap('mobile')
 print('Interactive arm, park, play/pause, attachments, fixture, brakes, split and mobile OK. Errors',errors);assert not errors
 b.close()
