"""Atajos para escribir lecciones de terminal y Git."""
from est_ayuda import I,el,nu,ok
import json
L=[];PRE=['git-b-']
def lec(nombre,intro,ej,pre=(),te=(),cwd=None):
  for e in intro+ej:
    if e.get('pre') is None and (e.get('q') is not None or e.get('tipo')=='consola') and pre: e['pre']=list(pre)
    if cwd and 'cwd' not in e and e.get('pre'): e['cwd']=cwd
    if e.get('tipo')=='consola' and te: e.setdefault('te',list(te))
  L.append(dict(id=f'{PRE[0]}{len(L)+1:02d}',nombre=nombre,intro=intro,ej=ej))
def co(pide,sol,pista,di,**k): return dict(tipo='consola',pide=pide,sol=[sol] if isinstance(sol,str) else sol,pista=pista,di=di,**k)
def q(*l): return list(l)
def fin(archivo,L=L):
  for l in L:
    for i,y in enumerate(l['ej']): y['id']=f"{l['id']}-{i+1}"
  json.dump(dict(motor='git',lecciones=L),open('../contenido/'+archivo,'w'),ensure_ascii=False,separators=(',',':'))
