/* Revisa que cada variante tenga solución correcta, que lo equivocado siga equivocado y que el árbol aprenda.  node probar_memoria.js */
const fs=require('fs'),R=__dirname+'/../',Mm=require(R+'app/memoria.js'),K=require(R+'app/motor.js');
for(const f of['pydatos','pynum','pyplot','aprende','taller','redes'])if(fs.existsSync(R+`app/${f}.js`)){}
global.KPY=require(R+'app/python.js');global.KSQL=K;for(const f of['pydatos','pynum','pyplot','aprende','taller'])try{require(R+`app/${f}.js`)}catch(e){console.log(f,e.message)}
let s=7;const z=()=>(s=(s*16807)%2147483647)/2147483647,I=JSON.parse(fs.readFileSync(R+'contenido/indice.json')).niveles;let mal=0,T={};
const igual=(a,b,o)=>{const f=r=>r.filas.map(x=>JSON.stringify(x.map(v=>typeof v=='number'?+v.toFixed(6):v)));let p=f(a),q=f(b);if(!o){p.sort();q.sort()}return p.join()==q.join()};
for(const n of I){const c=JSON.parse(fs.readFileSync(R+'contenido/'+n.archivo));c.motor=c.motor||'sql';if(!/sql|py|mix/.test(c.motor)||c.red)continue;let les=0,ej=0,va=0;for(const l of c.lecciones){let h=0;for(const x of l.ej){x.co=c;const m=x.mo||c.motor;if(!/sql|py/.test(m))continue;ej++;const y=Mm.varia(x,z,{sql:K,py:KPY});if(y===x)continue;h=1;va++;
 if(m=='sql'){const r=K.exec(y.sol,y.co.datos);if(!r.filas.length){mal++;console.log('vacía',x.id)}if(x.tipo=='corregir')try{if(igual(K.exec(x.q,y.co.datos),r,x.orden)&&igual(K.exec(x.q,y.co.otros),K.exec(y.sol,y.co.otros),x.orden)){mal++;console.log('ya no está mal',x.id)}}catch{}if(process.argv[2]&&y.pide!=x.pide)console.log(x.id,'|',y.pide,'|',y.sol)}
 else{const j=KPY.juzga(y,y.sol);if(!j.ok){mal++;console.log('py',x.id,j.m)}}}les+=h}
 console.log(n.id.padEnd(24),`lecciones con variantes ${les}/${c.lecciones.length} | ejercicios ${va}/${ej}`)}
/* el árbol aprende una regla escondida: se olvida lo que lleva más de 9 días y hay que escribir */
const D=[];for(let i=0;i<300;i++){const d=Math.floor(z()*20),e=z()<.5?1:0,p=d>9?(e?.85:.35):.08;D.push([d,Math.floor(z()*5),Math.floor(z()*3),e,z()<p?0:1])}
const A=Mm.arbol(D);console.log('árbol:',Mm.cuenta(A).map(h=>h.c.join(' y ')+' → '+Math.round(h.p*100)+'%').join(' | '));if(!(Mm.riesgo(A,[15,1,1,1])>.6&&Mm.riesgo(A,[2,1,1,1])<.25)){mal++;console.log('no aprendió')}
let r=Mm.nueva(1,'2026-12-29');const f=[r[1]];for(let i=0;i<5;i++){r=Mm.tras(r,1,r[1],.2,'x');f.push(r[1])}console.log('si siempre aciertas vuelve:',f.join(' '));
console.log('fallas',mal);process.exit(mal?1:0)
