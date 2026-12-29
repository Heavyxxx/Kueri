"""Entrevista, proyectos y tablas del Laboratorio → contenido/practica.json"""
import json,re,random
A=lambda f:open('textos/'+f,encoding='utf-8').read()
E=[];c=None
for l in A('entrevista.txt').split('\n'):
  if l.startswith('# '): c=[l[2:],[]];E.append(c)
  elif l: p=l.split('|');assert len(p)==3,l;c[1].append(p)
P=[]
for b in re.split(r'^=== ',A('proyectos.txt'),flags=re.M)[1:]:
  L=b.strip().split('\n');i,n,m,a,d,q=L[0].split('|');P.append(dict(id=i,n=n,m=m,a=int(a),d=d,q=q,datos=L[1].split('|')[1],pasos=[x[2:] for x in L[2:-1]],extra=L[-1].split('|')[1]));assert all(x.startswith('- ') for x in L[2:-1])
r=random.Random(7)
PR=[('Café americano','bebida',35),('Capuchino','bebida',52),('Té chai','bebida',48),('Jugo verde','bebida',45),('Concha','pan',22),('Cuernito','pan',28),('Sándwich','comida',85),('Ensalada','comida',98)]
CL=[('Ana','Puebla'),('Bruno','CDMX'),('Carla','Puebla'),('Diego','Toluca'),('Elena','CDMX'),('Fernando','Puebla'),('Gabriela','Toluca'),('Hugo',None)]
V=[]
for i in range(1,61):
  p=r.choices(range(1,9),[9,7,4,4,8,6,4,2])[0];V.append([i,f'2026-{r.choice([10,11,12]):02d}-{r.randint(1,28):02d}',r.choices([8,9,10,11,13,17],[5,6,4,3,2,3])[0],r.randint(1,7),p,r.choices([1,2,3],[7,2,1])[0]])
V.sort(key=lambda x:(x[1],x[2]));[v.__setitem__(0,i+1) for i,v in enumerate(V)]
LAB=dict(ventas=dict(cols='id fecha hora cliente_id producto_id cantidad'.split(),filas=V),productos=dict(cols='id nombre tipo precio'.split(),filas=[[i+1,*x] for i,x in enumerate(PR)]),clientes=dict(cols='id nombre ciudad'.split(),filas=[[i+1,*x] for i,x in enumerate(CL)]))
json.dump(dict(entrevista=E,proyectos=P,lab=LAB),open('../contenido/practica.json','w'),ensure_ascii=False,separators=(',',':'));print('entrevista',sum(len(x[1]) for x in E),'preguntas | proyectos',len(P))
