"""Que la respuesta correcta no se adivine por ser la más larga: cambia las opciones falsas de cada pregunta.
opciones/*.txt: id|falsa 1|falsa 2…  (vacío = se queda igual). Se puede correr las veces que sea."""
import json,glob,os,re,sys
AQ=os.path.dirname(os.path.abspath(__file__));N={}
corto=lambda i:re.sub(r'-0(\d)',r'-\1',i)
for f in sorted(glob.glob(AQ+'/opciones/*.txt')):
    for r in open(f):
        r=r.rstrip('\n')
        if not r or r[0]=='#': continue
        a=r.split('|');assert a[0] not in N,('repetido',a[0]);N[a[0]]=a[1:]
def pal(t):
    w=set(re.sub(r'[^a-z0-9áéíóúñü ]','',t.lower()).split());return {x for x in w if len(x)>3} or w
def paso(t,f):
    a,b=pal(t),pal(f);return len(a&b)/len(b) if b else 0
D={a:b for a,b in (r.rstrip('\n').split('|',1) for r in open(AQ+'/textos/explicaciones.txt') if '|' in r)};usaD=set()
FX=[r.rstrip('\n').split('|') for r in open(AQ+'/textos/falsas.txt') if '|' in r];FD={a:(b,c) for a,b,c in FX};usaF=set()
usa=set();mal=0
for f in glob.glob(AQ+'/../contenido/*.json'):
    if f.endswith(('glosario.json','guias.json','indice.json')): continue
    C=json.load(open(f));t=0
    def anda(o):
        global mal
        nonlocal_=0
        if isinstance(o,dict):
            i=o.get('id')
            if isinstance(i,str) and i in D and 'di' in o:
                usaD.add(i)
                if o['di']!=D[i]: o['di']=D[i];nonlocal_=1
            if isinstance(o.get('op'),list) and isinstance(i,str) and corto(i) in N:
                a=N[corto(i)];usa.add(corto(i))
                if o['sol'] not in o['op']: print('SIN SOL',i);mal+=1
                else:
                    # cada texto nuevo sustituye a la falsa que se le parece; si a ninguna, a la que toca por orden
                    F=[x for x in o['op'] if x!=o['sol']];R={}
                    if len(a)>len(F): print('SOBRAN',i);mal+=1
                    P=[(paso(t,f),len(pal(t)&pal(f)),k,j) for k,t in enumerate(a) if t for j,f in enumerate(F)];ut=set()
                    for v,c_,k,j in sorted(P,key=lambda z:(-z[0],-z[1],z[2]!=z[3],z[2])):
                        if v>=.45 and k not in ut and j not in R: R[j]=a[k];ut.add(k)
                    for k,t in enumerate(a):
                        if t and k not in ut: j=k if k<len(F) and k not in R else next((j for j in range(len(F)) if j not in R),None);R[j]=t
                    q=iter(range(len(F)));n=[x if x==o['sol'] else (lambda j:R.get(j,x))(next(q)) for x in o['op']]
                    if len(set(n))<len(n): print('REPETIDA',i);mal+=1
                    if n!=o['op']: o['op']=n;nonlocal_=1
            if isinstance(i,str) and i in FD and isinstance(o.get('op'),list) and FD[i][0] in o['op']:
                usaF.add(i);o['op']=[FD[i][1] if x==FD[i][0] else x for x in o['op']];nonlocal_=1
            return nonlocal_+sum(anda(v) for v in o.values())
        if isinstance(o,list): return sum(anda(v) for v in o)
        return 0
    if anda(C): json.dump(C,open(f,'w'),ensure_ascii=False,separators=(',',':'))
for i in N.keys()-usa: print('NO EXISTE',i);mal+=1
for i in D.keys()-usaD: print('NO EXISTE explicación',i);mal+=1
for i in FD.keys()-usaF: print('NO EXISTE falsa',i);mal+=1
print('emparejadas',len(usa),'| problemas',mal);sys.exit(mal>0)
