"""Audita cada pregunta dentro de la app: acepta la correcta, rechaza las equivocadas, variantes al azar, y que se vea completa en pantalla.
Uso: python3 auditar.py [ANCHO] [VARIANTES] [solo=prefijo,prefijo] [mal=1: respuestas escritas de otra forma, a medias y con basura]"""
import sys,os,json,http.server,threading,functools,socketserver,collections
from playwright.sync_api import sync_playwright as P
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=[a for a in sys.argv[1:] if '=' not in a];W=int(A[0]) if A else 360;NV=int(A[1]) if len(A)>1 else 6
solo=[a[5:].split(',') for a in sys.argv if a.startswith('solo=')]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
S=socketserver.ThreadingTCPServer(('127.0.0.1',0),functools.partial(H,directory=R));S.daemon_threads=True;threading.Thread(target=S.serve_forever,daemon=True).start()
JS=r'''async([id,NV])=>{const{trae,juzga,buena,jugar,Mem,XL_,esPy}=window.__T,C=await trae(id),mal=[],f=(x,q,d='')=>mal.push([q,x.id,x.tipo,String(d).slice(0,220)]),cu={n:0,v:0,w:0,al:0};
const corr=x=>x.tipo=='ordenar'?x.sol.join('|'):x.tipo=='completar'?x.sol:x.tipo=='predecir'?buena(x):x.tipo=='mover'?(()=>{for(let v=x.r[0];v<=x.r[1]+1e-9;v+=x.r[2]){const c=GRAF.cuenta(x.meta[0],GRAF.con(x,v));if(c>=x.meta[1]&&c<=x.meta[2])return''+v}return null})():Array.isArray(x.sol)?null:''+x.sol;
const prueba=(x,v)=>{const T=x.tipo,p=v?'variante: ':'';try{
 for(const k of['pide','di','pista'])if(typeof x[k]!='string'||!x[k].trim()||/undefined|NaN|\[object/.test(x[k])&&!/NaN|undefined/.test(JSON.stringify([x.sol,x.q,x.antes,x.op])))f(x,p+'texto raro en '+k,x[k]);
 if(['consola','formula','marcar','celda','tabla','dinamica'].includes(T))return;
 const s=corr(x);if(s==null){f(x,p+'sin respuesta posible',x.sol);return}
 const r=juzga(x,s);if(!r.ok)f(x,p+'NO acepta la correcta',s+' → '+r.m);
 if(x.op){if(new Set(x.op.map(String)).size!=x.op.length)f(x,p+'opciones repetidas',x.op.join(' | '));if(x.op.length<2)f(x,p+'pocas opciones',x.op);
  const h=T=='completar'?x.op.filter(o=>juzga(x,x.q.replace('___',o)).ok):T=='predecir'?x.op.filter(o=>o==s):x.op.filter(o=>juzga(x,o).ok);cu.w+=x.op.length-1;
  if(!h.length)f(x,p+'ninguna opción es correcta',x.op.join(' | ')+' // '+s);if(h.length>1)f(x,p+'varias opciones correctas',h.join(' | '));for(const o of x.op)if(!String(o).trim()||/undefined|NaN|\[object/.test(o)&&!/NaN/.test(x.pide+x.di+(x.q||'')+(x.sol||'')))f(x,p+'opción rara',o)}
 if(T=='numero'){if(typeof x.sol!='number'||!isFinite(x.sol))f(x,p+'número raro',x.sol);const d=Math.max(1,Math.abs(x.sol)*.2,(x.tol||0)*3);if(juzga(x,''+(x.sol+d)).ok||juzga(x,''+(x.sol-d)).ok)f(x,p+'acepta un número equivocado',x.sol);for(const[a,m]of x.si||[])if(Math.abs(a-x.sol)<=(x.tol??.011))f(x,p+'pista de error sobre la correcta',a+' '+m);
  const t=window.__T.nS(x);if(!juzga(x,t).ok)f(x,p+'no acepta como se muestra',t+' vs '+x.sol);if(Math.abs(x.sol)>=1000&&!juzga(x,Number(x.sol).toLocaleString('en-US')).ok)f(x,p+'no acepta con comas',x.sol);const dec=(''+x.sol).split('.')[1];if(dec&&dec.length>2){const r=juzga(x,x.sol.toFixed(2));if(!r.ok&&!/decimales/.test(r.m))f(x,p+'no avisa que faltan decimales',x.sol)};if(!juzga(x,(''+x.sol)+' '+(x.u||'')).ok)f(x,p+'no acepta con unidad',x.u)}
 if(T=='corregir'&&juzga(x,x.q).ok)f(x,p+'la mala ya es correcta',x.q);
 if(T=='escribir'){for(const q of esPy(x)?['pass','print(1)']:['SELECT 1'])try{if(juzga(x,q).ok)f(x,p+'acepta algo vacío',q)}catch(e){}}
 if(T=='ordenar'){if(x.sol.some(q=>!x.bl.includes(q)))f(x,p+'bloques distintos a la solución',x.bl);if(x.bl.join('|')==x.sol.join('|')&&!v)f(x,'ya viene ordenada',x.bl.join(' | '));if(juzga(x,[...x.sol].reverse().join('|')).ok)f(x,p+'acepta al revés')}
 if(T=='bloques'){const u=x.lin?x.sol.split('\n'):null;if(u){const b=[...x.bl];for(const l of u){const i=b.indexOf(l);if(i<0){let z=0;for(const q of b)if(x.sol.includes(q))z=1;if(!z)f(x,p+'falta bloque',l)}else b.splice(i,1)}}if(juzga(x,x.bl.join(x.lin?'\n':' ')).ok&&!v)f(x,'ya viene armada',x.bl.join(' / '))}
 if(T=='mover'){if(juzga(x,''+x.r[3]).ok)f(x,p+'ya empieza resuelta',x.r[3]);const l=[];for(let q=x.r[0];q<=x.r[1]+1e-9;q+=x.r[2])l.push(juzga(x,''+q).ok);if(l.every(Boolean))f(x,p+'acepta todo')}
 }catch(e){f(x,p+'ERROR',e.message)}};
for(const l of C.lecciones)for(const x of l.ej){cu.n++;prueba(x,0);const vis=new Set;for(let k=0;k<NV;k++){let y;try{y=Mem.varia(x,Math.random,{sql:typeof KSQL!='undefined'&&KSQL,py:typeof KPY!='undefined'&&KPY})}catch(e){f(x,'variante: ERROR al crear',e.message);continue}if(y===x||!y)break;const h=JSON.stringify([y.pide,y.sol,y.q,y.antes,y.op,y.bl]);if(vis.has(h))continue;vis.add(h);cu.v++;prueba(y,1)}}
/* cómo se ve en pantalla */
const cz=document.getElementById('cz');for(const l of C.lecciones)for(const x of l.ej){try{jugar('rep',null,{cola:[x],tit:'',ok:()=>{},pinta:()=>{}});if(cz.dataset.e!=x.id)f(x,'no se dibuja');if(x.tipo=='tocar'&&!cz.querySelector(`.tq[data-i="${x.sol}"]`))f(x,'no existe el punto que hay que tocar',x.sol);if(x.tipo=='tocar'&&cz.querySelectorAll('.tq').length<2)f(x,'un solo punto para tocar');if(x.tipo=='mover'&&!document.getElementById('mo'))f(x,'sin control');if(x.tipo=='marcar')for(const q of x.sol)if(!cz.querySelector(`td[data-c="${q}"]`))f(x,'no existe la celda',q);for(const q of cz.querySelectorAll('.gd svg,#gz svg'))if(/NaN|undefined/.test(q.outerHTML))f(x,'gráfica rota');if(cz.scrollWidth>cz.clientWidth+1)f(x,'se sale de la pantalla',cz.scrollWidth);const t=cz.innerText;if(/undefined|\[object/.test(t)&&!/undefined/.test(JSON.stringify(x)))f(x,'texto roto en pantalla',t.match(/.{0,40}(undefined|\[object).{0,20}/)?.[0]);if(document.getElementById('sa').hidden==0&&0)f(x,'');for(const b of cz.querySelectorAll('.hielo'))if(b.scrollWidth>b.clientWidth+2)f(x,'opción cortada',b.textContent)}catch(e){f(x,'ERROR al dibujar',e.message)}}
document.getElementById('clase').classList.remove('ver');return[mal,cu]}'''
tot=collections.Counter();T=collections.Counter()
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--no-proxy-server']);c=b.new_context(viewport={'width':W,'height':740},service_workers='block',has_touch=True,is_mobile=True);g=c.new_page();js=[];g.on('pageerror',lambda e:js.append(str(e)[:200]))
    src=open(R+'/app/app.js').read();k='window.KP=()=>';assert k in src;src=src.replace(k,'window.__T={trae,get juzga(){return juzga},buena,get jugar(){return jugar},Mem:Memoria,esPy,get nS(){return nS},get consola(){return consola},get tabla(){return tabla}},window.KP=()=>',1).replace('if(window.FIJO!=null)window.__T','window.__T',1)
    g.route('**/app/app.js*',lambda r:r.fulfill(body=src,content_type='text/javascript'));g.route('**/*google*/**',lambda r:r.abort());g.add_init_script("try{localStorage.setItem('kueri-mapa','plano')}catch{}")
    g.goto(f'http://127.0.0.1:{S.server_address[1]}/');g.wait_for_timeout(1200);g.evaluate("document.getElementById('empezar').click()");g.wait_for_timeout(1500);g.set_default_timeout(600000);ult=['']
    if 'log=1' in sys.argv: g.expose_function('__log',lambda t:ult.__setitem__(0,t))
    g.on('crash',lambda *a:print('SE CAYÓ la pestaña con:',ult[0],flush=True))
    for z in json.load(open(R+'/contenido/indice.json'))['niveles']:
        if solo and not z['id'].startswith(tuple(solo[0])): continue
        m,u=g.evaluate(open('auditar_mal.js').read() if 'mal=1' in sys.argv else JS,[z['id'],NV]);tot.update(u)
        for q in m: T[q[0]]+=1;print(z['id'],*q,sep=' · ',flush=True)
        if js: print('JS',z['id'],js[:3]);js.clear()
    b.close()
print('preguntas',tot['n'],'variantes',tot['v'],'opciones equivocadas probadas',tot['w']);print('resumen',dict(T))
