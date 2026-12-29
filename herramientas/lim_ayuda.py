"""Atajos para niveles que mezclan código, tablas y gráficas."""
import json
import est_ayuda as E
from est_ayuda import ba,pu,hi,ca,di,li,cu,ci,bo,tb
L=[];PRE=['lim-b-']
P=lambda **k:{**k,'mo':'py'}
def lec(nombre,intro,ej): L.append(dict(id=f'{PRE[0]}{len(L)+1:02d}',nombre=nombre,intro=intro,ej=ej))
def T(t,**k): return dict(t=t,mo='est',**k)                      # explicación con gráfica o tabla de texto
def V(t,h,**k): return dict(t=t,h=h,mo='xl',**k)                 # explicación con una tabla de datos
def Y(t,q,**k): return dict(t=t,q=q,mo='py',**k)                 # explicación con código que corre
def H(f,n='',**k): return dict(f=f,n=n,crudo=1,**k)
def val(h,c): v=h['f'][int(c[1:])-1][ord(c[0])-65];return 'vacío' if v in(None,'') else str(v).strip() or 'espacio'
def ma(pide,h,sol,pista,di): return dict(tipo='marcar',pide=pide,h=h,sol=sol.split(),era=', '.join(val(h,c) for c in sol.split()),pista=pista,di=di,mo='xl')
def el(*a,**k): return {**E.el(*a,**k),'mo':'est'}
def nu(*a,**k): return {**E.nu(*a,**k),'mo':'est'}
def ok(*a,**k): return {**E.ok(*a,**k),'mo':'est'}
def to(*a,**k): return {**E.to(*a,**k),'mo':'est'}
def mo(*a,**k): return {**E.mo(*a,**k),'mo':'est'}
def py(tipo,pide,sol,pista,di,**k): return dict(tipo=tipo,pide=pide,sol=sol,pista=pista,di=di,mo='py',**k)
c,b,p,x,w='completar','bloques','predecir','corregir','escribir'
IP='import pandas as pd\n'
TECLAS=['"','[',']','(',')','=','print(','.str.',"df",',','.','==',"'",'.isna()','.sum()','.fillna(','.dropna()','.replace(','.strip()','.lower()','pd.to_datetime(','pd.to_numeric(',"errors='coerce'",'.drop_duplicates()','.astype(',':','{','}','>','<','&','|','~','r"','\\d']
def fin(archivo,teclas=TECLAS):
  for l in L:
    for i,y in enumerate(l['ej']): y['id']=f"{l['id']}-{i+1}"
  json.dump(dict(motor='mix',teclas=teclas,lecciones=L),open('../contenido/'+archivo,'w'),ensure_ascii=False,separators=(',',':'))
