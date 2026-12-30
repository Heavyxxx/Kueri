"""Junta textos/glosario*.txt en contenido/glosario.json.  Renglón: término|otros nombres|definición|ejemplo ; «# n» cambia de mundo (99 = general)."""
import json,glob,unicodedata,sys
q=lambda s:unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()
o=[];v={};c=None
for f in sorted(glob.glob('textos/glosario*.txt')):
  for i,l in enumerate(open(f,encoding='utf-8'),1):
    l=l.rstrip('\n')
    if not l: continue
    if l.startswith('# '): c=int(l[2:]);continue
    p=l.split('|');assert len(p)==4,(f,i,l)
    k=q(p[0]);assert k not in v,(f,i,'repetido',l);v[k]=1
    assert p[2].count('`')%2==0 and p[3].count('`')%2==0,(f,i)
    o.append([p[0],p[1],p[2],p[3],c])
o.sort(key=lambda x:(not q(x[0]).lstrip('#.')[0].isalpha(),q(x[0]).lstrip('#.')))
json.dump(o,open('../contenido/glosario.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print('glosario',len(o),'términos',[sum(x[4]==k for x in o) for k in range(30)])
import re
a=open('../app/app.js',encoding='utf-8').read();open('../app/app.js','w',encoding='utf-8').write(re.sub(r"'\d+ términos'",f"'{len(o)} términos'",a))
