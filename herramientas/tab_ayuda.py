"""Atajos para el planeta Tableros: SQL y pandas sobre las ventas de tres tiendas."""
import lim_ayuda as LA
from lim_ayuda import *
from bd_ayuda import Q,s,tab,TS
def lec(nombre,intro,ej,mas=''):
  LA.lec(nombre,intro,ej);L[-1].update(dict(mas=mas) if mas else {})
def S(a,b=None): return dict(antes=a.rstrip('\n'),**(dict(otro=b.rstrip('\n')) if b else {}))
def D(filas,filas2,cols='mes venta',mas='',mas2=None):       # un DataFrame chico; el segundo sirve para revisar la respuesta
  f=lambda F:'import pandas as pd\ndf = pd.DataFrame({'+', '.join(f'"{c}": {json.dumps([r[i] for r in F],ensure_ascii=False)}' for i,c in enumerate(cols.split()))+'})'
  return dict(antes=f(filas)+mas,otro=f(filas2)+(mas if mas2 is None else mas2))
DATOS=dict(ventas=tab('mes tienda venta meta',[['2026-01','Centro',100,90],['2026-01','Norte',60,80],['2026-02','Centro',120,110],['2026-02','Norte',90,85],['2026-03','Centro',80,120],['2026-03','Norte',110,90]]),
 pedidos=tab('id fecha tienda monto cliente',[[1,'2026-03-01','Centro',50,'Ana'],[2,'2026-03-01','Norte',30,'Beto'],[3,'2026-03-02','Centro',30,'Ana'],[4,'2026-03-03','Norte',80,'Caro'],[5,'2026-03-03','Centro',20,'Dana']]))
OTROS=dict(ventas=tab('mes tienda venta meta',[['2026-01','Sur',40,50],['2026-01','Playa',75,60],['2026-02','Sur',55,50],['2026-02','Playa',65,70],['2026-03','Sur',90,60],['2026-03','Playa',95,80]]),
 pedidos=tab('id fecha tienda monto cliente',[[1,'2026-04-01','Sur',10,'Eva'],[2,'2026-04-02','Playa',90,'Fito'],[3,'2026-04-02','Playa',40,'Eva'],[4,'2026-04-04','Sur',60,'Eva']]))
TEC=['"','(',')','[',']','=',',','.','df["','print(','.sum()','.mean()','.groupby(','.cumsum()','.shift(','.rolling(','.round(','.head(','sort_values(','ascending=False','*','/','-','100','==','>','<']
def cierra(archivo,j):
  assert len(L)>=12,len(L);L[-1]['id']=j
  for l in L:
    for i,y in enumerate(l['ej']): y['id']=f"{l['id']}-{i+1}"
  json.dump(dict(motor='mix',teclas=TEC,ts=['SELECT','FROM','ventas','WHERE','GROUP BY','ORDER BY','SUM(','AVG(','COUNT(','DISTINCT',')','AS','*','/','100.0','-',',',"'",'=','>','<','CASE WHEN','THEN','ELSE','END','OVER (','PARTITION BY','LAG(','ROUND(','DESC'],datos=DATOS,otros=OTROS,lecciones=L),open('../contenido/'+archivo,'w'),ensure_ascii=False,separators=(',',':'))
