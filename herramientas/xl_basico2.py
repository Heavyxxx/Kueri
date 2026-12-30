# lecciones 16 a 25
lec('Series y patrones',[
I('Excel sigue patrones. Escribe el primer valor y, abajo, una fórmula que use la celda de arriba. Al copiarla, la serie crece sola.',h=H([['semana','fecha'],[1,'2026-01-05'],[N,N],[N,N],[N,N]],fmt={'B':'d'}),en='A3',copia='A3:A5',fx='=A2+1')],[
fx('Continúa las fechas de semana en semana.',H([['semana','fecha'],[1,'2026-01-05'],[2,N],[3,N],[4,N]],fmt={'B':'d'}),'B3','=B2+7','La celda de arriba más 7 días.','Cambia la primera fecha y todas se mueven.',copia='B3:B5'),
fx('Ahorras el doble cada semana. Completa la serie.',H([['semana','ahorro'],[1,10],[2,N],[3,N],[4,N],[5,N]],fmt={'B':'$0'}),'B3','=B2*2','La de arriba por 2.','Crece despacio al principio y rapidísimo al final.',copia='B3:B6'),
fx('El número inicial y el paso están en D1 y D2. Haz la serie sin escribir números.',H([['serie','','inicio',100],[100,N,'paso',25],[N],[N],[N]]),'A3','=A2+$D$2','La de arriba más $D$2, que va fija.','Un solo cambio en el paso y la serie se rehace.',copia='A3:A5'),
nu('Una serie empieza en 5 y suma 3 cada vez. ¿Cuál es el cuarto número?',14,'5+3*3','5, 8, 11…','Para llegar al cuarto se dan 3 pasos, no 4.',si=[[17,'Contaste un paso de más: el primero ya es 5.']]),
el('En Excel escribes lunes y arrastras la esquina hacia abajo. ¿Qué sale?','martes, miércoles, jueves…',['martes, miércoles, jueves…','lunes, lunes, lunes…','Un error'],'Excel conoce los días y los meses.','También funciona con enero, o con Cliente 1.'),
fx('Numera las filas con el número de la fila menos 1. FILA() no hace falta: usa la de arriba.',H([['n.º','nombre'],[1,'Ana'],[N,'Leo'],[N,'Eva'],[N,'Mar']]),'A3','=A2+1','La celda de arriba más 1.','Si ordenas la tabla, estos números no siguen a la persona.',copia='A3:A5')],fn=['SUMA'])
CB=H([['producto','antes','ahora','cambio'],['Café',40,46,N],['Té',30,27,N],['Pan',16,20,N]],'Precios',fmt={'B':'$0','C':'$0'})
def CX(f): return H(CB['f'],'Precios',fmt={**CB['fmt'],'D':f})
lec('Medir un cambio',[
I('El cambio en pesos es ahora menos antes. El cambio en porcentaje divide eso entre lo de antes.',h=CX('%1'),en='D2',copia='D2:D4',fx='=(C2-B2)/B2')],[
fx('¿Cuántos pesos cambió cada precio?',CX('$0'),'D2','=C2-B2','Ahora menos antes.','El negativo significa que bajó.',copia='D2:D4'),
fx('¿Qué porcentaje cambió cada precio?',CX('%1'),'D2','=(C2-B2)/B2','La resta entre paréntesis, dividida entre lo de antes.','El pan subió 4 pesos, pero es el que más subió en porcentaje.',copia='D2:D4',no='Divide entre el precio de antes, y no olvides los paréntesis.'),
nu('Un precio sube de 50 a 65. ¿Qué porcentaje subió?',30,'(65-50)/50*100','La diferencia es 15. ¿15 de 50 qué parte es?','15 entre 50.',u='%',si=[[23,'Divide entre 50, el precio de antes.']]),
el('Algo sube 50% y luego baja 50%. ¿Cómo queda?','Más barato que al principio',['Más barato que al principio','Igual','Más caro'],'Prueba con 100: sube a 150 y luego baja la mitad de 150.','Queda en 75. Cada porcentaje se calcula sobre un número distinto.'),
fx('Marca los productos que subieron más de 10%. Escribe revisar, o nada.',CX('$'),'D2','=SI((C2-B2)/B2>10%,"revisar","")','El cambio en porcentaje, comparado con 10%.','El café subió 15% y el pan 25%.',copia='D2:D4',te=['"revisar"','""','10%']),
fx('Lo que cuesta ahora ya trae 15% de aumento. ¿Cuánto costaba antes?',H([['producto','ahora','antes'],['Café',46,N],['Té',34.5,N]],fmt={'B':'$','C':'$'}),'C2','=B2/(1+15%)','Para quitar un aumento se divide entre 1 más 15%.','Restarle 15% da otro número. Dividir es lo correcto.',copia='C2:C3',te=['15%'],no='Restar 15% no lo deshace. Divide entre 1+15%.')],fn=['SI','ABS'])
AC_=H([['mes','ventas','acumulado'],['ene',100,N],['feb',150,N],['mar',120,N],['abr',180,N]],'Ventas')
lec('Totales que se acumulan',[
I('Un acumulado suma desde el inicio hasta cada fila. El truco es fijar solo el comienzo del rango: $B$2:B2 crece al copiarse.',h=AC_,en='C2',copia='C2:C5',fx='=SUMA($B$2:B2)')],[
fx('Calcula el acumulado de cada mes.',AC_,'C2','=SUMA($B$2:B2)','SUMA($B$2:B2): el inicio fijo y el final libre.','El último siempre es igual al total.',copia='C2:C5'),
fx('¿Cuánto falta para la meta de 600 en cada mes? La meta está en E1.',H([['mes','ventas','falta','meta',600],['ene',100,N],['feb',150,N],['mar',120,N]],'Ventas'),'C2','=$E$1-SUMA($B$2:B2)','La meta fija menos el acumulado.','Se ve qué tan cerca vas.',copia='C2:C4'),
fx('¿Cuál fue el récord hasta cada mes?',H([['mes','ventas','récord'],['ene',100,N],['feb',150,N],['mar',120,N],['abr',180,N]],'Ventas'),'C2','=MAX($B$2:B2)','El mismo truco, con MAX.','Solo cambia cuando hay un nuevo máximo.',copia='C2:C5'),
fx('Lleva el saldo: el de arriba, más lo que entra, menos lo que sale.',H([['día','entra','sale','saldo'],['inicio',N,N,500],['lunes',200,50,N],['martes',0,120,N],['miércoles',300,80,N]],'Cuenta',fmt={'D':'$0'}),'D3','=D2+B3-C3','D2 más B3 menos C3.','Así se ve un estado de cuenta.',copia='D3:D5'),
fx('¿Qué parte del total llevas acumulada en cada mes?',H(AC_['f'],'Ventas',fmt={'C':'%'}),'C2','=SUMA($B$2:B2)/SUMA($B$2:$B$5)','El acumulado entre el total, con el total fijo.','Llega a 100% en el último.',copia='C2:C5'),
nu('El acumulado de marzo es 370 y el de febrero, 250. ¿Cuánto se vendió en marzo?',120,'370-250','Resta los dos acumulados.','Un acumulado también se puede desarmar.')],fn=['SUMA','MAX','MIN','PROMEDIO'])
AS=H([['alumno','lun','mar','mié','jue'],['Ana','x','x',N,'x'],['Leo','x',N,N,'x'],['Eva','x','x','x','x']],'Asistencia')
def AT(*c): return H([AS['f'][0]+list(c)]+[f+[N]*len(c) for f in AS['f'][1:]],'Asistencia')
lec('Listas y asistencia',[
I('Cada fila puede tener su propia cuenta. Aquí el rango va de lado: B2:E2 son los cuatro días de una persona.',h=AT('vino'),en='F2',copia='F2:F4',fx='=CONTARA(B2:E2)'),
I('CONTAR.BLANCO cuenta las celdas vacías.',h=AT('faltó'),en='F2',copia='F2:F4',fx='=CONTAR.BLANCO(B2:E2)')],[
fx('¿Cuántos días vino cada quien?',AT('vino'),'F2','=CONTARA(B2:E2)','CONTARA cuenta lo que no está vacío.','Un rango también puede ir de lado.',copia='F2:F4',otros={'C2':N,'D3':'x','D4':N}),
fx('¿Cuántos días faltó cada quien?',AT('faltó'),'F2','=CONTAR.BLANCO(B2:E2)','CONTAR.BLANCO y el rango de la fila.','Lo contrario de CONTARA.',copia='F2:F4',otros={'C2':N,'D3':'x','D4':N}),
fx('¿Qué porcentaje de asistencia tiene cada uno? Son 4 días.',H(AT('asistencia')['f'],'Asistencia',fmt={'F':'%'}),'F2','=CONTARA(B2:E2)/COLUMNAS(B2:E2)','Los que vino, entre 4 o entre COLUMNAS(B2:E2).','COLUMNAS cuenta las columnas del rango.',copia='F2:F4',otros={'C2':N,'D3':'x','D4':N}),
fx('Escribe aviso a quien faltó 2 días o más, y ok a los demás.',AT('estado'),'F2','=SI(CONTAR.BLANCO(B2:E2)>=2,"aviso","ok")','Un SI que revisa cuántas vacías hay.','Una lista que se revisa sola.',copia='F2:F4',te=['"aviso"','"ok"'],otros={'C2':N,'D3':'x','C3':'x','D4':N}),
el('Una celda tiene un espacio en blanco escrito. ¿CONTARA la cuenta?','Sí, porque no está vacía',['Sí, porque no está vacía','No','Da error'],'Un espacio también es un texto.','Es la razón más común de cuentas que no cuadran.'),
fx('¿Cuántos alumnos vinieron el lunes?',H(AS['f']+[['total',N,N,N,N]],'Asistencia'),'B5','=CONTARA(B2:B4)','Ahora hacia abajo. Se copia a la derecha.','Las dos direcciones en la misma hoja.',copia='B5:E5',otros={'B3':N,'D3':'x'})],fn=['CONTARA','CONTAR.BLANCO','COLUMNAS','SI'])
CT=H([['ciudad','producto','venta','','buscar','total'],['CDMX','Café',120,N,'CDMX',N],['Puebla','Té',80,N,'Puebla',N],['CDMX','Té',60,N,'Toluca',N],['Toluca','Café',150],['Puebla','Café',90]],'Ventas')
lec('Condiciones en una celda',[
I('En lugar de escribir "CDMX" dentro de la fórmula, apunta a una celda que lo diga. Cambias la celda y cambia la respuesta.',h=CT,en='F2',copia='F2:F4',fx='=SUMAR.SI($A$2:$A$6,E2,$C$2:$C$6)'),
I('Para comparar con un número que está en una celda, pega el signo con &. Así: ">"&D1.',h=H([['venta','','mínimo',100],[120],[80],[150],['cuántas',N]]),en='B5',fx='=CONTAR.SI(A2:A4,">"&D1)')],[
fx('Suma las ventas de cada ciudad de la lista.',CT,'F2','=SUMAR.SI($A$2:$A$6,E2,$C$2:$C$6)','La condición es E2. Los rangos van fijos.','Un tablero que contesta lo que le pidas.',copia='F2:F4'),
fx('¿Cuántas ventas hizo cada ciudad?',CT,'F2','=CONTAR.SI($A$2:$A$6,E2)','CONTAR.SI con el rango fijo y E2.','La misma idea, contando.',copia='F2:F4'),
fx('¿Cuál es la venta promedio de cada ciudad?',CT,'F2','=PROMEDIO.SI($A$2:$A$6,E2,$C$2:$C$6)','Es igual que SUMAR.SI, con PROMEDIO.SI.','Tres funciones, un solo molde.',copia='F2:F4'),
fx('Cuenta las ventas mayores al mínimo de D1.',H([['venta','','mínimo',100],[120],[80],[150],[95],['cuántas',N]]),'B6','=CONTAR.SI(A2:A5,">"&D1)','El signo entre comillas, luego & y la celda: ">"&D1','Si escribes ">D1" busca literalmente ese texto.',te=['">"&']),
el('¿Qué busca =CONTAR.SI(A2:A5,">D1")?','Textos, y no el valor de D1',['Textos, y no el valor de D1','Los mayores que la celda D1','Los iguales a D1'],'Lo que va entre comillas es texto tal cual.','Por eso el & va afuera de las comillas.'),
fx('¿Cuántos productos empiezan con ca? El asterisco vale por cualquier cosa.',H([['producto'],['café'],['té'],['canela'],['cacao'],['pan'],[N]]),'A7','=CONTAR.SI(A2:A6,"ca*")','"ca*" significa: ca y lo que sea.','Sirve también en SUMAR.SI y en BUSCARV.',te=['"ca*"'],otros={'A3':'caldo','A5':'limón'})],fn=['SUMAR.SI','CONTAR.SI','PROMEDIO.SI'])
NM=H([['nombre','apellido','completo'],['Ana','López',N],['Leo','Ruiz',N],['Eva','Mora',N]],'Lista')
lec('Unir y cambiar textos',[
I('El signo & pega textos. El espacio también hay que ponerlo, entre comillas.',h=NM,en='C2',copia='C2:C4',fx='=A2&" "&B2'),
I('MAYUSC, MINUSC y NOMPROPIO cambian las letras. LARGO cuenta cuántas hay.',h=H([['ciudad','arreglada'],['pueBLA',N],['TOLUCA',N]]),en='B2',copia='B2:B3',fx='=NOMPROPIO(A2)')],[
fx('Junta nombre y apellido con un espacio en medio.',NM,'C2','=A2&" "&B2','A2, luego " " y luego B2, unidos con &.','Los textos se pegan, no se suman.',copia='C2:C4',te=['" "']),
fx('Escribe primero el apellido, una coma y luego el nombre.',NM,'C2','=B2&", "&A2','B2&", "&A2','Como en las listas de la escuela.',copia='C2:C4',te=['", "']),
fx('Arregla las ciudades: primera letra mayúscula y las demás minúsculas.',H([['ciudad','arreglada'],['pueBLA',N],['TOLUCA',N],['mérida',N]]),'B2','=NOMPROPIO(A2)','La función es NOMPROPIO.','Trescientas ciudades en un segundo.',copia='B2:B4'),
fx('Crea la frase: Ana vendió 120. Usa el nombre y la venta.',H([['nombre','venta','frase'],['Ana',120,N],['Leo',95,N]]),'C2','=A2&" vendió "&B2','Pega A2, " vendió " y B2.','Un reporte que se escribe solo.',copia='C2:C3',te=['" vendió "']),
fx('Revisa que cada código tenga 5 caracteres. Escribe bien o mal.',H([['código','estado'],['AB123',N],['AB12',N],['XY900',N]]),'B2','=SI(LARGO(A2)=5,"bien","mal")','LARGO(A2) comparado con 5.','Una revisión sencilla que evita muchos errores.',copia='B2:B4',te=['"bien"','"mal"'],otros={'A2':'A1','A3':'ZZ999'}),
el('¿Qué da ="5"&"3"?','53',['53','8','Un error'],'El & pega.','Para sumar se usa +. Para pegar, &.')],fn=['MAYUSC','MINUSC','NOMPROPIO','LARGO','SI'])
lec('Fechas para empezar',[
I('En Excel puedes restar fechas: el resultado son días. HOY() siempre da la fecha de hoy.',h=H([['pedido','entrega','días'],['2026-03-02','2026-03-09',N]]),en='C2',fx='=B2-A2')],[
fx('¿Cuántos días duró cada viaje?',H([['salida','regreso','días'],['2026-04-01','2026-04-08',N],['2026-04-28','2026-05-02',N]]),'C2','=B2-A2','Regreso menos salida.','Excel sabe que abril tiene 30 días.',copia='C2:C3'),
fx('Tienes 15 días para pagar. ¿Cuándo vence cada recibo?',H([['recibo','vence'],['2026-01-20',N],['2026-02-18',N]],fmt={'B':'d'}),'B2','=A2+15','La fecha más 15.','Sumar un número a una fecha avanza esos días.',copia='B2:B3'),
fx('Saca el año de nacimiento.',H([['nació','año'],['2001-08-20',N],['1998-02-11',N]]),'B2','=AÑO(A2)','La función es AÑO.','También existen MES y DIA.',copia='B2:B3'),
fx('¿Cuántos días faltan para el evento desde la fecha de D1?',H([['evento','faltan','','2026-03-01'],['2026-03-15',N],['2026-04-10',N]]),'B2','=A2-$D$1','El evento menos $D$1, fijo.','En la vida real, en lugar de D1 pondrías HOY().',copia='B2:B3',otros={'D1':'2026-02-20'}),
fx('Escribe vencido si la fecha ya pasó según D1, y a tiempo si no.',H([['vence','estado','','2026-03-10'],['2026-03-05',N],['2026-03-20',N]]),'B2','=SI(A2<$D$1,"vencido","a tiempo")','Las fechas se comparan con < y >.','Antes es menor, después es mayor.',copia='B2:B3',te=['"vencido"','"a tiempo"'],otros={'D1':'2026-03-01'}),
el('Restas dos fechas y sale 07/01/1900. ¿Qué pasó?','La celda tiene formato de fecha',['La celda tiene formato de fecha','La resta está mal','Excel se quedó en 1900'],'El resultado es 7.','Cambia el formato a Número.')],fn=['AÑO','MES','DIA','HOY','SI'])
GV=['ene','feb','mar','abr','may'];GN=[120,135,128,160,190]
lec('Elegir una gráfica',[
I('Una gráfica contesta una pregunta. Para comparar cosas, columnas. Para ver el tiempo, una línea.',graf=ba(['Café','Té','Pan'],[120,80,150],'Ventas por producto')),
I('En Excel: selecciona la tabla con sus títulos y ve a Insertar. Con Alt+F1 sale una al instante.',graf=li(GV,GN,'Ventas por mes'))],[
el('Quieres mostrar cómo cambiaron las ventas en 24 meses.','Línea',['Línea','Pastel','Dispersión'],'El tiempo se lee de izquierda a derecha.','Con tantos meses, la línea se lee mejor que las columnas.'),
el('Quieres comparar las ventas de 8 productos con nombres largos.','Barras horizontales',['Barras horizontales','Pastel','Línea'],'Los nombres necesitan espacio para leerse.','De lado caben los nombres, y ordenadas de mayor a menor se leen en un segundo.'),
el('Quieres ver si el precio y las ventas se relacionan.','Dispersión',['Dispersión','Columnas','Pastel'],'Son dos números por cada producto.','Cada punto es un producto.'),
nu('¿Cuánto se vendió en abril, según la gráfica?',160,'160','Busca abr y lee su altura.','Leer es la mitad del trabajo.',graf=li(GV,GN,'Ventas por mes')),
el('¿Qué le quitarías a una gráfica?','El efecto 3D y la sombra',['El efecto 3D y la sombra','El título','Los nombres de los ejes'],'¿Qué no ayuda a entender?','Todo lo que no informa, estorba.'),
el('¿Cuál es el mejor título?','Mayo fue el mejor mes: 190 ventas',['Mayo fue el mejor mes: 190 ventas','Gráfica 1','Ventas'],'El título puede dar la conclusión.','Quien lee solo el título ya se llevó el mensaje.',graf=li(GV,GN))])
FO_=H([['producto','precio','piezas','total'],['Pan',18,10,'=B2*C2'],['Té',30,4,'=B3*C3'],['Café',45,6,'=B4*C4'],['total',N,N,'=SUMA(D2:D4)']],'Tienda',verf=['D2','D3','D4','D5'])
lec('Leer fórmulas de otros',[
I('Casi siempre recibes hojas hechas por alguien más. Presiona Ctrl+` y verás todas las fórmulas en lugar de los resultados.',h=FO_),
I('Para entender una fórmula larga, léela de adentro hacia afuera: primero los paréntesis más internos.',tb=dict(cols=['paso','parte'],filas=[[1,'SUMA(B2:B5)'],[2,'… / 4'],[3,'REDONDEAR(…, 1)']],n='=REDONDEAR(SUMA(B2:B5)/4,1)'))],[
nu('Según esta hoja, ¿cuánto vale D4?',270,'45*6','D4 es B4 por C4.','45 por 6.',h=FO_),
nu('¿Y cuánto vale D5?',570,'180+120+270','Suma D2, D3 y D4.','180 + 120 + 270.',h=FO_),
ce('¿Qué celda dejarías de cambiar a mano, porque es el total?',FO_,'D5','Busca la que tiene SUMA.','Si alguien escribe un número encima, la fórmula se pierde.'),
nu('=SI(SUMA(B2:B3)>40,10,20). Si B2 es 18 y B3 es 30, ¿qué da?',10,'10','18 más 30 es 48.','48 pasa de 40, así que da la primera opción.'),
fx('Esta fórmula funciona, pero es larga. Escríbela más corta con una función.',H([['mes','venta'],['ene',10],['feb',20],['mar',30],['abr',40],['promedio',N]]),'B6','=PROMEDIO(B2:B5)','(B2+B3+B4+B5)/4 es un promedio.','Corta, clara y aguanta que agregues filas.',usa='PROMEDIO|AVERAGE',mu='Da lo mismo. Ahora hazlo con PROMEDIO.'),
el('Encuentras =B2*1.16 en 200 celdas. ¿Qué mejorarías?','Poner el 16% en una celda con su nombre',['Poner el 16% en una celda con su nombre','Nada','Borrar la columna'],'¿Qué pasa si cambia el IVA?','Un número escondido en 200 fórmulas es un problema futuro.')],fn=['PROMEDIO','SUMA'])
GA=[['fecha','tipo','monto'],['2026-05-02','comida',250],['2026-05-05','transporte',80],['2026-05-09','comida',310],['2026-05-14','casa',2400],['2026-05-20','transporte',120],['2026-05-28','comida',190]]
GR=H([GA[0]+['','tipo','total','parte']]+[GA[1]+[N,'comida',N,N],GA[2]+[N,'transporte',N,N],GA[3]+[N,'casa',N,N],GA[4]+[N,'suma',N,N]]+GA[5:],'Gastos',fmt={'C':'$0','F':'$0','G':'%1'})
def G2(l): return H([f[:5]+[l[i-1] if 0<i<=len(l) else (f[5] if len(f)>5 else N),N] if len(f)>5 and i else f for i,f in enumerate(GR['f'])],'Gastos',fmt=GR['fmt'])
lec('Proyecto: control de gastos',[
I('Registras tus gastos conforme pasan, y a un lado se arma el resumen. Es una de las hojas más útiles que puedes tener.',h=GR)],[
fx('Suma lo gastado en cada tipo.',GR,'F2','=SUMAR.SI($B$2:$B$7,E2,$C$2:$C$7)','Busca E2 en los tipos y suma los montos. Rangos fijos.','El resumen se actualiza con cada gasto nuevo.',copia='F2:F4'),
fx('Saca la suma de los tres tipos.',G2([750,200,2400]),'F5','=SUMA(F2:F4)','SUMA de F2 a F4.','Debe dar lo mismo que sumar todos los montos.'),
fx('¿Qué parte del gasto es cada tipo?',G2([750,200,2400,3350]),'G2','=F2/$F$5','Cada total entre $F$5.','La casa se lleva casi tres cuartas partes.',copia='G2:G4'),
fx('¿Cuántas veces gastaste en cada tipo?',GR,'F2','=CONTAR.SI($B$2:$B$7,E2)','CONTAR.SI con E2.','Muchos gastos chicos también suman.',copia='F2:F4',fr='n'),
fx('Tu límite para comida es 700. Escribe cuidado si lo pasaste, y bien si no.',H([['tipo','total','límite','estado'],['comida',750,700,N],['transporte',200,300,N]],'Gastos',fmt={'B':'$0','C':'$0'}),'D2','=SI(B2>C2,"cuidado","bien")','Compara el total con el límite.','Una alerta que no se cansa.',copia='D2:D3',te=['"cuidado"','"bien"']),
el('¿Qué gráfica usarías para ver en qué se va tu dinero?','Barras ordenadas de mayor a menor',['Barras ordenadas de mayor a menor','Una línea','Una de dispersión'],'Comparas tres tipos.','Con esta hoja ya sabes más de tus gastos que la mayoría.',graf=ba(['casa','comida','transporte'],[2400,750,200],'Gastos de mayo'))],fn=['SUMAR.SI','CONTAR.SI','SUMA','SI'])
