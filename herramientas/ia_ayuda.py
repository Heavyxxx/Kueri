"""Atajos para IA generativa y Ética."""
import json
from dl_ayuda import *
from ml_ayuda import q,r,ar
import dl_ayuda as D_
TEC=['"','(',')','[',']','{','}',':',',','=','.','print(','for','in','if','else','return','def','f"','.append(','.split()','json.loads(','np.','@','.argmax()','len(','sum(','"role"','"content"','_','0','1','+','*','>','<']
def fin(archivo,teclas=TEC):
  for l in L:
    for i,y in enumerate(l['ej']): y['id']=f"{l['id']}-{i+1}"
  json.dump(dict(motor='mix',teclas=teclas,lecciones=L),open('../contenido/'+archivo,'w'),ensure_ascii=False,separators=(',',':'))
