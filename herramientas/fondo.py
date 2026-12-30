"""Agrega a cada lección su explicación larga («Entender mejor») desde textos/fondo*.txt.  Renglón: id|texto, con // entre párrafos."""
import json,glob,re
F={}
for f in sorted(glob.glob('textos/fondo*.txt')):
  for i,l in enumerate(open(f,encoding='utf-8'),1):
    l=l.rstrip('\n')
    if not l: continue
    k,t=l.split('|',1);assert k not in F,(f,i,k);assert t.count('`')%2==0,(f,i);F[k]=re.sub(r'(?<! )//(?! )','\n',t)
n=0;usa=set()
for z in json.load(open('../contenido/indice.json'))['niveles']:
  p='../contenido/'+z['archivo'];s=open(p,encoding='utf-8').read();c=json.loads(s);m=0
  for l in c['lecciones']:
    if l['id'] in F: usa.add(l['id']);m|=l.get('mas')!=F[l['id']];l['mas']=F[l['id']]
    n+='mas' in l
  if m: open(p,'w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,separators=(',',':')))
assert not set(F)-usa,set(F)-usa
print('explicaciones largas',n)
