"""Prueba el botón/gesto de regresar, los totales de Cielo y toma fotos con avance simulado.  Uso: python3 regresar.py ANCHO ALTO [foto.png]"""
import sys,http.server,threading,functools,socketserver,json,os
from playwright.sync_api import sync_playwright as P
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
S=socketserver.ThreadingTCPServer(('127.0.0.1',0),functools.partial(H,directory=R));S.daemon_threads=True;threading.Thread(target=S.serve_forever,daemon=True).start()
W,A=int(sys.argv[1]),int(sys.argv[2]);er=[];n=[0];mal=0
G={"n":{"sql-basico":{"ya":31,"est":{str(i):3 for i in range(31)},"fin":1},"sql-intermedio":{"ya":14,"est":{str(i):2 for i in range(14)}},"python-basico":{"ya":9,"est":{str(i):3 for i in range(9)}},"ml-basico":{"ya":5,"est":{str(i):3 for i in range(5)}}},"salto":{},"rep":[],"racha":4,"dia":"","m":0}
with P() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');c=b.new_context(viewport=dict(width=W,height=A),device_scale_factor=1.5,has_touch=True,is_mobile=W<800);g=c.new_page();g.add_init_script("try{localStorage.setItem('kueri-mapa','plano')}catch{}");g.on('pageerror',lambda e:er.append(str(e)))
  U=f'http://127.0.0.1:{S.server_address[1]}/?pruebas=1'
  ids=[z['id'] for z in json.load(open(R+'/contenido/indice.json'))['niveles']]
  assert all(k in ids for k in G['n']),ids[:6]
  g.goto(U);g.evaluate("g=>localStorage.setItem('kueri-avance',JSON.stringify(g))",G);g.goto('about:blank');g.goto(U);g.wait_for_timeout(5200)
  E=lambda:g.evaluate("[document.getElementById('tel').dataset.p,[...document.querySelectorAll('.vista')].findIndex(v=>!v.hidden),...['lugar','camino','clase','libro','ter','aviso'].filter(i=>document.getElementById(i).classList.contains('ver')),history.state&&history.state.k].join(' ')")
  def f(): g.screenshot(path=f'/tmp/r{n[0]}.png');n[0]+=1
  def ve(q,x):
    global mal
    e=E();ok=e==x;mal+=not ok;print('bien' if ok else 'MAL ',q,'|',e,'' if ok else '| se esperaba '+x)
  def at(): g.evaluate('history.back()');g.wait_for_timeout(750)
  def toca(s,k=0,ms=1100): g.locator(s).nth(k).click();g.wait_for_timeout(ms)
  toca('#empezar',ms=3000);ve('mapa','mundos 0 1');f()
  toca('nav button',3);ve('cielo','mundos 3 2');f();g.evaluate("document.querySelector('.vista[data-v=\"3\"] .hoja').scrollTop=9999");g.wait_for_timeout(200);f()
  num=g.evaluate("[0,1,2,3,4,5].map(i=>document.getElementById('g'+i).textContent)");print(num)
  tot=[0]*6
  for z in json.load(open(R+'/contenido/indice.json'))['niveles']: tot[z['mundo']//5]+=len(json.load(open(R+'/contenido/'+z['archivo']))['lecciones'])-1
  if [int(x.split(' de ')[1].split()[0]) for x in num]!=tot: mal+=1;print('MAL totales',tot)
  at();ve('regresa de cielo al mapa','mundos 0 1')
  toca('nav button',1);f();at();ve('regresa de ruta','mundos 0 1')
  g.evaluate("document.querySelector('.mundo[data-i=\"0\"] .tx').scrollIntoView()");g.locator('.mundo[data-i="0"] .tx').click();g.wait_for_timeout(1100);ve('planeta','mundos 0 lugar 2');f()
  at();ve('regresa del planeta','mundos 0 1')
  g.locator('.mundo[data-i="0"] .tx').click();g.wait_for_timeout(900);toca('#lv button',0,300);toca('#va');ve('camino','mundos 0 camino 2');f()
  toca('.nodo',0,500);toca('#pb');ve('lección','mundos 0 camino clase 3')
  at();ve('regresa de lección sin empezar','mundos 0 camino 2')
  toca('#pb')
  while g.locator('#cn').inner_text()=='Aprende': toca('#cb',ms=300)
  toca('#sa',ms=600);at();ve('avisa antes de perder la lección','mundos 0 camino clase aviso 2');f()
  g.locator('#cz').click(position=dict(x=5,y=5));g.wait_for_timeout(500);ve('siguió jugando','mundos 0 camino clase 3')
  while g.locator('.fin').count()==0: toca('#sa' if g.locator('#sa').is_visible() else '#cb',ms=350)
  g.wait_for_timeout(1500);f();at();ve('regresa del final','mundos 0 camino 2')
  at();ve('regresa al mapa','mundos 0 1')
  at();ve('avisa antes de salir','mundos 0 aviso 0');f()
  g.locator('#tit').click();g.wait_for_timeout(400);ve('todas las galaxias','mundos 0 2');f();at();ve('cierra las galaxias','mundos 0 1')
  toca('nav button',2);g.locator('.pt').nth(0).click();g.wait_for_timeout(900);f();at();at();ve('práctica y regreso doble','mundos 0 1')
  toca('nav button',1);toca('#tren button',1,1000);toca('#va');at();ve('ruta, mundo, camino y regreso','mundos 1 2')
  toca('#tren button',0,1000);toca('#sale');ve('cerrar con la X empareja','mundos 1 2')
  for i in range(3):
    toca('#carr>.segs button',i,500);f()
  g.evaluate("document.querySelector('#cara').scrollIntoView()");toca('.cie .abreg',0,900);ve('guía','mundos 1 libro 3');f();toca('.lee',0,600);ve('capítulo','mundos 1 libro 4');f()
  toca('.te',0,500);ve('definición','mundos 1 libro ter 5');f();at();ve('cierra definición','mundos 1 libro 4');at();ve('al índice','mundos 1 libro 3')
  for i in (3,4): toca('.ind button',i,500);f();g.evaluate("document.getElementById('bz').scrollTop=700");g.wait_for_timeout(200);f();at()
  at();ve('de la guía a ruta','mundos 1 2')
  toca('nav button',2);g.locator('[data-pr=glo]').click();g.wait_for_timeout(900);ve('glosario','mundos 2 libro 3');f()
  g.fill('#bq','overfitting');g.wait_for_timeout(300);f();toca('.irm',0,1000);ve('del glosario al mundo','mundos 2 lugar 3');at();ve('y regreso','mundos 2 2')
  g.reload();g.wait_for_timeout(1500);ve('recarga','app 0 0')
  print('errores',er,'| fallas',mal)
  if len(sys.argv)>3:
    h=int(296*A/W);C=(n[0]+2)//3;M=Image.new('RGB',(C*300,3*(h+8)),'#888')
    for k in range(n[0]): M.paste(Image.open(f'/tmp/r{k}.png').convert('RGB').resize((296,h)),(k%C*300,k//C*(h+8)))
    M.save(sys.argv[3])
sys.exit(bool(mal or er))
