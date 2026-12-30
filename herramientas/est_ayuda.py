"""Atajos para escribir lecciones de estadística."""
import json
L=[];PRE=['est-b-']
def lec(nombre,intro,ej): L.append(dict(id=f'{PRE[0]}{len(L)+1:02d}',nombre=nombre,intro=intro,ej=ej))
def I(t,**k): return dict(t=t,**k)
def el(pide,sol,op,pista,di,**k): return dict(tipo='elegir',pide=pide,sol=sol,op=op,pista=pista,di=di,**k)
def nu(pide,sol,c,pista,di,**k): return dict(tipo='numero',pide=pide,sol=sol,c=c,pista=pista,di=di,**k)
def to(pide,sol,era,graf,pista,di,**k): return dict(tipo='tocar',pide=pide,sol=sol,era=era,graf={**graf,'tq':1},pista=pista,di=di,**k)
def mo(pide,mueve,r,lee,meta,era,graf,pista,di,**k): return dict(tipo='mover',pide=pide,mueve=mueve,r=r,lee=lee,meta=meta,era=era,graf=graf,pista=pista,di=di,**k)
def ok(pide,sol,pista,di,mas=[],**k):
  bl=sorted(sol+mas,key=lambda x:(hash_(x),x))
  if bl==sol: bl=bl[1:]+bl[:1] # que nunca salga ya ordenada
  return dict(tipo='ordenar',pide=pide,sol=sol,bl=bl,pista=pista,di=di,**k)
def hash_(x): return sum(ord(c)*(i*7+3) for i,c in enumerate(x))%17
def ba(c,v,t='',**k): return dict(t='barras',c=c,v=v,n0=t,**k)
def pu(d,a,b,t='',**k): return dict(t='puntos',d=d,min=a,max=b,n0=t,**k)
def hi(b,v,t='',**k): return dict(t='hist',b=b,v=v,n0=t,**k)
def ca(s,a,b,t='',**k): return dict(t='caja',s=s,min=a,max=b,n0=t,**k)
def di(d,t='',**k): return dict(t='disp',d=d,n0=t,**k)
def li(c,s,t='',**k): return dict(t='linea',c=c,s=s if isinstance(s[0],dict) else [dict(v=s)],n0=t,**k)
def cu(mu,sd,t='',**k): return dict(t='campana',mu=mu,sd=sd,n0=t,**k)
def ci(n,v,t='',**k): return dict(t='cien',n=n,v=v,n0=t,**k)
def bo(n,v,t='',**k): return dict(t='bolsa',n=n,v=v,n0=t,**k)
def tb(cols,filas,n=''): return dict(cols=cols,filas=filas,n=n)
ME=[['media','Promedio']];MM=[['media','Promedio'],['mediana','Mediana']]
