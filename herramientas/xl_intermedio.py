from xl_ayuda import *
PRE[0]='xl-i-'
N=None
CAT={'Precios':H([['clave','producto','precio'],['A1','Café',45],['B2','Té',30],['C3','Pan',18],['D4','Jugo',35]],'Precios',fmt={'C':'$0'})}
CA=H([['clave','producto','precio'],['A1','Café',45],['B2','Té',30],['C3','Pan',18],['','',''],['C3',N,N]],'Menú',fmt={'C':'$0'})
PE=H([['pedido','clave','piezas','precio'],[1,'B2',3,N],[2,'A1',1,N],[3,'C3',5,N]],'Pedidos',otras=CAT,fmt={'D':'$0'})
lec('BUSCARV',[
I('BUSCARV busca un dato en la primera columna de una tabla y te trae otro de la misma fila. Lleva cuatro partes: qué buscas, dónde, el número de columna y FALSO para que sea exacto.',h=CA,en='B6',fx='=BUSCARV(A6,A2:C4,2,FALSO)'),
I('La tabla puede estar en otra hoja. Se escribe el nombre de la hoja, un signo ! y el rango. Toca las pestañas de abajo para ir y venir.',h=PE,en='D2',copia='D2:D4',fx='=BUSCARV(B2,Precios!$A$2:$C$5,3,FALSO)')],[
fx('Trae el precio de la clave que está en A6.',CA,'C6','=BUSCARV(A6,A2:C4,3,FALSO)','El precio es la columna 3 de la tabla.','El número se cuenta desde el inicio de la tabla, no de la hoja.'),
el('En =BUSCARV(A6,A2:C4,3,FALSO), ¿qué es el 3?','La columna de la tabla que quieres traer',['La columna de la tabla que quieres traer','La fila 3','Cuántos datos hay'],'Clave es 1, producto 2, precio 3.','Si agregas una columna en medio, ese número queda mal.',h=CA),
fx('Trae el precio de cada pedido desde la hoja Precios. La fórmula se copia, así que fija la tabla.',PE,'D2','=BUSCARV(B2,Precios!$A$2:$C$5,3,FALSO)','Busca B2 en Precios!$A$2:$C$5, columna 3.','Dos hojas conectadas: un JOIN de Excel.',copia='D2:D4',te=['Precios!']),
fx('Corrige: sin FALSO, Excel busca “algo parecido” y se equivoca.',H([['clave','precio'],['Té',30],['Café',45],['Pan',18],['',''],['Té',N]],'Menú'),'B6','=BUSCARV(A6,A2:B4,2,FALSO)','Agrega ,FALSO al final.','La lista no está en orden, por eso falla sin FALSO.',q='=BUSCARV(A6,A2:B4,2)'),
fx('Ahora calcula el total del pedido: precio encontrado por piezas.',H([['pedido','clave','piezas','total'],[1,'B2',3,N],[2,'A1',1,N],[3,'C3',5,N]],'Pedidos',otras=CAT,fmt={'D':'$0'}),'D2','=BUSCARV(B2,Precios!$A$2:$C$5,3,FALSO)*C2','El BUSCARV completo, por C2.','Una función también se puede multiplicar.',copia='D2:D4',te=['Precios!']),
el('BUSCARV da #N/D. ¿Qué revisas primero?','Que el dato exista y esté escrito igual',['Que el dato exista y esté escrito igual','Que haya internet','El color de la celda'],'N/D es “no disponible”.','Un espacio de más al final ya cuenta como distinto.')],fn=['BUSCARV'])
BX=H([['producto','clave','precio'],['Café','A1',45],['Té','B2',30],['Pan','C3',18],['','',''],[N,'B2',N]],'Menú',fmt={'C':'$0'})
lec('BUSCARX',[
I('BUSCARX es la versión nueva y más cómoda. Le dices qué buscas, en qué columna y de qué columna quieres el resultado. No importa el orden ni hay que contar.',h=BX,en='A6',fx='=BUSCARX(B6,B2:B4,A2:A4)',txt='Está en Excel 2021, en Microsoft 365 y en Excel en línea.')],[
fx('Trae el precio de la clave que está en B6.',BX,'C6','=BUSCARX(B6,B2:B4,C2:C4)','Qué busco, dónde está, qué quiero traer.','Tres partes y sin contar columnas.',esp=30),
fx('Trae el nombre, que está a la izquierda de la clave. BUSCARV no podría.',BX,'A6','=BUSCARX(B6,B2:B4,A2:A4)','La última parte es la columna de productos.','BUSCARX mira para los dos lados.',esp='Té'),
fx('Si no lo encuentra, que diga no existe. Eso va en una cuarta parte.',H([['clave','precio'],['A1',45],['B2',30],['',''],['Z9',N],['A1',N]],'Menú'),'B5','=BUSCARX(A5,$A$2:$A$3,$B$2:$B$3,"no existe")','Agrega "no existe" al final. Fija los rangos.','Ya trae su propio plan B.',copia='B5:B6',te=['"no existe"'],esp='no existe'),
el('¿Qué ventaja no tiene BUSCARX?','Funciona en Excel 2010',['Funciona en Excel 2010','Busca hacia la izquierda','Es exacta sin pedirlo'],'Es una función reciente.','Si compartes con versiones viejas, usa BUSCARV o INDICE.'),
fx('Pon el nivel según los puntos. Con −1 al final, si no está exacto toma el anterior.',H([['desde','nivel','','puntos','nivel'],[0,'bronce',N,75,N],[50,'plata',N,120,N],[100,'oro',N,20,N]],'Niveles'),'E2','=BUSCARX(D2,$A$2:$A$4,$B$2:$B$4,,-1)','La cuarta parte va vacía: dos comas juntas, y luego -1.','Una tabla en lugar de muchos SI.',copia='E2:E4',te=[',,-1'],esp='plata',otros={'D2':49,'D3':100,'D4':50}),
fx('Busca el precio en la hoja Precios para cada pedido.',PE,'D2','=BUSCARX(B2,Precios!$A$2:$A$5,Precios!$C$2:$C$5)','Busca B2 en la columna A de Precios y trae la C.','Más claro de leer que contar hasta 3.',copia='D2:D4',te=['Precios!'],esp=30)],fn=['BUSCARX'])
IC=H([['mes','Norte','Sur','Este'],['enero',10,20,30],['febrero',15,25,35],['marzo',12,22,32],['','','',''],['febrero','Sur',N]],'Ventas')
lec('INDICE y COINCIDIR',[
I('COINCIDIR dice en qué posición está algo. INDICE trae lo que hay en una posición. Juntas buscan en cualquier dirección y en cualquier versión de Excel.',h=IC,en='C6',fx='=COINCIDIR(A6,A2:A4,0)',txt='Febrero es el segundo de la lista. El 0 pide que sea exacto.')],[
nu('La lista es Ana, Leo, Eva. ¿Qué da COINCIDIR de "Eva" con 0?',3,'3','Es la posición en la lista.','La tercera.'),
fx('¿En qué posición está el Sur, dentro de B1:D1?',IC,'C6','=COINCIDIR(B6,B1:D1,0)','También funciona en horizontal.','Segunda.'),
fx('Trae el valor de la fila 2 y la columna 2 del cuadro de números.',IC,'C6','=INDICE(B2:D4,2,2)','=INDICE(cuadro,fila,columna)','25: febrero en el Sur.'),
fx('Ahora junta las tres: el dato del mes en A6 y la zona en B6.',IC,'C6','=INDICE(B2:D4,COINCIDIR(A6,A2:A4,0),COINCIDIR(B6,B1:D1,0))','La fila la da un COINCIDIR y la columna otro.','Cambia el mes o la zona y la respuesta se mueve.',usa='(COINCIDIR|MATCH)[\\s\\S]*(COINCIDIR|MATCH)',mu='Correcto por ahora. Usa COINCIDIR para la fila y para la columna.'),
el('¿Por qué gana INDICE con COINCIDIR a BUSCARV?','No se rompe si insertas columnas',['No se rompe si insertas columnas','Es más corta','No necesita rangos'],'¿Qué pasa con el 3 de BUSCARV?','No hay un número de columna escrito a mano.'),
fx('¿Quién vendió más? Busca la posición del máximo y trae su nombre.',H([['nombre','ventas'],['Ana',320],['Leo',510],['Eva',480],['mejor',N]],'Equipo'),'B5','=INDICE(A2:A4,COINCIDIR(MAX(B2:B4),B2:B4,0))','Dentro de COINCIDIR busca MAX(B2:B4).','El nombre del mejor, no solo su número.')],fn=['INDICE','COINCIDIR','MAX'])
lec('Controlar errores',[
I('SI.ERROR envuelve una fórmula. Si sale bien, muestra el resultado. Si da error, muestra lo que tú digas.',h=H([['dinero','piezas','por pieza'],[300,10,N],[200,0,N]]),en='C2',copia='C2:C3',fx='=SI.ERROR(A2/B2,"sin piezas")')],[
fx('Si la clave no existe, muestra 0 en lugar de #N/D.',H([['clave','precio','','pedido','precio'],['A1',45,N,'B2',N],['B2',30,N,'X7',N],['C3',18,N,'A1',N]],'Menú'),'E2','=SI.ERROR(BUSCARV(D2,$A$2:$B$4,2,FALSO),0)','Envuelve el BUSCARV con SI.ERROR( … ,0).','Ya no se rompe la suma de abajo.',copia='E2:E4'),
el('¿Cuál es el riesgo de poner SI.ERROR en todo?','Esconde errores que deberías ver',['Esconde errores que deberías ver','Hace lenta la compu','No tiene ninguno'],'Si escribes mal un rango, también lo tapa.','Úsalo cuando ya sabes qué error esperas.'),
nu('¿Qué da =SI.ERROR(20/4,0)?',5,'20/4','No hay error.','Muestra el resultado normal.'),
fx('Cuenta cuántos precios no se encontraron. ESERROR da VERDADERO en cada error.',H([['pedido','precio'],[1,45],[2,'=NOD()'],[3,30],[4,'=NOD()'],['errores',N]],'Pedidos'),'B6','=SUMAPRODUCTO(ESERROR(B2:B5)*1)','Multiplica ESERROR por 1 y suma con SUMAPRODUCTO.','VERDADERO por 1 es 1.',libre=1) if 0 else
fx('Calcula el crecimiento. Si el año pasado fue 0, escribe nuevo.',H([['tienda','2025','2026','cambio'],['Norte',200,250,N],['Sur',0,90,N]],fmt={'D':'%'}),'D2','=SI.ERROR((C2-B2)/B2,"nuevo")','La cuenta del cambio, dentro de SI.ERROR.','Una tienda nueva no tiene porcentaje.',copia='D2:D3',te=['"nuevo"']),
el('La suma de una columna da #N/D. ¿Por qué?','Una de las celdas tiene ese error',['Una de las celdas tiene ese error','Hay demasiadas filas','SUMA no acepta decimales'],'Los errores se contagian.','Busca la celda original y arréglala ahí.'),
fx('Si está vacío, no muestres nada. Si no, calcula el total. Nada se escribe "".',H([['precio','piezas','total'],[20,3,N],[N,N,N],[15,2,N]]),'C2','=SI(A2="","",A2*B2)','Pregunta si A2 es "" y contesta "".','Así se dejan listas las plantillas.',copia='C2:C4',te=['""'])],fn=['SI.ERROR','BUSCARV','SI'])
VV=[['fecha','ciudad','producto','venta'],['2026-01-05','CDMX','Café',120],['2026-01-20','Puebla','Té',80],['2026-02-03','CDMX','Té',60],['2026-02-14','CDMX','Café',150],['2026-03-01','Puebla','Café',90]]
VC=lambda t,**k:H(VV+[[t,N,N,N]],'Ventas',**k)
lec('Muchas condiciones',[
I('SUMAR.SI.CONJUNTO acepta varias condiciones. Ojo con el orden: primero va lo que se suma y luego las parejas de rango y condición.',h=VC('café CDMX'),en='D7',fx='=SUMAR.SI.CONJUNTO(D2:D6,B2:B6,"CDMX",C2:C6,"Café")')],[
fx('Suma el Té que se vendió en CDMX.',VC('té CDMX'),'D7','=SUMAR.SI.CONJUNTO(D2:D6,B2:B6,"CDMX",C2:C6,"Té")','Primero D2:D6, y luego dos parejas.','Dos condiciones, un resultado.',te=['"CDMX"','"Té"']),
fx('¿Cuántas ventas de CDMX pasaron de 100?',VC('cuántas'),'D7','=CONTAR.SI.CONJUNTO(B2:B6,"CDMX",D2:D6,">100")','Dos parejas: ciudad y venta.','En CONTAR no hay nada que sumar.',te=['"CDMX"','">100"']),
fx('Suma las ventas de febrero en adelante. Une el signo con la fecha: ">="&FECHA(2026,2,1).',VC('desde feb'),'D7','=SUMAR.SI(A2:A6,">="&FECHA(2026,2,1),D2:D6)','Con una condición basta SUMAR.SI.','El & pega el signo con la fecha.',te=['">="&','FECHA(2026,2,1)'],otros={'D2':55,'D4':71,'D5':99,'A3':'2026-02-10'}),
fx('Haz el cuadro completo: ciudad por producto. Se copia abajo y a la derecha.',H([['ciudad','producto','venta','','','Café','Té'],['CDMX','Café',120,N,'CDMX',N,N],['Puebla','Té',80,N,'Puebla',N,N],['CDMX','Té',60],['CDMX','Café',150]],'Ventas'),'F2','=SUMAR.SI.CONJUNTO($C$2:$C$5,$A$2:$A$5,$E2,$B$2:$B$5,F$1)','La ciudad es $E2 y el producto F$1. Los rangos van fijos.','Tu propia tabla dinámica, con una fórmula.',copia='F2:G3'),
fx('¿Cuál fue la venta más alta de Café?',VC('máxima'),'D7','=MAX.SI.CONJUNTO(D2:D6,C2:C6,"Café")','MAX.SI.CONJUNTO, con la misma forma.','También existe MIN.SI.CONJUNTO.',te=['"Café"']),
el('¿Qué va primero en SUMAR.SI.CONJUNTO?','Lo que se suma',['Lo que se suma','La condición','El nombre de la hoja'],'Es al revés que en SUMAR.SI.','Es el error más común con esta función.')],fn=['SUMAR.SI.CONJUNTO','CONTAR.SI.CONJUNTO','MAX.SI.CONJUNTO','SUMAR.SI'])
lec('Cortar textos',[
I('IZQUIERDA y DERECHA toman letras de una orilla. EXTRAE toma de en medio: le dices dónde empieza y cuántas.',h=H([['código','año'],['MX-2026-A7',N]]),en='B2',fx='=EXTRAE(A2,4,4)'),
I('Si no sabes dónde cortar, ENCONTRAR te da la posición de un símbolo.',h=H([['correo','usuario'],['ana@mail.com',N],['leonardo@x.mx',N]]),en='B2',copia='B2:B3',fx='=IZQUIERDA(A2,ENCONTRAR("@",A2)-1)')],[
fx('Saca el país: las 2 primeras letras.',H([['código','país'],['MX-204',N],['CO-118',N]]),'B2','=IZQUIERDA(A2,2)','=IZQUIERDA(texto,cuántas)','MX y CO.',copia='B2:B3'),
fx('Saca los últimos 4 dígitos de la tarjeta.',H([['tarjeta','final'],['5512-8890-1234',N],['4001-7765-9081',N]]),'B2','=DERECHA(A2,4)','DERECHA y 4.','Así se muestran en los tickets.',copia='B2:B3'),
nu('¿Qué da =LARGO("Hola mundo")?',10,'len("Hola mundo")' if 0 else '4+1+5','El espacio también cuenta.','4 más 1 más 5.',si=[[9,'El espacio también es un carácter.']]),
fx('Saca lo que va antes del guion, aunque cambie de largo.',H([['clave','parte'],['ABC-15',N],['ZAPATO-8',N]]),'B2','=IZQUIERDA(A2,ENCONTRAR("-",A2)-1)','Encuentra el guion y toma una letra menos.','Sirve para cualquier largo.',copia='B2:B3',te=['"-"']),
fx('Saca el mes del código: 2 caracteres desde la posición 6.',H([['folio','mes'],['2026/03-88',N],['2025/11-02',N]]),'B2','=EXTRAE(A2,6,2)','=EXTRAE(texto,desde,cuántos)','Sale como texto: "03".',copia='B2:B3'),
fx('Ese "03" es texto. Conviértelo en número para poder usarlo.',H([['folio','mes'],['2026/03-88',N],['2025/11-02',N]]),'B2','=VALOR(EXTRAE(A2,6,2))','Envuelve con VALOR.','Los números se alinean a la derecha y los textos a la izquierda.',copia='B2:B3')],fn=['IZQUIERDA','DERECHA','EXTRAE','ENCONTRAR','LARGO','VALOR'])
lec('Limpiar y unir textos',[
I('Los datos que otros escriben traen espacios de más y mayúsculas revueltas. ESPACIOS y NOMPROPIO los arreglan juntas.',h=H([['nombre','limpio'],['  ana  LÓPEZ',N],['LEO ruiz ',N]]),en='B2',copia='B2:B3',fx='=NOMPROPIO(ESPACIOS(A2))')],[
fx('Quita los espacios sobrantes y pon todo en mayúsculas.',H([['ciudad','limpia'],[' puebla',N],['Toluca  ',N],['  cdmx',N]]),'B2','=MAYUSC(ESPACIOS(A2))','MAYUSC por fuera y ESPACIOS por dentro.','Ahora sí son iguales para BUSCARV.',copia='B2:B4'),
fx('Cambia las diagonales por guiones.',H([['teléfono','limpio'],['55/1234/88',N],['222/45/90',N]]),'B2','=SUSTITUIR(A2,"/","-")','=SUSTITUIR(texto,viejo,nuevo)','Las cambia todas.',copia='B2:B3',te=['"/"','"-"']),
fx('Arma el correo: nombre, punto, apellido y @kueri.mx, todo en minúsculas.',H([['nombre','apellido','correo'],['Ana','López',N],['Leo','Ruiz',N]]),'C2','=MINUSC(A2&"."&B2&"@kueri.mx")','Une con & y envuelve con MINUSC.','200 correos en un segundo.',copia='C2:C3',te=['"."','"@kueri.mx"']),
fx('Junta las palabras con coma y espacio entre ellas, saltando las vacías.',H([['uno','dos','tres','lista'],['pan','leche','huevo',N],['té',N,'miel',N]]),'D2','=UNIRCADENAS(", ",VERDADERO,A2:C2)','Separador, VERDADERO para saltar vacías, y el rango.','Con & habrías tenido comas de sobra.',copia='D2:D3',te=['", "']),
fx('¿Cuántas palabras tiene la frase? Cuenta los espacios y suma 1.',H([['frase','palabras'],['me gusta el café',N],['hola mundo',N]]),'B2','=LARGO(A2)-LARGO(SUSTITUIR(A2," ",""))+1','El largo, menos el largo sin espacios, más 1.','Un truco clásico.',copia='B2:B3',te=['" "','""']),
el('BUSCARV no encuentra “Café ” aunque se ve igual que “Café”. ¿Qué tiene?','Un espacio al final',['Un espacio al final','Otro color','Letra más grande'],'No se ve, pero cuenta.','ESPACIOS lo quita.')],fn=['MAYUSC','MINUSC','NOMPROPIO','ESPACIOS','SUSTITUIR','UNIRCADENAS','LARGO'])
FE=lambda t,*c:H([['pedido',t]]+[[x,N] for x in c])
lec('Fechas',[
I('Para Excel, una fecha es un número: cuántos días han pasado desde 1900. Por eso se pueden restar y sumar.',h=H([['compra','entrega'],['2026-03-28',N]],fmt={'B':'d'}),en='B2',fx='=A2+7'),
I('AÑO, MES y DIA sacan sus partes. TEXTO la escribe como quieras.',h=H([['fecha','se lee'],['2026-03-28',N]]),en='B2',fx='=TEXTO(A2,"dddd d ""de"" mmmm")')],[
fx('¿Cuándo vence? 30 días después de la factura.',H([['factura','vence'],['2026-01-15',N],['2026-02-10',N]],fmt={'B':'d'}),'B2','=A2+30','Suma 30 a la fecha.','Excel sabe cuántos días tiene cada mes.',copia='B2:B3'),
fx('¿Cuántos días tardó cada entrega?',H([['pedido','entrega','días'],['2026-02-25','2026-03-03',N],['2026-03-10','2026-03-12',N]]),'C2','=B2-A2','Entrega menos pedido.','Pasó por fin de febrero sin problema.',copia='C2:C3'),
fx('Saca el mes para poder agrupar.',FE('mes','2026-01-15','2026-04-02'),'B2','=MES(A2)','La función es MES.','Un número del 1 al 12.',copia='B2:B3'),
fx('Escribe el nombre del mes.',FE('mes','2026-01-15','2026-04-02'),'B2','=TEXTO(A2,"mmmm")','=TEXTO(fecha,"mmmm")','Cuatro emes: nombre completo. Tres: abreviado.',copia='B2:B3',te=['"mmmm"']),
fx('Arma la fecha con sus tres partes.',H([['año','mes','día','fecha'],[2026,5,10,N],[2025,12,24,N]],fmt={'D':'d'}),'D2','=FECHA(A2,B2,C2)','=FECHA(año,mes,día)','Muy útil cuando los datos llegan separados.',copia='D2:D3',otros={'A2':2024,'B2':2,'C2':9,'A3':2027}),
el('Escribes 15/03/2026 y Excel lo deja a la izquierda. ¿Qué significa?','Lo tomó como texto',['Lo tomó como texto','Está bien','Es una fecha futura'],'Las fechas de verdad se alinean a la derecha, como los números.','Quizá tu Excel espera mes/día/año. Usa FECHA para evitar dudas.')],fn=['FECHA','AÑO','MES','DIA','TEXTO'])
lec('Plazos y edades',[
I('SIFECHA mide la distancia entre dos fechas: "y" en años completos, "m" en meses y "d" en días. No sale en las sugerencias al escribir, pero funciona.',h=H([['nació','hoy','edad'],['2001-08-20','2026-03-15',N]]),en='C2',fx='=SIFECHA(A2,B2,"y")'),
I('FIN.MES da el último día de un mes. DIAS.LAB cuenta solo de lunes a viernes.',h=H([['inicio','fin','hábiles'],['2026-03-02','2026-03-13',N]]),en='C2',fx='=DIAS.LAB(A2,B2)')],[
fx('¿Cuántos años completos lleva cada persona en la empresa?',H([['entró','hoy','años'],['2019-06-01','2026-03-15',N],['2023-03-20','2026-03-15',N]]),'C2','=SIFECHA(A2,B2,"y")','La unidad es "y".','A la segunda le faltan 5 días para cumplir 3.',copia='C2:C3',te=['"y"','"m"','"d"']),
fx('¿Cuándo termina el mes de cada fecha? Usa 0 para el mismo mes.',H([['fecha','fin de mes'],['2026-02-10',N],['2026-04-05',N]],fmt={'B':'d'}),'B2','=FIN.MES(A2,0)','=FIN.MES(fecha,0)','Con 1 daría el fin del mes siguiente.',copia='B2:B3'),
fx('Suma los meses del contrato a la fecha de inicio.',H([['inicio','meses','termina'],['2026-01-31',1,N],['2026-03-15',6,N]],fmt={'C':'d'}),'C2','=FECHA.MES(A2,B2)','=FECHA.MES(fecha,meses)','31 de enero más un mes es 28 de febrero.',copia='C2:C3'),
fx('¿Cuántos días hábiles tiene cada proyecto?',H([['inicio','fin','hábiles'],['2026-04-01','2026-04-10',N],['2026-04-13','2026-04-24',N]]),'C2','=DIAS.LAB(A2,B2)','=DIAS.LAB(inicio,fin)','Una tercera parte acepta tus días festivos.',copia='C2:C3'),
fx('¿Es fin de semana? DIASEM con 2 da 6 en sábado y 7 en domingo.',H([['fecha','¿descanso?'],['2026-04-04',N],['2026-04-06',N]]),'B2','=SI(DIASEM(A2,2)>5,"sí","no")','Compara DIASEM(A2,2) con 5.','El 2 hace que la semana empiece en lunes.',copia='B2:B3',te=['"sí"','"no"'],otros={'A2':'2026-04-08','A3':'2026-04-12'}),
el('¿Qué hace =HOY()?','Da la fecha de hoy y cambia cada día',['Da la fecha de hoy y cambia cada día','Da la fecha y se queda fija','Abre el calendario'],'Se recalcula al abrir el archivo.','Si quieres dejarla fija, presiona Ctrl+; en la celda.')],fn=['SIFECHA','FIN.MES','FECHA.MES','DIAS.LAB','DIASEM','SI'])
RK=H([['nombre','ventas','lugar'],['Ana',320,N],['Leo',510,N],['Eva',480,N],['Mar',290,N]],'Equipo')
RR=lambda t:H(RK['f'][:1]+[r[:2] for r in RK['f'][1:]]+[[t,N]],'Equipo')
lec('Rankings',[
I('JERARQUIA dice qué lugar ocupa un número dentro de una lista. K.ESIMO.MAYOR hace lo contrario: le pides el lugar y te da el número.',h=RK,en='C2',copia='C2:C5',fx='=JERARQUIA.EQV(B2,$B$2:$B$5)')],[
fx('Pon el lugar de cada persona.',RK,'C2','=JERARQUIA.EQV(B2,$B$2:$B$5)','El número y la lista fija.','Leo va primero.',copia='C2:C5'),
fx('¿Cuál fue la segunda venta más alta?',RR('2.º lugar'),'B6','=K.ESIMO.MAYOR(B2:B5,2)','La lista y el lugar.','480.'),
fx('Suma las tres ventas más altas.',RR('top 3'),'B6','=SUMA(B2:B5)-MIN(B2:B5)','Son cuatro: quita la más baja.','Con más datos usarías K.ESIMO.MAYOR con 1, 2 y 3.'),
fx('Trae el nombre del segundo lugar.',RR('2.º lugar'),'B6','=INDICE(A2:A5,COINCIDIR(K.ESIMO.MAYOR(B2:B5,2),B2:B5,0))','Busca con COINCIDIR el segundo mayor y trae el nombre con INDICE.','Tres funciones trabajando en equipo.'),
nu('Las notas son 9, 9 y 7. ¿Qué lugar le da JERARQUIA.EQV al 7?',3,'3','Hay dos por encima.','Los dos 9 son primer lugar y nadie es segundo.'),
fx('En una carrera gana el tiempo menor. Pon el lugar agregando un 1 al final.',H([['corredor','tiempo','lugar'],['Ana',52,N],['Leo',48,N],['Eva',55,N]],'Carrera'),'C2','=JERARQUIA.EQV(B2,$B$2:$B$4,1)','La tercera parte, 1, ordena de menor a mayor.','El 48 es primer lugar.',copia='C2:C4')],fn=['JERARQUIA.EQV','K.ESIMO.MAYOR','K.ESIMO.MENOR','INDICE','COINCIDIR','SUMA','MIN'])
TV=H([['producto','precio','piezas','total'],['Café',45,10,N],['Té',30,6,N],['Pan',18,20,N],['','','',''],['suma',N,N,N]],'Ventas',tablas={'Ventas':'A1:D4'})
lec('Tablas con nombre',[
I('Selecciona tus datos y presiona Ctrl+T: ahora son una tabla. Crece sola cuando agregas filas, y en las fórmulas usas el nombre de la columna en lugar de letras.',h=TV,en='C6',fx='=SUMA(Ventas[piezas])'),
I('Dentro de la tabla, [@precio] quiere decir “el precio de esta fila”. También puedes ponerle nombre a una celda, como iva, y usarlo en todas partes.',tb=dict(cols=['escribes','significa'],filas=[['Ventas[total]','toda la columna'],['Ventas[@precio]','esta fila'],['iva','la celda con ese nombre']],n=''))],[
fx('Suma las piezas usando el nombre de la columna.',TV,'C6','=SUMA(Ventas[piezas])','El nombre de la tabla y, entre corchetes, la columna.','Se lee casi como español.',te=['Ventas[','piezas]','precio]'],usa='\\[',mu='Correcto. Ahora hazlo con Ventas[piezas].'),
fx('Calcula el total de cada fila con [@columna].',TV,'D2','=Ventas[@precio]*Ventas[@piezas]','Ventas[@precio] por Ventas[@piezas].','No hay que fijar nada con $.',copia='D2:D4',te=['Ventas[@precio]','Ventas[@piezas]']),
el('Agregas una fila a tu tabla. ¿Qué pasa con =SUMA(Ventas[piezas])?','La incluye sola',['La incluye sola','Hay que corregir el rango','Da error'],'Es la gran ventaja de las tablas.','Con C2:C4 se habría quedado corta.'),
fx('La celda E1 se llama iva. Úsala para calcular el precio final.',H([['producto','precio','final',N,.16],['Café',45,N],['Té',30,N]],'Precios',nombres={'iva':'$E$1'},fmt={'C':'$','E':'%'}),'C2','=B2*(1+iva)','Escribe iva como si fuera una celda.','Un nombre siempre está fijo.',copia='C2:C3',te=['iva'],otros={'B2':80,'B3':12,'E1':.08}),
el('¿Cuál fórmula entiende mejor otra persona?','=SUMA(Ventas[total])',['=SUMA(Ventas[total])','=SUMA(D2:D847)','=D2+D3+D4'],'¿Cuál dice qué está sumando?','Tu yo del futuro también lo va a agradecer.'),
el('¿Qué más ganas al convertir en tabla?','Filtros y formato automáticos',['Filtros y formato automáticos','Más memoria','Fórmulas secretas'],'Mira los títulos después de Ctrl+T.','Y es el mejor inicio para una tabla dinámica.')],fn=['SUMA','PROMEDIO'])
DV=H([['ciudad','producto','mes','venta'],['CDMX','Café','ene',120],['Puebla','Té','ene',80],['CDMX','Té','feb',60],['CDMX','Café','feb',150],['Puebla','Café','feb',90],['Puebla','Té','feb',40]],'Ventas')
lec('Tablas dinámicas',[
I('Una tabla dinámica resume miles de filas sin fórmulas. Eliges qué va en las filas y qué número quieres sumar. Está en Insertar, Tabla dinámica.',h=DV,din=1) if 0 else I('Una tabla dinámica resume miles de filas sin fórmulas. Eliges qué va en las filas y qué número quieres sumar. Está en Insertar, Tabla dinámica.',h=DV),
I('Este es el resultado: ciudad en las filas y venta en los valores.',h=DV,din=dict(fi='ciudad',va='venta',op='suma'),tipo='din')],[
dn('Suma la venta de cada producto.',DV,dict(fi='producto',va='venta'),'Filas: producto. Valores: venta.','Producto va en Filas y venta en Valores.','Sin escribir una sola fórmula.'),
dn('¿Cuánto se vendió cada mes?',DV,dict(fi='mes',va='venta'),'Filas: mes. Valores: venta.','Mes en Filas.','Cambias un campo y cambia la pregunta.'),
nu('En la tabla dinámica por ciudad, ¿cuánto suma Puebla?',210,'80+90+40','Suma sus tres ventas.','Justo lo que hace la tabla por ti.',h=DV),
el('Cambias un dato original. ¿Se actualiza sola la tabla dinámica?','No, hay que actualizarla',['No, hay que actualizarla','Sí, siempre'],'Clic derecho, Actualizar.','Es el olvido más común. También puedes usar Alt+F5.'),
dn('¿Cuántas ventas hubo por ciudad? Cambia la forma de resumir.',DV,dict(fi='ciudad',va='venta',op='cuenta'),'Filas: ciudad. Valores: venta. Resumir con: cuenta.','Resumir con Cuenta.','Contar no es lo mismo que sumar.',pide_=['fi','va','op']),
el('¿Qué necesitan tus datos para una tabla dinámica?','Un título en cada columna y sin filas vacías',['Un título en cada columna y sin filas vacías','Colores en los títulos','Estar en orden'],'Excel usa los títulos como campos.','Una fila por registro, un dato por celda.')])
lec('Cruzar datos',[
I('Si agregas un campo en las columnas, obtienes un cuadro: ciudades por mes, con sus totales.',h=DV,din=dict(fi='ciudad',co='mes',va='venta',op='suma'),tipo='din')],[
dn('Cruza productos en las filas con meses en las columnas.',DV,dict(fi='producto',co='mes',va='venta'),'Filas: producto. Columnas: mes. Valores: venta.','Un campo en cada lugar.','Se ve la historia de cada producto.',pide_=['fi','co','va']),
dn('¿Cuál es la venta promedio por ciudad y producto? Ciudad en las filas.',DV,dict(fi='ciudad',co='producto',va='venta',op='promedio'),'Filas: ciudad. Columnas: producto. Valores: venta. Resumir con: promedio.','Resumir con Promedio.','Suma, cuenta y promedio cuentan historias distintas.',pide_=['fi','co','va','op']),
el('En un cruce, ¿qué significa una celda vacía?','No hubo datos para esa combinación',['No hubo datos para esa combinación','Vendió cero','Hay un error'],'No existe ninguna fila con las dos cosas.','Puedes pedir que muestre 0 en Opciones.'),
nu('CDMX vendió 330 de un total de 540. ¿Qué porcentaje es? Sin decimales.',61,'330/540*100','330 entre 540.','En Excel: Mostrar valores como, % del total general.',u='%',tol=.6),
dn('Encuentra la venta más grande de cada mes.',DV,dict(fi='mes',va='venta',op='max'),'Filas: mes. Valores: venta. Resumir con: máx.','Resumir con Máx.','El récord de cada mes.',pide_=['fi','va','op']),
el('¿Para qué sirve una segmentación de datos?','Para filtrar con botones',['Para filtrar con botones','Para partir el archivo','Para borrar filas'],'Está en Insertar, Segmentación de datos.','Tus reportes se vuelven interactivos.')])
MF=H([['producto','piezas','ventas'],['Leche',4,820],['Pan',30,450],['Huevo',12,990],['Nata',2,130],['Queso',18,610]],'Inventario')
lec('Formato condicional',[
I('El formato condicional pinta las celdas según su valor. Aquí, una regla: menos de 10 piezas se pinta. Si el dato cambia, el color también.',h={**MF,'color':dict(r='B2:B6',t='regla',q='<10',malo=1)}),
I('También hay escalas de color y barras de datos. Las dos muestran de un vistazo quién es más grande.',h={**MF,'color':dict(r='C2:C6',t='barras')})],[
el('¿Qué regla se usó aquí?','Mayor que 500',['Mayor que 500','Menor que 500','Los dos más altos'],'¿Qué tienen en común los pintados?','820, 990 y 610.',h={**MF,'color':dict(r='C2:C6',t='regla',q='>500')}),
el('Quieres ver qué producto vende más, sin leer números. ¿Qué usas?','Barras de datos',['Barras de datos','Negritas','Un comentario'],'Busca algo que muestre tamaño.','Son una gráfica dentro de la celda.',h={**MF,'color':dict(r='C2:C6',t='barras')}),
fx('Una regla puede ser una fórmula. Escribe la que dé VERDADERO si faltan piezas (menos de 10).',H([['producto','piezas','¿pintar?'],['Leche',4,N],['Pan',30,N],['Nata',2,N]],'Inventario'),'C2','=B2<10','Solo la comparación, sin SI.','Donde dé VERDADERO, Excel pinta.',copia='C2:C4'),
fx('Para pintar toda la fila se fija la columna. Escribe la regla de la columna B, y se copiará a la derecha.',H([['producto','piezas','','A','B'],['Leche',4,N,N,N],['Pan',30,N,N,N]],'Inventario'),'D2','=$B2<10','Fija solo la letra: $B2.','Ese es el secreto para pintar filas completas.',copia='D2:E3'),
el('¿Cuántos colores conviene usar en un reporte?','Pocos, y siempre con el mismo significado',['Pocos, y siempre con el mismo significado','Uno por columna','Todos los posibles'],'¿Qué pasa si todo resalta?','Si todo grita, nada se escucha.'),
el('Tu jefe no distingue rojo de verde. ¿Qué haces?','Usar otros tonos y además un texto o icono',['Usar otros tonos y además un texto o icono','Dejarlo igual','Quitar los datos'],'Le pasa a 1 de cada 12 hombres.','El color nunca debe ser la única pista.')])
PR={'Productos':H([['clave','nombre','precio'],['C1','Café',45],['T1','Té',30],['P1','Pan',18]],'Productos',fmt={'C':'$0'})}
PV=[['fecha','clave','piezas','producto','total'],['2026-01-10','C1',4,N,N],['2026-01-22','P1',10,N,N],['2026-02-05','C1',2,N,N],['2026-02-18','T1',6,N,N]]
PF=[['fecha','clave','piezas','total','mes'],['2026-01-10','C1',4,180,1],['2026-01-22','P1',10,180,1],['2026-02-05','C1',2,90,2],['2026-02-18','T1',6,180,2]]
lec('Proyecto: reporte de ventas',[
I('Tienes las ventas en una hoja y los productos en otra. Vas a juntarlas y contestar lo que pide la dueña.',h=H(PV,'Ventas',otras=PR))],[
fx('Trae el nombre de cada producto desde la otra hoja.',H(PV,'Ventas',otras=PR),'D2','=BUSCARV(B2,Productos!$A$2:$C$4,2,FALSO)','El nombre es la columna 2 de Productos.','También podrías usar BUSCARX.',copia='D2:D5',te=['Productos!']),
fx('Calcula el total: piezas por el precio de la otra hoja.',H(PV,'Ventas',otras=PR),'E2','=C2*BUSCARV(B2,Productos!$A$2:$C$4,3,FALSO)','C2 por el BUSCARV de la columna 3.','Dos hojas, una respuesta.',copia='E2:E5',te=['Productos!']),
fx('Saca el mes de cada venta.',H([r[:4]+[N] if i else r for i,r in enumerate(PF)],'Ventas'),'E2','=MES(A2)','MES de la fecha.','Listo para agrupar.',copia='E2:E5'),
fx('¿Cuánto se vendió en febrero?',H(PF+[['febrero',N,N,N]],'Ventas'),'D6','=SUMAR.SI(E2:E5,2,D2:D5)','Busca el 2 en la columna mes.','270 pesos.'),
fx('¿Cuál fue el mejor día? Trae la fecha de la venta con más piezas.',H(PF+[['mejor día',N,N,N]],'Ventas',fmt={'D6':'d'}),'D6','=INDICE(A2:A5,COINCIDIR(MAX(C2:C5),C2:C5,0))','El MAX de piezas, su posición y la fecha.','El 22 de enero.'),
dn('Para la junta: total por producto y mes.',H([['producto','mes','total'],['Café','ene',180],['Pan','ene',180],['Café','feb',90],['Té','feb',180]],'Ventas'),dict(fi='producto',co='mes',va='total'),'Filas: producto. Columnas: mes. Valores: total.','Producto en filas y mes en columnas.','Un reporte completo, hecho por ti.',pide_=['fi','co','va'])],fn=['BUSCARV','BUSCARX','MES','SUMAR.SI','INDICE','COINCIDIR','MAX'])
JE=H([['folio','cliente','ciudad','monto'],['F-01',' ana ','CDMX',500],['F-02','LEO','Puebla',300],['F-03','eva ','CDMX',900],['F-04','mar','Puebla',450]],'Facturas')
JT=lambda t,**k:H(JE['f']+[[t,N,N,N]],'Facturas',**k)
exec(open('xl_intermedio2.py').read())
L.append(dict(id='xl-i-jefe',nombre='La gran cosecha',intro=[],ej=[
fx('Limpia el nombre: sin espacios de más y con mayúscula inicial.',H([['cliente','limpio'],[' ana ',N],['LEO',N],['eva ',N]],'Facturas'),'B2','=NOMPROPIO(ESPACIOS(A2))','Dos funciones, una dentro de otra.','Listo.',copia='B2:B4'),
fx('Trae el monto del folio que está en A7.',H(JE['f']+[['','','',''],['F-03',N,N,N]],'Facturas'),'D7','=BUSCARV(A7,A2:D5,4,FALSO)','El monto es la columna 4.','900.'),
fx('¿Cuánto facturó CDMX en montos mayores de 600?',JT('resultado'),'D6','=SUMAR.SI.CONJUNTO(D2:D5,C2:C5,"CDMX",D2:D5,">600")','Lo que sumas y dos parejas.','Solo una factura cumple.',te=['"CDMX"','">600"']),
fx('Pon el lugar de cada factura por su monto.',H([['folio','monto','lugar'],['F-01',500,N],['F-02',300,N],['F-03',900,N]],'Facturas'),'C2','=JERARQUIA.EQV(B2,$B$2:$B$4)','Fija la lista.','Ordenadas sin moverlas.',copia='C2:C4'),
fx('Vence 45 días después. Si ya pasó la fecha de hoy (E1), escribe vencida; si no, al día.',H([['folio','fecha','estado','hoy','2026-03-15'],['F-01','2026-01-10',N],['F-02','2026-03-01',N]],'Facturas'),'C2','=SI(B2+45<$E$1,"vencida","al día")','Compara B2+45 con $E$1.','Fechas, SI y $ juntos.',copia='C2:C3',te=['"vencida"','"al día"'],otros={'B2':'2026-02-20','B3':'2025-12-01'}),
dn('Monto total por ciudad.',H([['cliente','ciudad','monto'],['Ana','CDMX',500],['Leo','Puebla',300],['Eva','CDMX',900],['Mar','Puebla',450]],'Facturas'),dict(fi='ciudad',va='monto'),'Filas: ciudad. Valores: monto.','Ciudad en las filas.','Diez segundos.'),
fx('Trae la ciudad de quien tiene el monto más alto.',JT('ciudad'),'D6','=INDICE(C2:C5,COINCIDIR(MAX(D2:D5),D2:D5,0))','INDICE, COINCIDIR y MAX.','CDMX.'),
fx('Busca el folio de A6. Si no existe, que diga revisar.',H(JE['f']+[['F-99',N,N,N]],'Facturas'),'D6','=SI.ERROR(BUSCARV(A6,A2:D5,4,FALSO),"revisar")','Envuelve con SI.ERROR.','¡Dominas Excel intermedio!',te=['"revisar"'],otros={'A6':'F-02','D3':777})]))
for e in L[-1]['ej']:
  if e['tipo']=='formula': e['fn']=['NOMPROPIO','ESPACIOS','BUSCARV','SUMAR.SI.CONJUNTO','JERARQUIA.EQV','SI','SI.ERROR','INDICE','COINCIDIR','MAX']
fin('excel-intermedio.json')
