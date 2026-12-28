from xl_ayuda import *
N=None
V=H([['producto','precio','piezas','total'],['Cuaderno',35,4,N],['Pluma',12,10,N],['Goma',8,5,N]],'Papelería',fmt={'B':'$','D':'$'})
def VD(t='Papelería',**k): return H([['producto','precio','piezas','total'],['Cuaderno',35,4,140],['Pluma',12,10,120],['Goma',8,5,40]],t,fmt={'B':'$','D':'$'},**k)
lec('Celdas, filas y columnas',[
I('Una hoja es una cuadrícula. Las columnas llevan letras y las filas llevan números. Cada cuadrito es una celda, y su nombre junta las dos: B3 es columna B, fila 3.',h=VD()),
I('Un grupo de celdas se llama rango. Se escribe con la primera, dos puntos y la última: B2:B4 son los tres precios.',h=VD(color=dict(r='B2:B4',t='regla',q='>0')))],[
ce('Toca la celda C3.',VD(),'C3','Columna C, fila 3.','La letra va primero.'),
ce('Toca la celda que guarda el precio de la goma.',VD(),'B4','Busca Goma y avanza a la columna precio.','B4 vale 8 pesos.'),
el('¿Qué celda dice Pluma?','A3',['A3','3A','B3'],'Letra de la columna y número de la fila.','Siempre letra y luego número.',h=VD()),
ce('Marca el rango con todas las piezas. Arrastra el dedo de la primera a la última.',VD(),'C2:C4','Van de C2 a C4, sin el título.','El título no cuenta como dato.'),
nu('¿Cuántas celdas tiene el rango A2:B4?',6,'3*2','Son 3 filas y 2 columnas.','Tres por dos.',si=[[2,'Esas son las esquinas. Cuenta todas las de en medio.']]),
el('¿Cómo se escribe el rango de los totales?','D2:D4',['D2:D4','D2-D4','D2,D4'],'La primera y la última, con dos puntos.','La coma separaría dos celdas sueltas.',h=VD())])
lec('Tu primera fórmula',[
I('Toda fórmula empieza con el signo =. En lugar de escribir los números, usas los nombres de las celdas. Así, si cambia el precio, el total se corrige solo.',h=V,en='D2',fx='=B2*C2'),
I('Los signos son + para sumar, − para restar, * para multiplicar y / para dividir. Los paréntesis se calculan primero.',h=H([['a','b','resultado'],[10,4,N]]),en='C2',fx='=(A2+B2)*2')],[
fx('Calcula el total de los cuadernos: precio por piezas. Toca las celdas para escribirlas.',V,'D2','=B2*C2','Escribe =, toca B2, luego * y toca C2.','Tu primera fórmula.',fr='$'),
fx('Calcula la ganancia: venta menos costo.',H([['venta','costo','ganancia'],[500,320,N]],'Ventas',fmt={'A':'$','B':'$','C':'$'}),'C2','=A2-B2','Resta B2 a A2.','Cambia la venta y la ganancia se mueve sola.'),
el('¿Qué pasa si escribes B2*C2 sin el signo =?','Se guarda como texto',['Se guarda como texto','Da el mismo resultado','Borra la celda'],'Excel necesita una señal para saber que es una cuenta.','Verás las letras tal cual en la celda.'),
fx('Tres personas dividen la cuenta. ¿Cuánto paga cada una?',H([['cuenta','personas','cada quien'],[480,3,N]],fmt={'A':'$','C':'$'}),'C2','=A2/B2','Divide A2 entre B2.','La diagonal es dividir.'),
fx('Saca el promedio de las dos notas usando paréntesis.',H([['tarea','examen','promedio'],[8,10,N]]),'C2','=(A2+B2)/2','Primero suma entre paréntesis y luego divide entre 2.','Sin paréntesis, solo se dividiría el examen.',no='Sin paréntesis, Excel divide antes de sumar.'),
nu('¿Cuánto da =10+2*3?',16,'10+2*3','La multiplicación va antes que la suma.','2 por 3 son 6, más 10.',si=[[36,'Primero se multiplica 2 por 3.']])])
G=H([['gasto','monto'],['Renta',4500],['Luz',380],['Internet',450],['Comida',2600],['Total',N]],'Gastos',fmt={'B':'$0'})
lec('SUMA',[
I('Sumar de una en una cansa. La función SUMA recibe un rango completo. Una función lleva su nombre y, entre paréntesis, lo que necesita.',h=G,en='B6',fx='=SUMA(B2:B5)')],[
fx('Suma todos los gastos.',G,'B6','=SUMA(B2:B5)','Escribe =SUMA( y arrastra de B2 a B5.','Con 4 filas o con 4,000, la fórmula es igual de corta.',usa='SUMA|SUM',mu='El resultado está bien. Ahora hazlo con SUMA.'),
el('¿Qué suma =SUMA(B2:B4)?','B2, B3 y B4',['B2, B3 y B4','Solo B2 y B4','Toda la columna B'],'Los dos puntos quieren decir “hasta”.','Todo lo que hay entre las dos esquinas.',h=G),
fx('Suma lo vendido el sábado y el domingo.',H([['día','venta'],['Viernes',900],['Sábado',1500],['Domingo',1200],['fin de semana',N]],'Ventas',fmt={'B':'$0'}),'B5','=SUMA(B3:B4)','El sábado está en B3 y el domingo en B4.','Puedes sumar solo un pedazo.'),
fx('Hay dos meses de ventas, uno en cada columna. Suma todo con un solo rango.',H([['tienda','enero','febrero'],['Norte',200,250],['Sur',300,280],['Total',N]],'Dos meses'),'B4','=SUMA(B2:C3)','El rango va de B2 a C3.','Un rango puede abarcar varias columnas.'),
fx('Corrige la fórmula: se quedó corta y no sumó la comida.',G,'B6','=SUMA(B2:B5)','El rango termina en B4 y debe llegar a B5.','Este error es comunísimo cuando agregas filas.',q='=SUMA(B2:B4)'),
fx('Te dieron 9,000 pesos. ¿Cuánto te queda después de los gastos?',H([['gasto','monto'],['Renta',4500],['Luz',380],['Comida',2600],['Ingreso',9000],['Sobra',N]],'Gastos',fmt={'B':'$0'}),'B6','=B5-SUMA(B2:B4)','Al ingreso réstale la suma.','Las funciones se combinan con cuentas normales.')],fn=['SUMA'])
C=H([['alumno','nota'],['Ana',9],['Leo',7],['Eva',10],['Mar',6],['resultado',N]],'Grupo')
lec('Promedio, máximo y mínimo',[
I('PROMEDIO, MAX y MIN funcionan igual que SUMA: les das un rango y contestan.',h=C,en='B6',fx='=PROMEDIO(B2:B5)')],[
fx('Saca el promedio del grupo.',C,'B6','=PROMEDIO(B2:B5)','=PROMEDIO( y el rango de las notas.','Se salta las celdas vacías y los textos.'),
fx('¿Cuál fue la nota más alta?',C,'B6','=MAX(B2:B5)','La función es MAX.','Con 500 alumnos sería imposible a ojo.'),
fx('¿Y la más baja?',C,'B6','=MIN(B2:B5)','La función es MIN.','MAX y MIN también sirven con fechas.'),
fx('¿Cuántos puntos hay entre la más alta y la más baja?',C,'B6','=MAX(B2:B5)-MIN(B2:B5)','Resta: MAX menos MIN.','Ese es el rango, el de estadística.'),
nu('Las celdas tienen 10, 20 y una vacía. ¿Cuánto da PROMEDIO?',15,'(10+20)/2','La vacía no cuenta.','30 entre 2, no entre 3.',si=[[10,'Una celda vacía no es un cero: no se cuenta.']]),
el('¿Qué pasa si en lugar de vacía la celda tiene un 0?','El promedio baja',['El promedio baja','No cambia','Marca error'],'El cero sí es un dato.','No es lo mismo “no hay dato” que “cero”.')],fn=['PROMEDIO','MAX','MIN','SUMA'])
K=H([['cliente','compra'],['Ana',150],['Leo',N],['Eva',90],['Mar','pendiente'],['resultado',N]],'Compras')
lec('Contar celdas',[
I('CONTAR cuenta solo los números. CONTARA cuenta todo lo que no esté vacío, también los textos.',h=K,en='B6',fx='=CONTAR(B2:B5)',txt='Hay dos números. CONTARA daría 3, porque también cuenta “pendiente”.')],[
fx('¿Cuántos clientes hay en la lista? Cuenta sus nombres.',K,'B6','=CONTARA(A2:A5)','Son textos: necesitas CONTARA.','La A de más es de “todas”.',no='CONTAR solo ve números. Para textos usa CONTARA.'),
fx('¿Cuántas compras ya tienen monto?',K,'B6','=CONTAR(B2:B5)','El monto es un número: usa CONTAR.','“Pendiente” no se cuenta.'),
fx('¿Cuántas celdas de compra están vacías?',K,'B6','=CONTAR.BLANCO(B2:B5)','=CONTAR.BLANCO( y el rango.','Así encuentras huecos en tus datos.'),
nu('Un rango tiene 5, “hola”, una vacía y 0. ¿Cuánto da CONTAR?',2,'2','Cuenta los números. El 0 también es número.','El 5 y el 0.',si=[[1,'El cero sí es un número.'],[3,'Eso daría CONTARA.']]),
fx('Calcula el promedio sin usar PROMEDIO: la suma entre la cuenta.',K,'B6','=SUMA(B2:B5)/CONTAR(B2:B5)','SUMA del rango, entre CONTAR del rango.','Así funciona PROMEDIO por dentro.'),
el('¿Cuál cuenta los nombres de una lista?','CONTARA',['CONTAR','CONTARA','SUMA'],'Los nombres son textos.','CONTAR daría 0.')],fn=['CONTAR','CONTARA','CONTAR.BLANCO','SUMA'])
lec('Copiar hacia abajo',[
I('Escribes la fórmula una vez y la copias hacia abajo. En cada fila, Excel mueve las celdas: en D2 dice B2*C2, en D3 dice B3*C3, y así.',h=V,en='D2',copia='D2:D4',fx='=B2*C2'),
I('En Excel se copia arrastrando la esquina de la celda. Aquí, las celdas rayadas se llenan solas con tu fórmula.',h=H([['nombre','ventas','bono'],['Ana',100,N],['Leo',250,N],['Eva',80,N]]),en='C2',copia='C2:C4',fx='=B2*2')],[
fx('Calcula el total de cada producto. Tu fórmula se copiará a las celdas rayadas.',V,'D2','=B2*C2','Escribe solo la de la primera fila.','Una fórmula, tres resultados.',copia='D2:D4',fr='$'),
el('En D2 escribes =B2+1 y la copias a D5. ¿Qué queda en D5?','=B5+1',['=B5+1','=B2+1','=B2+4'],'Bajaste 3 filas: la celda baja 3 también.','El 1 no se mueve, porque no es una celda.'),
fx('Calcula cuánto creció cada tienda: este año menos el pasado.',H([['tienda','2025','2026','cambio'],['Norte',300,360,N],['Sur',450,430,N],['Este',200,290,N]],'Tiendas'),'D2','=C2-B2','2026 menos 2025, en la fila 2.','El Sur salió negativo: vendió menos.',copia='D2:D4'),
el('Copias =A1+B1 una columna a la derecha. ¿Qué queda?','=B1+C1',['=B1+C1','=A2+B2','=A1+B1'],'Hacia la derecha cambian las letras.','Hacia abajo cambian los números.'),
fx('Junta nombre y apellido con el signo &. No olvides el espacio en medio, entre comillas.',H([['nombre','apellido','completo'],['Ana','López',N],['Leo','Ruiz',N]]),'C2','=A2&" "&B2','=A2&" "&B2','El signo & pega textos.',copia='C2:C3',te=['" "']),
fx('Lleva el saldo: el saldo anterior más lo que entra.',H([['día','entra','saldo'],['inicio',N,100],['lunes',50,N],['martes',80,N],['miércoles',20,N]],'Ahorro'),'C3','=C2+B3','El saldo de arriba más la entrada de la fila.','Cada fila usa el resultado de la anterior.',copia='C3:C5')])
IV=H([['producto','precio','con IVA','','IVA'],['Silla',800,N,N,.16],['Mesa',2500,N],['Lámpara',450,N]],'Muebles',fmt={'B':'$0','C':'$0','E':'%'})
lec('El signo $',[
I('El IVA está en una sola celda, E2. Al copiar hacia abajo, Excel buscaría E3 y E4, que están vacías. El signo $ la deja fija.',h=IV,en='C2',copia='C2:C4',fx='=B2*(1+$E$2)'),
I('$E$2 no se mueve nunca. E$2 fija solo la fila y $E2 solo la columna. En Excel se pone rápido con la tecla F4. Aquí, con el botón $.',tb=dict(cols=['escribes','al copiar abajo'],filas=[['E2','E3'],['$E$2','$E$2'],['E$2','E$2'],['$E2','$E3']],n=''))],[
fx('Calcula el precio en pesos. El tipo de cambio está en E2.',H([['artículo','dólares','pesos','','cambio'],['Libro',10,N,N,18.5],['Mouse',25,N],['Cable',6,N]],'Compras',fmt={'C':'$'}),'C2','=B2*$E$2','Fija E2 con el botón $.','B2 se mueve y $E$2 se queda.',copia='C2:C4'),
el('¿Cuál no cambia al copiarla a cualquier lado?','$B$3',['B3','$B$3','B$3'],'Necesita fijar letra y número.','Dos signos: columna y fila.'),
fx('Corrige: la primera fila sale bien y las demás en cero.',IV,'C2','=B2*(1+$E$2)','E2 se está moviendo. Fíjala.','El error más típico de Excel, resuelto.',copia='C2:C4',q='=B2*(1+E2)'),
fx('¿Qué parte del total vendió cada quien?',H([['nombre','ventas','parte'],['Ana',200,N],['Leo',300,N],['Eva',500,N],['Total',1000]],'Equipo',fmt={'C':'%'}),'C2','=B2/$B$5','Divide entre el total, y fija el total.','Todas las partes suman 100 por ciento.',copia='C2:C4'),
fx('Haz la tabla de multiplicar: el número de la izquierda por el de arriba. Se copia hacia abajo y hacia la derecha.',H([['',1,2,3],[1,N,N,N],[2,N,N,N],[3,N,N,N]],'Tablas'),'B2','=$A2*B$1','Fija la columna A y la fila 1: $A2 y B$1.','Con un solo $ en cada una llenas toda la tabla.',copia='B2:D4',no='El número de la izquierda siempre está en la columna A y el de arriba siempre en la fila 1.'),
el('Copias =C$4 dos filas abajo y una columna a la derecha. ¿Qué queda?','=D$4',['=D$4','=D$6','=C$4'],'El $ está antes del 4: la fila se queda.','La letra sí avanza.')])
lec('Porcentajes',[
I('Para Excel, 20% es 0.2. Para sacar el 20 por ciento de algo, multiplica. Para subirle 20 por ciento, multiplica por 1 más 20%.',h=H([['precio','descuento','pagas'],[500,.2,N]],fmt={'A':'$0','B':'%','C':'$0'}),en='C2',fx='=A2*(1-B2)')],[
fx('Calcula cuánto dinero es la propina.',H([['cuenta','propina','dinero'],[640,.15,N]],fmt={'A':'$0','B':'%','C':'$'}),'C2','=A2*B2','Cuenta por propina.','Multiplicar es sacar el porcentaje.'),
fx('Ahora calcula cuánto se paga en total, con la propina incluida.',H([['cuenta','propina','total'],[640,.15,N]],fmt={'A':'$0','B':'%','C':'$'}),'C2','=A2*(1+B2)','A la cuenta súmale su propina.','1 más 15% es todo más un pedacito.'),
fx('¿Cuánto creció cada mes, en porcentaje? El cambio entre lo que había antes.',H([['producto','enero','febrero','cambio'],['Té',200,250,N],['Café',400,380,N]],fmt={'D':'%1'}),'D2','=(C2-B2)/B2','Febrero menos enero, entre enero. Cuida los paréntesis.','25% y −5%.',copia='D2:D3'),
nu('Un precio de 200 sube 10 por ciento y luego baja 10 por ciento. ¿En cuánto queda?',198,'200*1.1*.9','Primero 220. El 10 por ciento de 220 es 22.','No regresa a 200: el segundo porcentaje se calcula sobre 220.',pre='$',si=[[200,'El segundo 10 por ciento es de 220, no de 200.']]),
fx('Pagaste 580 pesos con IVA de 16% incluido. ¿Cuánto costaba sin IVA?',H([['pagado','IVA','sin IVA'],[580,.16,N]],fmt={'A':'$','B':'%','C':'$'}),'C2','=A2/(1+B2)','Para deshacer una multiplicación, divide.','Restar 16% da otra cosa: 487.20.',no='Restar 16% no es lo mismo. Divide entre 1 más el IVA.'),
el('Una celda dice 0.075 y le pones formato de porcentaje. ¿Qué se ve?','7.5%',['7.5%','0.075%','75%'],'Se multiplica por 100 solo a la vista.','El formato cambia cómo se ve, no cuánto vale.')])
lec('Redondear',[
I('REDONDEAR recibe dos cosas: el número y cuántos decimales quieres. Van separadas por una coma.',h=H([['cuenta','personas','cada quien'],[500,3,N]]),en='C2',fx='=REDONDEAR(A2/B2,2)'),
I('REDONDEAR.MAS siempre sube y REDONDEAR.MENOS siempre baja. Si necesitas 2.1 cajas, compras 3.',h=H([['piezas','por caja','cajas'],[25,12,N]]),en='C2',fx='=REDONDEAR.MAS(A2/B2,0)')],[
fx('Redondea el promedio a 1 decimal.',H([['promedio','redondo'],[8.4667,N]]),'B2','=REDONDEAR(A2,1)','=REDONDEAR(número,decimales)','8.5.',usa='REDONDEAR|ROUND'),
fx('Caben 40 personas por camión. ¿Cuántos camiones necesitas?',H([['personas','por camión','camiones'],[130,40,N]]),'C2','=REDONDEAR.MAS(A2/B2,0)','No puedes dejar gente: redondea hacia arriba.','3.25 camiones son 4.'),
nu('¿Cuánto da =REDONDEAR(3.146,2)?',3.15,'round(3.146,2)','El tercer decimal es 6: sube.','Dos decimales.',tol=.001),
nu('¿Y =REDONDEAR(1287,-2)?',1300,'1300','Un número negativo redondea hacia las centenas.','Útil para reportes: “unos 1,300”.'),
el('Una celda vale 2.6 y su formato sin decimales muestra 3. Si la multiplicas por 10, ¿qué sale?','26',['26','30','25'],'El formato no cambia el valor.','Se ve 3, pero sigue valiendo 2.6.'),
fx('Calcula el total con IVA de 16% y redondéalo a pesos enteros.',H([['precio','total'],[349.9,N],[89.5,N]]),'B2','=REDONDEAR(A2*1.16,0)','Mete la cuenta dentro de REDONDEAR.','Una función puede recibir una cuenta completa.',copia='B2:B3')],fn=['REDONDEAR','REDONDEAR.MAS','REDONDEAR.MENOS'])
S=H([['alumno','nota','resultado'],['Ana',9,N],['Leo',5,N],['Eva',6,N]],'Grupo')
lec('Decidir con SI',[
I('SI hace una pregunta y elige. Lleva tres partes: la condición, qué poner si se cumple y qué poner si no. Los textos van entre comillas.',h=S,en='C2',copia='C2:C4',fx='=SI(B2>=6,"pasa","no pasa")')],[
fx('Escribe envío gratis si la compra es de 500 o más, y pagar envío si no.',H([['compra','envío'],[620,N],[300,N],[500,N]]),'B2','=SI(A2>=500,"envío gratis","pagar envío")','Tres partes separadas por comas. Usa >= para incluir el 500.','El 500 exacto también gana.',copia='B2:B4',te=['>=','"envío gratis"','"pagar envío"']),
el('¿Qué da =SI(3>5,"sí","no")?','no',['sí','no','FALSO'],'¿3 es mayor que 5?','No se cumple: toma la segunda opción.'),
fx('Da un bono de 1,000 a quien vendió más de 50 mil, y 0 a los demás.',H([['nombre','ventas','bono'],['Ana',72000,N],['Leo',50000,N]],fmt={'B':'$0','C':'$0'}),'C2','=SI(B2>50000,1000,0)','Los números van sin comillas y sin coma de miles.','“Más de” no incluye al 50 mil.',copia='C2:C3',no='Cuida que “más de 50 mil” no incluya al 50 mil exacto.'),
fx('Corrige: marca error porque a los textos les faltan comillas.',S,'C2','=SI(B2>=6,"pasa","no")','Encierra pasa y no entre comillas.','Sin comillas, Excel cree que son nombres de algo.',q='=SI(B2>=6,pasa,no)',te=['"']),
fx('Cobra 50 de recargo si el pago llegó tarde (más de 0 días). Suma el recargo al monto.',H([['monto','días tarde','a pagar'],[800,0,N],[600,3,N]],fmt={'A':'$0','C':'$0'}),'C2','=A2+SI(B2>0,50,0)','Al monto súmale un SI que dé 50 o 0.','SI puede ser parte de una cuenta.',copia='C2:C3'),
fx('Si la celda está vacía escribe falta, y si no escribe ok. Una celda vacía es igual a "".',H([['correo','estado'],['ana@x.mx',N],[N,N],['eva@x.mx',N]]),'B2','=SI(A2="","falta","ok")','Compara A2 con dos comillas juntas.','Muy útil para revisar formularios.',copia='B2:B4',te=['""','"falta"','"ok"'])],fn=['SI'])
lec('Varias condiciones',[
I('Y pide que se cumplan todas. O se conforma con una. Las dos van dentro del SI.',h=H([['nota','faltas','beca'],[9,1,N],[9,6,N],[7,0,N]]),en='C2',copia='C2:C4',fx='=SI(Y(A2>=9,B2<3),"sí","no")'),
I('Para más de dos resultados, mete un SI dentro de otro. Se lee de izquierda a derecha y gana la primera que se cumple.',h=H([['nota','letra'],[9.5,N],[8,N],[5,N]]),en='B2',copia='B2:B4',fx='=SI(A2>=9,"A",SI(A2>=6,"B","C"))')],[
el('¿Qué da =Y(5>3,2>4)?','FALSO',['VERDADERO','FALSO'],'Y necesita que se cumplan las dos.','La segunda falla.'),
fx('Hay descuento si es socio (sí) o si compra más de 1,000. Escribe sí o no.',H([['socio','compra','descuento'],['sí',200,N],['no',1500,N],['no',300,N]]),'C2','=SI(O(A2="sí",B2>1000),"sí","no")','Usa O con dos condiciones. El texto "sí" va entre comillas.','Con una basta.',copia='C2:C4',te=['"sí"','"no"']),
fx('Alerta: escribe pedir si hay menos de 10 piezas y el producto sigue activo (sí). Si no, escribe ok.',H([['producto','piezas','activo','alerta'],['Leche',4,'sí',N],['Pan',30,'sí',N],['Nata',2,'no',N]]),'D2','=SI(Y(B2<10,C2="sí"),"pedir","ok")','Y(piezas menor que 10, activo igual a "sí").','La nata tiene pocas, pero ya no se vende.',copia='D2:D4',te=['"sí"','"pedir"','"ok"']),
fx('Clasifica: grande si el pedido es de 100 o más, mediano si es de 20 o más, y chico si no.',H([['piezas','tamaño'],[150,N],[45,N],[8,N],[100,N]]),'B2','=SI(A2>=100,"grande",SI(A2>=20,"mediano","chico"))','El segundo SI ocupa el lugar del “si no”.','Empieza por el más exigente.',copia='B2:B5',te=['>=','"grande"','"mediano"','"chico"'],no='Pregunta primero por 100 y después por 20.'),
el('¿Qué da =SI(8>=6,"B",SI(8>=9,"A","C"))?','B',['A','B','C'],'Gana la primera que se cumple.','El orden importa.'),
el('Tienes que revisar 8 rangos. ¿Qué conviene más que 8 SI anidados?','Una tabla y buscar en ella',['Una tabla y buscar en ella','Escribirlos con cuidado','Hacerlo a mano'],'Piensa en quién la va a corregir después.','BUSCARV y BUSCARX: los verás en el siguiente nivel.')],fn=['SI','Y','O'])
T=H([['ciudad','producto','venta'],['CDMX','Café',120],['Puebla','Té',80],['CDMX','Té',60],['Toluca','Café',150],['CDMX','Café',90]],'Ventas')
TT=lambda c,**k:H(T['f']+[[c,N,N]],'Ventas',**k)
lec('Contar y sumar con condición',[
I('CONTAR.SI pregunta cuántas celdas cumplen algo. Le das el rango y la condición.',h=TT('de CDMX'),en='C7',fx='=CONTAR.SI(A2:A6,"CDMX")'),
I('SUMAR.SI recibe tres cosas: dónde buscar, qué buscar y qué sumar. Si la condición lleva un signo, va entre comillas: ">100".',h=TT('de CDMX'),en='C7',fx='=SUMAR.SI(A2:A6,"CDMX",C2:C6)')],[
fx('¿Cuántas ventas fueron de Té?',TT('de Té'),'C7','=CONTAR.SI(B2:B6,"Té")','Busca en la columna producto.','Un COUNT con WHERE.',te=['"Té"']),
fx('¿Cuánto dinero dejó el Café?',TT('de Café'),'C7','=SUMAR.SI(B2:B6,"Café",C2:C6)','Dónde busco, qué busco, qué sumo.','360 pesos en café.',te=['"Café"']),
fx('¿Cuántas ventas pasaron de 100 pesos?',TT('más de 100'),'C7','=CONTAR.SI(C2:C6,">100")','La condición con todo y signo va entre comillas.','">100", completo.',te=['">100"']),
fx('Haz el resumen por ciudad. La fórmula se copia, así que fija los rangos.',H([['ciudad','venta','','resumen','total'],['CDMX',120,N,'CDMX',N],['Puebla',80,N,'Puebla',N],['CDMX',60,N,'Toluca',N],['Toluca',150]],'Ventas'),'E2','=SUMAR.SI($A$2:$A$5,D2,$B$2:$B$5)','Lo que buscas es D2. Los dos rangos llevan $.','Una fórmula y todo el resumen.',copia='E2:E4'),
fx('¿Cuál es la venta promedio de CDMX?',TT('promedio'),'C7','=PROMEDIO.SI(A2:A6,"CDMX",C2:C6)','Igual que SUMAR.SI, pero con PROMEDIO.SI.','La misma forma, otra cuenta.',te=['"CDMX"']),
el('¿Qué cuenta =CONTAR.SI(A2:A6,"T*")?','Las que empiezan con T',['Las que empiezan con T','Las que dicen T*','Ninguna'],'El asterisco es un comodín.','Quiere decir “y lo que siga”.')],fn=['CONTAR.SI','SUMAR.SI','PROMEDIO.SI'])
O=H([['producto','ciudad','venta'],['Pan','CDMX',120],['Café','Puebla',340],['Té','CDMX',90],['Jugo','Toluca',210],['Agua','Puebla',60]],'Ventas')
lec('Ordenar y filtrar',[
I('Ordenar cambia el lugar de las filas. Filtrar esconde las que no quieres ver, pero no las borra. En Excel los dos están en la flechita del título.',h=O),
I('Al ordenar, cada fila se mueve completa. Si solo seleccionas una columna, puedes revolver tus datos: ten siempre la tabla completa.',tb=dict(cols=['acción','los datos'],filas=[['Ordenar','cambian de lugar'],['Filtrar','se esconden'],['Eliminar','se pierden']],n=''))],[
ta('Ordena la tabla por venta, de mayor a menor.',O,dict(o=[2,-1],f={}),'venta, de mayor a menor','Toca el título venta.','El café quedó arriba.'),
ta('Muestra solo las ventas de Puebla.',O,dict(o=None,f={'1':['Puebla']}),'ciudad: Puebla','Toca ciudad y elige Puebla.','Las demás siguen ahí, escondidas.'),
ta('Ordena los productos alfabéticamente.',O,dict(o=[0,1],f={}),'producto, A → Z','Toca producto y elige A → Z.','Fácil para buscar en una lista impresa.'),
ta('Muestra CDMX y Puebla, con la venta más alta primero.',O,dict(o=[2,-1],f={'1':['CDMX','Puebla']}),'ciudad: CDMX y Puebla; venta, de mayor a menor','Primero filtra la ciudad y luego ordena la venta.','Filtro y orden trabajan juntos.'),
el('Filtras la tabla y =SUMA(C2:C6) no cambia. ¿Por qué?','SUMA también cuenta lo escondido',['SUMA también cuenta lo escondido','El filtro está mal','Falta guardar'],'Filtrar solo esconde.','Para sumar lo visible existe SUBTOTALES.'),
el('Ordenaste solo la columna de nombres y no las demás. ¿Qué pasó?','Cada nombre quedó con datos de otra persona',['Cada nombre quedó con datos de otra persona','Nada grave','Se borraron las notas'],'Las filas dejaron de estar juntas.','Presiona Ctrl+Z de inmediato.')])
lec('Los errores de Excel',[
I('Un error no es un regaño, es una pista. Cada uno te dice qué revisar.',tb=dict(cols=['error','qué pasó'],filas=[['#¡DIV/0!','Dividiste entre cero o vacío'],['#¿NOMBRE?','Una palabra mal escrita'],['#¡VALOR!','Una cuenta con un texto'],['#¡REF!','La celda ya no existe'],['#N/D','No encontró el dato'],['#####','La columna es muy angosta']],n=''))],[
fx('Corrige el error de dedo.',C,'B6','=PROMEDIO(B2:B5)','Mira bien el nombre de la función.','#¿NOMBRE? casi siempre es ortografía.',q='=PROMEDO(B2:B5)'),
el('Aparece #¡REF! después de borrar una columna. ¿Por qué?','La fórmula usaba esa columna',['La fórmula usaba esa columna','El archivo se dañó','Falta internet'],'La celda a la que apuntaba ya no existe.','Deshaz con Ctrl+Z y cambia la fórmula primero.'),
ce('Toca la celda que provoca el error.',H([['producto','precio','piezas','total'],['Pan',10,3,'=B2*C2'],['Té',25,'dos','=B3*C3'],['Agua',12,5,'=B4*C4']]),'C3','El total de Té no salió. ¿Qué dato no es un número?','“dos” es un texto. Escribe 2.'),
el('La celda muestra ######. ¿Qué haces?','Ensanchar la columna',['Ensanchar la columna','Borrar la fórmula','Cambiar el número'],'El número no cabe.','El valor está bien, solo falta espacio.'),
fx('Evita el error: si las piezas son 0, escribe 0. Si no, divide.',H([['dinero','piezas','por pieza'],[300,10,N],[0,0,N]]),'C2','=SI(B2=0,0,A2/B2)','Pregunta primero si B2 es 0.','Prevenir es mejor que ver #¡DIV/0!.',copia='C2:C3'),
el('En la celda B5 escribes =SUMA(B2:B5). ¿Qué pasa?','Se suma a sí misma: referencia circular',['Se suma a sí misma: referencia circular','Da el doble','Funciona bien'],'B5 está dentro de su propio rango.','Excel te avisa. El rango debe terminar en B4.')],fn=['SI','PROMEDIO','SUMA'])
P=H([['mes','ingresos','gastos','ahorro','¿meta?'],['Enero',12000,9500,N,N],['Febrero',12000,11200,N,N],['Marzo',13500,10000,N,N]],'Mi presupuesto',fmt={'B':'$0','C':'$0','D':'$0'})
PA=H([['mes','ingresos','gastos','ahorro','¿meta?'],['Enero',12000,9500,'=B2-C2',N],['Febrero',12000,11200,'=B3-C3',N],['Marzo',13500,10000,'=B4-C4',N],['Total',N,N,N,N]],'Mi presupuesto',fmt={'B':'$0','C':'$0','D':'$0'})
lec('Proyecto: tu presupuesto',[
I('Vas a armar un presupuesto de verdad. Con lo que sabes, cada pregunta es una fórmula corta.',h=P)],[
fx('Calcula el ahorro de cada mes.',P,'D2','=B2-C2','Ingresos menos gastos.','Se llenó toda la columna.',copia='D2:D4'),
fx('Saca los totales de ingresos, gastos y ahorro. La fórmula se copia hacia la derecha.',PA,'B5','=SUMA(B2:B4)','Suma la columna B. Al copiarla cambia la letra.','Ahora el rango se movió de columna.',copia='B5:D5'),
fx('La meta es ahorrar 2,000 o más. Escribe sí o no en cada mes.',PA,'E2','=SI(D2>=2000,"sí","no")','Compara D2 con 2000.','Febrero no llegó.',copia='E2:E4',te=['>=','"sí"','"no"']),
fx('¿Qué parte de tus ingresos ahorraste cada mes? En porcentaje.',H([['mes','ingresos','ahorro','parte'],['Enero',12000,2500,N],['Febrero',12000,800,N],['Marzo',13500,3500,N]],'Mi presupuesto',fmt={'B':'$0','C':'$0','D':'%1'}),'D2','=C2/B2','Ahorro entre ingresos.','Una buena meta es 10 a 20 por ciento.',copia='D2:D4'),
fx('¿Cuántos meses cumpliste la meta?',H([['mes','ahorro','¿meta?'],['Enero',2500,'sí'],['Febrero',800,'no'],['Marzo',3500,'sí'],['cumplidos',N,N]],'Mi presupuesto'),'C5','=CONTAR.SI(C2:C4,"sí")','Cuenta los "sí".','Dos de tres.',te=['"sí"']),
el('¿Qué gráfica muestra mejor cómo cambió tu ahorro cada mes?','Una de línea o de columnas',['Una de línea o de columnas','Un pastel','Una de dispersión'],'El tiempo va de izquierda a derecha.','En Excel: selecciona la tabla y presiona Alt+F1.',graf=ba(['Enero','Febrero','Marzo'],[2500,800,3500],'Ahorro',pre='$'))],fn=['SUMA','SI','CONTAR.SI'])
Z=H([['vendedor','zona','ventas','meta','bono'],['Ana','Norte',5200,5000,N],['Leo','Sur',3900,4500,N],['Eva','Norte',6100,5000,N],['Mar','Sur',4700,4500,N]],'Equipo',fmt={'C':'$0','D':'$0','E':'$0'})
Z2=H(Z['f']+[['resultado',N,N,N,N]],'Equipo',fmt=Z['fmt'])
exec(open('xl_basico2.py').read())
L.append(dict(id='xl-b-jefe',nombre='El molino mayor',intro=[],ej=[
fx('Suma todas las ventas del equipo.',Z2,'C6','=SUMA(C2:C5)','SUMA de C2 a C5.','Calentamiento.'),
fx('Da 5% de sus ventas a quien llegó a su meta, y 0 a los demás.',Z,'E2','=SI(C2>=D2,C2*5%,0)','Compara C2 con D2. Si cumple, C2 por 5%.','Cada quien contra su propia meta.',copia='E2:E5',te=['>=','5%']),
fx('¿Cuánto vendió la zona Norte?',Z2,'C6','=SUMAR.SI(B2:B5,"Norte",C2:C5)','Dónde, qué, y qué sumar.','Ana y Eva.',te=['"Norte"']),
fx('¿Qué parte de las ventas hizo cada quien? El total está en C6.',H([['vendedor','zona','ventas','parte'],['Ana','Norte',5200,N],['Leo','Sur',3900,N],['Eva','Norte',6100,N],['Total',N,'=SUMA(C2:C4)']],'Equipo',fmt={'C':'$0','D':'%1'}),'D2','=C2/$C$5','Fija el total con $.','El signo $ te salvó.',copia='D2:D4') ,
ta('Muestra la zona Sur, de mayor a menor venta.',H([r[:4] for r in Z['f']],'Equipo',fmt=Z['fmt']),dict(o=[2,-1],f={'1':['Sur']}),'zona: Sur; ventas, de mayor a menor','Filtra zona y ordena ventas.','Dos filas, bien ordenadas.'),
fx('Redondea el promedio de ventas a pesos enteros.',Z2,'C6','=REDONDEAR(PROMEDIO(C2:C5),0)','Mete PROMEDIO dentro de REDONDEAR.','Una función dentro de otra.',fr='$0'),
fx('¿Cuántas personas pasaron de 4,500?',Z2,'C6','=CONTAR.SI(C2:C5,">4500")','La condición va entre comillas.','Tres.',te=['">4500"']),
fx('Clasifica: estrella si vendió 6,000 o más, bien si llegó a 4,500, y apoyo si no.',H([['vendedor','ventas','nivel'],['Ana',5200,N],['Leo',3900,N],['Eva',6100,N]],'Equipo'),'C2','=SI(B2>=6000,"estrella",SI(B2>=4500,"bien","apoyo"))','Un SI dentro de otro, empezando por el más alto.','¡Dominas Excel básico!',copia='C2:C4',te=['>=','"estrella"','"bien"','"apoyo"'])]))
L[-1]['ej'][3]['pide']='¿Qué parte de las ventas hizo cada quien? El total está en C5.'
for e in L[-1]['ej']:
  if e['tipo']=='formula': e['fn']=['SUMA','SI','SUMAR.SI','CONTAR.SI','PROMEDIO','REDONDEAR']
fin('excel-basico.json')
