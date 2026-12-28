/* Motor de SQL de Kueri: ejecuta consultas SELECT sobre tablas en memoria, sin internet.
   Tabla: {cols:[...], filas:[[...]]}. Uso: KSQL.exec(sql, {tabla}) -> {cols, filas} o lanza Error con mensaje en español. */
const KSQL=(()=>{
const RES='SELECT DISTINCT FROM WHERE GROUP BY HAVING ORDER LIMIT OFFSET AS AND OR NOT IS NULL IN BETWEEN LIKE ASC DESC CASE WHEN THEN ELSE END'.split(' ');
const err=m=>{throw new Error(m)};
const dist=(a,b)=>{const d=[...Array(b.length+1).keys()];for(let i=1;i<=a.length;i++){let p=d[0];d[0]=i;for(let j=1;j<=b.length;j++){const t=d[j];d[j]=Math.min(d[j]+1,d[j-1]+1,p+(a[i-1]!=b[j-1]));p=t}}return d[b.length]};
const cerca=(x,l,n=2)=>l.map(o=>[dist(x.toLowerCase(),o.toLowerCase()),o]).sort((a,b)=>a[0]-b[0]).filter(o=>o[0]<=n)[0]?.[1];
function lee(s){s=s.replace(/[“”]/g,'"').replace(/[‘’´`]/g,"'");const o=[];let i=0,ini=0;const cierra=()=>{const u=o.at(-1);if(u&&u.a==null){u.a=ini;u.z=i}};while(i<s.length){cierra();ini=i;const c=s[i];if(/\s/.test(c)){i++;continue}
if(s.startsWith('--',i)){while(i<s.length&&s[i]!='\n')i++;continue}
if(c=="'"){let v='',j=i+1;for(;;){if(j>=s.length)err('Te faltó cerrar una comilla simple.');if(s[j]=="'"){if(s[j+1]=="'"){v+="'";j+=2;continue}break}v+=s[j++]}o.push({t:'s',v});i=j+1;continue}
if(c=='"'){const j=s.indexOf('"',i+1);if(j<0)err('Te faltó cerrar una comilla.');o.push({t:'i',v:s.slice(i+1,j),dq:1});i=j+1;continue}
let m=/^(\d+\.?\d*|\.\d+)/.exec(s.slice(i));if(m){o.push({t:'n',v:+m[0],d:m[0].includes('.')});i+=m[0].length;continue}
m=/^[\p{L}_][\p{L}\d_]*/u.exec(s.slice(i));if(m){const u=m[0].toUpperCase();o.push(RES.includes(u)?{t:'k',v:u}:{t:'i',v:m[0]});i+=m[0].length;continue}
m=/^(<>|!=|<=|>=|==|\|\||[-+*\/%=<>(),.;])/.exec(s.slice(i));if(m){o.push({t:'o',v:m[0]});i+=m[0].length;continue}
err(`No entiendo el símbolo ${c}`)}cierra();return o}
const FN={COUNT:1,SUM:1,AVG:1,MIN:1,MAX:1};
function arma(sql){const T=lee(sql);let p=0;const ve=(t,v)=>T[p]&&T[p].t==t&&(v==null||T[p].v==v),toma=(t,v)=>ve(t,v)?T[p++]:null,k=v=>toma('k',v),op=v=>toma('o',v);
const pide=(v,m)=>k(v)||err(m||`Aquí esperaba ${v}.`);
if(!T.length)err('Escribe una consulta.');
if(!k('SELECT')){const x=T[0].v+'';err(T[0].t=='i'&&cerca(x,['SELECT'])?`¿Quisiste escribir SELECT en vez de ${x}?`:'Una consulta empieza con SELECT.')}
const E=()=>{let a=Y();while(k('OR'))a={k:'or',a,b:Y()};return a},Y=()=>{let a=NO();while(k('AND'))a={k:'and',a,b:NO()};return a},NO=()=>k('NOT')?{k:'no',a:NO()}:C();
const C=()=>{let a=S();for(;;){const o=['=','==','<>','!=','<=','>=','<','>'].find(x=>ve('o',x));if(o){p++;a={k:'c',o:o=='=='?'=':o=='!='?'<>':o,a,b:S()};continue}
if(k('IS')){const n=!!k('NOT');pide('NULL','Después de IS va NULL o NOT NULL.');a={k:'nul',a,n};continue}
const q=p,n=!!k('NOT');if(k('IN')){op('(')||err('Después de IN va una lista entre paréntesis.');const l=[E()];while(op(','))l.push(E());op(')')||err('Te faltó cerrar el paréntesis de IN.');a={k:'in',a,l,n};continue}
if(k('BETWEEN')){const x=S();pide('AND','BETWEEN lleva dos valores unidos con AND.');a={k:'bt',a,x,y:S(),n};continue}
if(k('LIKE')){a={k:'lk',a,b:S(),n};continue}p=q;return a}};
const S=()=>{let a=M();for(;;){const o=['+','-','||'].find(x=>ve('o',x));if(!o)return a;p++;a={k:'m',o,a,b:M()}}},M=()=>{let a=U();for(;;){const o=['*','/','%'].find(x=>ve('o',x));if(!o)return a;p++;a={k:'m',o,a,b:U()}}},U=()=>op('-')?{k:'neg',a:U()}:(op('+'),A());
const A=()=>{const x=T[p];if(!x)err('A la consulta le falta una parte al final.');if(x.t=='n'||x.t=='s'){p++;return{k:'v',v:x.v,d:x.d}}if(k('NULL'))return{k:'v',v:null};if(op('(')){const e=E();op(')')||err('Te faltó cerrar un paréntesis.');return e}
if(k('CASE')){const w=[];let b=null,z=null;if(!ve('k','WHEN'))b=E();while(k('WHEN')){const c=E();pide('THEN');w.push([b?{k:'c',o:'=',a:b,b:c}:c,E()])}if(k('ELSE'))z=E();pide('END','CASE termina con END.');return{k:'cs',w,z}}
if(x.t=='i'){p++;if(op('(')){const f=x.v.toUpperCase();const d=!!k('DISTINCT');let l=[];if(op('*'))l=['*'];else if(!ve('o',')')){l=[E()];while(op(','))l.push(E())}op(')')||err(`Te faltó cerrar el paréntesis de ${f}.`);return{k:'f',f,l,d}}if(/^(COUNT|SUM|AVG|MIN|MAX|UPPER|LOWER|LENGTH|ROUND)$/i.test(x.v)&&(ve('o','*')||ve('i')))err(`${x.v.toUpperCase()} lleva paréntesis: ${x.v.toUpperCase()}(${ve('o','*')?'*':T[p].v})`);if(op('.')){const y=T[p++];if(!y)err('Falta el nombre de la columna después del punto.');return{k:'col',n:y.v}}return{k:'col',n:x.v,dq:x.dq}}
if(x.t=='k')err(`No esperaba ${x.v} en ese lugar. ¿Falta algo antes?`);err(`No esperaba ${x.v} en ese lugar.`)};
const q={d:!!k('DISTINCT'),s:[]};if(ve('k','FROM'))err('Entre SELECT y FROM faltan las columnas. Usa * para verlas todas.');
do{if(ve('o','*')){p++;q.s.push({e:'*'});continue}const i0=p,e=E(),fx=T[p-1].z;let a=null;if(k('AS'))a=(toma('i')||toma('s')||err('Después de AS va el nombre nuevo.')).v;else if(ve('i')){const y=T[p];if(cerca(y.v,['FROM'],1)&&T[p+1])err(`¿Quisiste escribir FROM en vez de ${y.v}?`);a=y.v;p++;q.pegadas=[T[i0].v,a]}q.s.push({e,a,x:sql.slice(T[i0].a,fx)})}while(op(','));
if(ve('k','DISTINCT'))err('DISTINCT va justo después de SELECT.');if(!k('FROM')){const y=T[p];if(!y)err('Falta decir de qué tabla: agrega FROM y su nombre.');err(y.t=='i'&&cerca(y.v+'',['FROM'])?`¿Quisiste escribir FROM en vez de ${y.v}?`:`Antes de ${y.v} falta FROM y el nombre de la tabla.`)}
q.t=(toma('i')||err('Después de FROM va el nombre de la tabla.')).v;if(ve('i')){const y=T[p].v,z=cerca(y,['WHERE','ORDER','GROUP','LIMIT','HAVING']);if(z)err(`¿Quisiste escribir ${z} en vez de ${y}?`);p++}
if(op(','))err('Por ahora consulta una sola tabla a la vez.');
if(k('WHERE'))q.w=E();if(k('GROUP')){pide('BY','Después de GROUP va BY.');q.g=[E()];while(op(','))q.g.push(E())}if(k('HAVING'))q.h=E();
if(k('ORDER')){pide('BY','Después de ORDER va BY.');q.o=[];do{const e=E();q.o.push({e,d:k('DESC')?-1:(k('ASC'),1)})}while(op(','))}
if(k('LIMIT')){q.l=E();if(k('OFFSET'))q.f=E()}op(';');
if(T[p]){const y=T[p].v;err({WHERE:'WHERE va antes de GROUP BY, ORDER BY y LIMIT.',ORDER:'ORDER BY va antes de LIMIT.',GROUP:'GROUP BY va después de WHERE y antes de ORDER BY.',HAVING:'HAVING va después de GROUP BY.',FROM:'Solo va un FROM.',AND:'AND une condiciones dentro de WHERE.',OR:'OR une condiciones dentro de WHERE.'}[y]||`No entiendo esta parte: ${y}`)}
return q}
const cmp=(a,b)=>typeof a==typeof b?(a<b?-1:a>b?1:0):typeof a=='number'?-1:1,ver=v=>v==null?null:typeof v=='number'?v!=0:!!parseFloat(v),b01=v=>v==null?null:v?1:0,num=v=>typeof v=='number'?v:parseFloat(v)||0;
const tieneF=e=>!!e&&typeof e=='object'&&((e.k=='f'&&FN[e.f]&&!(/^(MIN|MAX)$/.test(e.f)&&e.l.length>1))||Object.values(e).some(x=>Array.isArray(x)?x.flat().some(tieneF):tieneF(x)));
function exec(sql,db){const q=arma(sql),nt=Object.keys(db).find(n=>n.toLowerCase()==q.t.toLowerCase());if(!nt){const c=cerca(q.t,Object.keys(db),3);err(`No existe la tabla ${q.t}.`+(c?` ¿Querías decir ${c}?`:` Aquí tienes: ${Object.keys(db).join(', ')}.`))}
const t=db[nt],ix=n=>t.cols.findIndex(c=>c.toLowerCase()==n.toLowerCase()),al={};q.s.forEach(x=>{if(x.a)al[x.a.toLowerCase()]=x.e});
const col=(e,f)=>{const i=ix(e.n);if(i>=0)return f?f[i]:null;const a=al[e.n.toLowerCase()];if(a&&a!=e)return{al:a};if(e.dq)return e.n;if(t.filas.some(r=>r.some(v=>typeof v=='string'&&v.toLowerCase()==e.n.toLowerCase())))err(`${e.n} es un texto, así que va entre comillas simples: '${e.n}'`);const c=cerca(e.n,t.cols);err(`No existe la columna ${e.n}.`+(c?` ¿Querías decir ${c}?`:` La tabla ${nt} tiene: ${t.cols.join(', ')}.`))};
const ev=(e,f,g)=>{switch(e.k){case'v':return e.v;case'col':{const v=col(e,f);return v&&v.al?ev(v.al,f,g):v}case'neg':{const a=ev(e.a,f,g);return a==null?null:-num(a)}
case'or':{const a=ver(ev(e.a,f,g)),b=ver(ev(e.b,f,g));return a||b?1:a==null||b==null?null:0}case'and':{const a=ver(ev(e.a,f,g)),b=ver(ev(e.b,f,g));return a===false||b===false?0:a==null||b==null?null:1}case'no':{const a=ver(ev(e.a,f,g));return a==null?null:+!a}
case'c':{const a=ev(e.a,f,g),b=ev(e.b,f,g);if(a==null||b==null)return null;const c=cmp(a,b);return b01({'=':c==0,'<>':c!=0,'<':c<0,'>':c>0,'<=':c<=0,'>=':c>=0}[e.o])}case'nul':return+((ev(e.a,f,g)==null)!=e.n);
case'in':{const a=ev(e.a,f,g);if(a==null)return null;const l=e.l.map(x=>ev(x,f,g));const s=l.some(x=>x!=null&&cmp(a,x)==0);return s?+!e.n:l.includes(null)?null:+e.n}case'bt':{const a=ev(e.a,f,g),x=ev(e.x,f,g),y=ev(e.y,f,g);if(a==null||x==null||y==null)return null;return+((cmp(a,x)>=0&&cmp(a,y)<=0)!=e.n)}
case'lk':{const a=ev(e.a,f,g),b=ev(e.b,f,g);if(a==null||b==null)return null;const r=new RegExp('^'+(b+'').replace(/[.*+?^${}()|[\]\\]/g,'\\$&').replace(/%/g,'[^]*').replace(/_/g,'[^]')+'$','i');return+(r.test(a+'')!=e.n)}
case'm':{const a=ev(e.a,f,g),b=ev(e.b,f,g);if(a==null||b==null)return null;if(e.o=='||')return a+''+b;const x=num(a),y=num(b);if(e.o=='/')return y==0?null:Number.isInteger(x)&&Number.isInteger(y)&&!e.a.d&&!e.b.d?Math.trunc(x/y):x/y;if(e.o=='%')return y==0?null:Math.trunc(x)%Math.trunc(y);return e.o=='+'?x+y:e.o=='-'?x-y:x*y}
case'cs':for(const[c,v]of e.w)if(ver(ev(c,f,g)))return ev(v,f,g);return e.z?ev(e.z,f,g):null;
case'f':{const n=e.f;if(FN[n]&&!(/^(MIN|MAX)$/.test(n)&&e.l.length>1)){if(!g)err(`${n} no se puede usar dentro de WHERE. Para filtrar grupos se usa HAVING.`);if(e.l[0]=='*')return n=='COUNT'?g.length:err(`${n} necesita una columna, no *.`);if(!e.l.length)err(`${n} necesita saber qué columna usar.`);let v=g.map(r=>ev(e.l[0],r)).filter(x=>x!=null);if(e.d)v=[...new Set(v)];if(n=='COUNT')return v.length;if(!v.length)return null;if(n=='MIN'||n=='MAX')return v.reduce((a,b)=>(cmp(a,b)<0)==(n=='MIN')?a:b);const s=v.reduce((a,b)=>a+num(b),0);return n=='SUM'?s:s/v.length}
const a=e.l.map(x=>ev(x,f,g));switch(n){case'UPPER':return a[0]==null?null:(a[0]+'').toUpperCase();case'LOWER':return a[0]==null?null:(a[0]+'').toLowerCase();case'LENGTH':return a[0]==null?null:[...(a[0]+'')].length;case'ROUND':{if(a[0]==null)return null;const d=10**(a[1]||0);return Math.round((Math.abs(num(a[0]))+1e-12)*d)/d*Math.sign(num(a[0]))}case'ABS':return a[0]==null?null:Math.abs(num(a[0]));case'COALESCE':case'IFNULL':return a.find(x=>x!=null)??null;case'TRIM':return a[0]==null?null:(a[0]+'').trim();case'SUBSTR':return a[0]==null?null:(a[0]+'').substr(a[1]-1,a[2]);case'MIN':return a.reduce((x,y)=>cmp(x,y)<=0?x:y);case'MAX':return a.reduce((x,y)=>cmp(x,y)>=0?x:y);default:{const c=cerca(n,[...Object.keys(FN),'UPPER','LOWER','LENGTH','ROUND','COALESCE']);err(`No conozco la función ${n}.`+(c?` ¿Querías decir ${c}?`:''))}}}}};
const revisa=e=>{if(!e||typeof e!='object')return;if(e.k=='col')col(e,null);else Object.values(e).forEach(x=>Array.isArray(x)?x.flat().forEach(revisa):revisa(x))};
q.s.forEach(x=>x.e!='*'&&revisa(x.e));[q.w,...(q.g||[]),q.h].forEach(revisa);(q.o||[]).forEach(o=>revisa(o.e));
if(q.w&&tieneF(q.w))err('Las funciones como COUNT no van dentro de WHERE. Para filtrar grupos se usa HAVING.');
let F=t.filas;if(q.w)F=F.filter(f=>ver(ev(q.w,f)));const ag=q.g||q.s.some(x=>x.e!='*'&&tieneF(x.e));let G;if(ag){if(q.g){const m=new Map();F.forEach(f=>{const c=JSON.stringify(q.g.map(e=>ev(e.k=='v'&&typeof e.v=='number'?q.s[e.v-1]?.e||e:e,f)));m.has(c)?m.get(c).push(f):m.set(c,[f])});G=[...m].map(([c,g])=>[JSON.parse(c),g]).sort((a,b)=>{for(let i=0;i<a[0].length;i++){const x=a[0][i],y=b[0][i],c=x==null?(y==null?0:-1):y==null?1:cmp(x,y);if(c)return c}return 0}).map(x=>x[1])}else G=[F];if(q.h)G=G.filter(g=>ver(ev(q.h,g[0]||[],g)))}else{if(q.h)err('HAVING necesita un GROUP BY.');G=F.map(f=>[f])}
const cols=q.s.flatMap(x=>x.e=='*'?t.cols:[x.a||(x.e.k=='col'?x.e.n:x.x)]);
let R=G.map(g=>{const f=g[0]||t.cols.map(()=>null),u=ag?g:null;const v=q.s.flatMap(x=>x.e=='*'?f:[ev(x.e,f,u)]);return{v,o:(q.o||[]).map(o=>o.e.k=='v'&&typeof o.e.v=='number'?v[o.e.v-1]:ev(o.e,f,u))}});
if(q.d){const s=new Set();R=R.filter(r=>{const c=JSON.stringify(r.v);return!s.has(c)&&s.add(c)})}
if(q.o)R=R.map((r,i)=>[r,i]).sort((x,y)=>{for(let i=0;i<q.o.length;i++){const a=x[0].o[i],b=y[0].o[i];const c=a==null?(b==null?0:-1):b==null?1:cmp(a,b);if(c)return c*q.o[i].d}return x[1]-y[1]}).map(r=>r[0]);
const lim=q.l?num(ev(q.l,[])):Infinity,sal=q.f?num(ev(q.f,[])):0;R=R.slice(sal,lim<0?undefined:sal+lim);return{cols,filas:R.map(r=>r.v),pegadas:q.pegadas}}
return{exec}})();
if(typeof module!='undefined')module.exports=KSQL;
