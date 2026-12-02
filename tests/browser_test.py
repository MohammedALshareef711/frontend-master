import subprocess,sys,time,urllib.request,json
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
ROOT=Path(__file__).resolve().parents[1]
server=subprocess.Popen([sys.executable,'scripts/toolkit.py','serve','--port','8766'],cwd=ROOT,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
base='http://127.0.0.1:8766/showcases/'
results=[];errors=[]
try:
 for _ in range(50):
  try: urllib.request.urlopen(base,timeout=1).close();break
  except OSError:time.sleep(.1)
 with sync_playwright() as p:
  browser=p.chromium.launch(headless=True)
  page=browser.new_page(viewport={'width':1440,'height':900},reduced_motion='reduce')
  page.on('pageerror',lambda exc:errors.append(str(exc)))
  def go(route):
   page.goto(base+'#'+route);expect(page.locator('h1')).to_be_visible();expect(page.locator('nav a[aria-current=page]')).to_have_attribute('href','#'+route)
  def check(name,fn):
   try:fn();results.append({'name':name,'status':'PASS'})
   except Exception as exc:results.append({'name':name,'status':'FAIL','error':str(exc)[:1000]})
  def dashboard():
   go('dashboard');expect(page.locator('#metrics')).to_contain_text('100');page.select_option('#period','30');expect(page.locator('#metrics')).to_contain_text('400')
  def saas():
   go('saas');page.get_by_role('button',name='Explore demo').click();page.locator('#email').fill('example@example.invalid');page.get_by_role('button',name='Submit locally').click();expect(page.locator('#trialstatus')).to_contain_text('nothing was sent')
  def chat():
   go('chat');page.locator('#prompt').fill('<script>unsafe</script>');page.get_by_role('button',name='Send').click();expect(page.locator('.message.user')).to_have_text('<script>unsafe</script>');page.get_by_role('button',name='Stop').click();expect(page.locator('#chatstatus')).to_have_text('Response stopped')
  def rtl():
   go('arabic');expect(page.locator('main')).to_have_attribute('dir','rtl');page.locator('#search').fill('سارة');expect(page.locator('#orders tr')).to_have_count(1)
  def creative():
   go('creative');page.get_by_role('button',name='Transform').click();expect(page.locator('#transform')).to_have_attribute('aria-pressed','true')
  def shop():
   go('shop');page.get_by_role('button',name='Add Notebook').click();expect(page.locator('#total')).to_have_text('Total: $18.00');page.get_by_role('button',name='Remove one Notebook').click();expect(page.locator('#total')).to_have_text('Total: $0.00')
  def tokens():
   go('tokens');page.get_by_role('button',name='Primary action').click();expect(page.locator('#actionstatus')).to_have_text('Action executed locally');page.get_by_role('button',name='Dark mode').click();expect(page.locator('html')).to_have_attribute('data-theme','dark')
  def registry():
   go('registry');expect(page.locator('#summary')).to_contain_text('77 of 77');page.locator('#filter').fill('arabic-rtl');expect(page.locator('#results tr')).to_have_count(1)
  for name,fn in [('dashboard',dashboard),('saas',saas),('chat',chat),('rtl',rtl),('creative',creative),('shop',shop),('tokens',tokens),('registry',registry)]:check(name,fn)
  out=ROOT/'reports'/'screenshots';out.mkdir(parents=True,exist_ok=True)
  for width in [320,768,1440]:
   page.set_viewport_size({'width':width,'height':900})
   for route in ['dashboard','saas','chat','arabic','creative','shop','tokens','registry']:
    def layout(route=route,width=width):
     go(route);assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),'document overflow'
     if width in (320,1440):page.screenshot(path=str(out/f'{route}-{width}.png'))
    check(f'{route} width {width}',layout)
  browser.close()
finally:
 server.terminate();server.wait(timeout=10)
summary={'checks':results,'page_errors':errors,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'scope':'Chromium interactions and viewport checks; not full WCAG compliance'}
(ROOT/'reports'/'browser-results.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps(summary,indent=2));sys.exit(bool(summary['failed'] or errors))
