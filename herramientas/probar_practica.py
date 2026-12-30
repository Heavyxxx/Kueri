"""Recorre la portada y todo Práctica: reto, temas, las 8 misiones resueltas, entrevista, laboratorio, portafolio y tarjetas.  Uso: python3 probar_practica.py ANCHO ALTO foto.png"""
import sys,http.server,threading,functools,socketserver,json,os,re
from playwright.sync_api import sync_playwright as P
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
S=socketserver.ThreadingTCPServer(('127.0.0.1',0),functools.partial(H,directory=R));S.daemon_threads=True;threading.Thread(target=S.serve_forever,daemon=True).start()
W,A=int(sys.argv[1]),int(sys.argv[2]);er=[];F=[]
G={"n":{"sql-basico":{"ya":31,"est":{str(i):3 for i in range(31)},"fin":1},"sql-intermedio":{"ya":14,"est":{str(i):2 for i in range(14)}},"python-basico":{"ya":9,"est":{str(i):3 for i in range(9)}}},"salto":{},"rep":[],"racha":4,"dia":"","m":0}
with P() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');c=b.new_context(viewport=dict(width=W,height=A),device_scale_factor=1.5,has_touch=True,is_mobile=W<800);g=c.new_page();g.add_init_script("try{localStorage.setItem('kueri-mapa','plano')}catch{}");g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:260]));g.set_default_timeout(25000)
  U=f'http://127.0.0.1:{S.server_address[1]}/?pruebas=1'
  def f(): g.screenshot(path=f'/tmp/q{len(F)}.png');F.append(1)
  def t(s,k=0,ms=500): g.locator(s).nth(k).click();g.wait_for_timeout(ms)
  col=lambda:g.evaluate("document.querySelector('meta[name=theme-color]').content")
  def barrido(q):
    x=g.evaluate("(()=>{const z=document.getElementById('bz'),R=z.getBoundingClientRect();return [...z.querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>R.right+1&&!e.closest('.chips,.lt,.teclas,.tw,svg,.pa,.cp')}).slice(0,2).map(e=>e.tagName+'.'+e.className)})()")
    if x: er.append((q,x))
  g.goto(U);k=[]
  for _ in range(4): g.wait_for_timeout(350);k.append(col())
  if set(k)!={'#050506'}: er.append(('barra en Yago',k))
  g.wait_for_timeout(5600);print('barra portada',col());f()
  g.evaluate("g=>localStorage.setItem('kueri-avance',JSON.stringify(g))",G);g.reload();g.wait_for_timeout(5200);f()
  t('#empezar',ms=2600);t('nav button',2,700);f()
  t('[data-pr=reto]',ms=900);f();barrido('reto');t('#rj',ms=1600);f()
  def juega():
    for _ in range(80):
      if g.locator('.fin').count(): return
      if g.locator('#cn').inner_text()=='Aprende': t('#cb',ms=250);continue
      x=g.evaluate("cz.dataset.e") if 0 else g.evaluate("document.getElementById('cz').dataset.e")
      e=EX.get(x)
      if e and e['tipo']=='escribir': g.fill('#ta',e['sol'])
      elif e and e['tipo']=='elegir': g.locator('#pi .hielo',has_text=re.compile('^'+re.escape(e['sol'])+'$')).click()
      elif e: g.fill('#nu',str(e['sol']))
      else: t('#sa',ms=250);continue
      g.click('#cb');g.wait_for_timeout(200)
      if g.locator('#cp.bien').count()==0: er.append(('mal',x,g.locator('#cd').inner_text()));return
      g.click('#cb');g.wait_for_timeout(200)
    er.append('no termina')
  D=json.load(open(R+'/contenido/misiones.json'));EX={e['id']:e for m in D for e in m['ej']}
  juega();g.wait_for_timeout(900);t('#cb',ms=700);t('.temas button',8,2500);juega();t('#cb',ms=700);t('#bx')
  t('[data-pr=mis]',ms=900);f();barrido('mis')
  for i in range(8):
    t('.casos button',i,400);barrido(('caso',i))
    if i==0: f()
    t('#ca',ms=700)
    if i==0: f()
    juega();g.wait_for_timeout(700)
    if i==0: f()
    t('#cb',ms=500);t('#bx',ms=350)
  if g.locator('.casos .e3').count()!=8: er.append('misiones sin guardar')
  f();t('#bx');t('[data-pr=ent]',ms=900);f()
  for i in range(8): t('.chips button',i,150);barrido(('ent',i))
  t('.pregs summary');f();t('#sim')
  for i in range(6):
    if i==0: f()
    t('#vr',ms=150)
    if i==0: f()
    t('.dosb button',i%2,200)
  f();t('.sigc');t('#bx');t('[data-pr=por]',ms=900);f();t('.casos button',7);t('.lpas button',0,100);t('.lpas button',1,100);f();barrido('proy');t('#cop',ms=300);t('#bx',ms=300);t('#bx')
  t('[data-pr=lab]',ms=1500);t('#lr',ms=500);f()
  for m in (0,1):
    t('.lab .segs button',m,300)
    for i in range(g.locator('.ejs button').count()):
      t('.ejs button',i,500)
      if g.locator('#lo .ojo, #lo q').count(): er.append(('lab',m,i,g.locator('#lo').inner_text()[:200]))
      if (m,i)==(1,2): f()
  open('/tmp/Mis Gastos 2026.csv','wb').write('Fecha;Categoría;Monto\n2026-12-01;Comida;120.5\n2026-12-02;Transporte;\n'.encode('cp1252'))
  t('.lab .segs button',0,200);g.set_input_files('#lf','/tmp/Mis Gastos 2026.csv');g.wait_for_timeout(600);x=g.locator('#lo').inner_text();f()
  if 'categoria' not in x or 'NULL' not in x: er.append(('csv',x))
  g.fill('#lq','SELEC 1');t('#lr');print(g.locator('#lo').inner_text());t('#bx')
  t('[data-pr=glo]',ms=900);t('#tarj');f();t('.carta');f()
  for i in range(30):
    if not g.locator('.carta').count(): break
    if g.locator('.dosb:not([hidden])').count()==0: t('.carta',ms=60)
    t('.dosb button',1 if i else 0,60)
  f();t('.sigc');t('#bx');f()
  print('errores',er);h=int(296*A/W);n=len(F);C=9;M=Image.new('RGB',(C*300,(n+C-1)//C*(h+6)),'#888')
  for k in range(n): M.paste(Image.open(f'/tmp/q{k}.png').convert('RGB').resize((296,h)),(k%C*300,k//C*(h+6)))
  M.save(sys.argv[3])
sys.exit(bool(er))
