"""¿Se adivina por el largo? Qué tan seguido la respuesta correcta es la opción más larga."""
import json,glob,sys
def rec(o,l):
    if isinstance(o,dict):
        if isinstance(o.get('op'),list) and isinstance(o.get('sol'),str) and o['sol'] in o['op'] and all(isinstance(x,str) for x in o['op']): l.append(o)
        for v in o.values(): rec(v,l)
    elif isinstance(o,list):
        for v in o: rec(v,l)
T=[0,0,0]
for f in sorted(glob.glob('../contenido/*.json')):
    n=f.split('/')[-1][:-5]
    if len(sys.argv)>1 and not any(n.startswith(a) for a in sys.argv[1:]): continue
    l=[];rec(json.load(open(f)),l)
    if len(l)<8: continue
    a=sum(len(o['sol'])>max(len(x) for x in o['op'] if x!=o['sol']) for o in l)
    b=sum(len(o['sol'])>1.35*max(len(x) for x in o['op'] if x!=o['sol']) for o in l)
    T[0]+=len(l);T[1]+=a;T[2]+=b
    print(f'{n:28}{len(l):4}  más larga {a/len(l):4.0%}  mucho {b/len(l):4.0%}')
print('total',T,f'{T[1]/T[0]:.0%} {T[2]/T[0]:.0%}')
