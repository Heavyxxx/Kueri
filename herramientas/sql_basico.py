import json
P=dict(cols=['nombre','isla','peso','edad']);V=dict(cols=['producto','ciudad','total'])
A={'pinguinos':dict(P,filas=[['Nube','Norte',4.2,3],['Pipo','Sur',5.1,7],['Luna','Norte',3.8,2],['Rocco','Este',5.6,9],['Kiwi','Sur',4.5,4],['Coco','Este',3.9,5]]),
'ventas':dict(V,filas=[['Café','CDMX',45],['Té','Puebla',30],['Pan','CDMX',22],['Jugo','Toluca',38],['Galletas','Puebla',13],['Chocolate','Toluca',52]])}
Bz={'pinguinos':dict(P,filas=[['Nube','Sur',4.9,6],['Toto','Norte',3.5,1],['Luna','Este',5.3,8],['Max','Norte',4.7,4],['Kiwi','Este',4.1,3],['Gala','Sur',5.8,10]]),
'ventas':dict(V,filas=[['Café','Puebla',41],['Té','CDMX',28],['Pan','Toluca',19],['Jugo','CDMX',36],['Galletas','CDMX',15],['Chocolate','Puebla',60]])}
def e(tipo,tabla,pide,sol,pista,di,**k): return dict(tipo=tipo,tabla=tabla,pide=pide,sol=sol,pista=pista,di=di,**k)
L=[
dict(id='sql-b-01',nombre='Qué es una tabla',intro=[
 dict(t='Una base de datos guarda la información en tablas. Cada fila es una cosa y cada columna es un dato de esa cosa.',tabla='pinguinos'),
 dict(t='Para verla usamos SELECT, que significa “muéstrame”, y FROM, que dice de qué tabla. El asterisco quiere decir “todas las columnas”.',q='SELECT * FROM ventas')],ej=[
 e('completar','pinguinos','Completa la consulta para ver toda la tabla pinguinos.','SELECT * FROM pinguinos','Es la palabra que significa “muéstrame”.','SELECT siempre va al principio.',q='___ * FROM pinguinos',op=['VER','SELECT','FROM']),
 e('bloques','ventas','Arma la consulta que muestra toda la tabla ventas.','SELECT * FROM ventas','Primero qué quieres ver, después de dónde.','Leído en voz alta: muéstrame todo de ventas.',bl=['FROM','ventas','*','SELECT','pinguinos']),
 e('predecir','pinguinos','¿Cuántas filas devuelve esta consulta?','SELECT * FROM pinguinos','Cuenta los pingüinos de la tabla.','Sin filtros salen todas las filas: una por pingüino.',op=['4','6','24'],mide='filas'),
 e('completar','ventas','¿Qué palabra falta?','SELECT * FROM ventas','Es la que dice de dónde salen los datos.','FROM señala la tabla.',q='SELECT * ___ ventas',op=['FROM','WHERE','DE']),
 e('corregir','ventas','Esta consulta tiene un error. Corrígela para ver todas las ventas.','SELECT * FROM ventas','Lee con calma la palabra que va antes de ventas.','Una letra fuera de lugar basta para que falle.',q='SELECT * FORM ventas'),
 e('escribir','pinguinos','Ahora sin ayuda: muestra toda la tabla pinguinos.','SELECT * FROM pinguinos','Empieza con SELECT y el asterisco.','¡Tu primera consulta completa!')]),
dict(id='sql-b-02',nombre='Elegir columnas',intro=[
 dict(t='Casi nunca necesitas todo. En lugar del asterisco escribe las columnas que quieres, separadas por comas.',q='SELECT nombre, peso FROM pinguinos'),
 dict(t='El resultado sale en el orden en que tú las pidas, no en el de la tabla.',q='SELECT peso, nombre FROM pinguinos')],ej=[
 e('completar','pinguinos','Muestra solo los nombres de los pingüinos.','SELECT nombre FROM pinguinos','¿Cómo se llama la columna que tiene los nombres?','Pediste una columna y salió solo esa.',q='SELECT ___ FROM pinguinos',op=['*','nombre','pinguinos']),
 e('bloques','pinguinos','Muestra el nombre y el peso, en ese orden.','SELECT nombre , peso FROM pinguinos','Entre las dos columnas va una coma.','La coma separa columnas.',bl=['peso','FROM','SELECT',',','nombre','pinguinos','edad']),
 e('predecir','ventas','¿Cuántas columnas tendrá el resultado?','SELECT producto, total FROM ventas','Mira lo que hay entre SELECT y FROM.','Pediste dos: producto y total.',op=['1','2','3'],mide='columnas'),
 e('corregir','pinguinos','Debería mostrar nombre y peso, pero solo sale una columna. Corrígela.','SELECT nombre, peso FROM pinguinos','Falta un signo muy pequeño entre las dos columnas.','Sin la coma, SQL cree que peso es un apodo para nombre.',q='SELECT nombre peso FROM pinguinos'),
 e('escribir','ventas','Muestra el producto y la ciudad de cada venta, en ese orden.','SELECT producto, ciudad FROM ventas','Dos columnas, separadas por una coma, de la tabla ventas.','Así pides justo lo que necesitas.'),
 e('escribir','pinguinos','Muestra la edad y después el nombre de cada pingüino.','SELECT edad, nombre FROM pinguinos','El orden en que las escribes es el orden en que salen.','Tú decides el orden de las columnas.')]),
dict(id='sql-b-03',nombre='Filtrar con WHERE',intro=[
 dict(t='WHERE deja pasar solo las filas que cumplen una condición. Va después de la tabla.',q='SELECT * FROM pinguinos WHERE edad > 4'),
 dict(t='Los números van solos. Los textos siempre van entre comillas simples.',q="SELECT * FROM ventas WHERE ciudad = 'CDMX'")],ej=[
 e('completar','pinguinos','Muestra los pingüinos con más de 4 años.','SELECT * FROM pinguinos WHERE edad > 4','“Más de” es el signo que se abre hacia la edad.','> significa mayor que. Los de 4 exactos no entran.',q='SELECT * FROM pinguinos WHERE edad ___ 4',op=['<','=','>']),
 e('bloques','ventas','Muestra las ventas de más de 35 pesos.','SELECT * FROM ventas WHERE total > 35','La condición va al final: columna, signo y número.','WHERE filtra filas, no columnas.',bl=['WHERE','total','SELECT *','35','>','FROM ventas','<']),
 e('predecir','pinguinos','¿Qué nombres salen?',"SELECT nombre FROM pinguinos WHERE isla = 'Este'",'Busca en la columna isla quiénes dicen Este.','Solo pasan las filas donde la isla es Este.',op=['Pipo, Kiwi','Rocco, Coco','Nube, Luna'],mide='valores'),
 e('corregir','ventas','Quiere mostrar las ventas de CDMX, pero falla. Corrígela.',"SELECT * FROM ventas WHERE ciudad = 'CDMX'",'CDMX es un texto. ¿Qué les ponemos a los textos?','Sin comillas, SQL busca una columna llamada CDMX.',q='SELECT * FROM ventas WHERE ciudad = CDMX'),
 e('escribir','pinguinos','Muestra el nombre de los pingüinos que pesan menos de 4.5.','SELECT nombre FROM pinguinos WHERE peso < 4.5','Una columna, la tabla y la condición con <.','Puedes filtrar por una columna aunque no la muestres.'),
 e('escribir','ventas','Muestra todas las ventas de Puebla.',"SELECT * FROM ventas WHERE ciudad = 'Puebla'",'Todas las columnas, y Puebla entre comillas.','¡Muy bien! Esta es de las consultas más usadas.')]),
dict(id='sql-b-04',nombre='Juntar condiciones',intro=[
 dict(t='AND pide que se cumplan las dos condiciones.',q="SELECT * FROM pinguinos WHERE isla = 'Norte' AND edad > 2"),
 dict(t='OR se conforma con que se cumpla una.',q="SELECT * FROM ventas WHERE ciudad = 'CDMX' OR ciudad = 'Toluca'")],ej=[
 e('completar','pinguinos','Muestra los pingüinos del Sur que además tienen más de 5 años.',"SELECT * FROM pinguinos WHERE isla = 'Sur' AND edad > 5",'“Que además” significa que deben cumplirse las dos.','Con AND, cada condición nueva deja pasar menos filas.',q="SELECT * FROM pinguinos WHERE isla = 'Sur' ___ edad > 5",op=['OR','AND','Y']),
 e('bloques','ventas','Muestra los productos vendidos en CDMX o en Toluca.',"SELECT producto FROM ventas WHERE ciudad = 'CDMX' OR ciudad = 'Toluca'",'Basta con que se cumpla una de las dos.','Con OR hay que repetir la columna en cada condición.',bl=["ciudad = 'CDMX'",'FROM ventas','OR','WHERE',"ciudad = 'Toluca'",'SELECT producto','AND']),
 e('predecir','pinguinos','¿Quién cumple las dos condiciones?',"SELECT nombre FROM pinguinos WHERE isla = 'Norte' AND edad > 2",'Primero busca a los del Norte. Luego revisa su edad.','Luna es del Norte, pero tiene 2 años y no más de 2.',op=['Nube, Luna','Luna','Nube'],mide='valores'),
 e('corregir','ventas','Quiere ver las ventas de CDMX y las de Puebla, pero no sale nada. Corrígela.',"SELECT * FROM ventas WHERE ciudad = 'CDMX' OR ciudad = 'Puebla'",'¿Una venta puede estar en dos ciudades a la vez?','En español decimos “y”, pero cada venta tiene una sola ciudad. Por eso va OR.',q="SELECT * FROM ventas WHERE ciudad = 'CDMX' AND ciudad = 'Puebla'"),
 e('escribir','ventas','Muestra las ventas de CDMX de más de 30 pesos.',"SELECT * FROM ventas WHERE ciudad = 'CDMX' AND total > 30",'Son dos condiciones y deben cumplirse las dos.','Texto con comillas, número sin comillas y AND en medio.'),
 e('escribir','pinguinos','Muestra el nombre de los pingüinos de la isla Este o que pesan menos de 4.',"SELECT nombre FROM pinguinos WHERE isla = 'Este' OR peso < 4",'Con cumplir una basta.','OR junta los dos grupos sin repetir filas.')]),
dict(id='sql-b-05',nombre='Ordenar resultados',intro=[
 dict(t='ORDER BY acomoda las filas de menor a mayor. Con DESC las pone al revés.',q='SELECT nombre, edad FROM pinguinos ORDER BY edad DESC'),
 dict(t='LIMIT se queda con las primeras. Juntos responden preguntas como “¿cuáles son los más caros?”.',q='SELECT producto, total FROM ventas ORDER BY total DESC LIMIT 2')],ej=[
 e('completar','ventas','Ordena las ventas de la más cara a la más barata.','SELECT * FROM ventas ORDER BY total DESC','De mayor a menor es orden descendente.','DESC viene de descendente. ASC es el orden normal.',q='SELECT * FROM ventas ORDER BY total ___',op=['DESC','ASC','MAX'],orden=True),
 e('bloques','pinguinos','Muestra los 3 pingüinos más pesados, empezando por el que más pesa.','SELECT * FROM pinguinos ORDER BY peso DESC LIMIT 3','Primero ordenas y al final cortas.','LIMIT siempre va al último.',bl=['LIMIT 3','ORDER BY peso ASC','FROM pinguinos','SELECT *','ORDER BY peso DESC'],orden=True),
 e('predecir','pinguinos','¿Quién sale?','SELECT nombre FROM pinguinos ORDER BY edad LIMIT 1','Sin DESC, el primero es el de menor edad.','Ordenados por edad, Luna queda primero con 2 años.',op=['Rocco','Luna','Nube'],mide='valores'),
 e('corregir','pinguinos','Quiere los 2 pingüinos más jóvenes, pero falla. Corrígela.','SELECT * FROM pinguinos ORDER BY edad LIMIT 2','Las piezas están bien, pero en otro lugar.','Primero se ordena y después se corta.',q='SELECT * FROM pinguinos LIMIT 2 ORDER BY edad',orden=True),
 e('escribir','pinguinos','Muestra nombre y edad, del pingüino más grande de edad al más joven.','SELECT nombre, edad FROM pinguinos ORDER BY edad DESC','De mayor a menor: no olvides DESC.','Puedes ordenar por cualquier columna.',orden=True),
 e('escribir','ventas','Muestra el producto de la venta más barata de Puebla.',"SELECT producto FROM ventas WHERE ciudad = 'Puebla' ORDER BY total LIMIT 1",'Filtra la ciudad, ordena por total y quédate con una.','Usaste todo lo que has aprendido en una sola consulta.',orden=True)])]
exec(open('sql_basico_2.py').read())
for l in L:
  for i,x in enumerate(l['ej']): x['id']=f"{l['id']}-{i+1}"
json.dump(dict(datos=A,otros=Bz,lecciones=L),open('../contenido/sql-basico.json','w'),ensure_ascii=False,separators=(',',':'))
