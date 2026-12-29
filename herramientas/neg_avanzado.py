"""Datos y negocio, avanzado: contar, decidir y convencer. 15 lecciones."""
import lim_ayuda as LA
from lim_ayuda import *
from mat_ayuda import fu
PRE[0]='neg-a-'
TEC=['df','["','"]','[',']','(',')','.sum()','.mean()','.sort_values(','.round(','print(','=','/','*','**','-','+','.','"','for','in','range(',':','def','return','if','np.','0','1','2','100']
def F(a,b=None,mas='',ini=IP): return dict(antes=ini+'df = pd.read_csv("datos.csv")'+mas,archivos={'datos.csv':a},**(dict(otros={'datos.csv':b}) if b else {}))

lec('Una sola idea',[
T('Si la gente recordara una frase de tu presentación, ¿cuál sería? Escríbela antes de abrir las diapositivas. Todo lo que no la apoye, sale.',tb=tb(['tema','idea'],[['ventas del trimestre','perdemos clientes en la primera semana'],['análisis de envíos','cobrar el envío nos cuesta 1 de cada 4 ventas']],'Un tema no es una idea')),
T('Una idea se puede discutir: tiene sujeto, verbo y consecuencia. “Análisis de retención” es el título de una carpeta.')],[
el('¿Cuál es una idea?','Abrir los domingos nos daría 9% más',['Abrir los domingos nos daría 9% más','Reporte de horarios','Datos de agosto'],'¿Con cuál alguien puede estar en desacuerdo?','Si nadie puede discutirla, no dice nada.'),
el('Tienes 12 hallazgos. ¿Cuántos presentas?','Los 3 que apoyan la decisión',['Los 3 que apoyan la decisión','Los 12','Ninguno'],'¿Cuántos recuerdas de la última junta?','Los demás van en un anexo.'),
el('Trabajaste dos semanas en una gráfica que no apoya la idea. ¿Qué haces?','La quito',['La quito','La dejo, costó mucho','La pongo al principio'],'Al público no le importa cuánto costó.','Difícil, y por eso casi nadie lo hace.'),
ok('Arma la idea.',['Perdemos 38 de cada 100 clientes','porque la fila es larga;','otra caja en hora pico','nos daría $3,600 al mes'],'Problema, causa, acción, resultado.','Una sola frase y ya se puede decidir.'),
el('Prueba: se lo cuentas a un amigo en 20 segundos y pregunta “¿y entonces?”. ¿Qué falta?','La consecuencia',['La consecuencia','Más datos','Más tiempo'],'¿Qué debería hacer alguien con eso?','“¿Y entonces?” es la mejor pregunta para corregir un análisis.'),
el('¿Qué escribes primero?','La frase final',['La frase final','El fondo de las diapositivas','El anexo'],'Empieza por el destino.','Luego construyes el camino hasta ahí.')])

lec('La conclusión va primero',[
T('En la escuela te enseñaron a contar todo el camino y al final el resultado. En el trabajo es al revés: conclusión, razones y, si preguntan, los detalles.',tb=tb(['nivel','ejemplo'],[['conclusión','cerremos la tienda del centro'],['razón 1','pierde $40,000 al mes'],['razón 2','la renta sube en marzo'],['razón 3','sus clientes comprarían en la del norte']],'Una pirámide')),
T('Así, si te interrumpen a los dos minutos, ya dijiste lo importante. Y quien está de acuerdo no tiene que oír el resto.')],[
ok('Ordena el correo.',['Propongo cerrar la tienda del centro','Pierde $40,000 al mes','La renta sube 15% en marzo','Adjunto el detalle'],'Primero lo que quieres.','Tres renglones y un anexo.'),
el('¿Cuántas razones conviene dar?','Tres',['Tres','Once','Ninguna'],'¿Cuántas caben en la cabeza?','La razón número siete debilita a las tres primeras.'),
el('Tu primera lámina se llama “Metodología”. ¿Qué piensa la directora?','¿Y qué encontraste?',['¿Y qué encontraste?','Qué interesante','Quiero más'],'¿Qué vino a oír?','La metodología va al final, lista por si preguntan.'),
el('Razones: “vende poco”, “tiene pocas ventas”, “la renta sube”. ¿Qué falla?','Dos dicen lo mismo',['Dos dicen lo mismo','Son muchas','Nada'],'Léelas otra vez.','Cada razón debe ser distinta y entre todas deben cubrir el caso.'),
el('La noticia es mala y va a doler. ¿Cambia el orden?','No, pero la digo con cuidado y con una salida',['No, pero la digo con cuidado y con una salida','La escondo al final','No la digo'],'¿Qué pasa si se enteran en la lámina 30?','Claridad y tacto no se pelean.'),
el('Te preguntan “¿cómo lo sabes?”. ¿Qué haces?','Bajo un nivel en la pirámide',['Bajo un nivel en la pirámide','Repito la conclusión','Empiezo desde el principio'],'Razones, luego datos.','La pirámide se recorre según lo que pidan.')])

lec('Títulos que trabajan',[
T('El título de una gráfica debe decir lo que se ve, no lo que es. Quien solo lea los títulos debe entender toda la historia.',graf=ba(['sin envío gratis','con envío gratis'],[2.6,3.5],'El envío gratis nos da un tercio más de compras',u='%',res=1)),
T('“Conversión por tipo de envío” obliga al lector a trabajar. “El envío gratis nos da un tercio más de compras” ya hizo el trabajo.')],[
el('Mejor título para una línea que baja desde marzo:','Perdemos clientes desde que subió el precio',['Perdemos clientes desde que subió el precio','Clientes por mes','Gráfica 4'],'¿Cuál te dice qué pensar?','Descripción contra mensaje.'),
el('El título dice “las ventas se dispararon” y la línea subió 2%. ¿Qué pasa?','Pierdes la confianza de todos',['Pierdes la confianza de todos','Nada','Se ve mejor'],'¿Le creerías la siguiente?','El título promete y la gráfica cumple.'),
ok('Los títulos cuentan la historia. Ordénalos.',['Las ventas cayeron 18% en junio','La caída viene solo de celulares','El botón de pago no se ve en pantallas chicas','Arreglarlo recupera $26,000 al mes'],'Qué, dónde, por qué, qué hacer.','Lee solo los títulos: ¿se entiende? Entonces está bien.'),
nu('De 2.6% a 3.5%. ¿Qué porcentaje subió, redondeado al entero?',35,'round((3.5-2.6)/2.6*100)','0.9 entre 2.6.','Un tercio, como dice el título.',u='%'),
el('¿Qué resaltas con color?','Solo lo que prueba el título',['Solo lo que prueba el título','Todo','Nada'],'¿Dónde debe caer la mirada?','Lo demás, en gris claro.'),
el('Tu gráfica necesita tres párrafos de explicación. ¿Qué haces?','La parto en dos más simples',['La parto en dos más simples','Escribo más chico','Agrego un cuarto párrafo'],'Una gráfica, un mensaje.','Si hay que explicarla, no está terminada.')])

lec('Contarlo como historia',[
T('Situación: lo que todos saben. Complicación: lo que cambió. Pregunta: qué hacemos. Respuesta: tu propuesta. Funciona porque así pensamos.',tb=tb(['parte','ejemplo'],[['situación','vendemos sobre todo en tiendas'],['complicación','4 de cada 10 ya buscan en línea'],['pregunta','¿abrimos tienda en línea?'],['respuesta','sí, empezando con 50 productos']],'Cuatro frases')),
T('Y ponle cara: “Doña Rosa pidió tres veces lo mismo y tres veces no había”. Un ejemplo real se recuerda; un promedio se olvida.')],[
ok('Ordena la historia.',['Entregamos en 2 días desde 2019','Desde mayo la competencia entrega en 1','¿Vale la pena igualarlos?','Sí, en las tres ciudades con más pedidos'],'Situación, complicación, pregunta, respuesta.','Doce segundos y ya tienes su atención.'),
el('Empiezas con algo que tu público no cree. ¿Qué pasa?','Discuten eso y nunca llegas a tu punto',['Discuten eso y nunca llegas a tu punto','Se interesan más','Nada'],'La situación debe ser algo en lo que todos asienten.','Primero un sí, luego la complicación.'),
el('¿Para qué sirve el caso de Doña Rosa?','Para que el número se sienta',['Para que el número se sienta','Para probar el problema','Para llenar tiempo'],'Un caso no prueba nada solo.','Dato y ejemplo, siempre juntos.'),
el('Encuentras un caso dramático que no representa al resto. ¿Lo usas?','No, sería engañar',['No, sería engañar','Sí, impacta más'],'¿Qué creerá la gente que es normal?','El ejemplo debe parecerse a lo típico.'),
el('¿Qué parte se te olvida más si vienes de hacer el análisis?','La complicación: por qué importa ahora',['La complicación: por qué importa ahora','Los decimales','El método'],'Tú ya sabes por qué. Ellos no.','Sin tensión no hay historia.'),
el('Tienes 3 minutos y no 20. ¿Qué dices?','Lo mismo, solo con las cuatro frases',['Lo mismo, solo con las cuatro frases','Hablo más rápido','Solo los datos'],'La estructura aguanta cualquier tamaño.','Quien puede decirlo corto es quien lo entendió.')])

lec('¿A quién le hablas?',[
T('El mismo hallazgo se cuenta distinto. A la directora le importa el dinero y el riesgo. Al equipo de ventas, qué hacer el lunes. A sistemas, qué construir.',tb=tb(['persona','quiere saber'],[['directora','¿cuánto y qué puede salir mal?'],['ventas','¿qué le digo al cliente?'],['sistemas','¿qué exactamente, para cuándo?'],['finanzas','¿de dónde sale ese número?']],'Una noticia, cuatro charlas')),
T('Averigua antes qué le preocupa y qué ya cree. Mejor aún: platícalo con la persona clave un día antes. Que en la junta no haya sorpresas.')],[
el('A la directora le dices “el modelo usa boosting con 300 árboles”. ¿Qué entiende?','Que no le hablas a ella',['Que no le hablas a ella','Que es buenísimo','Todo'],'¿Le ayuda a decidir?','Dilo como lo dirías en una comida.'),
el('“p = 0.03.” ¿Cómo se lo dices a ventas?','Es poco probable que sea casualidad',['Es poco probable que sea casualidad','p menor a 0.05','Hay 97% de que sea verdad'],'¿Qué significa sin símbolos?','Y ojo: la tercera opción es falsa. Lo viste en Estadística.'),
el('Sabes que finanzas dudará de un número. ¿Qué haces?','Lo reviso con ellos antes de la junta',['Lo reviso con ellos antes de la junta','Lo escondo','Espero que no pregunten'],'¿Prefieres un aliado o una emboscada?','Quien ayudó a construirlo lo defiende.'),
el('Hay diez personas y una decide. ¿Para quién preparas?','Para quien decide',['Para quien decide','Para el que más habla','Para todos igual'],'¿De quién necesitas el sí?','A los demás les respondes, pero la historia va para una.'),
el('Tu público lee el documento sin ti. ¿Qué cambia?','Cada lámina debe explicarse sola',['Cada lámina debe explicarse sola','Menos texto','Nada'],'¿Quién contará lo que falta?','Presentar y mandar son dos documentos distintos.'),
ok('Ordena tu preparación.',['¿Quién decide?','¿Qué le preocupa?','¿Qué quiero que haga al terminar?','Escribir la frase principal'],'Primero la persona.','Diez minutos pensando en ella valen más que tres horas de diseño.')])

lec('Recomendar es dar opciones',[
T('No llegues con un problema ni con una sola salida. Lleva dos o tres opciones, sus pros y contras, y di cuál elegirías tú.',tb=tb(['opción','cuesta','deja al año','riesgo'],[['no hacer nada','$0','−$120,000','seguro'],['arreglar la app','$80,000','$310,000','bajo'],['hacerla de nuevo','$900,000','$420,000','alto']],'Tres caminos')),
T('“No hacer nada” siempre es una opción, y también cuesta. Ponla en la tabla.')],[
el('Según la tabla, ¿cuál recomiendas?','Arreglar la app',['Arreglar la app','Hacerla de nuevo','No hacer nada'],'Compara lo que deja con lo que cuesta.','Rehacerla deja más, pero cuesta 11 veces más y puede fallar.'),
nu('Arreglar cuesta $80,000 y deja $310,000. ¿Cuánto queda el primer año?',230000,'310000-80000','Resta.','Rehacerla dejaría −$480,000 el primer año.',u='$'),
el('Solo presentas la opción que te gusta. ¿Qué te dirán?','¿Qué más consideraste?',['¿Qué más consideraste?','Perfecto','Nada'],'Una sola opción huele a que ya decidiste.','Dos alternativas reales muestran que pensaste.'),
el('Pones dos opciones absurdas para que gane la tuya. ¿Qué tal?','Se nota y pierdes confianza',['Se nota y pierdes confianza','Buena táctica'],'¿Alguien serio elegiría esas?','Las opciones deben ser de verdad.'),
el('“Ustedes decidan, yo solo traje los datos.” ¿Qué falta?','Tu recomendación',['Tu recomendación','Más datos','Otra junta'],'Tú eres quien más ha visto el problema.','Opinar con argumentos es parte del trabajo.'),
ok('Ordena la recomendación.',['Recomiendo arreglar la app','Deja $230,000 el primer año','La otra opción es rehacerla, más cara y riesgosa','Necesito dos personas por seis semanas'],'Qué, cuánto, contra qué, qué pides.','Termina siempre con lo que necesitas de ellos.')])

VP='año,flujo\n0,-100000\n1,40000\n2,50000\n3,60000\n';VP2='año,flujo\n0,-10\n1,5\n2,7\n'
lec('¿Vale la pena invertir?',[
T('Un peso hoy vale más que uno en tres años: podrías invertirlo. Por eso el dinero del futuro se descuenta antes de sumarlo. Eso es el valor presente.',graf=ba(['hoy','en 1 año','en 2','en 3','en 5'],[100,89,80,71,57],'Lo que valen hoy $100 del futuro, al 12%')),
Y('Se divide entre (1 + tasa) elevado al año.','flujos = [-100000, 40000, 50000, 60000]\nvpn = sum(f / 1.12 ** a for a, f in enumerate(flujos))\nprint(round(vpn))')],[
nu('Inviertes $50,000 y te deja $80,000 en total. ¿Cuál es el retorno sobre la inversión?',60,'(80000-50000)/50000*100','Lo ganado entre lo invertido.','En inglés, ROI.',u='%'),
nu('Con tasa de 10%, ¿cuánto valen hoy $12,100 que llegan en 2 años?',10000,'12100/1.1**2','Entre 1.1 dos veces.','Quien te los debe hoy te debe 10,000.',u='$'),
py(w,'Crea vp como flujo entre 1.12 elevado a año y muestra la suma, redondeada.','df["vp"] = df["flujo"] / 1.12 ** df["año"]\nprint(round(df["vp"].sum()))','df["flujo"] / 1.12 ** df["año"]','Positivo: el proyecto gana más que el 12%.',**F(VP,VP2)),
el('Proyecto A: 200% de retorno sobre $1,000. B: 40% sobre $1,000,000. ¿Cuál deja más dinero?','B',['B','A'],'2,000 contra 400,000.','El porcentaje no paga la nómina.'),
nu('Inviertes $120,000 y deja $15,000 al mes. ¿En cuántos meses se paga solo?',8,'120000/15000','Divide.','Se llama periodo de recuperación. Lo primero que preguntan.'),
el('El proyecto ya gastó $2 millones y no funciona. “No podemos parar ahora.” ¿Qué dices?','Lo gastado ya se fue: solo cuenta lo que viene',['Lo gastado ya se fue: solo cuenta lo que viene','Hay que terminarlo','Hay que gastar más rápido'],'¿Regresan los 2 millones si sigues?','Costo hundido. La trampa más cara de los negocios.')])

lec('Decidir sin saber',[
T('Valor esperado: cada resultado por su probabilidad, y todo sumado. No te dice qué pasará; te dice qué conviene si decides así muchas veces.',tb=tb(['resultado','probabilidad','gana','aporta'],[['éxito','30%','$500,000','$150,000'],['regular','50%','$50,000','$25,000'],['fracaso','20%','−$300,000','−$60,000'],['','','','$115,000']],'Lanzar un producto')),
Y('Una simulación muestra algo que el promedio esconde: qué tan seguido pierdes.','import numpy as np\nr = np.random.default_rng(0)\nx = r.choice([500, 50, -300], size=10000, p=[0.3, 0.5, 0.2])\nprint(x.mean().round(), (x < 0).mean().round(2))')],[
nu('60% de ganar $10,000 y 40% de perder $5,000. ¿Cuál es el valor esperado?',4000,'.6*10000-.4*5000','6,000 menos 2,000.','Jugado cien veces, conviene.',u='$'),
el('Valor esperado positivo, pero si sale mal quiebras. ¿Lo haces?','No: quebrar no te deja volver a jugar',['No: quebrar no te deja volver a jugar','Sí, el promedio es positivo'],'El promedio supone que puedes repetir.','Por eso existen los seguros.'),
py(w,'p son probabilidades y g ganancias. Muestra el valor esperado.','print((p * g).sum())','(p * g).sum()','Un producto punto, otra vez.',antes='import numpy as np\np = np.array([0.5, 0.25, 0.25])\ng = np.array([100, 40, -60])',otro='import numpy as np\np = np.array([0.5, 0.5])\ng = np.array([10, -4])'),
nu('Un estudio de mercado cuesta $20,000 y evitaría un fracaso de $300,000 que pasa 20% de las veces. Si siempre lo detecta, ¿cuánto te deja en promedio el estudio?',40000,'.2*300000-20000','60,000 menos lo que cuesta.','La información también tiene precio.',u='$'),
el('Decidiste bien y salió mal. ¿Fue mala decisión?','No necesariamente, también hay suerte',['No necesariamente, también hay suerte','Sí','Siempre'],'¿Con lo que sabías, lo volverías a hacer?','Juzga la decisión por el proceso y no solo por el resultado.'),
el('Una decisión es fácil de deshacer y otra no. ¿A cuál le dedicas más análisis?','A la que no se puede deshacer',['A la que no se puede deshacer','A la fácil','A las dos igual'],'Si puedes regresar, prueba y ya.','Puertas de una vía y puertas de dos vías.')])

lec('¿Qué supuesto manda?',[
T('Tu plan tiene diez supuestos y no todos importan. Mueve cada uno 10% arriba y abajo y mira cuánto cambia la ganancia. La gráfica que sale parece un tornado.',graf=ba(['precio','costo','clientes','renta','luz'],[48,31,22,9,1],'Cuánto se mueve la ganancia, en miles')),
Y('Un ciclo cambia un supuesto a la vez.','base = {"precio": 60, "costo": 25, "piezas": 1000, "fijos": 20000}\ndef gana(d):\n    return (d["precio"] - d["costo"]) * d["piezas"] - d["fijos"]\nprint("base", gana(base))\nfor k in base:\n    d = dict(base)\n    d[k] = d[k] * 1.1\n    print(k, round(gana(d) - gana(base)))')],[
to('Toca el supuesto que más debes investigar.',0,'precio',ba(['precio','costo','clientes','renta','luz'],[48,31,22,9,1],'Cuánto se mueve la ganancia, en miles'),'La barra más alta.','Una hora ahí vale más que diez en la luz.'),
nu('Precio 60, costo 25, 1,000 piezas. Si el precio sube 10% y vendes lo mismo, ¿cuánto más ganas?',6000,'6*1000','6 pesos por pieza.','Y si bajan las piezas 10%, pierdes 3,500.',u='$'),
py(b,'Encuentra el precio mínimo para no perder.','for p in range(20, 100):\n    if (p - 25) * 1000 - 20000 >= 0:\n        print(p)\n        break','Prueba precios de menor a mayor y para en el primero.','¿Qué tendría que pasar para que esto falle? Buena pregunta.',bl=['        break','        print(p)','    if (p - 25) * 1000 - 20000 >= 0:','for p in range(20, 100):'],lin=True),
el('“Con estos supuestos ganamos $2 millones.” ¿Qué preguntas?','¿Cuál tendría que fallar para perder?',['¿Cuál tendría que fallar para perder?','¿Quién lo hizo?','¿Está en Excel?'],'¿Qué tan cerca está ese punto?','Si basta con fallar por 5%, es frágil.'),
el('El supuesto que más manda es también el que menos conoces. ¿Qué haces?','Una prueba chica para medirlo antes',['Una prueba chica para medirlo antes','Lo dejo en silencio','Uso el que más me gusta'],'¿Qué información vale más?','Véndele a 50 personas antes de comprar 5,000 piezas.'),
el('Mueves un supuesto a la vez. ¿Qué te pierdes?','Los que se mueven juntos',['Los que se mueven juntos','Nada','Los más pequeños'],'Si sube el dólar, ¿qué más sube?','Para eso están los escenarios.')])

lec('Un correo que se contesta',[
T('Asunto con lo que necesitas. Primera línea con la conclusión. Luego tres puntos. Al final, qué, quién y para cuándo. Cabe en la pantalla de un teléfono.',tb=tb(['parte','ejemplo'],[['asunto','Decidir hoy: envío gratis desde $400'],['conclusión','Propongo activarlo el lunes'],['razones','+9% de ganancia en la prueba'],['petición','¿Me confirmas antes de las 5?']],'Un buen correo')),
T('Si alguien tiene que bajar para saber qué quieres, no lo hará.')],[
el('¿Cuál asunto se abre primero?','Necesito tu visto bueno: cambio de precio',['Necesito tu visto bueno: cambio de precio','Hola','RE: RE: FW: datos'],'¿Cuál dice qué esperas?','El asunto es el título de tu gráfica.'),
ok('Ordena el correo.',['Propongo activar el envío gratis el lunes','En la prueba subió 9% la ganancia','El riesgo es bajo: se apaga en un minuto','¿Me confirmas antes de las 5?'],'Conclusión, razón, riesgo, petición.','Se contesta con un “sí”.'),
el('“¿Qué opinas?” ¿Qué respuesta tendrás?','Ninguna, o una muy vaga',['Ninguna, o una muy vaga','Una decisión'],'Es difícil contestar algo tan abierto.','“¿Va A o B?” se contesta en el elevador.'),
el('Mandaste un número equivocado a 40 personas. ¿Qué haces?','Aviso de inmediato con el correcto',['Aviso de inmediato con el correcto','Espero a que alguien note','Borro el correo'],'¿Quién va a decidir con ese número?','Corregir rápido da más confianza que no fallar nunca.'),
el('Tu mensaje lleva cinco preguntas distintas. ¿Qué pasa?','Contestan una y olvidan cuatro',['Contestan una y olvidan cuatro','Contestan todas'],'¿Te ha pasado?','Numéralas o manda la más importante.'),
el('¿Adjuntas el archivo de 40 hojas?','Pongo la tabla clave en el correo y la liga',['Pongo la tabla clave en el correo y la liga','Sí, y nada más','No menciono los datos'],'¿Quién abre 40 hojas en el teléfono?','Lo esencial a la vista y lo demás a un toque.')])

lec('Cuando te preguntan difícil',[
T('“No sé” es una gran respuesta si le sigue “te digo mañana antes de las 12”. Inventar un número te persigue por años.',tb=tb(['pregunta','respuesta'],[['¿estás seguro?','90%, y esto me haría cambiar de opinión'],['¿y por qué no usaste X?','lo probé, da casi lo mismo'],['¿esto incluye devoluciones?','no sé, lo confirmo hoy']],'Tres clásicas')),
T('Prepara las cinco preguntas más incómodas antes de entrar. Casi siempre son: ¿de dónde sale?, ¿comparado con qué?, ¿cuánto cuesta?, ¿qué puede fallar? y ¿qué quieres que haga?')],[
el('Te preguntan un dato que no tienes. ¿Qué dices?','No lo tengo, te lo mando hoy',['No lo tengo, te lo mando hoy','Como 15%, creo','Esa pregunta no importa'],'¿Y si usan tu “creo”?','Y luego cúmplelo.'),
el('Alguien dice: “en mi experiencia no es así”. ¿Qué haces?','Le pregunto qué ha visto y lo comparo',['Le pregunto qué ha visto y lo comparo','Le digo que está mal','Cambio mi conclusión'],'Quizá sabe algo que tus datos no.','La experiencia da hipótesis muy buenas.'),
el('Tu conclusión cambia si quitas un solo cliente. ¿Lo dices?','Sí, y muestro los dos resultados',['Sí, y muestro los dos resultados','No, me complica','Solo si preguntan'],'¿Qué pasa si lo descubren después?','Decir tus debilidades primero te hace creíble.'),
el('Te piden “acomodar” un número para que se vea mejor. ¿Qué haces?','Ofrezco contarlo bien, sin cambiarlo',['Ofrezco contarlo bien, sin cambiarlo','Lo acomodo','Renuncio en ese momento'],'¿De quién será la firma?','Se puede resaltar lo bueno. No se puede inventar.'),
el('La junta se desvía a un detalle. ¿Qué dices?','Lo vemos aparte; ¿decidimos lo principal?',['Lo vemos aparte; ¿decidimos lo principal?','Seguimos con el detalle','Nada'],'¿Para qué era la junta?','Regresa a tu frase.'),
ok('Ordena una buena respuesta.',['Repetir la pregunta en corto','Contestar en una frase','Dar un dato que la apoye','Preguntar si eso resuelve la duda'],'Primero que se sienta oído.','Y luego silencio: no te sigas de largo.')])

PR='idea,impacto,esfuerzo\notra caja,8,2\napp nueva,9,9\ncambiar logo,2,4\ncorreo a dormidos,6,1\npuntos,7,5\n';PR2='idea,impacto,esfuerzo\na,1,5\nb,10,2\n'
lec('¿Qué hago primero?',[
T('Siempre hay más ideas que tiempo. Ponlas en un plano: impacto hacia arriba y esfuerzo hacia la derecha. Empieza por arriba a la izquierda.',graf=dict(t='zona',d=[[2,8,0],[9,9,1],[4,2,2],[1,6,0],[5,7,1]],x=[0,10],y=[0,10],cl=['hazlo ya','plan a futuro','olvídalo'],f='(y>5)?(x<4.5?0:1):2',ex='esfuerzo',ey='impacto',n0='Cinco ideas')),
Y('También puedes dividir: impacto entre esfuerzo.','import pandas as pd\ndf = pd.read_csv("ideas.csv")\ndf["puntos"] = df["impacto"] / df["esfuerzo"]\nprint(df.sort_values("puntos", ascending=False))',archivos={'ideas.csv':PR})],[
el('Mucho impacto y poco esfuerzo. ¿Cuándo?','Esta semana',['Esta semana','El próximo año','Nunca'],'¿Qué esperas?','Victorias rápidas: dan confianza para lo grande.'),
py(w,'Crea puntos como impacto entre esfuerzo y muestra el nombre de la mejor idea.','df["puntos"] = df["impacto"] / df["esfuerzo"]\nprint(df.sort_values("puntos", ascending=False)["idea"].iloc[0])','Ordena de mayor a menor y toma iloc[0].','Un correo a los clientes dormidos.',**F(PR,PR2)),
el('Dices que sí a todo. ¿Qué pasa?','Todo se retrasa',['Todo se retrasa','Quedas muy bien'],'¿Cuántas cosas puedes terminar a la vez?','Diez cosas a la mitad valen cero.'),
el('Tu jefa te pide algo urgente y ya tienes tres pendientes. ¿Qué dices?','¿Cuál de estas tres muevo?',['¿Cuál de estas tres muevo?','No puedo','Sí, claro'],'Muestra lo que cuesta.','Que ella elija con la lista enfrente.'),
el('Una idea tiene impacto enorme, pero solo si se cumplen cuatro cosas. ¿Qué haces?','Bajo su puntaje por la confianza',['Bajo su puntaje por la confianza','La pongo primero','La borro'],'¿Qué tan seguro estás?','Impacto × confianza / esfuerzo.'),
nu('Impacto 8, confianza 50% y esfuerzo 2. ¿Cuántos puntos tiene?',2,'8*.5/2','Multiplica y divide.','Con confianza de 100% tendría 4. Una prueba barata puede subirla.')])

lec('Que todos digan lo mismo',[
T('Ventas dice 1,200 clientes activos y marketing dice 3,400. Los dos tienen razón: cada uno llama “activo” a otra cosa. Se arregla con un diccionario de métricas.',tb=tb(['campo','ejemplo'],[['nombre','cliente activo'],['definición','compró en los últimos 30 días'],['no incluye','devoluciones ni empleados'],['fuente','tabla ventas'],['dueño','equipo de datos']],'Ficha de una métrica')),
T('Y que se calcule en un solo lugar: una vista de SQL o una función. Si cada quien la escribe, habrá tantas versiones como personas.')],[
el('¿Cuál definición no deja dudas?','Compró al menos una vez en los últimos 30 días',['Compró al menos una vez en los últimos 30 días','Usa seguido la tienda','Es buen cliente'],'¿Con cuál dos personas contarían lo mismo?','Verbo, cantidad y periodo.'),
py(w,'Escribe la función activo(días) que devuelve True si días es 30 o menos. Muestra activo(12) y activo(31).','def activo(días):\n    return días <= 30\nprint(activo(12), activo(31))','return días <= 30','Una sola definición, usada por todos.'),
el('Cambias la definición de “activo” de 30 a 60 días. ¿Qué haces con el historial?','Lo recalculo y aviso',['Lo recalculo y aviso','Nada','Lo borro'],'¿Qué parecerá en la gráfica?','Un brinco falso que alguien celebrará.'),
el('“Ingresos” ¿incluye el IVA?','Depende: tiene que decirlo la ficha',['Depende: tiene que decirlo la ficha','Sí, siempre','No, nunca'],'¿Cuántas veces has visto esa pelea?','16% de diferencia, y muchas juntas.'),
el('¿Quién es el “dueño” de una métrica?','Quien responde cuando algo no cuadra',['Quien responde cuando algo no cuadra','Quien la inventó','El director'],'¿A quién le preguntas?','Sin dueño, nadie la cuida.'),
ok('Ordena cómo resolver el 1,200 contra 3,400.',['Pedir la definición de cada quien','Encontrar en qué se diferencian','Acordar una sola','Escribirla y ponerla en un solo lugar'],'Primero escucha las dos.','Media hora que termina con años de discusiones.')])

lec('La entrevista de caso',[
T('“Las ventas de una cadena de cines bajaron 15%. ¿Qué harías?” No quieren la respuesta. Quieren ver cómo piensas en voz alta.',tb=tb(['paso','qué dices'],[['aclara','¿15% contra qué? ¿en todos los cines?'],['parte','ventas = gente × gasto'],['pide','¿bajó la gente o el gasto?'],['concluye','haría esto primero, porque...']],'Cuatro pasos')),
T('Ya tienes todas las piezas: el árbol de métricas, los segmentos, la estacionalidad, los experimentos y la pirámide para cerrar.')],[
el('¿Qué haces primero?','Aclarar la pregunta',['Aclarar la pregunta','Decir la solución','Pedir un café'],'¿15% contra el mes pasado o el año pasado?','Preguntar no es no saber: es lo que buscan.'),
el('Te dicen: “la gente bajó y el gasto por persona sigue igual”. ¿Qué sigue?','Ver en qué cines, días o películas',['Ver en qué cines, días o películas','Subir precios','Cerrar cines'],'Ya sabes la rama. Ahora el segmento.','Cada pregunta corta el problema.'),
nu('Un cine: 8 salas, 5 funciones, 150 asientos, 20% de ocupación. ¿Cuánta gente al día?',1200,'8*5*150*.2','6,000 asientos por 20%.','Fermi en acción.'),
nu('Cada persona deja $60 en boleto y $45 en dulcería. ¿Cuánto entra al día con 1,200 personas?',126000,'1200*105','105 por persona.','Pista: en dulcería el margen es altísimo.',u='$'),
el('Te atoras y hay silencio. ¿Qué haces?','Digo en voz alta lo que sé y lo que me falta',['Digo en voz alta lo que sé y lo que me falta','Me quedo callado','Invento'],'¿Cómo sabrán qué piensas?','Muchas veces te ayudan si ven por dónde vas.'),
ok('Ordena tu cierre.',['La caída es de gente, en cines del norte','Coincide con un cine nuevo cerca','Probaría precio menor entre semana en dos cines','Lo mediría 4 semanas contra dos iguales'],'Qué, por qué, qué harías, cómo lo sabrías.','Diagnóstico, prueba y medición. Contratado.')])

JF='tienda,ventas,renta,sueldos,margen\nCentro,220000,60000,48000,0.35\nNorte,410000,45000,52000,0.38\nSur,300000,38000,44000,0.33\n';JF2='tienda,ventas,renta,sueldos,margen\na,100,10,10,0.5\nb,200,90,30,0.5\n'
lec('Frente a la dirección',[],[
py(w,'Tres tiendas y una decisión. Crea gana como ventas × margen − renta − sueldos y muestra tienda y gana.','df["gana"] = df["ventas"] * df["margen"] - df["renta"] - df["sueldos"]\nprint(df[["tienda", "gana"]])','ventas * margen - renta - sueldos','Centro pierde $31,000 al mes.',**F(JF,JF2)),
nu('Si cierras Centro, 30% de sus $220,000 en ventas se iría a Norte, donde el margen es 38%. ¿Cuánto más ganaría Norte?',25080,'220000*.3*.38','66,000 por 0.38.','Cerrar no solo evita la pérdida.',u='$'),
nu('Evitas perder $31,000 y ganas $25,080 más al mes. Cerrar cuesta $224,320 una vez. ¿En cuántos meses se paga?',4,'224320/(31000+25080)','Entre 56,080.','Muy rápido.'),
el('¿Qué supuesto puede tirar tu propuesta?','Que 30% de los clientes se vaya a Norte',['Que 30% de los clientes se vaya a Norte','El color del local','El nombre de la calle'],'¿Cuál inventaste?','Aun si fuera 0%, conviene: solo tarda 7 meses.'),
el('¿Cuál es tu primera lámina?','Cerrar Centro nos deja $56,000 más al mes',['Cerrar Centro nos deja $56,000 más al mes','Metodología','Historia de la tienda'],'La conclusión primero.','Con dinero y con verbo.'),
el('Preguntan: “¿y los 6 empleados?”. ¿Qué respondes?','Hay lugar para 4 en Norte y Sur; propongo apoyo para los otros 2',['Hay lugar para 4 en Norte y Sur; propongo apoyo para los otros 2','No es tema de datos','Se van y ya'],'Los renglones de la tabla son personas.','Un buen analista llega con eso pensado.'),
el('La directora dice: “bájale a la renta en tu tabla, se ve muy fuerte”. ¿Qué haces?','Muestro qué pasaría si la negociamos, como otra opción',['Muestro qué pasaría si la negociamos, como otra opción','Cambio el número','Me enojo'],'¿Se puede contestar sin mentir?','Convertiste una mala petición en un buen escenario.'),
ok('Ordena tus cinco minutos.',['Propongo cerrar Centro en marzo','Deja $56,000 más al mes y se paga en 4','El riesgo es perder a sus clientes; lo medimos cada semana','El equipo se mueve a Norte y Sur','Necesito su visto bueno hoy'],'Qué, cuánto, riesgo, personas, petición.','Terminaste Datos y negocio. Ya no solo calculas: decides.')])
L[-1]['id']='neg-a-jefe'
assert len(L)==15,len(L)
fin('negocio-avanzado.json',TEC)
