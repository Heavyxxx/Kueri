"""Datos y negocio, básico: 20 lecciones."""
import lim_ayuda as LA
from lim_ayuda import *
from mat_ayuda import fu
PRE[0]='neg-b-'
TEC=['df','["','"]','[',']','(',')','.sum()','.mean()','.median()','.groupby(','.round(','print(','=','/','*','-','+','.','"','==','>','<','.sort_values(','ascending=False','.head(','0','1','2','100']
def F(a,b=None,mas=''): return dict(antes=IP+'df = pd.read_csv("datos.csv")'+mas,archivos={'datos.csv':a},**(dict(otros={'datos.csv':b}) if b else {}))

lec('¿Cómo le va al negocio?',[
T('Una métrica es un número que te dice cómo va algo que te importa. Sirve si, al cambiar, tú harías algo distinto.',tb=tb(['número','¿es buena métrica?'],[['ventas de la semana','sí: si bajan, actúas'],['color del logo','no es número'],['visitas desde 1998','no: siempre sube']],'Tres candidatos')),
V('Este es el diario de una cafetería. De una tabla así salen casi todas las métricas.',H([['día','clientes','ventas','costo'],['lunes',80,6400,2600],['martes',75,6000,2500],['miércoles',90,7650,3000],['jueves',85,6800,2700]],'Cafetería'))],[
el('¿Cuál te ayuda a decidir algo mañana?','Cafés tirados por día',['Cafés tirados por día','Año en que abrió','Número de la calle'],'¿Cuál puede cambiar y te haría actuar?','Si sube, compras menos leche.'),
nu('El lunes entraron 80 clientes y se vendieron $6,400. ¿Cuánto gastó cada uno en promedio?',80,'6400/80','Ventas entre clientes.','Ya calculaste tu primera métrica: el ticket promedio.',u='$'),
ma('Toca el día con más ventas.',H([['día','clientes','ventas'],['lunes',80,6400],['martes',75,6000],['miércoles',90,7650],['jueves',85,6800]],'Cafetería'),'A4','Busca el número mayor en ventas.','También fue el día con más clientes.'),
el('“Los clientes están contentos.” ¿Cómo lo vuelves métrica?','Porcentaje que regresa en 30 días',['Porcentaje que regresa en 30 días','Preguntarle al dueño','Contar las mesas'],'¿Qué hace la gente contenta?','Lo que la gente hace dice más que lo que uno siente.'),
py(w,'Muestra las ventas totales de la tabla df.','print(df["ventas"].sum())','df["ventas"].sum()','Un número, toda la semana.',**F('día,clientes,ventas\nlunes,80,6400\nmartes,75,6000\nmiércoles,90,7650\n','día,clientes,ventas\nlunes,1,10\nmartes,2,20\n')),
ok('Ordena el camino de un buen análisis.',['Saber qué se quiere decidir','Elegir la métrica','Conseguir los datos','Calcular','Recomendar'],'Antes de los datos va la decisión.','El cálculo es solo un paso de cinco.')])

lec('Una estrella que guíe',[
T('Un negocio puede medir mil cosas. Conviene elegir una que resuma el valor que da: su métrica norte. Las demás la explican.',tb=tb(['negocio','métrica norte'],[['app de música','horas escuchadas por semana'],['restaurante','clientes que regresan'],['app de viajes','noches reservadas']],'Ejemplos')),
T('Una buena métrica norte sube solo si al cliente también le va bien. “Dinero cobrado” sube si cobras de más, y luego la gente se va.')],[
el('Una app para aprender idiomas. ¿Cuál es mejor métrica norte?','Personas que estudian cada semana',['Personas que estudian cada semana','Descargas','Correos enviados'],'¿Cuál muestra que de verdad sirve?','Descargar no es aprender.'),
el('¿Qué tiene de malo “número de llamadas atendidas” para soporte?','Sube si el producto falla más',['Sube si el producto falla más','Es difícil de contar','Nada'],'¿Más llamadas es buena noticia?','Mejor: problemas resueltos a la primera.'),
el('Pagas a un hospital por paciente dado de alta. ¿Qué podría pasar?','Dan de alta antes de tiempo',['Dan de alta antes de tiempo','Atienden mejor','Nada'],'La gente persigue lo que se premia.','Cuando una métrica se vuelve meta, deja de ser buena métrica. Es la ley de Goodhart.'),
ok('Ordena de lo general a lo particular.',['Clientes que regresan','Calificación del servicio','Minutos de espera','Número de cajas abiertas'],'¿Qué explica a qué?','Abrir una caja es algo que puedes hacer hoy. Lo de arriba cambia después.'),
el('Tu métrica norte bajó. ¿Qué miras?','Las métricas que la explican',['Las métricas que la explican','Otra métrica más bonita','Nada, ya subirá'],'¿Cuál pieza se movió?','Para eso se arma un árbol de métricas.'),
el('¿Cuántas métricas pones en la pared?','Unas cinco',['Unas cinco','Cincuenta','Ninguna'],'¿Cuántas puedes recordar?','Si todo es importante, nada lo es.')])

lec('Vender no es ganar',[
T('Ingresos es lo que entra. Costos es lo que sale. Ganancia es lo que queda. Se puede vender mucho y perder dinero.',graf=ba(['ingresos','costos','ganancia'],[120,95,25],'Un mes, en miles',res=2)),
T('Hay costos fijos, que pagas aunque no vendas, como la renta. Y variables, que crecen con cada venta, como el café y el vaso.',tb=tb(['fijo','variable'],[['renta','leche'],['sueldos','vasos'],['internet','comisión por tarjeta']],'Dos tipos de costo'))],[
nu('Vendiste $90,000 y gastaste $72,000. ¿Cuánto ganaste?',18000,'90000-72000','Lo que entra menos lo que sale.','El 20% de lo que vendiste.',u='$'),
el('¿Cuál es un costo fijo?','La renta del local',['La renta del local','El pan de cada torta','La bolsa'],'¿Cuál pagas aunque nadie compre?','Los fijos son los que quitan el sueño en meses malos.'),
nu('Cada torta se vende en $60 y sus ingredientes cuestan $25. ¿Cuánto deja cada una?',35,'60-25','Precio menos costo variable.','Con eso se pagan los costos fijos. Se llama margen de contribución.',u='$'),
nu('Si cada torta deja $35 y vendes 400, con $9,000 de renta y sueldos, ¿cuánto ganas?',5000,'35*400-9000','14,000 menos los fijos.','Primero se cubre lo fijo y luego empieza la ganancia.',u='$'),
py(w,'Crea la columna ganancia como ventas menos costo y muestra su suma.','df["ganancia"] = df["ventas"] - df["costo"]\nprint(df["ganancia"].sum())','df["ventas"] - df["costo"]','Mes por mes en una sola línea.',**F('mes,ventas,costo\nene,90,72\nfeb,80,75\nmar,110,80\n','mes,ventas,costo\nene,10,20\nfeb,30,15\n')),
el('Las ventas subieron 30% y la ganancia bajó. ¿Qué pudo pasar?','Los descuentos se comieron el margen',['Los descuentos se comieron el margen','Es imposible','Faltan clientes'],'¿Cómo vendes mucho más de golpe?','La trampa favorita de las promociones.')])

lec('¿Cuánto queda de cada peso?',[
T('El margen dice qué parte de cada peso vendido te quedas. Ganancia entre ventas.',graf=ci(['costo','te queda'],[65,35],'De cada $100 que vendes')),
T('No lo confundas con cuánto le subes al costo. Compras en $50 y vendes en $100: le subiste 100%, pero tu margen es 50%.',tb=tb(['','cuenta','resultado'],[['aumento sobre el costo','(100 − 50) / 50','100%'],['margen','(100 − 50) / 100','50%']],'Misma venta, dos números'))],[
nu('Vendes un café en $50 y te cuesta $15. ¿Cuál es el margen?',70,'(50-15)/50*100','35 entre 50.','Las bebidas suelen tener márgenes altos.',u='%'),
nu('Compras en $80 y quieres 60% de aumento sobre el costo. ¿En cuánto vendes?',128,'80*1.6','80 más el 60% de 80.','Y el margen es 37.5%, no 60%.',u='$'),
el('Producto A: margen 60%, vendes 10. Producto B: margen 20%, vendes 500. Los dos cuestan $100 al público. ¿Cuál deja más dinero?','B',['B','A'],'60 × 10 contra 20 × 500.','600 contra 10,000. El margen no es todo.'),
nu('Tu margen es 30% y das 10% de descuento. Vendías en $100. ¿Cuánto te queda ahora por venta?',20,'100*.9-70','Cobras 90 y cuesta 70.','Un descuento de 10% se llevó la tercera parte de tu ganancia.',u='$'),
py(w,'Crea margen como ganancia entre ventas y muestra la tabla con 2 decimales, de mayor a menor margen.','df["margen"] = df["ganancia"] / df["ventas"]\nprint(df.sort_values("margen", ascending=False).round(2))','df["ganancia"] / df["ventas"]','Lo que más se vende no siempre es lo que más deja.',**F('producto,ventas,ganancia\ncafé,900,630\npastel,600,240\nsándwich,800,200\n','producto,ventas,ganancia\na,10,1\nb,10,5\n')),
to('Toca el producto con mejor margen.',0,'café',ba(['café','pastel','sándwich'],[70,40,25],'Margen de cada producto',u='%'),'La barra más alta.','El café paga la renta.')])

lec('Cuánto gasta cada quien',[
T('Ticket promedio: ventas entre número de compras. Si no puedes traer más gente, puedes lograr que cada quien se lleve algo más.',graf=ba(['solo café','café y pan','café, pan y jugo'],[45,80,125],'Lo que paga cada cliente',u='')),
T('Ventas es una multiplicación: clientes × compras por cliente × ticket. Si subes cualquiera de las tres, suben las ventas.',tb=tb(['palanca','antes','después'],[['clientes','1,000','1,000'],['compras al mes','2','2'],['ticket','$80','$88'],['ventas','$160,000','$176,000']],'Subir 10% el ticket'))],[
nu('120 compras y $13,200 vendidos. ¿Cuál es el ticket promedio?',110,'13200/120','Divide.','Cada compra deja $110 en promedio.',u='$'),
nu('500 clientes compran 3 veces al mes con ticket de $60. ¿Cuánto vendes?',90000,'500*3*60','Las tres palancas.','Multiplica y listo.',u='$'),
nu('Subes 10% los clientes y 10% el ticket. ¿Cuánto suben las ventas, en porcentaje?',21,'(1.1*1.1-1)*100','1.1 × 1.1.','Un poquito más que 20: se multiplican entre sí.',u='%'),
el('¿Cómo subes el ticket sin subir precios?','Ofreciendo un paquete',['Ofreciendo un paquete','Abriendo más temprano','Repartiendo volantes'],'¿Quieres agrandar tu combo?','Lo demás trae más clientes, no más gasto de cada uno.'),
py(w,'Muestra el ticket promedio de cada sucursal con 1 decimal.','print(df.groupby("sucursal")["total"].mean().round(1))','groupby por sucursal y promedio de total','Cada renglón es una compra: el promedio ya es el ticket.',**F('sucursal,total\nCentro,80\nCentro,120\nNorte,60\nNorte,65\nCentro,70\n','sucursal,total\na,1\nb,5\nb,6\n')),
el('Un cliente compró para una boda: $40,000. ¿Qué le hace al ticket promedio?','Lo infla y engaña',['Lo infla y engaña','Nada','Lo baja'],'Un dato enorme jala el promedio.','Por eso también se mira la mediana.')])

lec('¿De cuántos, cuántos?',[
T('“Tuvimos 50 ventas” no dice nada solo. ¿Entraron 100 personas o 10,000? Una tasa compara contra el total: ventas entre visitas.',tb=tb(['tienda','visitas','ventas','conversión'],[['A','1,000','50','5%'],['B','200','30','15%']],'¿Cuál lo hace mejor?')),
T('Esa tasa se llama conversión. Sirve para comparar lugares, días o páginas de tamaños distintos.',graf=ci(['compran','no compran'],[5,95],'Conversión de 5%',gris=1))],[
nu('De 800 visitas, 24 compraron. ¿Cuál es la conversión?',3,'24/800*100','24 entre 800.','En tiendas en línea, entre 1 y 3% es común.',u='%'),
el('La tienda A vende 50 y la B 30. ¿Cuál atiende mejor a quien entra?','B',['B','A'],'15% contra 5%.','A vende más solo porque entra más gente.'),
nu('Tu página convierte 2% y quieres 100 ventas. ¿Cuántas visitas necesitas?',5000,'100/.02','100 entre 0.02.','O mejoras la página y necesitas menos.'),
nu('Pasaste de 2% a 3% de conversión. ¿Qué porcentaje subieron las ventas con las mismas visitas?',50,'(3-2)/2*100','De 20 ventas a 30.','Subió 1 punto, pero 50 por ciento. No es lo mismo.',u='%'),
py(w,'Crea conversión como compras entre visitas por 100, y muéstrala junto con canal, con 1 decimal.','df["conversión"] = (df["compras"] / df["visitas"] * 100).round(1)\nprint(df[["canal", "conversión"]])','df["compras"] / df["visitas"] * 100','Ya puedes comparar canales de cualquier tamaño.',**F('canal,visitas,compras\ncorreo,400,28\nredes,5000,60\nbuscador,1800,72\n','canal,visitas,compras\na,10,1\nb,20,10\n')),
el('“Las quejas subieron de 10 a 15.” ¿Qué preguntas?','¿Cuántas ventas hubo en cada mes?',['¿Cuántas ventas hubo en cada mes?','¿Quién se quejó?','¿Qué día fue?'],'¿Y si vendiste el triple?','Entonces las quejas en realidad bajaron.')])

EM=['visita','ve producto','al carrito','paga']
lec('El embudo',[
T('Para comprar en línea hay que pasar varios pasos, y en cada uno se va gente. Dibujarlo muestra dónde se cae.',graf=ba(EM,[1000,420,150,45],'Personas en cada paso')),
T('Se calcula la tasa de cada paso contra el anterior. El paso más débil es donde conviene trabajar primero.',tb=tb(['paso','pasan','tasa'],[['ve producto','420 de 1,000','42%'],['al carrito','150 de 420','36%'],['paga','45 de 150','30%']],'Paso a paso'))],[
nu('Al carrito llegan 150 y pagan 45. ¿Qué porcentaje paga?',30,'45/150*100','45 entre 150.','7 de cada 10 abandonan con el carrito lleno.',u='%'),
nu('De 1,000 visitas, 45 pagan. ¿Cuál es la conversión total?',4.5,'45/1000*100','El último entre el primero.','Es el producto de las tasas de cada paso.',u='%'),
to('Toca el paso donde se pierde más gente en número.',1,'ve producto',ba(EM,[1000,420,150,45],'Personas en cada paso'),'¿Dónde baja más la barra respecto a la anterior?','Se van 580 antes de ver un producto.'),
nu('Si logras que pague 40% en vez de 30% de los 150, ¿cuántas ventas tendrás?',60,'150*.4','40% de 150.','15 ventas más, sin una sola visita extra.'),
el('Mucha gente se va justo al ver el costo de envío. ¿Qué pruebas?','Mostrarlo desde el principio',['Mostrarlo desde el principio','Quitar productos','Más anuncios'],'¿Qué les sorprende al final?','La razón número uno de abandono en las encuestas.'),
py(w,'La columna personas va en orden de paso. Crea tasa como personas entre las del paso anterior, por 100, con 0 decimales. Usa shift(1). Muestra la tabla.','df["tasa"] = (df["personas"] / df["personas"].shift(1) * 100).round(0)\nprint(df)','df["personas"].shift(1) es el paso anterior','El primero queda vacío: no hay paso anterior.',**F('paso,personas\nvisita,1000\nve producto,400\ncarrito,120\npaga,60\n','paso,personas\na,10\nb,5\n'))])

lec('¿Comparado con qué?',[
T('Un número solo no es bueno ni malo. Se compara con el mes pasado, con el mismo mes del año pasado, con la meta o con la competencia.',graf=li(['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'],[dict(n='este año',v=[42,40,45,47,60,50,48,49,46,50,62,88]),dict(n='año pasado',v=[38,36,40,41,55,45,42,44,43,44,55,79])],'Ventas de una florería, en miles')),
T('Una florería siempre vende más en mayo. Comparar mayo con abril no dice nada. Mayo contra el mayo pasado, sí.')],[
el('Las ventas de enero bajaron 52% contra diciembre. ¿Te preocupas?','Primero lo comparo con enero pasado',['Primero lo comparo con enero pasado','Sí, es una crisis','No, nunca importa'],'¿Qué pasa cada enero?','Diciembre siempre es enorme.'),
nu('Mayo vendió 60 y el mayo pasado 55. ¿Cuánto creció, en porcentaje con un decimal?',9.1,'(60-55)/55*100','5 entre 55.','Contra abril habría sido 28%, y no significa nada.',u='%'),
nu('La meta era $200,000 y vendiste $184,000. ¿Qué porcentaje de la meta lograste?',92,'184/200*100','184 entre 200.','Faltaron 8 puntos.',u='%'),
el('¿Con qué comparas las ventas de un lunes?','Con otros lunes',['Con otros lunes','Con el domingo','Con el promedio de la semana'],'Un domingo no se parece a un lunes.','Peras con peras.'),
py(w,'Crea cambio como el porcentaje que creció este año contra el pasado, con 1 decimal, y muestra la tabla.','df["cambio"] = ((df["este"] - df["pasado"]) / df["pasado"] * 100).round(1)\nprint(df)','(nuevo - viejo) / viejo * 100','Siempre se divide entre el valor viejo.',**F('mes,este,pasado\nene,42,38\nfeb,40,36\nmar,45,40\n','mes,este,pasado\nene,5,10\nfeb,10,5\n')),
el('Tu cafetería creció 5% y el barrio entero 20%. ¿Cómo vas?','Perdiendo terreno',['Perdiendo terreno','Excelente','Igual'],'¿Quién se quedó con los clientes nuevos?','El mercado también es una comparación.')])

lec('Números que presumen',[
T('Una métrica de vanidad siempre sube y se ve linda, pero no ayuda a decidir. Seguidores totales, descargas acumuladas, visitas desde que abriste.',graf=[li(['1','2','3','4','5','6'],[10,19,27,33,37,39],'Descargas acumuladas, en miles'),li(['1','2','3','4','5','6'],[10,9,8,6,4,2],'Descargas nuevas por mes, en miles')]),
T('Las dos gráficas son de la misma app. La primera presume. La segunda avisa que se está muriendo.')],[
el('¿Cuál es métrica de vanidad?','Usuarios registrados desde 2015',['Usuarios registrados desde 2015','Usuarios activos esta semana','Ventas por visita'],'¿Cuál no puede bajar nunca?','Muchos de ellos ya ni recuerdan su contraseña.'),
nu('Los acumulados son 10, 19, 27 y 33. ¿Cuántas nuevas hubo en el último mes?',6,'33-27','La resta de los dos últimos.','Bajando desde 10. El acumulado lo escondía.'),
el('“¡1 millón de reproducciones!” ¿Qué preguntas?','¿Cuántos lo vieron completo y qué hicieron después?',['¿Cuántos lo vieron completo y qué hicieron después?','¿Quién lo subió?','¿Cuánto dura?'],'¿Cambió algo para el negocio?','Un segundo de reproducción también cuenta en muchas apps.'),
el('¿Cómo vuelves útil “tenemos 50,000 seguidores”?','De cada 100, cuántos compraron este mes',['De cada 100, cuántos compraron este mes','Tener 60,000','Ponerlo más grande'],'Vuélvelo una tasa con fecha.','Tasa, periodo y acción.'),
py(w,'total es acumulado. Crea nuevas con diff() y muestra la columna como lista, sin el vacío del principio.','df["nuevas"] = df["total"].diff()\nprint(df["nuevas"].dropna().tolist())','df["total"].diff()','diff deshace el acumulado.',**F('mes,total\n1,10\n2,19\n3,27\n4,33\n','mes,total\n1,5\n2,5\n3,9\n')),
el('Tu gráfica de ventas empieza en 95 y no en 0. ¿Qué efecto tiene?','Un cambio pequeño parece enorme',['Un cambio pequeño parece enorme','Ninguno','Se ve más pequeño'],'Ya lo viste en Visualización.','Presumir también se hace con los ejes.')])

lec('El cliente promedio no existe',[
T('Casi todos gastan unos $50 y uno gastó $900. El promedio dice $159, y nadie gasta $159.',graf=pu([40,45,50,50,55,60,70,900],0,1000,'Gasto de ocho clientes',media=1)),
T('Mira la mediana, que es el cliente de en medio, y separa a la gente en grupos. Las decisiones se toman por grupo.')],[
nu('Gastos: 40, 45, 50, 55 y 900. ¿Cuál es la mediana?',50,'50','El de en medio, ya ordenados.','El promedio es 218. ¿A quién describe?',u='$'),
el('El sueldo promedio de una empresa es $60,000 y la mediana $18,000. ¿Qué pasa ahí?','Unos pocos ganan muchísimo',['Unos pocos ganan muchísimo','Todos ganan $60,000','Hay un error'],'¿Qué jala el promedio?','La mitad gana menos de $18,000.'),
el('Tiempo de entrega promedio: 30 minutos. ¿Qué más quieres saber?','Cuánto tarda en los peores casos',['Cuánto tarda en los peores casos','Nada','La marca de la moto'],'¿Quién se queja?','Se usa el percentil 90 o 95: 1 de cada 10 espera más que eso.'),
py(w,'Muestra la mediana y el promedio de gasto, en ese orden, en un print.','print(df["gasto"].median(), df["gasto"].mean())','median() y mean()','Si son muy distintos, hay gente extrema.',**F('cliente,gasto\na,40\nb,45\nc,50\nd,55\ne,900\n','cliente,gasto\na,10\nb,20\nc,60\n')),
py(w,'Muestra el gasto mediano por tipo de cliente.','print(df.groupby("tipo")["gasto"].median())','df.groupby("tipo")["gasto"].median()','Dos mundos en la misma tabla.',**F('tipo,gasto\npersona,40\npersona,55\nempresa,900\nempresa,1200\npersona,50\n','tipo,gasto\nx,1\nx,3\ny,10\n')),
el('El promedio de hijos por familia es 1.8. ¿Cuántas familias tienen 1.8 hijos?','Ninguna',['Ninguna','La mayoría','La mitad'],'¿Se puede?','Un promedio puede no describir a nadie.')])

lec('¿Cuánto hay que vender?',[
T('El punto de equilibrio es cuando ya no pierdes, pero todavía no ganas. Costos fijos entre lo que deja cada venta.',graf=fu([dict(e='.06*x',n='ingresos'),dict(e='9+.025*x',n='costos',c=1)],[0,500],[0,30],'Ingresos y costos, en miles',ex='tortas vendidas')),
T('Renta y sueldos: $9,000. Cada torta deja $35. Necesitas 9,000 / 35, unas 258 tortas, para empezar a ganar.')],[
nu('Costos fijos de $12,000. Cada producto deja $40. ¿Cuántos hay que vender para no perder?',300,'12000/40','Fijos entre lo que deja cada uno.','Con 301 ya empiezas a ganar.'),
nu('Con ese mismo negocio, vendes 450. ¿Cuánto ganas?',6000,'(450-300)*40','Los que pasan de 300, por 40.','Pasando el equilibrio, los $40 completos son tuyos.',u='$'),
mo('Mueve las ventas hasta ganar al menos $5,000. Los fijos son $9,000 y cada torta deja $35.','k',[0,600,50,100],[['=k','tortas','',0],['=35*k-9000','ganancia','',0]],['=35*k-9000',5000,8600],'400',fu('35*x-9000',[0,600],[-9000,12000],'Ganancia según las tortas',pts=[['k',None]],k=100,alto=130),'Donde la línea cruza cero es el equilibrio.','400 tortas: 5,000 justos.',ctl='Tortas'),
el('La renta sube $3,000. ¿Qué pasa con el punto de equilibrio?','Sube',['Sube','Baja','No cambia'],'Hay más que cubrir.','75 productos más, si cada uno deja $40.'),
el('¿Cuál baja más rápido tu punto de equilibrio?','Que cada venta deje más',['Que cada venta deje más','Más seguidores','Abrir otra sucursal'],'Está en el divisor.','Una sucursal nueva agrega costos fijos.'),
nu('Vendes $500 al día y tu equilibrio es de $12,000 al mes. ¿En qué día del mes empiezas a ganar?',24,'12000/500','Divide.','Muchos negocios viven de la última semana.')])

lec('Crecer sobre lo crecido',[
T('5% cada mes no son 60% en un año. Cada mes crece sobre lo que ya creció: 1.05 por sí mismo 12 veces, 80%.',graf=fu([dict(e='100*1.05**x',n='5% cada mes'),dict(e='100+5*x',n='5 fijos cada mes',p=1,c=1)],[0,24],[0,340],'Ventas según el mes',ex='mes')),
Y('Se calcula con una potencia.','print(round(100 * 1.05 ** 12, 1))\nprint(round((180 / 100) ** (1 / 12) - 1, 3))')],[
nu('Creces 10% dos años seguidos. ¿Cuánto creciste en total?',21,'(1.1**2-1)*100','1.1 × 1.1.','El segundo 10% ya se aplica sobre 110.',u='%'),
nu('Las ventas suben 50% y luego bajan 50%. Empezaste en 100. ¿En cuánto quedas?',75,'100*1.5*.5','150 y luego la mitad.','No vuelves al inicio. Subir y bajar lo mismo no empata.'),
py(w,'Con 8% mensual, muestra cuánto valen 1000 después de 6 meses, con 1 decimal.','print(round(1000 * 1.08 ** 6, 1))','1000 * 1.08 ** 6','La fórmula del interés compuesto.'),
el('Regla del 72: divide 72 entre el porcentaje y sabrás en cuánto se duplica. ¿Con 6% mensual?','12 meses',['12 meses','6 meses','72 meses'],'72 / 6.','Un truco para hacer cuentas en una junta.'),
el('Pasaste de 2 a 6 clientes: “¡crecimos 200%!”. ¿Qué dices?','Con números tan chicos el porcentaje engaña',['Con números tan chicos el porcentaje engaña','Increíble','Está mal calculado'],'Son 4 clientes.','Da siempre los dos: porcentaje y cantidad.'),
nu('De 200 a 288 en dos años. ¿Cuánto creciste cada año en promedio?',20,'((288/200)**.5-1)*100','La raíz de 1.44.','200 × 1.2 × 1.2. Se llama tasa anual compuesta.',u='%')])

lec('Los que regresan',[
T('Retención: de quienes te compraron, cuántos vuelven. Traer un cliente nuevo cuesta varias veces más que conservar a uno.',graf=li(['mes 0','1','2','3','4','5','6'],[100,46,35,31,29,28,28],'De cada 100 que llegaron',u='',desde=0)),
T('La curva cae rápido y luego se aplana. Lo plano son los que de verdad te adoptaron. Si nunca se aplana, tu producto es una cubeta con hoyos.')],[
nu('Llegaron 500 y al mes siguiente volvieron 210. ¿Cuál es la retención?',42,'210/500*100','210 entre 500.','El número que más miran las apps.',u='%'),
el('La curva de A termina plana en 28%. La de B baja a 3%. ¿Cuál negocio tiene futuro?','A',['A','B'],'¿Dónde se queda alguien?','Con B, todo cliente nuevo tapa a uno que se fue.'),
to('Toca el mes en que se va más gente.',1,'mes 1',ba(['mes 0','1','2','3','4','5'],[100,46,35,31,29,28],'Siguen contigo'),'¿Dónde baja más?','La primera semana decide casi todo.'),
el('¿Dónde conviene trabajar primero?','En los primeros días del cliente',['En los primeros días del cliente','En los que llevan 2 años','En el logo'],'¿Cuándo se va la mayoría?','Que descubran pronto para qué sirve.'),
py(w,'¿Quién regresó? Los clientes de enero están en ene y los de febrero en feb. Muestra qué parte de enero volvió: la intersección entre el tamaño de ene.','print(len(ene & feb) / len(ene))','len(ene & feb) / len(ene)','Los conjuntos de Python sirven justo para esto.',antes='ene = {"Ana", "Leo", "Eva", "Raúl"}\nfeb = {"Leo", "Raúl", "Sofía"}',otro='ene = {"a", "b"}\nfeb = {"c", "b"}'),
el('Una tienda de vestidos de novia tiene retención de 1%. ¿Es grave?','No, nadie compra uno cada mes',['No, nadie compra uno cada mes','Sí, va a cerrar'],'¿Cada cuánto se compra?','Ahí la métrica buena es cuántos te recomiendan.')])

lec('Los que se van',[
T('Churn es el porcentaje que cancela en un periodo. Es la otra cara de la retención. 5% al mes suena poco, pero en un año se va casi la mitad.',graf=fu('100*.95**x',[0,24],[0,105],'Clientes que quedan con 5% de bajas al mes',ex='mes',pts=[[12,None,'54']],guia=1)),
T('Si todos los meses se va la misma parte, un cliente dura en promedio 1 entre el churn. Con 5% son 20 meses.')],[
nu('Empezaste el mes con 400 clientes y 12 cancelaron. ¿Cuál es el churn?',3,'12/400*100','12 entre 400.','Se divide entre los que había al inicio.',u='%'),
nu('Con churn de 4% al mes, ¿cuántos meses dura un cliente en promedio?',25,'1/.04','1 entre 0.04.','Poco más de dos años.'),
nu('Tienes 1,000 clientes, se va 5% y llegan 70 nuevos. ¿Cuántos tienes al final?',1020,'1000-50+70','Menos 50 y más 70.','Corriste mucho para avanzar 20.'),
el('Bajas el churn de 5% a 4%. ¿Cuánto más dura un cliente?','De 20 a 25 meses',['De 20 a 25 meses','Un mes más','Nada'],'1/0.05 y 1/0.04.','Un punto que vale 25% más.'),
el('Una clienta canceló porque su tarjeta venció. ¿Qué haces?','Avisar antes de que venza',['Avisar antes de que venza','Regalarle un mes','Nada'],'Ella no quería irse.','Se llama baja involuntaria y puede ser la cuarta parte.'),
py(w,'Muestra cuántos quedan de 1000 después de 12 meses con 5% de bajas, redondeado.','print(round(1000 * 0.95 ** 12))','1000 * 0.95 ** 12','540: casi la mitad se fue.')])

lec('¿Cuánto cuesta traer a alguien?',[
T('CAC es lo que gastas para conseguir un cliente nuevo: todo lo de anuncios y ventas entre los clientes nuevos.',tb=tb(['canal','gasto','clientes','c/u'],[['redes','$20,000','80','$250'],['buscador','$15,000','100','$150'],['recomendados','$3,000','60','$50']],'¿Dónde pones el siguiente peso?')),
T('Cuidado con el promedio: los primeros clientes son fáciles. Si duplicas el gasto, casi nunca duplicas los clientes.',graf=li(['5','10','20','40','80'],[60,100,155,215,265],'Clientes según el gasto, en miles'))],[
nu('Gastaste $30,000 y llegaron 120 clientes nuevos. ¿Cuál es el CAC?',250,'30000/120','Divide.','¿Es caro? Depende de cuánto deja cada uno.',u='$'),
to('Toca el canal más barato por cliente.',2,'recomendados',ba(['redes','buscador','recomendados'],[250,150,50],'Costo por cliente nuevo'),'La barra más baja.','Que tus clientes te recomienden es el mejor anuncio.'),
nu('Con $40,000 llegan 215 clientes y con $80,000 llegan 265. ¿Cuánto cuesta cada uno de los clientes extra?',800,'40000/(265-215)','40,000 más entre 50 clientes más.','El promedio dice $302. Los últimos cuestan $800.',u='$'),
el('El CAC no incluye los sueldos del equipo de ventas. ¿Qué pasa?','Parece más barato de lo que es',['Parece más barato de lo que es','Está bien','Parece más caro'],'¿Es un gasto para conseguir clientes?','Pregunta siempre qué incluye.'),
py(w,'Crea cac como gasto entre clientes y muestra la tabla de menor a mayor cac.','df["cac"] = df["gasto"] / df["clientes"]\nprint(df.sort_values("cac"))','df["gasto"] / df["clientes"]','El canal de arriba merece más dinero, hasta que se agote.',**F('canal,gasto,clientes\nredes,20000,80\nbuscador,15000,100\nrecomendados,3000,60\n','canal,gasto,clientes\na,10,1\nb,10,5\n')),
el('Apagas los anuncios y las ventas casi no bajan. ¿Qué aprendiste?','Esos clientes iban a llegar de todos modos',['Esos clientes iban a llegar de todos modos','Nada','Que los anuncios sirven'],'¿A quién convencían?','La pregunta más valiosa en publicidad.')])

lec('¿Cuánto vale un cliente?',[
T('LTV es lo que un cliente te deja en toda su vida contigo: lo que deja al mes por los meses que se queda.',tb=tb(['dato','valor'],[['paga al mes','$200'],['margen','60%'],['deja al mes','$120'],['dura','20 meses'],['vale','$2,400']],'Una suscripción')),
T('La regla de costumbre: que valga al menos 3 veces lo que costó traerlo. Menos que eso, casi no queda para lo demás.',graf=ba(['lo que cuesta','lo que vale'],[600,2400],'Un cliente',res=1))],[
nu('Un cliente deja $80 al mes y dura 15 meses. ¿Cuánto vale?',1200,'80*15','Multiplica.','Usa lo que deja, no lo que paga.',u='$'),
nu('Vale $1,200 y costó $300 traerlo. ¿Cuántas veces lo recuperas?',4,'1200/300','Divide.','Más de 3: buen negocio.'),
nu('Costó $360 y deja $60 al mes. ¿En cuántos meses recuperas la inversión?',6,'360/60','Divide.','Si se van antes de 6 meses, pierdes con cada uno.'),
el('LTV/CAC = 0.8. ¿Qué pasa si traes más clientes?','Pierdes más dinero, más rápido',['Pierdes más dinero, más rápido','Ganas más','Nada'],'Cada uno cuesta más de lo que deja.','Crecer no arregla un negocio que pierde en cada venta.'),
el('LTV/CAC = 12. ¿Qué te dice?','Quizá podrías invertir más en crecer',['Quizá podrías invertir más en crecer','Que gastes menos','Que está mal'],'Cada peso regresa 12.','Estás dejando clientes sobre la mesa.'),
el('Empezaste hace 3 meses y dices que tus clientes duran 5 años. ¿Qué tal?','Es una suposición, no un dato',['Es una suposición, no un dato','Está probado','Es conservador'],'¿Alguno ha durado 5 años?','El LTV de un negocio nuevo se toma con pinzas.')])

lec('Unos pocos hacen casi todo',[
T('En muchos negocios, 20% de los productos hace 80% de las ventas. No es una ley exacta, pero casi siempre hay unos pocos que cargan con todo.',graf=ba(['A','B','C','D','E','F','G','H'],[42,25,12,8,5,4,3,1],'Ventas por producto',u='%')),
Y('Se ordena de mayor a menor y se acumula.','import pandas as pd\ns = pd.Series({"A": 42, "B": 25, "C": 12, "D": 8, "E": 5, "F": 4, "G": 3, "H": 1})\nprint(s.cumsum())')],[
nu('A vende 42%, B 25% y C 12%. ¿Cuánto suman los tres?',79,'42+25+12','Suma.','3 de 8 productos: casi todo el negocio.',u='%'),
py(w,'Ordena ventas de mayor a menor, acumula con cumsum() y divide entre el total. Muestra con 2 decimales.','s = df["ventas"].sort_values(ascending=False).cumsum() / df["ventas"].sum()\nprint(s.round(2))','sort_values, cumsum y dividir entre sum()','Busca dónde pasa de 0.8.',**F('producto,ventas\na,10\nb,400\nc,250\nd,40\ne,300\n','producto,ventas\na,1\nb,3\n')),
el('El producto H vende 1%. ¿Lo quitas?','Primero veo si alguien viene por él',['Primero veo si alguien viene por él','Sí, de inmediato','Nunca'],'¿Y si tu mejor cliente siempre lo lleva?','Mira con qué otros productos se compra.'),
el('Un solo cliente es 60% de tus ventas. ¿Qué es eso?','Un riesgo enorme',['Un riesgo enorme','Una bendición','Lo normal'],'¿Y si mañana se va?','Se llama concentración. Los bancos la revisan antes de prestar.'),
el('Dos fallas causan 75% de las quejas. ¿Por dónde empiezas?','Por esas dos',['Por esas dos','Por todas a la vez','Por la más fácil'],'Poco trabajo, mucho resultado.','Pareto sirve para problemas igual que para ventas.'),
to('Toca el producto con el que el acumulado pasa de 80% por primera vez.',3,'D',ba(['A','B','C','D','E','F'],[42,67,79,87,92,96],'Ventas acumuladas',u='%'),'El primero mayor que 80.','Cuatro productos de ocho.')])

lec('Preguntar antes de calcular',[
T('Tu jefa dice: “necesito los datos de ventas”. Si corres a hacer la tabla, seguro la harás tres veces. Primero pregunta qué va a decidir.',tb=tb(['te piden','pregunta'],[['los datos de ventas','¿qué vas a decidir con eso?'],['¿por qué bajó?','¿bajó contra qué?'],['un tablero','¿quién lo verá y cada cuánto?']],'Mejores preguntas')),
T('Repite lo que entendiste en una frase antes de empezar: “quieres saber si cerramos los domingos, ¿cierto?”.')],[
el('“¿Cómo van las ventas?” ¿Cuál es la mejor respuesta?','¿Buscas compararlas con la meta o con el año pasado?',['¿Buscas compararlas con la meta o con el año pasado?','Bien','Un archivo de 40 columnas'],'¿Qué quiere saber en realidad?','Una pregunta de diez segundos ahorra un día.'),
el('¿Cuál es una pregunta que los datos pueden contestar?','¿Venden más las tiendas que abren temprano?',['¿Venden más las tiendas que abren temprano?','¿Somos buenos?','¿Qué deberíamos soñar?'],'¿Cuál se puede medir?','Concreta y con dos cosas que comparar.'),
ok('Ordena la plática.',['¿Qué decisión hay que tomar?','¿Para cuándo?','¿Qué datos tenemos?','Te enseño un borrador mañana'],'La decisión primero.','Un borrador temprano evita sorpresas.'),
el('Te piden un número exacto para hoy y tardarías una semana. ¿Qué ofreces?','Un rango hoy y el exacto después',['Un rango hoy y el exacto después','Nada hasta la próxima semana','Un número inventado'],'¿Basta con “entre 8 y 10%”?','Muchas decisiones no necesitan decimales.'),
el('El resultado contradice lo que tu jefe cree. ¿Qué haces?','Lo reviso dos veces y se lo muestro con calma',['Lo reviso dos veces y se lo muestro con calma','Lo escondo','Cambio los datos'],'Primero asegúrate tú.','Tu trabajo vale justo por eso.'),
el('Si el resultado saliera al revés, la decisión sería la misma. ¿Conviene hacer el análisis?','No, no cambia nada',['No, no cambia nada','Sí, por si acaso'],'¿Para qué sirve entonces?','La mejor forma de decir que no con buenas razones.')])

lec('Un tablero que sí se usa',[
T('Arriba lo más importante, grande. Luego la tendencia. Al final, el detalle por si alguien pregunta. En cinco segundos se debe saber si vamos bien.',tb=tb(['parte','qué lleva'],[['arriba','3 a 5 números, cada uno contra su meta'],['en medio','la línea de los últimos meses'],['abajo','desglose por tienda o producto']],'De lo general al detalle')),
V('Cada número necesita su comparación. “$184,000” no dice nada. “$184,000, 92% de la meta” sí.',H([['métrica','hoy','meta','avance'],['ventas',184,200,'92%'],['regresan',41,40,'listo'],['ticket',112,110,'listo']],'Tablero, ventas en miles'))],[
el('Un tablero tiene 34 gráficas. ¿Qué haces?','Quitar las que nadie usa para decidir',['Quitar las que nadie usa para decidir','Agregar colores','Poner una página más'],'¿Cuántas puedes mirar en cinco segundos?','Pregunta de cada una: ¿quién hace qué con esto?'),
ma('Toca la métrica que necesita atención.',H([['métrica','hoy','meta'],['ventas',184,200],['regresan',41,40],['ticket',112,110]],'Tablero'),'A2','¿Cuál no llegó a su meta?','Las otras dos ya la pasaron.'),
el('¿Cada cuánto se actualiza un tablero de ventas diarias?','Cada día',['Cada día','Cada segundo','Cada año'],'¿Cada cuándo se toma la decisión?','En tiempo real suena bien, pero casi nadie lo necesita.'),
el('Dos tableros muestran ventas distintas. ¿Qué falta?','Una sola definición de “venta”',['Una sola definición de “venta”','Otro tablero','Más colores'],'¿Con impuestos o sin impuestos? ¿Con devoluciones?','El problema más común en las empresas.'),
el('¿Qué gráfica para ver si vamos mejorando?','Una línea en el tiempo',['Una línea en el tiempo','Un pastel','Una tabla de 300 renglones'],'¿Qué forma muestra el cambio?','Visualización y negocio van de la mano.'),
ok('Ordena el tablero de arriba hacia abajo.',['Ventas contra la meta','Ventas por mes','Ventas por tienda','Lista de compras del día'],'De lo general al detalle.','Quien tiene prisa se queda arriba.')])

CA='producto,precio,costo,vendidos\ncafé,45,12,1400\npastel,60,30,420\nsándwich,75,45,380\njugo,40,22,150\n';CA2='producto,precio,costo,vendidos\na,10,5,3\nb,20,18,10\nc,5,1,100\n'
lec('La cafetería de Lupita',[],[
el('Lupita dice: “vendo mucho y no me queda dinero”. ¿Qué miras primero?','Cuánto deja cada producto y los costos fijos',['Cuánto deja cada producto y los costos fijos','Sus seguidores','El color de las paredes'],'Vender no es ganar.','La respuesta suele estar en el margen.'),
py(w,'Crea deja como (precio − costo) × vendidos y muestra producto y deja, de mayor a menor.','df["deja"] = (df["precio"] - df["costo"]) * df["vendidos"]\nprint(df[["producto", "deja"]].sort_values("deja", ascending=False))','(df["precio"] - df["costo"]) * df["vendidos"]','El café carga con el negocio.',**F(CA,CA2)),
nu('Entre todo deja $72,900 al mes. La renta, los sueldos y la luz son $64,000. ¿Cuánto gana?',8900,'72900-64000','Lo que deja menos lo fijo.','Poco para tanto trabajo. Veamos qué mover.',u='$'),
nu('Si el sándwich pasa de $75 a $80 y vende los mismos 380, ¿cuánto más gana?',1900,'5*380','5 pesos por cada uno.','Los pequeños aumentos van directo a la ganancia.',u='$'),
to('De 100 personas que entran, ¿dónde se pierden más? Toca ese paso.',1,'se forma',ba(['entra','se forma','pide','regresa'],[100,62,57,24],'De cada 100'),'¿Dónde baja más la barra?','38 se van sin formarse. La fila es muy larga.'),
el('¿Qué pruebas primero?','Otra caja en la hora pico',['Otra caja en la hora pico','Más anuncios','Bajar todos los precios'],'¿Dónde se pierde la gente?','Traer más gente a una fila larga no ayuda.'),
nu('Otra caja cuesta $6,000 al mes y rescata 300 compras que dejan $32 cada una. ¿Cuánto gana Lupita?',3600,'300*32-6000','9,600 menos 6,000.','40% más de ganancia con un solo cambio.',u='$'),
ok('Ordena lo que le dices a Lupita.',['Puedes ganar 40% más con un cambio','Abre otra caja de 8 a 10','38 de cada 100 se van sin formarse','Lo medimos un mes y decidimos'],'Resultado, acción, razón, siguiente paso.','Ese orden sirve para cualquier negocio.')])
L[-1]['id']='neg-b-jefe'
assert len(L)==20,len(L)
fin('negocio-basico.json',TEC)
