"""Compara el Python de Kueri con el Python real y revisa cada ejercicio.  Uso: python3 probar_py.py ../contenido/python-basico.json"""
import re,json,subprocess,sys,io,contextlib,signal,os,tempfile,shutil,warnings
warnings.filterwarnings('ignore')
try: import pandas
except ImportError: pass
AQUI=os.getcwd()
VIS='matplotlib' in open(sys.argv[1]).read()
if VIS: import ficha_real as FR
RED='torch' in open(sys.argv[1]).read();MOT='redes' if RED else 'taller'
if RED:
  try: import torch
  except ImportError: sys.path.insert(0,os.path.join(AQUI,'torch_ref'));import torch
class Tarda(BaseException): pass
def corta(*a): raise Tarda()
signal.signal(signal.SIGALRM,corta)
C=json.load(open(sys.argv[1]));mal=0
def ko(*a):
  global mal;mal+=1;print(*a)
def real(c,ent=(),arch={}):
  tmp=tempfile.mkdtemp();os.chdir(tmp)
  for n,t in arch.items(): open(n,'w').write(t)
  b=io.StringIO();er=None;q=list(ent)
  if VIS: FR.abre()
  def inp(p=''):
    b.write(str(p));v=q.pop(0);b.write(v+'\n');return v
  signal.setitimer(signal.ITIMER_REAL,1.5)
  try:
    with contextlib.redirect_stdout(b): exec(compile(c,'x','exec'),{'__name__':'__main__','input':inp})
  except BaseException as e: er=type(e).__name__
  signal.setitimer(signal.ITIMER_REAL,0);os.chdir(AQUI);shutil.rmtree(tmp)
  global fig;fig=FR.cierra() if VIS and not er else []
  return b.getvalue(),er
une=lambda *l:'\n'.join(x for x in l if x)
job=[]
for l in C['lecciones']:
  for i in l['intro']: job.append((l['id'],une(i.get('antes'),i['q']),i.get('entra',[]),i.get('archivos',{})))
  for e in l['ej']:
    for a,en,ar in ((e.get('antes',''),e.get('entra',[]),e.get('archivos',{})),(e.get('otro') or e.get('antes',''),e.get('otra') or e.get('entra',[]),e.get('otros') or e.get('archivos',{}))):
      for q in [e['sol']]+([e['q']] if e['tipo']=='corregir' else [e['q'].replace('___',o) for o in e['op']] if e['tipo']=='completar' else []): job.append((e['id'],une(a,q,e.get('prueba')),list(en),ar))
    if e['tipo']=='bloques':
      r=e['sol'].split('\n') if e.get('lin') else [' '.join(e['sol'].split())];b=sorted(e['bl'],key=len,reverse=True)
      if e.get('lin'):
        if any(x not in b for x in r) or len(e['bl'])<=len(r) and len(set(e['bl']))<len(r): ko('BLOQUES',e['id'],r,b)
      else:
        r=r[0]
        while r:
          k=next((k for k in b if r.startswith(k)),None)
          if k is None: ko('BLOQUES',e['id'],r,b);break
          b.remove(k);r=r[len(k):].strip()
js=f"const K=require('../app/{MOT}.js')"+";const j=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(j.map(([,c,e,a])=>{try{const r=K.corre(c,{entra:e,archivos:{...a}});const h=r.fig?K.pinta(r.fig):'';return[r.sale,r.err?r.err.tipo:null,r.err&&r.err.msg,r.fig?K._.FIN.ficha(r.fig):[],/NaN|undefined|Infinity/.test(h)]}catch(e){return['','JS',String(e.stack).slice(0,300),[],0]}})))"
R=json.loads(subprocess.run(['node','-e',js],input=json.dumps(job),capture_output=True,text=True,check=True).stdout);er=0
for (i,c,en,ar),(s,t,m,fi,nan) in zip(job,R):
  a,b=real(c,en,ar)
  a=re.sub(r'<(__main__\.)?(\w[\w ]*?) at 0x\w+>',r'<\2>',a)
  if b==t=='RecursionError': er+=1;continue
  if b=='Tarda' and t=='RuntimeError': er+=1;continue
  if b in('IndentationError','TabError'): b='SyntaxError'
  if b=='IntCastingNaNError': b='ValueError'
  if t=='IndentationError': t='SyntaxError'
  if (a,b)!=(s,t): ko('DISTINTO',i,repr(c),'\n  real',repr(a),b,'\n  kueri',repr(s),t,m)
  er+=bool(b)
  if VIS and not b:
    d=FR.compara(fig,fi,'sns.' in c)
    if d or nan: ko('FIGURA',i,repr(c),str(d)[:300],'NaN' if nan else '')
J=f"const K=require('../app/{MOT}.js')"+",C=JSON.parse(require('fs').readFileSync(0));let n=0;for(const l of C.lecciones){const v=new Set;for(const x of l.ej){n++;if(v.has(x.pide))console.log('pregunta repetida',x.id);v.add(x.pide);const ok=q=>{try{return !!K.juzga(x,q).ok}catch(e){return console.log('JS',x.id,e.stack.slice(0,200))}};if(x.tipo=='predecir'){const b=x.fijo||K.prog(x,x.sol).sale.trimEnd();if(x.op.filter(o=>o==b).length!=1)console.log('PREDECIR',x.id,JSON.stringify(b),JSON.stringify(x.op))}else{if(!ok(x.sol))console.log('SOL',x.id,JSON.stringify(K.juzga(x,x.sol)));if(!K.prog(x,x.sol).sale.trim()&&!K.prog(x,x.sol).fig)console.log('sin salida',x.id)}if(x.tipo=='corregir'&&ok(x.q))console.log('YA CORRECTA',x.id);if(x.tipo=='completar')x.op.forEach(o=>{const q=x.q.replace('___',o);if(ok(q)!=(q==x.sol))console.log('OPCION',x.id,o)});if(x.op&&new Set(x.op).size<x.op.length)console.log('opción repetida',x.id);if((x.tipo=='escribir'||x.tipo=='corregir')&&!x.otro&&!x.otra&&!x.otros&&!x.prueba&&x.antes)console.log('aviso: sin segundo juego',x.id)}}console.log('ejercicios',n)"
o=subprocess.run(['node','-e',J],input=json.dumps(C),capture_output=True,text=True);print(o.stdout,o.stderr);mal+=sum(not x.startswith(('aviso','ejercicios')) for x in o.stdout.strip().split('\n'))
print('programas',len(job),'con error en los dos',er,'| problemas',mal);sys.exit(mal>0)
