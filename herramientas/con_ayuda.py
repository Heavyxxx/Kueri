"""Atajos para Conseguir datos y Algoritmos: Python con respuestas de internet simuladas."""
import lim_ayuda as LA
from lim_ayuda import *
def lec(nombre,intro,ej,mas=''):
  LA.lec(nombre,intro,ej);L[-1].update(dict(mas=mas) if mas else {})
def S(a,b=None): return dict(antes=a.rstrip('\n'),**(dict(otro=b.rstrip('\n')) if b else {}))
def A(ar,ar2,a='import pandas as pd'): return dict(antes=a,archivos=ar,otros=ar2)
def cierra(archivo,j,tec):
  assert len(L)==12,len(L);L[-1]['id']=j;LA.fin(archivo,tec)
# una API de mentira que contesta como las de verdad
API='def pide(pagina):\n    paginas = %s\n    return {"datos": paginas.get(pagina, []), "sigue": pagina + 1 in paginas}'
def api(p): return API%json.dumps(p,ensure_ascii=False).replace('"1":','1:').replace('"2":','2:').replace('"3":','3:')
TEC=['"','(',')','[',']','{','}',':',',','=','.','for','in','if','while','def','return','print(','.get(','.append(','len(','re.findall(','re.search(','.group(1)','json.loads(','pd.read_csv(','\\d+','r"','+=','==','!=','True','False','break']
