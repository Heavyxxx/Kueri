"""Candados: qué está cerrado, qué se abre, el aviso de Cielo y que el avance no se pierda.  Uso: python3 probar_candados.py ANCHO ALTO foto.png"""
import sys,http.server,threading,functools,socketserver,json,os,re
from playwright.sync_api import sync_playwright as P
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
S=socketserver.ThreadingTCPServer(('127.0.0.1',0),functools.partial(H,directory=R));S.daemon_threads=True;threading.Thread(target=S.serve_forever,daemon=True).start()
W,A=int(sys.argv[1]),int(sys.argv[2]);er=[];n=[0]
def ve(q,a,b):
  print('bien' if a==b else 'MAL ',q,a);a==b or er.append((q,a,b))
with P() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_context(viewport=dict(width=W,height=A),device_scale_factor=1.5,has_touch=True,is_mobile=W<800).new_page();g.on('pageerror',lambda e:er.append(str(e)));g.set_default_timeout(8000);U=f'http://127.0.0.1:{S.server_address[1]}/'
  def f(): g.screenshot(path=f'/tmp/k{n[0]}.png');n[0]+=1
  def abre(): g.goto(U);g.wait_for_timeout(5000);g.click('#empezar');g.wait_for_timeout(2600)
  cer=lambda:g.evaluate("[...document.querySelectorAll('.gal .mundo')].filter(m=>{const c=m.querySelector('.cand');return m.classList.contains('cerrado_')&&c&&c.querySelector('svg')&&getComputedStyle(c).display!='none'}).map(m=>+m.dataset.i).sort((a,b)=>a-b)")
  av=lambda:g.evaluate("JSON.parse(localStorage['kueri-avance']||'{}').n")
  T=list(range(15));cielo=lambda:(g.locator('nav button').nth(3).click(),g.wait_for_timeout(300),g.locator('#lb0').scroll_into_view_if_needed(),g.wait_for_timeout(200))
  g.goto(U);g.wait_for_timeout(9000)
  ve('en la portada no se asoma nada del mapa',g.evaluate("[...document.querySelectorAll('#mundos,#mundos *,#camino *,#lugar *,#clase *,#libro *,#seg *')].filter(e=>getComputedStyle(e).visibility=='visible').length"),0);f()
  abre();ve('al empezar, todos con candado menos SQL',cer(),T[1:]);f();g.evaluate("document.querySelector('.gal').scrollTop=9999");g.wait_for_timeout(900);f()
  for _ in 0,1: g.click('#sig');g.wait_for_timeout(1300);f()
  g.click('#ant');g.wait_for_timeout(900);g.click('#ant');g.wait_for_timeout(900)
  g.locator('.mundo[data-i="3"] .tx').click();g.wait_for_timeout(900);ve('Excel pide',g.locator('#lc').inner_text()[:35],'Se abre al terminar SQL básico. Si ');g.click('#sale')
  cielo();g.click('#lb0');g.wait_for_timeout(500);f();g.evaluate('history.back()');g.wait_for_timeout(600);ve('el gesto cierra el aviso y no abre nada',(g.locator('#seg.ver').count(),len(cer())),(0,14))
  g.click('#lb0');g.click('#segn');g.wait_for_timeout(300);ve('paso a paso',len(cer()),14)
  g.click('#lb0');g.click('#segs');g.wait_for_timeout(400);ve('abrir todos',(len(cer()),g.get_attribute('#lb0','aria-checked')),(0,'true'));f()
  g.locator('nav button').nth(0).click();g.click('#sig');g.wait_for_timeout(900);g.locator('.mundo[data-i="8"] .tx').click();g.wait_for_timeout(700);g.click('#va');g.wait_for_timeout(900);ve('no hay Saltar ni lecciones adelantadas',g.locator('.nodo[aria-label*=bloqueada]').count()>5,True)
  g.click('#pb');EX={e['id']:e for l in json.load(open(R+'/contenido/ml-basico.json'))['lecciones'] for e in l['ej']}
  for _ in range(40):
    if g.locator('.fin').count(): break
    if g.locator('#cn').inner_text()=='Aprende': g.click('#cb');g.wait_for_timeout(200);continue
    assert not g.locator('#sa').is_visible();e=EX[g.evaluate("document.getElementById('cz').dataset.e")]
    if e['tipo']=='elegir': g.locator('#pi .hielo',has_text=re.compile('^'+re.escape(e['sol'])+'$')).click()
    elif e['tipo']=='numero': g.fill('#nu',str(e['sol']))
    elif e['tipo']=='escribir': g.fill('#ta',e['sol'])
    else:
      for q in (e['sol'] if e['tipo']=='ordenar' else []): g.locator('#pi .hielo:visible',has_text=re.compile('^'+re.escape(q)+'$')).first.click()
      if e['tipo'] in('completar','predecir'): g.locator('#pi .hielo').first.click()
      if e['tipo']=='corregir': g.fill('#ta',e['sol'])
      if e['tipo']=='tocar': g.locator('.tq').first.click()
      if e['tipo']=='marcar': [g.locator('#cz [data-c="'+c+'"]').click() for c in e['sol']]
    g.click('#cb');g.wait_for_timeout(150)
    if g.locator('#cb').inner_text()=='Intentar otra vez': g.click('#cb');g.wait_for_timeout(100);continue
    g.click('#cb');g.wait_for_timeout(150)
  g.wait_for_timeout(500);ve('con todo abierto el avance cuenta',av()['ml-basico']['ya'],1);g.click('#cb');g.wait_for_timeout(400);g.click('#volver');g.wait_for_timeout(400)
  cielo();g.click('#lb0');g.wait_for_timeout(400);ve('vuelven los candados y también lo empezado se cierra',cer(),T[1:]);ve('el avance sigue',av()['ml-basico']['ya'],1)
  abre();ve('después de cerrar y abrir la app',cer(),T[1:])
  g.evaluate("localStorage['kueri-avance']=JSON.stringify({n:{'sql-basico':{ya:4,est:{}},'excel-basico':{ya:1,est:{0:3}}},m:3})");abre();ve('Excel empezado lleva candado',3 in cer(),True);ve('Sigue aquí apunta a un mundo abierto',g.evaluate("document.querySelector('.aqui').closest('.mundo').dataset.i"),'0');f()
  g.evaluate("localStorage['kueri-avance']=JSON.stringify({n:{'sql-basico':{ya:31,est:{},fin:1}}})");abre();ve('al terminar SQL básico se abren',[i for i in T if i not in cer()],[0,1,2,3,4,5,6,7,14]);f()
  h=int(296*A/W);M=Image.new('RGB',(n[0]*300,h),'#888')
  for k in range(n[0]): M.paste(Image.open(f'/tmp/k{k}.png').convert('RGB').resize((296,h)),(k*300,0))
  M.save(sys.argv[3]);print('errores',er)
sys.exit(bool(er))
