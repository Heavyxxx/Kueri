"""Ética y privacidad, básico: 15 lecciones."""
from ia_ayuda import *
from ing_ayuda import F
PRE[0]='eti-b-'

lec('Detrás de cada fila',[
T('Una fila de tu tabla es una persona que se levantó temprano, se enfermó o pidió un préstamo. Trabajar con datos es trabajar con su confianza.',tb=tb(['la fila dice','la persona'],[['cliente 4471, 3 pagos tarde','Raúl, su papá estuvo internado'],['paciente 88, diabetes','tu vecina'],['usuario inactivo','alguien que se quedó sin teléfono']],'¿Qué no dice la tabla?')),
T('Legal, posible y correcto son tres preguntas distintas. Que puedas hacer algo no quiere decir que debas.')],[
el('Puedes saber quién de tus clientas está embarazada por lo que compra. ¿Le mandas ofertas de bebé?','No: es algo que quizá no ha contado',['No: es algo que quizá no ha contado','Sí, le servirá'],'¿Quién más ve ese correo?','Se cuenta de una tienda donde un papá se enteró así.'),
el('“Los datos no mienten.” ¿Qué opinas?','Alguien eligió qué medir y cómo',['Alguien eligió qué medir y cómo','Es verdad'],'¿Quién quedó fuera?','Detrás de cada dato hay decisiones.'),
el('¿Cuál pregunta va primero en un proyecto?','¿A quién puede afectar y cómo?',['¿A quién puede afectar y cómo?','¿Qué modelo uso?'],'Antes de la técnica...','Cinco minutos que cambian proyectos enteros.'),
ok('Ordena de menos a más delicado.',['Color favorito','Correo electrónico','Ubicación en vivo','Expediente médico'],'¿Qué daño haría si se filtra?','Más delicado, más cuidado.'),
el('Una práctica común en tu industria te incomoda.','Preguntar y decirlo',['Preguntar y decirlo','Callarse: todos lo hacen'],'¿Común es correcto?','Casi siempre alguien más pensaba lo mismo.'),
el('La prueba de la sobremesa: ¿qué te preguntas?','Si podría contárselo a la persona afectada sin pena',['Si podría contárselo a la persona afectada sin pena','Si nadie se dará cuenta'],'Imagina que te escucha.','Si te daría pena, ya tienes tu respuesta.')])

lec('¿Qué es un dato personal?',[
T('Es personal todo lo que identifica a alguien o permite identificarlo. Algunos son sensibles: si se saben, pueden causar discriminación o un riesgo grave.',tb=tb(['personal','sensible'],[['nombre, teléfono, CURP','salud'],['placas, dirección IP','religión, opinión política'],['foto, voz','huella, rostro para identificar'],['','vida y preferencia sexual']],'Dos niveles')),
Y('Marca las columnas antes de compartir una tabla.','columnas = ["folio", "nombre", "total", "enfermedad"]\npersonales = {"nombre", "teléfono", "curp"}\nsensibles = {"enfermedad", "religión"}\nfor c in columnas:\n    print(c, "→", "SENSIBLE" if c in sensibles else "personal" if c in personales else "ok")')],[
el('La placa de un coche.','Dato personal',['Dato personal','No es personal'],'¿Lleva a alguien?','No trae nombre, pero conduce a una persona.'),
el('El promedio de ventas de abril.','No es personal',['No es personal','Dato personal'],'¿De quién es?','Un resumen de miles no señala a nadie.'),
el('“Compra insulina cada mes.”','Sensible: revela salud',['Sensible: revela salud','Una compra cualquiera'],'¿Qué se deduce?','Un dato inocente puede contar uno sensible.'),
py(w,'Muestra las columnas de cols que están en sensibles.','print([c for c in cols if c in sensibles])','if c in sensibles','La revisión que va antes de cada envío.',**S('cols = ["edad", "religión", "total", "salud"]\nsensibles = {"salud", "religión"}','cols = ["total"]\nsensibles = {"salud"}')),
ma('Toca la columna que es sensible.',H([['folio','ciudad','diagnóstico'],['1','León','asma'],['2','Tepic','ninguno']],'pacientes'),'C1','¿Cuál causaría más daño?','El diagnóstico, siempre bajo llave.'),
el('Folio 88, 34 años, colonia Centro, dentista. Sin nombre. ¿Es anónimo?','No: en un pueblo todos saben quién es',['No: en un pueblo todos saben quién es','Sí'],'¿Cuántas dentistas de 34 hay ahí?','Lo verás a fondo en el siguiente nivel.')])

lec('¿Me das permiso?',[
T('Un buen consentimiento es libre, claro, para algo concreto, y se puede retirar igual de fácil. Una casilla ya marcada no es un sí.',tb=tb(['no vale','sí vale'],[['casilla ya marcada','casilla vacía que tú marcas'],['“para mejorar tu experiencia”','“para avisarte de tu pedido”'],['acepta o no entras','puedes decir que no'],['40 páginas','tres renglones claros']],'¿Es un sí?')),
T('Hay casos en que no hace falta pedirlo, como cumplir un contrato o una ley. Pero siempre hay que avisar.')],[
el('Diste tu correo para tu recibo y te llegan promociones diarias.','Se usó para algo que no aceptaste',['Se usó para algo que no aceptaste','Está bien: ya lo tenían'],'¿Para qué lo diste?','El permiso es para un fin, no para todos.'),
el('Suscribirse toma un clic. Cancelar, una llamada de 20 minutos.','Es un truco: retirar debe ser igual de fácil',['Es un truco: retirar debe ser igual de fácil','Es normal'],'¿A propósito?','Se llaman patrones oscuros.'),
el('Un botón enorme “Aceptar todo” y “rechazar” en gris chiquito.','Patrón oscuro',['Patrón oscuro','Buen diseño'],'¿Hacia dónde te empujan?','Las dos opciones deberían verse igual.'),
el('Un jefe pide a sus empleados permiso para rastrear su teléfono.','No es libre: temen decir que no',['No es libre: temen decir que no','Si firman, vale'],'¿Qué pasa si se niegan?','Donde hay poder, el sí pesa menos.'),
el('Datos de una niña de 9 años.','Permiso de su mamá, papá o tutor, y lo mínimo',['Permiso de su mamá, papá o tutor, y lo mínimo','Que ella acepte'],'¿Quién cuida?','Con menores, el doble de cuidado.'),
py(w,'Manda promociones solo a quien dijo que sí: muestra los nombres con "promos" en True.','print([c["nombre"] for c in cl if c["promos"]])','if c["promos"]','Si no está escrito que sí, es no.',**S('cl = [{"nombre": "Eva", "promos": True}, {"nombre": "Raúl", "promos": False}]','cl = [{"nombre": "Luz", "promos": False}]'))])

lec('Lo menos posible',[
T('El dato más seguro es el que no tienes. Antes de pedir uno, contesta: ¿para qué lo quiero?, ¿qué pasa si no lo tengo?, ¿hasta cuándo?',tb=tb(['pides','¿bastaría con?'],[['fecha de nacimiento','¿eres mayor de edad?'],['dirección completa','código postal'],['ubicación siempre','solo al hacer el pedido']],'Menos es mejor')),
Y('Quédate solo con lo que usas.','cliente = {"nombre": "Eva", "curp": "RUXE...", "cp": "97000", "religión": "—", "total": 340}\nnecesito = ["cp", "total"]\nprint({k: cliente[k] for k in necesito})')],[
el('Una app de linterna pide acceso a tus contactos.','No lo necesita: desconfiar',['No lo necesita: desconfiar','Aceptar, es gratis'],'¿Para alumbrar?','Quizá el producto eres tú.'),
el('“Pidámoslo por si algún día sirve.”','No: cada dato extra es un riesgo extra',['No: cada dato extra es un riesgo extra','Buena idea'],'¿Quién lo cuida mientras?','No te pueden robar lo que no guardaste.'),
py(w,'Muestra d con solo las llaves de la lista usa.','print({k: d[k] for k in usa})','{k: d[k] for k in usa}','Una línea que reduce el riesgo a la mitad.',**S('d = {"nombre": "Eva", "edad": 38, "cp": "97000"}\nusa = ["edad", "cp"]','d = {"nombre": "Eva", "edad": 38}\nusa = ["edad"]')),
el('Encuesta de satisfacción de una cafetería. ¿Pides nombre?','No hace falta',['No hace falta','Sí, y teléfono'],'¿Qué harás con él?','Además contestan con más sinceridad.'),
el('Quieres saber si compran más las mañanas. ¿Guardas la hora exacta y el nombre?','Solo la hora y el total',['Solo la hora y el total','Todo'],'¿Qué pregunta contestas?','El dato justo para la pregunta.'),
nu('Tu formulario pide 14 datos y usas 5. ¿Cuántos sobran?',9,'14-5','Resta.','Y cada campo de menos hace que más gente lo termine.')])

lec('Tus derechos, y los suyos',[
T('En México, la ley te da cuatro derechos sobre tus datos: saber qué tienen, corregirlo, pedir que lo borren y oponerte a un uso. Se conocen como ARCO.',tb=tb(['letra','derecho','ejemplo'],[['A','acceso','¿qué saben de mí?'],['R','rectificación','mi apellido está mal'],['C','cancelación','borren mi cuenta'],['O','oposición','no usen mis datos para publicidad']],'ARCO')),
T('Hay una ley nueva desde marzo de 2025 y la autoridad es la Secretaría Anticorrupción y Buen Gobierno. Las leyes cambian: para un caso real, revisa el texto vigente o pregunta a una abogada.')],[
el('“Quiero saber qué información tienen de mí.”','Acceso',['Acceso','Rectificación','Oposición'],'¿Pide ver, cambiar o borrar?','Debes poder contestarlo: ¿sabes en qué tablas está?'),
el('“Me cambié de casa y siguen con la dirección vieja.”','Rectificación',['Rectificación','Cancelación','Acceso'],'Está mal y quiere...','Un dato viejo también causa daño.'),
el('“No me llamen para ofrecerme nada.”','Oposición',['Oposición','Cancelación','Acceso'],'Sigue siendo cliente.','Se opone a un uso, no a todo.'),
py(w,'Alguien pide acceso: muestra las tablas donde aparece quién.','print([t for t, l in tablas.items() if quién in l])','if quién in l','Si no puedes contestar esto, no puedes cumplir.',**S('tablas = {"ventas": ["Eva", "Luz"], "correo": ["Eva"], "quejas": ["Raúl"]}\nquién = "Eva"','tablas = {"ventas": ["Eva"]}\nquién = "Luz"')),
el('Pide que borres sus facturas del año pasado.','Las que la ley fiscal obliga a guardar, se guardan',['Las que la ley fiscal obliga a guardar, se guardan','Se borra todo'],'¿Hay otra obligación?','Se bloquea su uso y se le explica por qué.'),
el('¿Dónde le cuentas todo esto a la gente?','En el aviso de privacidad',['En el aviso de privacidad','En ningún lado'],'Qué, para qué, con quién, cómo pedir que lo borres.','Escríbelo para que tu abuela lo entienda.')])

lec('Quién ve qué',[
T('Dentro de una empresa, no todos deben ver todo. Cada quien, lo de su trabajo. Y queda registro de quién miró.',tb=tb(['persona','necesita ver'],[['repartidor','dirección de hoy'],['análisis','totales, sin nombres'],['nómina','sueldos'],['nadie','expedientes por curiosidad']],'Cada quien lo suyo')),
Y('Una bitácora sencilla.','log = [("Eva", "exp_12", "10:02"), ("Raúl", "exp_12", "23:47"), ("Raúl", "exp_90", "23:49")]\nasignados = {"Eva": ["exp_12"], "Raúl": []}\nfor quién, qué, hora in log:\n    if qué not in asignados[quién]:\n        print("revisar:", quién, qué, hora)')],[
el('Tu amigo trabaja en un hospital y te cuenta de una famosa.','No debió mirar ni contar',['No debió mirar ni contar','Qué divertido'],'¿Era su paciente?','A personas las han despedido por eso.'),
el('Compartes la contraseña para que te cubran.','Mal: quedará a tu nombre',['Mal: quedará a tu nombre','Es práctico'],'¿Quién dirá el registro que fue?','Cada quien con su usuario.'),
py(w,'Muestra cuántas veces consultó cada quien, con Counter sobre los nombres.','print(Counter(q for q, e in log))','Counter(q for q, e in log)','Lo raro salta a la vista.',**S('from collections import Counter\nlog = [("Eva", 1), ("Raúl", 7), ("Raúl", 8)]','from collections import Counter\nlog = [("Eva", 1)]')),
el('Mandaste por error la lista de sueldos a todos.','Avisar de inmediato',['Avisar de inmediato','Esperar a que nadie la abra'],'¿Qué ayuda más?','Callarlo siempre lo empeora.'),
el('Análisis pide la tabla de clientes para ver compras por ciudad.','Darle ciudad y total, sin nombres',['Darle ciudad y total, sin nombres','Darle todo'],'¿Qué necesita?','Una vista de la base lo resuelve en un minuto.'),
el('Dejas la laptop abierta en la cafetería “dos minutos”.','Bloquearla siempre',['Bloquearla siempre','No pasa nada'],'¿Cuántos datos hay ahí?','La mayoría de las fugas son descuidos, no hackers.')])

lec('Tu escudo personal',[
T('Antes de cuidar los datos de otros, cuida los tuyos. Cuatro hábitos detienen casi todo.',tb=tb(['hábito','detiene'],[['una contraseña distinta por sitio','robos en cadena'],['segundo paso','contraseñas robadas'],['desconfiar de la prisa','engaños'],['actualizar','fallas conocidas']],'Cuatro hábitos')),
Y('El largo gana a los símbolos raros.','for nombre, letras, n in [("Pan#1", 94, 5), ("8 letras", 26, 8), ("cuatro palabras", 7000, 4)]:\n    print(nombre, "→", f"{letras ** n:.0e}", "combinaciones")')],[
el('¿Cuál es más difícil de adivinar?','cuatro palabras al azar juntas',['cuatro palabras al azar juntas','P@n1','tu cumpleaños al revés'],'Largo gana.','Y mejor aún: un administrador de contraseñas.'),
el('“Tu paquete está detenido, paga $15 aquí, tienes 2 horas.”','Engaño: entrar yo mismo a la página oficial',['Engaño: entrar yo mismo a la página oficial','Pagar rápido'],'¿Prisa y liga?','La urgencia es su herramienta favorita.'),
el('Te llama “el banco” y pide el código que te llegó.','Colgar y llamar al número de la tarjeta',['Colgar y llamar al número de la tarjeta','Dárselo'],'¿Para qué quieren el código?','Ningún banco lo pide. Nunca.'),
nu('Usas la misma contraseña en 12 sitios y roban uno. ¿Cuántos quedan en riesgo?',12,'12','¿Qué prueban primero?','La prueban en todos, con un robot.'),
py(w,'Revisa si repites: muestra True si hay contraseñas repetidas en la lista l.','print(len(set(l)) < len(l))','set quita repetidos.','Un administrador te lo dice sin que las escribas.',**S('l = ["a1", "b2", "a1"]','l = ["a1", "b2"]')),
el('Publicas la foto de tu boleto de avión.','El código deja ver y cambiar tu vuelo',['El código deja ver y cambiar tu vuelo','No pasa nada'],'¿Qué trae el código de barras?','Tapa los códigos, o publícala al regresar.')])

lec('¿De dónde salió esto?',[
T('Antes de usar unos datos pregunta: ¿quién los juntó, para qué, con qué permiso y qué licencia tienen? Que estén en internet no los hace tuyos.',tb=tb(['fuente','¿puedo?'],[['datos abiertos del gobierno','sí, citando'],['mi empresa','según el aviso de privacidad'],['fotos de redes sociales','no sin permiso'],['base que “alguien consiguió”','no']],'¿La uso?')),
T('Documenta tus datos como un paquete de comida: qué trae, de dónde viene, quién falta y para qué no sirve.')],[
el('Te pasan un Excel con 2 millones de votantes y teléfonos.','No usarlo y avisar',['No usarlo y avisar','Aprovecharlo'],'¿De dónde salió?','Usarla también es parte del daño.'),
el('Quieres juntar datos de una página web con un programa.','Leer sus reglas y buscar si hay API',['Leer sus reglas y buscar si hay API','Descargar todo de noche'],'¿Qué permite el sitio?','Y nunca datos personales sin una base legal.'),
el('Una encuesta sobre salud contestada por WhatsApp. ¿Quién falta?','Quien no usa WhatsApp',['Quien no usa WhatsApp','Nadie'],'¿Cómo contestaron?','Escríbelo junto a tus conclusiones.'),
ok('Ordena la ficha de unos datos.',['De dónde vienen','Qué significa cada columna','Quién falta','Para qué no sirven'],'Origen, contenido, límites.','Media página que salva a quien venga después.'),
el('Datos de 2019 para decidir algo en 2026.','Revisar qué cambió desde entonces',['Revisar qué cambió desde entonces','Usarlos igual'],'¿Pasó algo en 2020?','Todo dato tiene fecha de caducidad.'),
el('Licencia “no comercial” y tu empresa vende el producto.','No se puede usar ahí',['No se puede usar ahí','Nadie se va a enterar'],'¿Qué dice la licencia?','Búscala antes de enamorarte de los datos.')])

lec('Las cosas injustas que se heredan',[
T('Un modelo aprende del pasado. Si antes contrataban casi puros hombres, aprenderá que “bueno” se parece a hombre. No por malo: por obediente.',graf=ba(['hombres','mujeres'],[68,41],'Recomendados para entrevista (%)')),
Y('Primero se mide por grupo. El total esconde.','import pandas as pd\ndf = pd.DataFrame({"g": ["h"] * 4 + ["m"] * 4, "pasa": [1, 1, 1, 0, 1, 0, 0, 0]})\nprint("total", df["pasa"].mean())\nprint(df.groupby("g")["pasa"].mean())')],[
el('Quitas la columna “género” y el modelo sigue prefiriendo hombres.','Otras columnas lo delatan',['Otras columnas lo delatan','Ya no puede discriminar'],'¿“Capitana del equipo femenil”?','Se llaman variables sustitutas, o proxies.'),
nu('Aprueban 60 de 100 hombres y 30 de 100 mujeres. ¿Qué parte de la tasa de ellos es la de ellas?',.5,'.3/.6','30% entre 60%.','Menos de 0.8 suele tomarse como señal de alerta.'),
py(w,'Muestra la tasa de aprobados por grupo con groupby.','print(df.groupby("grupo")["ok"].mean())','groupby("grupo")["ok"].mean()','El primer paso de cualquier revisión.',**F('grupo,ok\na,1\na,1\nb,0\nb,1\n','grupo,ok\na,0\nb,1\n')),
el('Hay diferencia entre grupos. ¿Ya es discriminación?','Es una señal: hay que entender por qué',['Es una señal: hay que entender por qué','Siempre','Nunca'],'¿Qué la causa?','A veces es el modelo; a veces, el mundo que lo entrenó.'),
el('“El algoritmo es neutral: son matemáticas.”','Aprendió de decisiones de personas',['Aprendió de decisiones de personas','Cierto'],'¿De dónde vienen los ejemplos?','Un espejo no es neutral: refleja.'),
el('¿Quién debería estar en la mesa al diseñarlo?','Personas de los grupos que afecta',['Personas de los grupos que afecta','Solo ingenieros'],'¿Quién nota lo que tú no?','Nada sobre nosotras sin nosotras.')])

lec('Gráficas honestas',[
T('Se puede mentir sin escribir un solo dato falso: un eje cortado, un periodo elegido a conveniencia, un promedio que esconde.',graf=[ba(['A','B'],[50,52],'Con el eje desde cero'),ba(['A','B'],[50,52],'Con el eje desde 49',desde=49)]),
T('La regla: si tu lectora conociera todo lo que sabes, ¿sacaría la misma conclusión?')],[
el('“¡B casi triplica a A!” dice la segunda gráfica.','El eje cortado exagera',['El eje cortado exagera','Es cierto'],'50 contra 52.','Es 4% más.'),
el('El anuncio muestra ventas de noviembre y diciembre: “creciendo como nunca”.','Faltan los otros meses',['Faltan los otros meses','Impresionante'],'¿Qué pasa siempre en diciembre?','Elegir las cerezas más rojas.'),
el('Tu resultado no salió como quería tu jefa.','Decirlo como salió',['Decirlo como salió','Buscar otra prueba que sí'],'¿Quién decidirá con esto?','Tu firma vale lo que vale tu honestidad.'),
nu('Probaste 20 ideas al azar con 5% de falsa alarma. ¿Cuántas “funcionarían” por pura suerte?',1,'20*.05','20 por 0.05.','Si presentas solo esa, engañas. Di que probaste 20.'),
el('“9 de cada 10 lo recomiendan.” ¿Qué preguntas?','¿A cuántos y a quiénes les preguntaron?',['¿A cuántos y a quiénes les preguntaron?','¿Dónde lo compro?'],'¿Eran 10 empleados?','La letra chiquita es la gráfica de verdad.'),
el('Descubres un error tuyo en un informe ya entregado.','Corregirlo y avisar',['Corregirlo y avisar','Esperar a que alguien lo note'],'¿Qué decisión depende de eso?','Duele un día. Lo otro duele años.')])

lec('Ciudades que miran',[
T('Cámaras con reconocimiento facial, placas leídas, teléfonos que dicen dónde duermes. Cada pieza parece útil; juntas cuentan tu vida entera.',tb=tb(['con tu ubicación se sabe','porque'],[['dónde vives','duermes ahí'],['si estás enferma','vas al hospital los martes'],['en qué crees','a dónde vas los domingos']],'Lo que dice un mapa')),
T('No todo es malo: los datos de movilidad ayudaron a planear hospitales. La pregunta es quién los tiene, para qué, y quién lo vigila.')],[
el('Una cámara falla más con rostros de piel oscura. La usa la policía.','Personas inocentes detenidas por error',['Personas inocentes detenidas por error','Solo es un detalle técnico'],'¿Quién paga el error?','Ha pasado, con nombre y apellido.'),
nu('Un sistema con 99% de aciertos revisa a 1,000,000 de personas en el metro. Si se equivoca en 1%, ¿cuántas falsas alarmas hay más o menos?',10000,'1e6*.01','1% de un millón.','Para encontrar quizá a 10 buscados.'),
el('“Si no debo nada, no temo nada.”','Todos tenemos algo que cuidar',['Todos tenemos algo que cuidar','Correcto'],'¿Publicarías tu historial de búsquedas?','La privacidad no es esconder: es elegir.'),
el('Una alcaldía quiere datos para mejorar rutas de camión.','Totales por zona y hora, sin personas',['Totales por zona y hora, sin personas','El recorrido de cada teléfono'],'¿Necesita saber quién?','Se puede ayudar sin vigilar.'),
el('Tu escuela propone cámaras que midan la atención por la cara.','Preguntar si funciona, a quién daña y si hay otra forma',['Preguntar si funciona, a quién daña y si hay otra forma','Instalarlas'],'¿Concentrarse tiene una sola cara?','Las expresiones no son iguales en todas las personas.'),
py(w,'Resume sin señalar a nadie: muestra cuántas personas hay por zona con Counter.','print(Counter(zona for quién, zona in d))','Counter(zona for ...)','La misma utilidad, sin nombres.',**S('from collections import Counter\nd = [("Eva", "Centro"), ("Raúl", "Norte"), ("Luz", "Centro")]','from collections import Counter\nd = [("Eva", "Sur")]'))])

lec('El feed te conoce',[
T('Lo que ves en redes lo elige un modelo que aprendió una meta: que no te vayas. Y resulta que el enojo retiene más que la calma.',graf=ba(['noticia tranquila','noticia que enoja'],[12,41],'Veces compartida')),
T('No hay un villano detrás: hay una métrica mal elegida. Lo que mides es lo que obtienes.')],[
el('Un modelo optimiza “minutos en la app”. ¿Qué aprende?','A engancharte, aunque te haga mal',['A engancharte, aunque te haga mal','A hacerte feliz'],'¿Se mide tu bienestar?','Elige métricas pensando en la persona completa.'),
el('¿Qué métrica cuidaría mejor a la gente?','“¿Valió la pena tu tiempo hoy?”',['“¿Valió la pena tu tiempo hoy?”','Clics'],'¿Cuál es el fin y cuál el medio?','Más difícil de medir y mucho más importante.'),
el('Solo ves opiniones como la tuya.','Una burbuja: buscar otras fuentes',['Una burbuja: buscar otras fuentes','Tengo razón en todo'],'¿Quién eligió lo que ves?','Sigue a alguien que piense distinto y sea amable.'),
el('Una app para niños premia volver 30 días seguidos.','Cuidado: puede volverse una presión',['Cuidado: puede volverse una presión','Excelente idea'],'¿Es para aprender o para enganchar?','Por eso en Kueri puedes descansar sin castigo.'),
el('Un video indignante, sin fuente, de alguien que no te cae bien.','Verificar antes de compartir',['Verificar antes de compartir','Compartir ya'],'Te cae como anillo al dedo...','Justo cuando más ganas te da es cuando más conviene revisar.'),
el('¿Qué puedes hacer hoy en tus redes?','Quitar avisos y limpiar a quién sigo',['Quitar avisos y limpiar a quién sigo','Nada'],'Diez minutos.','Tú también puedes entrenar al algoritmo.')])

lec('Falsos muy reales',[
T('Voces clonadas con unos segundos de audio, videos de cosas que nunca pasaron. Ya no basta con “lo vi con mis ojos”.',tb=tb(['señal','qué hago'],[['prisa y dinero','cuelgo y llamo yo'],['solo existe en una cuenta','busco otra fuente'],['me enoja mucho','respiro antes de compartir']],'Antes de creer')),
T('En familia sirve una palabra secreta: si “tu hija” llama llorando desde otro número, pregúntala.')],[
el('Te llama tu hermano con su voz: “necesito $8,000 ya”.','Colgar y llamarlo a su número',['Colgar y llamarlo a su número','Transferir'],'¿Y si no es él?','La voz ya no es prueba.'),
el('Alguien pide que hagas un video falso “de broma” de una compañera.','No: puede destruirle la vida',['No: puede destruirle la vida','Es solo un juego'],'¿Quién lo vería?','Y en muchos lugares es delito.'),
el('Una foto de una catástrofe, con sombras raras.','Buscarla en medios confiables',['Buscarla en medios confiables','Compartirla por si acaso'],'Búsqueda inversa de imágenes.','“Por si acaso” es como viajan las mentiras.'),
el('Tu empresa usa una voz generada en su contestador.','Decirlo al inicio',['Decirlo al inicio','Ocultarlo'],'¿Qué merece saber quien llama?','La gente no se molesta con la máquina: se molesta con el engaño.'),
el('Como todo puede ser falso, un político dice que el video real “es IA”.','El otro riesgo: negar lo verdadero',['El otro riesgo: negar lo verdadero','Tiene razón'],'¿Quién gana con la duda?','Por eso importan las fuentes y los originales.'),
ok('Ordena qué haces con un video sospechoso.',['No compartirlo','Buscar quién lo publicó primero','Ver si otros medios lo confirman','Decidir'],'Primero, no hacer daño.','Dos minutos.')])

lec('Decir que no',[
T('Un día te pedirán algo que no está bien. Ayuda tener lista la respuesta: di qué te preocupa, a quién daña y ofrece otra forma.',tb=tb(['te piden','puedes decir'],[['“bájale a esos números”','“puedo explicar por qué bajaron”'],['“saca la lista de quién está enfermo”','“te doy el total por área”'],['“cópiate la base al irte”','“no es mía”']],'Otra forma')),
T('Pídelo por escrito, busca a alguien de confianza y guarda lo que dijiste. Casi siempre, al preguntar en voz alta, la mala idea se cae sola.')],[
el('Te piden borrar de un informe a la tienda con más accidentes.','Negarme y explicar el riesgo',['Negarme y explicar el riesgo','Borrarla'],'¿Quién se lastima?','Un dato escondido no evita el siguiente accidente.'),
el('No estás segura de si algo está mal.','Preguntarle a alguien que no gane nada con ello',['Preguntarle a alguien que no gane nada con ello','Hacerlo y ya'],'¿Quién te dirá la verdad?','La duda ya es información.'),
el('“Si no lo haces tú, lo hará otro.”','Eso no lo vuelve correcto',['Eso no lo vuelve correcto','Tiene razón'],'¿Tu nombre dónde queda?','Muchos cambios empezaron con una persona que no quiso.'),
el('Dijiste que no, y tu jefe insiste sin razones.','Subirlo a otra área y dejarlo por escrito',['Subirlo a otra área y dejarlo por escrito','Ceder'],'Legal, cumplimiento, recursos humanos.','Muchas empresas tienen una línea anónima.'),
ok('Ordena una conversación difícil.',['Entender qué quieren lograr','Decir qué me preocupa','Proponer otra forma','Dejar por escrito lo acordado'],'Primero escucha.','La mayoría no quiere hacer daño: quiere resolver algo.'),
el('¿Qué te llevas al cambiar de trabajo?','Lo que aprendí, nunca los datos',['Lo que aprendí, nunca los datos','Una copia por si acaso'],'¿De quién son?','Tu reputación viaja contigo toda la vida.')])

lec('La farmacia del barrio',[],[
el('La farmacia quiere una tarjeta de puntos. ¿Qué dato NO pides?','Enfermedades',['Enfermedades','Un correo o teléfono'],'¿Lo necesitas para dar puntos?','Y ojo: las compras ya lo cuentan solas.'),
py(w,'Prepara lo que verá análisis: muestra d con solo "cp" y "total".','print({k: d[k] for k in ["cp", "total"]})','{k: d[k] for k in [...]}','Suficiente para saber dónde venden más.',**S('d = {"nombre": "Eva", "medicina": "X", "cp": "68000", "total": 210}','d = {"nombre": "Luz", "medicina": "Y", "cp": "97000", "total": 50}')),
ma('Toca la columna que jamás debe salir en un reporte por WhatsApp.',H([['tienda','total','paciente'],['Centro','9,400','E. Ruiz'],['Norte','7,100','L. Paz']],'hoy'),'C1','¿Cuál señala a alguien?','Totales sí; personas no.'),
el('Un laboratorio ofrece comprar la lista de quién toma antidepresivos.','No',['No','Sí, si paga bien'],'¿Para qué dieron ese dato?','Dato sensible, otro uso, sin permiso: tres veces no.'),
el('Una clienta pide que borren su historial.','Atenderla: es su derecho',['Atenderla: es su derecho','Decirle que no se puede'],'La C de ARCO.','Y contarle qué hay que conservar por ley, y por qué.'),
nu('Ofertas aprobadas: 48 de 80 en la zona rica y 12 de 60 en la popular. ¿Cuántos puntos porcentuales de diferencia hay?',40,'48/80*100-12/60*100','60% y 20%.','Señal de alerta: hay que ver qué usa el modelo.'),
el('La dueña quiere presumir: “crecimos 200%”, de 1 a 3 sucursales.','Decir “pasamos de 1 a 3 sucursales”',['Decir “pasamos de 1 a 3 sucursales”','200% suena mejor'],'¿Qué entendería la clienta?','Más claro y también da gusto.'),
ok('Ordena el lanzamiento de la tarjeta.',['Decidir qué datos hacen falta','Escribir un aviso claro','Pedir permiso con casilla vacía','Dar acceso solo a quien lo necesita','Borrar lo que ya no sirve'],'Primero, lo mínimo.','¡Muy bien! Cuidas datos como cuidarías a tu gente.')])
L[-1]['id']='eti-b-jefe'
assert len(L)==15,len(L)
fin('etica-basico.json')
