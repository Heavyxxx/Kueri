"""Ética y privacidad, avanzado: 10 lecciones."""
from ia_ayuda import *
from ing_ayuda import F
PRE[0]='eti-a-'
NQ='import numpy as np\n';PD_='import pandas as pd\n'

lec('Auditar una caja negra',[
T('Muchas veces no verás el modelo por dentro, solo lo que contesta. Aun así se puede auditar: mandas pares de casos idénticos que cambian en una sola cosa y comparas.',tb=tb(['caso','nombre','resultado'],[['A','Carlos Ruiz','entrevista'],['A','Carla Ruiz','rechazo'],['B','Carlos Paz','rechazo'],['B','Carla Paz','rechazo']],'Pares gemelos')),
Y('Se cuentan los pares donde cambió la respuesta, y hacia dónde.','pares = [(1, 0), (0, 0), (1, 1), (1, 0), (0, 1), (1, 0), (1, 1), (1, 0)]\nfavor_a = sum(a > b for a, b in pares)\nfavor_b = sum(b > a for a, b in pares)\nprint("cambió en", favor_a + favor_b, "de", len(pares))\nprint("a favor de A:", favor_a, "| de B:", favor_b)')],[
el('¿Por qué gemelos y no comparar grupos completos?','Todo lo demás es igual: la diferencia es por eso',['Todo lo demás es igual: la diferencia es por eso','Es más rápido'],'¿Qué cambia entre los dos?','Un experimento, como los de Estadística.'),
py(w,'Muestra cuántos pares favorecieron al primero: a > b.','print(sum(a > b for a, b in pares))','sum(a > b for ...)','Compáralo con los que favorecieron al segundo.',**S('pares = [(1, 0), (1, 1), (0, 1), (1, 0)]','pares = [(0, 0)]')),
nu('Cambió en 20 pares: 17 a favor de A. Si fuera parejo, ¿cuántos esperarías a favor de A?',10,'20/2','La mitad.','17 de 20 por puro azar es rarísimo: menos de 1 en 300.'),
el('Un estudio famoso mandó currículums iguales con distintos nombres. ¿Qué midió?','Discriminación en quien contrata',['Discriminación en quien contrata','La calidad de los currículums'],'Solo cambiaba el nombre.','Unos nombres recibieron muchas más llamadas.'),
el('La empresa dice que auditarla viola sus reglas.','Consultar con abogadas e instituciones antes de seguir',['Consultar con abogadas e instituciones antes de seguir','Hacerlo a escondidas'],'¿Cómo lo haces bien?','Una buena auditoría también cuida sus formas.'),
el('Encuentras sesgo. ¿Cómo lo cuentas?','Método, números, límites y qué pueden hacer',['Método, números, límites y qué pueden hacer','Solo un titular escandaloso'],'¿Qué provoca un cambio?','Que cualquiera pueda repetirlo.')])

lec('Los errores no se reparten parejo',[
T('Un modelo puede acertar 90% en todos los grupos y aun así ser injusto: a unos los acusa de más y a otros los deja pasar.',graf=ba(['acusado sin razón','dejado pasar'],[[45,23],[28,48]],'Error por grupo (%)',s=['grupo A','grupo B'],alto=190)),
Y('Una matriz de confusión por grupo lo deja ver.',PD_+'df = pd.DataFrame({"g": list("aaaaabbbbb"), "real": [0, 0, 0, 1, 1, 0, 0, 0, 1, 1], "dijo": [1, 1, 0, 1, 1, 0, 0, 0, 0, 1]})\nfor g, d in df.groupby("g"):\n    acusa = (d[d["real"] == 0]["dijo"] == 1).mean()\n    escapa = (d[d["real"] == 1]["dijo"] == 0).mean()\n    print(g, "acusa sin razón", round(acusa, 2), "| se escapa", round(escapa, 2))')],[
el('Un sistema predice quién volverá a delinquir. ¿Qué error daña más a una persona inocente?','Acusarla sin razón',['Acusarla sin razón','Dejar pasar a otra'],'¿Quién pierde la libertad?','Un caso real en Estados Unidos abrió este debate.'),
nu('De 200 personas del grupo A que no reincidieron, 90 fueron marcadas de riesgo alto. ¿Qué porcentaje?',45,'90/200*100','90 de 200.','En el grupo B fue 23%.',u='%'),
py(w,'Falsos positivos por grupo: entre real == 0, muestra el promedio de dijo por g.','print(df[df["real"] == 0].groupby("g")["dijo"].mean())','Filtra real == 0 y agrupa.','Al grupo a lo acusa de más.',**F('g,real,dijo\na,0,1\na,0,1\na,1,1\nb,0,0\nb,0,1\n','g,real,dijo\na,0,0\nb,0,0\n')),
el('La empresa responde: “de los marcados, reincide el mismo porcentaje en los dos grupos”. ¿Mienten?','No: son dos medidas de justicia que chocan',['No: son dos medidas de justicia que chocan','Sí'],'¿Recuerdas las tres justicias?','Las dos partes tenían números correctos.'),
el('¿Y si la tasa base de arrestos ya venía inflada para un grupo?','El modelo aprende esa injusticia como verdad',['El modelo aprende esa injusticia como verdad','No afecta'],'¿Mide delitos o mide a quién vigilan?','El dato no era “delito”: era “arresto”.'),
ok('Ordena tu revisión.',['¿Qué mide de verdad la etiqueta?','Errores por grupo','A quién le cuesta cada error','¿Debe existir este sistema?'],'La última también es una pregunta válida.','A veces la mejor versión es ninguna.')])

lec('Causa o etiqueta',[
T('Una diferencia entre grupos puede venir de una discriminación directa, de una vieja que quedó en el camino, o de algo legítimo. Dibujar las flechas ayuda a discutir con claridad.',graf=rd([1,2,1],'Dos caminos entre grupo y decisión',n=[['grupo'],None,['crédito']])),
Y('Compara dentro de niveles parecidos, y mira si la brecha sigue.',PD_+'df = pd.DataFrame({"g": list("aaaabbbb"), "ingreso": ["alto", "alto", "alto", "bajo", "alto", "bajo", "bajo", "bajo"], "ok": [1, 1, 1, 0, 1, 0, 0, 0]})\nprint(df.groupby("g")["ok"].mean())\nprint(df.groupby(["ingreso", "g"])["ok"].mean())')],[
el('Al comparar gente con el mismo ingreso, la brecha desaparece. ¿Se acabó el tema?','Falta preguntar por qué ganan distinto',['Falta preguntar por qué ganan distinto','Sí, es justo'],'¿El ingreso cayó del cielo?','Explicar no siempre es justificar.'),
el('Universidad: en total admiten menos mujeres, pero en cada carrera admiten más. ¿Cómo?','Se postulan a carreras más difíciles de entrar',['Se postulan a carreras más difíciles de entrar','Es imposible'],'La paradoja de Simpson.','Pasó en Berkeley en 1973.'),
py(w,'Muestra la tasa de ok por "carrera" y "g".','print(df.groupby(["carrera", "g"])["ok"].mean())','groupby(["carrera", "g"])','Mira siempre adentro del total.',**F('carrera,g,ok\nx,h,1\nx,m,1\ny,h,0\ny,m,0\ny,m,1\n','carrera,g,ok\nx,h,1\nx,m,0\n')),
el('Usar “tiempo sin trabajar” para contratar.','Castiga a quien cuidó hijos o enfermos',['Castiga a quien cuidó hijos o enfermos','Es neutral'],'¿Quién suele hacerlo?','Una columna con historia.'),
el('¿Qué variables se pueden usar?','Las relacionadas con lo que se decide, y revisadas',['Las relacionadas con lo que se decide, y revisadas','Todas las que mejoren el modelo'],'¿El signo zodiacal ayuda a pagar?','Que prediga no la hace legítima.'),
ok('Ordena la discusión.',['¿Hay diferencia?','¿Por qué camino llega?','¿Es legítimo ese camino?','¿Qué hacemos?'],'De los hechos a los valores.','No te saltes la tercera.')])

lec('Atacar la privacidad para cuidarla',[
T('Antes de publicar un modelo, intenta sacarle datos tú. Una prueba clásica: ¿se nota si una persona estuvo en el entrenamiento? El modelo suele estar demasiado seguro con lo que ya vio.',graf=ba(['los que vio','los que no'],[.97,.71],'Seguridad promedio')),
Y('Si con un umbral adivinas quién estuvo, hay fuga.',NQ+'vio = np.array([0.99, 0.97, 0.95, 0.90])\nno_vio = np.array([0.70, 0.92, 0.60, 0.65])\nu = 0.93\nac = ((vio > u).sum() + (no_vio <= u).sum()) / 8\nprint("adivina", ac, "| al azar sería 0.5")')],[
el('El modelo es de una clínica de VIH. ¿Qué revela saber que alguien estuvo en los datos?','Que es paciente ahí',['Que es paciente ahí','Nada'],'¿Quién está en esa base?','Estar en la lista ya es el secreto.'),
nu('El ataque adivina bien 50% de las veces. ¿Cuántos puntos arriba del azar está?',0,'50-50','Es un volado.','Eso es lo que quieres ver.'),
py(w,'Muestra el acierto del ataque: promedio de (vio > u) y (no_vio <= u) juntos con np.concatenate.','print(np.concatenate([vio > u, no_vio <= u]).mean())','np.concatenate([...]).mean()','0.75: este modelo platica de más.',**A('vio = np.array([0.99, 0.8])\nno_vio = np.array([0.5, 0.6])\nu = 0.9','vio = np.array([0.5])\nno_vio = np.array([0.5])\nu = 0.4')),
el('¿Qué baja este riesgo?','Que no memorice: más datos, menos tamaño, ruido al entrenar',['Que no memorice: más datos, menos tamaño, ruido al entrenar','Entrenar más épocas'],'¿De dónde sale la seguridad de más?','Sobreajuste y privacidad son primos.'),
el('Un modelo de lenguaje repite un teléfono real de su entrenamiento.','Memorizó: limpiar datos y volver a entrenar',['Memorizó: limpiar datos y volver a entrenar','Es un error de quien preguntó'],'¿Se puede solo “tapar”?','Filtrar la salida ayuda, pero el dato sigue dentro.'),
el('¿A quién le dejas hacer estas pruebas?','A un equipo autorizado, con datos de prueba',['A un equipo autorizado, con datos de prueba','A cualquiera, con la base real'],'Para cuidar, no para lastimar.','Con permiso por escrito.')])

lec('Desaprender',[
T('Alguien ejerce su derecho y pide que borres sus datos. De la tabla es fácil. ¿Y del modelo que ya aprendió con ellos?',tb=tb(['opción','costo'],[['volver a entrenar sin esa persona','alto, exacto'],['entrenar por partes y rehacer una','medio, exacto'],['ajustes aproximados','bajo, hay que demostrarlo']],'Tres caminos')),
Y('Por partes: cada pedazo entrena su modelo, y solo rehaces el que la tenía.','partes = [["Eva", "Luz"], ["Raúl", "Ana"], ["Leo", "Sol"]]\ndef borra(quién):\n    for i, p in enumerate(partes):\n        if quién in p:\n            p.remove(quién)\n            return f"volver a entrenar solo la parte {i}"\n    return "no estaba"\n\nprint(borra("Raúl"))\nprint(borra("Mía"))')],[
nu('Entrenar todo tarda 20 horas. Con 10 partes iguales, ¿cuántas horas toma rehacer una?',2,'20/10','Divide.','Se paga con un poco de exactitud y se gana la posibilidad de cumplir.'),
el('¿Qué más hay que borrar?','Copias, respaldos, cachés y tablas derivadas',['Copias, respaldos, cachés y tablas derivadas','Nada más'],'¿Dónde más vive el dato?','Si no conoces el camino del dato, no puedes borrarlo.'),
py(w,'Encuentra en qué partes está quién: muestra los números de las partes.','print([i for i, p in enumerate(partes) if quién in p])','enumerate(partes)','Tu mapa para borrar bien.',**S('partes = [["Eva"], ["Raúl", "Eva"], ["Sol"]]\nquién = "Eva"','partes = [["Eva"]]\nquién = "Luz"')),
el('¿Cómo compruebas que el modelo olvidó?','Con el ataque de la lección anterior',['Con el ataque de la lección anterior','Preguntándole si olvidó'],'¿Se nota que estuvo?','Una herramienta de ataque que sirve para cuidar.'),
el('Los respaldos se conservan 90 días.','Decirlo, y no restaurar ese dato si se usan',['Decirlo, y no restaurar ese dato si se usan','Callarlo'],'¿Qué prometiste?','Honestidad con plazos.'),
el('¿Cuál es la manera más barata de poder borrar?','Diseñarlo desde el principio',['Diseñarlo desde el principio','Verlo cuando pase'],'¿Cuándo es fácil?','Privacidad desde el diseño: tres palabras que ahorran años.')])

lec('¿Quién gana, quién paga?',[
T('Detrás de un modelo hay personas que etiquetan datos, a veces por muy poco y viendo cosas horribles. Hay artistas cuyo trabajo se usó sin preguntar, y ríos que enfrían servidores.',tb=tb(['pieza','persona'],[['etiquetas','trabajadoras en Kenia, Venezuela, México'],['textos y dibujos','quien los hizo'],['minerales','comunidades cerca de la mina'],['luz y agua','vecinos del centro de datos']],'La cadena completa')),
T('No tienes que cargar con todo el mundo. Sí puedes preguntar, elegir proveedores y pagar bien lo que depende de ti.')],[
nu('Pagan $0.40 por foto y se etiquetan 60 por hora. ¿Cuánto gana la persona por hora?',24,'.4*60','Multiplica.','¿Lo aceptarías tú?',u='$'),
el('Etiquetar violencia 8 horas diarias. ¿Qué debe haber?','Límites de tiempo, apoyo psicológico y buen pago',['Límites de tiempo, apoyo psicológico y buen pago','Nada especial'],'¿Qué le deja a esa persona?','Tu modelo “limpio” salió de los ojos de alguien.'),
el('Entrenaste con dibujos de una ilustradora sin su permiso, y tu herramienta copia su estilo.','Pedir permiso, pagar o quitarlos',['Pedir permiso, pagar o quitarlos','Está en internet'],'¿De qué vive ella?','Los tribunales lo siguen discutiendo; tú puedes ser justa antes.'),
el('Tu proyecto usa datos de una comunidad indígena.','Que la comunidad decida y se beneficie',['Que la comunidad decida y se beneficie','Publicar y agradecer'],'¿De quién es ese conocimiento?','Soberanía de los datos.'),
el('¿Cuándo un modelo gigante no se justifica?','Cuando uno chico hace lo mismo',['Cuando uno chico hace lo mismo','Siempre se justifica'],'¿Qué gana la gente con el extra?','Barato, rápido y con menos luz.'),
ok('Ordena por lo que está más en tus manos hoy.',['Cómo pagas a quien etiqueta','Qué modelo eliges','Qué le preguntas a tu proveedor','Las leyes del mundo'],'Empieza por lo cercano.','Las grandes cambian cuando muchas chicas cambian.')])

lec('Cuando el modelo cambia el mundo',[
T('Un modelo manda más patrullas a un barrio; ahí se registran más delitos; el modelo “confirma” que ahí hay más. Se llama ciclo de retroalimentación: la predicción fabrica su propia evidencia.',graf=li(['1','2','3','4','5','6'],[dict(n='barrio A',v=[50,56,63,71,80,90]),dict(n='barrio B',v=[50,45,40,36,32,28])],'Delitos registrados, con el mismo delito real')),
Y('Los dos barrios son iguales. Solo empezó distinto por uno.','a, b = 51, 50\nfor año in range(6):\n    patrullas_a = 70 if a > b else 30\n    a = 100 * patrullas_a / 100\n    b = 100 * (100 - patrullas_a) / 100\n    print(año, a, b)')],[
el('¿Qué midió en realidad la gráfica?','Dónde se vigiló más',['Dónde se vigiló más','Dónde hubo más delitos'],'Se encuentra donde se busca.','Un dato mide también a quien lo recoge.'),
el('¿Cómo rompes el ciclo?','Mandando una parte al azar y midiendo de otra forma',['Mandando una parte al azar y midiendo de otra forma','Con más datos del mismo tipo'],'¿Cómo sabes qué pasa donde no miras?','Explorar un poco, aunque el modelo diga que no.'),
el('Un feed recomienda lo que ya ves.','Cada vez ves menos variedad',['Cada vez ves menos variedad','Descubres más'],'¿Mismo ciclo?','Por eso conviene meter sorpresas.'),
py(b,'Simula: el que va ganando recibe más.','for i in range(3):\n    if a > b:\n        a += 10\n    else:\n        b += 10\nprint(a, b)','Compara y premia al mayor.','Una ventaja de uno se volvió de treinta y uno.',**S('a, b = 51, 50','a, b = 50, 50'),bl=['print(a, b)','        b += 10','    else:','        a += 10','    if a > b:','for i in range(3):'],lin=True),
el('Un banco nunca le presta a cierto grupo. ¿Qué sabrá de ellos?','Nada: nunca verá si pagan',['Nada: nunca verá si pagan','Que no pagan'],'¿Dónde está la evidencia?','El silencio de los datos se confunde con una respuesta.'),
el('¿Qué vigilas después de lanzar?','Si el mundo cambia por culpa del modelo',['Si el mundo cambia por culpa del modelo','Solo los aciertos'],'¿A quién le fue peor desde entonces?','Los aciertos pueden subir mientras el daño crece.')])

lec('Un comité que sí sirve',[
T('Ni un sello de goma ni un freno eterno. Un buen comité es chico, diverso, contesta rápido y puede decir “no”.',tb=tb(['caso','camino'],[['riesgo bajo','lista de 10 preguntas y adelante'],['medio','revisión en 3 días'],['alto','comité, con personas afectadas']],'Según el riesgo')),
Y('Las preguntas pueden decidir el camino solas.','def camino(sensibles, decide_sobre_personas, reversible):\n    p = 2 * sensibles + 2 * decide_sobre_personas + (not reversible)\n    return "comité" if p >= 3 else "revisión" if p else "adelante"\n\nprint(camino(False, False, True))\nprint(camino(True, False, True))\nprint(camino(True, True, False))')],[
el('¿Quién debe estar?','Técnica, legal, negocio y alguien que represente a los afectados',['Técnica, legal, negocio y alguien que represente a los afectados','Solo directivos'],'¿Quién ve lo que los demás no?','Cinco personas distintas ven más que quince iguales.'),
el('El comité ha aprobado 60 de 60 proyectos.','Quizá nadie está revisando de verdad',['Quizá nadie está revisando de verdad','Todos son excelentes'],'¿Alguna vez pidió un cambio?','Un comité sin ningún “no” es decoración.'),
py(w,'camino ya existe. Muestra qué toca si hay datos sensibles, decide sobre personas y es reversible.','print(camino(True, True, True))','camino(True, True, True)','Dos síes pesados: va a comité.',**S('def camino(s, d, r):\n    p = 2 * s + 2 * d + (not r)\n    return "comité" if p >= 3 else "revisión" if p else "adelante"')),
el('Tarda 4 meses en contestar. ¿Qué hacen los equipos?','Evitarlo',['Evitarlo','Esperar con gusto'],'¿Qué harías con prisa?','Un proceso lento se rodea.'),
el('¿Cuándo entra el comité?','En la idea y antes de lanzar',['En la idea y antes de lanzar','Cuando ya está hecho'],'¿Cuándo se puede cambiar algo?','Tarde solo puede regañar.'),
ok('Ordena para una empresa chica.',['Una lista de 10 preguntas','Una persona responsable','Una reunión al mes','Un comité formal'],'De lo que puedes hacer mañana a lo que llegará.','Tres personas y una hoja ya son un comienzo.')])

lec('Tu propio código',[
T('Médicas y abogados tienen un código. Tú puedes escribir el tuyo: pocas líneas, claras, que leerás el día que alguien te presione.',tb=tb(['línea','por qué'],[['No escondo resultados','alguien decide con ellos'],['Pregunto a quién daña','antes de empezar'],['Digo “no sé”','cuando no sé'],['Cuido datos ajenos como míos','son personas']],'Un ejemplo')),
T('Compártelo con tu equipo y pídeles que te lo recuerden. La ética no es algo que se tiene: es algo que se practica.')],[
el('¿Cuál línea sirve de verdad?','“Aviso cuando mi muestra no alcanza para concluir”',['“Aviso cuando mi muestra no alcanza para concluir”','“Seré ético”'],'¿Cuál te dice qué hacer el martes?','Concreta y comprobable.'),
el('En una entrevista te preguntan por una decisión difícil.','Cuento qué dudé, qué hice y qué aprendí',['Cuento qué dudé, qué hice y qué aprendí','Digo que nunca me ha pasado'],'¿Qué demuestra criterio?','Quien nunca dudó no estaba mirando.'),
el('Te ofrecen el doble de sueldo en una empresa que vende datos de menores.','No',['No','Sí, solo un año'],'¿Qué harías todos los días?','Tu trabajo también vota por el mundo que quieres.'),
el('Un compañero junior comete un error de privacidad.','Ayudarle a repararlo y explicarle',['Ayudarle a repararlo y explicarle','Exhibirlo'],'¿Cómo aprendiste tú?','La cultura se hace de momentos así.'),
el('Cumples tu código y pierdes una discusión.','Sigue valiendo: queda escrito que lo advertiste',['Sigue valiendo: queda escrito que lo advertiste','No sirvió de nada'],'¿Qué pasará la próxima vez?','Muchos cambios empezaron con alguien que perdió primero.'),
ok('Ordena cómo hacerlo.',['Recordar una vez que algo no te gustó','Escribir qué línea se cruzó','Convertirlo en una regla corta','Contárselo a alguien'],'De la experiencia a la regla.','Cinco líneas bastan para una carrera.')])

lec('El hospital de todos',[],[
el('Un hospital público quiere un modelo que decida quién pasa primero a consulta. ¿Primera pregunta?','¿Debe decidir, o ayudar a quien decide?',['¿Debe decidir, o ayudar a quien decide?','¿Cuántas capas lleva?'],'¿Quién responde por cada persona?','Que ordene y sugiera; que decida la doctora.'),
el('Para medir “gravedad” proponen usar cuánto gastó antes cada paciente.','Mal: quien tuvo menos acceso gastó menos',['Mal: quien tuvo menos acceso gastó menos','Buena idea, es un número'],'¿Gasto es enfermedad?','Pasó de verdad y dejó atrás a miles de pacientes.'),
py(w,'De quienes sí eran urgentes (real == 1), muestra la tasa de dijo por zona.','print(df[df["real"] == 1].groupby("zona")["dijo"].mean())','Filtra y agrupa.','La mitad de las urgencias rurales se le escapan.',**F('zona,real,dijo\nciudad,1,1\nciudad,1,1\nrural,1,0\nrural,1,1\nrural,0,0\n','zona,real,dijo\nciudad,1,1\nrural,1,1\n')),
nu('En zona rural detecta 62% de las urgencias y hay 500 al mes. ¿Cuántas se le escapan?',190,'500*.38','38% de 500.','Cada número es alguien en una sala de espera.'),
el('Con esos resultados, el director quiere lanzar ya en todo el país.','Solo donde se probó bien, y arreglar lo rural',['Solo donde se probó bien, y arreglar lo rural','Lanzar y corregir después'],'¿Quién pagaría la prisa?','Se dice con el número en la mano.'),
py(w,'¿Se puede compartir la tabla con la universidad? Muestra el k por "edad" y "clínica".','print(df.groupby(["edad", "clínica"]).size().min())','.size().min()','k = 1: falta agrupar antes de compartir.',**F('edad,clínica\n30,A\n30,A\n70,B\n','edad,clínica\n30,A\n30,A\n')),
el('Una paciente no quiere que una máquina opine sobre ella.','Respetarlo y atenderla igual de bien',['Respetarlo y atenderla igual de bien','Explicarle que es obligatorio'],'¿Puede decir que no?','Un derecho que no cuesta nada ofrecer.'),
ok('Ordena el proyecto de principio a fin.',['Escuchar a pacientes y personal','Evaluar riesgos y elegir qué medir','Probar por grupo, sin decidir nada','Lanzar con una persona al mando','Revisar cada mes y poder apagarlo'],'Las personas al principio y al final.','¡Completaste Kueri! Sabes hacer cosas poderosas, y hacerlas bien.')])
L[-1]['id']='eti-a-jefe'
assert len(L)==10,len(L)
fin('etica-avanzado.json')
