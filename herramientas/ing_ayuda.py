"""Atajos para Ingeniería de datos."""
import lim_ayuda as LA
from lim_ayuda import *
from mat_ayuda import fu
from ml_ayuda import q,r,ar
SQ='import sqlite3\n'
def S(a,b=None,ar=None,ar2=None): return dict(antes=a.rstrip('\n'),**(dict(otro=b.rstrip('\n')) if b else {}),**(dict(archivos=ar) if ar else {}),**(dict(otros=ar2) if ar2 else {}))
def F(a,b=None,mas='',ini=IP): return dict(antes=ini+'df = pd.read_csv("datos.csv")'+mas,archivos={'datos.csv':a},**(dict(otros={'datos.csv':b}) if b else {}))
def B(a,b=None,t='ventas',mas='',ini=''):                    # una base con una tabla que viene de un archivo
  return dict(antes=ini+SQ+IP+f'con = sqlite3.connect(":memory:")\npd.read_csv("{t}.csv").to_sql("{t}", con, index=False)'+mas,archivos={t+'.csv':a},**(dict(otros={t+'.csv':b}) if b else {}))
TEC=['"','(',')','[',']','{','}',':',',','=','.','con.execute(','con.commit()','SELECT','FROM','WHERE','INSERT INTO','VALUES','?','pd.read_sql(','.to_sql(','index=False','print(','for','in','def','return','if','try:','except','yield','with','as','_']
