"""Atajos para el planeta NoSQL: documentos, claves y grafos con Python."""
import lim_ayuda as LA
from lim_ayuda import *
def lec(nombre,intro,ej,mas=''):
  LA.lec(nombre,intro,ej);L[-1].update(dict(mas=mas) if mas else {})
def S(a,b=None): return dict(antes=a.rstrip('\n'),**(dict(otro=b.rstrip('\n')) if b else {}))
TEC=['"','[',']','{','}','(',')',':',',','=','.','.get(','for','in','if','not in','print(','.append(','.items()','sorted(','len(','sum(','def','return','True','False','None','==','>','<','+=','json.loads(','json.dumps(']
def cierra(archivo,n,j):
  L[-1]['id']=j;assert len(L)==n,len(L);LA.fin(archivo,TEC)
# datos que se repiten
PE1='pedidos = [\n  {"id": 1, "cliente": "Ana", "total": 180, "productos": ["café", "pan"]},\n  {"id": 2, "cliente": "Beto", "total": 60, "productos": ["té"]},\n  {"id": 3, "cliente": "Ana", "total": 95, "productos": ["pan", "té", "jugo"]},\n]'
PE2='pedidos = [\n  {"id": 7, "cliente": "Eva", "total": 40, "productos": ["pan"]},\n  {"id": 8, "cliente": "Fito", "total": 210, "productos": ["café", "té"]},\n  {"id": 9, "cliente": "Fito", "total": 120, "productos": ["jugo"]},\n]'
AM1='amigos = {\n  "Ana": ["Beto", "Carla"],\n  "Beto": ["Ana", "Dana"],\n  "Carla": ["Ana", "Dana"],\n  "Dana": ["Beto", "Carla", "Eli"],\n  "Eli": ["Dana"],\n}'
AM2='amigos = {\n  "Ana": ["Eli"],\n  "Beto": ["Carla"],\n  "Carla": ["Beto", "Eli"],\n  "Dana": ["Eli"],\n  "Eli": ["Ana", "Carla", "Dana"],\n}'
