/* Mapa de galaxias en 3D: estrellas en WebGL y planetas encima. app.js le pasa los datos y él avisa qué se tocó.
   Si el teléfono no tiene WebGL, regresa null y se queda el mapa plano de siempre. */
window.Galaxia3=X=>{
const {M,G,arte,abrir,marca,estado,activa}=X,caja=document.getElementById('gal3'),$=i=>document.getElementById(i),calma=matchMedia('(prefers-reduced-motion:reduce)').matches,FLE='<svg viewBox="0 0 24 24"><path d="M9 4l8 8-8 8"/></svg>',FLI='<svg viewBox="0 0 24 24"><path d="M15 4l-8 8 8 8"/></svg>';
const DG=['Las bases de todo lo demás','La respuesta está en los datos','Sistemas, nube e inteligencia artificial','De dónde vienen y dónde viven los datos','Para llegar más lejos','Lo que pasa en un trabajo de verdad'];
caja.innerHTML=`<canvas id="gl" aria-hidden="true"></canvas><div id="g3p"></div><div id="g3g"></div><header class="u3 cb3" id="u3u"><h2>Tus galaxias</h2><p>Toca una para entrar</p></header><header class="u3 cb3" id="u3g"><button class="rd3 iz" id="ga3" aria-label="Galaxia anterior">${FLI}</button><h2 id="gn3" aria-live="polite"></h2><p id="gd3"></p><button class="rd3 de" id="gz3" aria-label="Galaxia siguiente">${FLE}</button></header><p id="ay3">Gira con un dedo, acerca con dos</p><footer class="u3" id="pg3"><button id="sg3"></button><button class="rd3" id="to3" aria-label="Ver las seis galaxias"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="2.2"/><path d="M12 5.500c5 0 7.500 3 7.500 6.500M12 18.500c-5 0-7.500-3-7.500-6.500M17.800 17.500c-1 1.800-2.800 3-5 3.300M6.200 6.500c1-1.800 2.800-3 5-3.300"/></svg></button></footer>`;
let HOY=0,W_=[],RT=new Set,FN=[],lug_=null;
/* cielo, colores de estrellas, forma, inclinación y lugar de cada galaxia */
const GX=[
 {a:'#D9ECFF',b:'#FBF4FF',c:['#2F7FE0','#63B4F2','#F09A4A','#8E7CF0'],br:2,gi:3.3,an:.2,in:-.52,ro:.35,p:[-1.22,2.35,0]},
 {a:'#D3F4EC',b:'#FFF4EE',c:['#0F9C8C','#53CDB8','#EE7C9E','#3C8FD0'],br:2,gi:2.3,an:.17,ba:.34,in:-.6,ro:-.4,p:[1.22,2.05,-.5]},
 {a:'#E4DCFF',b:'#FFF1F7',c:['#6146DC','#9C86F4','#F287B4','#4F9BEF'],br:4,gi:3.9,an:.15,in:-.46,ro:.2,p:[-1.22,.05,.4]},
 {a:'#FFEEC4',b:'#F3F9E8',c:['#CF8718','#EDB94C','#5F9F5C','#E2734A'],an:1,ani:.68,in:-.62,ro:-.25,p:[1.22,-.25,0]},
 {a:'#FFDFD8',b:'#FFF8E6',c:['#E0573F','#F59682','#5C7BE0','#F2B23C'],br:3,gi:2.5,an:.24,in:-.5,ro:-.5,p:[-1.22,-2.25,-.4]},
 {a:'#DFF3CF',b:'#EAF6FD',c:['#43923F','#8CCB72','#E5962B','#3C9BC4'],br:5,gi:4.6,an:.2,in:-.55,ro:.45,p:[1.22,-2.55,.3]}],CI={a:'#E6EEFF',b:'#FFF2EC'};
const rg=h=>[1,3,5].map(k=>parseInt(h.slice(k,k+2),16)/255);let sem=7;const az=()=>(sem=(sem*16807)%2147483647)/2147483647,ga=()=>(az()+az()+az()+az()-2)*.86;
/* puntos: x y z  r g b  tamaño  alfa  azar  tipo(0 nube,1 estrella) */
const NE=6500,NN=170;let BU=[];
const punto=g=>{let r,a;if(g.ani){if(az()<.16){r=Math.abs(ga())*.13;a=az()*6.283}else{r=g.ani+ga()*(az()<.3?.2:.075);a=az()*6.283}}else if(g.ba&&az()<.24){const x=(az()*2-1)*g.ba;return[x,ga()*.06,ga()*.03,Math.abs(x)]}else{r=.06+Math.pow(az(),.72)*1.05;const b=Math.floor(az()*g.br);a=b*6.283/g.br+(g.ba?Math.max(0,r-g.ba):r)*g.gi+ga()*(g.an/(r+.12))*.62;if(az()<.15)a=az()*6.283}return[Math.cos(a)*r,Math.sin(a)*r,ga()*(.045+.11*Math.exp(-r*6)),r]};
GX.forEach(g=>{const c=g.c.map(rg),v=[];const mete=(n,t)=>{for(let k=0;k<n;k++){const[x,y,z,r]=punto(g),q=az();let co=r<.2&&q<.75?c[2]:q<.45?c[0]:q<.8?c[1]:q<.92?c[2]:c[3];if(t){const gr=az()<.03;v.push(x,y,z,...co,gr?.02+az()*.012:.0055+az()*.0085,gr?.95:.55+az()*.45,az(),1)}else{if(r<.22)co=[1,.96,.86];v.push(x,y,z,...co,.34+az()*.34,r<.22?.5:.09+az()*.07,az(),0)}}};mete(NN,0);for(let k=0;k<9;k++)v.push(0,0,0,1,.965,.86,.62-k*.05,.55,az(),0);mete(NE,1);BU.push(new Float32Array(v))});
/* camino entre mundos, siguiendo el giro */
const PO=[0,1,2,3,4].map(k=>[.4+[0,.13,.26,.4,.36][k],k*2.513+.5]);
const RU=[];for(let k=0;k<4;k++){const[r,a]=PO[k],[s,b]=PO[k+1];for(let j=3;j<=25;j++){const t=j/28,e=t*t*(3-2*t),R=r+(s-r)*e,A=a+(b-a)*t;RU.push([Math.cos(A)*R,Math.sin(A)*R,k])}}
const ruta3=()=>GX.forEach((g,n)=>{const v=[];RU.forEach(([x,y,k])=>{const i=G[n].m[k],ya=FN[i];v.push(x,y,0,...rg('#17204D'),ya?.02:.0145,ya?.95:.34,0,2)});g.ru=new Float32Array(v);if(g.bf){gl.bindBuffer(gl.ARRAY_BUFFER,g.bf);gl.bufferSubData(gl.ARRAY_BUFFER,(NN+9+NE)*40,g.ru)}});ruta3();

const cv=$('gl'),gl=cv.getContext('webgl',{alpha:true,premultipliedAlpha:true,antialias:false});let pr,U={},ok=!!gl;
if(ok){const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.warn(gl.getShaderInfoLog(o));return o};
pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,`precision highp float;attribute vec3 p;attribute vec3 c;attribute vec4 d;uniform mat3 m;uniform vec3 t;uniform vec4 v;uniform vec3 k;uniform float o;varying vec4 q;varying float w;
void main(){float e=clamp(k.y*1.7-d.z*.7,0.,1.);e=1.-pow(1.-e,3.);vec3 u=p;u.xy*=1.+(1.-e)*2.2;u.z+=(1.-e)*(d.z-.5)*3.;float s=(1.-e)*2.4;u.xy=mat2(cos(s),sin(s),-sin(s),cos(s))*u.xy;vec3 r=m*u+t;float z=r.z;
float a=d.y*e*k.z;float g=d.x*v.z/max(z,.05);if(d.w<.5){a*=smoothstep(.25,1.1,z);g=min(g,v.w);}else if(d.w<1.5){a*=.72+.28*sin(k.x*1.6+d.z*40.);a*=1.-.8*smoothstep(26.,70.,g);g=clamp(g,1.7,v.w*.03);}else{a*=smoothstep(1.4,2.4,z);}
if(z<.12)a=0.;gl_Position=vec4(r.x*v.x/max(z,.05),r.y*v.y/max(z,.05)+o,0.,1.);gl_PointSize=a<=0.?0.:g;q=vec4(c,a);w=d.w;}`));
gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,`precision mediump float;varying vec4 q;varying float w;uniform float y;void main(){float d=length(gl_PointCoord-.5)*2.;float a=w<.5?pow(max(0.,1.-d),1.7):smoothstep(1.,.55,d);a*=q.a;gl_FragColor=vec4(q.rgb*a,a);}`));
gl.linkProgram(pr);gl.useProgram(pr);for(const n of['m','t','v','k','o'])U[n]=gl.getUniformLocation(pr,n);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
GX.forEach((g,n)=>{const j=new Float32Array(BU[n].length+g.ru.length);j.set(BU[n]);j.set(g.ru,BU[n].length);g.bf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,g.bf);gl.bufferData(gl.ARRAY_BUFFER,j,gl.STATIC_DRAW)});BU=0}else return null;
const L=['p','c','d'].map(n=>ok?gl.getAttribLocation(pr,n):0);

/* matrices 3x3 por filas */
const mu=(a,b)=>{const o=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)o.push(a[i*3]*b[j]+a[i*3+1]*b[3+j]+a[i*3+2]*b[6+j]);return o},ve=(m,v)=>[0,3,6].map(i=>m[i]*v[0]+m[i+1]*v[1]+m[i+2]*v[2]),rx=a=>{const c=Math.cos(a),s=Math.sin(a);return[1,0,0,0,c,-s,0,s,c]},ry=a=>{const c=Math.cos(a),s=Math.sin(a);return[c,0,s,0,1,0,-s,0,c]},rz=a=>{const c=Math.cos(a),s=Math.sin(a);return[c,-s,0,s,c,0,0,0,1]};
GX.forEach(g=>g.R=mu(rz(g.ro),rx(g.in)));

/* planetas y nombres */
$('g3p').innerHTML=M.map((m,i)=>`<button class="p3" data-i="${i}" aria-label="${m.n}"><img alt="" data-s="iconos/mundos/${i}.webp"></button><span class="et3" aria-hidden="true"><b>${m.n}</b><i hidden><u></u></i></span>`).join('');const trae3=()=>caja.querySelectorAll('img[data-s]').forEach(x=>{x.src=x.dataset.s;x.removeAttribute('data-s')});
const PL=[];G.forEach((g,n)=>g.m.forEach((i,k)=>{PL[i]={i,n,k,b:$('g3p').children[i*2],e:$('g3p').children[i*2+1],l:[Math.cos(PO[k][1])*PO[k][0],Math.sin(PO[k][1])*PO[k][0],0]}}));
$('g3g').innerHTML=G.map((g,n)=>`<button class="b3" data-g="${n}"><span>${g.n}</span></button>`).join('');const GB=[...$('g3g').children];

/* cámara */
let fuera=0,ti=0,uso=0,cal=1,len=0,W,H,dp,FO,es='u',gn=0,pi=0,tie=0,giro=0,arm=calma?1:0,zf=1,vy=0,vp=0;
const C={x:0,y:0,z:0,d:12,ya:0,pi:0,c:.5},Q={ya:0,pi:0};
const lug=i=>{const o=PL[i],g=GX[o.n],v=ve(mu(g.R,rz(giro)),o.l);return v.map((x,k)=>x+g.p[k])};
const meta=()=>{if(es=='u'){return{p:[0,-.12,0],d:FO/Math.min((H-185)/7.2,W/4.5),c:.485}}if(es=='g')return{p:GX[gn].p,d:FO/Math.min(W*.535,H*.31),c:H<680?.44:.435};const l=H-(lug_||H*.5);return{p:lug(pi),d:FO*.36/Math.min(W*.64,l*.7),c:(l*.5+8)/H}};
const mide=()=>{W=caja.clientWidth;H=caja.clientHeight;dp=Math.min(cal<1?1.2:2,devicePixelRatio||1);cv.width=W*dp;cv.height=H*dp;FO=H*1.25;if(ok)gl.viewport(0,0,cv.width,cv.height)};addEventListener('resize',()=>{if(caja.clientWidth)mide()});

const mira_=()=>{const L=$('lugar');lug_=L.querySelector('.txt').offsetHeight};
const vivo=i=>{const v=caja.querySelector('.p3.vi');if(v){v.classList.remove('vi');v.querySelector('svg')?.remove()}if(i==null||calma)return;const b=PL[i].b,s=arte(i);s.setAttribute('viewBox','-24 -24 560 560');b.append(s);b.classList.add('vi')};
const pon=(a,q)=>{clearTimeout(ti);es=a;zf=1;Q.ya=Q.pi=0;vy=vp=0;if(a=='g')gn=q;if(a=='p'){pi=q;gn=PL[q].n;abrir(q,PL[q].b);mira_()}vivo(a=='p'?q:null);marca(gn);estado(a);ui()};
const ui=()=>{const cl=es=='u'?CI:GX[gn];caja.style.setProperty('--a',cl.a);caja.style.setProperty('--b',cl.b);$('u3u').classList.toggle('on',es=='u');$('u3g').classList.toggle('on',es=='g');$('pg3').classList.toggle('on',es=='g');$('ay3').style.opacity=es=='g'&&!uso?1:0;if(es=='p')uso=1;
 GB.forEach(b=>{b.style.opacity=es=='u'?1:0;b.style.visibility=es=='u'?'':'hidden'});PL.forEach(o=>{o.b.tabIndex=es=='g'&&o.n==gn?0:-1;o.b.style.pointerEvents=es!='u'&&o.n==gn?'':'none'});
 if(es=='g'){$('gn3').textContent=G[gn].n;$('gd3').textContent=DG[gn];$('ga3').disabled=!gn;$('gz3').disabled=gn==G.length-1;const i=PL[HOY].n==gn?HOY:G[gn].m.find(x=>RT.has(x)&&!FN[x])??G[gn].m[0];$('sg3').innerHTML=`<img alt="" src="iconos/mundos/${i}.webp"><span>${W_[i]?'Sigue donde ibas':'Empieza por aquí'}<b>${M[i].n}</b></span>${FLE}`;$('sg3').onclick=()=>pon('p',i)}};
/* avance, ruta y mundo actual */
const refresca=x=>{HOY=x.hoy;W_=x.hechas;RT=x.ruta;FN=x.fin;PL.forEach(o=>{const i=o.i,e=o.e,p=W_[i]/M[i].l.reduce((a,b)=>a+b);e.classList.toggle('hoy',i==HOY);e.classList.toggle('no',!RT.has(i));e.querySelector('i').hidden=!W_[i];e.querySelector('u').style.width=Math.max(8,p*100)+'%';e.querySelector('u').style.background=M[i].c;o.a=null;o.ru=RT.has(i)?1:.8;o.b.setAttribute('aria-label',M[i].n+(W_[i]?`, ${W_[i]} de ${M[i].l.reduce((a,b)=>a+b)} lecciones`:''))});ruta3();if(es=='g')ui()};
const OR=G.flatMap(g=>g.m),salta=s=>{const k=OR.indexOf(pi)+s;if(k>=0&&k<OR.length)pon('p',OR[k])},gal=s=>{const k=gn+s;if(k>=0&&k<G.length)pon('g',k)};
$('ga3').onclick=()=>gal(-1);$('gz3').onclick=()=>gal(1);$('to3').onclick=()=>pon('u');
addEventListener('keydown',e=>{if(!activa()||document.activeElement?.matches('input,textarea'))return;const L=$('lugar').classList.contains('ver');if(L&&es!='p')return;if(e.key=='ArrowRight')es=='p'?salta(1):es=='g'&&gal(1);if(e.key=='ArrowLeft')es=='p'?salta(-1):es=='g'&&gal(-1);if(e.key=='Escape'&&es=='g')pon('u')});
/* con la hoja abierta: deslizar o usar las flechas pasa al mundo de junto */
{const L=$('lugar');let x=null;L.addEventListener('pointerdown',e=>{x=es=='p'&&!e.target.closest('button')?[e.clientX,e.clientY]:null});L.addEventListener('pointerup',e=>{if(!x)return;const d=e.clientX-x[0];if(es=='p'&&Math.abs(d)>50&&Math.abs(d)>Math.abs(e.clientY-x[1])*1.4)salta(d<0?1:-1);x=null});L.addEventListener('pointercancel',()=>x=null);
const f=document.createElement('div');f.id='pas3';f.innerHTML=`<button class="rd3" aria-label="Mundo anterior">${FLI}</button><button class="rd3" aria-label="Mundo siguiente">${FLE}</button>`;L.append(f);f.firstChild.onclick=()=>salta(-1);f.lastChild.onclick=()=>salta(1)}
/* dedos */
const DE=new Map;let mov=0,pz=0,x0=0;const quita=()=>{if(!uso){uso=1;$('ay3').style.opacity=0}};
caja.addEventListener('pointerdown',e=>{if(e.target.closest('.u3 button'))return;clearTimeout(ti);DE.set(e.pointerId,[e.clientX,e.clientY]);if(DE.size==1){mov=0;x0=e.clientX}if(DE.size==2){const[a,b]=[...DE.values()];pz=Math.hypot(a[0]-b[0],a[1]-b[1]);mov=99}});
addEventListener('pointermove',e=>{const q=DE.get(e.pointerId);if(!q)return;const dx=e.clientX-q[0],dy=e.clientY-q[1];q[0]=e.clientX;q[1]=e.clientY;mov+=Math.abs(dx)+Math.abs(dy);if(DE.size==2){const[a,b]=[...DE.values()];zf=Math.max(.45,Math.min(2.2,pz/Math.hypot(a[0]-b[0],a[1]-b[1])));quita();return}if(mov>7){const f=es=='u'?.0022:.0062;vy=dx*f;vp=dy*f;Q.ya+=vy;Q.pi+=vp;if(es=='g')quita()}});
const suelta=e=>{if(!DE.has(e.pointerId))return;const dos=DE.size==2;DE.delete(e.pointerId);if(dos){const z=zf;zf=1;if(z>1.22)es=='p'?pon('g',gn):es=='g'&&pon('u');else if(z<.82)es=='u'?pon('g',cerca(GX.map((g,n)=>[g.s,n]))):es=='g'&&pon('p',cerca(G[gn].m.map(i=>[PL[i].s,i])))}};
const cerca=l=>l.filter(x=>x[0]).sort((a,b)=>Math.hypot(a[0][0]-W/2,a[0][1]-H/2)-Math.hypot(b[0][0]-W/2,b[0][1]-H/2))[0][1];
addEventListener('pointerup',suelta);addEventListener('pointercancel',suelta);caja.addEventListener('wheel',e=>{e.preventDefault();quita();if(caja.rt)return;caja.rt=setTimeout(()=>caja.rt=0,700);if(e.deltaY>0)es=='p'?pon('g',gn):es=='g'&&pon('u');else es=='u'?pon('g',gn):es=='g'&&pon('p',cerca(G[gn].m.map(i=>[PL[i].s,i])))},{passive:false});
$('g3p').addEventListener('click',e=>{const b=e.target.closest('.p3');if(b&&(mov<8||!e.detail)){const i=+b.dataset.i;pon('p',i)}});$('g3g').addEventListener('click',e=>{const b=e.target.closest('.b3');if(b&&(mov<8||!e.detail))pon('g',+b.dataset.g)});

/* cuadro a cuadro */
let an=0,qui=0;const pinta=t=>{if(!activa()||document.hidden){an=0;fuera=setTimeout(()=>requestAnimationFrame(pinta),160);return}if(!W||W!=caja.clientWidth)mide();if(es=='p'&&!$('lugar').classList.contains('ver'))pon('g',gn);const dt=Math.min(window.LENTO3||.05,(an?(t-an)/1000:.016)||.016);an=t;tie+=dt;len+=((dt>.026?1:0)-len)*.03;if(len>.7&&cal==1&&tie>3){cal=.55;mide()}if(arm<1)arm=Math.min(1,arm+dt/1.9);if(!calma)giro+=dt*(es=='p'?.018:.05);
 if(!DE.size){Q.ya+=vy;Q.pi+=vp;vy*=.94;vp*=.94;if(es!='g'){Q.ya*=.93;Q.pi*=.93}else if(t-qui>2600){Q.ya-=Math.sin(Q.ya)*dt*1.1;Q.pi-=Q.pi*dt*1.1}}else qui=t;Q.pi=Math.max(-.75,Math.min(.72,Q.pi));if(es=='u')Q.ya=Math.max(-.5,Math.min(.5,Q.ya));if(es=='p')Q.ya=Math.max(-.9,Math.min(.9,Q.ya));
 const m=meta(),f=calma?1:1-Math.exp(-dt*3.6),fd=calma?1:1-Math.exp(-dt*(m.d>C.d?4.4:3));C.x+=(m.p[0]-C.x)*f;C.y+=(m.p[1]-C.y)*f;C.z+=(m.p[2]-C.z)*f;C.d*=Math.pow(m.d*zf/C.d,fd);C.c+=(m.c-C.c)*f;const sy=1-Math.exp(-dt*14);C.ya+=(Q.ya-C.ya)*sy;C.pi+=(Q.pi-C.pi)*sy;
 const V=mu(rx(C.pi),ry(C.ya)),cy=H*C.c,pro=p=>{const q=ve(V,[p[0]-C.x,p[1]-C.y,p[2]-C.z]),z=C.d-q[2];return[W/2+q[0]*FO/z,cy-q[1]*FO/z,z]};
 if(ok){gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.uniform4f(U.v,FO*2/W,FO*2/H,FO*dp,Math.min(430,W*1.1)*dp);gl.uniform1f(U.o,1-2*C.c)}
 GX.map((g,n)=>{const c=pro(g.p);g.s=c;return[g,n,c]}).sort((a,b)=>b[2][2]-a[2][2]).forEach(([g,n,c])=>{const R=mu(V,mu(g.R,rz(giro))),q=ve(V,[g.p[0]-C.x,g.p[1]-C.y,g.p[2]-C.z]);const fu=1.4*FO/Math.max(.3,c[2]),fue=c[0]<-fu||c[0]>W+fu||c[1]<-fu||c[1]>H+fu;const me=es=='u'||n==gn?1:.16;g.f=(g.f??1)+(me-(g.f??1))*f;
  if(ok&&!fue){/* z de pantalla crece hacia adentro */gl.uniformMatrix3fv(U.m,false,[R[0],R[3],-R[6],R[1],R[4],-R[7],R[2],R[5],-R[8]]);gl.uniform3f(U.t,q[0],q[1],C.d-q[2]);gl.uniform3f(U.k,tie,arm,g.f);gl.bindBuffer(gl.ARRAY_BUFFER,g.bf);L.forEach((l,k)=>{gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,k==2?4:3,gl.FLOAT,false,40,k*12)});const cu=Math.round(NE*cal*(es=='u'?.6:1));gl.drawArrays(gl.POINTS,0,NN+9+cu);if(es!='u'&&n==gn&&arm>.8)gl.drawArrays(gl.POINTS,NN+9+NE,RU.length)}
  const mr=mu(g.R,rz(giro)),b=GB[n];if(es=='u')b.style.transform=`translate(${c[0]}px,${c[1]+H*.02}px)`;
  G[n].m.forEach(i=>{const o=PL[i],v=ve(mr,o.l),s=pro([v[0]+g.p[0],v[1]+g.p[1],v[2]+g.p[2]]),ta=.572*FO/s[2]*(o.ru||1),ba=es=='p'&&i==pi?420:200,ap=Math.max(0,Math.min(1,(arm-.45)*2.6-o.k*.12));o.s=s;const no=fue||s[2]<.2||s[0]<-ta||s[0]>W+ta||s[1]<-ta||s[1]>H+ta||(es=='p'&&i!=pi&&s[2]<C.d*.72)||ap<=0;const op=no?0:es=='p'&&i!=pi?.85:n==gn||es=='u'?1:0;o.o=(o.o??0)+(op-(o.o??0))*Math.min(1,dt*7);if(o.o<.02){if(o.v!==0){o.b.style.display='none';o.e.style.display='none';o.v=0}return}if(o.v!==1){o.b.style.display='';o.v=1}
   const fl=calma?0:Math.sin(tie*.9+i*1.7)*.012*FO/s[2];const zo=(es=='u'?1.12:1)*(.55+.45*ap);o.b.style.transform=`translate(${s[0].toFixed(1)}px,${(s[1]+fl).toFixed(1)}px) scale(${(ta*zo/ba).toFixed(4)})`;if(o.ba!=ba){o.ba=ba;o.b.style.width=o.b.style.height=ba+'px';o.b.style.margin=-ba/2+'px'}o.b.style.opacity=(o.o*ap).toFixed(2);o.b.style.zIndex=Math.max(1,Math.round(800-s[2]*50));
   const ve_=es=='g'&&n==gn&&arm>=1;o.e.style.display='';o.e.style.opacity=ve_?1:0;o.e.style.zIndex=850;if(ve_||o.e.dataset.v)o.e.style.transform=`translate(${Math.max(o.a??=o.e.offsetWidth/2,Math.min(W-o.a,s[0])).toFixed(1)}px,${(s[1]+fl+ta*.35).toFixed(1)}px)`;o.e.dataset.v=ve_?1:''})});
 requestAnimationFrame(pinta)};
/* cada vez que se despega: las estrellas se juntan y la nave entra a la galaxia donde vas */
const entra=()=>{trae3();es='u';estado('u');arm=calma?1:0;an=0;mide();const m=meta();Object.assign(C,{x:0,y:-.12,z:0,d:m.d*(calma?1:1.5),c:m.c,ya:0,pi:0});ui();clearTimeout(ti);ti=setTimeout(()=>pon('g',PL[HOY].n),calma?0:2300)};
requestAnimationFrame(pinta);
return{entra,refresca,universo:()=>pon('u'),get es(){return es},color:()=>es=='u'?CI.a:GX[gn].a,trae:trae3,cierra:()=>es=='p'&&pon('g',gn)}
};
