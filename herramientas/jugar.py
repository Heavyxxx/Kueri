"""Juega Kueri completo en un navegador, como lo haría una persona.  Uso: python3 jugar.py ANCHO ALTO"""
import json,re,subprocess,sys,time
from playwright.sync_api import sync_playwright as P
W,H=int(sys.argv[1]),int(sys.argv[2]);I=json.load(open('../contenido/indice.json'))['niveles'];sv=subprocess.Popen([sys.executable,'-m','http.server',str(8200+W%100),'--bind','127.0.0.1'],cwd='..',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1);U=f'http://127.0.0.1:{8200+W%100}/'
n1=lambda s:re.sub(r'\s+',' ',s.replace('\xa0',' ')).strip();fallos=0;VI=set();IN=[]
def mal(*a):
  global fallos;fallos+=1;print('FALLO',*a)
try:
 with P() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--no-proxy-server']);x=b.new_context(viewport=dict(width=W,height=H),has_touch=True);g=x.new_page();g.add_init_script('window.FIJO=1');g.add_init_script("try{localStorage.setItem('kueri-mapa','plano')}catch{}");g.on('pageerror',lambda e:mal('js',e,(e.stack or '')[:300]));g.set_default_timeout(25000)
  sh=lambda k:g.screenshot(path=f'/tmp/j{W}-{k}.png')
  def abre():
    g.goto(U,wait_until='commit');g.wait_for_timeout(700);g.click('#app',position=dict(x=20,y=20));g.wait_for_timeout(200);g.add_style_tag(content='#cz>*,.fin *,.tb td,.dice .car{animation-duration:.01s!important;animation-delay:0s!important}');g.click('#empezar');g.wait_for_timeout(400);g.keyboard.press('Escape');g.wait_for_timeout(1200);g.click('.aqui');g.wait_for_timeout(700)
  def juega(C,fallas=0,foto=None):
    EJ=[e for l in C['lecciones'] for e in l['ej']];k=0
    while True:
      g.wait_for_timeout(25)
      if g.locator('.fin').count():return k
      mix=C.get('motor')=='mix';i=g.evaluate("document.querySelector('#cz').dataset.e||''") if mix or C.get('motor') in('est','xl','git') else '';eX=next((e for e in EJ if e['id']==i),None) if mix and i else None
      if C.get('motor') in('est','xl','git') or mix and not(eX and eX.get('mo') in('py','sql')):
        an=g.evaluate("document.querySelector('#cz').scrollWidth>document.querySelector('#cz').clientWidth+1")
        if an: mal('ancho',i or g.inner_text('#cz h3')[:40])
        fu=g.evaluate("[...document.querySelectorAll('.gd svg')].flatMap(s=>{const b=s.getBoundingClientRect(),t=[...s.querySelectorAll('text')].map(x=>[x.textContent,x.getBoundingClientRect()]),r=[];t.forEach(([a,p],i)=>{if(p.left<b.left-9||p.right>b.right+9)r.push('fuera: '+a);t.slice(i+1).forEach(([c,q])=>{if(Math.min(p.right,q.right)-Math.max(p.left,q.left)>2&&Math.min(p.bottom,q.bottom)-Math.max(p.top,q.top)>5)r.push('encima: '+a+' / '+c)})});return r})")
        if fu and (i or g.inner_text('#cz h3')) not in VI: VI.add(i or g.inner_text('#cz h3'));mal('texto',i or g.inner_text('#cz h3')[:50],fu[:3])
        if not i:
          if foto and 'intros' in sys.argv:g.wait_for_timeout(900);sh('in%03d'%len(IN));IN.append(1)
          g.click('#cb');continue
        e=next(e for e in EJ if e['id']==i)
        if k<fallas:g.click('#ay');g.wait_for_timeout(20)
        t=e['tipo']
        if t=='numero':g.fill('#nu',str(e['sol']))
        elif t=='elegir':g.locator('#pi .hielo').nth((g.locator('#pi .hielo.gr>span') if e.get('gop') else g.locator('#pi .hielo')).all_text_contents().index(e['sol'])).click()
        elif t=='formula':
          # la mitad se escribe con teclado; la otra mitad, tocando celdas y teclas
          s=e['sol']
          if k%2:g.fill('#fx',s)
          else:
            g.fill('#fx','=');g.evaluate("document.getElementById('fx').blur()");rs=g.evaluate("s=>HOJA.refs(s).map(r=>[r.i,r.z,r.h])",s);p=1
            for a,z,ho in rs+[[len(s),len(s),None]]:
              if a>p:g.evaluate("t=>{const i=document.getElementById('fx');i.setRangeText(t,i.value.length,i.value.length,'end');i.dispatchEvent(new Event('input'))}",s[p:a])
              if z>a:
                tr=s[a:z]
                if ho or '$' in tr or g.locator(f'#xw td[data-c="{tr.split(":")[0]}"]').count()==0:g.evaluate("t=>{const i=document.getElementById('fx');i.setRangeText(t,i.value.length,i.value.length,'end');i.dispatchEvent(new Event('input'))}",tr)
                else:
                  q=tr.split(':');g.locator('#xw').scroll_into_view_if_needed();g.locator(f'#xw td[data-c="{q[0]}"]').scroll_into_view_if_needed();c1=g.locator(f'#xw td[data-c="{q[0]}"]').bounding_box();c2=g.locator(f'#xw td[data-c="{q[-1]}"]').bounding_box();g.mouse.move(c1['x']+c1['width']/2,c1['y']+c1['height']/2);g.mouse.down()
                  if len(q)>1:g.mouse.move(c2['x']+c2['width']/2,c2['y']+c2['height']/2,steps=3)
                  g.mouse.up()
              p=z
            if g.input_value('#fx')!=s:mal('tocar celdas no escribió la fórmula',i,g.input_value('#fx'),s);g.fill('#fx',s)
        elif t=='consola':
          for q in e['sol']:
            # la mitad se escribe con teclado; la otra, con las teclas de la pantalla
            if k%2:
              g.fill('#co','')
              for pz in re.findall(r'"[^"]*"|\S+',q):
                b_=g.locator('#te button').get_by_text(pz,exact=True)
                if b_.count():b_.first.click()
                else:g.evaluate("t=>{const c=document.getElementById('co');c.value=c.value+(c.value&&!/[\\s\\/]$/.test(c.value)?' ':'')+t}",pz)
              g.click('#co_') if re.sub(r'\s+','',g.input_value('#co'))==re.sub(r'\s+','',q) else (mal('teclas',i,g.input_value('#co'),q),g.fill('#co',q),g.press('#co','Enter'))
            else:g.fill('#co',q);g.press('#co','Enter')
            if g.locator('#ed').count():g.fill('#ed',e['edita'][q.split()[1].split('/')[-1]]);g.click('#eg')
        elif t=='marcar':
          for q in e['sol']:g.locator(f'#xw td[data-c="{q}"]').click()
        elif t=='celda':
          q=e['sol'].split('!')[-1].split(':')
          if '!' in e['sol']:g.locator('#xl .pes button').filter(has_text=e['sol'].split('!')[0]).click()
          g.locator('#xw').scroll_into_view_if_needed();c1=g.locator(f'#xw td[data-c="{q[0]}"]').bounding_box();c2=g.locator(f'#xw td[data-c="{q[-1]}"]').bounding_box();g.mouse.move(c1['x']+c1['width']/2,c1['y']+c1['height']/2);g.mouse.down();g.mouse.move(c2['x']+c2['width']/2,c2['y']+c2['height']/2,steps=3);g.mouse.up()
        elif t=='tabla':
          for c,vs in e['meta']['f'].items():
            g.locator(f'#xw [data-k="{c}"]').click()
            for v in vs:g.locator(f'#mt [data-v="{v}"]').click()
          if e['meta']['o']:
            c,d=e['meta']['o']
            if g.locator(f'#xw [data-k="{c}"]').get_attribute('aria-expanded')!='true':g.locator(f'#xw [data-k="{c}"]').click()
            g.locator(f'#mt [data-d="{d}"]').click()
        elif t=='dinamica':
          for s_ in('fi','co','va','op'):
            v=e['meta'].get(s_)
            if v and g.locator(f'#mt [data-s="{s_}"][data-v="{v}"]').get_attribute('aria-pressed')!='true':g.locator(f'#mt [data-s="{s_}"][data-v="{v}"]').click()
        elif t=='tocar':g.locator(f'.tq[data-i="{e["sol"]}"]').first.click()
        elif t=='ordenar':
          for o in e['sol']:g.locator('#pi .hielo').nth(e['bl'].index(o)).click()
        else:g.evaluate("([a,b,c,x])=>{const m=document.getElementById('mo');for(let v=a;v<=b;v+=c){m.value=v;m.dispatchEvent(new Event('input'));const q=GRAF.cuenta(x.meta[0],GRAF.con(x,+m.value));if(q>=x.meta[1]&&q<=x.meta[2])break}}",[*e['r'][:3],e])
        if t=='mover' and k>0 and g.evaluate("(g=>g&&g.getBoundingClientRect().bottom>document.getElementById('cp').getBoundingClientRect().top+4)(document.getElementById('mo'))"):mal('control escondido',i)
        if foto and e['id'] in foto:g.wait_for_timeout(900);sh(e['id'])
        if g.evaluate("document.getElementById('cb').classList.contains('espera')"):mal('botón en espera con respuesta',i)
        g.click('#cb');g.wait_for_timeout(25)
        if g.get_attribute('#cp','class')!='bien':mal(i,g.inner_text('#cd'));return -1
        if foto and e['id'] in foto:g.wait_for_timeout(300);sh(e['id']+'-ok')
        if g.evaluate("document.getElementById('cb').getBoundingClientRect().bottom>innerHeight"):mal('panel fuera',i)
        g.click('#cb');k+=1;continue
      if g.locator('#pi,#ta').count()==0:
        if g.evaluate("document.querySelector('#cz').scrollWidth>document.querySelector('#cz').clientWidth+1"):mal('ancho intro',g.inner_text('#cz h3')[:50])
        g.click('#cb');continue
      h=g.text_content('#cz h3');c=[e for e in EJ if n1(e['pide'])==n1(h)] if not eX else [eX]
      if len(c)>1:
        q=n1(g.locator('#cz .sql').first.inner_text() or g.locator('#cz .sql').first.text_content()) if g.locator('#cz .sql').count() else '';v=n1(g.input_value('#ta')) if g.locator('#ta').count() else ''
        tx=[n1(o) for o in g.locator('#pi .hielo').all_text_contents()]
        c=[e for e in c if (e['tipo']=='predecir' and n1(e.get('ver',(e['antes']+'\n' if e.get('antes') else '')+e['sol']))==q) or (e['tipo']=='corregir' and n1(e['q'])==v) or (e['tipo'] in('completar','bloques') and sorted(n1(o) for o in e.get('op',e.get('bl')))==sorted(tx)) or (e['tipo']=='escribir' and g.locator('#ta').count() and not v)]
      if not c:sh('perdido');mal('no la encuentro',repr(h),z['id']);raise SystemExit
      e=c[0]
      if k<fallas:g.click('#ay');g.wait_for_timeout(20)
      if e['tipo']=='bloques':
        py=e.get('lin');r=e['sol'] if py else n1(e['sol']);u=set();S=sorted(range(len(e['bl'])),key=lambda i:-len(e['bl'][i]))
        while r:
          i=next(i for i in S if i not in u and r.startswith(e['bl'][i]) and (not py or r[len(e['bl'][i]):][:1] in('','\n')));u.add(i);g.locator('#pi .hielo').nth(i).click();r=r[len(e['bl'][i]):].lstrip('\n') if py else r[len(e['bl'][i]):].strip()
      elif 'op' in e:
        for o in e['op']:
          ok=n1(e['q'].replace('___',o))==n1(e['sol']) if e['tipo']=='completar' else (o==(e.get('fijo') or g.evaluate('x=>KPY.prog(x,x.sol).sale.trimEnd()',e))) if C.get('motor')=='py' or eX and eX.get('mo')=='py' else g.evaluate("([x,o,d])=>{if(x.fijo)return x.fijo==o;const s=KSQL.exec(x.sol,d);return ({filas:''+s.filas.length,columnas:''+s.cols.length,valores:s.filas.map(f=>f[0]).join(', '),titulos:s.cols.join(', ')})[x.mide]==o}",[e,o,C.get('datos')])
          if ok:g.locator('#pi .hielo').nth(g.locator('#pi .hielo').all_text_contents().index(o)).click();break
      else:g.fill('#ta',e['sol'])
      if foto and e['id'] in foto:g.wait_for_timeout(250);sh(e['id'])
      if g.evaluate("document.getElementById('cb').classList.contains('espera')"):mal('botón en espera con respuesta',e['id'])
      if g.evaluate("document.querySelector('#cz').scrollWidth>document.querySelector('#cz').clientWidth+1"):mal('ancho',e['id'])
      g.click('#cb');g.wait_for_timeout(25)
      if g.get_attribute('#cp','class')!='bien':mal(e['id'],g.inner_text('#cd'));return -1
      if foto and e['id'] in foto:g.wait_for_timeout(300);sh(e['id']+'-ok')
      if g.evaluate("document.getElementById('cb').getBoundingClientRect().bottom>innerHeight"):mal('panel fuera',e['id'])
      g.click('#cb');k+=1
  av=lambda:json.loads(g.evaluate("localStorage['kueri-avance']"))
  FO={'ia-b-01-2','ia-b-06-3','ia-b-jefe-4','ia-i-03-2','ia-i-10-4','ia-i-jefe-5','ia-a-01-2','ia-a-03-2','ia-a-jefe-2','eti-b-02-5','eti-b-09-3','eti-b-jefe-3','eti-i-05-3','eti-i-11-2','eti-i-jefe-2','eti-a-02-3','eti-a-07-4','eti-a-jefe-3','dl-b-02-6','dl-b-05-5','dl-b-06-2','dl-b-10-3','dl-b-20-2','dl-b-jefe-4','dl-i-01-1','dl-i-13-3','dl-i-14-6','dl-i-18-4','dl-a-01-5','dl-a-06-6','dl-a-17-4','dl-a-jefe-5','nub-b-01-4','nub-b-06-3','nub-b-11-5','nub-b-17-5','nub-i-01-3','nub-i-05-4','nub-i-12-4','nub-i-19-2','nub-a-02-5','nub-a-06-1','nub-a-11-1','nub-a-14-6','ing-b-04-1','ing-b-07-2','ing-b-14-1','ing-b-23-5','ing-b-jefe-4','ing-i-03-2','ing-i-06-3','ing-i-08-5','ing-i-20-3','ing-i-jefe-3','ing-a-07-1','ing-a-17-1','ing-a-20-1','ing-a-jefe-3','neg-b-02-4','neg-b-04-6','neg-b-07-3','neg-b-11-3','neg-b-14-4','neg-b-19-2','neg-b-jefe-5','neg-i-01-2','neg-i-02-4','neg-i-04-4','neg-i-08-6','neg-i-12-1','neg-i-18-6','neg-i-19-1','neg-a-01-4','neg-a-07-3','neg-a-09-1','neg-a-12-2','neg-a-jefe-1','ml-a-04-1','ml-a-07-4','ml-a-10-1','ml-a-12-6','ml-a-15-3','ml-a-16-2','ml-a-20-3','ml-a-21-3','ml-a-25-1','ml-a-27-2','ml-a-jefe-4','ml-i-01-2','ml-i-06-1','ml-i-09-4','ml-i-12-5','ml-i-15-5','ml-i-18-2','ml-i-21-2','ml-i-24-1','ml-i-26-1','ml-i-27-5','ml-i-28-1','ml-i-jefe-3','ml-b-01-3','ml-b-06-6','ml-b-13-3','ml-b-15-5','ml-b-16-1','ml-b-19-3','ml-b-21-1','ml-b-25-5','ml-b-18-4','ml-b-09-5','ml-b-jefe-3','ml-b-20-5','mat-a-01-4','mat-a-04-2','mat-a-09-2','mat-a-11-1','mat-a-14-4','mat-a-17-5','mat-a-24-5','mat-a-jefe-6','mat-a-jefe-7','mat-i-05-3','mat-i-06-1','mat-i-07-3','mat-i-09-3','mat-i-12-1','mat-i-12-2','mat-i-17-5','mat-i-20-5','mat-i-22-3','mat-i-23-3','mat-i-jefe-5','mat-i-jefe-6','mat-b-05-6','mat-b-08-2','mat-b-09-3','mat-b-10-4','mat-b-11-2','mat-b-14-2','mat-b-15-3','mat-b-17-4','mat-b-21-5','mat-b-20-4','mat-b-24-4','mat-b-jefe-4','mat-b-jefe-6','vis-i-02-1','vis-i-03-3','vis-i-05-4','vis-i-09-1','vis-i-14-2','vis-i-15-1','vis-i-18-5','vis-i-20-2','vis-i-jefe-5','vis-a-01-2','vis-a-06-1','vis-a-07-4','vis-a-11-3','vis-a-11-6','vis-a-12-6','vis-a-14-4','vis-a-15-4','vis-a-18-1','vis-a-jefe-6','vis-b-02-4','vis-b-05-4','vis-b-09-1','vis-b-10-6','vis-b-12-1','vis-b-13-2','vis-b-16-5','vis-b-20-4','vis-b-24-6','vis-b-04-4','vis-b-19-4','vis-b-jefe-7','vis-b-08-2','lim-i-05-1','lim-i-03-4','lim-i-15-3','lim-i-13-1','lim-i-18-4','lim-i-23-3','lim-i-10-3','lim-a-02-5','lim-a-04-1','lim-a-05-3','lim-a-12-1','lim-a-14-1','lim-a-18-1','lim-a-08-2','lim-b-01-1','lim-b-06-1','lim-b-06-5','lim-b-09-3','lim-b-14-3','lim-b-16-1','lim-b-18-1','lim-b-19-1','lim-b-21-3','lim-b-25-3','lim-b-jefe-1','lim-b-12-3','xl-b-18-1','xl-b-21-4','xl-b-23-4','xl-b-25-1','xl-i-19-3','xl-i-24-3','xl-i-17-1','xl-a-12-2','xl-a-13-1','xl-a-16-1','xl-a-20-4','git-b-13-2','git-b-15-3','git-i-15-1','git-i-13-2','git-i-14-2','git-a-10-1','git-a-13-1','git-a-15-1','git-b-01-2','git-b-02-5','git-b-03-4','git-b-06-6','git-b-08-4','git-b-10-1','git-b-10-3','git-b-11-2','git-i-03-4','git-i-04-3','git-i-05-1','git-i-05-2','git-i-06-2','git-i-06-6','git-i-07-3','git-i-08-2','git-a-04-1','git-a-05-3','git-a-01-3','git-a-03-1','git-a-07-5','xl-i-01-3','xl-i-03-4','xl-i-05-4','xl-i-11-2','xl-i-12-5','xl-i-13-1','xl-i-14-1','xl-i-14-2','xl-i-15-2','xl-a-01-1','xl-a-02-2','xl-a-04-2','xl-a-07-1','xl-a-10-2','xl-a-10-6','xl-a-09-2','xl-b-01-4','xl-b-02-1','xl-b-03-1','xl-b-06-1','xl-b-07-5','xl-b-10-1','xl-b-12-4','xl-b-13-4','xl-b-15-4','xl-b-11-4','xl-b-14-3','xl-b-13-1','est-a-01-4','est-a-03-4','est-a-05-1','est-a-12-5','est-a-13-1','est-a-14-5','est-a-15-1','est-a-18-6','est-a-04-5','est-a-20-3','est-a-08-6','est-a-20-6','est-i-02-3','est-i-05-4','est-i-08-2','est-i-09-4','est-i-09-6','est-i-10-1','est-i-12-2','est-i-16-3','est-i-16-5','est-i-22-1','est-i-22-5','est-i-23-4','est-i-24-3','est-i-18-4','est-i-19-4','est-i-15-5','est-b-01-2','est-b-06-2','est-b-06-1','est-b-04-1','est-b-07-1','est-b-13-2','est-b-15-1','est-b-15-4','est-b-16-1','est-b-21-2','est-b-23-4','est-b-25-1','est-b-19-1','est-b-05-5','est-b-22-2','est-b-05-4','est-b-09-2','est-b-19-5','sql-b-03-1','sql-b-03-2','sql-b-03-3','sql-b-03-6','sql-i-06-1','sql-i-12-1','sql-i-20-6','sql-i-29-2','sql-i-30-6','sql-i-14-4','sql-i-23-3','sql-a-04-1','sql-a-05-3','sql-a-09-4','sql-a-15-6','sql-a-18-6','sql-a-21-3','sql-a-22-4','sql-a-20-2','py-b-01-3','py-b-01-1','py-a-02-6','py-a-jefe-5','py-a-15-2','py-a-20-6','py-a-16-5','py-a-04-6','py-a-11-1','py-a-13-6','py-a-19-6','py-a-21-1','py-a-25-6','py-a-07-6','py-a-20-6','py-i-03-3','py-i-12-3','py-i-19-3','py-i-21-6','py-i-26-3','py-i-34-5','py-i-35-6','py-i-30-6','py-b-05-6','py-b-12-3','py-b-14-5','py-b-13-1','py-b-23-6','py-b-28-5','py-b-35-5','py-b-08-4','py-b-10-5'}
  abre()
  solo=[a[5:] for a in sys.argv if a.startswith('solo=')];mu=0
  for z in ([] if 'corto' in sys.argv else [z for z in I if not solo or z['id'].startswith(tuple(solo[0].split(',')))]):
    if z['mundo']!=mu or solo:
      mu=z['mundo'];solo and g.evaluate("i=>{const G=JSON.parse(localStorage['kueri-avance']||'{\"n\":{}}');G.salto={};i.forEach(x=>G.salto[x]=1);localStorage['kueri-avance']=JSON.stringify(G)}",[y['id'] for y in I]);g.evaluate("localStorage['kueri-visto']='x'");abre();g.keyboard.press('Escape');g.wait_for_timeout(500);g.locator(f'.mundo[data-i=\"{mu}\"]').evaluate('b=>b.click()');g.wait_for_timeout(600)
    C=json.load(open('../contenido/'+z['archivo']));T=len(C['lecciones'])-1;nodos=T+(T-1)//5+1
    if solo and g.locator('#lv button').count()>z['nivel']:g.locator('#lv button').nth(z['nivel']).click()
    g.wait_for_timeout(500);print(z['nombre'],g.inner_text('#lv button[aria-pressed=true]').replace('\n',' ') if g.is_visible('#lv') else g.inner_text('#ct'))
    if g.is_visible('#va'):g.click('#va')
    g.wait_for_timeout(600);sh(z['id'])
    for n in range(nodos-1):
      g.click('#pb');juega(C,3 if n%2==0 else 0,FO);g.click('#cb');g.wait_for_timeout(120)
    print('  antes del reto:',g.inner_text('#pt'),'|',g.inner_text('#pc') if g.is_visible('#pc') else 'abierto','|',g.inner_text('#cta'));v=0
    while 'Buscar' in g.inner_text('#pb'):g.click('#pb');g.wait_for_timeout(250);g.click('#pb');juega(C);g.click('#cb');g.wait_for_timeout(120);v+=1
    g.click('#pb');k=juega(C);g.wait_for_timeout(500);sh(z['id']+'-fin');print('  repetidas',v,'reto',k,'|',g.inner_text('.fin h3'),'|',g.inner_text('#cb'));g.click('#cb');g.wait_for_timeout(700)
  g.wait_for_timeout(600);a=av() if 'corto' not in sys.argv else dict(n={});print({k:(v['ya'],v.get('fin')) for k,v in a['n'].items()});sh('final')
  # avance guardado con la versión anterior
  g.evaluate("localStorage['kueri-avance']=JSON.stringify({ya:7,est:{0:3,1:2},rep:[{id:'sql-b-01-1',niv:0,para:'2020-01-01'}],racha:2,dia:''})");abre();g.click('#va');g.wait_for_timeout(500);print('avance anterior:',g.inner_text('#pn'),g.inner_text('#cta'))
  # prueba para saltar de nivel
  B0=json.load(open('../contenido/'+I[1]['archivo']));g.evaluate("localStorage.removeItem('kueri-avance')");abre();g.locator('#lv button').nth(1).click();print('aviso:',g.inner_text('#lc p'));g.click('.yase');g.wait_for_timeout(500);juega(B0,2);print('reto directo:',g.inner_text('.fin h3'),'|',g.inner_text('#cb'));g.click('#cb');g.wait_for_timeout(500);print('  llegó a',g.inner_text('#ct'))
  # modo de pruebas: todo abierto, se puede saltar y no toca el avance
  g.evaluate("localStorage.removeItem('kueri-avance')");U0=U;U=U+'?pruebas=1';abre();g.keyboard.press('Escape');g.wait_for_timeout(400)
  for z in I:
    g.locator(f'.mundo[data-i="{z["mundo"]}"]').evaluate('b=>b.click()');g.wait_for_timeout(300);g.locator('#lv button').nth(z['nivel']).click()
    if 'prueba' in g.inner_text('#va'):mal('sigue cerrado',z['id'])
    g.click('#va');g.wait_for_timeout(400);n=g.locator('.nodo').count();g.locator('.nodo').nth(n-1).evaluate('b=>b.click()')
    g.click('#pb');g.wait_for_timeout(200)
    while not g.locator('.fin').count():
      if g.is_visible('#sa'):g.click('#sa')
      else:g.click('#cb')
      g.wait_for_timeout(30)
    g.click('#cx');g.wait_for_timeout(100);g.evaluate("document.getElementById('camino').classList.remove('ver')")
  a=av() if g.evaluate("!!localStorage['kueri-avance']") else dict(n={})
  if any(v['ya'] or v['est'] for v in a['n'].values()):mal('el modo diseño cambió el avance',a)
  g.locator('nav button').nth(3).click();g.locator('#guardar').scroll_into_view_if_needed();g.wait_for_timeout(300);sh('cielo');g.locator('nav button').nth(0).click();U=U0
  # sin internet
  g.evaluate("navigator.serviceWorker.ready.then(()=>1)");g.wait_for_timeout(800);sv.terminate();sv.wait();x.set_offline(True);abre();g.click('#va');g.wait_for_timeout(500);print('sin internet:',g.inner_text('#ct'),'|',g.inner_text('#pt'));b.close()
finally:sv.kill()
print('fallos',fallos);sys.exit(fallos>0)
