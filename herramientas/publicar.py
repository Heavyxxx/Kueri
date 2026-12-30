"""Arma los paquetes, los prueba y deja todo listo para subir.  Uso: cd herramientas && python3 publicar.py"""
import json,hashlib,re,subprocess,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for f in ('sql_basico.py','sql_intermedio.py','sql_avanzado.py','py_basico.py','py_intermedio.py','py_avanzado.py','est_basico.py','est_intermedio.py','est_avanzado.py','xl_basico.py','xl_intermedio.py','xl_avanzado.py','git_basico.py','git_intermedio.py','git_avanzado.py','lim_basico.py','lim_intermedio.py','lim_avanzado.py','vis_basico.py','vis_intermedio.py','vis_avanzado.py','mat_basico.py','mat_intermedio.py','mat_avanzado.py','ml_basico.py','ml_intermedio.py','ml_avanzado.py','neg_basico.py','neg_intermedio.py','neg_avanzado.py','ing_basico.py','ing_intermedio.py','ing_avanzado.py','nub_basico.py','nub_intermedio.py','nub_avanzado.py','dl_basico.py','dl_intermedio.py','dl_avanzado.py','ia_basico.py','ia_intermedio.py','ia_avanzado.py','et_basico.py','et_intermedio.py','et_avanzado.py','bd_basico.py','bd_intermedio.py','bd_avanzado.py','nos_basico.py','nos_intermedio.py','nos_avanzado.py','tab_basico.py','tab_intermedio.py','tab_avanzado.py','con_basico.py','con_intermedio.py','con_avanzado.py','alg_basico.py','alg_intermedio.py','alg_avanzado.py','cau_basico.py','cau_intermedio.py','cau_avanzado.py','ser_basico.py','ser_intermedio.py','ser_avanzado.py','opt_basico.py','opt_intermedio.py','opt_avanzado.py','pro_basico.py','pro_intermedio.py','pro_avanzado.py','map_basico.py','map_intermedio.py','map_avanzado.py','txt_basico.py','txt_intermedio.py','txt_avanzado.py','ind_basico.py','ind_intermedio.py','ind_avanzado.py','equ_basico.py','equ_intermedio.py','equ_avanzado.py','car_basico.py','car_intermedio.py','car_avanzado.py','pry_basico.py','pry_intermedio.py','pry_avanzado.py'): subprocess.run([sys.executable,f],check=True)
for f in ('mundos_nuevos.py','fondo.py','glosario.py','guias.py','practica.py','misiones.py'): subprocess.run([sys.executable,f],check=True)
subprocess.run([sys.executable,'emparejar.py'],check=True)
subprocess.run([sys.executable,'buscar.py'],check=True)
CM=[len(g['c']) for g in json.load(open('../contenido/guias.json'))];ap=open('../app/app.js').read();open('../app/app.js','w').write(re.sub(r'const CM=\[[\d,]+\]','const CM='+json.dumps(CM,separators=(',',':')),ap))
I=json.load(open('../contenido/indice.json'))
for z in I['niveles']:
  c=json.load(open('../contenido/'+z['archivo']));print(z['nombre'],len(c['lecciones'])-1,'lecciones')
  # si no cambió ni la lección ni su motor, ya está probada
  mo={'py':'python.js pydatos.js pynum.js pyplot.js aprende.js taller.js motor.js','est':'graficas.js','xl':'hoja.js','git':'consola.js','mix':'python.js pydatos.js pynum.js pyplot.js aprende.js taller.js motor.js graficas.js hoja.js'}.get(c.get('motor'),'motor.js').split();pr={'py':'py','est':'est','xl':'xl','git':'git','mix':'mix'}.get(c.get('motor'),'sql');k=hashlib.sha1(b''.join(open(x,'rb').read() for x in ['../contenido/'+z['archivo'],f'probar_{pr}.py',*('../app/'+m for m in mo+(['redes.js'] if c.get('red') else []))])).hexdigest();lis=os.path.expanduser('~/.kueri-probados');vi=open(lis).read().split() if os.path.exists(lis) else []
  if k in vi: print('igual que la última vez | problemas 0')
  else:
    p=subprocess.run([sys.executable,'probar_py.py' if c.get('motor')=='py' else 'probar_est.py' if c.get('motor')=='est' else 'probar_xl.py' if c.get('motor')=='xl' else 'probar_git.py' if c.get('motor')=='git' else 'probar_mix.py' if c.get('motor')=='mix' else 'probar_sql.py','../contenido/'+z['archivo']],capture_output=True,text=True);print(p.stdout.strip().split('\n')[-1])
    if p.returncode: sys.exit(p.stdout+p.stderr)
    open(lis,'a').write(k+'\n')
# los números que se presumen salen de los datos, nunca a mano
Z=[json.load(open('../contenido/'+z['archivo']))['lecciones'] for z in I['niveles']];nl=sum(len(l)-1 for l in Z);np_=sum(len(x['ej']) for l in Z for x in l);mu=len({z['mundo'] for z in I['niveles']})
pr=json.load(open('../contenido/practica.json'));mi=len(json.load(open('../contenido/misiones.json')));ng=len(json.load(open('../contenido/glosario.json')));ne=sum(len(x[1]) for x in pr['entrevista']);npo=len(pr['proyectos'])
def cambia(f,L):
  x=open(f).read()
  for a,b in L:
    assert re.search(a,x),(f,a);x=re.sub(a,b,x)
  open(f,'w').write(x)
cambia('../index.html',[(r'<b>[+\d,]+</b><small>mundos',f'<b>{mu}</b><small>mundos'),(r'<b>[+\d,]+</b><small>lecciones',f'<b>{nl:,}</b><small>lecciones'),(r'<b>[+\d,]+</b><small>preguntas',f'<b>{np_:,}</b><small>preguntas'),(r'Tus \d+ mundos',f'Tus {mu} mundos')])
cambia('../app/app.js',[(r"' de \d+':'\d+ casos'",f"' de {mi}':'{mi} casos'"),(r"'\d+ preguntas'\],\['glo','\d+ términos'",f"'{ne} preguntas'],['glo','{ng} términos'"),(r"'(?:Doce|\d+) proyectos guiados",f"'{'Doce' if npo==12 else npo} proyectos guiados")])
print('números:',mu,'mundos',nl,'lecciones',np_,'preguntas',ne,'de entrevista',ng,'términos',mi,'casos',npo,'proyectos')
h=lambda f:hashlib.sha1(open('../'+f,'rb').read()).hexdigest()[:8]
s=open('../index.html').read();A=[]
for f in('app/estilo.css','app/motor.js','app/python.js','app/pydatos.js','app/pynum.js','app/pyplot.js','app/aprende.js','app/taller.js','app/redes.js','app/graficas.js','app/hoja.js','app/xl.js','app/consola.js','app/terminal.js','app/sonido.js','app/memoria.js','app/paisajes.js','app/camino.js','app/pestanas.js','app/galaxia.js','app/app.js'):
  s=re.sub(re.escape(f)+r'(\?v=\w+)?',f+'?v='+h(f),s);A.append(f+'?v='+h(f))
open('../index.html','w').write(s)
B=['./','index.html','manifest.webmanifest',*A,'contenido/indice.json','contenido/glosario.json','contenido/guias.json','contenido/practica.json','contenido/misiones.json','contenido/buscar.json',*(f'iconos/mundos/{i}.webp' for i in range(mu)),*('contenido/'+z['archivo'] for z in I['niveles']),'iconos/icono-180.png','iconos/icono-192.png','iconos/icono-512.png']
v=hashlib.sha1((s+''.join(h(b) for b in B if b.startswith('contenido'))).encode()).hexdigest()[:8]
w=open('../sw.js').read();w=re.sub(r"const VERSION = '.*?'",f"const VERSION = 'kueri-{v}'",w);w=re.sub(r'const BASE = \[.*?\];','const BASE = '+json.dumps(B)+';',w,flags=re.S);open('../sw.js','w').write(w);print('versión',v)
