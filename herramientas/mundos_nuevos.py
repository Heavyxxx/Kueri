"""Galaxias 4 en adelante: dibuja sus planetas, los pone en index.html y registra sus niveles.  Uso: python3 mundos_nuevos.py
Un mundo aparece solo cuando sus tres paquetes existen en contenido/."""
import json,os,re,math
R=os.path.dirname(os.path.abspath(__file__))+'/../'
r_=lambda x,y,w,h,c,q=0,**k: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" fill="{c}"'+''.join(f' {a.replace("_","-")}="{b}"' for a,b in k.items())+'/>'
P=lambda d,c,**k: f'<path d="{d}" fill="{c}"'+''.join(f' {a.replace("_","-")}="{b}"' for a,b in k.items())+'/>'
l_=lambda d,c,w,**k: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'+''.join(f' {a.replace("_","-")}="{b}"' for a,b in k.items())+'/>'
c_=lambda x,y,r,c: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
an=lambda k,d,s: f'<g class="{k}" style="animation-delay:-{d}s">{s}</g>'
nube=lambda x,y,s,o=1: f'<g transform="translate({x} {y}) scale({s})" fill="#fff" opacity="{o}"><circle cx="-20" r="15"/><circle cy="-9" r="21"/><circle cx="23" r="16"/><rect x="-35" y="-2" width="74" height="18" rx="9"/></g>'
def planeta(id,cielo,borde,aro,escena):
  return f'''<svg aria-hidden="true" viewBox="16 72 480 368" style="animation-delay:-{len(id)*.7:.1f}s"><defs><linearGradient id="s{id}" x2="0" y2="1"><stop offset="0" stop-color="{cielo[0]}"/><stop offset="1" stop-color="{cielo[1]}"/></linearGradient><radialGradient id="r{id}"><stop offset="0" stop-color="{borde[0]}" stop-opacity="0"/><stop offset=".78" stop-color="{borde[0]}" stop-opacity=".08"/><stop offset=".93" stop-color="{borde[0]}" stop-opacity=".5"/><stop offset="1" stop-color="{borde[1]}"/></radialGradient></defs><g transform="rotate(-12 256 306)"><path d="M26 306A230 48 0 0 1 486 306" fill="none" stroke="{aro[0]}" stroke-width="10" stroke-linecap="round"/></g><circle cx="256" cy="256" r="176" fill="url(#s{id})"/><clipPath id="w{id}"><circle cx="256" cy="256" r="175"/></clipPath><g clip-path="url(#w{id})">{escena}</g><circle cx="256" cy="256" r="176" fill="url(#r{id})"/><path d="M122 196A150 150 0 0 1 214 112" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" opacity=".88"/><circle cx="108" cy="228" r="7" fill="#fff" opacity=".88"/><g transform="rotate(-12 256 306)"><path d="M26 306A230 48 0 0 0 486 306" fill="none" stroke="{aro[1]}" stroke-width="11" stroke-linecap="round"/></g></svg>'''
# Bases de datos: tres muebles de gavetas unidos entre sí, en un valle claro
def mueble(x,y,w,cs,h=34):
  n=len(cs);o=r_(x-6,y-10,w+12,12,'#6D5A3B',5)+r_(x,y,w,n*h+8,'#8A7350',4)+P(f'M{x+w*.72} {y}H{x+w}V{y+n*h+8}H{x+w*.72}Z','#755F3F')
  for i,c in enumerate(cs):
    yy=y+6+i*h;o+=r_(x+6,yy,w-12,h-5,c,5)+P(f'M{x+w*.72} {yy}H{x+w-11}Q{x+w-6} {yy} {x+w-6} {yy+5}V{yy+h-10}Q{x+w-6} {yy+h-5} {x+w-11} {yy+h-5}H{x+w*.72}Z','#000',opacity='.09')+r_(x+w/2-10,yy+h/2-6,20,6,'#fff',3,opacity='.92')
  return o
bases=(c_(352,150,24,'#FFCF6B')+an('a-des',0,nube(168,160,.62))+an('a-des',2,nube(330,196,.42,.8))
 +P('M40 372C110 372 112 268 176 268S246 372 312 372Z','#CBDCA0')+P('M230 372C300 372 304 252 372 252S446 372 512 372Z','#B9CF8C')
 +mueble(204,176,104,['#E58A5E','#F2B64C','#5DA9A0','#F6EBD2','#7F93CF'],36)
 +mueble(112,268,72,['#F6EBD2','#5DA9A0','#E58A5E'],30)+mueble(330,262,74,['#F2B64C','#7F93CF','#F6EBD2'],32)
 +l_('M148 252C150 214 176 204 196 204','#5F7A1F',5,stroke_dasharray='.1 11')+l_('M316 200C346 202 366 218 367 246','#5F7A1F',5,stroke_dasharray='.1 11')+c_(148,254,7,'#5F7A1F')+c_(367,248,7,'#5F7A1F')
 +an('a-lat',.4,'<g fill="none" stroke="#FFB020" stroke-width="9" stroke-linecap="round"><circle cx="256" cy="130" r="13"/><path d="M269 130H304M292 130V142M303 130V140"/></g>')
 +P('M60 372Q160 356 256 366T470 358V460H60Z','#93B565')+P('M50 402Q180 384 300 398T480 392V460H50Z','#6F9445')
 +''.join(P(f'M{x} {y}q-9 -16 0 -26q9 10 0 26Z','#4F7330') for x,y in[(96,392),(108,398),(420,386),(408,392)]))
# NoSQL: islas flotantes, cada una con una forma distinta de guardar
def isla(x,y,w,c='#C98A5A'): return P(f'M{x-w} {y}Q{x-w*.5} {y+w*.62} {x} {y+w*.95}Q{x+w*.5} {y+w*.62} {x+w} {y}Z',c)+P(f'M{x} {y+w*.95}Q{x+w*.5} {y+w*.62} {x+w} {y}H{x+w*.2}Z','#000',opacity='.1')+f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.2:.0f}" fill="#7FBF8E"/>'
hoja=lambda x,y,c: f'<g transform="translate({x} {y}) rotate(-6)">'+r_(-27,-66,54,68,'#fff',6)+P('M12 -66H21Q27 -66 27 -60V-52Z',c)+''.join(r_(-19,-54+i*13,w,6,c,3,opacity='.75') for i,w in enumerate((22,36,30,16)))+'</g>'
nosql=(an('a-des',1,nube(180,140,.55))+an('a-des',3,nube(356,330,.6,.85))+an('a-des',0,nube(120,340,.7,.8))+c_(150,196,17,'#FFC46B')
 +an('a-lat',0,isla(256,250,66)+hoja(236,246,'#D9713A')+hoja(276,252,'#4C93B0'))
 +an('a-lat',.8,isla(148,304,50,'#B97B52')+''.join(r_(118,266+i*13-8,26,10,'#5B6CC4',4)+r_(148,266+i*13-8,34,10,'#F2B64C',4) for i in range(3)))
 +an('a-lat',1.6,isla(364,206,52,'#B97B52')+l_('M338 178L364 146L392 176L364 196ZM364 146V196','#8A4B2C',4)+c_(338,178,11,'#D9713A')+c_(364,144,13,'#5B6CC4')+c_(392,176,11,'#46A38F')+c_(364,197,9,'#F2B64C'))
 +an('a-lat',2.2,isla(330,362,46)+r_(302,322,14,38,'#46A38F',4)+r_(320,304,14,56,'#5B6CC4',4)+r_(338,330,14,30,'#F2B64C',4)+r_(356,314,8,46,'#D9713A',4)))
# Tableros: una sala de mando con su pantalla sobre una loma, y dos pantallas chicas flotando
panta=lambda x,y,w,h,inner:r_(x-5,y-5,w+10,h+10,'#4C5488',12)+r_(x,y,w,h,'#FFFFFF',8)+inner
tableros=(an('a-des',0,nube(160,146,.55))+an('a-des',2,nube(362,232,.5,.85))+c_(352,142,18,'#FFCF6B')
 +P('M40 372C116 372 118 282 184 282S250 372 320 372Z','#C6CFF0')+P('M226 372C300 372 302 268 372 268S446 372 512 372Z','#B2BDE8')
 +r_(246,308,20,52,'#6B73AB')+r_(214,352,84,12,'#4C5488',6)
 +panta(168,176,176,124,r_(168,176,176,22,'#E9ECFA',8)+c_(182,187,4,'#E5688A')+c_(195,187,4,'#F2B64C')+c_(208,187,4,'#5DA9A0')
  +''.join(r_(180+i*17,286-a,11,a,c,3) for i,(a,c) in enumerate([(28,'#C9D0F0'),(44,'#C9D0F0'),(36,'#C9D0F0'),(66,'#E8743B')]))
  +l_('M260 262L280 244L298 252L330 218','#3E8F88',6)+c_(330,218,7,'#3E8F88')+r_(260,276,70,8,'#E3E7F7',4)+r_(260,276,46,8,'#5B6CC4',4))
 +an('a-lat',.6,panta(104,232,52,44,l_('M112 262A18 18 0 0 1 148 262','#E3E7F7',7)+l_('M112 262A18 18 0 0 1 137 245','#46A38F',7)+c_(130,262,4,'#4C5488')))
 +an('a-lat',1.4,panta(356,298,50,40,''.join(r_(363,306+i*9,w,5,c,2.5) for i,(w,c) in enumerate([(36,'#E8743B'),(26,'#9DA8DE'),(18,'#C9D0F0')]))))
 +P('M60 374Q160 356 256 366T470 358V460H60Z','#8FA0DA')+P('M50 404Q180 386 300 400T480 394V460H50Z','#6E80C6')
 +''.join(P(f'M{x} {y}l9 -24l9 24Z',c) for x,y,c in[(96,388,'#4F9C86'),(110,394,'#3F8571'),(396,384,'#4F9C86'),(412,390,'#3F8571')]))
# Conseguir datos: una antena que recibe paquetes de todos lados
caja=lambda x,y,s,c,a=0:f'<g transform="translate({x} {y}) rotate({a}) scale({s})">'+r_(-15,-12,30,24,c,4)+P('M3 -12H11Q15 -12 15 -8V8Q15 12 11 12H3Z','#000',opacity='.1')+r_(-3,-12,6,24,'#fff',0,opacity='.75')+'</g>'
conseguir=(an('a-des',0,nube(172,150,.55))+an('a-des',2,nube(352,176,.45,.85))+c_(330,132,16,'#FFCF6B')
 +P('M40 372C112 372 116 292 180 292S248 372 312 372Z','#A8D9CB')+P('M226 372C300 372 304 276 376 276S450 372 516 372Z','#8FCBBB')
 +P('M226 372L246 292H270L290 372Z','#6C7A94')+P('M258 292H270L290 372H262Z','#56637C')+l_('M234 342H282M240 318H276','#8E9BB3',5)+r_(212,364,92,10,'#56637C',5)
 +'<g transform="rotate(-34 258 262)">'+P('M176 236A82 82 0 0 0 340 236Z','#F4F8FB')+P('M258 236V318A82 82 0 0 0 340 236Z','#D2DEE8')+'<ellipse cx="258" cy="236" rx="82" ry="17" fill="#B9CAD8"/><ellipse cx="258" cy="237" rx="66" ry="11.500" fill="#93A9BC"/>'+l_('M258 238V190','#6C7A94',6)+c_(258,184,10,'#F08A4B')+'</g>'
 +an('a-par',0,l_('M196 176A34 34 0 0 1 226 158','#F08A4B',6))+an('a-par',.5,l_('M178 160A60 60 0 0 1 220 134','#F2B64C',6))
 +an('a-lat',.2,caja(128,232,1,'#5B8FD0',-12))+an('a-lat',.9,caja(156,284,.78,'#F2B64C',10))+an('a-lat',1.6,caja(368,232,.95,'#E5688A',12))+an('a-lat',2.2,caja(338,282,.72,'#46A38F',-8))
 +P('M60 374Q160 358 256 366T470 360V460H60Z','#5FAE98')+P('M50 404Q180 386 300 400T480 394V460H50Z','#3F917C')
 +''.join(P(f'M{x} {y}q-9 -16 0 -26q9 10 0 26Z','#2C7463') for x,y in[(96,394),(110,400),(410,388),(424,394)]))
# Algoritmos: un camino que se divide entre engranes hasta la meta
def eng(x,y,r,c,c2,n=10):
  return f'<g transform="translate({x} {y})">'+''.join(f'<rect x="{-r*.17:.1f}" y="{-r*1.22:.1f}" width="{r*.34:.1f}" height="{r*.4:.1f}" rx="{r*.07:.1f}" fill="{c}" transform="rotate({360/n*i:.0f})"/>' for i in range(n))+c_(0,0,r,c)+c_(0,0,round(r*.62,1),c2)+c_(0,0,round(r*.24,1),'#fff')+'</g>'
algoritmos=(an('a-des',1,nube(180,140,.5))+an('a-des',3,nube(352,206,.42,.85))+c_(158,190,15,'#FFCF6B')
 +an('a-lat',0,eng(330,176,34,'#F2B64C','#FFE3A6'))+an('a-lat',1.2,eng(382,226,22,'#7F93CF','#D6DEF7',8))+an('a-lat',2,eng(140,262,26,'#5DA9A0','#C9E8E3',9))
 +P('M40 374C130 374 140 246 226 246S322 374 410 374Z','#E9B9C3')+P('M196 374C280 374 290 288 366 288S440 374 512 374Z','#DDA0AE')
 +l_('M232 392V352','#FFF6EC',15)+l_('M232 352Q232 330 196 326Q174 322 174 300','#FFF6EC',12)+l_('M232 352Q232 326 270 320Q306 314 302 284','#FFF6EC',12)+l_('M270 320Q246 304 246 270V232','#FFF6EC',11)
 +l_('M232 386V352Q232 328 268 320Q246 304 246 270V236','#C8506E',4,stroke_dasharray='.1 10')
 +''.join(c_(x,y,9,c)+c_(x,y,4,'#fff') for x,y,c in[(232,352,'#9C3F57'),(270,320,'#9C3F57'),(174,298,'#B98A95'),(302,282,'#B98A95')])
 +l_('M246 232V168','#7A5A48',6)+an('a-lat',.5,P('M249 168H298L286 184L298 200H249Z','#F08A4B')+P('M249 184H292L298 200H249Z','#D9713A'))
 +P('M60 384Q160 366 256 376T470 368V460H60Z','#B5607A')+P('M50 410Q180 392 300 406T480 400V460H50Z','#964860')
 +''.join(P(f'M{x} {y}l9 -24l9 24Z',c) for x,y,c in[(100,396,'#3F8571'),(114,402,'#4F9C86'),(392,390,'#4F9C86'),(408,396,'#3F8571')]))
# Causas y experimentos: dos matraces iguales, uno con el cambio, y la moneda que decide
def mata(x,y,c,c2,b): return P(f'M{x-15} {y-92}H{x+15}V{y-54}L{x+46} {y-8}Q{x+50} {y} {x+40} {y}H{x-40}Q{x-50} {y} {x-46} {y-8}L{x-15} {y-54}Z','#FFFFFF',opacity='.88')+P(f'M{x-29} {y-34}H{x+29}L{x+44} {y-9}Q{x+47} {y-4} {x+39} {y-4}H{x-39}Q{x-47} {y-4} {x-44} {y-9}Z',c)+P(f'M{x+4} {y-34}H{x+29}L{x+44} {y-9}Q{x+47} {y-4} {x+39} {y-4}H{x+12}Z',c2)+r_(x-19,y-100,38,10,'#9D86BE',5)+l_(f'M{x-8} {y-84}V{y-60}','#E6DCF2',4)+''.join(c_(x+a,y-h,r,b) for a,h,r in((-12,18,4.5),(8,24,3.5),(18,12,3)))
causas=(an('a-des',0,nube(150,158,.55))+an('a-des',2,nube(368,186,.5,.85))+c_(346,138,16,'#FFCF6B')
 +P('M40 374C116 374 116 278 184 278S250 374 318 374Z','#D9CBEA')+P('M216 374C292 374 300 268 374 268S448 374 512 374Z','#C6B3DE')
 +an('a-lat',.3,f'<g transform="translate(256 150)">'+c_(0,0,30,'#E09A1E')+c_(-3,-2,27,'#F8C557')+c_(-3,-2,19,'#F2B233')+l_('M-9 -2H3M-3 -8V4','#FFF3CF',5)+'</g>')
 +l_('M232 178Q196 190 184 226','#7A4A9C',5,stroke_dasharray='.1 11')+l_('M280 178Q316 190 328 226','#7A4A9C',5,stroke_dasharray='.1 11')
 +r_(116,350,280,14,'#7D5C45',6)+r_(136,362,14,40,'#6A4C38')+r_(362,362,14,40,'#6A4C38')+mata(184,350,'#BFD4EE','#A9C2E2','#FFFFFF')+mata(328,350,'#F0906A','#E07A52','#FFE0D2')
 +P('M60 384Q160 366 256 376T470 368V460H60Z','#8E6BB4')+P('M50 410Q180 392 300 406T480 400V460H50Z','#6E4A96')
 +''.join(P(f'M{x} {y}q-9 -16 0 -26q9 10 0 26Z','#3F8571') for x,y in[(98,398),(112,404),(408,394),(422,400)]))
# Series de tiempo: un reloj de sol en lo alto y una línea que sube y baja
series=(an('a-des',1,nube(170,146,.55))+an('a-des',3,nube(364,214,.45,.85))+an('a-lat',.2,c_(330,152,24,'#FFCF6B')+''.join(l_(f'M{330+33*math.cos(a):.1f} {152+33*math.sin(a):.1f}L{330+42*math.cos(a):.1f} {152+42*math.sin(a):.1f}','#FFCF6B',5) for a in [k*math.pi/4 for k in range(8)]))
 +P('M40 374C96 374 98 306 144 306S192 330 226 298S280 226 318 250S380 296 412 262S470 240 512 236V460H40Z','#BFDCEE')
 +l_('M66 350C104 350 108 306 146 306S192 330 226 298S280 226 318 250S378 296 412 262','#2A78A8',8)+''.join(c_(x,y,10,'#fff')+c_(x,y,6.5,c) for x,y,c in[(146,306,'#E8743B'),(226,298,'#2A78A8'),(306,244,'#E8743B'),(384,281,'#2A78A8')])
 +''.join(r_(x,y,12,390-y,c,4,opacity='.55') for x,y,c in[(140,326,'#8DBCD8'),(220,318,'#8DBCD8'),(300,266,'#8DBCD8'),(378,302,'#8DBCD8')])
 +an('a-lat',1,f'<g transform="translate(196 214)">'+c_(0,0,40,'#1F5F88')+c_(0,0,33,'#FFFFFF')+''.join(c_(round(26*math.cos(k*math.pi/2),1),round(26*math.sin(k*math.pi/2),1),2.8,'#8DBCD8') for k in range(4))+l_('M0 0V-19M0 0L13 8','#1F5F88',5)+c_(0,0,4.5,'#E8743B')+'</g>')
 +P('M60 378Q160 360 256 370T470 362V460H60Z','#5FA0C6')+P('M50 406Q180 388 300 402T480 396V460H50Z','#33789F')
 +''.join(P(f'M{x} {y}l9 -24l9 24Z',c) for x,y,c in[(96,392,'#4F9C86'),(110,398,'#3F8571'),(396,388,'#4F9C86'),(412,394,'#3F8571')]))
# Optimización: tres cerros y una bandera en el más alto, con un camino que sube
optimo=(an('a-des',0,nube(160,160,.55))+an('a-des',2,nube(372,240,.45,.85))+c_(352,146,20,'#FFCF6B')
 +P('M30 380L128 268L214 380Z','#E3C48E')+P('M128 268L160 310L132 304L112 316L100 300Z','#FFF8EC')+P('M296 380L392 256L486 380Z','#D9B474')+P('M392 256L424 298L396 292L374 304L362 294Z','#FFF8EC')
 +P('M128 384L256 160L384 384Z','#C98F3E')+P('M256 160L384 384H256Z','#B57A2A')+P('M256 160L292 223L268 214L254 228L238 214L220 223Z','#FFF8EC')
 +l_('M196 380Q262 352 214 330T268 296T236 262T262 214','#FFF3D6',8,stroke_dasharray='.1 14')+''.join(c_(x,y,8.5,'#fff')+c_(x,y,5,c) for x,y,c in[(197,378,'#3F8571'),(266,297,'#E8743B'),(238,263,'#3F8571')])
 +l_('M256 162V112','#6B4A2C',6)+an('a-lat',.4,P('M259 112H308L296 127L308 142H259Z','#E8743B')+P('M259 127H303L308 142H259Z','#CF5E28'))
 +P('M60 382Q160 364 256 374T470 366V460H60Z','#8FB06A')+P('M50 408Q180 390 300 404T480 398V460H50Z','#6C914B')
 +''.join(P(f'M{x} {y}l9 -24l9 24Z',c) for x,y,c in[(94,396,'#4F7F3F'),(108,402,'#3F6B32'),(398,390,'#4F7F3F'),(414,396,'#3F6B32')]))
# Modelos en producción: una pequeña planta con banda, foco verde y engrane
fabri=(an('a-des',0,nube(150,168,.5))+an('a-des',1.4,nube(330,128,.55))+an('a-des',2.6,nube(378,190,.42,.85))+c_(176,136,17,'#FFCF6B')
 +P('M40 374C116 374 118 294 184 294S250 374 318 374Z','#BFDEC8')+P('M220 374C296 374 302 280 374 280S448 374 512 374Z','#A6CFB2')
 +r_(296,196,22,80,'#E9DDC6',3)+r_(296,206,22,9,'#E8743B')+r_(330,212,20,64,'#E9DDC6',3)+r_(330,222,20,8,'#E8743B')
 +P('M150 268L190 240V268L230 240V268L270 240V268H366V346H150Z','#FBF4E6')+P('M286 268H366V346H286Z','#E9DDC6')+P('M146 262L190 230V268H146ZM190 262L230 230V268H190ZM230 262L270 230V268H230Z','#3F7F58')
 +''.join(r_(x,284,24,22,'#A9D8E8',4) for x in(166,204,242))+r_(300,290,46,56,'#3F7F58',5)+r_(306,297,34,20,'#BFE6EE',3)
 +an('a-lat',.3,eng(222,196,24,'#F2B64C','#FFE3A6',9))
 +r_(112,350,288,16,'#4B5A56',8)+''.join(c_(x,358,5,'#A9B8B2') for x in range(126,396,24))+''.join(an('a-lat',i*.5,r_(x,326,26,24,c,5)+l_(f'M{x+7} 338l5 5l8 -9','#fff',3.5)) for i,(x,c) in enumerate([(124,'#E8743B'),(168,'#5B8FD0'),(352,'#3FA36B')]))
 +c_(386,322,0,'#fff')+P('M60 384Q160 368 256 378T470 370V460H60Z','#5F9F74')+P('M50 410Q180 394 300 406T480 400V460H50Z','#3F7F58')
 +''.join(P(f'M{x} {y}q-9 -16 0 -26q9 10 0 26Z','#2C6343') for x,y in[(96,400),(110,406),(404,396),(418,402)]))
# Mapas: un plano doblado sobre la loma con su marca y una brújula
marca=lambda x,y,s,c,c2:f'<g transform="translate({x} {y}) scale({s})">'+P('M0 0C-26 -32 -25 -62 0 -62S26 -32 0 0Z',c)+P('M0 0C26 -32 25 -62 0 -62Z',c2)+c_(0,-39,10,'#fff')+'</g>'
mapas=(an('a-des',0,nube(158,152,.55))+an('a-des',2,nube(366,170,.45,.85))+c_(340,130,16,'#FFCF6B')
 +P('M40 374C116 374 118 288 184 288S250 374 318 374Z','#EFC6C6')+P('M220 374C296 374 302 276 374 276S448 374 512 374Z','#E3AFB2')
 +P('M124 238L196 214V346L124 368Z','#FBF4E2')+P('M196 214L268 238V368L196 346Z','#EFE4CB')+P('M268 238L340 214V346L268 368Z','#FBF4E2')+P('M340 214L402 234V362L340 346Z','#EFE4CB')
 +P('M124 300Q160 276 196 288V346L124 368Z','#BFDDA8')+P('M196 288Q236 300 268 280V368L196 346Z','#A9CC92')+P('M268 280Q306 256 340 262V346L268 368Z','#BFDDA8')+P('M340 262Q376 268 402 254V362L340 346Z','#A9CC92')
 +l_('M150 226Q170 262 196 254T268 262T340 238T400 250','#8CC7DC',9)+l_('M140 344Q190 304 226 322T300 306T372 276','#D9694A',5,stroke_dasharray='.1 11')
 +an('a-lat',.2,marca(300,312,1.25,'#C23B4E','#A02C3E'))+an('a-lat',.9,marca(160,330,.7,'#E8A23B','#CF8622'))+an('a-lat',1.6,marca(374,278,.62,'#5B6CC4','#4655A8'))
 +an('a-lat',1.2,f'<g transform="translate(214 176)">'+c_(0,0,34,'#8A4A56')+c_(0,0,27,'#FFFFFF')+P('M-6 0L0 -21L6 0Z','#C23B4E')+P('M-6 0L0 21L6 0Z','#C9D0DE')+c_(0,0,4,'#8A4A56')+'</g>')
 +P('M60 384Q160 366 256 376T470 368V460H60Z','#C0707C')+P('M50 410Q180 392 300 406T480 400V460H50Z','#9C4A59')
 +''.join(P(f'M{x} {y}l9 -24l9 24Z',c) for x,y,c in[(94,396,'#4F9C86'),(108,402,'#3F8571'),(400,392,'#4F9C86'),(416,398,'#3F8571')]))
# Textos: una máquina de escribir de la que salen palabras
glob=lambda x,y,s,c,ls,k=1: f'<g transform="translate({x} {y}) scale({s})">'+r_(-46,-34,92,54,c,18)+P(f'M{-18*k} 18L{-26*k} 38L{4*k} 18Z',c)+''.join(r_(-30,-20+i*14,w,7,'#fff',3.5,opacity='.92') for i,w in enumerate(ls))+'</g>'
textos=(c_(362,150,20,'#FFCF6B')+an('a-des',0,nube(150,170,.5))+an('a-des',2,nube(372,214,.4,.8))
 +P('M40 372C116 372 118 290 184 290S250 372 318 372Z','#C9CDEE')+P('M220 372C296 372 302 280 374 280S448 372 512 372Z','#B4B9E4')
 +r_(196,146,120,130,'#FFFFFF',5)+r_(284,146,32,130,'#000',5,opacity='.05')+''.join(r_(212,164+i*17,w,7,c,3.5) for i,(w,c) in enumerate([(62,'#4A4FA3'),(88,'#C9CDEE'),(74,'#C9CDEE'),(84,'#F2A24C'),(50,'#C9CDEE')]))
 +r_(164,250,184,20,'#363B84',10)+c_(160,260,13,'#F2B64C')+c_(352,260,13,'#F2B64C')+P('M180 268H332L352 300H160Z','#5A60B8')+P('M150 298H362L384 356Q386 366 376 366H136Q126 366 128 356Z','#6D73CB')+P('M286 298H362L384 356Q386 366 376 366H296Z','#000',opacity='.08')
 +''.join(c_(x,y,8.5,'#FFFFFF')+c_(x,y,5,c) for y,xs in((312,range(176,346,24)),(330,range(166,356,26))) for x,c in((x,'#E7E8F7') for x in xs))+r_(196,344,120,11,'#FFFFFF',5.5)
 +an('a-lat',.2,glob(140,212,.8,'#E58A5E',(44,58,30)))+an('a-lat',1.1,glob(382,196,.72,'#3FA08C',(58,36,48),-1))
 +P('M60 384Q160 366 256 376T470 368V460H60Z','#7D83CF')+P('M50 410Q180 392 300 406T480 400V460H50Z','#565CAF')+''.join(P(f'M{x} {y}q-9 -16 0 -26q9 10 0 26Z','#3A3F8C') for x,y in[(96,398),(110,404),(408,394),(422,400)]))
# Industrias: una ciudad donde cada edificio es un oficio distinto
def edif(x,y,w,h,c,v,nv,nh):
  a=w/(nv+.6);return r_(x,y,w,h,c,3)+P(f'M{x+w*.7} {y}H{x+w-3}Q{x+w} {y} {x+w} {y+3}V{y+h}H{x+w*.7}Z','#000',opacity='.08')+''.join(r_(round(x+a*.45+i*a,1),y+12+j*19,round(a*.62,1),10,v,2) for i in range(nv) for j in range(nh))
indus=(c_(150,150,20,'#FFCF6B')+an('a-des',0,nube(330,142,.55))+an('a-des',2,nube(196,190,.42,.8))
 +P('M40 372C116 372 118 284 184 284S250 372 318 372Z','#F0C9AE')+P('M220 372C296 372 302 272 374 272S448 372 512 372Z','#E6B391')
 +edif(214,196,56,176,'#7F93CF','#EEF2FF',3,8)+r_(238,176,8,22,'#5F73B4',3)+edif(276,238,52,134,'#FFFFFF','#CFE4F2',3,5)+r_(292,218,20,20,'#FFFFFF',4)+P('M300 222h4v4h4v4h-4v4h-4v-4h-4v-4h4Z','#D9534F')
 +P('M112 372V292L140 274V292L168 274V292L196 274V372Z','#C2683F')+P('M168 292L196 274V372H168Z','#000',opacity='.09')+r_(120,238,14,56,'#9A4A28',2)+an('a-des',1,'<g fill="#fff" opacity=".85"><circle cx="128" cy="226" r="9"/><circle cx="140" cy="214" r="12"/><circle cx="156" cy="204" r="8"/></g>')+''.join(r_(x,312,16,14,'#FFE3A6',2) for x in(122,148,174))
 +''.join(r_(x,264,26,108,c,2)+f'<ellipse cx="{x+13}" cy="264" rx="13" ry="7" fill="{c2}"/>'+r_(x+17,266,9,106,'#000',opacity='.07') for x,c,c2 in((336,'#EAD9B8','#F8EED6'),(364,'#E3CDA4','#F4E6C8')))
 +r_(222,320,76,52,'#FBF0DC',3)+''.join(P(f'M{218+i*14} 306h14v16q-7 9 -14 0Z',c) for i,c in enumerate(('#46A38F','#fff')*3))+r_(230,338,26,20,'#A9D8E6',3)+r_(268,334,20,38,'#46A38F',3)
 +P('M60 384Q160 364 256 374T470 366V460H60Z','#B9683E')+P('M50 408Q180 390 300 404T480 398V460H50Z','#94481F')+''.join(c_(x,y,r,c) for x,y,r,c in[(98,384,15,'#5E9A6A'),(116,390,11,'#4B8557'),(404,382,14,'#5E9A6A'),(420,390,10,'#4B8557')]))
# Equipo: cuatro remando juntos la misma canoa
rema=lambda x,c,p: r_(x-3,268,34,4,'#000',opacity='0')+l_(f'M{x+4} 286L{x-22} 340','#B98A4C',6)+P(f'M{x-20} 332l-12 24q-3 8 5 8q6 0 9 -7l8 -21Z','#F2B64C')+P(f'M{x-15} 318Q{x-17} 268 {x} 268Q{x+18} 268 {x+16} 318Z',c)+l_(f'M{x+2} 284Q{x-8} 298 {x-9} 306',c,10)+c_(x+1,250,14,p)+P(f'M{x-13} 249Q{x-12} 234 {x+1} 235T{x+15} 249Q{x+1} 241 {x-13} 249Z',{'#D9694A':'#4A3728','#5B6CC4':'#2F2620','#F2B64C':'#8A5A3C'}.get(c,'#2F2620'))
equi=(c_(346,154,22,'#FFCF6B')+an('a-des',0,nube(172,160,.58))+an('a-des',2,nube(352,212,.42,.8))
 +P('M40 330C110 330 118 220 184 220S252 330 322 330Z','#A9D3CB')+P('M216 330C292 330 300 236 374 236S448 330 512 330Z','#8EC2B8')+''.join(P(f'M{x} {y}l12 -34l12 34Z',c) for x,y,c in[(96,322,'#4F9C86'),(116,326,'#3F8571'),(384,320,'#4F9C86'),(402,326,'#3F8571')])
 +P('M40 322Q150 314 256 320T480 318V460H40Z','#8CD0DE')+an('a-lat',.3,''.join(rema(x,c,p) for x,c,p in((182,'#D9694A','#E8B892'),(232,'#5B6CC4','#C98F68'),(282,'#F2B64C','#F0C8A4'),(332,'#8C4F8E','#B57B56')))
 +P('M118 306Q256 326 394 306Q392 356 340 360H172Q122 356 118 306Z','#A5562C')+P('M118 306Q256 326 394 306L392 318Q256 338 120 318Z','#C97A48')+P('M172 360Q256 350 340 360Z','#000',opacity='.1')+l_('M150 338Q256 352 362 338','#F6E2C6',4))
 +P('M40 362Q90 354 140 362T240 362T340 362T480 360V460H40Z','#5DB2C4')+P('M40 390Q100 380 160 390T280 390T400 390T480 388V460H40Z','#3C93A8')+''.join(l_(f'M{x} {y}q12 -6 24 0','#fff',4,opacity='.7') for x,y in[(110,380),(196,402),(300,378),(366,404)]))
# Carrera: un sendero que sube a la cumbre con señales en el camino
senal=lambda x,y: r_(x-4,y-74,8,76,'#8A5A3C',3)+P(f'M{x-32} {y-72}h52l12 10l-12 10h-52Z','#E8743B')+P(f'M{x+34} {y-46}h-50l-12 10l12 10h50Z','#46A38F')+l_(f'M{x-22} {y-62}h30M{x-6} {y-36}h28','#fff',4)
chico=lambda e,k=.88:f'<g transform="translate({256-256*k:.1f} {424-424*k:.1f}) scale({k})">{e}</g>'
carre=chico(c_(150,164,20,'#FFCF6B')+an('a-des',0,nube(196,146,.5))+an('a-des',2,nube(368,232,.45,.85))
 +P('M40 380C110 380 110 290 170 290S240 380 300 380Z','#E5C3DD')+P('M150 384L286 150Q296 136 306 150L450 384Z','#C99BC0')+P('M300 142Q303 144 306 150L450 384H330Q356 300 300 142Z','#B07FA7')+P('M286 150Q296 136 306 150L334 196L314 186L300 204L284 188L262 192Z','#FFFFFF')
 +l_('M236 392Q214 352 268 340T322 304T276 266T300 226T296 190','#FBF0DC',13)+l_('M236 392Q214 352 268 340T322 304T276 266T300 226T296 190','#E3C9A2',4,stroke_dasharray='.1 12')
 +l_('M296 146V96','#7A4A6E',6)+an('a-lat',.3,P('M298 96Q316 88 330 98T358 96V122Q344 130 330 122T298 124Z','#E8743B'))
 +''.join(P(f'M{x} {y}l12 -36l12 36Z',c)+P(f'M{x+12} {y-36}l12 36h-12Z','#000',opacity='.1') for x,y,c in[(364,372,'#5E9A6A'),(386,378,'#4B8557'),(344,380,'#4B8557')])
 +P('M60 386Q160 366 256 378T470 370V460H60Z','#A8669A')+P('M50 410Q180 392 300 406T480 400V460H50Z','#7E3F72')+senal(160,392)
 +''.join(P(f'M{x} {y}q-9 -16 0 -26q9 10 0 26Z','#5A2A52') for x,y in[(106,400),(118,406),(398,396),(412,402)]))
# Proyectos: una grúa coloca la última pieza de una casa
proye=chico(c_(376,196,18,'#FFCF6B')+an('a-des',0,nube(166,196,.5))+an('a-des',2,nube(346,250,.38,.8))
 +P('M40 376C116 376 118 296 184 296S250 376 318 376Z','#CFE0B4')+P('M220 376C296 376 302 286 374 286S448 376 512 376Z','#BBD298')
 +''.join(l_(d,'#D98A2B',6) for d in('M130 376V132','M156 376V132'))+l_(' '.join(f'M{130 if i%2 else 156} {136+i*24}L{156 if i%2 else 130} {160+i*24}' for i in range(10)),'#E8A648',4)+r_(124,116,38,30,'#E8743B',5)+r_(130,122,16,12,'#D7EEF6',3)+l_('M100 116H352M143 92L100 116M143 92L352 114M143 92V116','#D98A2B',6)+r_(88,112,24,24,'#7C6A4C',4)
 +l_('M306 118V158','#5B4A36',4)+an('a-lat',.2,P('M250 210L306 164L362 210Z','#C2563A')+P('M306 164L362 210H306Z','#000',opacity='.1')+l_('M276 188L306 156L336 188','#5B4A36',3))
 +r_(234,262,144,112,'#FBF0DC',4)+P('M338 262H374Q378 262 378 266V374H338Z','#000',opacity='.07')+r_(228,250,156,14,'#E3C9A2',4)+r_(250,284,34,30,'#A9D8E6',4)+l_('M267 284V314M250 299H284','#fff',4)+r_(300,304,34,70,'#46A38F',5)+c_(326,342,3.5,'#FFE3A6')+r_(346,284,22,30,'#A9D8E6',4)
 +''.join(r_(x,y,32,16,c,3) for x,y,c in[(176,358,'#C2683F'),(196,358,'#D98458'),(186,341,'#C97A48')])
 +P('M60 386Q160 366 256 376T470 368V460H60Z','#8DB267')+P('M50 410Q180 392 300 406T480 400V460H50Z','#5F8A3C')+''.join(P(f'M{x} {y}q-9 -16 0 -26q9 10 0 26Z','#41662A') for x,y in[(98,398),(112,404),(404,394),(418,400)]))
# posiciones: x, y, ancho del planeta; x, y del nombre (en 390 de ancho)
LUG=[(66,4,278,205,176),(-16,262,244,106,450),(150,404,252,276,600),(-20,560,244,102,750),(152,724,244,274,914)]
LUG2=[(66,4,290,140,176),(4,300,290,149,430)]   # con dos mundos caben más grandes
GAL=[dict(n='Datos a fondo',g=6,cielo='#FBF7E8',au=['#F6E3B0','#DCEBB4','#FBD9C2','#CDE6DA','#E3DCF5'],es='#D8B46A',mundos=[
 dict(i=15,n='Bases de datos',c='#5F7A1F',r='SQL',t='Diseña dónde y cómo se guardan los datos para que no fallen.',id='bases',pre='bd',nom=['Bases básicas','Bases intermedias','Bases avanzadas'],pide='sql-basico',tema=['talavera','panal','hacienda'],
  svg=planeta('bas',['#FCFDF0','#E2EDBE'],['#A9BF62','#5F7A1F'],['#E6EFC4','#F0A63C'],bases)),
 dict(i=16,n='NoSQL',c='#A2491B',r='Bases de datos',t='Documentos, claves, grafos y otras formas de guardar datos.',id='nosql',pre='nos',nom=['NoSQL básico','NoSQL intermedio','NoSQL avanzado'],pide='bases-basico',tema=['bazar','trajinera','archipielago'],
  svg=planeta('nos',['#FFF9F0','#FBDDC2'],['#E3A574','#B4602C'],['#FBE3CD','#5BA7C4'],nosql)),
 dict(i=17,n='Tableros',c='#4650A0',r='Visualización',t='Convierte datos en una pantalla que ayuda a decidir.',id='tableros',pre='tab',nom=['Tableros básicos','Tableros intermedios','Tableros avanzados'],pide='sql-basico',tema=['reloj','invernadero','planetario'],
  svg=planeta('tab',['#F8F9FF','#DDE3FA'],['#97A4E0','#4F5CB0'],['#DCE2FA','#F08A4B'],tableros)),
 dict(i=18,n='Conseguir datos',c='#0F7466',r='Python',t='Encuentra, pide y junta los datos que nadie te ha dado.',id='conseguir',pre='con',nom=['Conseguir datos básico','Conseguir datos intermedio','Conseguir datos avanzado'],pide='python-basico',tema=['muelle','correo','mina'],
  svg=planeta('con',['#F6FFFC','#CFEEE6'],['#6FC2AF','#1E8272'],['#D3F1EA','#F2B64C'],conseguir)),
 dict(i=19,n='Algoritmos',c='#9C3F57',r='Python',t='Resuelve problemas paso a paso y prepárate para entrevistas.',id='algoritmos',pre='alg',nom=['Algoritmos básicos','Algoritmos intermedios','Algoritmos avanzados'],pide='python-basico',tema=['laberinto','ajedrez','telar'],
  svg=planeta('alg',['#FFFAFB','#F9DCE3'],['#DE93A6','#A84A64'],['#FBE1E7','#5DA9A0'],algoritmos))]),
 dict(n='Especialidades',g=7,cielo='#FDF4EE',au=['#E2D3F2','#C9E2F2','#FBE0B4','#CFE8D3','#F8D3D3'],es='#D9A07A',mundos=[
 dict(i=20,n='Experimentos',c='#73439A',r='Estadística',t='Descubre qué causa qué, con pruebas y sin engañarte.',id='causas',pre='cau',nom=['Experimentos básico','Experimentos intermedio','Experimentos avanzado'],pide='estadistica-basico',tema=['balanza','gemelos','cauces'],
  svg=planeta('cau',['#FDFAFF','#E7DBF3'],['#B797D6','#7A4FA2'],['#E8DCF4','#F2B64C'],causas)),
 dict(i=21,n='Series de tiempo',dx=-15,c='#1D6590',r='Python',t='Entiende lo que pasó día a día y pronostica lo que sigue.',id='series',pre='ser',nom=['Series de tiempo básico','Series de tiempo intermedio','Series de tiempo avanzado'],pide='python-basico',tema=['carrusel','estaciones','mareas'],
  svg=planeta('ser',['#F7FCFF','#D3E8F5'],['#7FB5D6','#2A78A8'],['#D6EAF6','#F08A4B'],series)),
 dict(i=22,n='Optimización',c='#8A5A12',r='Python',t='Encuentra la mejor decisión con lo que tienes.',id='optimizacion',pre='opt',nom=['Optimización básica','Optimización intermedia','Optimización avanzada'],pide='python-basico',tema=['molino','tianguis','patio'],
  svg=planeta('opt',['#FFFDF6','#F8E7C4'],['#DDB368','#A06A1C'],['#FAEBCB','#46A38F'],optimo)),
 dict(i=23,n='MLOps',c='#2F6B49',r='Machine learning',t='Pon modelos a trabajar de verdad y cuídalos para que no fallen.',id='produccion',pre='pro',nom=['MLOps básico','MLOps intermedio','MLOps avanzado'],pide='ml-basico',tema=['torre','lanzadera','astillero'],
  svg=planeta('pro',['#F8FFFA','#D5EFDD'],['#84C09A','#38764F'],['#D8F0E0','#F2A24C'],fabri)),
 dict(i=24,n='Mapas',c='#96354A',r='Python',t='Responde preguntas donde el lugar lo cambia todo.',id='mapas',pre='map',nom=['Mapas básico','Mapas intermedio','Mapas avanzado'],pide='python-basico',tema=['brujula','mirador','caminos'],
  svg=planeta('map',['#FFFBFB','#F8DEE0'],['#DB98A2','#A04257'],['#FAE2E4','#5B9FC8'],mapas))]),
 dict(n='El trabajo real',g=8,cielo='#F3F6EE',au=['#D6D9F6','#F8D9C2','#C6E6E0','#F0D3EA','#D5E8BE'],es='#A9B87A',mundos=[
 dict(i=25,n='Textos',dx=38,c='#4A4FA3',r='Python',t='Encuentra lo que dice la gente en miles de comentarios.',id='textos',pre='txt',nom=['Textos básico','Textos intermedio','Textos avanzado'],pide='python-basico',tema=['imprenta','librero','plaza'],
  svg=planeta('txt',['#FAFAFF','#DDE0F6'],['#9DA2DC','#4A4FA3'],['#E0E2F7','#F2A24C'],textos)),
 dict(i=26,n='Industrias',c='#9A4417',r='Estadística',t='Conoce las preguntas y los números de cada tipo de empresa.',id='industrias',pre='ind',nom=['Industrias básico','Industrias intermedio','Industrias avanzado'],pide='estadistica-basico',tema=['avenida','parcela','aeropuerto'],
  svg=planeta('ind',['#FFFCF8','#FAE3D2'],['#E0A27C','#A8511F'],['#FBE6D7','#5DA9A0'],indus)),
 dict(i=27,n='Equipo y clientes',dx=-1,c='#1F6A66',r='Estadística',t='Trabaja con personas, entiende qué necesitan y cobra bien.',id='equipo',pre='equ',nom=['Equipo básico','Equipo intermedio','Equipo avanzado'],pide='estadistica-basico',tema=['remo','campamento','orquesta'],
  svg=planeta('equ',['#F8FEFD','#D2EDE8'],['#7FC0B6','#26786F'],['#D6EFEA','#E8743B'],equi)),
 dict(i=28,n='Tu carrera',c='#83376F',r='SQL',t='Consigue el trabajo, crece y escoge a dónde vas.',id='carrera',pre='car',nom=['Carrera básica','Carrera intermedia','Carrera avanzada'],pide='sql-basico',tema=['sendero','puertas','escalinata'],
  svg=planeta('car',['#FFFAFE','#F4DDEE'],['#D09AC4','#8C3B78'],['#F6E0F0','#F2B64C'],carre)),
 dict(i=29,n='Proyectos',c='#4F6F24',r='Python',t='Haz tres proyectos completos, como en un trabajo de verdad.',id='proyectos',pre='pry',nom=['El proyecto de la analista','El proyecto de la científica','El proyecto de la ingeniera'],pide='python-basico',tema=['panaderia','gimnasio','cafeteria'],
  svg=planeta('pry',['#FCFFF6','#E2F0CC'],['#A6C678','#587D2A'],['#E6F2D2','#E8743B'],proye))])]
st=lambda x,y,s,c: P(f'M{x} {y-s}Q{x} {y} {x+s} {y}Q{x} {y} {x} {y+s}Q{x} {y} {x-s} {y}Q{x} {y} {x} {y-s}Z',c)
def main():
  h=open(R+'index.html').read();a=open(R+'app/app.js').read();I=json.load(open(R+'contenido/indice.json'));cu=[]
  viejo=[z for z in I['niveles'] if z['mundo']<15];nuevo=[];sec='';M=json.loads(re.search(r'const M=(\[.*?\]),GN=',a).group(1))[:15];GN=['Fundamentos','Análisis','Avanzado']
  for k,G in enumerate(GAL):
    m=[x for x in G['mundos'] if all(os.path.exists(R+f"contenido/{x['id']}-{v}.json") for v in('basico','intermedio','avanzado'))]
    if not m: continue
    GN.append(G['n']);L=LUG2 if len(m)==2 else LUG[:len(m)];alto=round(L[-1][1]+L[-1][2]*.767+70);cen=[(x+w/2,y+w*.383) for x,y,w,_,_ in L];ca=f'M{cen[0][0]:.0f} {cen[0][1]:.0f}'
    for (x0,y0),(x1,y1) in zip(cen,cen[1:]): ca+=f'Q{(x0+x1)/2+(150 if len(m)==2 else 40)*(1 if x1<x0 else -1):.0f} {(y0+y1)/2:.0f} {x1:.0f} {y1:.0f}'
    f=''.join(f'<radialGradient id="au{k+3}{j}"><stop offset="0" stop-color="{c}"/><stop offset=".5" stop-color="{c}" stop-opacity=".55"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' for j,c in enumerate(G['au'][:len(m)]))
    ci=''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{w*.8:.0f}" fill="url(#au{k+3}{j})"/>' for j,((x,y),(_,_,w,_,_)) in enumerate(zip(cen,L)))
    es=''.join(f'<g class="a-par" style="animation-delay:-{j*.6:.1f}s;animation-duration:3s">{st(x,y,s,c)}</g>' for j,(x,y,s,c) in enumerate([(28,40,8,'#FFB020'),(366,232,7,'#FF7A45'),(372,60,6,'#2DAE77'),(20,176,6,'#E8569D'),(238,226,5,'#5B3DF5'),(24,420,6,'#5B9FE8'),(374,470,7,'#FFB020'),(20,690,6,'#2DAE77'),(376,640,6,'#5B3DF5')]) if y<alto-30)
    sec+=f'<section class="gal" aria-label="Galaxia {G["n"]}"><div class="mapa" style="aspect-ratio:390/{alto}"><svg class="fondo" aria-hidden="true" viewBox="0 0 390 {alto}"><defs>{f}</defs>{ci}'+(f'<path d="{ca}" fill="none" stroke="#7F78BE" stroke-width="3.50" stroke-linecap="round" stroke-dasharray=".1 11"/>' if len(m)>1 else '')+es+'</svg>'
    for j,(w,(x,y,an_,tx,ty)) in enumerate(zip(m,L)):
      q=lambda v:f'{v/3.9:.2f}cqw'
      sec+=f'''<button class="mundo" data-i="{w['i']}" aria-label="{w['n']}" style="--c:{w['c']};--n:{j}"><span class="pl" style="left:{q(x)};top:{q(y)};width:{q(an_)}">{w['svg']}</span><span class="tx" style="left:{q(tx+(w.get('dx',0) if len(m)>2 else 0))};top:{q(y+an_*.767)}"><b>{w['n']}</b></span></button>\n'''
      l=[len(json.load(open(R+f"contenido/{w['id']}-{v}.json"))['lecciones'])-1 for v in('basico','intermedio','avanzado')]
      M.append(dict(n=w['n'],c=w['c'],r=w['r'],l=l,t=w['t']));assert len(M)-1==w['i']
      for v,niv in enumerate(('basico','intermedio','avanzado')): nuevo.append(dict(id=f"{w['id']}-{niv}",pre=f"{w['pre']}-{'bia'[v]}-",mundo=w['i'],nivel=v,nombre=w['nom'][v],tema=w['tema'][v],archivo=f"{w['id']}-{niv}.json",pide=w['pide'] if v==0 else f"{w['id']}-{('basico','intermedio')[v-1]}"))
    sec+='</div></section>'
  h=re.sub(r'<!--NUEVAS-->.*?<!--/NUEVAS-->','',h,flags=re.S);i=h.index('<div class="vista" data-v="1"');j=h.rindex('</section>',0,i)+10
  h=h[:j]+'<!--NUEVAS-->'+sec+'<!--/NUEVAS-->'+h[j:]
  I['niveles']=viejo+nuevo
  for z in viejo: M[z['mundo']]['l'][z['nivel']]=len(json.load(open(R+'contenido/'+z['archivo']))['lecciones'])-1
  n=sum(sum(x['l']) for x in M);e=sum(len(l['ej']) for z in I['niveles'] for l in json.load(open(R+'contenido/'+z['archivo']))['lecciones'])
  # los números de la portada salen de contar el contenido
  i=h.index('class="nums"');k=h.index('preguntas',i);b=h[i:k];v=iter([str(len(M)),f'+{n//100*100:,}',f'+{e//100*100:,}']);nb=re.sub(r'<b>[^<]*</b>',lambda _:f'<b>{next(v)}</b>',b);assert next(v,None) is None;h=h[:i]+nb+h[k:]
  a=re.sub(r'const M=\[.*?\],GN=\[.*?\]',lambda _:'const M='+json.dumps(M,ensure_ascii=False)+',GN='+json.dumps(GN,ensure_ascii=False),a,count=1,flags=re.S)
  open(R+'index.html','w').write(h);open(R+'app/app.js','w').write(a);open(R+'contenido/indice.json','w').write('{"niveles": [\n '+',\n '.join(json.dumps(z,ensure_ascii=False) for z in I['niveles'])+'\n]}\n');print(len(M),'mundos',n,'lecciones',e,'ejercicios')
if __name__=='__main__': main()
