"""Nube, básico: 20 lecciones."""
from ing_ayuda import *
PRE[0]='nub-b-'
BU='cubo = {"ventas/2026-01.csv": 120, "ventas/2026-02.csv": 95, "fotos/pan.jpg": 800}'

lec('La computadora de alguien más',[
T('La nube son edificios llenos de computadoras que se rentan por minuto, por internet. No es magia ni está en el cielo: está en Querétaro, en Virginia, en Fráncfort.',tb=tb(['antes','con la nube'],[['comprar un servidor: semanas','rentar uno: 1 minuto'],['pagas aunque no lo uses','pagas lo que usas'],['si se descompone, tú','si se descompone, ellos']],'¿Qué cambió?')),
T('Es como la luz de tu casa. Nadie tiene una planta eléctrica en el patio: te conectas, usas y pagas el recibo.')],[
el('¿Qué es la nube?','Computadoras que rentas por internet',['Computadoras que rentas por internet','Un programa','Un disco duro especial'],'¿Dónde corre tu programa?','En la computadora de alguien más.'),
el('Tu tienda vende 10 veces más el Buen Fin. ¿Qué ganas con la nube?','Rentar más máquinas solo esos días',['Rentar más máquinas solo esos días','Nada','Comprar 10 servidores'],'¿Qué haces con esos servidores en enero?','Crecer y encogerse: elasticidad.'),
nu('Un servidor propio cuesta $60,000. Rentar uno parecido, $2,000 al mes. ¿En cuántos meses gastas lo mismo?',30,'60000/2000','Divide.','Sin contar luz, espacio ni a quien lo cuida.'),
el('¿Cuándo sale mejor comprar?','Uso parejo, enorme y por muchos años',['Uso parejo, enorme y por muchos años','Un proyecto de prueba','Ventas que suben y bajan'],'¿Rentarías un departamento 40 años?','Hay empresas que regresan de la nube por eso.'),
el('Se va la luz en tu oficina. Tu base está en la nube. ¿Qué pasa con los clientes?','Siguen comprando',['Siguen comprando','Todo se detiene'],'¿Dónde está la base?','Esos edificios tienen plantas, baterías y varias líneas de internet.'),
ok('Ordena cómo se usa.',['Crear una cuenta','Elegir un servicio','Usarlo','Apagarlo cuando ya no hace falta'],'El último paso se olvida mucho.','Y es el que más dinero cuesta olvidar.')])

lec('Los tres grandes',[
T('Amazon, Microsoft y Google tienen casi lo mismo con distinto nombre. Aprende la idea una vez y sabrás usar las tres.',tb=tb(['para','Amazon (AWS)','Google (GCP)','Azure'],[['máquinas','EC2','Compute Engine','Virtual Machines'],['archivos','S3','Cloud Storage','Blob Storage'],['consultas','Redshift','BigQuery','Fabric'],['funciones','Lambda','Cloud Run','Functions']],'El mismo servicio, otro nombre')),
T('AWS es la más usada. Google brilla en datos. Azure manda donde todo es Microsoft. En una entrevista basta con conocer bien una.')],[
el('En AWS los archivos se guardan en...','S3',['S3','EC2','Lambda'],'La S es de storage.','El servicio más famoso de la nube.'),
el('¿Cuál es el equivalente de S3 en Google?','Cloud Storage',['Cloud Storage','BigQuery','Compute Engine'],'Guardar archivos.','Misma idea: cajones con archivos.'),
el('Una vacante pide Azure y tú sabes AWS. ¿Aplicas?','Sí, las ideas son las mismas',['Sí, las ideas son las mismas','No'],'¿Qué cambia?','Los nombres se aprenden en un par de semanas.'),
ma('Toca el servicio de Google para consultar muchísimos datos.',H([['para','AWS','Google'],['máquinas','EC2','Compute Engine'],['archivos','S3','Cloud Storage'],['consultas','Redshift','BigQuery']],'Nombres'),'C4','Renglón consultas, columna Google.','El favorito de los analistas.'),
py(w,'mapa traduce nombres. Muestra cómo se llama "S3" en Google.','print(mapa["S3"])','mapa["S3"]','Tu diccionario de bolsillo.',**S('mapa = {"EC2": "Compute Engine", "S3": "Cloud Storage", "Lambda": "Cloud Run"}','mapa = {"S3": "GCS"}')),
el('Eliges nube para tu empresa. ¿Qué pesa más?','Lo que ya usan y lo que sabe el equipo',['Lo que ya usan y lo que sabe el equipo','El logo','La que tenga más servicios'],'¿Quién la va a usar?','Las tres hacen lo que el 95% necesita.')])

lec('¿Dónde está mi máquina?',[
T('Una región es una ciudad con varios edificios. Cada edificio, separado de los otros, es una zona. Si se inunda una zona, las demás siguen.',tb=tb(['palabra','ejemplo'],[['región','México (Querétaro)'],['zona','edificio A, edificio B, edificio C'],['varias zonas','sobrevives a un incendio'],['varias regiones','sobrevives a un huracán']],'Región y zona')),
T('Mientras más lejos, más tarda cada viaje. La luz también tiene límite de velocidad.',graf=ba(['Querétaro','Texas','Virginia','São Paulo','Tokio'],[12,28,55,130,145],'Milisegundos de ida y vuelta desde CDMX'))],[
el('Tus clientes están en México. ¿Qué región?','La más cercana a ellos',['La más cercana a ellos','Tokio','La de nombre más bonito'],'¿Cuánto viaja cada clic?','Y también revisa precio y leyes.'),
nu('Tu página hace 20 viajes al servidor, de 145 ms cada uno. ¿Cuántos segundos espera el cliente?',2.9,'20*145/1000','2,900 milisegundos.','Con 12 ms serían 0.24. Se siente muchísimo.'),
el('Dos copias en la misma zona. Se incendia el edificio.','Pierdes las dos',['Pierdes las dos','Queda una'],'¿Qué comparten?','En zonas distintas habría quedado una.'),
el('Una ley pide que los datos de salud no salgan del país. ¿Qué te limita?','La región que puedes elegir',['La región que puedes elegir','El lenguaje','Nada'],'¿Dónde se guardan físicamente?','Se llama residencia de datos.'),
el('Tu base está en Virginia y tu programa en Querétaro. Hace 1,000 consultas seguidas.','Lentísimo: ponlos juntos',['Lentísimo: ponlos juntos','Da igual'],'55 ms por mil.','55 segundos solo de viaje. Lo que habla mucho, vive cerca.'),
to('Toca la región que elegirías para clientes de la Ciudad de México.',0,'Querétaro',ba(['Querétaro','Texas','Virginia','São Paulo'],[12,28,55,130],'Milisegundos desde CDMX'),'La que tarda menos.','A veces Texas es más barata y 16 ms no se notan. Todo se negocia.')])

lec('¿Cuánto quieres cuidar?',[
T('Puedes rentar la cocina vacía, la cocina equipada o pedir la pizza. En la nube es igual: mientras más te dan hecho, menos controlas y menos trabajas.',tb=tb(['tipo','te dan','tú cuidas'],[['IaaS','máquina','sistema, programa, datos'],['PaaS','plataforma','programa y datos'],['SaaS','programa listo','tus datos']],'Tres niveles')),
T('Gmail es SaaS. Una base administrada es PaaS. Una máquina virtual es IaaS.')],[
el('Google Docs es...','SaaS',['SaaS','PaaS','IaaS'],'¿Instalaste algo?','Solo entras y lo usas.'),
el('Rentas una máquina vacía e instalas todo.','IaaS',['IaaS','PaaS','SaaS'],'Infraestructura.','Más control y más trabajo.'),
el('Subes tu programa y ellos ponen el servidor.','PaaS',['PaaS','SaaS','IaaS'],'Te dan la plataforma.','Te olvidas de actualizar el sistema.'),
el('Son dos personas en el equipo. ¿Qué prefieres?','Lo más hecho posible',['Lo más hecho posible','Cuidar 12 máquinas'],'¿Quién se levanta a las 3 am?','Su tiempo vale más que la renta.'),
el('Sale un parche de seguridad del sistema operativo. En IaaS, ¿quién lo instala?','Tú',['Tú','El proveedor'],'¿Quién cuida el sistema?','En PaaS lo hacen ellos.'),
ok('Ordena de más trabajo tuyo a menos.',['Servidor propio','Máquina virtual','Plataforma','Programa listo'],'¿Cuál tienes que limpiar tú?','Cada escalón te quita una preocupación y una libertad.')])

lec('Rentar una máquina',[
T('Una máquina virtual es una computadora entera que rentas por segundo. Eliges cuántos procesadores, cuánta memoria y qué sistema. Se cobra mientras está encendida, la uses o no.',tb=tb(['tamaño','procesadores','memoria','por hora'],[['chica','2','4 GB','$0.80'],['mediana','4','16 GB','$3.20'],['grande','16','64 GB','$12.80']],'Precios de ejemplo, en pesos')),
T('La mayoría renta de más “por si acaso”. Mira cuánto usas de verdad: si el procesador vive al 5%, baja un tamaño.')],[
nu('Una mediana de $3.20 la hora prendida todo un mes de 30 días. ¿Cuánto cuesta?',2304,'3.2*24*30','720 horas.','Si solo se usa de 9 a 6 de lunes a viernes, pagas de más el 75%.',u='$'),
nu('La misma, 9 horas al día, 20 días. ¿Cuánto?',576,'3.2*9*20','180 horas.','Apagarla sola de noche es una regla de un minuto.',u='$'),
el('Tu proceso usa 3 GB de memoria y un procesador al 20%.','La chica basta',['La chica basta','La grande, por si acaso'],'¿Qué necesita?','Se empieza chico y se crece con un clic.'),
el('Apagaste la máquina, pero la cuenta sigue con un cargo pequeño. ¿Qué es?','El disco, que sigue guardado',['El disco, que sigue guardado','Un error','La luz'],'¿Qué no se apaga?','Borrar no es lo mismo que apagar.'),
py(w,'Calcula el costo del mes: precio por hora × horas × días. Muéstralo con 2 decimales.','print(round(precio * horas * días, 2))','precio * horas * días','Tres números que siempre debes saber.',**S('precio, horas, días = 0.8, 24, 30','precio, horas, días = 12.8, 5, 10')),
el('Para entrar a tu máquina usas una llave en vez de contraseña. ¿Por qué?','Una llave no se adivina probando',['Una llave no se adivina probando','Es más bonita'],'¿Cuántos robots prueban contraseñas cada minuto?','Miles. Desde el minuto uno.')])

lec('Un cajón sin fondo',[
T('El almacenamiento de objetos guarda archivos en cubos, o buckets. Sin límite, muy barato y con copias en varias zonas. Cada archivo tiene una dirección, como s3://panaderia/ventas/2026-01.csv.',tb=tb(['parte','valor'],[['cubo','panaderia'],['clave','ventas/2026-01.csv'],['contenido','el archivo'],['datos extra','tipo, fecha, etiquetas']],'Un objeto')),
Y('Las carpetas no existen de verdad: son parte del nombre. Por eso se busca por prefijo.',BU+'\nfor clave, kb in cubo.items():\n    if clave.startswith("ventas/"):\n        print(clave, kb)')],[
py(w,'Muestra cuántos KB suman los objetos de cubo que empiezan con "ventas/".','print(sum(v for k, v in cubo.items() if k.startswith("ventas/")))','if k.startswith("ventas/")','Buscar por prefijo es rápido; buscar por el final, no.',**S(BU,'cubo = {"ventas/a": 1, "x": 5}')),
el('¿Qué NO conviene guardar en un cubo?','Una base que cambia mil veces por segundo',['Una base que cambia mil veces por segundo','Fotos','Respaldos'],'Cada cambio reescribe el objeto completo.','Los cubos son para archivos que se escriben una vez y se leen muchas.'),
el('Nombre del cubo: “datos”. Te dice que ya existe. ¿Por qué?','Los nombres son únicos en todo el mundo',['Los nombres son únicos en todo el mundo','Está mal escrito'],'¿Cuántas personas pensaron en “datos”?','Usa algo como miempresa-datos-mx.'),
nu('Guardar cuesta $0.40 por GB al mes. ¿Cuánto cuestan 500 GB?',200,'500*.4','Multiplica.','Menos que una pizza, con copias en tres edificios.',u='$'),
py(w,'Saca de la dirección el nombre del cubo: s3://cubo/clave. Parte con split("/") y muestra la parte 2.','print(d.split("/")[2])','d.split("/")[2]','Después de s3: y un vacío.',**S('d = "s3://panaderia/ventas/2026-01.csv"','d = "s3://otro/x.csv"')),
el('Un compañero borró el archivo del mes. ¿Qué te habría salvado?','Tener encendidas las versiones',['Tener encendidas las versiones','Una carpeta más','Nada'],'¿Se puede guardar la anterior?','Una casilla: cada cambio guarda la versión vieja.')])

lec('Subir y bajar con código',[
Y('En AWS se usa la librería boto3. Aquí hay un cubo de juguete con las mismas órdenes para que practiques.','class Cubo:\n    def __init__(self):\n        self.o = {}\n    def put_object(self, Key, Body):\n        self.o[Key] = Body\n    def get_object(self, Key):\n        return self.o[Key]\n    def list_objects(self, Prefix=""):\n        return [k for k in self.o if k.startswith(Prefix)]\n\ns3 = Cubo()\ns3.put_object(Key="ventas/enero.csv", Body="id,total\\n1,50")\nprint(s3.list_objects(Prefix="ventas/"))\nprint(s3.get_object(Key="ventas/enero.csv"))'),
T('Tus llaves de acceso nunca van en el código. La librería las busca sola en tu computadora o en el permiso de la máquina.')],[
py(w,'Sube "hola" con la clave "notas/a.txt" y muestra la lista de todo lo que hay.','s3.put_object(Key="notas/a.txt", Body="hola")\nprint(s3.list_objects())','s3.put_object(Key=..., Body=...)','Poner, tomar, listar: con eso haces casi todo.',**S('class Cubo:\n    def __init__(self):\n        self.o = {}\n    def put_object(self, Key, Body):\n        self.o[Key] = Body\n    def list_objects(self):\n        return list(self.o)\ns3 = Cubo()')),
py(b,'Sube un archivo por mes.','for mes in ["01", "02", "03"]:\n    clave = f"ventas/mes={mes}/datos.csv"\n    cubo[clave] = "..."\nprint(list(cubo)[-1])','Ciclo, nombre, guardar.','Los nombres con mes= sirven de partición.',**S('cubo = {}'),bl=['print(list(cubo)[-1])','    cubo[clave] = "..."','    clave = f"ventas/mes={mes}/datos.csv"','for mes in ["01", "02", "03"]:'],lin=True),
el('pd.read_csv("s3://panaderia/enero.csv"). ¿Funciona?','Sí, si tienes permiso y la librería instalada',['Sí, si tienes permiso y la librería instalada','No, nunca'],'pandas sabe hablar con cubos.','Ni siquiera necesitas bajar el archivo tú.'),
el('“AccessDenied.” ¿Qué revisas?','Mis permisos sobre ese cubo',['Mis permisos sobre ese cubo','El internet','El archivo'],'Acceso denegado.','El error más común de la nube, por mucho.'),
el('Subes 100 GB y a la mitad se corta. ¿Cómo se evita empezar de cero?','Subirlo en partes',['Subirlo en partes','Rezar'],'¿Qué se repite si falla una parte?','Las herramientas lo hacen solas con archivos grandes.'),
py(w,'¿Ya existe? Muestra si "ventas/enero.csv" está en cubo.','print("ventas/enero.csv" in cubo)','clave in cubo','Preguntar antes evita trabajo doble.',**S('cubo = {"ventas/enero.csv": "..."}','cubo = {}'))])

lec('Lo que casi no usas',[
T('No todo se consulta igual. Lo de ayer, a diario; lo de hace 3 años, casi nunca. Hay clases más baratas para guardar, pero cobran más por abrir y a veces tardan horas.',graf=ba(['frecuente','poco uso','archivo','profundo'],[.4,.22,.08,.02],'Pesos por GB al mes')),
T('Una regla de ciclo de vida lo mueve sola: a los 30 días a poco uso, a los 180 al archivo, a los 7 años se borra.')],[
el('Facturas que la ley pide guardar 5 años y nadie abre.','Archivo profundo',['Archivo profundo','Frecuente'],'¿Cuántas veces las leerás?','Veinte veces más barato.'),
nu('10,000 GB en frecuente a $0.40 contra archivo a $0.08. ¿Cuánto ahorras al mes?',3200,'10000*(.4-.08)','0.32 por GB.','Con una regla que se escribe una vez.',u='$'),
el('Pones en archivo el catálogo que se lee mil veces al día. ¿Qué pasa?','Pagas mucho más por leer',['Pagas mucho más por leer','Ahorras'],'Barato guardar, caro abrir.','La clase depende de cuánto se lee, no de cuánto pesa.'),
py(w,'Decide la clase según los días: menos de 30 "frecuente", menos de 180 "poco uso", y si no "archivo". Escribe clase(d) y muestra clase(10), clase(90) y clase(400).','def clase(d):\n    if d < 30:\n        return "frecuente"\n    if d < 180:\n        return "poco uso"\n    return "archivo"\nprint(clase(10), clase(90), clase(400))','Dos if y un return final.','Tu regla de ciclo de vida.'),
el('¿Qué es lo más barato de todo?','No guardar lo que no sirve',['No guardar lo que no sirve','Archivo profundo'],'¿Y si lo borras?','Pregunta primero, pero borra.'),
ok('Ordena la vida de un archivo.',['Se crea y se usa diario','Pasa a poco uso','Pasa al archivo','Se borra al cumplir el plazo'],'De caliente a frío.','Sin que nadie se acuerde de hacerlo.')])

lec('Que ellos cuiden la base',[
T('Una base administrada es la misma PostgreSQL de siempre, pero los respaldos, los parches y las copias los hace el proveedor. Pagas un poco más y duermes mucho mejor.',tb=tb(['tarea','tú solo','administrada'],[['instalar','tú','un clic'],['respaldos','tú','automáticos'],['si se cae','tú, a las 3 am','cambia sola a la copia'],['diseñar tablas','tú','tú']],'¿Quién hace qué?')),
T('Lo que nunca harán por ti: diseñar bien tus tablas y escribir buenas consultas.')],[
el('¿Qué sigue siendo tu trabajo en una base administrada?','Los índices y las consultas',['Los índices y las consultas','Los parches','Los respaldos'],'¿Quién conoce tus datos?','Una consulta mala es lenta en cualquier nube.'),
nu('Administrada: $3,000 al mes. Máquina propia: $1,400, más 6 horas de tu tiempo a $400 la hora. ¿Cuánto cuesta en realidad la propia?',3800,'1400+6*400','Tu tiempo también se paga.','Más cara, y además con desvelos.',u='$'),
el('Tu base recibe muchas lecturas de reportes. ¿Qué agregas?','Una copia solo para leer',['Una copia solo para leer','Más tablas','Otra app'],'¿Quién estorba a quién?','Se llama réplica de lectura.'),
el('Alguien borró una tabla a las 11:42. ¿Qué te ofrece la administrada?','Regresar la base a como estaba a las 11:41',['Regresar la base a como estaba a las 11:41','Una disculpa'],'Guarda cada cambio.','Restaurar a un momento exacto. Pruébalo antes de necesitarlo.'),
el('¿Dejas la base abierta a todo internet?','No, solo a la red de mi app',['No, solo a la red de mi app','Sí, con contraseña basta'],'¿Quién necesita entrar?','Los robots encuentran una base abierta en minutos.'),
el('Una app nueva con 50 usuarios. ¿Qué tamaño?','El más chico',['El más chico','El más grande'],'¿Se puede crecer después?','Con unos minutos de pausa. No pagues por usuarios que no existen.')])

lec('Preguntas gigantes sin servidor',[
T('BigQuery y sus primos son almacenes donde no ves ninguna máquina. Escribes SQL, ellos ponen mil computadoras por 4 segundos y te cobran por lo que leyó la consulta.',tb=tb(['consulta','lee'],[['SELECT * FROM ventas','todo: 2 TB'],['SELECT total FROM ventas','una columna: 40 GB'],['... WHERE mes = \'2026-03\'','una partición: 0.7 GB']],'Lo que cobran')),
T('Dato que sorprende: LIMIT 10 no abarata nada. Lee la tabla completa y te enseña diez.')],[
nu('Leer cuesta $100 por TB. SELECT * sobre 2 TB. ¿Cuánto cuesta?',200,'2*100','2 por 100.','Por una sola consulta. Imagina un tablero que la corre cada minuto.',u='$'),
nu('La misma pregunta leyendo 40 GB (1 TB = 1,000 GB). ¿Cuánto cuesta?',4,'40/1000*100','0.04 TB.','50 veces más barato por escribir el nombre de una columna.',u='$'),
el('SELECT * FROM ventas LIMIT 10. ¿Cuánto lee?','Toda la tabla',['Toda la tabla','10 filas'],'¿Cuándo aplica el LIMIT?','Para mirar unas filas usa la vista previa: es gratis.'),
el('¿Qué te dice la consulta antes de correrla?','Cuánto va a leer',['Cuánto va a leer','El resultado','Nada'],'Arriba a la derecha, en letra chiquita.','Acostúmbrate a verlo antes de presionar el botón.'),
py(w,'Calcula el costo: gb entre 1000, por 100. Muéstralo con 2 decimales.','print(round(gb / 1000 * 100, 2))','gb / 1000 * 100','Ya puedes ponerle precio a tus preguntas.',**S('gb = 750','gb = 12')),
ok('Ordena de más cara a más barata.',['SELECT * sin filtro','Todas las columnas de un mes','Dos columnas de un mes'],'¿Cuál lee más?','Columnas y particiones: las dos palancas.')])

lec('Código sin máquina',[
T('Una función en la nube duerme hasta que algo la despierta: llegó un archivo, dieron las 2, alguien tocó un botón. Corre unos segundos y vuelve a dormir. Solo pagas esos segundos.',tb=tb(['la despierta','hace'],[['llega un CSV al cubo','lo revisa y lo carga'],['cada lunes a las 8','manda el reporte'],['alguien pide un precio','lo calcula y contesta']],'Funciones')),
Y('Siempre tiene la misma forma: recibe un evento y regresa algo.','def al_llegar(evento, contexto=None):\n    clave = evento["archivo"]\n    if not clave.endswith(".csv"):\n        return "ignorado"\n    return f"cargando {clave}"\n\nprint(al_llegar({"archivo": "ventas.csv"}))\nprint(al_llegar({"archivo": "foto.jpg"}))')],[
py(w,'Escribe al_llegar(evento): si evento["kb"] es 0 regresa "vacío"; si no, "ok". Muestra el resultado con e.','def al_llegar(evento):\n    if evento["kb"] == 0:\n        return "vacío"\n    return "ok"\nprint(al_llegar(e))','if evento["kb"] == 0:','Un guardia que solo cobra cuando trabaja.',**S('e = {"archivo": "a.csv", "kb": 0}','e = {"archivo": "a.csv", "kb": 9}')),
el('¿Qué trabajo NO le queda a una función?','Un proceso de 3 horas',['Un proceso de 3 horas','Revisar un archivo','Contestar un precio'],'Tienen un límite de minutos.','Para eso, una máquina o un contenedor.'),
nu('Corre 100,000 veces al mes, 0.2 segundos cada una. ¿Cuántas horas trabajó? Con 2 decimales.',5.56,'round(100000*.2/3600,2)','20,000 segundos.','Una máquina encendida habría cobrado 720 horas.'),
el('La primera llamada tarda 2 segundos y las demás 50 ms. ¿Por qué?','La función estaba dormida',['La función estaba dormida','El internet'],'¿Qué tuvo que preparar?','Arranque en frío, o cold start.'),
el('La función se llama a sí misma por error: escribe un archivo que la vuelve a despertar.','Corre sin parar y llega una cuenta enorme',['Corre sin parar y llega una cuenta enorme','Se detiene sola'],'¿Quién la despierta?','Un clásico. Escribe en otro cubo y pon un tope.'),
el('Dos archivos llegan al mismo tiempo. ¿Qué pasa?','Corren dos copias a la vez',['Corren dos copias a la vez','Uno se pierde','Uno espera siempre'],'¿Hay una sola máquina?','Mil archivos, mil copias. Cuida que tu base lo aguante.')])

lec('¿Quién puede hacer qué?',[
T('IAM es la lista de quién puede hacer qué, y sobre cuál cosa. Regla de oro: a cada quien, lo mínimo para su trabajo.',tb=tb(['quién','puede','sobre'],[['analistas','leer','cubo listo'],['tubería','leer y escribir','cubo crudo'],['practicante','leer','tabla de prueba']],'Permisos')),
T('Los permisos se dan a grupos y a roles, no persona por persona. Y la cuenta raíz, la que creó todo, se guarda bajo llave: no se usa para el día a día.')],[
el('Un tablero necesita leer una tabla. ¿Qué permiso?','Leer esa tabla',['Leer esa tabla','Administrador','Leer y escribir todo'],'Lo mínimo.','Si alguien se roba esa llave, solo puede ver una tabla.'),
el('Le das administrador a todos “para avanzar rápido”. ¿Qué riesgo hay?','Cualquier error o robo lo destruye todo',['Cualquier error o robo lo destruye todo','Ninguno'],'¿Qué puede borrar un administrador?','Y quitarlo después cuesta diez veces más.'),
el('Una máquina necesita leer un cubo. ¿Cómo le das acceso?','Con un rol para la máquina',['Con un rol para la máquina','Pegando mi contraseña en el código'],'¿Quién es la que pide?','Los programas también tienen identidad.'),
el('Raúl deja la empresa hoy. ¿Qué haces hoy?','Quitarle el acceso',['Quitarle el acceso','El próximo mes'],'¿Cuántas puertas abre su cuenta?','Con grupos es un clic; permiso por permiso, una tarde.'),
el('¿Qué detiene casi todos los robos de cuenta?','Un segundo paso además de la contraseña',['Un segundo paso además de la contraseña','Una contraseña larga','Cambiarla cada semana'],'Algo que sabes y algo que tienes.','Actívalo hoy, también en tu correo.'),
ma('La tubería solo debe escribir en crudo. Toca el permiso que sobra.',H([['quién','leer','escribir','borrar'],['tubería','sí','sí','sí'],['analistas','sí','no','no']],'cubo crudo'),'D2','¿Necesita borrar?','Lo que sobra hoy es el problema de mañana.')])

PO='reglas = [\n    {"efecto": "permite", "acción": "leer", "sobre": "listo/"},\n    {"efecto": "permite", "acción": "escribir", "sobre": "crudo/"},\n    {"efecto": "niega", "acción": "leer", "sobre": "listo/nomina"}]'
lec('Permisos por escrito',[
Y('Una política es un texto con reglas: efecto, acción y sobre qué. Si nada lo permite, está prohibido. Y un “niega” siempre gana.',PO+'\ndef puede(acción, cosa):\n    r = [x["efecto"] for x in reglas if x["acción"] == acción and cosa.startswith(x["sobre"])]\n    return "permite" in r and "niega" not in r\n\nprint(puede("leer", "listo/ventas"))\nprint(puede("leer", "listo/nomina.csv"))\nprint(puede("borrar", "listo/ventas"))'),
T('Un asterisco quiere decir “todo”. Acción * sobre * es darle a alguien las llaves de la casa, del coche y de la caja fuerte.')],[
el('Ninguna regla habla de “borrar”. ¿Se puede borrar?','No',['No','Sí'],'Lo que no se permite...','Prohibido de fábrica.'),
el('Una regla permite y otra niega lo mismo. ¿Quién gana?','La que niega',['La que niega','La que permite','La primera'],'¿Cuál es más seguro?','Así puedes poner candados que nadie se brinca.'),
py(w,'puede ya existe. Muestra si se puede "escribir" en "crudo/enero.csv".','print(puede("escribir", "crudo/enero.csv"))','puede("escribir", "crudo/enero.csv")','La tubería hace su trabajo y nada más.',**S(PO+'\ndef puede(acción, cosa):\n    r = [x["efecto"] for x in reglas if x["acción"] == acción and cosa.startswith(x["sobre"])]\n    return "permite" in r and "niega" not in r')),
py(w,'Encuentra reglas peligrosas: muestra las que tengan "*" en sobre.','print([x for x in reglas if x["sobre"] == "*"])','if x["sobre"] == "*"','La primera revisión de cualquier auditoría.',**S('reglas = [{"acción": "leer", "sobre": "listo/"}, {"acción": "borrar", "sobre": "*"}]','reglas = [{"acción": "leer", "sobre": "a"}]')),
el('Acción: *, sobre: *. ¿Qué es?','Administrador total',['Administrador total','Solo lectura','Nada'],'Todo sobre todo.','Casi nadie debería tenerla de forma permanente.'),
el('Escribes la política y la guardas en Git. ¿Qué ganas?','Saber quién cambió un permiso y cuándo',['Saber quién cambió un permiso y cuándo','Nada'],'¿Qué te da el historial?','Permisos con revisión, como el código.')])

lec('La mitad es tuya',[
T('El proveedor cuida el edificio, la luz, los discos y la red. Tú cuidas lo que pones adentro: permisos, contraseñas y configuración. Casi todos los robos famosos fueron de la mitad del cliente.',tb=tb(['cuidan ellos','cuidas tú'],[['que nadie entre al edificio','que nadie adivine tu clave'],['que el disco no falle','que el cubo no sea público'],['que haya luz','que haya respaldo']],'Responsabilidad compartida')),
T('El error más repetido de la historia: un cubo público por descuido, con millones de datos de clientes a la vista.')],[
el('Dejaste el cubo público y robaron datos. ¿De quién fue la falla?','Mía',['Mía','Del proveedor'],'¿Quién lo configuró?','Hoy vienen cerrados de fábrica. Alguien los abre.'),
el('Se quemó un disco y se perdió una copia. ¿Quién lo arregla?','El proveedor',['El proveedor','Yo'],'¿De quién es el disco?','Ni te enteras: ya había otras dos copias.'),
el('¿Quién debe activar los respaldos de una máquina virtual?','Yo',['Yo','El proveedor, siempre'],'Es IaaS: tú cuidas lo de adentro.','No asumas. Revisa.'),
el('Encuentras un cubo público con fotos de credenciales. ¿Qué haces?','Aviso y pido que lo cierren ya',['Aviso y pido que lo cierren ya','Lo ignoro','Lo comparto'],'Cada minuto cuenta.','Si no es tuyo, tampoco lo descargues.'),
py(w,'Revisa la lista: muestra los nombres de los cubos que son públicos.','print([c["nombre"] for c in cubos if c["público"]])','if c["público"]','Un robot que corre esto cada hora vale oro.',**S('cubos = [{"nombre": "web", "público": True}, {"nombre": "clientes", "público": True}, {"nombre": "logs", "público": False}]','cubos = [{"nombre": "a", "público": False}]')),
el('¿Cuál de esos dos sí puede ser público?','web, con las imágenes de la página',['web, con las imágenes de la página','clientes'],'¿Qué ya ve todo el mundo?','Público a propósito, y separado de lo demás.')])

lec('Puertas y muros',[
T('Tu red en la nube es un terreno con barda. El muro de fuego decide qué puertas están abiertas y para quién. Cada puerta tiene un número: 443 para páginas, 22 para administrar, 5432 para PostgreSQL.',tb=tb(['puerta','¿para quién?'],[['443 (web)','todo el mundo'],['22 (administrar)','solo la oficina'],['5432 (base)','solo la app']],'Reglas')),
T('La base vive en una parte privada, sin dirección en internet. La app, en la entrada. Quien venga de afuera nunca toca la base.')],[
el('¿Qué puerta abres a todo internet?','443',['443','5432','22'],'¿Cuál usan tus clientes?','Las otras dos, jamás.'),
el('0.0.0.0/0 quiere decir...','Cualquier lugar del mundo',['Cualquier lugar del mundo','Nadie','Mi casa'],'Cero restricciones.','Si lo ves junto al 22 o al 5432, ciérralo.'),
el('La app no puede conectarse a la base: “connection timed out”. ¿Qué revisas?','La regla del muro entre las dos',['La regla del muro entre las dos','La contraseña'],'Ni siquiera contestó.','Contraseña mala contesta “no”. Un muro no contesta nada.'),
py(w,'Encuentra puertas peligrosas: reglas abiertas a "0.0.0.0/0" cuya puerta no sea 443. Muestra las puertas.','print([p for p, de in reglas if de == "0.0.0.0/0" and p != 443])','if de == "0.0.0.0/0" and p != 443','Ahí está el hoyo.',**S('reglas = [(443, "0.0.0.0/0"), (22, "0.0.0.0/0"), (5432, "10.0.0.0/16")]','reglas = [(443, "0.0.0.0/0")]')),
el('Un analista en su casa necesita consultar la base. ¿Cómo?','Entrando primero por una VPN',['Entrando primero por una VPN','Abriendo la base a internet'],'¿Cómo lo metes a la barda sin quitarla?','Un túnel privado.'),
ok('Ordena el viaje de un clic.',['Teléfono del cliente','Puerta 443','App','Base, en la red privada'],'De afuera hacia adentro.','Cada paso con su propio guardia.')])

lec('Leer el recibo',[
T('Casi todo se cobra por cuatro cosas: tiempo encendido, gigas guardados, gigas leídos y gigas que salen a internet. Entrar es gratis; salir, no.',tb=tb(['concepto','uso','precio','total'],[['máquina','720 h','$3.20','$2,304'],['cubo','500 GB','$0.40','$200'],['salida','100 GB','$1.80','$180'],['','','','$2,684']],'Un mes de ejemplo')),
Y('Simula antes de encender.','def mes(horas, gb, salida):\n    return round(horas * 3.2 + gb * 0.4 + salida * 1.8, 2)\n\nprint(mes(720, 500, 100))\nprint(mes(180, 500, 100))')],[
nu('En el recibo, ¿qué porcentaje es la máquina? Redondea al entero.',86,'round(2304/2684*100)','2,304 entre 2,684.','Ahí está el ahorro, no en el cubo.',u='%'),
py(w,'mes ya existe. Muestra cuánto ahorras si la máquina corre 180 horas en vez de 720, con 500 GB y 100 de salida.','print(round(mes(720, 500, 100) - mes(180, 500, 100), 2))','Resta las dos simulaciones.','Solo por apagarla de noche y en fin de semana.',**S('def mes(horas, gb, salida):\n    return horas * 3.2 + gb * 0.4 + salida * 1.8','def mes(horas, gb, salida):\n    return horas * 1 + gb * 0.1 + salida * 1')),
el('¿Qué movimiento de datos se cobra más caro?','Sacarlos a internet',['Sacarlos a internet','Meterlos','Moverlos en la misma zona'],'¿Qué les conviene a ellos?','Entrar es gratis para que entres. Salir, no.'),
el('Un disco que no está conectado a ninguna máquina.','Sigue costando: es un huérfano',['Sigue costando: es un huérfano','Es gratis'],'Nadie lo usa, pero ahí está.','Buscar huérfanos una vez al mes paga la comida del equipo.'),
el('Etiquetas cada recurso con proyecto y dueño. ¿Para qué?','Para saber quién gasta en qué',['Para saber quién gasta en qué','Por orden visual'],'¿A quién le preguntas por ese cargo?','Sin etiquetas, el recibo es un misterio de 400 renglones.'),
el('Una calculadora oficial dice $4,000 al mes. ¿Qué presupuestas?','$5,000, y lo reviso el primer mes',['$5,000, y lo reviso el primer mes','$4,000 exactos'],'¿Qué se te olvidó?','Siempre se olvida algo: copias, salida, pruebas.')])

lec('El susto que no te llega',[
T('Historias reales: una clave robada y $50,000 dólares en minería en un fin de semana. Una función en ciclo sin fin. Se evitan con tres cosas: presupuesto, alertas y límites.',graf=li(['1','5','10','15','20','25','30'],[1,5,10,16,55,140,260],'Gasto acumulado: algo pasó el día 16')),
Y('Una alarma mira el ritmo, no solo el total.','gasto = [100, 104, 98, 110, 102, 390]\nnormal = sum(gasto[:-1]) / len(gasto[:-1])\nif gasto[-1] > normal * 2:\n    print("ALERTA: hoy", gasto[-1], "y lo normal es", round(normal))')],[
nu('Presupuesto de $3,000 al mes y llevas $1,500 el día 10. A ese ritmo, ¿cuánto gastarás en 30 días?',4500,'1500/10*30','$150 diarios.','La alerta por pronóstico te avisa hoy, no el día 30.',u='$'),
py(w,'Muestra "ALERTA" si el gasto de hoy (el último de g) es más del doble del promedio de los anteriores; si no, "normal".','antes = g[:-1]\nprint("ALERTA" if g[-1] > 2 * sum(antes) / len(antes) else "normal")','g[:-1] son los anteriores.','Cuatro líneas que salvan empresas.',**S('g = [100, 104, 98, 390]','g = [100, 104, 98, 105]')),
el('Una alerta de presupuesto, ¿detiene el gasto?','No, solo avisa',['No, solo avisa','Sí, apaga todo'],'¿Quién apaga?','Para eso hay cuotas y límites. Pon los dos.'),
el('Se filtró tu clave un sábado. ¿Qué te habría limitado el daño?','Permisos mínimos y una cuota baja',['Permisos mínimos y una cuota baja','Una cuenta más grande'],'¿Qué podía hacer esa clave?','Una clave que solo lee un cubo no mina monedas.'),
el('Estás aprendiendo con tu tarjeta. ¿Qué haces el primer día?','Poner un presupuesto con alerta',['Poner un presupuesto con alerta','Encender la máquina más grande'],'Antes que nada.','Hay capas gratis, pero tienen letra chiquita.'),
ok('Llegó una cuenta de $80,000 por error. Ordena.',['Apagar lo que está gastando','Cambiar las claves','Buscar la causa','Escribir al proveedor'],'Primero cierra la llave.','Muchas veces perdonan la primera vez. Pregunta siempre.')])

lec('La nube desde la terminal',[
T('Todo lo que haces con clics se puede hacer escribiendo. En AWS es aws, en Google gcloud y en Azure az. Escrito, se repite igual y se guarda en Git.',tb=tb(['orden','hace'],[['aws s3 ls','lista tus cubos'],['aws s3 cp a.csv s3://pan/','sube un archivo'],['aws s3 sync carpeta s3://pan/','sube solo lo que cambió']],'Órdenes')),
T('Léelas de izquierda a derecha: programa, servicio, acción, sobre qué. Igual que en la terminal que ya conoces.')],[
el('¿Cuál lista el contenido de un cubo?','aws s3 ls s3://pan/',['aws s3 ls s3://pan/','aws s3 cp s3://pan/','aws ec2 ls'],'ls lista, como siempre.','Lo que aprendiste en Git y terminal sirve aquí.'),
el('cp copia todo cada vez y sync...','Solo lo que cambió',['Solo lo que cambió','Borra todo','Lo mismo'],'¿Cuál conviene cada noche?','Mil archivos y cambió uno: sync sube uno.'),
ok('Arma la orden: programa, servicio, acción, de dónde, a dónde.',['aws','s3','cp','enero.csv','s3://pan/ventas/'],'De lo general a lo particular.','aws s3 cp enero.csv s3://pan/ventas/'),
el('--dryrun al final de la orden.','Muestra qué haría, sin hacerlo',['Muestra qué haría, sin hacerlo','Lo hace más rápido'],'Ensayo en seco.','Úsalo siempre antes de borrar o sincronizar.'),
el('Hiciste 40 clics para crear algo y te piden otro igual. ¿Qué te faltó?','Escribirlo como órdenes o código',['Escribirlo como órdenes o código','Tomar fotos'],'¿Cómo se repite un clic?','En el siguiente nivel: infraestructura como código.'),
el('aws s3 rm s3://pan --recursive. ¿Qué hace?','Borra todo lo que hay en el cubo',['Borra todo lo que hay en el cubo','Lista todo'],'rm y recursive.','Dos segundos para escribirla y años para olvidarla.')])

lec('¿Qué uso para esto?',[
T('Casi cualquier proyecto de datos se arma con seis piezas. Antes de estudiar 200 servicios, domina estas.',tb=tb(['necesito','pieza'],[['guardar archivos','cubo'],['guardar operaciones','base administrada'],['analizar mucho','almacén'],['correr algo corto','función'],['correr algo largo','contenedor o máquina'],['que solo entre quien debe','IAM']],'Seis piezas')),
T('Elige siempre la más sencilla que resuelva el problema. Los diagramas con 30 cajas impresionan en una lámina y agotan en la vida real.')],[
el('Llega un PDF y hay que guardarlo 5 años.','Cubo',['Cubo','Almacén','Función'],'Es un archivo.','Con regla para pasarlo al archivo frío.'),
el('Cada vez que llegue, sacar el total y guardarlo.','Función',['Función','Máquina encendida todo el día'],'Corto y de vez en cuando.','La despierta el cubo.'),
el('Entrenar un modelo durante 6 horas.','Contenedor o máquina, y apagarla al terminar',['Contenedor o máquina, y apagarla al terminar','Función'],'¿Cuánto dura una función?','El final de la frase es lo importante.'),
el('La app registra ventas al momento.','Base administrada',['Base administrada','Cubo','Almacén'],'Operaciones chicas y seguras.','OLTP, ¿recuerdas?'),
el('“Ventas por producto de los últimos 6 años.”','Almacén',['Almacén','Función'],'Leer muchísimo.','BigQuery, Redshift, Snowflake.'),
ok('Ordena una tubería completa.',['El archivo cae en el cubo','Una función lo revisa','Se carga al almacén','El tablero lo muestra'],'¿Dónde empieza?','Cuatro piezas, cero máquinas que cuidar.')])

lec('La panadería se muda a la nube',[],[
el('Don Beto tiene todo en una computadora vieja bajo el mostrador. ¿Cuál es el primer riesgo?','Si se descompone, pierde todo',['Si se descompone, pierde todo','Es fea','Es lenta'],'¿Dónde está el respaldo?','El primer paso es una copia en un cubo, hoy mismo.'),
el('¿Qué región eliges para sus clientes de Mérida?','La de México',['La de México','Fráncfort','Tokio'],'Cerca y con las leyes del país.','Rápido y sin líos.'),
el('Los tickets del día llegan en CSV cada noche. ¿Qué pieza los carga?','Una función que despierta con cada archivo',['Una función que despierta con cada archivo','Una máquina siempre encendida'],'10 segundos al día.','Le costará menos de un peso al mes.'),
py(w,'Calcula su recibo: base $450, más gb por 0.40, más salida por 1.80. Muéstralo con 2 decimales.','print(round(450 + gb * 0.40 + salida * 1.80, 2))','450 + gb * 0.40 + salida * 1.80','Menos que lo que gastaba en reparar la computadora.',**S('gb, salida = 60, 10','gb, salida = 0, 5')),
ma('Toca el permiso que NO debería tener el cajero.',H([['quién','ver ventas','registrar venta','borrar tabla'],['cajero','sí','sí','sí'],['Don Beto','sí','sí','no']],'Permisos'),'D2','¿Qué necesita para trabajar?','Ni Don Beto lo tiene: eso solo por un proceso especial.'),
py(w,'La alarma de Don Beto: muestra los días (desde 1) en que el gasto pasó de 40.','print([i for i, g in enumerate(gasto, 1) if g > 40])','enumerate(gasto, 1)','Un mensaje a su teléfono y listo.',**S('gasto = [15, 16, 14, 88, 15]','gasto = [1, 2]')),
el('Un primo sugiere abrir la base a internet “para verla desde casa”.','Mejor un tablero con usuario y dos pasos',['Mejor un tablero con usuario y dos pasos','Buena idea'],'¿Quién más la vería?','Lo que quiere es ver ventas, no una base abierta.'),
ok('Ordena la mudanza.',['Respaldar lo que hay','Crear cuentas con permisos mínimos','Poner un presupuesto con alerta','Mover los datos','Apagar la computadora vieja'],'Primero protege.','Y la vieja se apaga un mes después, por si acaso.')])
L[-1]['id']='nub-b-jefe'
assert len(L)==20,len(L)
fin('nube-basico.json',TEC)
