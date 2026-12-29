"""Revisa los ejercicios de estadística: cuentas, opciones, gráficas y controles.  Uso: python3 probar_est.py ../contenido/estadistica-basico.json"""
import json,sys,subprocess,math,os,re
C=json.load(open(sys.argv[1]));mal=0;tip={}
def ko(*a):
  global mal;mal+=1;print(*a)
for l in C['lecciones']:
  v=set()
  for e in l['ej']:
    t=e['tipo'];tip[t]=tip.get(t,0)+1
    if e['pide'] in v: ko('pregunta repetida',e['id'])
    v.add(e['pide'])
    if t=='numero':
      r=eval(e['c'],{'__builtins__':{'round':round,'sum':sum,'len':len,'abs':abs},'math':math,'fi':lambda z:.5*(1+math.erf(z/2**.5)),'comb':math.comb,'raiz':math.sqrt})
      if abs(r-e['sol'])>max(e.get('tol',.011),1e-9): ko('CUENTA',e['id'],e['sol'],r)
      if e['sol']<0 and not e.get('neg'): ko('falta signo',e['id'])
      if any(abs(s[0]-e['sol'])<=e.get('tol',.011) for s in e.get('si',[])): ko('aviso igual a la respuesta',e['id'])
    if t=='elegir':
      if e['op'].count(e['sol'])!=1 or len(set(e['op']))!=len(e['op']): ko('OPCIONES',e['id'])
    if t=='ordenar' and (len(set(e['bl']))!=len(e['bl']) or any(s not in e['bl'] for s in e['sol']) or e['bl']==e['sol']): ko('ORDEN',e['id'],e['bl'])
    for k in('pide','di','pista'):
      if '—' in e[k] or not e[k].strip(): ko('TEXTO',e['id'],k)
J="""const G=require(process.cwd()+'/../app/graficas.js'),C=JSON.parse(require('fs').readFileSync(0));let n=0;const ve=(id,g)=>{if(!g)return'';n++;try{const h=G.pinta(g);if(/NaN|undefined|Infinity/.test(h))console.log('GRAFICA',id,h.match(/.{40}(NaN|undefined|Infinity)/)[0]);return h}catch(e){console.log('GRAFICA',id,e.stack.slice(0,160))}return''};
for(const l of C.lecciones){l.intro.forEach((x,i)=>ve(l.id+' intro '+i,x.graf));for(const x of l.ej){(x.gop||[]).forEach(g=>ve(x.id+' opción',g));if(x.gop&&x.gop.length!=x.op.length)console.log('OPCIONES GRÁFICAS',x.id);const h=ve(x.id,x.graf);if(x.tipo=='tocar'){const k=(h.match(/class="tq"/g)||[]).length;if(!(x.sol<k)||k<3)console.log('TOCAR',x.id,k)}
if(x.tipo=='mover'){const[a,b,c,i]=x.r,s=v=>{const q=G.cuenta(x.meta[0],G.con(x,v));return q>=x.meta[1]&&q<=x.meta[2]};let b_=[];for(let v=a;v<=b+1e-9;v+=c)if(s(+v.toFixed(6)))b_.push(+v.toFixed(6));ve(x.id+' mover',G.con(x,a));ve(x.id+' mover',G.con(x,b));if(!b_.length)console.log('SIN SOLUCIÓN',x.id);if(s(i))console.log('YA RESUELTO',x.id);const d=x.era.match(/-?[\\d.]+/);if(d&&!s(+d[0]))console.log('ERA',x.id,x.era,b_);if(b_.length>12)console.log('muy fácil',x.id,b_.length)}}}console.log('gráficas',n)"""
o=subprocess.run(['node','-e',J],input=json.dumps(C),capture_output=True,text=True,cwd=os.path.dirname(os.path.abspath(__file__)));print(o.stdout.strip(),o.stderr[:600]);mal+=sum(not x.startswith('gráficas') for x in o.stdout.strip().split('\n'))+bool(o.stderr)
print('ejercicios',sum(tip.values()),tip,'| problemas',mal);sys.exit(mal>0)
