"""Índice del buscador.  [nivel, lección, nombre, primera frase, palabras propias de esa lección]"""
import json,re,math,unicodedata
from collections import Counter
ll=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not '\u0300'<=c<='\u036f')
def textos(o):
  if isinstance(o,str): yield o
  elif isinstance(o,list):
    for x in o: yield from textos(x)
  elif isinstance(o,dict):
    for k,x in o.items():
      if k in('t','pide','sol','di','mas','pista','op','q','nombre'): yield from textos(x)
I=json.load(open('../contenido/indice.json'))['niveles'];o=[];W=[]
for k,z in enumerate(I):
  for g,l in enumerate(json.load(open('../contenido/'+z['archivo']))['lecciones'][:-1]):
    t=re.sub(r'\s+',' ',(l['intro'][0].get('t') or '')).replace('`','') if l.get('intro') else ''
    if len(t)>96: t=t[:96].rsplit(' ',1)[0].rstrip(' ,.;:')+'…'
    o.append([k,g,l['nombre'],t]);W.append(Counter(re.findall(r'[a-z_]{4,}',ll(' '.join(textos(l))))))
D=Counter(w for c in W for w in c)
# palabras de glosario que aparecen en la lección, y las más suyas
G={w for x in json.load(open('../contenido/glosario.json')) for w in re.findall(r'[a-z_]{4,}',ll(x[0]+' '+x[1]))}
for x,c in zip(o,W):
  s={w:n*math.log(len(o)/D[w])*(2.2 if w in G else 1) for w,n in c.items() if D[w]<=160 and (n>1 or D[w]>1)}
  ya=ll(x[2]+' '+x[3]);t=sorted(s,key=lambda w:-s[w]);x.append(' '.join(w for i,w in enumerate(t) if (i<16 or w in G and D[w]<25) and w not in ya))
# otras formas en que la gente lo pide
E={'Extraer, transformar, cargar':'etl elt pipeline tuberia','En mi máquina sí corre':'docker contenedores contenedor imagen','Cajas que viajan':'docker contenedores kubernetes','Lo que valgo':'negociar sueldo salario oferta','Pedir un aumento':'negociar sueldo salario promocion','Una hoja':'cv curriculum resume','Memorizar no es aprender':'overfitting sobreajuste','Cuánta gente necesitas':'tamano muestra potencia','Los que se van':'churn abandono cancelacion','Aprender mientras ganas':'bandidos bandit','Antes y después, contra otro':'diferencias en diferencias','Un doble inventado':'control sintetico','La raya que separa':'regresion discontinua','El empujón al azar':'variables instrumentales','Busca un gemelo':'matching propensity','Partir a la mitad':'busqueda binaria','El camino más corto':'bfs grafo grafos','Rutas con distancia':'dijkstra','Recordar lo ya calculado':'memoria cache recursion programacion dinamica','Formar grupos':'kmeans clustering','Bajar la montaña':'gradiente descenso','Que corra solo':'cron airflow orquestar automatizar','Una ventanilla para tu modelo':'api fastapi flask','¿Ha cambiado lo que llega?':'drift deriva','¿Contento o molesto?':'sentimiento sentimientos nlp','Un buscador de verdad':'bm25 busqueda','Temas que nadie pidió':'lda topicos','Quién, dónde y cuánto':'entidades ner','Sacar datos de una página':'web scraping beautifulsoup raspar','Cómo está hecha una página':'html scraping','Papel, PDF y fotos':'ocr','Un solo número oficial':'capa semantica','Qué parte del total':'dax power bi','Columna o medida':'dax power bi','El contexto del filtro':'dax calculate power bi','Actualizar solo lo nuevo':'incremental power bi'}
for x in o:
  if x[2] in E: x[4]=E[x[2]]+' '+x[4]
json.dump(o,open('../contenido/buscar.json','w'),ensure_ascii=False,separators=(',',':'));print('buscador',len(o),'lecciones')

# cada término del glosario apunta a la lección donde se explica
T=[]
for z in I:
  for l in json.load(open('../contenido/'+z['archivo']))['lecciones'][:-1]:
    T.append((' '+re.sub(r'[^a-z0-9_]+',' ',ll(l['nombre']))+' ',' '+re.sub(r'[^a-z0-9_]+',' ',ll(' '.join(textos(l.get('intro') or []))))+' ',' '+re.sub(r'[^a-z0-9_]+',' ',ll(' '.join(textos(l))))+' '))
GL=json.load(open('../contenido/glosario.json'));nl=0
for x in GL:
  del x[5:];v=set()
  for a in [x[0]]+x[1].split(', '):
    a=re.sub(r'[^a-z0-9_]+',' ',ll(a)).strip()
    if len(a)>2:
      v.add(a)
      for w in re.split(r' [yeo] ',a) if len(a.split())<4 else []:
        if len(w)>2: v.add(w)
      if ' ' not in a and a[-1] in 'aeiou': v.add(a+'s')
  m=(0,0)
  for i,(y,o_) in enumerate(zip(T,o)):
    if x[4]!=99 and I[o_[0]]['mundo']!=x[4]: continue
    c=sum(12*y[0].count(f' {a} ')+3*min(4,y[1].count(f' {a} '))+min(6,y[2].count(f' {a} ')) for a in v)
    if c>m[0]: m=(c,i)
  if m[0]<4 and x[4]!=99:
    m=(0,0)
    for i,(y,o_) in enumerate(zip(T,o)):
      c=sum(12*y[0].count(f' {a} ')+3*min(4,y[1].count(f' {a} '))+min(6,y[2].count(f' {a} ')) for a in v)
      if c>m[0]: m=(c,i)
    if m[0]<11: m=(0,0)
  if m[0]>=(4 if x[4]!=99 else 12): x.append([o[m[1]][0],o[m[1]][1]]);nl+=1
json.dump(GL,open('../contenido/glosario.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'));print('glosario con lección',nl,'de',len(GL))
