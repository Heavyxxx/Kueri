"""Ética y privacidad, intermedio: 15 lecciones."""
from ia_ayuda import *
from ing_ayuda import F
PRE[0]='eti-i-'
NQ='import numpy as np\n';PD_='import pandas as pd\n'

lec('Sin nombre no es anónimo',[
T('Con fecha de nacimiento, género y código postal se puede señalar a la mayoría de la gente. Quitar el nombre no basta: basta cruzar con otra lista.',tb=tb(['tu tabla “anónima”','una lista pública'],[['68050, mujer, 14/03/1986, asma','68050, mujer, 14/03/1986, Eva Ruiz']],'Uno más uno')),
Y('Cruzar son dos renglones de pandas.',PD_+'salud = pd.DataFrame({"cp": [68050, 68050], "nac": ["1986", "1990"], "enf": ["asma", "ninguna"]})\npadrón = pd.DataFrame({"cp": [68050], "nac": ["1986"], "nombre": ["Eva"]})\nprint(salud.merge(padrón, on=["cp", "nac"]))')],[
el('¿Cómo se les llama a esas columnas que juntas delatan?','Cuasi identificadores',['Cuasi identificadores','Llaves primarias','Etiquetas'],'Casi identifican.','Edad, zona, género, ocupación, fechas.'),
py(w,'Muestra cuántas personas quedan solas en su combinación de "cp" y "edad": tamaños iguales a 1.','print((df.groupby(["cp", "edad"]).size() == 1).sum())','groupby(...).size() == 1','Esas ya están señaladas.',**F('cp,edad\n1,30\n1,30\n2,41\n2,55\n','cp,edad\n1,30\n1,30\n')),
el('Publican viajes de taxi con la placa cambiada por un código.','Si el código siempre es el mismo, se puede seguir a alguien',['Si el código siempre es el mismo, se puede seguir a alguien','Es seguro'],'Un viaje de tu casa a tu trabajo...','Pasó en Nueva York: hasta celebridades encontraron.'),
el('¿Cuál versión revela menos?','30 a 39 años, estado de Oaxaca',['30 a 39 años, estado de Oaxaca','38 años, CP 68050'],'¿A cuánta gente describe?','Generalizar: menos detalle, más gente parecida.'),
el('Hash del correo sin sal. ¿Es anónimo?','No: cualquiera puede calcularlo y comparar',['No: cualquiera puede calcularlo y comparar','Sí'],'¿Conozco tu correo?','Es un seudónimo. Sigue siendo dato personal.'),
ok('Ordena de más a menos identificable.',['Nombre completo','Correo con hash','Edad y código postal','Total por estado'],'¿Cuánto trabajo cuesta llegar a la persona?','Una escalera, no un interruptor.')])

lec('Esconderse entre k',[
T('k-anonimato: cada combinación debe aparecer al menos k veces. Con k = 5, cada persona se confunde con otras cuatro.',tb=tb(['edad','zona','personas'],[['30-39','Norte','7'],['40-49','Norte','5'],['80-89','Sur','1 ✗']],'¿Quién quedó sola?')),
Y('Generaliza y vuelve a medir.',PD_+'df = pd.DataFrame({"edad": [31, 34, 38, 42, 45, 47], "enf": list("abcabc")})\nprint("k =", df.groupby("edad").size().min())\ndf["grupo"] = df["edad"] // 10 * 10\nprint("k =", df.groupby("grupo").size().min())')],[
py(w,'Muestra el k de la tabla: el tamaño del grupo más chico por "zona" y "edad".','print(df.groupby(["zona", "edad"]).size().min())','.size().min()','El eslabón más débil manda.',**F('zona,edad\nN,30\nN,30\nS,40\nS,40\nS,40\n','zona,edad\nN,30\nS,40\n')),
el('Una persona de 104 años en la tabla.','Agruparla: “80 o más”',['Agruparla: “80 o más”','Dejarla'],'¿Cuántas hay en tu ciudad?','Los extremos son los que más se notan.'),
el('Grupo de 6 personas, k = 6, y las 6 tienen VIH.','Se sabe la enfermedad de todas',['Se sabe la enfermedad de todas','Están protegidas'],'¿Importa cuál eres?','Hace falta variedad dentro del grupo: l-diversidad.'),
py(w,'Convierte la edad en decenas: df["edad"] // 10 * 10. Muestra la lista.','print((df["edad"] // 10 * 10).tolist())','// 10 * 10','Menos exacto, más seguro.',**F('edad\n31\n38\n47\n','edad\n60\n')),
el('Subes k de 5 a 50. ¿Qué pierdes?','Detalle para el análisis',['Detalle para el análisis','Privacidad'],'Grupos más gordos.','Privacidad contra utilidad: el eterno estira y afloja.'),
py(w,'Quita los grupos con menos de 3: usa groupby("z")["z"].transform("size") >= 3 y muestra cuántas filas quedan.','print((df.groupby("z")["z"].transform("size") >= 3).sum())','transform("size") pone el tamaño en cada fila.','Suprimir: a veces es lo único honesto.',**F('z\na\na\na\nb\n','z\na\nb\n'))])

lec('Poner ruido a propósito',[
T('Si publicas “el promedio de sueldo” antes y después de que entra Eva, se deduce el suyo. La privacidad diferencial agrega un poco de ruido para que nadie pueda saber si estás o no.',graf=di([[1,52],[2,48],[3,51],[4,49],[5,50.5]],'La misma pregunta, cinco veces: cerca de 50',x=[0,6],y=[40,60])),
Y('Con mucha gente el ruido casi no estorba.',NQ+'rng = np.random.default_rng(0)\nfor n in [20, 20000]:\n    real = n * 0.3\n    print(n, "real", real, "publicado", round(float(real + rng.laplace(0, 10)), 1))')],[
nu('Promedio de 9 personas: $10,000. Entra una y sube a $11,000. ¿Cuánto gana la nueva?',20000,'11000*10-10000*9','110,000 menos 90,000.','Dos promedios inocentes y ya sabes un sueldo.',u='$'),
el('Epsilon chico quiere decir...','Más ruido y más privacidad',['Más ruido y más privacidad','Más exactitud'],'Es cuánto se puede filtrar.','Cerca de 1 se considera razonable; 10 es muy poco.'),
el('Preguntas lo mismo 1,000 veces y promedias. ¿Se va el ruido?','Sí: por eso hay un presupuesto de preguntas',['Sí: por eso hay un presupuesto de preguntas','No'],'¿Qué hace un promedio?','Cada respuesta gasta privacidad.'),
py(w,'Publica la cuenta con ruido: muestra round(real + ruido).','print(round(real + ruido))','Suma y redondea.','Así protegió sus datos el censo de Estados Unidos en 2020.',**S('real, ruido = 120, -3.4','real, ruido = 50, 2.2')),
el('¿Para cuál tabla estorba más el ruido?','Un pueblo de 40 personas',['Un pueblo de 40 personas','Todo el país'],'±5 en 40, ±5 en millones.','Los grupos chicos pierden exactitud: también es un tema de justicia.'),
el('Volado antes de contestar: si cae sol, di la verdad; si no, di que sí. ¿Qué protege?','Nadie sabe si tu “sí” fue real',['Nadie sabe si tu “sí” fue real','Nada'],'¿Y el total?','El total se puede calcular: respuesta aleatorizada, de 1965.')])

lec('Datos de mentiras útiles',[
T('Los datos sintéticos imitan la forma de los reales sin ser de nadie. Sirven para enseñar, probar y compartir. No sirven para descubrir algo nuevo.',tb=tb(['sí','no'],[['probar una app','decidir una dosis'],['un curso','publicar un hallazgo'],['compartir el formato','dar por seguro que nadie se filtra']],'¿Para qué?')),
Y('Una versión sencilla: misma media y mismo brinco.',NQ+'rng = np.random.default_rng(3)\nreal = np.array([12, 15, 11, 14, 13, 16])\nfalso = rng.normal(real.mean(), real.std(), 1000)\nprint(round(float(real.mean()), 1), round(float(falso.mean()), 1))')],[
el('Generas cada columna por separado. ¿Qué se pierde?','Las relaciones entre columnas',['Las relaciones entre columnas','Nada'],'Embarazo y edad 80.','Salen personas imposibles.'),
el('Un generador muy bueno copió a un cliente real, tal cual.','Memorizó: hay que buscar copias',['Memorizó: hay que buscar copias','Es casualidad, publicar'],'¿Sigue siendo sintético?','Sintético no es sinónimo de anónimo.'),
py(w,'¿Hay copias? Muestra cuántas filas de falsos están en reales.','print(sum(f in reales for f in falsos))','sum(f in reales for ...)','Debe ser 0.',**S('reales = [(30, "N"), (41, "S")]\nfalsos = [(30, "N"), (55, "N"), (22, "S")]','reales = [(1, 2)]\nfalsos = [(3, 4)]')),
el('Los reales tienen 2% de mujeres ingenieras. ¿Qué tendrán los sintéticos?','Más o menos 2%: copian el sesgo',['Más o menos 2%: copian el sesgo','50%'],'Imitan la forma.','Con todo y sus injusticias.'),
el('¿Qué usas en las capturas de pantalla de tu portafolio?','Datos inventados',['Datos inventados','Los de mi trabajo, borrosos'],'¿Lo borroso protege?','Y se ve igual de bien.'),
ok('Ordena cómo compartir una tabla con un proveedor.',['¿Basta con la estructura vacía?','¿Bastan datos inventados?','¿Basta un resumen?','Datos reales, con contrato y lo mínimo'],'De menos riesgo a más.','Casi siempre te quedas en el segundo.')])

lec('¿Justo según quién?',[
T('Hay varias maneras de medir justicia, y no dicen lo mismo. ¿Mismas oportunidades para todos? ¿Mismos aciertos? ¿Mismos errores?',tb=tb(['medida','pregunta'],[['igual tasa','¿aprueban al mismo porcentaje?'],['igual oportunidad','de quienes sí pagarían, ¿aprueban igual?'],['igual precisión','de los aprobados, ¿pagan igual?']],'Tres justicias')),
Y('La misma tabla, dos respuestas.',PD_+'df = pd.DataFrame({"g": list("aaaabbbb"), "paga": [1, 1, 1, 0, 1, 0, 0, 0], "ok": [1, 1, 1, 0, 1, 0, 0, 0]})\nprint(df.groupby("g")["ok"].mean())\nprint(df[df["paga"] == 1].groupby("g")["ok"].mean())')],[
el('En el ejemplo, a = 75% y b = 25%, pero de quienes pagan aprueba a todos. ¿Es justo?','Depende de la medida: hay que discutirlo',['Depende de la medida: hay que discutirlo','Sí, sin duda','No, sin duda'],'¿Por qué b paga menos?','Quizá por injusticias anteriores. Los números no deciden solos.'),
nu('De 40 personas del grupo A que sí pagarían, apruebas 36. ¿Cuál es su oportunidad, en porcentaje?',90,'36/40*100','36 de 40.','Se llama recall por grupo.',u='%'),
py(w,'Igual oportunidad: de quienes tienen paga == 1, muestra la tasa de ok por grupo.','print(df[df["paga"] == 1].groupby("g")["ok"].mean())','Filtra y agrupa.','Al grupo b le negaste a la mitad de los buenos.',**F('g,paga,ok\na,1,1\na,1,1\na,0,0\nb,1,1\nb,1,0\n','g,paga,ok\na,1,1\nb,1,1\n')),
el('Se ha demostrado que, si los grupos parten distinto, casi nunca puedes cumplir todas las medidas a la vez.','Hay que elegir y explicar por qué',['Hay que elegir y explicar por qué','Buscar un modelo mejor'],'Es matemático, no técnico.','Elegir una medida es elegir un valor.'),
el('Detección de cáncer. ¿Qué error te importa que sea igual entre grupos?','No detectar a quien sí lo tiene',['No detectar a quien sí lo tiene','La tasa total de positivos'],'¿Qué error mata?','Igual oportunidad de ser detectada.'),
el('¿Quién debe elegir la medida?','Quienes deciden junto con quienes son afectados',['Quienes deciden junto con quienes son afectados','El programador solo'],'¿Es pregunta de código?','Y queda por escrito.')])

lec('Emparejar la cancha',[
T('El sesgo se puede atacar en tres momentos: en los datos, durante el entrenamiento o en la decisión final.',tb=tb(['momento','cómo'],[['antes','más ejemplos, pesos por grupo'],['durante','cobrar por ser injusto'],['después','un corte por grupo, si es legal']],'Tres momentos')),
Y('Dar más peso a los grupos con pocos ejemplos.','from collections import Counter\ng = list("aaaaaaaabb")\nc = Counter(g)\npesos = {k: len(g) / (len(c) * v) for k, v in c.items()}\nprint(pesos)\nprint({k: c[k] * pesos[k] for k in c})')],[
nu('100 filas, 2 grupos, y el B tiene 20. Con la fórmula total ÷ (grupos × cuántos), ¿qué peso lleva B?',2.5,'100/(2*20)','100 entre 40.','Cada B cuenta como dos y medio.'),
el('El modelo falla más con voces de personas mayores.','Conseguir más voces de personas mayores',['Conseguir más voces de personas mayores','Quitarlas del examen'],'¿Qué le falta?','Casi siempre la mejor solución está en los datos.'),
py(w,'Muestra los pesos por grupo: len(g) / (len(c) * v) para cada k, v de c.','print({k: len(g) / (len(c) * v) for k, v in c.items()})','{k: ... for k, v in c.items()}','El mismo truco de clases raras.',**S('from collections import Counter\ng = list("aaab")\nc = Counter(g)','from collections import Counter\ng = list("ab")\nc = Counter(g)')),
el('Al emparejar, el acierto total baja de 91% a 90%.','Puede valer la pena: se decide y se explica',['Puede valer la pena: se decide y se explica','Inaceptable'],'¿Quién pagaba el 91%?','Un punto del total por veinte puntos de un grupo.'),
el('Quitas género para “no discriminar”. ¿Qué pierdes?','La manera de medir si discriminas',['La manera de medir si discriminas','Nada'],'¿Cómo comparas grupos?','Se guarda aparte, solo para revisar.'),
el('Corriges el modelo, pero quien decide ignora sus recomendaciones para un grupo.','Medir la decisión final, no solo el modelo',['Medir la decisión final, no solo el modelo','Ya no es mi problema'],'¿Dónde está el daño?','El sistema incluye a las personas.')])

lec('Explícame por qué',[
T('Si una máquina te niega un crédito, mereces saber por qué y qué puedes cambiar. “Lo dijo el sistema” no es una respuesta.',tb=tb(['mala','buena'],[['“no cumple el perfil”','“su deuda es 60% de su ingreso”'],['','“si baja a 40%, puede volver a pedirlo”']],'Dos respuestas')),
Y('Lo más útil es el contrafactual: qué tendría que cambiar.','def aprueba(ingreso, deuda):\n    return deuda / ingreso <= 0.4\n\ningreso, deuda = 10000, 6000\nwhile not aprueba(ingreso, deuda):\n    deuda -= 500\nprint("Se aprobaría con una deuda de", deuda)')],[
el('¿Cuál explicación ayuda más?','“Con 3 meses más de antigüedad se aprobaría”',['“Con 3 meses más de antigüedad se aprobaría”','“La variable 14 pesó 0.23”'],'¿Cuál puedes usar?','Clara, verdadera y con salida.'),
el('El motivo real es “vive en cierta colonia”.','Revisar si es un sustituto de algo prohibido',['Revisar si es un sustituto de algo prohibido','Decirle que se mude'],'¿Qué representa la colonia?','A veces explicar destapa la injusticia.'),
py(b,'Busca el ingreso mínimo para aprobar.','x = 5000\nwhile deuda / x > 0.4:\n    x += 500\nprint(x)','Sube de 500 en 500 hasta que cumpla.','Una meta concreta para esa persona.',**S('deuda = 4000','deuda = 1000'),bl=['print(x)','    x += 500','while deuda / x > 0.4:','x = 5000','    x -= 500'],lin=True),
el('Una red gana 0.4% y nadie puede explicarla. Un árbol se entiende. Es para becas.','El árbol',['El árbol','La red'],'¿Qué le dirás a quien no la obtuvo?','En decisiones sobre personas, entender vale mucho.'),
el('Das una explicación bonita que no es la que usó el modelo.','Es engañar',['Es engañar','Es marketing'],'¿Es verdad?','Una explicación falsa es peor que ninguna.'),
el('Alguien no está de acuerdo con la decisión.','Que la revise una persona con poder de cambiarla',['Que la revise una persona con poder de cambiarla','Que lo intente en un año'],'¿Hay a quién acudir?','Derecho a apelar: diséñalo desde el inicio.')])

lec('Con una persona en medio',[
T('“Lo revisa un humano” solo sirve si esa persona tiene tiempo, información y poder para decir que no. Si no, solo firma.',graf=ba(['al inicio','a los 3 meses'],[31,3],'Veces que corrige al sistema (%)')),
T('Se llama sesgo de automatización: creerle a la máquina porque es máquina. Se combate mostrando la duda, pidiendo la opinión antes y revisando al azar.')],[
el('Una revisora aprueba 400 casos al día en 20 segundos cada uno.','No está revisando',['No está revisando','Es muy eficiente'],'¿Leerías un expediente en 20 segundos?','Humano en el papel, no en la decisión.'),
el('¿Qué orden cuida mejor el juicio de la doctora?','Ella opina primero y luego ve al sistema',['Ella opina primero y luego ve al sistema','El sistema opina y ella confirma'],'¿Quién influye a quién?','Mismo tiempo, mejores decisiones.'),
nu('El sistema falla en 5% de 1,000 casos y la revisora detecta 60% de esas fallas. ¿Cuántos errores pasan?',20,'50*.4','50 fallas, se escapa 40%.','Ayuda, pero no es infalible.'),
el('¿Cómo sabes si están atentas?','Metiendo casos con error conocido de vez en cuando',['Metiendo casos con error conocido de vez en cuando','Preguntándoles'],'Como en los aeropuertos.','Y avisando que se hace.'),
el('El sistema dice “87% seguro”. ¿Cómo lo muestras?','Con lo que no sabe y qué revisar',['Con lo que no sabe y qué revisar','Con una palomita verde'],'¿Qué invita a pensar?','El diseño puede despertar o dormir.'),
el('¿Qué decisión nunca dejas solo a la máquina?','Las que cambian la vida de alguien',['Las que cambian la vida de alguien','Recomendar canciones'],'Libertad, salud, trabajo, familia.','Mientras más grave, más humana.')])

lec('Aprender sin juntar',[
T('¿Y si el modelo viaja y los datos se quedan? En aprendizaje federado cada teléfono u hospital entrena con lo suyo y solo manda los ajustes.',tb=tb(['paso','qué viaja'],[['1. el centro manda el modelo','pesos'],['2. cada quien entrena en casa','nada'],['3. mandan sus cambios','pesos'],['4. el centro promedia','nada']],'Federado')),
Y('El promedio pesa según cuántos datos tiene cada quien.',NQ+'pesos = np.array([[1.0, 2.0], [3.0, 2.0], [2.0, 5.0]])\nn = np.array([100, 300, 100])\nprint((pesos * n[:, None]).sum(0) / n.sum())')],[
el('El teclado de tu teléfono aprende palabras nuevas sin mandar tus mensajes.','Aprendizaje federado',['Aprendizaje federado','Magia','Espionaje'],'¿Qué sale del teléfono?','Así aprendieron varios teclados.'),
nu('Hospital A: peso 2 con 100 pacientes. B: peso 6 con 300. ¿Cuál es el promedio pesado?',5,'(2*100+6*300)/400','2,000 entre 400.','El que tiene más datos pesa más.'),
py(w,'Muestra el promedio pesado de w según n: (w * n).sum() / n.sum().','print((w * n).sum() / n.sum())','(w * n).sum() / n.sum()','El centro nunca vio un expediente.',**A('w = np.array([2.0, 6.0])\nn = np.array([100, 300])','w = np.array([1.0, 3.0])\nn = np.array([1, 1])')),
el('¿Es privacidad perfecta?','No: de los ajustes se puede deducir algo',['No: de los ajustes se puede deducir algo','Sí'],'¿Qué traen los cambios?','Se combina con ruido y con sumas secretas.'),
el('Un hospital manda ajustes malos a propósito.','Revisar y recortar los que se salen',['Revisar y recortar los que se salen','Confiar en todos'],'Envenenamiento.','Mediana en vez de promedio ayuda.'),
el('¿Cuándo conviene?','Datos sensibles repartidos que no pueden salir',['Datos sensibles repartidos que no pueden salir','Una tabla de ventas mía'],'¿Hay problema en juntarlos?','Si puedes juntarlos bien, es mucho más sencillo.')])

lec('El camino de la ley',[
T('Muchos países clasifican los sistemas de IA por riesgo: unos prohibidos, otros con obligaciones fuertes, otros casi libres. Europa tiene la ley más completa, y sus fechas ya se han movido más de una vez.',tb=tb(['riesgo','ejemplo'],[['prohibido','calificar a ciudadanos por su conducta'],['alto','contratar, dar crédito, escuela'],['avisar','un chat, un video generado'],['mínimo','filtro de spam']],'Por niveles, al estilo europeo')),
T('No memorices artículos: aprende a preguntar qué ley aplica según dónde está la persona, no solo dónde está tu oficina. Y consulta a una abogada.')],[
el('Un sistema que filtra currículums, visto con el enfoque europeo.','Riesgo alto',['Riesgo alto','Riesgo mínimo','Sin reglas'],'¿Cambia la vida de alguien?','Pide pruebas, registro y supervisión humana.'),
el('Tu app mexicana tiene usuarias en España.','Puede aplicarte la ley europea',['Puede aplicarte la ley europea','Solo la mexicana'],'¿Dónde están las personas?','La protección viaja con ellas.'),
el('Un artículo de hace dos años dice la fecha en que empieza una obligación.','Verificar en la fuente oficial de hoy',['Verificar en la fuente oficial de hoy','Usarla'],'¿Se habrá movido?','Se mueven seguido. Mucho.'),
el('“Es legal.” ¿Termina la discusión?','No: la ley es el piso',['No: la ley es el piso','Sí'],'¿Todo lo legal está bien?','Llega tarde y pide lo mínimo.'),
ok('Ordena de menor a mayor obligación.',['Recomendar una canción','Un chat que avisa que es IA','Decidir un crédito','Un robot que opera'],'¿Cuánto daño puede hacer?','Más poder, más responsabilidad.'),
el('Tu empresa compra un sistema ajeno y discrimina. ¿Quién responde?','También mi empresa: ella lo usó',['También mi empresa: ella lo usó','Solo el vendedor'],'¿Quién tomó la decisión?','Pregunta antes de comprar y déjalo en el contrato.')])

lec('Medir el riesgo antes',[
T('Antes de empezar se hace una evaluación de impacto: qué puede salir mal, a quién le pasa, qué tan probable y qué tan grave es, y qué haremos.',graf=px([[1,2,3],[2,4,6],[3,6,9]],'Probable (→) por grave (↓)',num=1,fi=['leve','serio','grave'],co=['raro','a veces','seguido'])),
Y('Ordena por probabilidad × gravedad.','riesgos = [("se filtra la base", 1, 3), ("falla con acentos", 3, 2), ("se cae un minuto", 3, 1)]\nfor n, p, g in sorted(riesgos, key=lambda r: -r[1] * r[2]):\n    print(p * g, n)')],[
nu('Probabilidad 2 y gravedad 3. ¿Cuánto da?',6,'2*3','Multiplica.','6 o más: plan escrito antes de seguir.'),
to('Toca la casilla más preocupante.',8,'grave y seguido',px([[1,2,3],[2,4,6],[3,6,9]],num=1,fi=['leve','serio','grave'],co=['raro','a veces','seguido']),'Abajo a la derecha.','Si un riesgo vive ahí, no se lanza.'),
py(w,'Ordena los riesgos de mayor a menor p * g y muestra solo los nombres.','print([n for n, p, g in sorted(r, key=lambda x: -x[1] * x[2])])','key=lambda x: -x[1] * x[2]','Tu orden de trabajo.',**S('r = [("a", 1, 3), ("b", 3, 3), ("c", 2, 2)]','r = [("a", 1, 1), ("b", 2, 1)]')),
el('Muy improbable, pero alguien podría morir.','Se atiende aunque sea raro',['Se atiende aunque sea raro','Se ignora: casi no pasa'],'¿Basta con multiplicar?','Lo irreversible tiene su propia regla.'),
el('¿Cuándo se hace?','Antes de construir, y otra vez cuando algo cambia',['Antes de construir, y otra vez cuando algo cambia','Cuando haya una queja'],'¿Cuándo es barato cambiar?','Es más fácil mover una línea en papel que una pared.'),
ok('Ordena la evaluación.',['Describir qué hace y con qué datos','A quién afecta','Qué puede salir mal','Cómo lo reducimos','Quién decide si seguimos'],'Primero entender.','Y se firma con nombre.')])

lec('Se escaparon los datos',[
T('Tarde o temprano algo pasa. La diferencia entre un susto y un desastre son las primeras horas: contener, entender, avisar, arreglar.',tb=tb(['hora','qué se hace'],[['0 a 1','cerrar la puerta y juntar al equipo'],['1 a 24','qué datos, de quién, cuántos'],['pronto','avisar a las personas y a la autoridad'],['después','que no se repita']],'Plan')),
Y('¿A quién hay que avisar?','fuga = [("Eva", "correo"), ("Luz", "tarjeta"), ("Raúl", "contraseña")]\nqué_hacer = {"correo": "cuidado con mensajes falsos", "tarjeta": "bloquéala hoy", "contraseña": "cámbiala en todos lados"}\nfor quién, dato in fuga:\n    print(quién, "→", qué_hacer[dato])')],[
ok('Ordena.',['Cerrar el acceso','Saber qué se llevaron','Avisar a las personas','Arreglar la causa','Contar qué aprendimos'],'Primero, detener.','Practícalo un día tranquilo.'),
el('El director quiere esperar “a ver si nadie se da cuenta”.','Avisar: la gente necesita protegerse',['Avisar: la gente necesita protegerse','Esperar'],'¿Quién pierde con el silencio?','Además la ley pide avisar cuando afecta derechos.'),
el('¿Qué debe decir el aviso?','Qué pasó, qué dato tuyo, qué hacer y a quién llamar',['Qué pasó, qué dato tuyo, qué hacer y a quién llamar','“Su privacidad es importante para nosotros”'],'¿Qué le sirve a Eva?','Claro, pronto y sin excusas.'),
el('Borras los registros para “limpiar”.','Destruyes las pistas',['Destruyes las pistas','Buena idea'],'¿Cómo sabrás qué pasó?','Copia primero, limpia después.'),
py(w,'Muestra a quiénes les filtraron "tarjeta": son los urgentes.','print([q for q, d in fuga if d == "tarjeta"])','if d == "tarjeta"','A ellos se les llama por teléfono.',**S('fuga = [("Eva", "correo"), ("Luz", "tarjeta"), ("Ana", "tarjeta")]','fuga = [("Eva", "correo")]')),
el('Fue una persona del equipo que cayó en un correo falso. ¿Qué haces?','Arreglar el sistema, no castigarla',['Arreglar el sistema, no castigarla','Despedirla'],'¿Quién avisará la próxima vez?','Si avisar cuesta el trabajo, nadie avisa.')])

lec('La ficha del modelo',[
T('Como la etiqueta de un medicamento: para qué sirve, para qué no, con quién se probó, qué tan bien le va a cada grupo y a quién llamar.',tb=tb(['sección','ejemplo'],[['para qué','ordenar citas por urgencia'],['para qué NO','diagnosticar'],['probado con','adultos de 3 ciudades'],['resultados','recall 91% general, 78% en mayores de 70'],['contacto','Eva, equipo de salud']],'Ficha de modelo')),
Y('Que se genere sola con los números de hoy.',PD_+'df = pd.DataFrame({"g": ["adulto"] * 4 + ["mayor"] * 4, "bien": [1, 1, 1, 1, 1, 0, 1, 0]})\nprint("## Resultados")\nfor g, v in df.groupby("g")["bien"].mean().items():\n    print(f"- {g}: {v:.0%}")')],[
el('En esa ficha, ¿qué dato te detiene?','78% en mayores de 70',['78% en mayores de 70','El correo de Eva'],'¿Quiénes van más al doctor?','Escribirlo obliga a verlo.'),
el('Alguien quiere usarlo con niños.','La ficha dice que no se probó: no',['La ficha dice que no se probó: no','Funcionará parecido'],'¿Con quién se probó?','Para eso existe la sección “para qué NO”.'),
py(b,'Escribe los resultados por grupo.','for g, v in res.items():\n    print(f"- {g}: {v:.0%}")','Un renglón por grupo.','Honesto y en dos líneas.',**S('res = {"norte": 0.91, "sur": 0.74}','res = {"a": 1.0}'),bl=['    print(f"- {g}: {v:.0%}")','for g, v in res.items():','for g in res:'],lin=True),
el('¿Cuándo se actualiza?','Cada vez que cambia el modelo o los datos',['Cada vez que cambia el modelo o los datos','Una vez, al inicio'],'¿Un medicamento nuevo con etiqueta vieja?','Que la genere el mismo robot que publica.'),
el('Un compañero escribe: “limitaciones: ninguna”.','No revisó',['No revisó','Es un gran modelo'],'¿Existe un modelo sin límites?','La sección más importante es esa.'),
ok('Ordena la ficha.',['Para qué sirve','Para qué no','Con qué datos se hizo','Cómo le va por grupo','Quién responde'],'De lo primero que preguntarían.','Media página. Diez minutos.')])

lec('El dilema no tiene solución en el libro',[
T('A veces dos cosas buenas chocan: privacidad contra salud pública, exactitud contra justicia. No hay fórmula, pero sí un método para decidir bien.',tb=tb(['pregunta','para qué'],[['¿quién gana y quién pierde?','ver a todos'],['¿es reversible?','ir más lento si no'],['¿hay una tercera opción?','salir del sí o no'],['¿lo defendería en público?','la prueba final']],'Cuatro preguntas')),
T('Escribe la decisión con sus razones. Si resulta mal, sabrás qué pensaste; si resulta bien, también.')],[
el('Ubicación de teléfonos para seguir una epidemia.','Datos agregados, por un tiempo fijo y con vigilancia',['Datos agregados, por un tiempo fijo y con vigilancia','Todo, para siempre','Nada, nunca'],'¿Hay una tercera opción?','Las mejores respuestas casi nunca son los extremos.'),
el('Tu modelo detecta riesgo de suicidio en mensajes de una app. ¿Qué haces con eso?','Diseñarlo con especialistas y con permiso de las personas',['Diseñarlo con especialistas y con permiso de las personas','Avisar a la familia automáticamente'],'¿Y si eso la pone en peligro?','Buenas intenciones sin especialistas pueden dañar.'),
el('Dos personas buenas del equipo no están de acuerdo.','Buscar qué valora cada una y escribirlo',['Buscar qué valora cada una y escribirlo','Gana la que grita más'],'¿Discuten hechos o valores?','Separarlos resuelve la mitad.'),
ok('Ordena de lo que harías con más calma a lo que puedes probar ya.',['Algo irreversible','Un cambio grande que se puede deshacer','Una prueba chica con aviso'],'¿Qué tan fácil es echarse para atrás?','Lo reversible se aprende probando.'),
el('“La gente ya regala sus datos, ¿qué más da?”','Que lo hagan no quiere decir que lo sepan ni que quieran',['Que lo hagan no quiere decir que lo sepan ni que quieran','Es cierto'],'¿Leyeron las 40 páginas?','Tu trabajo es cuidar aun a quien no leyó.'),
el('Meses después ves que tu decisión hizo daño.','Reconocerlo, repararlo y cambiarla',['Reconocerlo, repararlo y cambiarla','Defenderla'],'¿Qué te hace digna de confianza?','Equivocarse es humano. Esconderlo es una elección.')])

lec('La beca de la universidad',[],[
el('Una universidad quiere que un modelo ordene 5,000 solicitudes de beca. ¿Qué aclaras primero?','Qué quiere decir “merecerla”',['Qué quiere decir “merecerla”','Qué red usar'],'¿Calificaciones?, ¿necesidad?, ¿las dos?','Es una decisión de valores, no de código.'),
py(w,'Mide la justicia: tasa de becas por tipo de escuela.','print(df.groupby("escuela")["beca"].mean())','groupby("escuela")["beca"].mean()','Hay una diferencia grande. ¿Por qué?',**F('escuela,beca\nprivada,1\nprivada,1\nrural,0\nrural,1\nrural,0\n','escuela,beca\nprivada,1\nrural,1\n')),
el('El modelo premia “actividades extracurriculares”.','Castiga a quien trabaja o vive lejos',['Castiga a quien trabaja o vive lejos','Es un buen criterio'],'¿Quién tiene tiempo y dinero para eso?','Un sustituto del nivel económico.'),
py(w,'¿Se puede publicar la lista sin señalar? Muestra el k por "municipio" y "carrera".','print(df.groupby(["municipio", "carrera"]).size().min())','.size().min()','k = 1: alguien queda señalada. Hay que agrupar.',**F('municipio,carrera\nA,Derecho\nA,Derecho\nB,Física\n','municipio,carrera\nA,Derecho\nA,Derecho\n')),
el('Una estudiante rechazada pide saber por qué.','Decirle los motivos reales y cómo apelar',['Decirle los motivos reales y cómo apelar','“Fue el sistema”'],'¿Qué puede cambiar?','Con una persona que sí pueda corregir.'),
nu('De 200 estudiantes rurales que cumplen, reciben beca 130. ¿Cuál es su oportunidad, en porcentaje?',65,'130/200*100','130 de 200.','En escuelas privadas es 90%. Hay trabajo por hacer.',u='%'),
el('El comité quiere aceptar la lista del modelo sin leerla.','Que lea primero una muestra sin ver la recomendación',['Que lea primero una muestra sin ver la recomendación','Está bien, ahorra tiempo'],'Sesgo de automatización.','La máquina ordena; las personas deciden.'),
ok('Ordena.',['Definir qué se quiere lograr','Evaluar riesgos','Probar con años anteriores','Medir por grupo','Publicar la ficha y cómo apelar'],'Los valores, primero.','¡Excelente! Esto casi nadie lo sabe hacer.')])
L[-1]['id']='eti-i-jefe'
assert len(L)==15,len(L)
fin('etica-intermedio.json')
