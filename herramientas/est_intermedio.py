import json,random,math
from est_ayuda import *
PRE[0]='est-i-'
def iv(v,a,b,t='',**k): return dict(t='interv',v=v,min=a,max=b,n0=t,**k)
def binom(n,p): return [round(100*math.comb(n,k)*p**k*(1-p)**(n-k),1) for k in range(n+1)]
def pois(l,n): return [round(100*math.exp(-l)*l**k/math.factorial(k),1) for k in range(n+1)]
S=lambda l:[str(x) for x in l]
# ---------- 1 Distribuciones
lec('Valor esperado',[
I('Una variable aleatoria es un número que depende del azar, como cuántos cafés pide un cliente. Su distribución dice qué tan probable es cada valor.',graf=ba(['0','1','2','3'],[10,50,30,10],'Cafés por cliente',u='%')),
I('El valor esperado es el promedio a la larga: multiplicas cada valor por su probabilidad y sumas.',fo='0×0.1 + 1×0.5 + 2×0.3 + 3×0.1 = 1.4',txt='Nadie pide 1.4 cafés. Pero 1,000 clientes piden cerca de 1,400.')],[
nu('¿Cuánto deben sumar las probabilidades de una distribución? Escríbelo de 0 a 1.',1,'1','Algo tiene que pasar.','Si no suman 1, falta un caso o sobra uno.'),
nu('Una rifa da 100 pesos con probabilidad 0.2 y nada en los demás casos. ¿Cuál es el valor esperado?',20,'100*.2','100 por 0.2, más 0 por 0.8.','Si el boleto cuesta 30, a la larga pierdes 10 por boleto.',pre='$'),
nu('Un cliente compra 0, 1 o 2 panes con probabilidad 0.5, 0.3 y 0.2. ¿Cuántos esperas por cliente?',0.7,'0*.5+1*.3+2*.2','Multiplica cada cantidad por su probabilidad y suma.','0 más 0.3 más 0.4.',graf=ba(['0','1','2'],[50,30,20],'Panes por cliente',u='%')),
nu('Con ese promedio de 0.7, ¿cuántos panes preparas para 200 clientes?',140,'.7*200','Multiplica por los clientes.','Así se planea un inventario. Conviene agregar un poco de margen.'),
el('Una apuesta tiene valor esperado de −3 pesos. ¿Qué significa?','A la larga pierdes 3 por jugada',['A la larga pierdes 3 por jugada','Siempre pierdes 3','No puedes ganar nunca'],'Es un promedio de muchas jugadas.','Una vez puedes ganar. Mil veces, casi seguro que no.'),
to('Toca el valor más probable.',1,'1 café',ba(['0','1','2','3'],[10,50,30,10],'Cafés por cliente',u='%'),'La barra más alta.','El más probable es 1, aunque el esperado sea 1.4.')])
lec('Formas de distribuciones',[
I('En la uniforme todo es igual de probable, como en un dado. En la normal, lo de en medio es lo más probable.',graf=[ba(S(range(1,7)),[16.7]*6,'Un dado: uniforme',mudo=1,alto=120),cu(100,15,'Puntaje: normal')]),
I('Si sumas dos dados, ya no es uniforme: hay más formas de sacar 7 que de sacar 2. Sumar cosas al azar acerca a la campana.',graf=ba(S(range(2,13)),[1,2,3,4,5,6,5,4,3,2,1],'Formas de sacar cada suma'))],[
el('Sorteas un número del 1 al 100. ¿Qué distribución es?','Uniforme',['Uniforme','Normal','Con cola larga'],'¿Hay números con más oportunidad?','Todos tienen 1 de 100.'),
nu('De 36 combinaciones de dos dados, 6 suman 7. ¿Qué probabilidad es? Dos decimales.',0.17,'6/36','Divide 6 entre 36.','Un sexto. Es la suma más probable.',graf=ba(S(range(2,13)),[1,2,3,4,5,6,5,4,3,2,1],'Formas de sacar cada suma',res=5)),
to('Toca la suma que sale con la misma frecuencia que el 3.',9,'11',ba(S(range(2,13)),[1,2,3,4,5,6,5,4,3,2,1],'Formas de sacar cada suma',mudo=1),'La gráfica es pareja de los dos lados. Busca otra barra igual de alta.','El 3 y el 11 salen de 2 formas cada uno.'),
el('El tiempo entre una llamada y la siguiente suele ser corto, y rara vez muy largo. ¿Cuál gráfica es?','La primera',['La primera','La segunda'],'Muchos valores pequeños y una cola a la derecha.','Se llama distribución exponencial.',graf=[hi(list(range(0,9)),[40,24,15,9,5,3,2,1],'Primera',alto=100),hi(list(range(0,9)),[1,5,14,28,28,14,5,1],'Segunda',alto=100)]),
el('¿Qué pasa si sumas 10 dados muchas veces y haces el histograma?','Sale una campana',['Sale una campana','Sale plano','Sale una línea'],'Con dos dados ya salió un triángulo.','Es la razón de que la normal aparezca en todos lados.'),
nu('Un camión pasa cada 20 minutos y llegas en un momento cualquiera. ¿Cuánto esperas en promedio?',10,'20/2','La espera es uniforme entre 0 y 20.','El promedio de una uniforme está justo a la mitad.',u=' min')])
B5=binom(10,.5)
lec('Contar éxitos',[
I('Si repites algo un número fijo de veces y cuentas los éxitos, tienes una binomial. Por ejemplo, cuántas águilas salen en 10 volados.',graf=ba(S(range(11)),B5,'Águilas en 10 volados',mudo=1)),
I('El promedio es fácil: intentos por probabilidad. 10 volados por 0.5 son 5 águilas.',fo=['promedio = n × p','desviación = √(n × p × (1 − p))'])],[
nu('Llamas a 50 personas y cada una compra con probabilidad 0.1. ¿Cuántas ventas esperas?',5,'50*.1','Intentos por probabilidad.','Unas veces 3, otras 7, pero cerca de 5.'),
nu('¿Cuál es la desviación de 100 volados con p de 0.5?',5,'raiz(100*.5*.5)','Raíz de 100 por 0.5 por 0.5.','Raíz de 25. Lo normal es sacar entre 45 y 55 águilas.',si=[[25,'Esa es la varianza. Falta la raíz.']]),
nu('Tienes 2 llamadas con probabilidad 0.3 de vender. ¿Cuál es la probabilidad de vender en las dos?',0.09,'.3**2','Multiplica 0.3 por 0.3.','Casi una de cada diez.',tol=.002),
nu('Y con esas 2 llamadas, ¿cuál es la probabilidad de vender al menos una?',0.51,'1-.7**2','Es más fácil al revés: 1 menos no vender en ninguna.','1 menos 0.49. “Al menos uno” casi siempre se resuelve así.',tol=.002,si=[[0.6,'Sumaste, pero las dos pueden pasar juntas.'],[0.49,'Esa es la de no vender nada.']]),
el('¿Cuál de estas no es binomial?','Los minutos de una llamada',['Los minutos de una llamada','Ventas en 20 llamadas','Defectos en 100 piezas'],'La binomial cuenta éxitos en intentos fijos.','Los minutos se miden, no se cuentan.'),
to('Toca el resultado más probable en 10 volados.',5,'5 águilas',ba(S(range(11)),B5,'Águilas en 10 volados',mudo=1),'Es el promedio.','Y aun así, sale justo 5 solo 25 de cada 100 veces.')])
P3=pois(3,9)
lec('Contar lo que llega',[
I('¿Cuántos clientes llegan en una hora? No hay intentos fijos, solo un ritmo promedio. Para eso está la distribución de Poisson.',graf=ba(S(range(10)),P3,'Clientes por hora, promedio 3',mudo=1)),
I('Su desviación es la raíz del promedio. Con 9 llegadas por hora, lo normal es entre 6 y 12.',fo='√9 = 3')],[
el('¿Qué cuenta una Poisson?','Cuántas veces pasa algo en un tiempo',['Cuántas veces pasa algo en un tiempo','Cuánto mide algo','Si algo pasa o no'],'Piensa en correos por día o accidentes por mes.','También sirve por espacio: baches por kilómetro.'),
nu('Llegan 25 pedidos por día en promedio. ¿Cuál es la desviación, si es Poisson?',5,'raiz(25)','La raíz del promedio.','Un día con 30 es normal.'),
nu('Llegan 6 clientes por hora. ¿Cuántos esperas en 20 minutos?',2,'6*20/60','20 minutos es un tercio de hora.','El ritmo se ajusta al tiempo.'),
el('Normalmente llegan 9 quejas por semana y hoy hubo 20. ¿Qué piensas?','Es raro, hay que investigar',['Es raro, hay que investigar','Es normal, pasa siempre','No se puede saber'],'La desviación es 3. ¿A cuántas está el 20?','Más de tres desviaciones arriba.'),
el('Si el promedio es 3 clientes por hora, ¿puede haber una hora con 0?','Sí, unas 5 de cada 100 horas',['Sí, unas 5 de cada 100 horas','No, siempre llega alguien','Sí, la mitad de las horas'],'Mira la barra del 0.','Pasa poco, pero pasa.',graf=ba(S(range(10)),P3,'Clientes por hora',u='',mudo=1,eje=1)),
el('¿Binomial o Poisson? Correos que recibes en un día.','Poisson',['Binomial','Poisson'],'¿Hay un número fijo de intentos?','No hay un máximo. Solo un ritmo promedio.')])
lec('Áreas de la curva',[
I('En la curva normal, probabilidad es área. Conviertes tu dato a z y buscas cuánta área queda a la izquierda.',graf=cu(0,1,'z = 1',a=1,area=1)),
I('Vale la pena memorizar tres: hasta z de 0 hay 50 por ciento, hasta 1 hay 84 y hasta 2 hay casi 98. Lo de la derecha es lo que falta para 100.',tb=tb(['z','a la izquierda','a la derecha'],[[0,'50%','50%'],[1,'84.1%','15.9%'],[1.64,'95%','5%'],[1.96,'97.5%','2.5%'],[2,'97.7%','2.3%']]))],[
nu('Hasta z de 1 queda 84.1 por ciento. ¿Cuánto queda a la derecha?',15.9,'100-84.1','Resta de 100.','Toda el área suma 100.',graf=cu(0,1,de=1),u='%'),
nu('Las baterías duran 10 horas con desviación de 2. ¿Cuál es el z de una que duró 14?',2,'(14-10)/2','Resta el promedio y divide.','Solo 2.3 por ciento dura más que eso.',graf=cu(10,2,'Horas de batería',punto=14),neg=1),
nu('Con esa batería, ¿qué porcentaje dura menos de 8 horas? Usa que hasta z de 1 hay 84.1.',15.9,'100*fi(-1)','8 está en z de −1. La curva es pareja de los dos lados.','Lo mismo que queda arriba de z de 1.',graf=cu(10,2,'Horas de batería',a=8),u='%',tol=.11,si=[[84.1,'Eso queda debajo de z de 1. Aquí es z de −1.']]),
mo('Mueve las colas hasta dejar 95 por ciento en medio.','colas',[0.5,3,.02,1],[['centro','En medio','%'],['zc','z','',2]],['centro',94.7,95.3],'Se ponía en 1.96',cu(0,1,'Curva de z',colas=1),'Está un poco antes de 2.','1.96. El número más famoso de la estadística.',ctl='z'),
nu('¿Qué porcentaje queda en cada cola, si en medio hay 95?',2.5,'(100-95)/2','Lo que sobra se reparte en dos lados.','5 entre 2.',graf=cu(0,1,colas=1.96,cen=1),u='%',si=[[5,'Ese es el total de las dos colas.']]),
el('Una máquina llena bolsas de 1,000 gramos con desviación de 5. ¿Es raro que una pese 985?','Sí, está a tres desviaciones',['Sí, está a tres desviaciones','No, es casi igual','Solo si pasa dos veces'],'Calcula el z: 15 entre 5.','Pasa 1 de cada 700 veces. Revisa la máquina.',graf=cu(1000,5,'Gramos',punto=985,marcas=[985,990,995,1000,1005,1010,1015]))])
# ---------- 2 De la muestra a la población
random.seed(4)
def medias(n,k,f,lo,hi,m):
  v=[0]*m;w=(hi-lo)/m
  for _ in range(k):
    x=sum(f() for _ in range(n))/n;i=min(m-1,max(0,int((x-lo)/w)));v[i]+=1
  return v
FX=lambda:min(random.expovariate(1/10),39.9)
E1,E5,E30=medias(1,4000,FX,0,40,20),medias(5,4000,FX,0,40,20),medias(30,4000,FX,0,40,20)
BE=list(range(0,41,2))
lec('Cada muestra es distinta',[
I('Dos personas toman una muestra de la misma población y les salen promedios distintos. Nadie se equivocó: es el azar de la muestra.',graf=pu([46,48,49,50,50,51,51,53,55],40,60,'9 muestras, 9 promedios',r=9)),
I('Si dibujas los promedios de muchas muestras, se juntan alrededor del promedio real. A esa gráfica se le llama distribución muestral.',graf=cu(50,2,'Promedios de muchas muestras',otra=[50,8],min=26,max=74,marcas=[30,40,50,60,70],ley=['Promedios','Datos sueltos']))],[
el('Encuestas a 100 personas hoy y a otras 100 mañana. ¿Los promedios serán iguales?','Parecidos, pero no iguales',['Parecidos, pero no iguales','Exactamente iguales','Completamente distintos'],'Las personas son otras.','A esa diferencia se le llama variación muestral.'),
el('¿Qué varía más?','Los datos sueltos',['Los datos sueltos','Los promedios de muestras'],'En un promedio, los altos y los bajos se compensan.','Por eso el promedio de una muestra es tan útil.',graf=cu(50,2,otra=[50,8],min=26,max=74,marcas=[30,40,50,60,70],ley=['Promedios','Datos sueltos'])),
el('¿Alrededor de qué número se juntan los promedios de las muestras?','El promedio de la población',['El promedio de la población','Cero','El promedio de la primera muestra'],'Si la muestra es al azar, no tira hacia ningún lado.','Se dice que el promedio es un estimador sin sesgo.'),
ok('Ordena de más grande a más pequeño.',['Población','Muestra','Una persona'],'Todos, un grupo, uno.','La muestra es el puente entre una persona y todos.'),
el('Tu muestra dio 52 y la de tu amiga 49. ¿Quién tiene razón?','Las dos son buenas estimaciones',['Las dos son buenas estimaciones','Tú, porque es mayor','Nadie, hay que repetir'],'Las dos se acercan al valor real sin atinarle.','Pronto podrás decir qué tan cerca están.'),
to('Toca el promedio que más se aleja.',8,'55',pu([46,48,49,50,50,51,51,53,55],40,60,'9 promedios. El real es 50',r=9),'Compara la distancia a 50.','Aun al azar, de vez en cuando sale una muestra así.')])
lec('El límite central',[
I('Esta población tiene una cola larguísima: nada de campana.',graf=hi(BE,E1,'Minutos de cada llamada',alto=130)),
I('Pero mira los promedios de 30 llamadas: ya son una campana. Pasa con casi cualquier población si la muestra es suficientemente grande. Es el teorema del límite central.',graf=[hi(BE,E5,'Promedios de 5 llamadas',alto=100),hi(BE,E30,'Promedios de 30 llamadas',alto=100)])],[
el('¿Qué dice el teorema del límite central?','Los promedios de muestras grandes forman una campana',['Los promedios de muestras grandes forman una campana','Todos los datos son normales','El promedio es siempre el centro'],'Habla de los promedios, no de los datos.','Por eso podemos usar la curva normal casi siempre.'),
el('¿Cuál gráfica es de promedios de muestras más grandes?','La segunda',['La primera','La segunda'],'Más datos por muestra, campana más angosta.','La primera usa 5 datos y la segunda 30.',graf=[hi(BE,E5,'Primera',alto=100),hi(BE,E30,'Segunda',alto=100)]),
el('Los sueldos tienen cola larga. ¿Puedes usar la campana para el promedio de 200 sueldos?','Sí, por el límite central',['Sí, por el límite central','No, nunca'],'La forma de los datos importa poco si la muestra es grande.','Con colas muy extremas hacen falta más datos.'),
el('¿Desde qué tamaño de muestra suele funcionar bien?','Cerca de 30',['2','Cerca de 30','Un millón'],'Es una regla práctica muy conocida.','Si los datos ya son parejos, bastan menos.'),
el('¿Qué pasa con la forma de los datos sueltos si juntas más?','Sigue igual',['Sigue igual','Se vuelve campana','Se vuelve plana'],'El teorema habla de los promedios.','Un error muy común. Los sueldos siguen teniendo cola, aunque juntes millones.'),
nu('Tomas 500 muestras de 40 personas cada una. ¿Cuántos promedios vas a dibujar?',500,'500','Un promedio por muestra.','Cada punto del histograma es una muestra completa.',si=[[20000,'Esas son las personas. Cada muestra da un solo promedio.']])])
lec('El error estándar',[
I('¿Qué tanto se mueve un promedio de una muestra a otra? Eso mide el error estándar: la desviación entre la raíz del tamaño.',fo='20 ÷ √100 = 2',txt='Con desviación de 20 y 100 datos, tu promedio suele fallar por unos 2.'),
I('Más datos, menos error. Pero avanza lento: para reducirlo a la mitad necesitas cuatro veces más datos.',graf=li(['25','100','225','400'],[4,2,1.33,1],'Error estándar según la muestra'))],[
nu('La desviación es 12 y la muestra de 36. ¿Cuál es el error estándar?',2,'12/raiz(36)','La raíz de 36 es 6.','12 entre 6.',si=[[0.33,'Falta la raíz: divide entre √36, no entre 36.']]),
mo('Aumenta la muestra hasta que el error estándar baje a 1.','n',[25,625,25,25],[['ene','Muestra','',0],['ee','Error','',2]],['ee',.98,1.02],'Se ponía en 400',cu(50,4,'Promedios posibles',s0=20,min=35,max=65,marcas=[35,40,45,50,55,60,65],tope=.8),'La raíz de la muestra debe ser 20.','20 entre √400. De 25 a 400 es mucho trabajo.',ctl='Tamaño de la muestra'),
nu('Tu error es 3 con 100 personas. ¿Cuántas necesitas para que baje a 1.5?',400,'100*4','Para la mitad de error, cuatro veces más datos.','La raíz cobra caro.',si=[[200,'Con el doble baja solo a 2.1. La raíz cobra más.']]),
el('¿Cuál es la diferencia entre desviación y error estándar?','Una mide los datos y el otro el promedio',['Una mide los datos y el otro el promedio','Son lo mismo','El error es una equivocación'],'¿Qué se mueve en cada caso?','La desviación no baja con más datos. El error sí.'),
nu('Las propinas tienen desviación de 15 pesos. Con 225 tickets, ¿cuál es el error estándar?',1,'15/raiz(225)','La raíz de 225 es 15.','Tu promedio suele fallar por un peso.',pre='$'),
ok('Ordena estas muestras de mayor a menor error.',['25 datos','100 datos','2,500 datos'],'Más datos, menos error.','Con la misma desviación, los errores son 1/5, 1/10 y 1/50 de ella.')])
lec('Intervalo de confianza',[
I('En lugar de decir “el promedio es 50”, di “está entre 46 y 54”. Eso es un intervalo de confianza: tu promedio, más y menos un margen.',graf=iv([[46.1,53.9]],40,60,'Promedio 50, error 2',val=1),fo='50 ± 1.96 × 2'),
I('El 1.96 viene de la curva: deja 95 por ciento en medio. Para ir rápido, usa 2.',graf=cu(0,1,'95 por ciento en medio',colas=1.96,cen=1))],[
nu('El promedio es 80 y el error estándar 5. ¿Cuál es el margen de error? Usa 2.',10,'2*5','2 por el error estándar.','El intervalo va de 70 a 90.'),
nu('El promedio es 200, el error 10. ¿Dónde termina el intervalo, por arriba? Usa 2.',220,'200+2*10','El promedio más el margen.','De 180 a 220.',si=[[210,'Falta multiplicar el error por 2.']]),
nu('Tienes promedio 30, desviación 8 y 64 datos. ¿Dónde empieza el intervalo? Usa 2.',28,'30-2*8/raiz(64)','Primero el error: 8 entre √64. Luego 30 menos 2 errores.','El error es 1. De 28 a 32.',si=[[14,'Usaste la desviación. Primero divídela entre la raíz de 64.']]),
mo('Aumenta la muestra hasta que el margen sea de 2 o menos.','n',[25,625,25,25],[['ene','Muestra','',0],['margen','Margen','',1]],['margen',0,2.02],'Se ponía en 400 o más',iv([[42,58]],40,60,s0=20,m0=50,val=1),'Con 100 el margen es casi 4.','El intervalo se cierra poco a poco.',ctl='Tamaño de la muestra'),
el('¿Qué hace más angosto un intervalo?','Más datos',['Más datos','Más confianza','Más desviación'],'El margen se divide entre la raíz de n.','Más confianza lo hace más ancho: para estar más seguro, abarcas más.'),
to('Toca el intervalo más preciso.',1,'El de 400 personas',iv([[42,58],[47,51],[44,55]],40,60,'Tres encuestas',c=['50','400','100']),'El más angosto.','Precisión es un intervalo angosto.')])
for _s in range(99):  # 20 estudios en los que falla exactamente uno, que es lo que se espera
  random.seed(_s);CI=[]
  for _ in range(20):
    m=random.gauss(50,2);CI.append([round(m-3.92,1),round(m+3.92,1)])
  if sum(a>50 or b<50 for a,b in CI)==1: break
lec('Leer un intervalo',[
I('¿Qué quiere decir 95 por ciento de confianza? Que si repites el estudio muchas veces, 95 de cada 100 intervalos atrapan el valor real.',graf=iv(CI,38,62,'20 estudios',real=50)),
I('En una encuesta, el margen de una proporción depende sobre todo de cuántas personas contestan. Con 1,000 es cerca de 3 puntos.',fo='1.96 × √(0.5 × 0.5 ÷ 1000) = 0.031')],[
to('Toca el estudio que no atrapó el valor real.',2,'El tercero',iv([[46,54],[48.5,56],[51,58.6],[43,51],[45,53]],40,60,'5 estudios',real=50,igual=1),'Busca el que no cruza la línea.','Ese estudio se hizo bien. Solo tuvo mala suerte.'),
nu('Haces 200 estudios con 95 por ciento de confianza. ¿Cuántos esperas que fallen?',10,'200*.05','5 de cada 100.','Lo malo es que nunca sabes cuáles.'),
el('Una encuesta da 48 por ciento con margen de 3. ¿Pudo ser 50 en realidad?','Sí, va de 45 a 51',['Sí, va de 45 a 51','No, dio 48'],'Suma y resta el margen.','Por eso se habla de empate técnico.',graf=iv([[45,51]],40,60,real=50,rn='mitad',val=1,u='%')),
nu('En una encuesta, 40 por ciento dice sí y el margen es 4 puntos. ¿Cuál es el valor más bajo que se puede creer?',36,'40-4','Resta el margen.','Entre 36 y 44.',u='%'),
nu('¿Cuál es el error estándar de una proporción de 0.5 con 100 personas?',0.05,'raiz(.5*.5/100)','Raíz de 0.25 entre 100.','El margen es el doble: 10 puntos. Con 100 personas se sabe poco.',tol=.001,si=[[0.0025,'Falta sacar la raíz.']]),
el('Una encuesta de 1,000 personas, ¿sirve igual para una ciudad que para un país?','Sí, casi igual',['Sí, casi igual','No, el país necesita muchas más'],'En la fórmula aparece la muestra, no la población.','Sorprende, pero así es: importa cuántos preguntas y que sea al azar.')])
# ---------- 3 Pruebas de hipótesis
lec('La hipótesis nula',[
I('Una prueba de hipótesis es como un juicio. Se supone que no pasa nada, y solo cambias de opinión si la evidencia es fuerte. A ese “no pasa nada” se le llama hipótesis nula, o H0.',tb=tb(['juicio','prueba'],[['Es inocente','H0: no hay efecto'],['Es culpable','H1: sí hay efecto'],['Pruebas','Tus datos']])),
I('¿Tu moneda está cargada? H0 dice que es normal. Sacas 58 águilas de 100. ¿Alcanza para dudar? Si fuera normal, casi siempre saldrían entre 40 y 60.',graf=cu(50,5,'Águilas en 100 volados, si es normal',punto=58,de=40,a=60))],[
el('Pruebas un botón nuevo en tu página. ¿Cuál es la hipótesis nula?','El botón no cambia las ventas',['El botón no cambia las ventas','El botón sube las ventas','El botón es bonito'],'Es la que dice que no pasa nada.','La alternativa es que sí las cambia.'),
el('¿Qué se necesita para dejar de creer en H0?','Datos que serían muy raros si H0 fuera cierta',['Datos que serían muy raros si H0 fuera cierta','Que lo diga el jefe','Un solo dato distinto'],'Como en un juicio: evidencia fuerte.','Esa es toda la lógica de una prueba.'),
el('En 100 volados salen 75 águilas. ¿Qué concluyes?','La moneda parece cargada',['La moneda parece cargada','Es normal que pase','Faltan 25 águilas'],'Lo normal es entre 40 y 60.','75 está a cinco desviaciones.',graf=cu(50,5,'Si es normal',punto=75,min=30,max=80,marcas=[30,40,50,60,70,80])),
el('Tus datos no alcanzan para rechazar H0. ¿Qué puedes decir?','No hay evidencia suficiente de un efecto',['No hay evidencia suficiente de un efecto','Quedó demostrado que no hay efecto','El estudio salió mal'],'No culpable no es lo mismo que inocente.','Tal vez el efecto existe y te faltaron datos.'),
ok('Ordena los pasos de una prueba.',['Plantear H0','Juntar datos','Ver qué tan raros son si H0 es cierta','Decidir'],'La pregunta va antes que los datos.','Si escoges la hipótesis después de ver los datos, haces trampa.'),
nu('Se espera un promedio de 50 con error estándar de 4. Te salió 62. ¿A cuántos errores estándar quedó?',3,'(62-50)/4','Es un valor z.','A tres. Muy raro si no pasara nada.')])
lec('El valor p',[
I('El valor p es la probabilidad de ver algo tan extremo como tus datos, si no pasara nada. Pequeño significa: esto sería muy raro por puro azar.',graf=cu(0,1,'z de 2: las dos colas suman 4.6%',colas=2)),
I('Lo que no es: no es la probabilidad de que H0 sea cierta, y no dice qué tan grande es el efecto.',tb=tb(['z','valor p'],[[1,0.317],[1.64,0.101],[1.96,0.05],[2.58,0.01],[3,0.003]],'Con las dos colas'))],[
el('¿Qué valor p da más razones para dudar de H0?','0.001',['0.001','0.2','0.8'],'Entre más chico, más raro sería por azar.','Pasaría 1 de cada 1,000 veces.'),
mo('Mueve las colas hasta que el valor p sea de 0.05, o sea 5 por ciento.','colas',[0.5,3,.02,1],[['zc','z','',2],['colas','Valor p','%',1]],['colas',4.7,5.3],'Se ponía en 1.96',cu(0,1,colas=1),'Es el mismo número que deja 95 en medio.','Por eso 1.96 y 0.05 siempre van juntos.',ctl='z'),
el('Valor p de 0.03. ¿Cuál lectura es correcta?','Si no hubiera efecto, algo así pasaría 3 de cada 100 veces',['Si no hubiera efecto, algo así pasaría 3 de cada 100 veces','Hay 3 por ciento de probabilidad de que H0 sea cierta','El efecto es de 3 por ciento'],'El valor p empieza suponiendo que no hay efecto.','Es el malentendido más famoso de la estadística.'),
nu('En la tabla, z de 1.96 tiene p de 0.05. ¿Cuánto queda en una sola cola? Escríbelo de 0 a 1.',0.025,'.05/2','La mitad de cada lado.','2.5 por ciento por lado.',tol=.0006),
el('Un estudio da p de 0.4. ¿Qué dice de los datos?','Son muy normales si no hay efecto',['Son muy normales si no hay efecto','Prueban que hay efecto','Son inventados'],'0.4 es 40 de cada 100 veces.','Nada raro que explicar.'),
ok('Ordena de menos a más evidencia contra H0.',['p = 0.6','p = 0.09','p = 0.04','p = 0.002'],'Más chico, más evidencia.','No hay un salto mágico entre 0.051 y 0.049.')])
lec('Dos maneras de fallar',[
I('Antes de ver los datos eliges tu límite, casi siempre 0.05. Si p es menor, rechazas H0 y se dice que el resultado es significativo.',tb=tb(['','no hay efecto','sí hay efecto'],[['Dices que sí','Falsa alarma','Acierto'],['Dices que no','Acierto','Se te escapa']])),
I('La falsa alarma es el error tipo I. Que se te escape algo real es el tipo II. Si bajas uno, sube el otro.',graf=cu(0,1,'Con y sin efecto',otra=[2.5,1],de=1.64,min=-3.5,max=6,marcas=[-2,0,2,4],ley=['Sin efecto','Con efecto']),txt='La zona sombreada son las falsas alarmas.')],[
nu('Con límite de 0.05, si no hay ningún efecto, ¿cuántas falsas alarmas hay en 100 pruebas?',5,'100*.05','Es justo lo que significa 0.05.','Aceptas ese riesgo de antemano.'),
el('Un detector de humo suena al hacer pan tostado. ¿Qué error es?','Tipo I, falsa alarma',['Tipo I, falsa alarma','Tipo II, se le escapa'],'Avisó de algo que no era.','Y si hay fuego y no suena, es tipo II.'),
el('Una prueba médica no detecta una enfermedad que sí tienes. ¿Qué error es?','Tipo II, se le escapa',['Tipo I, falsa alarma','Tipo II, se le escapa'],'Había algo y dijo que no.','En medicina suele ser el error más grave.'),
el('Tu p es 0.03 y tu límite 0.05. ¿Qué haces?','Rechazar H0',['Rechazar H0','No rechazar H0'],'¿p es menor que el límite?','El resultado es significativo.'),
el('Haces 20 pruebas distintas y solo una da p de 0.04. ¿La crees?','Con cuidado, puede ser azar',['Con cuidado, puede ser azar','Sí, es significativa'],'En 20 pruebas esperas una falsa alarma.','Buscar hasta encontrar algo se llama p-hacking. Repite el experimento.'),
nu('Tu p es 0.08 y tu límite 0.05. ¿Cuánto le sobra a p para pasar? Escríbelo de 0 a 1.',0.03,'.08-.05','Resta.','No es significativo. Y no se vale mover el límite después.',tol=.001)])
lec('Probar un promedio',[
I('Lucía dice que sus pedidos tardan 10 minutos. En 64 pedidos el promedio fue 11, con desviación de 4. ¿Mintió, o fue el azar?',fo=['error = 4 ÷ √64 = 0.5','z = (11 − 10) ÷ 0.5 = 2']),
I('Un z de 2 pasa de 1.96, así que p es menor que 0.05: sí tarda más. Con muestras pequeñas se usa la t, que es una campana con colas más anchas.',graf=cu(10,.5,'Promedios posibles si tarda 10',punto=11,colas=1.96))],[
nu('Promedio 52, H0 dice 50 y el error estándar es 0.5. ¿Cuánto vale z?',4,'(52-50)/.5','La diferencia entre el error.','Muy lejos de lo normal.',neg=1),
nu('Se prometen 500 gramos. En 100 bolsas el promedio fue 498, con desviación de 10. ¿Cuánto vale z?',-2,'(498-500)/(10/raiz(100))','Primero el error: 10 entre √100.','−2 entre 1. Las bolsas traen menos.',neg=1,si=[[2,'Salió abajo de lo prometido: es negativo.'],[-0.2,'Dividiste entre la desviación. Usa el error estándar.']]),
el('Con z de −2 y límite de 0.05, ¿qué decides?','Rechazar: pesan menos de lo prometido',['Rechazar: pesan menos de lo prometido','No rechazar: es normal'],'Compara con 1.96, sin importar el signo.','2 pasa de 1.96.',graf=cu(0,1,colas=1.96,punto=-2,pn='z = −2')),
el('Tienes solo 8 datos. ¿Qué usas?','La t',['La t','La z','Ninguna, es imposible'],'Con pocos datos hay más duda.','La t exige más evidencia. Con muchos datos, t y z son casi iguales.'),
to('Toca el resultado más raro si H0 fuera cierta.',3,'−3.1',pu([-1.2,0.4,1.8,-3.1,2],-4,4,'Cinco valores z',r=11),'El que está más lejos de cero.','El signo solo dice hacia qué lado.'),
nu('La misma diferencia de 1 minuto y desviación de 4, pero con solo 16 pedidos. ¿Cuánto vale z?',1,'1/(4/raiz(16))','El error ahora es 4 entre 4.','Con 64 pedidos era 2. Con pocos datos, la misma diferencia no convence.')])
lec('Una cola o dos',[
I('¿Preguntas si algo cambió, para cualquier lado? Usa las dos colas. ¿Solo te importa si subió? Usa una.',graf=[cu(0,1,'¿Cambió? Dos colas',colas=1.96),cu(0,1,'¿Subió? Una cola',de=1.64,area='5%')]),
I('Con una cola el límite baja de 1.96 a 1.64. Es más fácil pasar, así que debes decidirlo antes de ver los datos.',tb=tb(['pregunta','límite de z'],[['¿Es distinto?',1.96],['¿Es mayor?',1.64],['¿Es menor?',-1.64]],'Con 0.05'))],[
el('“¿El nuevo empaque cambia las ventas?” ¿Cuántas colas?','Dos',['Una','Dos'],'Puede subirlas o bajarlas.','“Cambia” va para los dos lados.'),
el('“¿Esta batería dura menos de lo que dicen?” ¿Cuántas colas?','Una',['Una','Dos'],'Solo te importa un lado.','El lado de abajo.'),
el('Tu z es 1.8 y elegiste dos colas. ¿Es significativo?','No, necesita 1.96',['No, necesita 1.96','Sí, pasa de 1.64'],'El límite depende de lo que elegiste antes.','Cambiar a una cola después de ver el 1.8 es trampa.'),
nu('Con dos colas, p es 0.06. ¿Cuánto sería con una sola cola, del lado correcto? De 0 a 1.',0.03,'.06/2','La mitad.','Por eso se decide antes: cambia la respuesta.',tol=.001),
mo('Mueve la línea hasta dejar 5 por ciento solo a la derecha.','de',[0,3,.02,1],[['area','A la derecha','%'],['z1','z','',2]],['area',4.8,5.2],'Se ponía en 1.64',cu(0,1,'Una cola',de=1),'Está antes de 1.96.','1.64.',ctl='z'),
el('Si tienes duda de cuál usar, ¿cuál es más segura?','Dos colas',['Dos colas','Una cola'],'¿Cuál exige más evidencia?','Casi todos los programas usan dos por omisión.')])
# ---------- 4 Comparar grupos
lec('Comparar dos promedios',[
I('¿Es distinto el ticket promedio de dos sucursales? Mira cuánto se separan las curvas de sus promedios.',graf=cu(100,3,'Promedios posibles',otra=[110,3],min=88,max=122,marcas=[90,100,110,120],ley=['Centro','Norte'])),
I('El error de la diferencia junta los dos errores: elevas cada uno al cuadrado, sumas y sacas la raíz.',fo=['√(3² + 4²) = 5','z = (110 − 100) ÷ 5 = 2'])],[
nu('Los errores estándar de dos grupos son 6 y 8. ¿Cuál es el error de la diferencia?',10,'raiz(6**2+8**2)','36 más 64, y luego la raíz.','No se suman así nada más.',si=[[14,'Los sumaste directo. Eleva al cuadrado, suma y saca raíz.']]),
nu('Los promedios son 75 y 60, y el error de la diferencia es 5. ¿Cuánto vale z?',3,'(75-60)/5','La diferencia entre su error.','Muy convincente.'),
mo('Separa las curvas hasta que estén a 3 desviaciones.','mu2',[100,120,1,102],[['dif','Diferencia','',1]],['dif',2.95,3.05],'Se ponía en 109',cu(100,3,otra=[102,3],min=88,max=132,marcas=[90,100,110,120,130],ley=['Grupo A','Grupo B']),'Tres por tres.','Casi no se enciman: son grupos distintos.',ctl='Promedio del grupo B'),
el('El intervalo de la diferencia va de −2 a 8. ¿Hay diferencia clara?','No, incluye el cero',['No, incluye el cero','Sí, llega hasta 8'],'Cero significa “iguales”.','El cero es una respuesta posible.',graf=iv([[-2,8]],-6,12,real=0,rn='iguales',igual=1,val=1)),
to('Toca la comparación con una diferencia clara.',1,'La B',iv([[-3,5],[2,9],[-6,1]],-8,12,'Diferencia entre grupos',real=0,rn='iguales',igual=1,c=['A','B','C']),'La que no toca el cero.','Todo el intervalo está de un lado.'),
el('Mides a las mismas personas antes y después de un curso. ¿Cómo comparas?','Con la diferencia de cada persona',['Con la diferencia de cada persona','Como dos grupos cualquiera'],'Cada quien es su propia comparación.','Se llama prueba pareada, y necesita menos datos.')])
AB=tb(['','visitas','compras','porcentaje'],[['A, azul',1000,100,'10%'],['B, verde',1000,130,'13%']])
lec('Pruebas A/B',[
I('Media página ve el botón azul y media el verde, al azar. Luego comparas cuántos compran. Las empresas de internet hacen miles de estas al año.',tb=AB),
I('El error de cada porcentaje sale de su fórmula, y luego se juntan. Aquí el error de la diferencia es 1.4 puntos, así que 3 puntos de más son z de 2.1. Gana el verde.',graf=iv([[8.1,11.9],[10.9,15.1]],6,18,'Intervalo de cada botón',c=['Azul','Verde'],u='%'),fo='3 ÷ 1.42 = 2.1')],[
nu('De 500 visitas compraron 40. ¿Cuál es el porcentaje de conversión?',8,'40/500*100','40 entre 500, por 100.','Conversión: de los que llegan, cuántos compran.',u='%'),
nu('A convierte 4 por ciento y B 6. ¿Cuánto mejoró B en proporción a A?',50,'(6-4)/4*100','La mejora, 2, entre lo que había, 4.','Son 2 puntos, pero 50 por ciento más. Aclara siempre cuál dices.',u='%',si=[[2,'Esos son los puntos. Falta compararlos con el 4 que había.']]),
nu('La diferencia es de 1 punto y su error de 0.8. ¿Cuánto vale z?',1.25,'1/.8','Divide.','No llega a 1.96. Todavía no hay ganador.'),
el('El segundo día, B va ganando con p de 0.04. ¿Paras la prueba?','No, espera a la muestra que planeaste',['No, espera a la muestra que planeaste','Sí, ya ganó'],'Si miras todos los días, tarde o temprano sale un 0.04 por azar.','Decide el tamaño antes de empezar.'),
el('Pusiste el botón azul en la mañana y el verde en la noche. ¿Qué está mal?','No sabes si fue el botón o la hora',['No sabes si fue el botón o la hora','Nada, está bien','Los colores son muy distintos'],'Cambiaste dos cosas.','Los dos deben correr al mismo tiempo, y al azar.'),
el('¿Por qué se elige al azar qué ve cada visita?','Para que los grupos sean parecidos',['Para que los grupos sean parecidos','Para que sea sorpresa','Para que gane el nuevo'],'Es un experimento.','Lo único distinto debe ser el botón.')])
PH=['100','500','1000','2000','4000'];PO=[round(100*(1-.5*(1+math.erf((1.96-.03/math.sqrt((.09+.1131)/int(n)))/2**.5)))) for n in PH]
PG=dict(u='%',hasta=100,linea=[80,'80%'])
lec('¿Cuántos datos necesito?',[
I('La potencia es la probabilidad de detectar un efecto que sí existe. Se suele pedir 80 por ciento. Sube con más datos y con efectos más grandes.',graf=li(PH,PO,'Potencia: de 10 a 13%',**PG)),
I('Regla rápida para una prueba A/B: 16 por p por (1 − p), entre la diferencia al cuadrado. Eso es por grupo.',fo='16 × 0.1 × 0.9 ÷ 0.02² = 3,600',txt='Para pasar de 10 a 12 por ciento necesitas 3,600 visitas en cada grupo.')],[
nu('La conversión es 0.5 y quieres detectar 0.1 de diferencia. ¿Cuántas visitas por grupo? Usa la regla.',400,'16*.5*.5/.1**2','16 por 0.25, entre 0.01.','4 entre 0.01.'),
nu('Con la misma conversión quieres detectar la mitad: 0.05. ¿Cuántas ahora?',1600,'16*.5*.5/.05**2','Media diferencia, cuatro veces más datos.','Los efectos pequeños salen caros.',si=[[800,'No es el doble. La diferencia va al cuadrado.']]),
el('Tu prueba tiene potencia de 30 por ciento y no salió nada. ¿Qué concluyes?','Casi nada: era muy fácil que se escapara',['Casi nada: era muy fácil que se escapara','Que no hay efecto'],'De 10 efectos reales, se te escapan 7.','Una prueba sin potencia es tiempo perdido.'),
to('¿Con cuántas visitas alcanzas 80 por ciento? Toca el primer punto que lo logra.',3,'2,000 visitas',li(PH,PO,'Potencia: de 10 a 13%',**PG),'El primero que cruza la línea.',f'{PO[3]} por ciento de probabilidad de detectarlo.'),
el('¿Cuándo se calcula el tamaño de la muestra?','Antes de empezar',['Antes de empezar','Al ver los resultados'],'Es parte del plan.','Después ya no protege de nada.'),
nu('Tu página recibe 900 visitas al día y necesitas 3,600 por grupo, con dos grupos. ¿Cuántos días dura la prueba?',8,'3600*2/900','Son 7,200 visitas en total.','Mejor deja semanas completas: el lunes no es como el domingo.')])
lec('Significativo no es importante',[
I('Con un millón de datos, hasta una diferencia ridícula da un valor p diminuto. Pregunta siempre dos cosas: ¿es real? y ¿importa?',tb=tb(['prueba','mejora','p'],[['Color nuevo','0.01%',0.001],['Envío gratis','12%',0.06]])),
I('El tamaño del efecto lo mide. La d de Cohen divide la diferencia entre la desviación: 0.2 es pequeño, 0.5 mediano y 0.8 grande.',graf=cu(0,1,'d de 0.5: se nota, pero hay mucho en común',otra=[.5,1],ley=['Antes','Después']))],[
nu('Un curso sube la calificación de 70 a 76, con desviación de 12. ¿Cuánto vale d?',0.5,'(76-70)/12','La diferencia entre la desviación.','Un efecto mediano.'),
el('Una dieta baja 100 gramos en un año, con p de 0.0001. ¿Vale la pena?','No: es real, pero diminuto',['No: es real, pero diminuto','Sí, p es pequeñísimo'],'¿Notarías 100 gramos?','p dice qué tan seguro es, no qué tan grande.'),
el('Un cambio promete 12 por ciento más de ventas, con p de 0.06. ¿Qué haces?','Juntar más datos',['Juntar más datos','Olvidarlo','Celebrar'],'Casi convence y sería muy valioso.','Quizá faltó potencia.'),
el('¿Cuál par de grupos tiene el efecto más grande?','El segundo',['El primero','El segundo'],'¿Cuáles curvas se separan más?','d de 0.3 contra d de 2.',graf=[cu(0,1,'Primero',otra=[.3,1],min=-3.5,max=5.5,marcas=[-2,0,2,4]),cu(0,1,'Segundo',otra=[2,1],min=-3.5,max=5.5,marcas=[-2,0,2,4])]),
ok('Ordena los efectos de menor a mayor.',['d = 0.1','d = 0.5','d = 0.9','d = 2'],'Es cuántas desviaciones hay entre los grupos.','Con 2, los grupos casi no se tocan.'),
el('¿Qué es mejor reportar?','El efecto con su intervalo y p',['El efecto con su intervalo y p','Solo el valor p','Solo que fue significativo'],'Quien lee necesita saber cuánto y qué tan seguro.','“Subió 3 puntos, entre 0.2 y 5.8” dice mucho más que un asterisco.')])
CH=tb(['','café','té','total'],[['Mañana',60,40,100],['Tarde',40,60,100],['total',100,100,200]],'Lo que pasó')
lec('Ji cuadrada',[
I('¿La bebida depende del horario? Con categorías no hay promedios. Comparas lo que viste con lo que esperarías si no hubiera relación.',tb=CH,fo='esperado = fila × columna ÷ total'),
I('Aquí esperarías 50 en cada casilla. Por cada una, eleva la diferencia al cuadrado y divídela entre lo esperado. La suma es la ji cuadrada.',fo=['(60 − 50)² ÷ 50 = 2','2 + 2 + 2 + 2 = 8'],txt='En una tabla de 2 por 2, más de 3.84 es significativo con 0.05.')],[
nu('La fila suma 80, la columna 50 y el total es 200. ¿Cuántos casos esperas en esa casilla?',20,'80*50/200','Fila por columna, entre el total.','Es lo que saldría si no hubiera relación.'),
nu('Viste 30 y esperabas 20. ¿Cuánto aporta esa casilla?',5,'(30-20)**2/20','La diferencia al cuadrado, entre lo esperado.','100 entre 20.',si=[[10,'Esa es la diferencia. Falta elevarla y dividir.'],[100,'Falta dividir entre lo esperado, 20.']]),
el('La suma dio 8 en una tabla de 2 por 2. ¿Hay relación?','Sí, pasa de 3.84',['Sí, pasa de 3.84','No, es menor que 10'],'Compara con el límite.','El horario y la bebida están relacionados.',tb=CH),
el('¿Qué significa una ji cuadrada de 0?','Salió justo lo esperado',['Salió justo lo esperado','Hay mucha relación','Hubo un error'],'Todas las diferencias valen cero.','Entre más grande, más se aleja de “no hay relación”.'),
el('¿Para cuál pregunta sirve?','¿El género musical depende de la edad por grupos?',['¿El género musical depende de la edad por grupos?','¿Cuál es el sueldo promedio?','¿Cuánto creció la venta?'],'Son dos variables de categoría.','Contar en una tabla y comparar.'),
el('Un dado cae 100 veces y quieres saber si está cargado. ¿Sirve la ji cuadrada?','Sí, contra lo esperado de cada cara',['Sí, contra lo esperado de cada cara','No, solo sirve con dos variables'],'También compara una lista contra lo que debería salir.','Cada cara debería salir unas 17 veces.',graf=ba(S(range(1,7)),[15,18,16,14,12,25],'100 tiros'))])
# ---------- 5 Regresión
R1=[[1,3.2],[2,4.8],[3,7.1],[4,9.2],[5,10.9],[6,13.1]]
def ajuste(d):
  n=len(d);mx=sum(a for a,_ in d)/n;my=sum(b for _,b in d)/n;m=sum((a-mx)*(b-my) for a,b in d)/sum((a-mx)**2 for a,_ in d);b=my-m*mx
  se=sum((y-m*x-b)**2 for x,y in d);st=sum((y-my)**2 for _,y in d);return m,b,1-se/st
m1,b1,r1=ajuste(R1)
RC=[round(m1,2),round(b1,2)]
lec('La recta',[
I('Una regresión resume una nube de puntos con una recta. Sirve para entender una relación y para predecir.',graf=di(R1,'Anuncios y ventas',recta=RC,ex='anuncios',ey='ventas',x=[0,7],y=[0,16])),
I('La recta tiene dos números. La pendiente dice cuánto sube y por cada paso de x. El intercepto dice dónde empieza, cuando x es 0.',fo='ventas = 1 + 2 × anuncios',txt='Por cada anuncio, dos ventas más. Sin anuncios, una.')],[
nu('ventas = 5 + 3 × anuncios. ¿Cuántas ventas esperas con 4 anuncios?',17,'5+3*4','Primero 3 por 4 y luego suma 5.','5 más 12.',si=[[32,'Primero se multiplica: 3 por 4. Luego se suma 5.']]),
nu('En esa misma recta, ¿cuánto suben las ventas por cada anuncio?',3,'3','Es la pendiente.','El número que multiplica a x.',fo='ventas = 5 + 3 × anuncios'),
el('precio = 900 − 40 × años de uso. ¿Qué dice el −40?','Cada año pierde 40 pesos',['Cada año pierde 40 pesos','Cuesta 40 pesos','Dura 40 años'],'Pendiente negativa: baja.','Una computadora nueva vale 900 y luego va bajando.'),
nu('¿Y cuánto vale nueva, con 0 años?',900,'900-40*0','Es el intercepto.','Cuando x es 0, solo queda ese número.',fo='precio = 900 − 40 × años',pre='$'),
nu('La recta pasa por (0, 10) y por (5, 30). ¿Cuál es la pendiente?',4,'(30-10)/(5-0)','Cuánto subió, entre cuánto avanzó.','Sube 20 en 5 pasos.',graf=di([[0,10],[5,30]],recta=[4,10],x=[-.5,7],y=[0,42])),
el('¿Cuál recta tiene mayor pendiente?','La segunda',['La primera','La segunda'],'La más empinada.','Sube más por cada paso.',graf=[di([[0,2],[5,5]],'Primera',recta=[.6,2],x=[0,6],y=[0,16],alto=110),di([[0,2],[5,14]],'Segunda',recta=[2.4,2],x=[0,6],y=[0,16],alto=110)])])
R2=[[1,2.4],[2,3.4],[3,6.2],[4,7.3],[5,10.2],[6,11.6],[7,14.4]]
m2,b2,r2=ajuste(R2)
lec('La mejor recta',[
I('¿Cuál es la mejor? La que deja menos error. El error es la distancia vertical de cada punto a la recta.',graf=di(R2,'Distancias a la recta',recta=[1.2,3],resid=1,x=[0,8],y=[0,17])),
I('Se elevan al cuadrado, se suman, y se busca la recta con la suma más pequeña. Se llama mínimos cuadrados, y es la base de muchos modelos.',graf=di(R2,'La mejor posible',recta=[round(m2,2),round(b2,2)],resid=1,x=[0,8],y=[0,17]))],[
mo('Gira la recta hasta que el error sea el más pequeño que puedas.','pendiente',[0,4,.1,.5],[['pend','Pendiente','',1],['error','Error','',1]],['error',0,1.95],'Se ponía cerca de 2',di(R2,recta=[.5,5],resid=1,x=[0,8],y=[0,17]),'Busca que las líneas naranjas casi desaparezcan.','Acabas de entrenar un modelo a mano.',ctl='Pendiente'),
nu('La recta predice 12 y el valor real es 15. ¿De cuánto es el error, al cuadrado?',9,'(15-12)**2','La diferencia es 3.','3 por 3.',si=[[3,'Falta elevarlo al cuadrado.']]),
el('¿Por qué se elevan al cuadrado?','Para que no se cancelen y los grandes pesen más',['Para que no se cancelen y los grandes pesen más','Para que la cuenta sea más larga','Para que salga una curva'],'Ya lo viste con la desviación.','Fallar por 10 cuesta 100. Fallar por 1 cuesta 1.'),
nu('Los errores son 1, −2 y 2. ¿Cuánto suman al cuadrado?',9,'1+4+4','1, 4 y 4.','La mejor recta es la que hace esto más pequeño.'),
to('Toca el punto con más error.',3,'El punto (4, 3)',di([[1,2],[2,4.2],[3,5.8],[4,3],[5,10.1],[6,12]],recta=[2,0],x=[0,7],y=[0,14]),'El que está más lejos de la recta, hacia arriba o hacia abajo.','La recta predice 8 y el dato es 3.'),
el('Un dato raro queda lejísimos de los demás. ¿Qué le hace a la recta?','La jala mucho',['La jala mucho','Nada','La vuelve curva'],'Su error al cuadrado es enorme.','Siempre grafica antes de confiar en una recta.')])
def nube2(s,n,seed):
  random.seed(seed);o=[]
  for i in range(n):
    x=random.uniform(1,9);o.append([round(x,1),round(2+1.4*x+random.gauss(0,s),1)])
  return o
NA,NB=nube2(.8,26,2),nube2(4.2,26,9)
ma,ba_,ra=ajuste(NA);mb,bb,rb=ajuste(NB)
lec('Qué tan buena es',[
I('La R² dice qué parte de la variación explica tu recta. Va de 0 a 1: cerca de 1, los puntos casi tocan la recta.',graf=[di(NA,f'R² de {ra:.2f}',recta=[round(ma,2),round(ba_,2)],alto=120,sin=1),di(NB,f'R² de {rb:.2f}',recta=[round(mb,2),round(bb,2)],alto=120,sin=1)]),
I('Con una sola variable, es la correlación al cuadrado. Una correlación de 0.5 suena bien, pero explica solo una cuarta parte.',fo='0.5² = 0.25')],[
nu('La correlación es 0.9. ¿Cuánto vale R²?',0.81,'.9**2','Al cuadrado.','Explica el 81 por ciento.',tol=.002),
nu('R² es 0.64 y la relación es positiva. ¿Cuál es la correlación?',0.8,'raiz(.64)','La raíz.','Y si la relación fuera negativa, sería −0.8.'),
el('Un modelo del precio de casas con los metros tiene R² de 0.6. ¿Qué dice?','Los metros explican 60 por ciento de la variación',['Los metros explican 60 por ciento de la variación','Acierta 60 por ciento de las casas','Las casas subieron 60 por ciento'],'R² habla de variación explicada.','El otro 40 es la zona, la edad, el estado de la casa.'),
el('¿Cuál tiene R² más alta?','La primera',['La primera','La segunda'],'¿Dónde están más pegados a la recta?','Menos dispersión alrededor de la recta.',graf=[di(NA,'Primera',recta=[round(ma,2),round(ba_,2)],alto=120,sin=1),di(NB,'Segunda',recta=[round(mb,2),round(bb,2)],alto=120,sin=1)]),
el('R² alta, ¿prueba que x causa y?','No',['No','Sí'],'Acuérdate de los helados.','La recta tampoco sabe de causas.'),
el('Para predecir el ánimo de la gente, un modelo da R² de 0.2. ¿Es malo?','Depende: en personas suele ser baja',['Depende: en personas suele ser baja','Sí, siempre debe pasar de 0.9'],'¿Es fácil predecir a las personas?','En física esperarías 0.99. Compara con tu área.')])
random.seed(5)
RB=[[x/2,round(random.gauss(0,1),2)] for x in range(2,20)]
RCU=[[x/2,round((x/2-5.2)**2*.28-1.9+random.gauss(0,.25),2)] for x in range(2,20)]
RAB=[[x/2,round(random.gauss(0,.12+.2*x/2),2)] for x in range(2,20)]
cero=dict(recta=[0,0],ex='predicción',ey='residuo',sin=1,alto=130)
lec('Los residuos',[
I('El residuo es lo real menos lo que predijo la recta. Si el modelo es bueno, los residuos parecen puro ruido alrededor de cero.',graf=di(RB,'Así se ve bien',**cero)),
I('Si ves una forma, al modelo le falta algo. Una U dice que la relación era curva. Un embudo dice que falla cada vez más.',graf=[di(RCU,'Forma de U',**{**cero,'alto':95}),di(RAB,'Forma de embudo',**{**cero,'alto':95})])],[
nu('El modelo predijo 40 y pasó 46. ¿Cuál es el residuo?',6,'46-40','Lo real menos lo predicho.','Positivo: el modelo se quedó corto.',neg=1),
nu('Predijo 100 y pasó 92. ¿Cuál es el residuo?',-8,'92-100','Lo real menos lo predicho.','Negativo: el modelo se pasó.',neg=1,si=[[8,'Revisa el orden: lo real menos lo predicho.']]),
el('¿Qué te dicen estos residuos?','La relación es curva',['La relación es curva','El modelo es perfecto','Faltan datos'],'Tienen forma de U.','Una recta no puede seguir una curva.',graf=di(RCU,**cero)),
el('¿Y estos?','Se ven bien, son ruido',['Se ven bien, son ruido','La relación es curva','Hay un embudo'],'¿Encuentras alguna forma?','No hay patrón: la recta hizo su trabajo.',graf=di(RB,**cero)),
el('El modelo falla por 100 pesos en casas baratas y por un millón en las caras. ¿Qué forma tienen los residuos?','Embudo',['Embudo','U','Ninguna'],'Se abren conforme avanzas.','A veces se arregla usando el logaritmo del precio.',graf=di(RAB,**cero)),
el('¿Cuánto suman los residuos de la mejor recta?','Cero',['Cero','Uno','Depende'],'Los de arriba y los de abajo se compensan.','Por eso se mide el error con cuadrados.')])
CR=[[1,75],[2,86],[3,95],[4,102],[5,108],[6,115]]
mc,bc,rc=ajuste(CR)
lec('Predecir con cuidado',[
I('Un bebé crece unos 8 centímetros por año. Si alargas esa recta, a los 40 años mediría casi 4 metros. Fuera de tus datos, la recta ya no sabe nada.',graf=di(CR,'Estatura por edad',recta=[round(mc,2),round(bc,2)],ex='años',ey='centímetros')),
I('Un modelo puede usar varias variables. Cada número dice cuánto cambia el resultado si lo demás se queda igual.',fo='renta = 2000 + 90 × metros + 500 × baños')],[
el('Tus datos van de 1 a 6 años. ¿Para qué edad es más segura la predicción?','4 años',['4 años','15 años','40 años'],'¿Cuál está dentro de tus datos?','Salirse del rango se llama extrapolar.'),
nu('renta = 2000 + 90 × metros + 500 × baños. ¿Cuánto cuesta uno de 50 metros con 1 baño?',7000,'2000+90*50+500','90 por 50, más 500, más 2,000.','4,500 más 500 más 2,000.',pre='$'),
nu('En ese modelo, ¿cuánto sube la renta por un baño más, con los mismos metros?',500,'500','Es el número que acompaña a baños.','“Con lo demás igual”: esa frase es la clave.',pre='$',fo='renta = 2000 + 90 × metros + 500 × baños'),
el('Agregas 50 variables y el modelo queda perfecto con tus datos, pero falla con los nuevos. ¿Qué pasó?','Se aprendió el ruido de memoria',['Se aprendió el ruido de memoria','Los datos nuevos están mal','Faltaron variables'],'Es como memorizar el examen del año pasado.','Se llama sobreajuste. Es el gran tema de machine learning.'),
el('¿Cómo sabes si un modelo predice bien de verdad?','Probándolo con datos que no ha visto',['Probándolo con datos que no ha visto','Mirando su R² en los mismos datos','Preguntándole a alguien'],'El examen debe tener preguntas nuevas.','Por eso siempre se aparta una parte de los datos.'),
el('El modelo dice que venderás 200 piezas, con un intervalo de 150 a 250. ¿Qué reportas?','200, entre 150 y 250',['200, entre 150 y 250','200 exactas','250, para ser optimista'],'¿Qué necesita saber quien decide?','Una predicción sin su margen es media predicción.',graf=iv([[150,250]],100,300,'Ventas esperadas',val=1))])
L.append(dict(id='est-i-jefe',nombre='Detrás de la cascada',intro=[],ej=[
nu('La desviación es 30 y tienes 225 datos. ¿Cuál es el error estándar?',2,'30/raiz(225)','30 entre la raíz de 225.','30 entre 15.'),
nu('El promedio es 120 con ese error de 2. ¿Dónde termina el intervalo de 95, por arriba? Usa 2.',124,'120+2*2','El promedio más dos errores.','De 116 a 124.'),
el('Tu meta era 115. Con el intervalo de 116 a 124, ¿la cumpliste?','Sí, todo el intervalo está arriba',['Sí, todo el intervalo está arriba','No se sabe, incluye 115'],'¿El 115 está adentro?','Queda fuera, por abajo.',graf=iv([[116,124]],110,130,real=115,rn='meta',igual=1,val=1)),
el('Prueba A/B con p de 0.3. ¿Qué concluyes?','No hay evidencia de que B sea mejor',['No hay evidencia de que B sea mejor','A y B son idénticos','B es 30 por ciento mejor'],'p es mayor que 0.05.','No demostrar una diferencia no demuestra que no exista.'),
nu('A convierte 10 por ciento y B 14. El error de la diferencia es 1.6 puntos. ¿Cuánto vale z?',2.5,'(14-10)/1.6','4 entre 1.6.','Pasa de 1.96: gana B.'),
mo('Mueve las colas hasta que el valor p sea de 1 por ciento.','colas',[1,3.2,.02,1.5],[['zc','z','',2],['colas','Valor p','%',1]],['colas',.9,1.1],'Se ponía en 2.58',cu(0,1,colas=1.5),'Es más lejos que 1.96.','2.58. El límite para los que quieren estar muy seguros.',ctl='z'),
nu('ventas = 20 + 4 × anuncios, y R² de 0.7. ¿Cuántas ventas esperas con 15 anuncios?',80,'20+4*15','4 por 15, más 20.','La R² dice que otras cosas también influyen.'),
el('Un estudio enorme halla p de 0.0001 y una mejora de 0.02 por ciento. ¿Qué dices?','Es real, pero no importa',['Es real, pero no importa','Hay que lanzarlo ya','Es falso'],'¿Qué tan seguro? ¿Qué tan grande?','¡Dominas la inferencia! Ya sabes dudar con números.')]))
for l in L:
  for i,y in enumerate(l['ej']): y['id']=f"{l['id']}-{i+1}"
json.dump(dict(motor='est',lecciones=L),open('../contenido/estadistica-intermedio.json','w'),ensure_ascii=False,separators=(',',':'))
print('potencia',PO)
