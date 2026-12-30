/* Memoria: cuándo repasar cada lección y con qué pregunta.
   1. Cada lección terminada vuelve sola, cada vez más espaciada.
   2. Las preguntas cambian: el motor calcula otra versión con otros datos u otros valores.
   3. Un árbol de decisión pequeño aprende, en el teléfono, qué se te olvida más. No manda nada a internet. */
const Memoria=(()=>{
const PASOS=[1,3,7,16,35,75],ESCRIBE=['escribir','corregir','formula','consola','numero'];
/* ----- preguntas que cambian ----- */
const clon=x=>JSON.parse(JSON.stringify(x));
const revuelve=(l,z)=>{l=l.slice();for(let i=l.length-1;i>0;i--){const j=Math.floor(z()*(i+1));[l[i],l[j]]=[l[j],l[i]]}return l};
const mismo=(a,b)=>JSON.stringify(a.filas)==JSON.stringify(b.filas);
const DIGE='Bien razonado: funciona aunque cambien los datos.';
const suelto=v=>new RegExp('(?<![\\w.%\'"-])'+String(v).replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'(?![\\w.%\'"]*[\\w%\'"])','g');
/* otros datos para las tablas: los de reserva, y un número revuelto entre filas */
const datosDe=(co,z)=>{const d=clon(z()<.5?co.otros||co.datos:co.datos);for(const t of Object.values(d)){const n=t.cols.map((c,i)=>i).filter(i=>!/(^|_)id$|^id|anio|año|mes|dia|fecha|orden/i.test(t.cols[i])&&t.filas.every(f=>typeof f[i]=='number'));if(n.length&&z()<.8){const c=n[Math.floor(z()*n.length)],v=revuelve(t.filas.map(f=>f[c]),z);t.filas.forEach((f,i)=>f[c]=v[i])}t.filas=revuelve(t.filas,z)}return d};
const vSql=(x,z,K)=>{if(!['escribir','completar','corregir','bloques'].includes(x.tipo))return null;const co=x.co,ori=K.exec(x.sol,co.datos);
for(let k=0;k<10;k++){const y={...x};let datos=k<7?datosDe(co,z):co.datos,cambio=0;
  /* un valor de la consulta que también está en el enunciado se cambia por otro de la misma columna */
  if(x.tipo=='escribir'){for(const m of revuelve([...x.sol.matchAll(/'([^'%_]{2,})'/g)],z)){const v=m[1];if(x.pide.split(v).length!=2||x.sol.split(`'${v}'`).length!=2)continue;let o=[];for(const t of Object.values(datos))t.cols.forEach((c,i)=>{if(t.filas.some(f=>f[i]===v))o.push(...t.filas.map(f=>f[i]))});o=[...new Set(o)].filter(w=>typeof w=='string'&&w!=v&&/^\d{4}-/.test(w)==/^\d{4}-/.test(v));if(!o.length)continue;const w=o[Math.floor(z()*o.length)];y.sol=x.sol.replace(`'${v}'`,`'${w}'`);y.pide=x.pide.replace(v,w);y.pista=x.pista.split(v).join(w);cambio=1;break}
  if(!cambio)for(const m of revuelve([...x.sol.matchAll(/(?<![\w.'-])(\d+)(?![\w.'-])/g)],z)){const v=+m[1];if(v<2||v>1e6||(x.pide.match(suelto(v))||[]).length!=1||(x.sol.match(suelto(v))||[]).length!=1)continue;const p=v<10?1:10**Math.floor(Math.log10(v))/(v%10?10:2),w=Math.round(v+(z()<.5?-1:1)*p*(1+Math.floor(z()*2)));if(w<2||w==v)continue;y.sol=x.sol.replace(suelto(v),w);y.pide=x.pide.replace(suelto(v),w);y.pista=x.pista.replace(suelto(v),w);cambio=1;break}}
  let r;try{r=K.exec(y.sol,datos)}catch{continue}
  if(!r.filas.length||r.filas.length>40||r.filas.every(f=>f.every(v=>v==null))||(!cambio&&mismo(r,ori)))continue;
  /* la consulta equivocada debe seguir equivocada */
  if(x.tipo=='corregir')try{if(mismo(K.exec(x.q,datos),r))continue}catch{}
  if(x.tipo=='completar'){let otra=0;for(const o of x.op){const q=x.q.replace('___',o);if(q==x.sol)continue;try{if(mismo(K.exec(q,datos),r)&&!mismo(K.exec(q,co.datos),ori))otra=1}catch{}}if(otra)continue}
  y.co={...co,datos,otros:mismo(r,ori)?co.otros:co.datos};try{if(!K.exec(y.sol,y.co.otros))continue}catch{continue}
  y.di=/\d/.test(x.di)||cambio&&/'/.test(x.di)?DIGE:x.di;y.vari=1;return y}
return null};
const vPy=(x,z,K)=>{if(!['escribir','completar','corregir','bloques'].includes(x.tipo)||!x.antes||!x.otro||x.otro==x.antes||x.archivos||x.entra||x.ver||/open\(|read_csv|figure|plt\./.test(x.sol+x.antes))return null;
if((x.pide.match(/\d+|"[^"]+"|“[^”]+”/g)||[]).some(v=>x.antes.includes(v.replace(/["“”]/g,''))))return null;
const y={...x,antes:x.otro,otro:x.antes};let r;try{r=K.prog(y,y.sol)}catch{return null}if(r.err||!r.sale.trim()&&!x.prueba)return null;
if(x.tipo=='corregir'){const m=K.prog(y,x.q);if(!m.err&&m.sale==r.sale)return null}
y.di=/\d/.test(x.di)?DIGE:x.di;y.vari=1;return y};
const varia=(x,z,m)=>{try{const t=x.mo||x.co?.motor||'sql';return(t=='sql'?m.sql&&vSql(x,z,m.sql):t=='py'?m.py&&vPy(x,z,m.py):null)||x}catch{return x}};
/* ----- cuándo toca ----- */
/* registro: [paso, fecha en que toca, fallas, veces, fecha en que se vio, id de la última pregunta] */
const dias=(a,b)=>Math.round((Date.parse(b)-Date.parse(a))/864e5)||0;
const suma=(f,n)=>{const d=new Date(f+'T12:00:00Z');d.setUTCDate(d.getUTCDate()+n);return d.toISOString().slice(0,10)};
const rasgos=(r,hoy,tipo)=>[dias(r[4],hoy),r[0],r[2],ESCRIBE.includes(tipo)?1:0];
const NOMBRES=['días sin verla','veces que la has recordado','veces que la has fallado','tienes que escribir'];
/* árbol de decisión (CART): parte los intentos donde mejor separa los olvidos de los aciertos */
const gini=(a,n)=>{const p=n?a/n:0;return 2*p*(1-p)*n};
const crece=(D,h)=>{const n=D.length,mal=D.reduce((s,d)=>s+(d[4]?0:1),0),hoja={p:(mal+1.5)/(n+5),n};if(!h||n<16||!mal||mal==n)return hoja;let me=gini(mal,n)-.4,c=null;
for(let k=0;k<4;k++){const v=[...new Set(D.map(d=>d[k]))].sort((a,b)=>a-b);for(let i=1;i<v.length;i++){const t=(v[i-1]+v[i])/2,I=D.filter(d=>d[k]<=t),m=I.reduce((s,d)=>s+(d[4]?0:1),0);if(I.length<8||n-I.length<8)continue;const g=gini(m,I.length)+gini(mal-m,n-I.length);if(g<me){me=g;c={k,t}}}}
if(!c)return hoja;return{...hoja,...c,si:crece(D.filter(d=>d[c.k]<=c.t),h-1),no:crece(D.filter(d=>d[c.k]>c.t),h-1)}};
/* mientras hay pocos intentos se usa un árbol escrito a mano con lo que se sabe del olvido */
const BASE={k:2,t:.5,p:.25,n:0,si:{k:0,t:6.5,p:.2,n:0,si:{p:.15,n:0},no:{k:1,t:1.5,p:.3,n:0,si:{p:.4,n:0},no:{p:.22,n:0}}},no:{k:0,t:3.5,p:.45,n:0,si:{p:.35,n:0},no:{p:.55,n:0}}};
const arbol=D=>{D=(D||[]).slice(-400);const m=D.filter(d=>!d[4]).length;return D.length>=60&&m>=10&&D.length-m>=10?crece(D,3):BASE};
const riesgo=(A,f)=>{while(A.k!=null)A=f[A.k]<=A.t?A.si:A.no;return A.p};
/* después de contestar: cuándo vuelve */
const tras=(r,ok,hoy,p,id)=>{const n=ok?Math.min(r[0]+1,PASOS.length-1):Math.max(0,r[0]-2),k=ok?p>.4?.7:p<.12?1.3:1:1;return[n,suma(hoy,ok?Math.max(1,Math.round(PASOS[n]*k)):1),r[2]+(ok?0:1),r[3]+1,hoy,id]};
const nueva=(limpia,hoy)=>[limpia?1:0,suma(hoy,limpia?3:1),limpia?0:1,1,hoy,''];
/* qué pregunta de la lección conviene: al principio con apoyo, después escribir de memoria */
const elige=(ej,r,z)=>{const l=ej.filter(x=>x.id!=r[5]),e=l.filter(x=>ESCRIBE.includes(x.tipo)),a=l.filter(x=>!ESCRIBE.includes(x.tipo)),q=r[0]>=2&&e.length?e:r[0]<1&&a.length?a:l;return q[Math.floor(z()*q.length)]||ej[0]};
/* el árbol, contado en palabras */
const cuenta=A=>{const o=[],baja=(n,c)=>{if(n.k==null){o.push({c,p:n.p,n:n.n});return}const f=v=>Math.floor(v);baja(n.si,[...c,n.k==3?'eliges la respuesta':n.k==0?`la viste hace ${f(n.t)} ${f(n.t)==1?'día':'días'} o menos`:n.k==1?`la has recordado ${f(n.t)} ${f(n.t)==1?'vez':'veces'} o menos`:n.t<1?'nunca la has fallado':`la has fallado ${f(n.t)} ${f(n.t)==1?'vez':'veces'} o menos`]);baja(n.no,[...c,n.k==3?'la escribes tú':n.k==0?`pasaron más de ${f(n.t)} días`:n.k==1?`la has recordado más de ${f(n.t)} ${f(n.t)==1?'vez':'veces'}`:n.t<1?'ya la fallaste antes':`la has fallado más de ${f(n.t)} veces`])};baja(A,[]);return o.sort((a,b)=>b.p-a.p)};
return{varia,arbol,riesgo,rasgos,tras,nueva,elige,cuenta,suma,dias,BASE,NOMBRES,ESCRIBE,PASOS}})();
if(typeof module!='undefined')module.exports=Memoria;
