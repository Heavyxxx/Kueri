import json
L=[]
def lec(nombre,intro,ej): L.append(dict(id=f'est-b-{len(L)+1:02d}',nombre=nombre,intro=intro,ej=ej))
def I(t,**k): return dict(t=t,**k)
def el(pide,sol,op,pista,di,**k): return dict(tipo='elegir',pide=pide,sol=sol,op=op,pista=pista,di=di,**k)
def nu(pide,sol,c,pista,di,**k): return dict(tipo='numero',pide=pide,sol=sol,c=c,pista=pista,di=di,**k)
def to(pide,sol,era,graf,pista,di,**k): return dict(tipo='tocar',pide=pide,sol=sol,era=era,graf={**graf,'tq':1},pista=pista,di=di,**k)
def mo(pide,mueve,r,lee,meta,era,graf,pista,di,**k): return dict(tipo='mover',pide=pide,mueve=mueve,r=r,lee=lee,meta=meta,era=era,graf=graf,pista=pista,di=di,**k)
def ok(pide,sol,pista,di,mas=[],**k): return dict(tipo='ordenar',pide=pide,sol=sol,bl=sorted(sol+mas,key=lambda x:(hash_(x),x)),pista=pista,di=di,**k)
def hash_(x): return sum(ord(c)*(i*7+3) for i,c in enumerate(x))%17
def ba(c,v,t='',**k): return dict(t='barras',c=c,v=v,n0=t,**k)
def pu(d,a,b,t='',**k): return dict(t='puntos',d=d,min=a,max=b,n0=t,**k)
def hi(b,v,t='',**k): return dict(t='hist',b=b,v=v,n0=t,**k)
def ca(s,a,b,t='',**k): return dict(t='caja',s=s,min=a,max=b,n0=t,**k)
def di(d,t='',**k): return dict(t='disp',d=d,n0=t,**k)
def li(c,s,t='',**k): return dict(t='linea',c=c,s=s if isinstance(s[0],dict) else [dict(v=s)],n0=t,**k)
def cu(mu,sd,t='',**k): return dict(t='campana',mu=mu,sd=sd,n0=t,**k)
def ci(n,v,t='',**k): return dict(t='cien',n=n,v=v,n0=t,**k)
def bo(n,v,t='',**k): return dict(t='bolsa',n=n,v=v,n0=t,**k)
def tb(cols,filas,n=''): return dict(cols=cols,filas=filas,n=n)
ME=[['media','Promedio']];MM=[['media','Promedio'],['mediana','Mediana']]
CAF=tb(['bebida','tamaño','precio','minutos'],[['Café','chico',35,4],['Té','grande',40,3],['Chocolate','mediano',55,6],['Café','grande',50,5]],'pedidos')
# ---------- 1 Datos y gráficas
lec('Tipos de datos',[
I('La estadística sirve para sacar conclusiones con datos. Cada fila es un caso y cada columna es una variable. Esta es la cafetería de Lucía.',tb=CAF),
I('Hay dos tipos de variable. Las de categoría dicen de qué clase es algo, como la bebida. Las numéricas dicen cuánto, como el precio.',graf=ba(['Café','Té','Chocolate'],[12,7,5],'Bebidas pedidas'))],[
el('¿Qué tipo de variable es la bebida?','De categoría',['De categoría','Numérica'],'Café o té, ¿es una cantidad?','No puedes sacar el promedio de café y té.',tb=CAF),
el('¿Cuál de estas columnas es numérica?','minutos',['bebida','tamaño','minutos'],'¿Con cuál tiene sentido sumar?','Los minutos se pueden sumar y promediar.',tb=CAF),
nu('¿Cuántos casos hay en la tabla?',4,'4','Cada fila es un pedido.','Cuatro pedidos, cuatro casos.',tb=CAF,si=[[16,'Contaste celdas. Un caso es una fila completa.']]),
el('El código postal 04100 es un número. ¿Qué tipo de variable es?','De categoría',['Numérica','De categoría'],'¿Tiene sentido promediar códigos postales?','Parece número, pero solo es una etiqueta de lugar.'),
ok('El tamaño tiene un orden. Acomódalo de menor a mayor.',['chico','mediano','grande'],'Empieza por el más pequeño.','A esto se le llama categoría ordenada.',mas=['café']),
el('¿Qué pregunta se contesta con una variable numérica?','¿Cuánto tardan los pedidos?',['¿Cuánto tardan los pedidos?','¿Qué bebida prefieren?','¿De qué ciudad vienen?'],'Busca la que se responde con una cantidad.','“Cuánto” pide un número. “Cuál” pide una categoría.')])
lec('Población y muestra',[
I('La población son todos los que te interesan. Como casi nunca puedes preguntarles a todos, tomas una muestra: un grupo más pequeño.',graf=ci(['En la muestra','El resto'],[10,90],'100 clientes de la cafetería',gris=1)),
I('Una buena muestra se elige al azar, para que se parezca a la población. Si solo preguntas a tus amigos, el resultado sale chueco. A eso se le llama sesgo.',graf=ba(['Todos','Al azar','Tus amigos'],[40,42,85],'Porcentaje que prefiere café',u='%'))],[
el('Quieres saber qué opinan los 5,000 alumnos de una escuela y preguntas a 200. ¿Cuál es la población?','Los 5,000 alumnos',['Los 5,000 alumnos','Los 200 alumnos','Los que contestaron que sí'],'Son todos los que te interesan.','Los 200 son la muestra.'),
nu('Preguntaste a 200 de 5,000 alumnos. ¿Qué porcentaje es la muestra?',4,'200/5000*100','Divide 200 entre 5,000 y multiplica por 100.','Una muestra pequeña puede bastar, si se elige bien.',u='%'),
el('¿Cuál es la mejor forma de elegir 50 clientes?','Sortearlos entre todos',['Los primeros 50 del lunes','Sortearlos entre todos','Los que quieran contestar'],'Todos deben tener la misma oportunidad.','El azar evita que tú escojas sin darte cuenta.'),
el('Una encuesta por internet pregunta si la gente usa internet. ¿Qué problema tiene?','Deja fuera a quienes no lo usan',['Es demasiado larga','Deja fuera a quienes no lo usan','Tiene muchas respuestas'],'¿Quién puede contestarla?','Eso es sesgo de selección. Más respuestas no lo arreglan.'),
to('Toca la muestra que está sesgada.',2,'Solo gimnasio',ba(['Población','Al azar','Solo gimnasio'],[30,32,91],'Porcentaje que hace ejercicio',u='%'),'¿Cuál se aleja mucho de la población?','En un gimnasio casi todos hacen ejercicio.'),
el('¿Qué pasa si preguntas a 10,000 personas, pero mal elegidas?','El resultado sigue chueco',['Se corrige por ser muchas','El resultado sigue chueco','Se vuelve la población'],'El tamaño no quita el sesgo.','Es mejor una muestra chica y al azar que una enorme y sesgada.')])
B1=ba(['Café','Té','Chocolate','Jugo'],[20,8,12,10],'Ventas del lunes')
lec('Contar y comparar',[
I('Con categorías, lo primero es contar. A cuántas veces aparece cada una se le llama frecuencia, y se ve muy bien en barras.',graf=B1),
I('El porcentaje compara cada parte con el total: 20 de 50 es 20 entre 50, por 100. O sea, 40 por ciento.',graf=ci(['Café','Otras'],[20,30],'50 bebidas',gris=1),fo='20 ÷ 50 × 100 = 40%')],[
to('Toca la bebida que menos se vendió.',1,'Té',B1,'Busca la barra más baja.','La altura es la frecuencia.'),
nu('¿Cuántas bebidas se vendieron en total?',50,'20+8+12+10','Suma las cuatro barras.','El total es la base de cualquier porcentaje.',graf=B1),
nu('¿Qué porcentaje de las ventas fue chocolate?',24,'12/50*100','Divide 12 entre el total, que es 50, y multiplica por 100.','Casi una de cada cuatro.',graf=B1,u='%',si=[[12,'12 es la frecuencia. Falta compararla con el total de 50.']]),
el('¿Qué se puede afirmar con esta gráfica?','El café vendió el doble que el jugo',['El café vendió el doble que el jugo','El café es más barato','El jugo se vende poco siempre'],'Quédate solo con lo que se ve.','20 es el doble de 10. Lo demás no está en los datos.',graf=B1),
el('Una tienda vendió 30 cafés de 60 bebidas y otra 40 de 200. ¿En cuál es más popular el café?','En la primera',['En la primera','En la segunda','Igual en las dos'],'Calcula el porcentaje de cada una.','50 por ciento contra 20 por ciento. Para comparar grupos distintos usa porcentajes.',graf=[ba(['Tienda 1','Tienda 2'],[30,40],'Cafés vendidos')]),
nu('Si 35 por ciento de 400 clientes pide para llevar, ¿cuántos clientes son?',140,'.35*400','Multiplica 400 por 0.35.','Del porcentaje también puedes regresar a la cantidad.')])
H1=hi([0,2,4,6,8,10,12],[3,9,14,8,4,2],'Minutos de espera',eje='minutos',val=1)
lec('El histograma',[
I('Con números, contar uno por uno no ayuda. El histograma los junta en rangos del mismo ancho y muestra cuántos caen en cada uno.',graf=H1),
I('Lo importante es la forma: dónde se juntan los datos, si están muy regados y si hay una cola larga hacia un lado.',graf=hi(list(range(0,11)),[4,13,18,15,10,7,5,3,2,1],'Cola larga a la derecha'))],[
to('Toca el rango donde esperó más gente.',2,'De 4 a 6 minutos',hi([0,2,4,6,8,10,12],[3,9,14,8,4,2],'Minutos de espera',eje='minutos'),'Es la barra más alta.','Lo más común fue esperar entre 4 y 6 minutos.'),
nu('¿Cuántas personas esperaron 8 minutos o más?',6,'4+2','Suma las barras de 8 a 10 y de 10 a 12.','Cuatro y dos.',graf=H1),
el('¿En qué se distingue un histograma de una gráfica de barras?','Usa rangos de números',['Usa rangos de números','Siempre tiene más colores','Solo sirve para dinero'],'Fíjate en lo que hay debajo de las barras.','Por eso sus barras van pegadas: un rango empieza donde termina el otro.',graf=H1),
el('¿Cómo es esta distribución?','Con cola a la derecha',['Con cola a la derecha','Con cola a la izquierda','Pareja de los dos lados'],'La cola es el lado donde las barras se van haciendo chiquitas.','Los sueldos y los precios de casas suelen verse así.',graf=hi(list(range(0,11)),[10,19,15,11,7,5,3,2,1,1],'Sueldos')),
el('Hay dos montañas. ¿Qué puede significar?','Hay dos grupos mezclados',['Hay dos grupos mezclados','Los datos están mal','Falta ordenar los datos'],'Piensa en estaturas de niños y de adultos juntos.','Conviene separar los grupos y mirarlos aparte.',graf=hi(list(range(0,13)),[1,4,9,12,8,3,2,4,10,13,7,2],'Hora de llegada')),
nu('¿Qué porcentaje esperó menos de 4 minutos? Son 40 personas en total.',30,'(3+9)/40*100','Suma las dos primeras barras y divide entre 40.','12 de 40.',graf=H1,u='%')])
lec('La gráfica correcta',[
I('Cada pregunta tiene su gráfica. Las barras comparan categorías. La línea muestra cómo cambia algo con el tiempo.',graf=li(['Ene','Feb','Mar','Abr','May','Jun'],[20,24,22,30,34,41],'Ventas por mes')),
I('El histograma muestra cómo se reparte un número. Y los puntos muestran si dos números se mueven juntos.',graf=di([[1,3],[2,4],[3,4.5],[4,6],[5,6.5],[6,8],[7,8.2],[8,9.5]],'Horas de estudio y calificación',ex='horas',ey='calificación'))],[
el('¿Qué usas para ver las ventas de cada mes del año?','Una línea',['Una línea','Un histograma','Puntos sueltos'],'El tiempo avanza hacia la derecha.','La línea deja ver si sube o baja.'),
el('¿Qué usas para comparar las ventas de 5 sucursales?','Barras',['Barras','Una línea','Un histograma'],'Las sucursales son categorías.','Unirlas con una línea haría creer que hay un orden.'),
el('¿Qué usas para saber si el calor sube la venta de helados?','Puntos',['Puntos','Barras','Un histograma'],'Son dos números por cada día.','Cada día es un punto: temperatura y ventas.',graf=di([[18,20],[20,24],[22,31],[24,30],[26,42],[28,45],[30,55],[32,58]],'Cada punto es un día',ex='temperatura',ey='helados')),
to('Toca el mes en que las ventas bajaron.',2,'Marzo',li(['Ene','Feb','Mar','Abr','May','Jun'],[20,24,22,30,34,41],'Ventas por mes'),'Busca dónde la línea va hacia abajo.','De 24 a 22.'),
el('Este pastel tiene partes muy parecidas. ¿Qué gráfica lo dejaría más claro?','Barras ordenadas',['Barras ordenadas','Un pastel más grande','Una línea'],'Al ojo le cuesta comparar rebanadas.','En barras, la diferencia salta a la vista.',graf=dict(t='dona',c=['Norte','Sur','Centro','Oriente'],v=[26,24,27,23],n0='Ventas por zona',mudo=1)),
el('¿Qué usas para ver cómo se reparten las edades de tus clientes?','Un histograma',['Un histograma','Una línea','Un pastel'],'La edad es un número y quieres ver su forma.','Verás qué edades se juntan más.')])
# ---------- 2 El centro
lec('El promedio',[
I('Para sacar el promedio sumas todo y divides entre cuántos son. También se le llama media.',graf=pu([2,4,5,9],0,10,'Cafés por persona',media=1),fo='(2 + 4 + 5 + 9) ÷ 4 = 5'),
I('Es el punto de equilibrio: si los datos fueran pesitos sobre una regla, ahí se sostendría sin caerse.',graf=pu([1,2,3,10],0,10,'La regla se equilibra en 4',media=1))],[
nu('¿Cuál es el promedio de 4, 6 y 11?',7,'(4+6+11)/3','Suma los tres y divide entre 3.','21 entre 3.',graf=pu([4,6,11],0,12),si=[[21,'Esa es la suma. Falta dividir entre 3.'],[6,'Ese es el de en medio. Para el promedio suma y divide.']]),
mo('Mueve el planeta naranja hasta que el promedio sea 6.','punto',[0,12,1,1],ME,['media',5.99,6.01],'Se ponía en 10',pu([3,5,6],0,12,media=1),'Los otros suman 14. ¿Cuánto falta para llegar a 24, que es 6 por 4?','La suma debía ser 24.'),
el('Si todos los datos suben 5, ¿qué le pasa al promedio?','Sube 5',['Sube 5','No cambia','Se multiplica por 5'],'Toda la regla se mueve junta.','El equilibrio se mueve lo mismo que los datos.'),
nu('El promedio de 4 calificaciones es 8. ¿Cuánto suman?',32,'8*4','Es la cuenta al revés: promedio por cantidad.','Con el promedio y la cantidad recuperas la suma.'),
nu('Tienes 7, 8 y 9. ¿Cuánto necesitas en el cuarto examen para promediar 8.5?',10,'8.5*4-24','La suma debe ser 8.5 por 4.','34 menos 24.',si=[[8.5,'Con 8.5 el promedio sube un poco, pero no alcanza.']]),
el('¿Dónde está el promedio?','Más cerca de 2 que de 10',['Más cerca de 2 que de 10','Justo en 5','Más cerca de 10 que de 2'],'¿De qué lado hay más datos?','Tres pesitos juntos jalan más que uno.',graf=pu([1,2,2,10],0,11))])
lec('La mediana',[
I('La mediana es el dato de en medio cuando los ordenas. La mitad queda de un lado y la mitad del otro.',graf=pu([1,3,4,8,9],0,10,'Cinco datos, ordenados',mediana=1)),
I('Si la cantidad de datos es par, hay dos en medio: la mediana es el promedio de esos dos.',graf=pu([2,4,6,9],0,10,'Entre 4 y 6 está el 5',mediana=1))],[
ok('Primer paso: ordena los datos de menor a mayor.',['2','5','7','9','12'],'Empieza con el más pequeño.','Sin ordenar no hay mediana.'),
nu('¿Cuál es la mediana de 9, 2, 7, 5 y 12?',7,'7','Ordénalos y toma el tercero.','2, 5, 7, 9, 12. En medio está el 7.',graf=pu([9,2,7,5,12],0,13)),
nu('¿Y la mediana de 3, 4, 8 y 10?',6,'(4+8)/2','Hay dos en medio: 4 y 8. Promédialos.','La mediana no tiene que ser uno de los datos.',graf=pu([3,4,8,10],0,11)),
mo('Mueve el planeta naranja hasta que la mediana sea 7.','punto',[0,15,1,1],MM,['mediana',6.99,7.01],'Se ponía en 7',pu([3,5,9,11],0,15,mediana=1),'Con cinco datos, la mediana es el tercero.','El dato de en medio manda.'),
el('En 1, 2, 3, 4 y 5 cambias el 5 por 500. ¿Qué le pasa a la mediana?','No cambia',['No cambia','Sube mucho','Se vuelve 500'],'¿Cuál sigue siendo el de en medio?','Sigue siendo 3. Por eso resiste los datos exagerados.'),
el('La mediana de los sueldos es 9,000 pesos. ¿Qué significa?','La mitad gana 9,000 o menos',['La mitad gana 9,000 o menos','Todos ganan cerca de 9,000','El sueldo más común es 9,000'],'La mediana parte los datos a la mitad.','La otra mitad gana 9,000 o más.')])
MO=ba(['36','37','38','39','40'],[3,7,12,6,2],'Tallas vendidas')
lec('La moda y cuál usar',[
I('La moda es el valor que más se repite. Es la única que funciona con categorías: la bebida más pedida es una moda.',graf=ba(['Café','Té','Chocolate'],[12,7,5],'La moda es café',res=0)),
I('Con datos parejos, promedio y mediana quedan juntos. Con una cola larga, el promedio se va hacia la cola y la mediana se queda donde está la mayoría.',graf=hi(list(range(0,11)),[6,18,16,12,8,5,4,3,2,1],'Sueldos',linea=[[2.6,'mediana'],[3.3,'promedio']]))],[
to('Toca la talla que es la moda.',2,'38',MO,'La que más se repite.','Para surtir la tienda, la moda sirve más que el promedio.'),
el('¿Por qué no sirve el promedio de las tallas para hacer un pedido?','Puede dar una talla que no existe',['Puede dar una talla que no existe','Porque son muy pocas','Porque las tallas no son números'],'El promedio podría salir 37.9.','Una zapatería necesita saber cuál se vende más.',graf=MO),
el('Los precios de las casas tienen una cola larga hacia la derecha. ¿Cuál describe mejor una casa típica?','La mediana',['La mediana','El promedio','La más cara'],'Unas pocas mansiones jalan el promedio.','Por eso las noticias serias usan la mediana.',graf=hi(list(range(0,11)),[9,20,15,9,6,4,2,2,1,1],'Precio de casas')),
el('En esta gráfica, ¿cuál es mayor?','El promedio',['El promedio','La mediana','Son iguales'],'El promedio se va hacia la cola.','Cola a la derecha: promedio mayor que la mediana.',graf=hi(list(range(0,11)),[8,18,14,10,7,5,3,2,2,1])),
nu('¿Cuál es la moda de 4, 7, 7, 2, 4, 7 y 9?',7,'7','Cuenta cuántas veces sale cada uno.','El 7 sale tres veces.',graf=pu([4,7,7,2,4,7,9],0,10)),
el('¿Qué medida usas para el color de coche más vendido?','La moda',['La moda','La mediana','El promedio'],'¿Se pueden sumar colores?','Con categorías, solo la moda.')])
lec('Datos raros',[
I('Un dato raro, o atípico, está muy lejos de los demás. Mira cómo uno solo jala el promedio.',graf=[pu([4,5,5,6],0,20,'Sin el dato raro',media=1),pu([4,5,5,6,20],0,20,'Con el dato raro',media=1,res=4)]),
I('No lo borres sin pensar. Puede ser un error de dedo, o puede ser lo más interesante de tus datos.',graf=pu([3,4,4,5,5,6,19],0,20,'¿Error o descubrimiento?',res=6))],[
to('Toca el dato raro.',3,'18',pu([3,4,5,18,6,4],0,20,'Minutos de espera',eje='minutos'),'Está lejos de los demás.','¿Qué habrá pasado con ese pedido?'),
mo('Aleja el planeta naranja hasta que el promedio llegue a 8. Fíjate en la mediana.','punto',[0,25,1,5],MM,['media',7.99,8.3],'Se ponía en 20',pu([4,5,5,6],0,25,media=1,mediana=1),'Muévelo hacia la derecha.','El promedio subió 3 y la mediana sigue en 5.'),
el('En una tabla de edades aparece 230. ¿Qué haces?','Revisarlo, seguro es un error',['Revisarlo, seguro es un error','Dejarlo como está','Borrar toda la tabla'],'Nadie tiene 230 años.','Quizá era 23. Busca el dato original antes de corregir.'),
el('Una clienta gastó 10 veces más que las demás, y es verdad. ¿Qué haces?','Conservarla y decirlo en el reporte',['Conservarla y decirlo en el reporte','Borrarla para que no estorbe','Cambiar su gasto por el promedio'],'El dato es real.','Un dato real no se borra solo porque incomoda.'),
nu('Los datos son 10, 12, 11 y 47. ¿Cuál es la mediana?',11.5,'(11+12)/2','Ordena: 10, 11, 12, 47. Hay dos en medio.','El promedio es 20, muy lejos de la mayoría.',graf=pu([10,12,11,47],0,50),si=[[20,'Ese es el promedio. Busca el de en medio.']]),
el('¿Qué medida aguanta mejor los datos raros?','La mediana',['La mediana','El promedio','La suma'],'Una de ellas solo mira el lugar de en medio.','Se dice que la mediana es robusta.')])
lec('Promedio con pesos',[
I('A veces no todo vale igual. Si el examen vale 60 por ciento y las tareas 40, cada nota se multiplica por su peso antes de sumar.',tb=tb(['parte','nota','peso'],[['Examen',7,'60%'],['Tareas',10,'40%']]),fo='7 × 0.6 + 10 × 0.4 = 8.2'),
I('También pasa con los grupos: el que tiene más gente pesa más. No se vale promediar promedios así nada más.',tb=tb(['grupo','alumnos','promedio'],[['A',10,9],['B',30,7]]),fo='(9 × 10 + 7 × 30) ÷ 40 = 7.5')],[
nu('El examen vale 70 por ciento y las tareas 30. Sacaste 8 y 10. ¿Cuál es tu calificación?',8.6,'8*.7+10*.3','8 por 0.7, más 10 por 0.3.','Queda más cerca de la nota del examen.',si=[[9,'Ese es el promedio normal. Aquí el examen pesa más.']]),
nu('Compras 3 cuadernos de 20 pesos y 1 de 40. ¿Cuál es el precio promedio por cuaderno?',25,'(3*20+40)/4','Son 4 cuadernos. ¿Cuánto pagaste en total?','100 pesos entre 4.',pre='$',si=[[30,'Promediaste los precios, pero compraste 3 de uno y 1 del otro.']]),
el('El grupo A promedia 9 y el B promedia 7. ¿El promedio de todos es 8?','Solo si tienen la misma cantidad de alumnos',['Siempre','Solo si tienen la misma cantidad de alumnos','Nunca'],'El grupo más grande pesa más.','Con 10 y 30 alumnos, salía 7.5.'),
nu('En el turno de la mañana hay 100 clientes con propina promedio de 10 pesos. En la tarde hay 300, con promedio de 20. ¿Cuál es el promedio de todo el día?',17.5,'(100*10+300*20)/400','Suma todas las propinas y divide entre 400 clientes.','7,000 pesos entre 400.',pre='$',si=[[15,'La tarde tuvo el triple de clientes: pesa más.']]),
ok('Ordena los pasos para un promedio con pesos.',['Multiplicar cada dato por su peso','Sumar los resultados','Dividir entre la suma de los pesos'],'Primero cada dato se junta con su peso.','Si los pesos ya suman 1, el último paso no cambia nada.'),
el('Una película tiene 5 estrellas con 2 votos y otra 4.6 con 9,000. ¿En cuál confías más?','La de 9,000 votos',['La de 9,000 votos','La de 2 votos','Da igual'],'Piensa cuánta gente hay detrás de cada número.','Un promedio sin su cantidad de datos dice muy poco.')])
# ---------- 3 La dispersión
lec('Qué tan regados están',[
I('Dos grupos pueden tener el mismo promedio y ser muy distintos. Aquí los dos promedian 5.',graf=[pu([4,5,5,6],0,10,'Cafetería A: siempre parecido',media=1),pu([0,2,8,10],0,10,'Cafetería B: impredecible',media=1)]),
I('El rango es la forma más simple de medirlo: el mayor menos el menor.',graf=pu([2,3,5,7,9],0,10,'De 2 a 9'),fo='9 − 2 = 7')],[
nu('¿Cuál es el rango de estos tiempos?',12,'15-3','El mayor menos el menor.','15 menos 3.',graf=pu([3,6,7,9,15],0,16,'Minutos'),si=[[15,'Ese es el mayor. Falta restarle el menor.']]),
el('¿Qué cafetería escoges si tienes prisa y no quieres sorpresas?','La A',['La A','La B','Da igual'],'Las dos promedian 5 minutos. ¿Cuál varía menos?','Menos dispersión es más confianza.',graf=[pu([4,5,5,6],0,10,'A'),pu([0,2,8,10],0,10,'B')]),
mo('Mueve el planeta naranja hasta que el rango sea 10.','punto',[0,15,1,5],[['rango','Rango'],['media','Promedio']],['rango',9.9,10.1],'Se ponía en 12',pu([2,4,6,7],0,15),'El menor es 2. ¿Dónde debe estar el mayor?','12 menos 2.'),
el('¿Cuál es el problema del rango?','Depende solo de dos datos',['Depende solo de dos datos','Es difícil de calcular','No funciona con decimales'],'Solo mira el mayor y el menor.','Un solo dato raro lo dispara.'),
el('¿Qué grupo está más disperso?','El segundo',['El primero','El segundo','Están igual'],'¿En cuál están más separados los círculos?','El promedio es el mismo, pero la dispersión no.',graf=[pu([5,6,6,7,6],0,12,'Primero'),pu([1,3,6,9,11],0,12,'Segundo')]),
nu('Los precios van de 85 a 240 pesos. ¿Cuál es el rango?',155,'240-85','Resta.','Rápido, pero no dice nada de los de en medio.',pre='$')])
lec('La desviación estándar',[
I('La desviación estándar dice qué tan lejos del promedio está un dato típico. Primero mides la distancia de cada dato al promedio.',tb=tb(['dato','distancia a 5','al cuadrado'],[[2,-3,9],[4,-1,1],[5,0,0],[9,4,16]],'promedio: 5')),
I('Las distancias se elevan al cuadrado para que no se cancelen. Las promedias, y eso es la varianza. Su raíz es la desviación, que ya está en las unidades normales.',fo=['(9 + 1 + 0 + 16) ÷ 4 = 6.5','√6.5 = 2.55'],txt='Si tus datos son solo una muestra, se divide entre uno menos: aquí, entre 3.')],[
nu('Los datos son 2, 4 y 6. El promedio es 4. ¿Cuánto suman las distancias al cuadrado?',8,'(2-4)**2+0+(6-4)**2','−2, 0 y 2. Eleva cada una al cuadrado y suma.','4, 0 y 4.',graf=pu([2,4,6],0,8,media=1),si=[[0,'Sin elevar al cuadrado se cancelan. Por eso se elevan.'],[4,'Cada una vale 4, y son dos.']]),
el('¿Por qué se elevan al cuadrado las distancias?','Para que no se cancelen',['Para que no se cancelen','Para que sean más grandes','Por costumbre'],'¿Cuánto da −2 más 2?','Sin eso, siempre sumarían cero.'),
nu('La varianza de unos precios es 25. ¿Cuánto vale la desviación estándar?',5,'25**.5','Es la raíz cuadrada.','5 por 5 es 25.'),
mo('Acerca el planeta naranja hasta que la desviación baje a 2 o menos.','punto',[0,15,1,15],[['desv','Desviación'],['media','Promedio']],['desv',0,2.04],'Se ponía cerca de 5',pu([3,4,6,7],0,15,media=1),'Entre más cerca de los demás, menor es la desviación.','Datos juntos, desviación pequeña.'),
el('¿Cuánto vale la desviación de 5, 5, 5 y 5?','0',['0','5','1'],'¿Qué tan lejos está cada dato del promedio?','Nada varía. Cero dispersión.',graf=pu([5,5,5,5],0,10)),
ok('Ordena los pasos para sacar la desviación.',['Sacar el promedio','Restarlo a cada dato','Elevar al cuadrado','Promediar','Sacar la raíz'],'Todo empieza con el promedio, y la raíz va al final.','La computadora lo hace por ti, pero ahora sabes qué hace.')])
lec('Leer la desviación',[
I('El promedio dice dónde está el centro y la desviación dice qué tan ancho es el montón.',graf=cu(50,5,'Mismo promedio, otro ancho',otra=[50,11],min=15,max=85,marcas=[20,35,50,65,80],ley=['Desviación 5','Desviación 11'])),
I('Se suele escribir como 5 ± 1 minutos: normalmente entre 4 y 6. Para comparar cosas de tamaños distintos, divide la desviación entre el promedio.',fo='1 ÷ 5 = 20% del promedio')],[
el('¿Cuál curva tiene mayor desviación?','La morada',['La morada','La verde','Son iguales'],'Busca la más ancha.','Más ancha y más bajita: más dispersión.',graf=cu(50,6,otra=[50,12],min=15,max=85,marcas=[20,35,50,65,80],ley=['Verde','Morada'])),
mo('Mueve el control hasta que la curva tenga una desviación de 12.','sd',[3,15,1,4],[['sd','Desviación'],['mu','Promedio']],['sd',11.9,12.1],'Se ponía en 12',cu(50,4,min=10,max=90,marcas=[10,30,50,70,90],tope=3),'Entre más grande, más ancha.','El centro no se mueve. Solo cambia el ancho.',ctl='Desviación'),
nu('Un pedido tarda 8 minutos en promedio, con desviación de 2. Si es típico, ¿cuál es lo más que tarda?',10,'8+2','Suma una desviación al promedio.','Normalmente, entre 6 y 10 minutos.',u=' min'),
el('Dos proveedores tardan 3 días en promedio. Uno tiene desviación de 0.5 y otro de 4. ¿Cuál conviene?','El de 0.5',['El de 0.5','El de 4','Son iguales'],'¿Cuál cumple más parejo?','Con el otro, a veces esperas una semana.'),
el('¿En qué unidades está la desviación de unos precios en pesos?','En pesos',['En pesos','En pesos al cuadrado','En porcentaje'],'Para eso se saca la raíz al final.','La varianza sí queda en pesos al cuadrado, por eso se usa menos.'),
el('Un café cuesta 40 pesos con desviación de 10. Una computadora, 20,000 con desviación de 1,000. ¿Cuál precio varía más en proporción?','El café',['El café','La computadora','Igual'],'Divide cada desviación entre su promedio.','25 por ciento contra 5 por ciento.')])
Q=[2,4,5,7,8,10,12,15]
lec('Cuartiles y percentiles',[
I('Los cuartiles parten los datos ordenados en cuatro partes iguales. La mediana es el segundo cuartil.',graf=ca([dict(v=[0,20,50,75,100])],0,100,'Cada tramo guarda 25%',val=1)),
I('El percentil es más fino. Si estás en el percentil 90, superas al 90 por ciento. Así se leen las tablas de peso de los bebés y muchos exámenes.',graf=ci(['Debajo de ti','Tú y los demás'],[90,10],'Percentil 90',gris=1))],[
nu('¿Qué porcentaje de los datos queda debajo del tercer cuartil?',75,'75','Son tres de las cuatro partes.','25, 50 y 75.',u='%'),
el('Un niño está en el percentil 30 de estatura. ¿Qué significa?','Es más alto que 30 de cada 100',['Es más alto que 30 de cada 100','Mide 30 centímetros menos','Crece 30 por ciento más lento'],'El percentil cuenta cuántos quedan abajo.','De 100 niños de su edad, 30 miden menos que él.'),
nu('Estos son 8 datos ordenados. ¿Cuál es la mediana?',7.5,'(7+8)/2','Hay dos en medio: el cuarto y el quinto.','Entre 7 y 8.',graf=pu(Q,0,16)),
nu('Ahora la mitad de abajo: 2, 4, 5 y 7. ¿Cuál es su mediana? Ese es el primer cuartil.',4.5,'(4+5)/2','Entre 4 y 5.','La cuarta parte de los datos queda debajo.',graf=pu(Q[:4],0,16),txt='Hay varias formas de calcular cuartiles. Con pocos datos, la computadora puede dar un número un poco distinto.'),
el('El 95 por ciento de las páginas carga en 2 segundos o menos. ¿Cómo se dice?','El percentil 95 es 2 segundos',['El percentil 95 es 2 segundos','El promedio es 2 segundos','La mediana es 95'],'El percentil es el valor que deja abajo a ese porcentaje.','Así miden su velocidad las aplicaciones.'),
el('¿Qué percentil es la mediana?','El 50',['El 25','El 50','El 100'],'¿Cuántos datos deja abajo?','La mitad.')])
CJ=[dict(v=[10,18,24,32,50])]
lec('El diagrama de caja',[
I('Resume los datos en cinco números. La caja guarda a la mitad de en medio, la raya gruesa es la mediana y los bigotes llegan hasta los extremos.',graf=ca(CJ,0,60,'Minutos de entrega',val=1)),
I('Es ideal para comparar grupos. Los puntos sueltos son datos raros.',graf=ca([dict(n='Norte',v=[12,18,22,28,38],r=[55]),dict(n='Sur',v=[20,30,36,44,52])],0,60,'Minutos de entrega por zona'))],[
to('Toca la mediana.',2,'La raya gruesa de la caja',ca(CJ,0,60,'Minutos'),'Es la raya gruesa dentro de la caja.','La mitad de los pedidos tardó 24 minutos o menos.'),
nu('¿Cuánto mide la caja, del primer cuartil al tercero?',14,'32-18','32 menos 18.','Se llama rango intercuartil. No lo afectan los datos raros.',graf=ca(CJ,0,60,'Minutos',val=1),si=[[40,'Ese es el rango completo. Aquí solo la caja.']]),
el('¿Qué porcentaje de los datos está dentro de la caja?','50%',['25%','50%','100%'],'Va del cuartil 1 al 3.','La mitad de en medio.',graf=ca(CJ,0,60)),
el('¿Qué zona entrega más rápido, en general?','Norte',['Norte','Sur','Igual'],'Compara las medianas.','Su mediana es 22 contra 36.',graf=ca([dict(n='Norte',v=[12,18,22,28,38]),dict(n='Sur',v=[20,30,36,44,52])],0,60,'Minutos')),
el('¿Qué zona es más impredecible?','Sur',['Norte','Sur','Igual'],'¿Cuál caja es más ancha?','Caja ancha, más dispersión.',graf=ca([dict(n='Norte',v=[24,28,30,33,38]),dict(n='Sur',v=[8,18,30,45,58])],0,60,'Minutos')),
nu('Un dato es raro si pasa del tercer cuartil más 1.5 veces la caja. Con cuartiles de 20 y 30, ¿cuál es ese límite?',45,'30+1.5*(30-20)','La caja mide 10. Suma 1.5 por 10 al 30.','De ahí salen los puntos sueltos.',graf=ca([dict(v=[8,20,24,30,42],r=[52])],0,60))])
# ---------- 4 Probabilidad
P1=bo(['lisos','con anillo','con cráteres'],[5,3,2],'10 planetas en una bolsa')
lec('Qué es la probabilidad',[
I('La probabilidad va de 0 a 1. Cero es imposible y uno es seguro. Si todo tiene la misma oportunidad, divides los casos que buscas entre el total.',graf=P1,fo='con anillo: 3 ÷ 10 = 0.3'),
I('0.3 también se dice 30 por ciento, o 3 de cada 10. No promete nada para una sola vez: habla de lo que pasa a la larga.',graf=ci(['Con anillo','Otros'],[30,70],'Si sacaras 100 veces',gris=1))],[
nu('Sacas un planeta sin ver. ¿Cuál es la probabilidad de que tenga cráteres?',0.2,'2/10','Divide los que tienen cráteres entre el total.','2 de 10.',graf=P1,si=[[2,'Esos son los que hay. Divide entre 10.'],[20,'Como porcentaje está bien. Escríbelo de 0 a 1.']]),
el('¿Cuál es la probabilidad de que un dado normal caiga en 7?','0',['0','1','1/6'],'¿Existe esa cara?','Imposible es cero.'),
nu('¿Cuál es la probabilidad de que un dado caiga en número par? Escríbela de 0 a 1.',0.5,'3/6','Son 2, 4 y 6: tres de seis.','La mitad.',si=[[3,'Tres son los casos. Divide entre 6.'],[50,'Como porcentaje está bien. Escríbelo de 0 a 1.']]),
ok('Ordena de menos probable a más probable.',['Imposible','1 de cada 10','50%','0.8','Seguro'],'Pásalos todos a números de 0 a 1.','0, 0.1, 0.5, 0.8 y 1.'),
el('Hay 70 por ciento de probabilidad de lluvia y no llovió. ¿Estuvo mal el pronóstico?','No necesariamente',['No necesariamente','Sí, falló','Sí, debía ser 0'],'Quedaba 30 por ciento.','De 10 días así, en 3 no llueve.'),
el('¿Cuál de estos números no puede ser una probabilidad?','1.4',['0.05','1.4','1'],'¿Cuál es el máximo?','Nada es más seguro que seguro.')])
lec('Lo contrario y la suma',[
I('La probabilidad de que algo no pase es 1 menos la probabilidad de que pase.',graf=ci(['Llueve','No llueve'],[30,70],'100 días como hoy'),fo='1 − 0.3 = 0.7'),
I('Para “esto o aquello”, suma. Pero si pueden pasar juntos, resta lo que contaste dos veces.',tb=tb(['','casos'],[['Toma café',50],['Toma pan',40],['Las dos cosas',20]],'100 clientes'),fo='50 + 40 − 20 = 70')],[
nu('La probabilidad de que tu paquete llegue hoy es 0.85. ¿Y de que no llegue?',0.15,'1-.85','Resta de 1.','Las dos suman 1.'),
nu('En un dado, ¿cuál es la probabilidad de sacar 1 o 2? Escríbela con dos decimales.',0.33,'2/6','No pueden salir juntos: suma 1/6 más 1/6.','Un tercio.',tol=.011),
nu('De 100 clientes, 50 toman café, 40 pan y 20 las dos cosas. ¿Cuántos toman café o pan?',70,'50+40-20','A los 20 los contaste dos veces.','50 más 40, menos 20.',si=[[90,'Los que toman las dos cosas quedaron contados dos veces.']]),
el('¿Cuándo puedes sumar sin restar nada?','Cuando no pueden pasar juntos',['Cuando no pueden pasar juntos','Siempre','Cuando son mayores a 0.5'],'Como sacar 1 y 2 en el mismo tiro.','Se les llama sucesos excluyentes.'),
nu('Una bolsa tiene 5 lisos, 3 con anillo y 2 con cráteres. ¿Probabilidad de que no sea liso?',0.5,'1-5/10','Resta de 1, o suma los otros dos.','Los dos caminos dan lo mismo.',graf=P1),
el('La probabilidad de aprobar es 0.9. ¿Cuál es la de reprobar?','0.1',['0.1','0.9','0'],'Las dos deben sumar 1.','Uno de cada diez.')])
lec('Que pasen las dos cosas',[
I('Dos sucesos son independientes si uno no cambia al otro. Para que pasen los dos, multiplica.',graf=ci(['Las dos águilas','Lo demás'],[1,3],'Dos volados: AA, AS, SA, SS',gris=1),fo='0.5 × 0.5 = 0.25'),
I('Si sacas algo y no lo regresas, el segundo intento cambia. Ya no son independientes.',graf=bo(['lisos','con anillo'],[3,2],'Sacas dos, uno tras otro'),fo='anillo y anillo: 2/5 × 1/4 = 0.1')],[
nu('¿Cuál es la probabilidad de sacar águila tres veces seguidas?',0.125,'.5**3','0.5 por 0.5 por 0.5.','Una de cada ocho.',si=[[1.5,'Las sumaste. Aquí se multiplican.'],[0.25,'Esa es para dos volados.']],tol=.006),
el('Sacaste águila 5 veces seguidas. ¿Qué es más probable ahora?','Son iguales',['Águila','Sol','Son iguales'],'La moneda no tiene memoria.','Creer lo contrario se llama la falacia del jugador.'),
nu('Un pago falla 2 de cada 100 veces y el internet falla 10 de cada 100. Son independientes. ¿Probabilidad de que fallen los dos?',0.002,'.02*.1','0.02 por 0.1.','2 de cada 1,000.',tol=.0004,si=[[0.12,'Las sumaste. Para que pasen los dos, multiplica.']]),
el('¿Cuáles sucesos son independientes?','Tu volado y el de tu vecina',['Tu volado y el de tu vecina','Que llueva y que haya nubes','Estudiar y aprobar'],'¿Cuál par no se afecta entre sí?','En los otros, uno cambia la probabilidad del otro.'),
nu('Hay 3 planetas lisos y 2 con anillo. Sacas dos sin regresar. ¿Probabilidad de que los dos sean lisos?',0.3,'3/5*2/4','Primero 3 de 5. Luego quedan 2 de 4.','0.6 por 0.5.',graf=bo(['lisos','con anillo'],[3,2]),si=[[0.36,'Así sería si regresaras el primero a la bolsa.']]),
el('¿Qué es más probable?','Que alguien use lentes',['Que alguien use lentes','Que use lentes y toque el piano','Las dos igual'],'Pedir más condiciones nunca aumenta la probabilidad.','Todos los que cumplen las dos ya cumplen la primera.')])
TC=tb(['','compró','no compró','total'],[['vio el anuncio',30,70,100],['no lo vio',20,180,200],['total',50,250,300]],'300 visitas')
lec('Si ya sabes algo',[
I('La probabilidad cambia cuando tienes más información. Se llama condicional: la probabilidad de comprar, dado que vio el anuncio.',tb=TC,fo='30 ÷ 100 = 0.30'),
I('El truco es cambiar el total. Si ya sabes que vio el anuncio, solo cuentas esa fila.',graf=ba(['Vio anuncio','No lo vio'],[30,10],'Porcentaje que compró',u='%'))],[
nu('De quienes no vieron el anuncio, ¿qué porcentaje compró?',10,'20/200*100','Usa solo la segunda fila: 20 de 200.','El anuncio parece ayudar: 30 contra 10 por ciento.',tb=TC,u='%'),
nu('De quienes compraron, ¿qué porcentaje vio el anuncio?',60,'30/50*100','Ahora el total es la columna compró: 50.','Ojo: no es lo mismo que comprar si vio el anuncio.',tb=TC,u='%',si=[[30,'Esa es al revés: de los que vieron el anuncio, cuántos compraron.']]),
nu('¿Qué porcentaje de todas las visitas compró? Redondea a un decimal.',16.7,'50/300*100','50 de 300.','Sin condición, el total son todos.',tb=TC,u='%',tol=.1),
el('¿Es lo mismo “llueve si hay nubes” que “hay nubes si llueve”?','No',['No','Sí'],'Si llueve, seguro hay nubes. ¿Y al revés?','Voltear la condición es un error muy común.'),
el('Una prueba acierta 99 por ciento, pero la enfermedad la tiene 1 de cada 10,000. Sales positivo. ¿Qué es más probable?','Que sea una falsa alarma',['Que sea una falsa alarma','Que la tengas, 99 por ciento'],'De 10,000 sanos, 1 por ciento sale positivo por error: unos 100.','Un enfermo contra cien falsas alarmas. Por eso se repite la prueba.',graf=ci(['Enfermo','Falsas alarmas'],[1,100],'Los que salen positivo',col=20)),
el('¿Cómo se lee P(compra | anuncio)?','Comprar, dado que vio el anuncio',['Comprar, dado que vio el anuncio','Comprar o ver el anuncio','Comprar entre ver el anuncio'],'La rayita se lee “dado que”.','Lo de la derecha es lo que ya sabes.')])
import random
random.seed(8)
_v=[];_s=0
for _i in range(1,301):
  _s+=random.random()<.5
  if _i in range(4,301,4): _v.append(round(_s/_i*100,1))
VO=dict(t='linea',c=[str(i) for i in range(4,301,4)],s=[dict(v=_v)],desde=0,hasta=100,u='%',linea=[50,'50%'],fino=1,n0='Porcentaje de águilas')
lec('A la larga',[
I('Con pocos volados puede salir cualquier cosa. Con muchos, el porcentaje se acerca a 50. Es la ley de los grandes números.',graf=VO),
I('Por eso no te fíes de muestras muy pequeñas: varían mucho. Aquí, el porcentaje de águilas en grupos de 10 volados y de 1,000.',graf=[pu([20,30,40,40,50,60,70,80],0,100,'Grupos de 10'),pu([48,49,50,50,51,52],0,100,'Grupos de 1,000',r=7)])],[
el('¿En cuál es más fácil que salgan 80 por ciento de águilas?','En 10 volados',['En 10 volados','En 1,000 volados','Igual'],'Con pocos, el azar se nota más.','8 de 10 pasa a veces. 800 de 1,000, casi nunca.'),
el('La línea se acerca a 50. ¿Por qué?','Hay cada vez más volados',['Hay cada vez más volados','La moneda se cansa','Los soles compensan a las águilas'],'Nadie corrige nada: solo se diluye.','Lo raro del inicio pesa cada vez menos.',graf=VO),
nu('Un juego paga 10 pesos si cae 6 en el dado, y nada si no. A la larga, ¿cuánto ganas por tiro? Con dos decimales.',1.67,'10/6','10 por un sexto.','Se llama valor esperado. Si cuesta 2 pesos jugar, pierdes.',pre='$',tol=.011),
nu('Un seguro cobra 500 pesos. 1 de cada 100 clientes reclama 30,000. ¿Cuánto paga en promedio por cliente?',300,'30000/100','30,000 por 0.01.','Le quedan 200 por cliente. Así funcionan los seguros.',pre='$'),
el('Un restaurante nuevo tiene 5 estrellas con 3 reseñas. ¿Qué concluyes?','Faltan datos para saber',['Faltan datos para saber','Es el mejor de la ciudad','Las reseñas son falsas'],'¿Qué pasa con las muestras pequeñas?','Pueden ser sus primos. Espera a que haya más.'),
el('Un hospital pequeño y uno grande anotan los días en que nacen más de 60 por ciento de niñas. ¿Cuál tiene más días así?','El pequeño',['El pequeño','El grande','Igual'],'El pequeño tiene pocos nacimientos al día.','Las muestras pequeñas dan más resultados extremos.')])
# ---------- 5 Relaciones
N1=dict(marcas=[140,150,160,170,180,190,200],eje='centímetros')
lec('La curva normal',[
I('Muchas cosas se reparten en forma de campana: la mayoría cerca del promedio y pocos en los extremos. Como la estatura.',graf=cu(170,10,'Estatura',**N1)),
I('Tiene una regla fácil de recordar: 68 por ciento está a una desviación del promedio, 95 a dos y casi todos a tres.',graf=[cu(170,10,'A una desviación',de=160,a=180,area=1,**N1),cu(170,10,'A dos desviaciones',de=150,a=190,area='95%',**N1)])],[
nu('Promedio 170, desviación 10. ¿Qué porcentaje mide entre 160 y 180?',68,'68','Es una desviación hacia cada lado.','68, 95, 99.7.',graf=cu(170,10,'Estatura',de=160,a=180,**N1),u='%'),
mo('Mueve la línea hasta que quede 50 por ciento a la izquierda.','a',[142,198,1,150],[['area','A la izquierda','%']],['area',49.9,50.1],'Se ponía en 170',cu(170,10,'Estatura',**N1),'La campana es pareja de los dos lados.','En la normal, el promedio y la mediana son lo mismo.',ctl='Límite'),
nu('Promedio 100, desviación 15. ¿Hasta dónde llega el 95 por ciento, por arriba?',130,'100+2*15','Son dos desviaciones.','Entre 70 y 130.',graf=cu(100,15,'Puntaje',de=70,a=130,area='95%')),
mo('Mueve la línea hasta dejar solo el 16 por ciento a la derecha.','de',[142,198,1,160],[['area','A la derecha','%']],['area',15,17],'Se ponía en 180',cu(170,10,'Estatura',**N1),'Fuera de una desviación queda 32 por ciento, repartido en dos lados.','A una desviación del promedio: 180.',ctl='Límite'),
el('¿Cuál de estos no tiene forma de campana?','Los sueldos de un país',['Los sueldos de un país','La estatura de mujeres adultas','El peso de bolsas de 1 kilo'],'¿Cuál tiene una cola larga?','Pocos ganan muchísimo. No todo es normal.'),
nu('El 68 por ciento está a una desviación. ¿Qué porcentaje queda fuera, sumando los dos lados?',32,'100-68','Resta de 100.','16 de cada lado.',graf=cu(170,10,'Estatura',colas=1,**N1),u='%')])
lec('El valor z',[
I('El valor z dice a cuántas desviaciones del promedio está un dato. Positivo es arriba y negativo es abajo.',graf=cu(170,10,'Estatura',punto=185,pn='185 cm',**N1),fo='z = (185 − 170) ÷ 10 = 1.5'),
I('Así comparas cosas distintas. Un 80 en un examen difícil puede valer más que un 90 en uno fácil.',tb=tb(['examen','tu nota','promedio','desviación','z'],[['Historia',90,85,10,0.5],['Mate',80,60,10,2]]))],[
nu('El promedio es 50 y la desviación 5. ¿Cuál es el z de 60?',2,'(60-50)/5','Resta el promedio y divide entre la desviación.','Dos desviaciones arriba.',graf=cu(50,5,punto=60),neg=1,si=[[10,'Falta dividir entre la desviación.']]),
nu('Con los mismos datos, ¿cuál es el z de 45?',-1,'(45-50)/5','Está abajo del promedio: sale negativo.','Una desviación abajo.',graf=cu(50,5,punto=45),neg=1,si=[[1,'Está abajo del promedio. Usa el botón ± para el signo.']]),
mo('Pon el planeta donde z vale 1.5.','punto',[56,104,1,80],[['valor','Dato']],['valor',91.9,92.1],'Se ponía en 92',cu(80,8,'Promedio 80, desviación 8'),'1.5 desviaciones de 8 son 12.','80 más 12.',ctl='Dato'),
el('Ana sacó z de 1.2 en inglés y Leo z de 0.4 en mate. ¿A quién le fue mejor contra su grupo?','A Ana',['A Ana','A Leo','No se puede comparar'],'Para eso sirve z: pone todo en la misma medida.','Está más arriba de su promedio.'),
nu('Un dato tiene z de 2. El promedio es 30 y la desviación 4. ¿Cuánto vale?',38,'30+2*4','Es la cuenta al revés: promedio más z por desviación.','30 más 8.'),
el('¿Qué z ya se considera raro en una curva normal?','3.5',['0.5','1','3.5'],'Casi todos están a menos de tres desviaciones.','Fuera de 3 queda menos del 1 por ciento.',graf=cu(0,1,colas=3))])
def nube(r,n,s,m=1):
  random.seed(s);o=[]
  for _ in range(n):
    x=random.gauss(0,1);y=m*(r*x+(1-r*r)**.5*random.gauss(0,1));o.append([round(50+x*14,1),round(50+y*14,1)])
  return o
def cor(d):
  n=len(d);mx=sum(p[0] for p in d)/n;my=sum(p[1] for p in d)/n
  return sum((a-mx)*(b-my) for a,b in d)/(sum((a-mx)**2 for a,b in d)*sum((b-my)**2 for a,b in d))**.5
CF,CD,CN,C0=nube(.96,36,3),nube(.6,40,5),nube(.93,36,11,-1),nube(0,42,19)
SI=dict(sin=1)
lec('Correlación',[
I('La correlación dice si dos números se mueven juntos. Va de −1 a 1. Cerca de 1, cuando uno sube el otro también.',graf=[di(CF,'Fuerte y positiva: '+str(round(cor(CF),2)),**SI)]),
I('Cerca de −1, cuando uno sube el otro baja. Cerca de 0, no hay relación en línea recta.',graf=[di(CN,'Negativa: '+str(round(cor(CN),2)).replace('-','−'),alto=130,**SI),di(C0,'Casi nada: '+str(round(cor(C0),2)).replace('-','−'),alto=130,**SI)])],[
el('¿Qué correlación tiene esta nube?','Cerca de 1',['Cerca de 1','Cerca de 0','Cerca de −1'],'Los puntos suben hacia la derecha y casi hacen una línea.','Positiva y fuerte.',graf=di(nube(.97,34,21),**SI)),
el('¿Y esta?','Cerca de −1',['Cerca de 1','Cerca de 0','Cerca de −1'],'Cuando avanzas a la derecha, los puntos bajan.','Negativa no quiere decir débil.',graf=di(nube(.95,34,23,-1),**SI)),
el('¿Qué correlación esperas entre la talla de zapato y las horas de sueño?','Cerca de 0',['Cerca de 1','Cerca de 0','Cerca de −1'],'¿Una dice algo de la otra?','Sin relación, la nube no tiene dirección.',graf=di(C0,'Cada punto es una persona',**SI)),
to('Toca el punto que rompe el patrón.',7,'El punto de abajo a la derecha',di([[1,2],[2,3.1],[3,3.8],[4,5.2],[5,6],[6,7.1],[7,7.9],[8,1.5]],x=[0,9],y=[0,9]),'Todos suben, menos uno.','Un solo dato raro puede tirar la correlación.'),
ok('Ordena de la relación más débil a la más fuerte.',['0.1','−0.5','0.7','−0.95'],'La fuerza no depende del signo.','Lo que cuenta es qué tan lejos está de cero.'),
el('Estos puntos hacen una curva y la correlación sale 0. ¿Qué aprendes?','Hay que ver la gráfica, no solo el número',['Hay que ver la gráfica, no solo el número','No hay ninguna relación','La correlación está mal calculada'],'La correlación solo ve líneas rectas.','Primero grafica y después calcula.',graf=di([[x,round((x-5)**2*.35+1,2)] for x in range(0,11)],**SI))])
lec('No todo es causa',[
I('Cuando sube la venta de helados, suben los ahogados en las albercas. ¿El helado ahoga? No: el calor causa las dos cosas.',graf=di([[20,1],[25,2],[32,2],[40,3],[46,4],[55,4],[62,6],[70,6]],'Cada punto es un mes',ex='helados vendidos',ey='accidentes en albercas')),
I('A esa causa escondida se le llama variable de confusión. Para probar una causa se hace un experimento: dos grupos al azar, y a uno se le cambia una sola cosa.',graf=ba(['Con descuento','Sin descuento'],[18,12],'Porcentaje que compró',u='%'))],[
el('Las ciudades con más hospitales tienen más enfermos. ¿Por qué?','Son ciudades más grandes',['Son ciudades más grandes','Los hospitales enferman','Es una casualidad'],'Busca algo que explique las dos cosas.','La población es la variable de confusión.'),
el('Los niños con pies más grandes leen mejor. ¿Qué explica las dos cosas?','La edad',['La edad','Los zapatos','La escuela'],'¿Qué hace crecer los pies y también enseña a leer?','Compara niños de la misma edad y la relación desaparece.',graf=di(nube(.85,30,31),ex='talla de zapato',ey='nivel de lectura',**SI)),
el('¿Cómo pruebas que un botón verde vende más?','Mostrando verde o azul al azar',['Mostrando verde o azul al azar','Poniéndolo verde y viendo si suben las ventas','Preguntando a tus amigos'],'Los dos grupos deben ser iguales en todo lo demás.','Eso es una prueba A/B. La harás en el siguiente nivel.'),
el('Quienes desayunan tienen mejores calificaciones. ¿Qué puedes decir?','Hay relación, pero no sabemos la causa',['Hay relación, pero no sabemos la causa','Desayunar sube las calificaciones','Las buenas calificaciones dan hambre'],'Quizá en esas casas hay más tiempo o dinero.','La frase honesta es “se relaciona con”.'),
el('¿Por qué se reparten los grupos al azar en un experimento?','Para que se parezcan en todo lo demás',['Para que se parezcan en todo lo demás','Para que sea más rápido','Para que gane el mejor'],'Si tú los escoges, puedes meter diferencias sin querer.','Así, si algo cambia, fue por lo que tú moviste.'),
el('Una empresa subió su publicidad en diciembre y vendió más. ¿Fue la publicidad?','No se sabe: en diciembre siempre se vende más',['No se sabe: en diciembre siempre se vende más','Sí, claramente','No, la publicidad no sirve'],'¿Qué más pasa en diciembre?','Compara contra diciembre del año pasado, o haz un experimento.')])
TR=ba(['2025','2026'],[96,100],'Satisfacción, eje desde 95',desde=95,hasta=100.6);TR2=ba(['2025','2026'],[96,100],'La misma, eje desde 0')
lec('Gráficas que engañan',[
I('Mira los números de estas dos gráficas: son los mismos. En la primera, el eje empieza en 95 y un cambio pequeño parece enorme.',graf=[{**TR,'alto':150},{**TR2,'alto':150}]),
I('Otro truco es mostrar solo el pedazo que conviene. Pregunta siempre qué hay antes y después.',graf=[li(['Jun','Jul','Ago'],[40,46,52],'“¡Crecemos sin parar!”',alto=110),li(['Ene','Feb','Mar','Abr','May','Jun','Jul','Ago'],[90,84,75,62,50,40,46,52],'El año completo',alto=130)])],[
el('¿Qué está mal en esta gráfica?','El eje no empieza en 0',['El eje no empieza en 0','Usa pocos colores','Tiene muy pocas barras'],'Compara la altura con los números.','En barras, el eje siempre empieza en cero.',graf=ba(['Marca A','Marca B'],[51,53],'Preferencia',desde=50,hasta=53.4,u='%',eje=1)),
nu('Subió de 96 a 100. ¿Cuánto creció en porcentaje? Redondea a un decimal.',4.2,'4/96*100','El cambio, 4, entre lo que había, 96.','En la gráfica parecía cinco veces más.',graf=TR,u='%',tol=.1),
el('“9 de cada 10 dentistas la recomiendan.” ¿Qué preguntas primero?','¿A cuántos les preguntaron y cómo?',['¿A cuántos les preguntaron y cómo?','¿Qué sabor tiene?','¿Cuánto cuesta?'],'Piensa en la muestra.','Quizá eran 10, y elegidos por la marca.'),
el('Un producto pasó de 1 a 3 ventas. El anuncio dice “¡creció 200 por ciento!”. ¿Es mentira?','Es cierto, pero engaña',['Es cierto, pero engaña','Es mentira','Es honesto'],'2 ventas más, sobre 1.','Un porcentaje sobre un número pequeño impresiona sin decir mucho.'),
to('Toca el año en que de verdad hubo un cambio grande.',3,'2024',li(['2021','2022','2023','2024','2025'],[50,51,50,68,69],'Clientes',desde=0),'Busca el salto.','Ahí vale la pena preguntar qué pasó.'),
el('¿Qué hace honesta a una gráfica?','Eje claro, datos completos y fuente',['Eje claro, datos completos y fuente','Muchos colores y tres dimensiones','Que apoye tu idea'],'Quien la ve debe poder comprobarla.','Ahora nadie te engaña con una gráfica. Y tú tampoco lo harás.')])
L.append(dict(id='est-b-jefe',nombre='La cumbre del valle',intro=[],ej=[
nu('Tiempos de espera: 3, 4, 5, 6 y 22 minutos. ¿Cuál es el promedio?',8,'(3+4+5+6+22)/5','Suma y divide entre 5.','40 entre 5.',graf=pu([3,4,5,6,22],0,24,'Minutos')),
el('Con esos mismos datos, ¿qué número describe mejor la espera típica?','La mediana, 5',['La mediana, 5','El promedio, 8','El máximo, 22'],'Cuatro de cinco esperaron 6 o menos.','El 22 jaló el promedio.',graf=pu([3,4,5,6,22],0,24,media=1,mediana=1)),
el('¿Qué sucursal conviene copiar?','La B: rápida y pareja',['La A: tiene el récord','La B: rápida y pareja','Las dos son iguales'],'Mira la mediana y el ancho de la caja.','Mejor mediana y menos sorpresas.',graf=ca([dict(n='A',v=[5,20,32,45,58]),dict(n='B',v=[12,18,22,26,32])],0,60,'Minutos de entrega')),
nu('De 80 clientes, 60 compraron café y 24 de ellos también pan. De los que compraron café, ¿qué porcentaje llevó pan?',40,'24/60*100','El total ahora son los 60 del café.','Es una probabilidad condicional.',u='%',si=[[30,'Dividiste entre 80. La condición es que compraron café.']]),
mo('En la curva, mueve la línea hasta dejar 84 por ciento a la izquierda.','a',[52,148,1,80],[['area','A la izquierda','%']],['area',82.5,85.5],'Se ponía en 115',cu(100,15,'Puntaje'),'50 por ciento, más la mitad de 68.','Una desviación arriba del promedio.',ctl='Límite'),
nu('Promedio 200, desviación 25. ¿Cuál es el z de 150?',-2,'(150-200)/25','Resta y divide. Cuida el signo.','Dos desviaciones abajo.',neg=1,si=[[2,'Está abajo del promedio: es negativo.']]),
nu('La probabilidad de vender en una llamada es 0.2. ¿Cuál es la de no vender en dos llamadas seguidas?',0.64,'.8*.8','Primero la de no vender en una. Luego multiplica.','0.8 por 0.8.',si=[[0.04,'Esa es la de vender en las dos.'],[0.6,'No se restan. Se multiplican.']]),
el('Una app dice: “quienes usan Premium duermen mejor, así que Premium te hace dormir mejor”. ¿Cuál es el error?','Confunde relación con causa',['Confunde relación con causa','La muestra es muy grande','El promedio está mal'],'Quizá quien paga Premium ya cuidaba su sueño.','¡Dominas las bases! Ya piensas como estadístico.')]))
for l in L:
  for i,y in enumerate(l['ej']): y['id']=f"{l['id']}-{i+1}"
json.dump(dict(motor='est',lecciones=L),open('../contenido/estadistica-basico.json','w'),ensure_ascii=False,separators=(',',':'))
