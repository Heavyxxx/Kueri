"""Compara el motor de Kueri con SQLite y revisa cada ejercicio de un paquete.  Uso: python3 probar_sql.py ../contenido/sql-intermedio.json"""
import json,re,sqlite3,subprocess,sys
from collections import Counter
C=json.load(open(sys.argv[1]));mal=0
def db(d):
  c=sqlite3.connect(':memory:',isolation_level=None);c.execute('PRAGMA foreign_keys=ON')
  for t,x in d.items():
    g=x.get('reglas',{});c.execute(f"CREATE TABLE {t} ({','.join([k+' '+('INTEGER ' if 'PRIMARY' in g.get(k,'') else '')+g.get(k,'')+(' DEFAULT '+repr(x['def'][k]) if k in x.get('def',{}) else '') for k in x['cols']]+['CHECK ('+k+')' for k in x.get('chk',[])]+[f'FOREIGN KEY ({f[0]}) REFERENCES {f[1]}({f[2]})'+(' ON DELETE CASCADE' if f[3:] and f[3] else '') for f in x.get('fk',[])])})");c.executemany(f"INSERT INTO {t} VALUES ({','.join('?'*len(x['cols']))})",x['filas'])
  return c
def corre(d,q):
  """(columnas, filas) en SQLite. Si cambia datos, cómo quedó la tabla. Con CREATE solo revisa que sea válido."""
  c=db(d);t=None;r=None;d={**d}
  for s in ([q] if re.match(r'(?i)(select|with)',q) else [s.strip() for s in q.split(';') if s.strip()]):
    m=re.match(r'(?i)(?:insert into|update|delete from)\s+(\w+)',s)
    if re.search(r'(?i)recursive',s) and ' WHERE ' not in s.split('UNION ALL')[-1] and 'JOIN' not in s: raise sqlite3.Error('sin fin')
    k=c.execute(s)
    if m:t=m[1];r=None
    m=re.match(r'(?i)alter table (\w+)( rename to (\w+))?',s)
    if m:t=m[3] or m[1];r=None
    if re.match(r'(?i)drop',s):t=None;r=(['tablas'],c.execute("SELECT name FROM sqlite_master WHERE type IN ('table','view')").fetchall())
    m=re.match(r'(?i)create view (\w+)',s)
    if m:t=m[1];r=None
    elif k.description:r=([x[0] for x in k.description],k.fetchall());t=None
  if r:return r
  if t:
    k=c.execute('SELECT * FROM '+t);return [x[0] for x in k.description],k.fetchall()
  return None
def ko(*a):
  global mal;mal+=1;print(*a)
def limpia(s): return ' '.join(s.split())
Q=[]
for l in C['lecciones']:
  for i in l['intro']:
    if 'q' in i: Q.append(i['q'])
    else: assert i['tabla'] in C['datos'],i
  for e in l['ej']:
    Q.append(e['sol'])
    if 'q' in e and e['tipo']=='corregir': Q.append(e['q'])
    for t in e['tabla'].split(): assert t in C['datos'] and t in C['otros'],e
    if e['tipo']=='completar':
      if sum(limpia(e['q'].replace('___',o))==limpia(e['sol']) for o in e['op'])!=1: ko('COMPLETAR',e['id'])
      Q+=[e['q'].replace('___',o) for o in e['op']]
    if e['tipo']=='bloques':
      r=limpia(e['sol']);b=sorted(e['bl'],key=len,reverse=True)
      while r:
        k=next((k for k in b if r.startswith(k)),None)
        if k is None: ko('BLOQUES',e['id'],r,b);break
        b.remove(k);r=r[len(k):].strip()
EX=sys.argv[2:] and json.load(open(sys.argv[2])) or []
job=[[d,q] for q in Q+EX for d in (C['datos'],C['otros'])]
js="const K=require('../app/motor.js');const j=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(j.map(([d,q])=>{try{return K.exec(q,d)}catch(e){return 'E '+e.message}})))"
R=json.loads(subprocess.run(['node','-e',js],input=json.dumps(job),capture_output=True,text=True,check=True).stdout)
norm=lambda F:[[round(v,9) if isinstance(v,(int,float)) else v for v in f] for f in F];err=0
for (d,q),r in zip(job,R):
  try:
    k=corre(d,q)
    if k is None and not isinstance(r,str): continue
    s=[list(x) for x in k[1]] if k else []
  except sqlite3.Error as z: s='E '+str(z)
  if isinstance(r,str) and ('cómo se conectan' in r or 'de qué tipo es' in r or 'REFERENCES' in q and ('No existe la tabla' in r or 'no tiene la columna' in r)): err+=1;continue  # SQLite acepta JOIN sin ON y columnas sin tipo; Kueri lo pide a propósito
  if isinstance(r,str)!=isinstance(s,str): ko('ERROR SOLO EN UNO',q,'| kueri:',r if isinstance(r,str) else 'ok','| sqlite:',s if isinstance(s,str) else 'ok');continue
  if isinstance(r,str): err+=1;continue
  a,b=norm(r['filas']),norm(s)
  if 'ORDER' not in q.rsplit(')',1)[-1]: a,b=sorted(a,key=repr),sorted(b,key=repr)
  if json.dumps(a)!=json.dumps(b) and a!=b: ko('DISTINTO',q,a,b)
for l in C['lecciones']:
  if len({limpia(e['pide']) for e in l['ej']})<len(l['ej']): ko('pregunta repetida',l['id'])
  for e in l['ej']:
    for D in ('datos','otros'):
      if e['tipo']!='predecir' and corre(C[D],e['sol']) is not None and not corre(C[D],e['sol'])[1]: ko('vacía',D,e['id'],e['sol'])
    if e['tipo']=='predecir':
      k,f=corre(C['datos'],e['sol']);n={'filas':str(len(f)),'columnas':str(len(k)),'valores':', '.join(('%.6f'%x[0]).rstrip('0').rstrip('.') if isinstance(x[0],float) else str(x[0]) for x in f),'titulos':', '.join(k),'fijo':e.get('fijo')}[e['mide']]
      if n not in e['op']: ko('PREDECIR',e['id'],n,e['op'])
J="const K=require('../app/motor.js'),C=JSON.parse(require('fs').readFileSync(0));const f=(r,o)=>{const x=r.filas.map(x=>JSON.stringify(x.map(v=>typeof v=='number'?+v.toFixed(6):v)));if(!o)x.sort();return x.join()};const ok=(q,x)=>{try{return [C.datos,C.otros].every(d=>{const a=K.exec(q,d),b=K.exec(x.sol,d);return a.cols.length==b.cols.length&&f(a,x.orden)==f(b,x.orden)&&(!x.alias||a.cols.join().toLowerCase()==b.cols.join().toLowerCase())})}catch(e){return false}};let n=0;for(const l of C.lecciones)for(const x of l.ej){n++;if(!ok(x.sol,x))console.log('SOL',x.id);if(x.tipo=='corregir'&&ok(x.q,x))console.log('YA CORRECTA',x.id);if(x.tipo=='completar')x.op.forEach(o=>{if(ok(x.q.replace('___',o),x)!=(x.q.replace('___',o)==x.sol))console.log('OPCION',x.id,o)});if(x.op&&new Set(x.op).size<x.op.length)console.log('rep',x.id)}console.log('ejercicios',n)"
o=subprocess.run(['node','-e',J],input=json.dumps(C),capture_output=True,text=True);print(o.stdout,o.stderr);mal+=len(o.stdout.strip().split('\n'))-1
print('consultas',len(job),'con error en los dos',err,'| problemas',mal,'| tipos',dict(Counter(e['tipo'] for l in C['lecciones'] for e in l['ej'])));sys.exit(mal>0)
