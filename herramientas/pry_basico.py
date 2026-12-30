"""Proyectos, básico: el proyecto completo de una analista, de la pregunta a la decisión. Los datos siguen de lección en lección."""
from con_ayuda import *
PRE[0]='pry-b-'
TC=['df','"','(',')','[',']','{','}',':',',','=','.','print(','round(','len(','.sum()','.mean()','.groupby(','.sort_values(','ascending=False','.to_dict()','.drop_duplicates()','.fillna(','.str.strip()','.str.lower()','.isna()','.idxmax()','pd.to_datetime(','.dt.','/','*','-','+','>','<','==']
V1='''fecha,sucursal,producto,horneado,vendido,precio
2026-03-02,Centro,concha,60,41,14
2026-03-02,Norte,concha,60,58,14
2026-03-03,centro ,concha,60,44,14
2026-03-03,Norte,concha,60,60,14
2026-03-06,Centro,concha,60,60,14
2026-03-06,Norte,concha,60,52,14
2026-03-02,Centro,cuerno,40,25,18
2026-03-02,Norte,cuerno,40,37,18
2026-03-03,Centro,cuerno,40,27,18
2026-03-03,Norte,cuerno,40,38,18
2026-03-06,Centro,cuerno,40,40,18
2026-03-06,NORTE,cuerno,40,33,18
2026-03-06,NORTE,cuerno,40,33,18
2026-03-09,Centro,concha,60,40,14
2026-03-09,Norte,concha,60,,14
'''
V2='''fecha,sucursal,producto,horneado,vendido,precio
2026-05-04,Sur,oreja,50,30,12
2026-05-04, sur,dona,30,30,20
2026-05-05,Playa,oreja,50,45,12
2026-05-08,PLAYA,dona,30,21,20
2026-05-08,PLAYA,dona,30,21,20
2026-05-11,Sur,oreja,50,,12
2026-05-11,Sur,oreja,50,,12
'''
def F(otro=1): return A({'ventas.csv':V1},{'ventas.csv':V2},'import pandas as pd\ndf = pd.read_csv("ventas.csv")')
LIM='import pandas as pd\ndf = pd.read_csv("ventas.csv")\ndf["sucursal"] = df["sucursal"].str.strip().str.title()\ndf = df.drop_duplicates().dropna()\ndf["sobra"] = df["horneado"] - df["vendido"]'
def G(mas=''): return A({'ventas.csv':V1},{'ventas.csv':V2},LIM+mas)

lec('El encargo',[
T('Doña Lucha tiene dos panaderías. “Se me va el dinero y no sé por dónde.” Te da un archivo y una semana. Este mundo es ese proyecto, completo.',tb=tb(['día','qué'],[['lunes','entender y preguntar'],['martes','limpiar'],['miércoles','explorar'],['jueves','encontrar la causa'],['viernes','contarlo y decidir']],'Tu semana')),
T('Antes de abrir el archivo, escribe la pregunta en una frase. Si no cabe, son dos preguntas.',tb=tb(['ella dijo','la pregunta'],[['“se me va el dinero”','¿cuánto pan se tira, dónde y qué días?']],'De la queja a la pregunta'))],[
el('¿Qué le preguntas primero?','¿Qué harías distinto si supieras la respuesta?',['¿Qué harías distinto si supieras la respuesta?','¿Qué programa usas para guardar tus ventas?','¿De qué color te gustan las gráficas del reporte?'],'¿Para qué quiere saberlo?','“Hornearía menos los días que sobra.” Ya sabes qué tiene que decir tu última página.'),
el('¿Qué queda FUERA de esta semana?','Abrir una tercera sucursal',['Abrir una tercera sucursal','Cuánto pan se tira','Qué días sobra más'],'¿Qué no contesta la pregunta?','Escribirlo evita que el viernes te pregunten por eso.'),
el('¿Qué número va a decir si salió bien?','El porcentaje de pan que se tira',['El porcentaje de pan que se tira','El número de gráficas que entrego','Los clientes nuevos de cada mes'],'¿Qué quiere bajar?','Uno solo, y que ella lo entienda sin ti.'),
el('Vas a la panadería antes de abrir el archivo. ¿Para qué?','Para ver cómo se apunta cada dato',['Para ver cómo se apunta cada dato','Para saludar y dar una buena impresión','Para pedir un adelanto del pago acordado'],'¿Quién escribe “vendido”? ¿A qué hora?','Descubres que en la tarde se regala pan a los empleados y nadie lo anota. Eso no lo dice ningún archivo.'),
nu('Hornean 200 panes diarios y calculan que se tira 22 %. Cada uno cuesta 6 pesos hacerlo. ¿Cuántos pesos se van en 30 días?',7920,'200*.22*6*30','44 panes al día.','Con un cálculo de servilleta ya sabes si vale la pena la semana. Sí vale.'),
ok('Ordena tu semana.',['Escribir la pregunta','Limpiar los datos','Buscar dónde y cuándo','Recomendar algo concreto'],'De la duda a la decisión.','Guarda este orden: sirve para cualquier proyecto de tu vida.')],
'Este mundo tiene tres proyectos: el de una analista, el de una científica de datos y el de una ingeniera. Haz los tres aunque solo te interese uno: vas a trabajar con las otras dos personas.\nTen a la mano un cuaderno o un archivo de notas. Lo que supones hoy, se te olvida el jueves.\nCuando acabes, repite el proyecto con datos de un negocio real que conozcas. Ese es el que va en tu portafolio.')

lec('Lunes: abrir el archivo',[
Y('Siempre lo mismo: tamaño, una probada, tipos y huecos.','import pandas as pd\ndf = pd.read_csv("ventas.csv")\nprint(df.shape)\nprint(df.head(3))\nprint(df.isna().sum().to_dict())',archivos={'ventas.csv':V1}),
T('Apunta lo que te extraña. No arregles nada todavía.',tb=tb(['vi','sospecho'],[['“Centro” y “centro ”','la misma, mal escrita'],['un renglón repetido','se capturó dos veces'],['un vendido vacío','ese día no lo apuntaron']],'Mis notas'))],[
py(w,'¿Cuántos renglones y columnas tiene? Muéstralo.','print(df.shape)','df.shape','15 renglones. Poquito, y suficiente para aprender el camino.',**F()),
py(w,'¿Cuántos nombres distintos de sucursal hay?','print(df["sucursal"].nunique())','nunique()','Cuatro, y ella tiene dos panaderías. Ahí hay algo.',**F()),
py(w,'¿Cuántos renglones están repetidos?','print(int(df.duplicated().sum()))','df.duplicated().sum()','Uno solo ya infla la venta de Norte.',**F()),
py(w,'Muestra cuántos vacíos tiene la columna vendido.','print(int(df["vendido"].isna().sum()))','isna().sum()','Falta uno. ¿No vendió nada o no lo apuntaron? No es lo mismo.',**F()),
py(w,'¿De qué fecha a qué fecha van los datos? Muestra una lista con las dos.','print([df["fecha"].min(), df["fecha"].max()])','min y max de fecha','Una semana y un lunes. No puedes hablar de temporadas con esto, y lo vas a decir.',**F()),
el('Nunca se vendió más de lo horneado. ¿Por qué lo revisas?','Porque si pasara, algún dato estaría mal',['Porque si pasara, algún dato estaría mal','Porque así se calcula la ganancia del día','Porque lo piden siempre en los reportes'],'¿Puedes vender 70 de 60?','Busca lo imposible antes que lo interesante.')],
'El primer día no se hacen gráficas bonitas. Se hacen preguntas feas.\nSi el archivo es enorme, mira 20 renglones del principio, 20 del final y 20 al azar.\nGuarda el original sin tocar, en otra carpeta. Algún día lo vas a necesitar.')

lec('Martes: limpiar',[
Y('Cada arreglo en su renglón y con su razón. Así cualquiera lo puede revisar.','import pandas as pd\ndf = pd.read_csv("ventas.csv")\ndf["sucursal"] = df["sucursal"].str.strip().str.title()\nprint(list(df["sucursal"].unique()))',archivos={'ventas.csv':V1}),
T('El vacío del lunes 9 en Norte: llamas. “Ah, ese día no fue la cajera.” No es cero. Se queda fuera, y se dice.',tb=tb(['opción','qué pasa'],[['ponerle 0','parece que se tiró todo'],['ponerle el promedio','inventas un día'],['dejarlo fuera y decirlo','honesto']],'¿Qué hago con el hueco?'))],[
py(w,'Arregla sucursal: sin espacios y con mayúscula inicial. Muestra cuántas distintas quedan.','df["sucursal"] = df["sucursal"].str.strip().str.title()\nprint(df["sucursal"].nunique())','str.strip() y luego str.title()','De cuatro a dos. Ya cuadra con la realidad.',**F()),
py(w,'Quita los renglones repetidos y muestra cuántos quedan.','df = df.drop_duplicates()\nprint(len(df))','drop_duplicates()','Antes pregunta: ¿pudo pasar de verdad dos veces? Aquí no: es el total del día.',**F()),
py(w,'Quita los renglones sin vendido y muestra cuántos quedan.','df = df.dropna(subset=["vendido"])\nprint(len(df))','dropna(subset=["vendido"])','Con subset solo mira esa columna.',**F()),
py(w,'Agrega la columna sobra (horneado menos vendido) y muestra su total.','df["sobra"] = df["horneado"] - df["vendido"]\nprint(int(df["sobra"].sum()))','horneado - vendido','El hueco se vuelve hueco: sum() lo salta solo.',**F()),
el('Tu limpieza bajó la venta total 4 %. ¿Qué haces?','Lo apunto, con qué quité y por qué',['Lo apunto, con qué quité y por qué','Lo dejo pasar, porque 4 % es muy poco','Regreso lo que quité, para que cuadre'],'¿Qué te va a preguntar ella?','“¿Por qué no da lo mismo que mi cuaderno?” Tienes la respuesta lista.'),
ok('Ordena tu limpieza.',['Guardar el original aparte','Unificar los nombres','Quitar lo repetido','Decidir qué hacer con los huecos'],'Los repetidos se ven hasta que los nombres coinciden.','Si quitas repetidos antes de unificar nombres, se te escapan los disfrazados.')],
'Escribe la limpieza como código y no a mano en Excel. La próxima semana llega otro archivo igual de sucio y tardas tres segundos.\nUna lista de “cambios que hice” de cinco renglones vale oro cuando alguien dude de tu número.\nTiempo real de limpieza en un proyecto normal: entre la mitad y el 80 %. No vas lento: así es.')

lec('Miércoles: el tamaño del problema',[
Y('Ya limpio. Primero el número grande: ¿cuánto se tira?',LIM+'\nprint(int(df["sobra"].sum()), "panes")\nprint(round(df["sobra"].sum() / df["horneado"].sum() * 100, 1), "%")',archivos={'ventas.csv':V1}),
T('Un número solo no dice si es mucho. Compáralo.',graf=ba(['esta panadería','lo que ella creía','una muy ordenada'],[15.9,8,5],'Pan que se tira (%, ejemplo)',res=0))],[
py(w,'¿Qué porcentaje de lo horneado sobró? Con 1 decimal.','print(round(df["sobra"].sum() / df["horneado"].sum() * 100, 1))','sobra entre horneado','Suma arriba, suma abajo y divide al final.',**G()),
py(w,'A precio de venta, ¿cuánto valía lo que sobró? (sobra × precio, sumado, sin decimales)','print(int((df["sobra"] * df["precio"]).sum()))','(sobra * precio).sum()','A ella le habla más un peso que un porcentaje.',**G()),
py(w,'¿Cuánto se vendió en total, en pesos? Sin decimales.','print(int((df["vendido"] * df["precio"]).sum()))','(vendido * precio).sum()','Ten este a la mano: con él comparas todo lo demás.',**G()),
el('El promedio de sobra es 8.1 panes por día y producto. ¿Qué escondes si solo dices eso?','Que hay días de 0 y de 20',['Que hay días de 0 y de 20','Que el promedio está mal sacado','Que los precios no son iguales'],'¿Todos los días son iguales?','Ahí está la historia de mañana.'),
py(w,'¿Cuántos días-producto se agotaron (sobra 0)?','print(int((df["sobra"] == 0).sum()))','(sobra == 0).sum()','Cuando se agota, no sabes cuántos más querían. Eso también es dinero perdido.',**G()),
el('Se agotó el viernes. ¿Qué significa “vendido = 60”?','Que querían 60 o más',['Que querían 60 o más','Que querían exactamente 60','Que sobraron pocos ese día'],'¿Cómo sabrías si querían 80?','A eso le dicen demanda censurada. Anota a qué hora se acaba y lo empiezas a saber.')],
'Un número grande, uno en pesos y uno para comparar. Con esos tres abres cualquier presentación.\nCuando saques un total, compruébalo por otro camino: a mano con tres renglones, o contra la caja.\nEscribe el resultado del día en una frase antes de cerrar la computadora: “se tira 1 de cada 6 panes”.')

lec('Miércoles: ¿dónde?',[
Y('Parte el número por lo que tengas: sucursal, producto, día.',LIM+'\nprint(df.groupby("sucursal")["sobra"].sum().to_dict())\nprint(df.groupby("producto")["sobra"].sum().to_dict())',archivos={'ventas.csv':V1}),
T('Centro tira casi cuatro veces más que Norte. Ya no es “se me va el dinero”: es “se va en Centro”.',graf=ba(['Centro','Norte'],[83,22],'Panes que sobraron',res=0))],[
py(w,'Total de sobra por sucursal, de mayor a menor. Muestra el diccionario.','print(df.groupby("sucursal")["sobra"].sum().sort_values(ascending=False).to_dict())','groupby, sum, sort_values','El primer corte casi siempre encuentra algo.',**G()),
py(w,'¿Qué porcentaje de lo horneado sobra en cada sucursal? Diccionario con 1 decimal.','g = df.groupby("sucursal")[["sobra", "horneado"]].sum()\nprint((g["sobra"] / g["horneado"] * 100).round(1).to_dict())','Suma las dos columnas y divide','En porcentaje, porque Centro tiene un día más de datos. Comparar totales sería injusto.',**G()),
py(w,'¿Cuál es el producto con más sobra? Muestra su nombre.','print(df.groupby("producto")["sobra"].sum().idxmax())','idxmax()','El nombre y no el número.',**G()),
el('Centro hornea lo mismo que Norte y vende menos. ¿Cuál es tu primera idea?','Le mandan lo mismo sin mirar cuánto vende',['Le mandan lo mismo sin mirar cuánto vende','En Centro el pan sale de menor calidad','Los clientes de Centro ya no compran pan'],'¿Qué tienen igual las dos?','60 conchas y 40 cuernos, siempre. La cantidad la decidió la costumbre.'),
py(w,'Arma una tabla: sucursal en renglones, producto en columnas, suma de sobra. Muéstrala.','print(df.pivot_table(index="sucursal", columns="producto", values="sobra", aggfunc="sum"))','pivot_table con aggfunc="sum"','Dos cortes al mismo tiempo. Mira la celda más grande.',**G()),
el('Partiste por 12 cosas y en una salió una diferencia chiquita. ¿Qué haces?','No le creo todavía: con 12 intentos, algo sale por suerte',['No le creo todavía: con 12 intentos, algo sale por suerte','La pongo en el reporte, porque la encontré yo','Parto por otras 12, para ver si aparece otra'],'¿Lo viste en Experimentos?','Las diferencias grandes y con sentido, sí. Las chiquitas, a la libreta.')],
'Empieza por los cortes que tienen dueño: sucursal, producto, turno. Así, cuando encuentres algo, sabes a quién decirle.\nPorcentaje y cantidad, siempre los dos. 50 % de 4 panes no es un problema.\nA partir un número en pedazos hasta hallar dónde está el cambio le dicen drill down.')

lec('Jueves: ¿cuándo?',[
Y('Convierte la fecha y saca el día de la semana. 0 es lunes.',LIM+'\ndf["dia"] = pd.to_datetime(df["fecha"]).dt.dayofweek\nprint(df.pivot_table(index="sucursal", columns="dia", values="sobra", aggfunc="sum"))',archivos={'ventas.csv':V1}),
T('Ahí está. Centro tira pan lunes y martes, y el viernes se le acaba. Norte es al revés.',graf=li(['lunes','martes','viernes'],[dict(v=[34,29,0],n='Centro'),dict(v=[5,2,15],n='Norte')],'Panes que sobran por día (semana del 2)'))],[
py(w,'Agrega dia (0 = lunes) y muestra la sobra total de cada día como diccionario.','df["dia"] = pd.to_datetime(df["fecha"]).dt.dayofweek\nprint(df.groupby("dia")["sobra"].sum().to_dict())','pd.to_datetime(...).dt.dayofweek','Junto, parece que el problema es el lunes. Pero falta un corte.',**G()),
py(w,'Ahora la sobra PROMEDIO por sucursal y día. Muestra la tabla con 1 decimal.','df["dia"] = pd.to_datetime(df["fecha"]).dt.dayofweek\nprint(df.pivot_table(index="sucursal", columns="dia", values="sobra", aggfunc="mean").round(1))','aggfunc="mean" y round(1)','Promedio porque hay dos lunes y un martes.',**G()),
el('Centro está rodeado de oficinas y Norte de casas. ¿Qué te dice?','Que la gente de oficina compra el viernes para llevar',['Que la gente de oficina compra el viernes para llevar','Que las oficinas no son buenos clientes para el pan','Que hay que cambiar de lugar la sucursal de Centro'],'¿Qué hace la gente en cada zona, y cuándo?','Es una idea, no un hecho. Se la preguntas a quien atiende, y te lo confirma.'),
el('Son dos lunes y un solo martes. ¿Qué tan seguro estás?','Poco: sirve para probar, no para firmar',['Poco: sirve para probar, no para firmar','Mucho, porque la diferencia es grande','Nada, con esto no se puede decir nada'],'¿Qué harías con más seguridad?','Pides el cuaderno de febrero. Son 20 minutos de captura y tienes cuatro semanas más.'),
nu('Lunes en Centro: sobraron 19 y 20 conchas. ¿Cuál es el promedio?',19.5,'(19+20)/2','39 entre 2.','Dos lunes parecidos. Ya no se ve como casualidad.'),
ok('Ordena cómo llegaste a la causa.',['Se tira 1 de cada 6 panes','Sobre todo en Centro','Los lunes y martes','Porque mandan lo mismo todos los días'],'Del tamaño al porqué.','Esos cuatro renglones SON tu presentación.')],
'Cuando un número junto dice una cosa y separado dice otra, acuérdate de Simpson: siempre hay que mirar por grupo.\nLa explicación no la da el dato: la da la gente. El dato te dice a quién preguntarle.\nSi la causa que hallaste te sorprende a ti y no a la cajera, seguramente es cierta.')

lec('Jueves: la propuesta',[
T('Una causa sin propuesta es un chisme. ¿Qué harían distinto el lunes?',tb=tb(['Centro','hoy','propongo'],[['lunes y martes, conchas','60','46'],['viernes, conchas','60','66'],['Norte, viernes','60','57']],'Un cambio que cabe en un papel')),
Y('Una regla sencilla: lo que se vendió en promedio cada día, más un colchón de 10 %.',LIM+'\ndf["dia"] = pd.to_datetime(df["fecha"]).dt.dayofweek\nm = df.pivot_table(index="sucursal", columns="dia", values="vendido", aggfunc="mean")\nprint((m * 1.1).round())',archivos={'ventas.csv':V1})],[
py(w,'Calcula cuánto hornear por sucursal y producto: promedio de vendido × 1.1, redondeado a entero. Muestra el diccionario.','print((df.groupby(["sucursal", "producto"])["vendido"].mean() * 1.1).round().astype(int).to_dict())','groupby con lista, mean() * 1.1','Una regla que se explica en una frase le gana a un modelo que nadie entiende.',**G()),
el('¿Por qué un colchón de 10 % y no hornear justo lo del promedio?','Porque la mitad de los días se quedaría sin pan',['Porque la mitad de los días se quedaría sin pan','Porque el horno no puede hacer cantidades exactas','Porque sobrar pan le da buena imagen al lugar'],'El promedio es el centro: hay días arriba.','Quedarse corto cuesta la venta; pasarse cuesta la masa. Lo viste en Optimización.'),
nu('Tirar un pan cuesta 6 y no vender uno que querían deja de ganar 8. ¿Qué proporción de días conviene no quedarse corto? En %, sin decimales.',57,'round(8/(8+6)*100)','8 entre 14.','Un poquito arriba de la mitad. El colchón de 10 % suena bien.',u='%'),
nu('Con la propuesta se tirarían 5 % en lugar de 15 % de 200 panes diarios, a 6 pesos. ¿Cuántos pesos ahorra en 30 días?',3600,'200*.10*6*30','20 panes menos al día.','3,600 al mes. Tu semana de trabajo se paga y sobra.'),
el('¿Cómo le das la propuesta al panadero?','Una hoja pegada junto al horno: día y cantidad',['Una hoja pegada junto al horno: día y cantidad','Un tablero en línea con usuario y contraseña','El archivo de Python con sus instrucciones'],'¿Qué tiene a mano a las 4 de la mañana?','Harina en las manos. Papel grande y letra grande.'),
el('¿Qué puede salir mal?','Que un lunes festivo se llene y falte pan',['Que un lunes festivo se llene y falte pan','Que baje demasiado el precio de la harina','Que a los clientes les guste mucho el cambio'],'¿Qué no está en tus datos?','Lo escribes en la hoja: “si hay puente, hornea como viernes”.')],
'La propuesta tiene cuatro partes: qué cambia, cuánto ahorra, qué puede salir mal y cómo sabremos si funcionó.\nPregúntale al panadero antes de presentarla. Si la masa se hace por tandas de 24, tu 46 no existe: son 48.\nProponer algo reversible facilita el sí: “dos semanas, y si no, regresamos”.')

lec('Jueves: la gráfica',[
T('Hiciste once gráficas. Vas a enseñar una. La que hace que doña Lucha diga “¡ah!”.',graf=li(['lunes','martes','viernes'],[dict(v=[34,29,0],n='Centro'),dict(v=[5,2,15],n='Norte')],'Centro tira pan al inicio de semana')),
Y('Los datos de tu gráfica, ordenados. Título con la conclusión y no con el tema.',LIM+'\nimport matplotlib.pyplot as plt\nx = df.groupby("sucursal")["sobra"].sum()\nplt.bar(x.index, x.values)\nplt.title("En Centro sobra casi cuatro veces más pan")\nplt.show()',archivos={'ventas.csv':V1})],[
el('¿Qué título lleva?','“En Centro se tira pan lunes y martes”',['“En Centro se tira pan lunes y martes”','“Análisis de sobrantes por sucursal”','“Gráfica 1: sobra, día, sucursal”'],'¿Cuál dice algo aunque no mires la gráfica?','Si el título es la conclusión, ya ganaste la mitad.'),
el('¿Qué gráfica usas para comparar dos sucursales en tres días?','Barras o dos líneas, con el nombre al lado',['Barras o dos líneas, con el nombre al lado','Un pastel por cada uno de los tres días','Un mapa con las dos sucursales marcadas'],'¿Qué quieres que comparen los ojos?','Y sin leyenda aparte: el nombre va junto a su línea.'),
py(w,'Haz una gráfica de barras de la sobra total por sucursal, con plt.','import matplotlib.pyplot as plt\nx = df.groupby("sucursal")["sobra"].sum()\nplt.bar(x.index, x.values)\nplt.show()','plt.bar(x.index, x.values)','Dos barras. A veces es todo lo que hace falta.',**G()),
el('Tu eje de barras empieza en 20. ¿Qué pasa?','La diferencia se ve más grande de lo que es',['La diferencia se ve más grande de lo que es','Se aprovecha mejor el espacio de la hoja','Nada, porque los números están escritos'],'Las barras se leen por su largo.','Siempre desde cero. Tu verdad no necesita ayuda.'),
el('Doña Lucha no ve bien de cerca. ¿Qué haces?','Letra grande, pocos números y contraste',['Letra grande, pocos números y contraste','Le mando el archivo para que lo acerque','Se la explico y no le enseño la gráfica'],'¿Para quién es?','Para ella. Diseñar es acordarse de quién mira.'),
el('¿Qué quitas de la gráfica?','Todo lo que no ayuda a ver la conclusión',['Todo lo que no ayuda a ver la conclusión','Nada, para que se vea que hubo trabajo','El título, para que quede más limpia'],'¿Qué pasa si lo borras?','Si nadie lo extraña, sobraba. Cuadrícula, sombras, decimales.')],
'Las otras diez gráficas no se tiran: van al final, por si preguntan. Casi nunca preguntan.\nHaz la prueba de los cinco segundos: enséñasela a alguien, tápala y que te cuente qué vio.\nSi tu gráfica necesita una explicación de tres minutos, dibújala otra vez.')

lec('Viernes: contarlo',[
T('Diez minutos en la trastienda, entre costales. Sin proyector. Empiezas por el final.',tb=tb(['minuto','dices'],[['1','“Tiras 1 de cada 6 panes. Son casi 6 mil pesos al mes”'],['3','“Casi todo es en Centro, lunes y martes”'],['5','“Porque mandan 60 siempre, y esos días compran 41”'],['7','“Esta hoja dice cuánto hornear cada día”'],['9','“¿Lo probamos dos semanas?”']],'Tu guion')),
T('Lleva un ejemplo que ella pueda tocar.',tb=tb(['dato','historia'],[['“sobran 19 conchas en promedio”','“el lunes pasado fueron 19: el costal azul que vi en la puerta”']],'El mismo número'))],[
el('¿Cuál es tu primera frase?','“Se tira 1 de cada 6 panes, y ya sé dónde”',['“Se tira 1 de cada 6 panes, y ya sé dónde”','“Primero te explico cómo limpié tu archivo”','“Encontré varias cosas interesantes en los datos”'],'Si suena el teléfono en el minuto 2, ¿qué alcanzó a oír?','Lo más importante. Siempre primero.'),
el('“¿Y por qué no me cuadra con mi cuaderno?”','“Quité un renglón repetido y un día sin apuntar. Aquí está”',['“Quité un renglón repetido y un día sin apuntar. Aquí está”','“Es que el sistema redondea distinto a como lo haces tú”','“No importa, porque la diferencia es de menos de 4 %”'],'¿Por qué lo apuntaste el martes?','Para este momento. Ella asiente y ahora te cree todo lo demás.'),
el('“Mi papá siempre horneó 60.” ¿Qué contestas?','“Y le funcionó. Ahora hay oficinas enfrente; ¿probamos?”',['“Y le funcionó. Ahora hay oficinas enfrente; ¿probamos?”','“Los datos demuestran que la forma de tu papá está mal”','“Bueno, entonces lo dejamos así y no movemos nada”'],'¿De qué está hablando en realidad?','De su papá. Primero eso; luego el pan.'),
el('¿Qué dices que NO sabes?','Que son pocos días y falta ver un mes con puente',['Que son pocos días y falta ver un mes con puente','Nada, para no quitarle fuerza a la propuesta','Que quizá todo el análisis podría estar equivocado'],'¿Cuándo prefieres que se entere?','Hoy, de ti, y no en dos semanas, por sorpresa.'),
ok('Ordena tu plática.',['Cuánto se pierde','Dónde y cuándo','Por qué','Qué hacemos el lunes'],'Tamaño, lugar, razón, acción.','El método, si pregunta. No pregunta.'),
nu('Tienes 10 minutos y preparaste 14 láminas. A 2 minutos por lámina, ¿cuántas caben?',5,'10/2','10 entre 2.','Cinco. Y con una hoja de papel, también se puede.')],
'Ensáyalo una vez en voz alta. La primera vez que lo dices no puede ser la buena.\nDeja una hoja: la gráfica, tres frases y la tabla de cuánto hornear. Es lo que va a enseñarle a su hija en la noche.\nY escucha. En esa plática te enteras de que los martes también va un comedor a recoger pan.')

lec('Dos semanas después',[
T('Lo hicieron. Ahora toca lo que casi nadie hace: medir si funcionó.',graf=li(['antes 1','antes 2','después 1','después 2'],[dict(v=[23,21,9,7],n='Centro'),dict(v=[8,9,7,8],n='Norte (sin cambio)')],'Pan que se tira (%)')),
T('Norte no cambió nada. Es tu comparación: si las dos hubieran bajado igual, no sería por tu idea.',tb=tb(['','antes','después','cambio'],[['Centro','22','8','−14'],['Norte','8.5','7.5','−1'],['por la idea','','','−13']],'Diferencia de diferencias'))],[
nu('Centro pasó de 22 a 8 % y Norte de 8.5 a 7.5 %. ¿Cuántos puntos bajó por tu idea?',13,'(22-8)-(8.5-7.5)','14 menos 1.','Le quitas lo que habría bajado de todos modos.'),
py(w,'Calcula el cambio de cada sucursal (después menos antes). Muestra el diccionario con 1 decimal.','print({s: round(b - a, 1) for s, (a, b) in d.items()})','b - a para cada una','Negativo es bueno aquí. Dilo, porque confunde.',**S('d = {"Centro": (22, 8), "Norte": (8.5, 7.5)}','d = {"x": (1, 3)}')),
el('Bajó lo que se tira. ¿Qué revisas que no haya empeorado?','Que no se quede gente sin pan',['Que no se quede gente sin pan','Que el horno gaste menos gas','Que haya nuevos productos'],'¿Cuál es la forma fácil y tonta de no tirar pan?','No hornear. Por eso anotas a qué hora se acaba.'),
el('Un viernes faltaron cuernos. ¿Qué haces?','Subo el viernes y cambio la hoja',['Subo el viernes y cambio la hoja','Regreso a los 40 de siempre','Le digo que así es la estadística'],'¿Se arregla o se abandona?','Tu primera versión nunca es la última. La hoja dice “versión 2”.'),
el('Ahora ella quiere lo mismo para tortas, café y refrescos. ¿Qué haces?','Dejo listo el camino para repetirlo, y uno a la vez',['Dejo listo el camino para repetirlo, y uno a la vez','Le digo que sí a todo y lo tengo para el lunes','Le digo que el proyecto ya terminó y que ya no'],'¿Qué parte ya está hecha?','Tu código de limpieza sirve igual. El segundo tarda la tercera parte.'),
nu('Ahorra 3,600 al mes y te pagó 6,000. ¿En cuántos meses se paga? Con 1 decimal.',1.7,'round(6000/3600,1)','6,000 entre 3,600.','Menos de dos meses. Guarda ese número: es tu carta de presentación.')],
'Casi todos los proyectos se quedan sin medir. Si tú mides, ya eres distinto.\nCon permiso de ella, toma una foto de la hoja pegada junto al horno. Es la mejor imagen que puede tener tu portafolio.\nPregúntale si conoce a alguien más que se le vaya el dinero sin saber por dónde.')

lec('Al portafolio',[
T('Este proyecto ya terminó para ella. Para ti falta una tarde: contarlo donde otros lo vean.',tb=tb(['renglón','ejemplo'],[['qué pasaba','una panadería tiraba 1 de cada 6 panes'],['qué encontré','mandaban lo mismo todos los días'],['qué cambió','de 22 a 8 % en dos semanas'],['qué no sé','cómo se porta en diciembre']],'Cuatro renglones')),
T('Y el mismo proyecto te da tres cosas.',tb=tb(['sale','para'],[['una página','tu portafolio'],['un renglón','tu currículum'],['una historia de 90 segundos','tu entrevista']],'Uno por tres'))],[
el('¿Cuál va en tu currículum?','“Bajé de 22 a 8 % el pan tirado, con pandas y una regla simple”',['“Bajé de 22 a 8 % el pan tirado, con pandas y una regla simple”','“Realicé un análisis exploratorio de datos para una panadería”','“Manejo de pandas, matplotlib, limpieza de datos y tableros”'],'Verbo, resultado, con qué.','“Regla simple” también presume: supiste no complicarlo.'),
el('¿Puedes publicar los datos de doña Lucha?','Solo si ella dice que sí, y sin nombres',['Solo si ella dice que sí, y sin nombres','Sí, porque el análisis lo hice yo','Sí, si no digo en qué ciudad está'],'¿De quién son?','Si no quiere, inventa unos parecidos y di que son inventados.'),
el('En la entrevista: “¿qué harías distinto?”','“Pediría un mes más de datos antes de proponer”',['“Pediría un mes más de datos antes de proponer”','“Nada, porque la verdad salió muy bien todo”','“Usaría una red neuronal para predecir ventas”'],'¿Cuál suena a que aprendiste?','Tener lista esta respuesta impresiona más que el resultado.'),
py(w,'Haz la frase final con los números: “De 22 a 8 % (14 puntos menos)”. Usa a y b.','print(f"De {a} a {b} % ({a - b} puntos menos)")','f"De {a} a {b} % ..."','Puntos y no “por ciento menos”: de 22 a 8 son 14 puntos y 64 % menos. No los confundas.',**S('a = 22\nb = 8','a = 10\nb = 7')),
nu('De 22 a 8 %. ¿Qué porcentaje menos es? Sin decimales.',64,'round((22-8)/22*100)','14 entre 22.','Las dos formas son ciertas. Di cuál estás usando.',u='%'),
ok('Ordena tu página de proyecto.',['La respuesta en una frase','La gráfica','Cómo lo hice, en cinco renglones','El código, para quien quiera'],'Del que tiene prisa al que tiene tiempo.','Con el primer renglón ya entendió. Lo demás es para que se enamore.')],
'Tarea de verdad: busca un negocio cerca de ti y repite estos once pasos. Dos fines de semana. No cobres el primero, pero pide permiso para contarlo.\nSi no hay negocio a la mano, usa datos abiertos de tu ciudad: transporte, agua, precios. La pregunta tiene que importarte.\nCuando lo tengas, mándaselo a tres personas y pregunta qué no entendieron. Eso es lo que hay que arreglar.')

J1='''fecha,local,producto,hecho,vendido,precio
2026-04-06,Mercado,torta,50,31,45
2026-04-06,mercado,agua,80,78,20
2026-04-06,Plaza,torta,50,50,45
2026-04-06,Plaza,agua,80,44,20
2026-04-10,Mercado,torta,50,48,45
2026-04-10,Mercado,agua,80,80,20
2026-04-10, Plaza,torta,50,50,45
2026-04-10,Plaza,agua,80,41,20
2026-04-10,Plaza,agua,80,41,20
2026-04-11,Plaza,torta,50,,45
'''
J2='''fecha,local,producto,hecho,vendido,precio
2026-06-01,Uno,te,30,12,15
2026-06-01,uno ,pay,20,20,40
2026-06-02,Dos,te,30,30,15
2026-06-02,Dos,te,30,30,15
2026-06-02,Dos,pay,20,,40
'''
def R1(a='import pandas as pd\ndf = pd.read_csv("ventas.csv")'): return A({'ventas.csv':J1},{'ventas.csv':J2},a)
LJ='import pandas as pd\ndf = pd.read_csv("ventas.csv")\ndf["local"] = df["local"].str.strip().str.title()\ndf = df.drop_duplicates().dropna()\ndf["sobra"] = df["hecho"] - df["vendido"]'
lec('Reto final: ahora tú',[
T('Don Beto vende tortas y agua en dos locales. “Algo se me va, tú que le sabes.” Mismo camino, sin que nadie te diga el siguiente paso.',tb=tb(['tienes','quieres'],[['ventas.csv, sucio','saber qué hacer el lunes']],'Todo tuyo'))],[
py(w,'¿Cuántos renglones quedan si unificas local, quitas repetidos y luego huecos?','df["local"] = df["local"].str.strip().str.title()\ndf = df.drop_duplicates().dropna()\nprint(len(df))','strip y title, luego drop_duplicates y dropna','De diez a ocho, y sabes explicar los dos que faltan.',**R1()),
py(w,'¿Qué porcentaje de lo hecho sobra, en total? Con 1 decimal.','print(round(df["sobra"].sum() / df["hecho"].sum() * 100, 1))','sobra entre hecho','El número grande, primero.',**R1(LJ)),
py(w,'Ahora por local y producto: tabla con la suma de sobra.','print(df.pivot_table(index="local", columns="producto", values="sobra", aggfunc="sum"))','pivot_table con sum','Una celda grita: el agua de Plaza.',**R1(LJ)),
py(w,'¿Cuánto dinero de venta es la sobra de cada local? Diccionario, sin decimales.','df["pesos"] = df["sobra"] * df["precio"]\nprint(df.groupby("local")["pesos"].sum().astype(int).to_dict())','sobra * precio y groupby','En pesos Mercado también cuenta: una torta vale más que dos aguas.',**R1(LJ)),
py(w,'¿Qué se agotó? Muestra cuántas veces cada producto terminó con sobra 0, como diccionario.','print(df[df["sobra"] == 0].groupby("producto").size().to_dict())','Filtra sobra == 0 y cuenta','Las tortas de Plaza se acaban siempre. Ahí también se va dinero, y nadie lo ve.',**R1(LJ)),
el('Con eso, ¿qué propones?','Plaza: menos agua y más tortas; probar dos semanas',['Plaza: menos agua y más tortas; probar dos semanas','Cerrar Mercado, porque es donde más se desperdicia','Subirle el precio al agua, para compensar lo tirado'],'Una celda grande de sobra y otra siempre en cero.','Mueve lo que sobra a lo que falta. Un cambio, no cinco.'),
el('¿Qué dejas claro?','Que son tres días, y qué vamos a medir',['Que son tres días, y qué vamos a medir','Que los datos no mienten y es lo correcto','Que con más dinero haría un modelo mejor'],'¿Qué tan seguro estás?','Suficiente para probar, no para jurar.'),
el('Don Beto dice que sí. ¿Qué haces el lunes a las 7?','Estoy ahí, viendo si la hoja se entiende',['Estoy ahí, viendo si la hoja se entiende','Espero su llamada en caso de problemas','Empiezo el proyecto de otro negocio'],'¿Dónde pasan las cosas?','Acabas de hacer, de principio a fin, el trabajo de una analista. Ya no es “voy a ser”.')])
cierra('proyectos-basico.json','pry-b-jefe',TC)
