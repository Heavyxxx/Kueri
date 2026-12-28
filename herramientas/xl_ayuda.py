"""Atajos para escribir lecciones de Excel."""
from est_ayuda import I,el,nu,ok,ba,li,di,hi
import json
L=[];PRE=['xl-b-'];FN=[[]]
def lec(nombre,intro,ej,fn=()):
  for e in ej:
    if e['tipo']=='formula' and fn: e.setdefault('fn',list(fn))
  L.append(dict(id=f'{PRE[0]}{len(L)+1:02d}',nombre=nombre,intro=intro,ej=ej))
def H(f,n='Hoja 1',**k): return dict(f=f,n=n,**k)
def fx(pide,h,en,sol,pista,di,**k): return dict(tipo='formula',pide=pide,h=h,en=en,sol=sol,pista=pista,di=di,**k)
def ce(pide,h,sol,pista,di,**k): return dict(tipo='celda',pide=pide,h=h,sol=sol,pista=pista,di=di,**k)
def ta(pide,h,meta,era,pista,di,**k): return dict(tipo='tabla',pide=pide,h=h,meta=meta,era=era,pista=pista,di=di,sol=era,**k)
def dn(pide,h,meta,era,pista,di,**k): return dict(tipo='dinamica',pide=pide,h=h,meta=meta,era=era,sol=era,pista=pista,di=di,**k)
def fin(archivo,L=L):
  for l in L:
    for i,y in enumerate(l['ej']): y['id']=f"{l['id']}-{i+1}"
  json.dump(dict(motor='xl',lecciones=L),open('../contenido/'+archivo,'w'),ensure_ascii=False,separators=(',',':'))
