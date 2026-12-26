from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from functools import partial
from playwright.sync_api import sync_playwright
root=Path(__file__).parent/'dist'
server=ThreadingHTTPServer(('127.0.0.1',8482),partial(SimpleHTTPRequestHandler,directory=root))
Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 routes=['/','/plataforma','/solucoes','/setores','/metodologia','/roadmap','/simulador','/sobre','/blog','/casos','/proposta','/creditos']+['/solucoes/'+x for x in ['marketing','produto','dados','entrega','equipes','automacao']]+['/setores/'+x for x in ['logistica','educacao','hospitalar']]
 errors=[]
 for width in [375,768,1440]:
  page=browser.new_page(viewport={'width':width,'height':900},accept_downloads=True)
  page.on('pageerror',lambda e:errors.append(str(e)))
  for route in routes:
   page.goto('http://127.0.0.1:8482/#'+route)
   page.locator('h1').wait_for()
   assert page.locator('h1').count()==1,(width,route)
   assert page.evaluate('document.documentElement.scrollWidth<=window.innerWidth'),(width,route)
   assert page.title().endswith('mirAI'),(route,page.title())
   if route in ['/','/creditos']:
    page.evaluate("Array.from(document.images).forEach(x=>x.loading='eager')");page.wait_for_function("Array.from(document.images).every(x=>x.complete&&x.naturalWidth>0)")
  page.goto('http://127.0.0.1:8482/#/proposta')
  page.select_option('#psector','educacao');page.select_option('#pmodule','produto')
  page.fill('#volume','300');page.fill('#minutes','30');page.fill('#target','20');page.locator('#proposalForm button[type=submit]').click()
  txt=page.locator('#proposalResult').inner_text()
  assert '150 h' in txt and '120 h' in txt and '30 h' in txt and 'Educação' in txt,(txt,)
  page.evaluate('scrollTo(0,0)');page.screenshot(path=str(root.parent/f'proposal-{width}.png'),full_page=True)
  page.locator('#proposalSave').click();assert 'salvo somente' in page.locator('#proposalStatus').inner_text()
  page.reload(); assert page.locator('#volume').input_value()=='300'
  with page.expect_download() as d:page.locator('#proposalExport').click()
  assert d.value.suggested_filename=='mirai-proposta-inicial.txt'
  page.locator('#resetProposal').click();assert page.locator('#volume').input_value()=='100'
  page.goto('http://127.0.0.1:8482/#/simulador')
  page.select_option('#sector','educacao');assert '21 atividades' in page.locator('#scenario-result').inner_text()
  page.locator('#approve').click(); assert 'Aprovação registrada' in page.locator('[role=status]').inner_text()
  page.locator('#review').click();assert 'Revisão registrada' in page.locator('[role=status]').inner_text()
  page.goto('http://127.0.0.1:8482/#/')
  if width==375:
   page.locator('#menu').click();assert page.locator('#mobileDrawer').is_visible()
   assert page.locator('#mobileDrawer').bounding_box()['height']==900
   page.screenshot(path=str(root.parent/'drawer-375.png'))
   page.keyboard.press('Escape');assert not page.locator('#mobileDrawer').is_visible()
   page.locator('#menu').click();page.locator('#mobileDrawer').get_by_text('Plataforma',exact=True).click();page.locator('#mobileDrawer').wait_for(state='hidden')
   page.goto('http://127.0.0.1:8482/#/')
  page.screenshot(path=str(root.parent/f'home-{width}.png'),full_page=True)
  page.close()
 assert not errors,errors
 browser.close()
 print(len(routes)*3,'route/viewport checks + proposal calculation, save/reload, download, reset, drawer, images, sector interactions')
server.shutdown()
