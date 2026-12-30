"""Sesión de hoy, repaso con preguntas distintas, avance en archivo, reto final directo y ruta esencial.  Uso: python3 probar_repaso.py ANCHO ALTO"""
import sys,http.server,threading,functools,socketserver,json,os,re
from playwright.sync_api import sync_playwright as P
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
S=socketserver.ThreadingTCPServer(('127.0.0.1',0),functools.partial(H,directory=R));S.daemon_threads=True;threading.Thread(target=S.serve_forever,daemon=True).start()
W,A=int(sys.argv[1]),int(sys.argv[2]);er=[]
def ve(q,a,b=True):
  print('bien' if a==b else 'MAL ',q,'' if a==b else a);a==b or er.append((q,a,b))
RES="(()=>{const {J,buena}=KP(),x=J.x;return x.tipo=='predecir'?['op',buena(x)]:x.tipo=='completar'?['op',x.op.find(o=>x.q.replace('___',o)==x.sol)]:x.tipo=='elegir'?['op',x.sol]:x.tipo=='bloques'?['bl',x.sol,x.bl,!!x.lin]:['ta',x.sol]})()"
def orden(sol,bl,lin):
  # orden de los bloques que arma la solución
  def f(rest,u):
    rest=rest.strip() if not lin else rest.strip('\n')
    if not rest: return u
    for i,b in enumerate(bl):
      if i not in u and rest.startswith(b if lin else b.strip()):
        r=f(rest[len(b):],u+[i])
        if r is not None: return r
  return f(sol,[])
with P() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_context(viewport=dict(width=W,height=A),has_touch=True,is_mobile=W<800,accept_downloads=True).new_page();g.add_init_script("try{localStorage.setItem('kueri-mapa','plano')}catch{}");g.on('pageerror',lambda e:er.append(str(e)));g.add_init_script('window.FIJO=0');g.set_default_timeout(8000);U=f'http://127.0.0.1:{S.server_address[1]}/'
  av=lambda:json.loads(g.evaluate("localStorage['kueri-avance']||'{}'"))
  def abre(): g.goto(U);g.wait_for_timeout(3500);g.click('#empezar');g.wait_for_timeout(1600)
  def contesta(mal=0):
    n=0;v=0
    for _ in range(90):
      if g.locator('.fin').count(): break
      if g.locator('#cn').inner_text()=='Aprende': g.click('#cb');g.wait_for_timeout(90);continue
      k,*r=g.evaluate(RES);v+=bool(g.evaluate('!!KP().J.x.vari'))
      if n<mal: g.click('#ay');g.wait_for_timeout(60)
      if k=='op': [q.click() for q in g.locator('#pi .hielo').all() if q.inner_text()==r[0]][:1]
      elif k=='bl':
        o=orden(*r);assert o,(r)
        for i in o: g.locator('#pi .hielo').nth(i).click()
      else: g.fill('#ta',r[0])
      g.click('#cb');g.wait_for_timeout(90)
      if g.locator('#cp.bien').count()==0: er.append(('no aceptó',g.evaluate('KP().J.x.id'),r,g.locator('#cd').inner_text()));print(er[-1]);break
      g.click('#cb');g.wait_for_timeout(90);n+=1
    g.wait_for_timeout(250);return n,v
  abre();ve('sin avance no sale la sesión de hoy',g.locator('#hoy').is_visible(),False);ve('sin candados',g.locator('.cand').count(),0)
  # reto final directo
  g.locator('.mundo[data-i="0"] .tx').click();g.wait_for_timeout(500);g.click('.yase');g.wait_for_selector('#clase.ver');contesta();ve('reto superado',g.locator('.fin h3').inner_text(),'¡Prueba superada!');G=av();ve('SQL básico completo',(G['n']['sql-basico'].get('fin'),len(G['mem'])),(1,25));g.click('#cb');g.wait_for_timeout(700)
  # primera lección de Python y su memoria
  g.click('#volver');g.wait_for_timeout(400);g.locator('.mundo[data-i="1"] .tx').click();g.wait_for_timeout(500);ve('sin aviso porque ya terminó SQL','conviene' in g.locator('#lc').inner_text(),False);g.click('#va');g.wait_for_timeout(1500);g.click('#pb');g.wait_for_selector('#clase.ver');contesta();G=av();ve('la lección entró a la memoria','python-basico:0' in G['mem']);g.click('#cb');g.wait_for_timeout(500);g.click('#volver');g.wait_for_timeout(400)
  # pasan los días: todo vence
  g.evaluate("(()=>{const g=JSON.parse(localStorage['kueri-avance']);for(const k in g.mem){g.mem[k][1]='2026-01-02';g.mem[k][4]='2025-12-20'}localStorage['kueri-avance']=JSON.stringify(g)})()");abre();ve('sale la sesión de hoy',g.locator('#hoy small').inner_text(),'6 de repaso y luego Python básico')
  vs=0
  for v in range(3):
    g.click('#hoy') if v==0 else (g.locator('nav button').nth(2).click(),g.wait_for_timeout(400),g.locator('[data-pr=rep]').click(),g.wait_for_timeout(600),g.click('#irep'))
    g.wait_for_selector('#clase.ver');n,x=contesta(2 if v else 0);vs+=x;print('  ',n,'preguntas,',x,'con otros datos')
    if v==0:
      ve('ofrece seguir',g.locator('#cb').inner_text(),'Seguir con algo nuevo');G=av();ve('se guardan las respuestas',(len(G['int']),sum(r[1]>'2026-06' for r in G['mem'].values())),(6,6));g.click('#cb');g.wait_for_selector('#clase.ver');g.wait_for_timeout(700);ve('empieza la lección que sigue',g.evaluate("KP().J.que"),1);g.click('#cx');g.wait_for_timeout(300);g.click('#volver');g.wait_for_timeout(300)
    else: g.click('#cx');g.wait_for_timeout(400);g.evaluate("document.querySelector('#camino.ver')&&document.getElementById('volver').click()")
  ve('hubo preguntas cambiadas',vs>3)
  # avance en archivo
  g.locator('nav button').nth(3).click();g.wait_for_timeout(300)
  with g.expect_download() as d: g.click('#guardar')
  f='/tmp/avance-kueri.json';d.value.save_as(f);A0=av();ve('archivo',json.load(open(f))['avance']['n'],A0['n'])
  g.click('#cero');g.click('#cero');g.wait_for_timeout(200);ve('de cero',av()['n'].get('sql-basico',{}).get('ya',0),0)
  open('/tmp/malo.json','w').write('{"x":1}');g.set_input_files('#archi','/tmp/malo.json');g.wait_for_timeout(300);ve('rechaza otro archivo',g.locator('#seg.ver').count(),0)
  g.set_input_files('#archi',f);g.wait_for_timeout(400);g.click('#segs');g.wait_for_timeout(400);ve('avance recuperado',(av()['n']['sql-basico'],av()['mem']),(A0['n']['sql-basico'],A0['mem']))
  # rutas
  g.locator('nav button').nth(1).click();g.wait_for_timeout(300);g.locator('#carr>.segs button').nth(3).click();c=int(re.search(r'(\d+) lecciones',g.locator('.rn').first.inner_text()).group(1));g.locator('.dos button').nth(0).click();e=int(re.search(r'(\d+) lecciones',g.locator('.rn').first.inner_text()).group(1));print('  completa',c,'esencial',e);ve('la esencial es más corta',e<c*.6);ve('nada se sale',g.evaluate("[...document.querySelectorAll('#carr button:not(.ahora)')].every(b=>b.scrollWidth<=b.clientWidth+1)"))
  abre();ve('recuerda la ruta',(av()['ru'],av()['ese']),(3,1))
print('errores',er);sys.exit(bool(er))
