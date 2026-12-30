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
usa=set();mal=0
for f in glob.glob(AQ+'/../contenido/*.json'):
    if f.endswith(('glosario.json','guias.json','indice.json')): continue
    C=json.load(open(f));t=0
    def anda(o):
        global mal
        nonlocal_=0
        if isinstance(o,dict):
            i=o.get('id')
            if isinstance(o.get('op'),list) and isinstance(i,str) and corto(i) in N:
                a=N[corto(i)];usa.add(corto(i))
                if o['sol'] not in o['op']: print('SIN SOL',i);mal+=1
                else:
                    k=0;n=[]
                    for x in o['op']:
                        if x==o['sol']: n.append(x);continue
                        n.append(a[k] if k<len(a) and a[k] else x);k+=1
                    if len(a)>k: print('SOBRAN',i);mal+=1
                    if len(set(n))<len(n): print('REPETIDA',i);mal+=1
                    if n!=o['op']: o['op']=n;nonlocal_=1
            return nonlocal_+sum(anda(v) for v in o.values())
        if isinstance(o,list): return sum(anda(v) for v in o)
        return 0
    if anda(C): json.dump(C,open(f,'w'),ensure_ascii=False,separators=(',',':'))
for i in N.keys()-usa: print('NO EXISTE',i);mal+=1
print('emparejadas',len(usa),'| problemas',mal);sys.exit(mal>0)
