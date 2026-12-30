"""Datos y negocio, intermedio: 20 lecciones."""
import lim_ayuda as LA
from lim_ayuda import *
from mat_ayuda import fu
PRE[0]='neg-i-'
TEC=['df','["','"]','[',']','(',')','.sum()','.mean()','.groupby(','.pivot_table(','.nunique()','.round(','print(','=','/','*','-','+','.','"','==','>','<','.unstack()','.map(','index=','columns=','values=','0','1','2','100']
def F(a,b=None,mas='',ini=IP): return dict(antes=ini+'df = pd.read_csv("datos.csv")'+mas,archivos={'datos.csv':a},**(dict(otros={'datos.csv':b}) if b else {}))
NI='import numpy as np\nimport pandas as pd\n'

lec('Generaciones de clientes',[
T('Una cohorte es el grupo que llegó en el mismo periodo. Compararlas dice si lo que haces hoy funciona mejor que lo de antes.',graf=li(['mes 0','1','2','3','4'],[dict(n='llegaron en enero',v=[100,40,28,22,20]),dict(n='llegaron en junio',v=[100,55,44,39,37])],'De cada 100, cuántos siguen',desde=0)),
V('Se acomoda en triángulo: cada renglón es una generación y cada columna los meses que lleva contigo.',H([['llegó en','mes 0','mes 1','mes 2','mes 3'],['enero','100%','40%','28%','22%'],['febrero','100%','43%','31%',''],['marzo','100%','52%','',''],['abril','100%','','','']],'Tabla de cohortes'))],[
el('La cohorte de junio retiene mejor. ¿Qué concluyes?','Algo mejoró entre enero y junio',['Algo mejoró entre enero y junio','La gente de junio es más buena','Nada'],'¿Qué cambió en el producto?','Ahora toca averiguar qué fue.'),
ma('Toca la retención al mes 1 de quienes llegaron en marzo.',H([['llegó en','mes 0','mes 1','mes 2'],['enero','100%','40%','28%'],['febrero','100%','43%','31%'],['marzo','100%','52%','']],'Tabla de cohortes'),'C4','Renglón marzo, columna mes 1.','Subió de 40 a 52 en dos generaciones.'),
el('¿Por qué el triángulo tiene casillas vacías?','Ese tiempo aún no pasa para los nuevos',['Ese tiempo aún no pasa para los nuevos','Se perdieron los datos','Nadie volvió'],'¿Quién llegó en abril ya tiene 3 meses?','Vacío no es cero.'),
nu('En enero llegaron 800 y al mes 3 siguen 176. ¿Cuál es la retención?',22,'176/800*100','176 entre 800.','Siempre contra el tamaño inicial de su cohorte.',u='%'),
el('Tus clientes activos totales suben, pero cada cohorte retiene menos. ¿Qué pasa?','Los nuevos tapan que se van los demás',['Los nuevos tapan que se van los demás','Todo va muy bien','Es imposible'],'¿Qué ocurre cuando dejes de anunciar?','El total esconde el problema y las cohortes lo muestran.'),
el('¿Qué tamaño de cohorte usas para una app diaria?','Semanas',['Semanas','Años','Siglos'],'¿Qué tan rápido decide la gente si se queda?','Para una aseguradora usarías años.')])

CO='cliente,llegó,mes\na,1,1\na,1,2\na,1,3\nb,1,1\nb,1,2\nc,1,1\nd,2,2\nd,2,3\ne,2,2\ne,2,3\nf,2,2\n';CO2='cliente,llegó,mes\na,1,1\nb,1,1\nb,1,2\nc,2,2\n'
lec('La tabla con código',[
Y('Necesitas dos cosas de cada compra: cuándo llegó ese cliente y cuántos meses han pasado. Luego cuentas clientes distintos.','import pandas as pd\ndf = pd.read_csv("compras.csv")\ndf["edad"] = df["mes"] - df["llegó"]\nt = df.pivot_table(index="llegó", columns="edad", values="cliente", aggfunc="nunique")\nprint(t)',archivos={'compras.csv':CO}),
T('Al final divides cada renglón entre su primera columna y tienes porcentajes.')],[
py(w,'Crea edad como mes menos llegó y muestra sus valores como lista.','df["edad"] = df["mes"] - df["llegó"]\nprint(df["edad"].tolist())','df["mes"] - df["llegó"]','0 es el mes en que llegó.',**F(CO,CO2)),
py(w,'Si no tienes la columna llegó, sácala: el primer mes de cada cliente, con groupby y min.','print(df.groupby("cliente")["mes"].min())','df.groupby("cliente")["mes"].min()','Cada cliente con su fecha de nacimiento contigo.',**F(CO,CO2)),
py(w,'Haz la tabla: index llegó, columns edad, values cliente, aggfunc "nunique". Muéstrala.','t = df.pivot_table(index="llegó", columns="edad", values="cliente", aggfunc="nunique")\nprint(t)','aggfunc="nunique" cuenta clientes distintos.','nunique, no count: quien compró tres veces cuenta una.',**F(CO,CO2,'\ndf["edad"] = df["mes"] - df["llegó"]')),
py(w,'t tiene los conteos. Divide cada renglón entre su columna 0 con div(t[0], axis=0) y muestra 2 decimales.','print(t.div(t[0], axis=0).round(2))','t.div(t[0], axis=0)','Tu tabla de cohortes, lista para presumir.',**F(CO,CO2,'\ndf["edad"] = df["mes"] - df["llegó"]\nt = df.pivot_table(index="llegó", columns="edad", values="cliente", aggfunc="nunique")')),
el('¿Por qué nunique y no count?','Un cliente puede comprar varias veces al mes',['Un cliente puede comprar varias veces al mes','Es más rápido','Dan lo mismo'],'Quieres gente, no compras.','El error más común en esta tabla.'),
el('¿Qué gráfica le queda a una tabla de cohortes?','Un mapa de calor',['Un mapa de calor','Un pastel','Un histograma'],'Renglones, columnas y un número en cada cruce.','sns.heatmap: ya lo hiciste en Visualización.')])

RF='cliente,días,compras,gasto\nAna,5,12,9000\nLeo,200,1,300\nEva,12,3,800\nRaúl,150,15,14000\nSofía,30,8,4000\n';RF2='cliente,días,compras,gasto\na,1,1,1\nb,300,9,900\nc,10,20,50\n'
lec('No todos los clientes son iguales',[
T('Con tres preguntas separas a cualquier clientela. ¿Hace cuánto compró? ¿Cuántas veces? ¿Cuánto ha gastado? Se conoce como RFM.',tb=tb(['compró','muchas veces','pocas veces'],[['hace poco','campeones: cuídalos','nuevos: enamóralos'],['hace mucho','en riesgo: ¡llámales!','dormidos: un correo y ya']],'Cuatro grupos')),
Y('Dos condiciones bastan para empezar.','import pandas as pd\ndf = pd.read_csv("clientes.csv")\nriesgo = df[(df["días"] > 90) & (df["compras"] >= 5)]\nprint(riesgo)',archivos={'clientes.csv':RF})],[
el('Raúl compró 15 veces, pero hace 150 días que no viene. ¿Qué es?','En riesgo',['En riesgo','Campeón','Nuevo'],'Era muy bueno y dejó de venir.','El grupo más rentable para llamar hoy.'),
py(w,'Muestra los nombres de los campeones, con 30 días o menos y 5 compras o más, como lista.','c = df[(df["días"] <= 30) & (df["compras"] >= 5)]\nprint(c["cliente"].tolist())','(df["días"] <= 30) & (df["compras"] >= 5)','A ellos no les des descuentos: dales las gracias.',**F(RF,RF2)),
py(w,'¿Qué parte del gasto total viene de clientes que llevan más de 90 días sin comprar? Muestra 2 decimales.','r = df[df["días"] > 90]["gasto"].sum() / df["gasto"].sum()\nprint(round(r, 2))','Suma filtrada entre la suma total.','La mitad del dinero está dormida.',**F(RF,RF2)),
el('Mandas el mismo correo a todos. ¿Qué pierdes?','Le regalas descuento a quien ya iba a comprar',['Le regalas descuento a quien ya iba a comprar','Nada','Tiempo'],'¿Ana lo necesitaba?','Cada grupo merece su mensaje.'),
nu('Llamas a 200 clientes en riesgo. Vuelve 12% y cada uno deja $600. ¿Cuánto recuperas?',14400,'200*.12*600','24 clientes por 600.','Una tarde de llamadas.',u='$'),
el('RFM y k-means hacen algo parecido. ¿Qué ventaja tiene RFM?','Cualquiera entiende las reglas',['Cualquiera entiende las reglas','Usa más datos','Es más exacto'],'“Más de 90 días sin venir.”','Muchas veces lo sencillo se usa y lo complicado se admira.')])

lec('¿Qué movió las ventas?',[
T('Ventas = visitas × conversión × ticket. Cuando bajan, una de las tres se movió. Dibuja el árbol y revisa rama por rama.',tb=tb(['','mayo','junio','cambio'],[['visitas','10,000','10,200','+2%'],['conversión','3.0%','2.4%','−20%'],['ticket','$500','$505','+1%'],['ventas','$150,000','$123,624','−18%']],'¿Quién fue?')),
T('Ya sabes que fue la conversión. Repite: ¿en celular o en computadora? ¿En qué paso del embudo? Cada pregunta corta el problema a la mitad.')],[
el('En la tabla, ¿dónde buscas la causa?','En la conversión',['En la conversión','En las visitas','En el ticket'],'¿Cuál cambió de verdad?','Las otras dos hasta subieron.'),
nu('Visitas +10%, conversión −10%, ticket igual. ¿Cuánto cambian las ventas, en porcentaje?',-1,'(1.1*.9-1)*100','1.1 × 0.9.','No se cancelan del todo.',u='%',neg=1),
nu('10,000 visitas, 2% de conversión y ticket de $400. ¿Cuánto vendes?',80000,'10000*.02*400','200 compras por 400.','Con esta cuenta puedes simular cualquier cambio.',u='$'),
py(w,'Crea ventas como visitas × conversión × ticket y muestra cuánto cambió junio contra mayo, en porcentaje con 1 decimal. Mayo es el renglón 0 y junio el 1.','df["ventas"] = df["visitas"] * df["conversión"] * df["ticket"]\nprint(round((df["ventas"][1] / df["ventas"][0] - 1) * 100, 1))','df["ventas"][1] / df["ventas"][0] - 1','El árbol en una línea.',**F('mes,visitas,conversión,ticket\nmayo,10000,0.03,500\njunio,10200,0.024,505\n','mes,visitas,conversión,ticket\na,10,0.5,2\nb,20,0.5,2\n')),
el('La conversión cayó solo en celulares Android desde el martes. ¿Qué sospechas?','Algo se rompió en esa versión',['Algo se rompió en esa versión','La economía','El clima'],'¿Qué es tan específico?','Mientras más preciso el “dónde”, más fácil el “por qué”.'),
ok('Ordena la investigación.',['¿De verdad bajó o es un error de datos?','¿Qué rama del árbol se movió?','¿En qué segmento?','¿Qué cambió ese día?'],'Primero confirma que es real.','La mitad de las alarmas son problemas de datos.')])

lec('El promedio que miente al revés',[
T('La conversión subió en celular y también en computadora. Y aun así, el total bajó. ¿Cómo? Porque ahora entra más gente por celular, donde se compra menos.',tb=tb(['','antes','ahora'],[['computadora','5.0% de 8,000','5.5% de 3,000'],['celular','2.0% de 2,000','2.4% de 9,000'],['total','4.4%','3.2%']],'Los dos suben, el total baja')),
T('Es el efecto mezcla, primo de la paradoja de Simpson que viste en Estadística. Antes de culpar a alguien, revisa si cambió la composición.')],[
nu('Ahora: 5.5% de 3,000 y 2.4% de 9,000. ¿Cuántas compras son en total?',381,'.055*3000+.024*9000','165 más 216.','381 de 12,000 es 3.2%.'),
el('El sueldo promedio de la empresa bajó, pero a todos les subieron. ¿Cómo?','Contrataron a mucha gente que empieza',['Contrataron a mucha gente que empieza','Es imposible','Alguien miente'],'¿Quién entró al promedio?','La mezcla cambió.'),
el('Un hospital tiene más muertes que otro. ¿Es peor?','Hay que ver qué tan graves llegan sus pacientes',['Hay que ver qué tan graves llegan sus pacientes','Sí','No'],'¿A dónde mandan los casos difíciles?','Se comparan pacientes parecidos.'),
py(w,'Muestra la conversión de cada canal: compras entre visitas, con 3 decimales, y en otra línea la total.','print((df["compras"] / df["visitas"]).round(3).tolist())\nprint(round(df["compras"].sum() / df["visitas"].sum(), 3))','La total es suma entre suma, no el promedio de las tasas.','Promediar tasas sin pesar es un error clásico.',**F('canal,visitas,compras\ncomputadora,3000,165\ncelular,9000,216\n','canal,visitas,compras\na,10,5\nb,90,9\n')),
nu('Tienda A convierte 10% con 100 visitas y la B 2% con 900. ¿Cuál es la conversión conjunta?',2.8,'(10+18)/1000*100','10 más 18 compras entre 1,000 visitas.','No 6%, que es el promedio de las dos tasas.',u='%'),
el('¿Cómo comparas dos meses sin que la mezcla te engañe?','Dejo fija la proporción de cada grupo',['Dejo fija la proporción de cada grupo','Uso solo el total','Uso el mayor'],'¿Qué habría pasado con la mezcla de antes?','Así separas “mejoramos” de “cambió quién entra”.')])

lec('El ritmo del año',[
T('Las ventas de juguetes no suben en diciembre porque seas genial. Cada mes tiene su factor: cuánto vende contra el promedio del año.',graf=ba(['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'],[.7,.7,.8,1.1,.8,.8,.9,.9,.7,.8,1.2,2.6],'Factor de cada mes')),
T('Divide las ventas entre su factor y ves la tendencia limpia. Se llama desestacionalizar.')],[
nu('Vendiste $260,000 en diciembre, cuyo factor es 2.6. ¿Cuánto es sin el efecto del mes?',100000,'260000/2.6','Divide entre el factor.','Un mes normal, disfrazado de fiesta.',u='$'),
el('Enero: $77,000 con factor 0.7. Diciembre: $260,000 con factor 2.6. ¿En cuál te fue mejor?','En enero',['En enero','En diciembre'],'Divide cada uno.','110,000 contra 100,000. El negocio va mejorando.'),
nu('El promedio esperado es $120,000 por mes. ¿Cuánto esperas en noviembre, con factor 1.2?',144000,'120000*1.2','Multiplica.','Así se reparte una meta anual con sentido.',u='$'),
py(w,'Calcula el factor de cada mes: ventas entre el promedio de ventas, con 2 decimales. Muéstralo como lista.','print((df["ventas"] / df["ventas"].mean()).round(2).tolist())','df["ventas"] / df["ventas"].mean()','Con varios años, promedias el factor de cada mes.',**F('mes,ventas\nene,70\nfeb,90\nmar,100\nabr,140\n','mes,ventas\nene,1\nfeb,3\n')),
el('Semana Santa cae a veces en marzo y a veces en abril. ¿Qué cuidas?','Comparar con el mes en que cayó el año pasado',['Comparar con el mes en que cayó el año pasado','Nada','Quitar abril'],'¿Marzo es igual cada año?','Pasa igual con el Buen Fin y con los puentes.'),
el('Lanzas una promoción en diciembre y las ventas suben 150%. ¿Funcionó?','No se sabe: diciembre sube solo',['No se sabe: diciembre sube solo','Sí','No'],'¿Cuánto habría subido sin ella?','Para saberlo hace falta un experimento.')])

lec('Probar en vez de discutir',[
T('¿Botón verde o azul? ¿Con envío gratis o con descuento? No lo discutas en una junta. Muéstrale una versión a la mitad y otra a la otra mitad, al azar, al mismo tiempo.',graf=ba(['A: como hoy','B: envío gratis'],[3.1,3.8],'Conversión de cada grupo',u='%',res=1)),
T('El azar es la magia. Hace que los dos grupos sean iguales en todo, menos en lo que cambiaste. Si uno gana, fue por eso.')],[
el('Pruebas A en marzo y B en abril. ¿Qué falla?','Otras cosas cambiaron entre meses',['Otras cosas cambiaron entre meses','Nada','Abril es más corto'],'¿Quincena, vacaciones, clima?','Siempre al mismo tiempo.'),
el('Muestras B solo a quienes entran por celular. ¿Qué falla?','Los grupos ya eran distintos',['Los grupos ya eran distintos','Nada','Es más barato'],'¿Compran igual en celular?','Al azar, o no puedes decir que fue por B.'),
nu('A convirtió 3.0% y B 3.6%. ¿Qué porcentaje mejoró B?',20,'(3.6-3)/3*100','0.6 entre 3.0.','0.6 puntos, 20 por ciento.',u='%'),
ok('Ordena el experimento.',['Escribir qué crees que pasará y por qué','Elegir una sola métrica','Decidir cuánta gente y cuántos días','Repartir al azar','Esperar hasta el final','Decidir'],'Todo se decide antes de empezar.','Escribirlo antes evita engañarte después.'),
el('Cambiaste el botón, el precio y la foto a la vez, y ganó B. ¿Qué aprendiste?','Que el paquete funciona, pero no cuál parte',['Que el paquete funciona, pero no cuál parte','Que fue el botón','Nada'],'Tres cambios, un resultado.','Un cambio a la vez enseña más.'),
el('Antes del experimento pruebas A contra A. ¿Para qué?','Para ver que el reparto y la medición funcionan',['Para ver que el reparto y la medición funcionan','Por error','Para ganar tiempo'],'Si A le gana a A...','Algo está roto. Es una revisión barata.')])

lec('¿Cuánta gente necesito?',[
T('Con pocas personas, la suerte pesa más que tu cambio. Mientras más pequeño sea lo que quieres detectar, más gente necesitas.',graf=li(['0.2','0.5','1','1.5','2'],[122,20,5,2.2,1.3],'Personas por grupo, en miles, según los puntos que quieres notar (con 3% de base)')),
Y('Una regla rápida: 16 × p × (1 − p) / d², por grupo. p es tu tasa actual y d el cambio que quieres notar.','p = 0.03\nfor d in [0.01, 0.005, 0.002]:\n    n = 16 * p * (1 - p) / d ** 2\n    print(d, round(n))')],[
py(w,'Con p = 0.10 y d = 0.02, muestra cuántas personas por grupo hacen falta, redondeado.','print(round(16 * p * (1 - p) / d ** 2))','16 * p * (1 - p) / d ** 2','Y son dos grupos: el doble en total.',antes='p, d = 0.10, 0.02',otro='p, d = 0.05, 0.01'),
el('Quieres notar un cambio de la mitad de tamaño. ¿Cuánta más gente?','4 veces más',['4 veces más','2 veces más','La misma'],'d está al cuadrado.','Por eso los cambios diminutos solo los prueban empresas enormes.'),
nu('Necesitas 7,200 por grupo y entran 1,200 al día en total. ¿Cuántos días dura?',12,'7200*2/1200','Son dos grupos.','Redondea a semanas completas: 14 días.'),
el('Te faltan 8 meses para juntar la gente. ¿Qué haces?','Probar un cambio más grande',['Probar un cambio más grande','Esperar 8 meses','Decidir con 3 días'],'¿Qué hace que d sea mayor?','Prueba algo atrevido, no un tono de azul.'),
el('¿Por qué semanas completas?','El fin de semana la gente compra distinto',['El fin de semana la gente compra distinto','Por orden','Para descansar'],'¿El lunes es igual al sábado?','Al menos una, mejor dos.'),
mo('Mueve el cambio que quieres notar hasta necesitar menos de 10 mil personas por grupo.','k',[.2,2,.1,.2],[['=k','puntos','',1],['=16*.03*.97/(k/100)**2/1000','miles por grupo','',1]],['=16*.03*.97/(k/100)**2/1000',5.4,10],'0.7',fu('4.656/(x*x)',[.2,2],[0,120],'Miles de personas por grupo',pts=[['k',None]],k=.2,ex='puntos que quieres notar',alto=120),'Sube el cambio.','Notar 0.7 puntos pide 9,500 por grupo.',ctl='Cambio')])

lec('¿Ganó de verdad?',[
T('B sacó 3.6% y A 3.0%. ¿Es real o suerte? Calcula un rango para la diferencia. Si no toca el cero, le crees.',tb=tb(['gente','dif.','rango de 95%','¿le crees?'],[['10,000','0.6','de 0.1 a 1.1','sí'],['1,000','0.6','de −1.0 a 2.2','todavía no']],'La misma diferencia')),
Y('La cuenta usa el error estándar que ya conoces.','import numpy as np\nna, ca = 10000, 300\nnb, cb = 10000, 360\npa, pb = ca / na, cb / nb\nee = np.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)\nd = pb - pa\nprint(round((d - 1.96 * ee) * 100, 2), "a", round((d + 1.96 * ee) * 100, 2))')],[
el('El rango va de −0.3 a 0.9 puntos. ¿Qué dices?','No hay suficiente evidencia todavía',['No hay suficiente evidencia todavía','Ganó B','Ganó A'],'¿Toca el cero?','No significa que sean iguales: significa que no lo sabes.'),
el('El rango va de 0.1 a 1.1 puntos. ¿Qué dices?','B es mejor, quizá por poco o por mucho',['B es mejor, quizá por poco o por mucho','B es 1.1 mejor','Son iguales'],'Todo el rango es positivo.','Reporta el rango, no solo “ganó”.'),
py(w,'Calcula el error estándar de la diferencia y muéstralo con 4 decimales. pa, pb, na y nb ya están.','ee = np.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)\nprint(round(ee, 4))','Suma las dos varianzas y saca raíz.','La pieza central de toda prueba A/B.',antes='import numpy as np\npa, pb, na, nb = 0.04, 0.05, 5000, 5000',otro='import numpy as np\npa, pb, na, nb = 0.1, 0.2, 100, 100'),
nu('La diferencia es 1.0 punto y el error estándar 0.4. ¿Cuántos errores estándar son?',2.5,'1/.4','Divide.','Más de 1.96: pasa la prueba.'),
el('Ganó por 0.02 puntos con 5 millones de personas. ¿Lo implementas?','Solo si vale lo que cuesta',['Solo si vale lo que cuesta','Sí, es significativo','No'],'Significativo no quiere decir importante.','Pregunta cuánto dinero es y cuánto cuesta mantenerlo.'),
py(w,'Convierte en dinero: d puntos de más, por visitas al mes, por lo que deja cada compra. Muestra el resultado.','print(d * visitas * deja)','d * visitas * deja','Ahora sí se puede decidir.',antes='d = 0.006\nvisitas = 200000\ndeja = 150',otro='d = 0.01\nvisitas = 1000\ndeja = 10')])

lec('Cómo arruinar un experimento',[
T('Si revisas el resultado cada día y paras cuando ganas, encontrarás ganadores que no existen. La diferencia brinca mucho al principio.',graf=li(['1','2','3','4','5','6','7','8','9','10'],[1.9,1.2,-.6,.9,.4,-.2,.3,.1,.2,.1],'Ventaja de B según el día, en puntos',desde=-1)),
T('Igual si mides 20 cosas: por pura suerte, una saldrá “significativa”. Escribe antes cuál es la buena.',tb=tb(['error','remedio'],[['parar al ver que gana','fijar la fecha antes'],['medir 20 cosas','elegir una'],['quitar a los que “no cuentan”','reglas escritas antes']],'Trampas comunes'))],[
el('Día 2: B va ganando por mucho. ¿Qué haces?','Espero a la fecha que fijé',['Espero a la fecha que fijé','Lo lanzo ya','Quito A'],'Mira la gráfica: ¿qué pasó después?','En el día 10 casi no quedaba ventaja.'),
nu('Mides 20 métricas que no cambiaron, con 5% de falsas alarmas. ¿Cuántas esperas que salgan “ganadoras”?',1,'20*.05','5% de 20.','Y esa será la que alguien ponga en la presentación.'),
el('La gente ve el botón nuevo y le pica por curiosidad. A las 3 semanas se les pasa. ¿Qué es?','Efecto novedad',['Efecto novedad','Un éxito','Un error de datos'],'¿Sigue funcionando después?','Por eso se deja correr y se mira también a los usuarios nuevos.'),
el('Repartiste 50 y 50, pero hay 9,000 en A y 7,500 en B. ¿Qué piensas?','El reparto está roto: no confío en el resultado',['El reparto está roto: no confío en el resultado','Es normal','B es menos popular'],'¿Puede ser suerte con tanta gente?','Quizá la versión B truena en algunos celulares.'),
el('El experimento salió mal para tu idea favorita. ¿Qué haces?','Lo digo y aprendo por qué',['Lo digo y aprendo por qué','Busco un grupo donde sí funcione','Lo repito hasta que gane'],'Si buscas mucho, siempre hallas un grupo.','La mayoría de las ideas no funciona. Eso también vale oro.'),
ok('Ordena lo que escribes antes de empezar.',['Creo que el envío gratis sube la conversión','La métrica es compras por visita','14 días y 7,200 personas por grupo','Si gana, lo lanzamos; si no, seguimos igual'],'Idea, métrica, tamaño, decisión.','Se llama registro previo.')])

lec('Ganar sin romper nada',[
T('Un descuento sube la conversión y puede hundir la ganancia. Por eso, además de la métrica principal, vigilas otras que no deben empeorar: métricas guardianas.',tb=tb(['cambio','sube','vigila'],[['más notificaciones','visitas','gente que las apaga'],['descuento de 30%','ventas','ganancia'],['pago en un toque','compras','devoluciones']],'Lo que ganas y lo que arriesgas')),
T('Decide antes cuánto empeoramiento aceptas. “Lo lanzamos si las devoluciones no suben más de medio punto.”')],[
el('Pones 5 anuncios más por página: el ingreso sube 12% y la gente regresa 6% menos. ¿Qué haces?','No lo lanzo: a la larga pierdo',['No lo lanzo: a la larga pierdo','Lo lanzo ya','Pongo 10'],'¿Qué pasa en un año?','La guardiana te salvó.'),
nu('Vendías 100 a $200 con costo de $140. Con 20% de descuento vendes 140. ¿Cuánto ganas ahora?',2800,'140*(160-140)','Cada uno deja 20.','Antes ganabas $6,000. Vendes 40% más y ganas menos de la mitad.',u='$'),
el('¿Cuál es buena guardiana para “entregas más rápidas”?','Pedidos que llegan dañados',['Pedidos que llegan dañados','Número de camiones','Entregas por hora'],'¿Qué sufre cuando corres?','Rapidez y calidad se pelean.'),
el('Soporte mide “tiempo por llamada” y premia las cortas. ¿Qué guardiana pones?','Clientes que vuelven a llamar por lo mismo',['Clientes que vuelven a llamar por lo mismo','Llamadas por hora','Volumen de la voz'],'¿Cómo acortas una llamada haciendo trampa?','Colgando.'),
el('La métrica principal sube y una guardiana baja un poquito, dentro de lo acordado. ¿Lanzas?','Sí, para eso se fijó el límite',['Sí, para eso se fijó el límite','No, nada puede bajar','Hago otra junta'],'¿Qué escribiste antes?','Decidir con reglas evita discusiones eternas.'),
nu('Un cambio trae $40,000 más al mes y aumenta las bajas: se van 30 clientes que valían $1,500 cada uno. ¿Cuánto queda el primer mes?',-5000,'40000-30*1500','40,000 menos 45,000.','Un éxito que en realidad pierde.',u='$',neg=1)])

lec('¿A cuánto lo vendo?',[
T('Si subes el precio, vendes menos piezas y ganas más en cada una. En algún punto está el equilibrio.',graf=fu('(x-20)*(200-2*x)',[20,100],[0,3600],'Ganancia según el precio',ex='precio',pts=[[60,None,'mejor']],guia=1)),
T('Elasticidad: cuánto bajan las ventas, en porcentaje, por cada 1% que subes. Si sube 10% y vendes 5% menos, es 0.5: conviene subir. Si vendes 20% menos, es 2: cuidado.')],[
mo('Cada pieza cuesta $20. Mueve el precio hasta ganar lo máximo.','k',[25,95,5,25],[['=k','precio','',0],['=(k-20)*(200-2*k)','ganancia','',0]],['=k',59,61],'60',fu('(x-20)*(200-2*x)',[20,100],[0,3600],'Ganancia según el precio',pts=[['k',None]],k=25,alto=120),'La punta de la curva.','Ni el más barato ni el más caro.',ctl='Precio'),
nu('Subiste el precio 10% y vendiste 4% menos. ¿Cuál es la elasticidad?',.4,'4/10','4 entre 10.','Menor a 1: el cliente casi no lo notó.'),
el('¿Qué producto aguanta mejor un aumento?','Una medicina sin sustituto',['Una medicina sin sustituto','Un refresco entre diez marcas','Un boleto de cine'],'¿Quién no tiene otra opción?','Poder subirlo no quiere decir que sea justo.'),
nu('Vendes 1,000 a $50 con costo de $30. Subes a $55 y vendes 900. ¿Cuánto más ganas?',2500,'900*25-1000*20','22,500 contra 20,000.','Vendes menos y ganas más.',u='$'),
py(w,'df tiene precio y piezas. Crea ganancia con costo de 20 y muestra el precio con mayor ganancia usando idxmax.','df["ganancia"] = (df["precio"] - 20) * df["piezas"]\nprint(df["precio"][df["ganancia"].idxmax()])','idxmax da el renglón y luego lees su precio.','Datos de ventas convertidos en un precio.',**F('precio,piezas\n40,120\n50,105\n60,85\n70,55\n','precio,piezas\n30,10\n40,2\n')),
el('Subes el precio y las ventas no bajan el primer mes. ¿Ya ganaste?','Quizá la gente aún busca otra opción',['Quizá la gente aún busca otra opción','Sí','No'],'¿Cuánto tardas tú en cambiar de proveedor?','La reacción a largo plazo suele ser mayor.')])

lec('Robarte a ti mismo',[
T('Lanzas un helado de mango y vendes 500. ¡Éxito! Pero los de fresa bajaron 350. En realidad creciste 150.',graf=ba(['fresa antes','fresa ahora','mango','extra real'],[900,550,500,150],'Helados por semana',res=3)),
T('Se llama canibalización. Siempre mira el total de la familia, no solo el producto nuevo.')],[
nu('Nuevo producto: 800 ventas. El viejo bajó de 1,000 a 450. ¿Cuánto creciste de verdad?',250,'800-(1000-450)','800 menos lo que perdió el viejo.','69% del éxito venía de tu propia casa.'),
nu('El nuevo deja $12 y el viejo dejaba $30. Vendes 800 nuevos y pierdes 550 viejos. ¿Cuánto cambia tu ganancia?',-6900,'800*12-550*30','9,600 menos 16,500.','Vendes más piezas y ganas menos.',u='$',neg=1),
el('Abres una sucursal a dos cuadras de la otra. ¿Qué mides?','Las ventas de las dos juntas',['Las ventas de las dos juntas','Solo la nueva','Solo la vieja'],'¿De dónde vienen sus clientes?','La nueva puede verse llena y el negocio igual.'),
el('Si tú no lanzas el producto barato, lo lanzará tu rival. ¿Vale canibalizarte?','Puede valer: mejor tú que otro',['Puede valer: mejor tú que otro','Nunca','Siempre'],'¿Contra qué comparas?','Contra lo que pasará sin ti, no contra hoy.'),
el('Una promoción de fin de mes vende muchísimo y la primera semana del siguiente se vende poco. ¿Qué pasó?','La gente adelantó sus compras',['La gente adelantó sus compras','Mala suerte','Se acabó el dinero'],'¿Compraron más o solo antes?','Te robaste ventas del futuro.'),
py(w,'Muestra el cambio en el total de la familia: suma de ahora menos suma de antes.','print(df["ahora"].sum() - df["antes"].sum())','df["ahora"].sum() - df["antes"].sum()','El único número que cuenta.',**F('sabor,antes,ahora\nfresa,900,550\nmango,0,500\nlimón,300,290\n','sabor,antes,ahora\na,5,1\nb,0,3\n'))])

lec('¿Quién merece el crédito?',[
T('Ana vio un anuncio en video, luego buscó la tienda, leyó un correo y compró. ¿Quién la convenció? Depende de cómo repartas el crédito.',tb=tb(['forma','video','buscador','correo'],[['el último se lleva todo','0','0','100'],['el primero se lleva todo','100','0','0'],['partes iguales','33','33','33']],'Una venta de $100')),
T('Ninguna es la verdad. La única forma de saber si un canal causa ventas es apagarlo para algunos y comparar.')],[
el('Con “el último se lleva todo”, ¿quién sale perdiendo siempre?','Lo que te dio a conocer',['Lo que te dio a conocer','El correo','Nadie'],'¿Qué pasa al principio del camino?','El video queda en cero aunque haya empezado todo.'),
nu('Una venta de $240 pasó por 4 canales. En partes iguales, ¿cuánto le toca a cada uno?',60,'240/4','Divide.','Justo no quiere decir correcto.',u='$'),
el('Buscan “Zapatería Lupita”, dan clic en tu anuncio y compran. ¿El anuncio los trajo?','No, ya te buscaban',['No, ya te buscaban','Sí'],'¿Qué escribieron?','Pagar por tu propio nombre suele verse mejor de lo que es.'),
nu('En ciudades con anuncios vendes 1,150 y en ciudades iguales sin anuncios 1,000. ¿Qué parte de las ventas causan los anuncios, en porcentaje con 0 decimales?',13,'round(150/1150*100)','150 entre 1,150.','Se llama incrementalidad: lo que no habría pasado sin ti.',u='%'),
el('Cada canal reporta sus ventas y la suma da 180% de las reales. ¿Por qué?','Varios se cuelgan la misma venta',['Varios se cuelgan la misma venta','Hubo devoluciones','Está bien'],'¿Cuántos tocaron a Ana?','Suma con tus datos, no con los de ellos.'),
el('Tu presupuesto es chico y no puedes hacer experimentos. ¿Qué haces?','Preguntar “¿cómo supiste de nosotros?”',['Preguntar “¿cómo supiste de nosotros?”','Adivinar','Apagar todo'],'Barato y sorprendentemente útil.','Imperfecto, pero mejor que creerle a cada canal.')])

lec('Cuando no puedes experimentar',[
T('Subiste el precio en todo Mérida. No hay grupo de control. Busca una ciudad parecida donde no cambió nada y compara los cambios, no los niveles.',graf=li(['ene','feb','mar','abr','may','jun'],[dict(n='Mérida',v=[100,102,104,99,98,100]),dict(n='Campeche',v=[80,82,84,86,88,90])],'Ventas. En abril subió el precio en Mérida',desde=60)),
T('Mérida bajó 4 y Campeche subió 6. Sin el aumento, Mérida también habría subido unos 6. El efecto es −10. Se llama diferencia en diferencias.')],[
nu('Mérida: de 104 a 100. Campeche: de 84 a 90. ¿Cuál es el efecto?',-10,'(100-104)-(90-84)','−4 menos 6.','Solo con Mérida habrías dicho −4.',neg=1),
el('¿Qué debe cumplir la ciudad de comparación?','Que antes se movieran parecido',['Que antes se movieran parecido','Que venda lo mismo','Que esté cerca'],'Mira de enero a marzo.','Subían juntas de 2 en 2. No importa que una sea más grande.'),
py(w,'Calcula el efecto: cambio de Mérida menos cambio de Campeche. t ya tiene ciudad como índice y las columnas antes y después.','c = t["después"] - t["antes"]\nprint(c["Mérida"] - c["Campeche"])','c = t["después"] - t["antes"]','Diferencia de diferencias, literalmente.',antes='import pandas as pd\nt = pd.DataFrame({"antes": [104, 84], "después": [100, 90]}, index=["Mérida", "Campeche"])',otro='import pandas as pd\nt = pd.DataFrame({"antes": [10, 5], "después": [20, 6]}, index=["Mérida", "Campeche"])'),
el('Solo comparas antes y después de una campaña. ¿Qué puede engañarte?','Algo más cambió en esas fechas',['Algo más cambió en esas fechas','Nada','El tamaño de la gráfica'],'¿Qué habría pasado de todos modos?','Es la pregunta de toda la clase.'),
el('Los que usan tu app 5 días a la semana cancelan menos. ¿Obligas a todos a usarla 5 días?','No: quizá la usan mucho porque les gusta',['No: quizá la usan mucho porque les gusta','Sí'],'¿Qué causa qué?','Correlación, otra vez.'),
el('Quienes sacaron 60 o más recibieron beca. ¿Con quién comparas a los de 60 y 61?','Con los de 58 y 59',['Con los de 58 y 59','Con los de 100','Con los de 20'],'¿Quiénes son casi iguales?','Un truco muy fino: regresión discontinua.')])

lec('Tres futuros',[
T('Nadie sabe cuánto venderás el próximo año. Haz tres escenarios con supuestos escritos: malo, esperado y bueno.',tb=tb(['','malo','esperado','bueno'],[['visitas al mes','8,000','10,000','12,000'],['conversión','2%','2.5%','3%'],['ticket','$380','$400','$420'],['ventas','$60,800','$100,000','$151,200']],'Mismo modelo, distintos supuestos')),
Y('Con una función pruebas los que quieras.','def ventas(visitas, conversión, ticket):\n    return round(visitas * conversión * ticket)\nprint(ventas(8000, 0.02, 380))\nprint(ventas(10000, 0.025, 400))\nprint(ventas(12000, 0.03, 420))')],[
nu('Escenario: 9,000 visitas, 2% y $400. ¿Cuánto vendes?',72000,'9000*.02*400','180 compras.','Cada supuesto se puede discutir por separado. El total no.',u='$'),
el('¿Para qué sirve el escenario malo?','Para ver si sobrevives',['Para ver si sobrevives','Para asustar','Para nada'],'¿Te alcanza para la renta?','Si con el malo quiebras, cambia el plan.'),
py(b,'Simula 12 meses: cada mes se va 5% y llegan 80.','c = 200\nfor mes in range(12):\n    c = c * 0.95 + 80\nprint(round(c))','Empieza, repite, muestra.','Un modelo de negocio entero en cuatro líneas.',bl=['print(round(c))','    c = c * 0.95 + 80','for mes in range(12):','c = 200'],lin=True),
el('En ese modelo, ¿a cuánto llega con los años?','Se estanca donde los que se van igualan a los que llegan',['Se estanca donde los que se van igualan a los que llegan','Crece sin fin','A cero'],'80 = 5% de cuántos.','1,600 clientes. Para crecer más hay que bajar las bajas.'),
el('Pones “crecimos 20% cada mes” en tu plan a 5 años. ¿Cuánto crecerías?','Más de 50,000 veces',['Más de 50,000 veces','12 veces','100 veces'],'1.2 a la 60.','Todo supuesto a largo plazo debe pasar la prueba del absurdo.'),
ok('Ordena un buen pronóstico.',['Escribir los supuestos','Hacer la cuenta','Mover cada supuesto para ver cuál importa más','Dar un rango','Comparar con lo que pasó'],'Los supuestos van a la vista.','El último paso casi nadie lo hace, y es donde se aprende.')])

lec('Metas que sí ayudan',[
T('“Vender más” no es una meta. “Pasar de 24% a 30% de clientes que regresan antes de junio” sí: tiene punto de partida, llegada y fecha.',tb=tb(['parte','ejemplo'],[['objetivo','que la gente quiera volver'],['resultado clave','retención de 24% a 30%'],['resultado clave','espera de 12 a 6 minutos'],['fecha','junio']],'Un OKR')),
T('Una meta que siempre cumples es muy fácil. Una que nunca cumples desanima. Lograr 70% de una difícil suele ser un gran trimestre.')],[
el('¿Cuál está bien escrita?','Bajar la espera de 12 a 6 minutos antes de junio',['Bajar la espera de 12 a 6 minutos antes de junio','Mejorar el servicio','Ser los mejores'],'¿Cuál puedes revisar con un sí o un no?','De dónde, a dónde y cuándo.'),
nu('Meta: de 24% a 30%. Llegaste a 28.5%. ¿Qué porcentaje del camino recorriste?',75,'(28.5-24)/(30-24)*100','4.5 de 6 puntos.','Se mide desde donde empezaste, no desde cero.',u='%'),
el('“Lanzar la app nueva” ¿es resultado o tarea?','Tarea',['Tarea','Resultado'],'¿Qué cambia en el cliente si la lanzas y nadie la usa?','El resultado sería: 40% de los pedidos por la app.'),
nu('Quieres $1,200,000 al año. Diciembre vale el doble que los demás meses. ¿Cuánto le toca a un mes normal? Redondea al entero.',92308,'round(1200000/13)','Son 13 partes: 11 meses y uno doble.','Repartir en 12 iguales te haría entrar en pánico cada febrero.',u='$'),
el('Los bancos premiaban abrir cuentas y los empleados abrieron cuentas falsas. ¿Qué enseña?','La meta sin guardiana invita a hacer trampa',['La meta sin guardiana invita a hacer trampa','Que no hay que tener metas','Que las cuentas son malas'],'¿Qué se premiaba?','Pasó de verdad, y con millones de cuentas.'),
ok('Ordena de lo más grande a lo más concreto.',['Que la gente quiera volver','Retención de 24% a 30%','Bajar la espera a 6 minutos','Abrir otra caja de 8 a 10'],'Del para qué al qué hago hoy.','Si no puedes subir la escalera de regreso, la tarea sobra.')])

lec('Calcular sin datos',[
T('¿Cuántas tortillerías hay en tu ciudad? No busques: parte el problema en pedazos que sí puedas estimar. Se llama problema de Fermi y te lo preguntarán en entrevistas.',tb=tb(['pedazo','estimación'],[['habitantes','1,000,000'],['tortillas por persona al día','5'],['tortillas al día','5,000,000'],['por tortillería al día','10,000'],['tortillerías','500']],'Paso a paso')),
T('No importa acertar. Importa que cada supuesto sea razonable y que el tamaño sea correcto: ¿decenas, cientos o miles?')],[
nu('Una cafetería abre 12 horas y atiende a uno cada 3 minutos. ¿Cuántos clientes al día?',240,'12*60/3','720 minutos entre 3.','Con 80 de ticket son $19,200 al día. Ya puedes opinar.'),
nu('300,000 hogares y uno de cada 6 tiene perro. Cada perro come 9 kilos al mes. ¿Cuántas toneladas al mes?',450,'300000/6*9/1000','50,000 perros por 9 kilos, entre 1,000.','Acabas de medir un mercado.'),
el('Tu cálculo dice que tu ciudad de 1 millón compra 40 millones de zapatos al año. ¿Qué haces?','Reviso: son 40 pares por persona',['Reviso: son 40 pares por persona','Lo presento','Lo redondeo'],'¿Tiene sentido por persona?','Dividir entre la gente es la mejor prueba de cordura.'),
el('Dos caminos distintos te dan 480 y 610. ¿Qué dices?','Son unas 500, voy bien',['Son unas 500, voy bien','Uno está mal','Empiezo de cero'],'¿Están en el mismo tamaño?','Llegar por dos lados da confianza.'),
nu('¿Cuántos segundos hay en un día?',86400,'24*60*60','24 × 60 × 60.','Guárdalo: 1 millón de visitas al día son unas 12 por segundo.'),
ok('Ordena la estimación.',['Aclarar qué se pregunta','Partirlo en pedazos','Estimar cada pedazo en voz alta','Multiplicar','Revisar si tiene sentido'],'Antes de los números, la pregunta.','En la entrevista cuenta más el camino que el resultado.')])

SE='día,visitas,compras,versión\n1,1000,30,vieja\n2,1010,31,vieja\n3,990,29,vieja\n4,1005,19,nueva\n5,1000,18,nueva\n6,995,18,nueva\n'
lec('Detective de ventas',[
T('Cayeron las ventas. No abras veinte gráficas al azar. Sigue un orden: ¿es real?, ¿desde cuándo?, ¿dónde?, ¿qué cambió?',graf=li(['1','2','3','4','5','6'],[30,31,29,19,18,18],'Compras por día',desde=0)),
T('Una caída de golpe suele ser algo que se rompió. Una caída lenta suele ser la competencia, el precio o el gusto de la gente.')],[
to('Toca el primer día malo.',3,'día 4',ba(['1','2','3','4','5','6'],[30,31,29,19,18,18],'Compras por día'),'¿Cuándo cambia de escalón?','De un día para otro: algo pasó el 4.'),
el('¿Qué revisas primero?','Que los datos estén completos',['Que los datos estén completos','El precio de la competencia','El horóscopo'],'¿Y si solo faltó cargar un archivo?','Es la causa más común y la más rápida de descartar.'),
py(w,'Muestra la conversión de cada versión: suma de compras entre suma de visitas, con 3 decimales.','g = df.groupby("versión")[["compras", "visitas"]].sum()\nprint((g["compras"] / g["visitas"]).round(3))','Agrupa, suma y divide.','La nueva versión perdió el 40% de la conversión: de 3% a 1.8%.',**F(SE,'día,visitas,compras,versión\n1,10,5,a\n2,10,1,b\n')),
el('Las visitas siguen igual y la conversión cayó con la versión nueva. ¿Qué haces hoy?','Regresar a la versión anterior y luego investigar',['Regresar a la versión anterior y luego investigar','Esperar un mes','Bajar los precios'],'Primero detén la hemorragia.','Git revert: también lo viste.'),
nu('Perdiste 11 compras al día durante 3 días, a $400 cada una. ¿Cuánto costó la falla?',13200,'11*3*400','33 compras.','Ponle precio: así se justifica hacer mejores pruebas.',u='$'),
ok('Ordena el reporte.',['Las ventas cayeron 38% desde el día 4','La causa es la versión nueva','Ya regresamos a la anterior','Costó unos $13,200','Agregaremos una prueba para que no se repita'],'Qué, por qué, qué hicimos, cuánto, qué sigue.','Cinco frases y nadie tiene preguntas.')])

TI='mes,visitas,compras,ingreso,anuncios\nene,20000,500,200000,40000\nfeb,24000,552,215000,60000\nmar,30000,600,228000,90000\n';TI2='mes,visitas,compras,ingreso,anuncios\na,10,1,100,20\nb,20,4,300,30\n'
lec('La tienda que crece y no gana',[],[
py(w,'Una tienda en línea crece cada mes, pero la dueña está preocupada. Crea conversión en porcentaje y ticket, con 2 decimales, y muestra las dos columnas.','df["conversión"] = (df["compras"] / df["visitas"] * 100).round(2)\ndf["ticket"] = (df["ingreso"] / df["compras"]).round(2)\nprint(df[["conversión", "ticket"]])','compras / visitas * 100, ingreso / compras','Las dos bajan cada mes.',**F(TI,TI2)),
el('Visitas +50%, conversión de 2.5% a 2.0%. ¿Qué pudo pasar?','Llega gente menos interesada',['Llega gente menos interesada','Mejoró la página','Nada'],'¿De dónde vienen las visitas nuevas?','Efecto mezcla: más anuncios, visitas más frías.'),
nu('De enero a marzo hay 100 compras más y $50,000 más de anuncios. ¿Cuánto costó cada compra extra?',500,'50000/100','Divide lo extra entre lo extra.','El ticket es de $380. Cada compra extra pierde dinero.',u='$'),
el('¿Qué recomiendas primero?','Volver al gasto de enero y mover el resto a retención',['Volver al gasto de enero y mover el resto a retención','Duplicar anuncios','Cerrar la tienda'],'¿Dónde se pierde el dinero?','Los últimos pesos de anuncios son los peores.'),
el('Quieren probar un programa de puntos. ¿Cómo sabes si funciona?','Se lo doy a la mitad de los clientes, al azar',['Se lo doy a la mitad de los clientes, al azar','Comparo quién se inscribe con quién no','Pregunto si les gusta'],'Los que se inscriben ya eran más fieles.','El azar otra vez.'),
nu('Con puntos regresa 34% y sin puntos 30%. De 5,000 clientes, ¿cuántos más regresan?',200,'5000*(.34-.30)','4 puntos de 5,000.','Y ahora: ¿cuánto dejan y cuánto cuestan los puntos?'),
nu('Esos 200 dejan $120 cada uno. Los puntos cuestan $9 por cada uno de los 1,700 que regresan. ¿Cuánto ganas?',8700,'200*120-1700*9','24,000 menos 15,300.','También le pagas a quien habría vuelto solo.',u='$'),
ok('Ordena tu recomendación.',['Estamos comprando ventas que pierden dinero','Regresemos los anuncios a $40,000','Probemos puntos con la mitad de los clientes','En 8 semanas decidimos con números'],'Problema, acción, prueba, fecha.','Ya piensas como analista de negocio.')])
L[-1]['id']='neg-i-jefe'
assert len(L)==20,len(L)
fin('negocio-intermedio.json',TEC)
