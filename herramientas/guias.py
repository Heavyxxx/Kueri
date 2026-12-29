"""Convierte textos/guia*.txt en contenido/guias.json (HTML listo).  Revisa que cada [[término]] exista en el glosario."""
import json,glob,re,html
G={t[0] for t in json.load(open('../contenido/glosario.json',encoding='utf-8'))}
def lin(s):
  s=html.escape(s.strip(),quote=False)
  s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s);s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s);s=re.sub(r'(?<![*\w])\*([^*]+)\*',r'<em>\1</em>',s)
  def t(m):
    a,_,b=m[1].partition('=&gt;');b=html.unescape(b or a);assert b in G,('no está en el glosario',b)
    return f'<button class="te" data-t="{html.escape(b)}">{a}</button>'
  return re.sub(r'\[\[(.+?)\]\]',t,s)
def capi(L):
  o=[];i=0;pal=0
  while i<len(L):
    l=L[i];pal+=len(l.split())
    if not l.strip(): i+=1;continue
    if l.startswith('```'):
      j=i+1
      while not L[j].startswith('```'): j+=1
      o.append('<pre>'+html.escape('\n'.join(L[i+1:j]))+'</pre>');i=j+1;continue
    def toma(f):
      global k
      r=[]
      j=i
      while j<len(L) and f(L[j]): r.append(L[j]);j+=1
      return r,j
    if l.startswith('### '): o.append(f'<h4>{lin(l[4:])}</h4>');i+=1
    elif l.startswith('> '): o.append(f'<p class="ojo">{lin(l[2:])}</p>');i+=1
    elif l.startswith('- '): r,i=toma(lambda x:x.startswith('- '));o.append('<ul>'+''.join(f'<li>{lin(x[2:])}</li>' for x in r)+'</ul>')
    elif l.startswith('| '):
      r,i=toma(lambda x:x.startswith('| '));R=[[c.strip() for c in x.strip()[1:-1].split('|')] for x in r];n=len(R[0]);assert all(len(x)==n for x in R),r
      o.append(f'<div class="cuadro c{n}"><table><tr>'+''.join(f'<th>{lin(c)}</th>' for c in R[0])+'</tr>'+''.join('<tr>'+''.join(f'<td data-h="{html.escape(R[0][q])}">{lin(c)}</td>' for q,c in enumerate(x))+'</tr>' for x in R[1:])+'</table></div>')
    elif l.startswith('@'):
      tipo,_,ti=l[1:].partition(' ');i+=1;r,i=toma(lambda x:' | ' in x and not x.startswith('|'));r=[x.split(' | ',1) for x in r];assert r,l;pal+=sum(len((a+' '+b).split()) for a,b in r)
      if tipo=='pasos': o.append('<ol class="pasos">'+''.join(f'<li><b>{lin(re.sub(r"^\d+\. ","",a))}</b>{lin(b)}</li>' for a,b in r)+'</ol>')
      elif tipo=='dia': o.append('<dl class="hitos">'+''.join(f'<div><dt>{lin(a)}</dt><dd>{lin(b)}</dd></div>' for a,b in r)+'</dl>')
      elif tipo=='duo': o.append('<div class="duo">'+''.join(f'<div><b>{lin(a)}</b>{lin(b)}</div>' for a,b in r)+'</div>')
      elif tipo=='barras': o.append(f'<div class="bars"><h5>{lin(ti)}</h5>'+''.join(f'<p>{lin(a)}<i class="tira"><u style="width:{int(b)}%"></u></i></p>' for a,b in r)+'</div>')
      else: raise Exception(l)
    else: assert not l.startswith('@'),l;o.append(f'<p>{lin(l)}</p>');i+=1
  return ''.join(o),pal
S=[]
for f in sorted(glob.glob('textos/guia*.txt')):
  for b in re.split(r'^=== ',open(f,encoding='utf-8').read(),flags=re.M)[1:]:
    cab,_,re_=b.partition('\n');i,n,t,a=cab.split('|');C=[];tot=0
    for c in re.split(r'^== ',re_,flags=re.M)[1:]:
      ti,_,cu=c.partition('\n');h,_=capi(cu.split('\n'));p=len(re.sub(r'<[^>]+>',' ',h).split());tot+=p;C.append(dict(n=ti.strip(),m=max(1,round(p/190)),h=h))
    S.append(dict(id=i,n=n,t=t,a=int(a),c=C));print('guía',i,len(C),'capítulos',tot,'palabras')
json.dump(S,open('../contenido/guias.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
