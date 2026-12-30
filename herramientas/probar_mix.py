"""Niveles que mezclan código, tablas y gráficas: separa cada parte y la revisa con su propia prueba."""
import json,sys,subprocess,tempfile,re
C=json.load(open(sys.argv[1]));mal=0;ids=set();tot={}
for m,pr in(('py','probar_py.py'),('est','probar_est.py'),('xl','probar_xl.py'),('sql','probar_sql.py')):
  L=[]
  for l in C['lecciones']:
    x=dict(id=l['id'],nombre=l['nombre'],intro=[i for i in l['intro'] if i.get('mo')==m],ej=[e for e in l['ej'] if e.get('mo')==m and e['tipo']!='marcar'])
    if x['intro'] or x['ej']: L.append(x)
  for e in(e for x in L for e in x['ej']): ids.add(e['id'])
  if not L: continue
  f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False);json.dump(dict(motor=m,teclas=C.get('teclas'),datos=C.get('datos'),otros=C.get('otros'),lecciones=L),f);f.close()
  p=subprocess.run([sys.executable,pr,f.name],capture_output=True,text=True);o=[x for x in p.stdout.strip().split('\n') if 'workbook-note' not in x]
  tot[m]=o[-1]
  if p.returncode: mal+=1;print('\n'.join(o)[-9000:],p.stderr[-1500:])
n=0
for l in C['lecciones']:
  if not(len(l['ej'])==(8 if l['id'].endswith('jefe') else 6)): mal+=1;print('CUÁNTOS',l['id'],len(l['ej']))
  if len({e['pide'] for e in l['ej']})<len(l['ej']): mal+=1;print('REPETIDA',l['id'])
  for e in l['ej']:
    n+=1
    for k in('pide','pista','di'):
      if not e.get(k) or '—' in e[k]: mal+=1;print('TEXTO',e['id'],k)
    if e['tipo']=='marcar':
      F=e['h']['f'];ref=[(c,int(re.sub(r'\D','',c))-1,ord(c[0])-65) for c in e['sol']]
      for c,i,j in ref:
        if i>=len(F) or j>=len(F[i]): mal+=1;print('NO EXISTE',e['id'],c)
      if len(set(e['sol']))!=len(e['sol']) or not e['sol']: mal+=1;print('MARCAR',e['id'])
      if len({len(r) for r in F})>1: mal+=1;print('FILAS DISPAREJAS',e['id'])
      if set(e)&{'era'}==set() : mal+=1;print('falta era',e['id'])
    elif e['id'] not in ids: mal+=1;print('SIN PRUEBA',e['id'],e.get('mo'))
print('ejercicios',n,tot,'| problemas',mal);sys.exit(mal>0)
