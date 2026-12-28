from git_ayuda import *
CASA=['mkdir proyecto musica','cd proyecto','mkdir datos notas','echo "Mi primer proyecto" > leeme.txt','echo "producto,venta" > datos/ventas.csv','echo "cafe,120" >> datos/ventas.csv','echo "te,80" >> datos/ventas.csv','echo "Comprar pan" > notas/lista.txt','cd ..']
lec('¿Dónde estoy?',[
I('La terminal es una ventana donde escribes órdenes en lugar de tocar iconos. pwd te dice en qué carpeta estás.',q=q('pwd'),txt='Lo que ves antes del signo $ es tu carpeta. ~ es tu carpeta personal.'),
I('ls muestra lo que hay en la carpeta. Los nombres en azul son carpetas.',q=q('ls'))],[
co('Pregunta en qué carpeta estás.','pwd','Son tres letras: pwd.','Son las siglas de “muestra la carpeta de trabajo”, en inglés.',vi=0),
co('Muestra qué hay en esta carpeta.','ls','Dos letras: ls.','Viene de list, listar.',vi=0),
co('Mira lo que hay dentro de proyecto, sin entrar.','ls proyecto','ls y luego el nombre de la carpeta.','Casi todos los comandos son así: qué hacer y a quién.'),
co('Aquí hay un archivo escondido. Muéstralo todo con ls -a.','ls -a','La -a es de all, todo.','Los que empiezan con punto se esconden. Ahora sabes verlos.',pre=['touch .secreto carta.txt'],vi=0),
el('Escribes LS y dice command not found. ¿Por qué?','Las mayúsculas sí importan',['Las mayúsculas sí importan','La terminal está rota','Falta un punto'],'¿Cómo lo escribiste antes?','LS y ls son dos cosas distintas.'),
el('¿Qué significa ~ ?','Tu carpeta personal',['Tu carpeta personal','La carpeta anterior','Todo el disco'],'Es donde empiezas al abrir la terminal.','En Windows es C:/Users/tu-nombre. En Mac, /Users/tu-nombre.')],pre=CASA,te=['cd'])
lec('Moverte por las carpetas',[
I('cd te lleva a otra carpeta. cd .. te regresa a la de arriba.',q=q('cd proyecto','pwd','cd ..'),vi=1),
I('Una ruta es un camino. proyecto/datos significa: entra a proyecto y luego a datos.',q=q('cd proyecto/datos','ls'),vi=1)],[
co('Entra a la carpeta musica.','cd musica','cd y el nombre.','Mira cómo cambió lo que dice antes del $.'),
co('Estás en datos. Sube una carpeta.','cd ..','Dos puntos significan “la de arriba”.','Ahora estás en proyecto.',cwd='proyecto/datos'),
co('Ve directo a proyecto/notas, en un solo paso.','cd proyecto/notas','Escribe la ruta completa después de cd.','Un camino con dos paradas.'),
co('Estás muy adentro. Regresa a tu carpeta personal.','cd ~','cd ~ te lleva a casa desde cualquier lugar.','También sirve escribir solo cd.',cwd='proyecto/datos'),
co('Estás en datos. Ve a notas, que es su vecina.','cd ../notas','Sube con .. y luego baja a notas.','Sube y baja en el mismo camino.',cwd='proyecto/datos'),
el('¿Qué tecla completa el nombre por ti en una terminal de verdad?','Tab',['Tab','Esc','F5'],'Escribe pro y presiónala.','Escribes tres letras y ella pone el resto. Aquí también funciona si tienes teclado.')],pre=CASA,te=['ls','..','~'])
lec('Crear carpetas y archivos',[
I('mkdir crea carpetas y touch crea archivos vacíos. Puedes crear varios a la vez.',q=q('mkdir tareas','touch lunes.txt martes.txt'),vi=1),
I('No uses espacios en los nombres: la terminal cree que son dos cosas. Escribe mis-notas en lugar de mis notas.',q=q('mkdir mis notas'),vi=1)],[
co('Crea una carpeta llamada datos.','mkdir datos','mkdir y el nombre.','Crear carpetas nunca fue tan rápido.'),
co('Crea dos archivos vacíos: ideas.txt y gastos.txt.','touch ideas.txt gastos.txt','touch y los dos nombres, separados por un espacio.','Dos de un tiro.'),
co('Crea la carpeta datos y, dentro de ella, la carpeta limpios. Usa -p para hacerlo en un paso.','mkdir -p datos/limpios','mkdir -p y la ruta completa.','Sin -p marca error, porque datos no existe todavía.'),
co('Arma un proyecto: crea la carpeta tienda, entra y crea leeme.txt.',['mkdir tienda','cd tienda','touch leeme.txt'],'Tres comandos: mkdir, cd y touch.','Así empieza todo proyecto.'),
co('Crea una carpeta que se llame “fotos 2026”, con espacio. Ponla entre comillas.','mkdir "fotos 2026"','Las comillas la vuelven un solo nombre.','Funciona, pero un guion es más cómodo: fotos-2026.'),
el('¿Cuál es el mejor nombre para un archivo de datos?','ventas-2026-01.csv',['ventas-2026-01.csv','Ventas Enero (final) .csv','x.csv'],'Sin espacios, sin acentos y que diga qué es.','Y con el año primero se ordenan solos.')],te=['mkdir','touch','cd','ls'])
CP=['mkdir copias','echo "Hola" > carta.txt','echo "viejo" > borrador.txt']
lec('Copiar, mover y borrar',[
I('cp copia y mv mueve. Los dos reciben primero de dónde y luego a dónde. mv también sirve para cambiar el nombre.',q=q('cp carta.txt copias','mv borrador.txt final.txt'),pre=CP,vi=1),
I('rm borra para siempre. No hay papelera. Lee dos veces antes de presionar Enter.',q=q('rm borrador.txt'),pre=CP,vi=1)],[
co('Haz una copia de carta.txt que se llame respaldo.txt.','cp carta.txt respaldo.txt','cp, el original y el nombre nuevo.','El original sigue igual.',pre=CP),
co('Mueve borrador.txt a la carpeta copias.','mv borrador.txt copias','mv, el archivo y la carpeta.','Ya no está aquí, está allá.',pre=CP),
co('Cambia el nombre de borrador.txt a final.txt.','mv borrador.txt final.txt','No hay comando para renombrar: usa mv.','Mover con otro nombre es renombrar.',pre=CP),
co('Borra borrador.txt.','rm borrador.txt','rm y el nombre exacto.','Para siempre.',pre=CP),
co('Copia toda la carpeta copias con el nombre respaldo. Las carpetas necesitan -r.','cp -r copias respaldo','cp -r, el original y el nuevo.','La -r es de recursivo: con todo lo que tiene dentro.',pre=CP+['cp carta.txt copias']),
el('¿Qué hace rm -r carpeta?','La borra con todo lo de adentro',['La borra con todo lo de adentro','La manda a la papelera','La restaura'],'-r incluye todo.','Es el comando que más cuidado necesita. Primero haz ls para ver qué borrarás.')],te=['cp','mv','rm','-r'])
VE=['echo "fecha,producto,venta" > ventas.csv']+[f'echo "{x}" >> ventas.csv' for x in ['01-05,cafe,120','01-06,te,80','01-07,pan,45','01-08,cafe,150','01-09,te,95','01-10,pan,60']]+['echo "Reporte de enero" > leeme.txt']
lec('Leer archivos',[
I('cat muestra un archivo completo. Si es largo, head muestra el principio y tail el final.',q=q('cat leeme.txt','head -n 3 ventas.csv')),
I('wc -l cuenta las líneas. Es la forma más rápida de saber cuántas filas tiene un archivo.',q=q('wc -l ventas.csv'))],[
co('Muestra completo leeme.txt.','cat leeme.txt','cat y el nombre.','Leer sin abrir ningún programa.'),
co('Muestra solo las 3 primeras líneas de ventas.csv.','head -n 3 ventas.csv','head -n 3 y el archivo.','Como el head de pandas.'),
co('Muestra las 2 últimas líneas de ventas.csv.','tail -n 2 ventas.csv','Igual que head, pero con tail.','Muy útil para ver lo más reciente.'),
co('¿Cuántas líneas tiene ventas.csv?','wc -l ventas.csv','wc -l y el archivo.','Siete, contando los títulos.'),
nu('wc -l dice 1001 en un CSV con títulos. ¿Cuántas filas de datos hay?',1000,'1001-1','La primera línea son los títulos.','Siempre resta el encabezado.'),
el('Tienes un archivo de 5 millones de líneas. ¿Qué usas para darle un vistazo?','head',['head','cat','rm'],'cat lo mostraría todo.','head termina al instante, sin importar el tamaño.')],pre=VE,te=['cat','head','tail','wc','-n','-l'])
lec('Escribir desde la terminal',[
I('echo repite lo que le digas. Con > lo guardas en un archivo.',q=q('echo "Comprar pan"','echo "Comprar pan" > lista.txt','cat lista.txt')),
I('Cuidado: > borra lo que había. Para agregar al final se usa >>, con dos.',q=q('echo "pan" > lista.txt','echo "leche" >> lista.txt','cat lista.txt'))],[
co('Guarda la palabra hola en saludo.txt.','echo "hola" > saludo.txt','echo, el texto, > y el archivo.','Creaste un archivo con contenido.'),
co('Agrega leche al final de lista.txt, sin borrar lo demás.','echo "leche" >> lista.txt','Con dos signos: >>','Uno reemplaza, dos agregan.',pre=['echo "pan" > lista.txt','echo "huevo" >> lista.txt']),
co('Crea datos.csv con dos líneas: nombre,edad y luego ana,21.',['echo "nombre,edad" > datos.csv','echo "ana,21" >> datos.csv'],'La primera con > y la segunda con >>.','Tu primer CSV hecho a mano.'),
co('Guarda la lista de archivos de esta carpeta en indice.txt.','ls > indice.txt','El > sirve con cualquier comando.','Lo que salía en pantalla ahora está en un archivo.',pre=['touch a.csv b.csv'],usa='ls'),
el('lista.txt tiene 50 líneas. Escribes echo "x" > lista.txt. ¿Qué queda?','Solo x',['Solo x','51 líneas','50 líneas'],'Es un solo signo.','Se perdieron las 50. Por eso existe Git, que ya casi llega.'),
co('Abre nota.txt con nano, escribe la palabra lunes y guarda.','nano nota.txt','Escribe nano nota.txt. Se abrirá un editor.','nano es un editor dentro de la terminal. Para salir en la real: Ctrl+X.',edita={'nota.txt':'lunes\n'},te=['nano'])],te=['echo','>','>>','cat'])
RG=['echo "09:01 entra ana" > registro.txt']+[f'echo "{x}" >> registro.txt' for x in ['09:05 error de red','09:10 entra leo','09:12 sale ana','09:20 error de disco','09:31 entra ana','09:40 Error de red']]+['mkdir notas','echo "llamar a ana" > notas/lunes.txt','echo "pagar luz" > notas/martes.txt']
lec('Buscar con grep',[
I('grep busca una palabra y muestra solo las líneas que la tienen.',q=q('grep ana registro.txt')),
I('Tres opciones muy usadas: -i ignora mayúsculas, -c cuenta y -v muestra las que NO la tienen.',q=q('grep -c ana registro.txt'))],[
co('Muestra las líneas de registro.txt que tienen la palabra entra.','grep entra registro.txt','grep, la palabra y el archivo.','De siete líneas, tres.'),
co('¿Cuántas líneas dicen ana?','grep -c ana registro.txt','Agrega -c para contar.','Tres.'),
co('Busca error sin importar mayúsculas.','grep -i error registro.txt','La -i ignora mayúsculas.','Sin ella se te habría escapado el último.'),
co('Muestra las líneas que NO dicen entra.','grep -v entra registro.txt','La -v invierte la búsqueda.','Perfecto para quitar lo que estorba.'),
co('Busca ana en todos los archivos de la carpeta notas.','grep -r ana notas','La -r entra a las carpetas.','Te dice en qué archivo está.'),
el('¿Para qué usarías grep en ciencia de datos?','Para revisar un archivo enorme antes de cargarlo',['Para revisar un archivo enorme antes de cargarlo','Para hacer gráficas','Para entrenar modelos'],'Busca líneas sin abrir nada.','Por ejemplo, contar cuántas filas dicen NULL.')],pre=RG,te=['grep','-i','-c','-v','-r'])
PV=['echo "cafe" > pedidos.txt']+[f'echo "{x}" >> pedidos.txt' for x in ['te','cafe','pan','cafe','te']]+['echo "ana,CDMX,120" > ventas.csv','echo "leo,Puebla,80" >> ventas.csv','echo "eva,CDMX,200" >> ventas.csv','echo "mar,CDMX,95" >> ventas.csv']
lec('Unir comandos',[
I('El signo | se llama tubería: lo que sale de un comando entra al siguiente. sort ordena.',q=q('cat pedidos.txt | sort')),
I('uniq -c junta los iguales seguidos y los cuenta. Por eso antes va sort.',q=q('sort pedidos.txt | uniq -c'))],[
co('Muestra pedidos.txt en orden alfabético.','sort pedidos.txt','sort y el archivo.','De la a a la z.'),
co('¿Cuántas ventas son de CDMX? Une grep con wc -l.','grep CDMX ventas.csv | wc -l','grep CDMX ventas.csv, luego | y luego wc -l.','Dos comandos, una respuesta.'),
co('Cuenta cuántas veces aparece cada pedido.','sort pedidos.txt | uniq -c','sort, tubería y uniq -c.','El GROUP BY de la terminal.'),
co('Ahora ordénalo del más pedido al menos. Agrega otra tubería con sort -nr.','sort pedidos.txt | uniq -c | sort -nr','-n es por número y -r es al revés.','Tu top de ventas, en una línea.'),
co('Muestra solo la columna 2 de ventas.csv. cut corta: -d "," es el separador y -f 2 la columna.','cut -d "," -f 2 ventas.csv','cut -d "," -f 2 y el archivo.','Un SELECT muy pequeño.'),
ok('Ordena la receta para saber qué ciudad tiene más ventas.',['cut -d "," -f 2 ventas.csv','| sort','| uniq -c','| sort -nr'],'Cortar, ordenar, contar y ordenar por número.','Cada comando hace una sola cosa, y juntos hacen mucho.')],pre=PV,te=['sort','uniq','wc','grep','cut','|','-c','-l','-nr'])
P0=['mkdir tienda','cd tienda','echo "# Tienda" > leeme.md','echo "cafe,45" > precios.csv']
P1=P0+['git init']
lec('Qué es Git',[
I('¿Has tenido archivos como tarea_final, tarea_final2 y tarea_final_ahorasi? Git guarda versiones sin llenar tu carpeta. git init lo enciende en un proyecto.',q=q('git init'),vi='c'),
I('git status es tu brújula: dice qué ha pasado y qué puedes hacer. Úsalo todo el tiempo.',pre=P1,q=q('git status'))],[
co('Enciende Git en esta carpeta.','git init','git init, nada más.','Se crea una carpeta oculta, .git, donde vive el historial.'),
co('Pregunta cómo está todo.','git status','git status','“Untracked” quiere decir que Git ve los archivos, pero no los guarda todavía.',pre=P1),
el('¿Qué guarda Git?','La historia de los cambios de tu proyecto',['La historia de los cambios de tu proyecto','Tus contraseñas','Una copia de todo tu disco'],'Es una máquina del tiempo para una carpeta.','Puedes volver a cualquier punto.'),
el('¿Cuántas veces se hace git init en un proyecto?','Una sola',['Una sola','Una por archivo','Cada día'],'Es como encender la luz al llegar.','Después solo se trabaja.'),
co('Empieza de cero: crea la carpeta notas, entra y enciende Git ahí.',['mkdir notas','cd notas','git init'],'mkdir, cd y git init.','Siempre entra a la carpeta antes de git init.',pre=[]),
el('¿Git y GitHub son lo mismo?','No: GitHub guarda en internet lo que haces con Git',['No: GitHub guarda en internet lo que haces con Git','Sí, son el mismo programa','GitHub es la versión vieja'],'Uno vive en tu compu.','Git es la cámara y GitHub es el álbum en línea.')],pre=P0,te=['git init','git status','git add','git commit'])
lec('Guardar una versión',[
I('Guardar tiene dos pasos. Con git add eliges qué archivos van en la foto. Mira cómo cambian a “listo”.',pre=P1,q=q('git add leeme.md'),vi='c'),
I('Con git commit tomas la foto. El mensaje, después de -m, cuenta qué cambiaste. Cada punto del dibujo es una versión.',pre=P1+['git add .'],q=q('git commit -m "Primera versión"'),vi='g')],[
co('Prepara leeme.md.','git add leeme.md','git add y el archivo.','Ya está en la fila para la foto.',pre=P1),
co('Prepara todo de una vez. El punto significa “todo lo de aquí”.','git add .','git add .','El punto es muy cómodo, pero revisa antes con git status.',pre=P1),
co('Ya está todo listo. Guarda la versión con el mensaje: Primera versión','git commit -m "Primera versión"','git commit -m y el mensaje entre comillas.','¡Tu primer commit!',pre=P1+['git add .']),
co('Haz los dos pasos: prepara todo y guarda con el mensaje: Agrego los precios',['git add .','git commit -m "Agrego los precios"'],'Primero git add . y luego git commit -m.','Preparar y guardar. Ese es el ritmo.',pre=P1),
ok('Ordena el camino de un cambio.',['Editar el archivo','git add','git commit'],'Primero trabajas, luego eliges y al final guardas.','Lo harás miles de veces.'),
el('¿Cuál es el mejor mensaje?','Corrijo el precio del café',['Corrijo el precio del café','cambios','asdf'],'¿Cuál entenderías en un año?','Di qué hiciste, en una frase corta.')],te=['git add','git commit','git status','-m','.'])
P2=P1+['git add .','git commit -m "Primera versión"','echo "te,30" >> precios.csv','git commit -am "Agrego el té"']
lec('Ver la historia',[
I('git log cuenta la historia de tu proyecto. Con --oneline, cada versión ocupa una línea.',pre=P2,q=q('git log --oneline'),vi='g',txt='El código del principio es el nombre único de cada versión.'),
I('git diff muestra qué has cambiado y no has preparado. Verde con +, lo nuevo. Rojo con −, lo que quitaste.',pre=P2+['echo "pan,18" >> precios.csv'],q=q('git diff'))],[
co('Muestra la historia, una línea por versión.','git log --oneline','git log con --oneline.','La más nueva va arriba.',pre=P2),
co('Cambiaste algo y no recuerdas qué. Muéstralo.','git diff','git diff','Revisa siempre antes de guardar.',pre=P2+['echo "pan,18" >> precios.csv']),
co('Muestra qué cambió en la última versión.','git show','git show enseña la última.','Quién, cuándo, por qué y qué.',pre=P2),
co('Ya modificaste precios.csv. Guárdalo en un paso con -am y el mensaje: Agrego el pan','git commit -am "Agrego el pan"','git commit -am y el mensaje.','La a prepara los archivos que Git ya conoce. Los nuevos siguen necesitando git add.',pre=P2+['echo "pan,18" >> precios.csv']),
nu('Hiciste git init, 3 git add y 2 git commit. ¿Cuántas versiones hay en la historia?',2,'2','Solo el commit guarda versiones.','add prepara, commit guarda.'),
el('En git diff ves una línea roja con − y una verde con +. ¿Qué pasó?','Se cambió una línea',['Se cambió una línea','Se borró el archivo','Hay un error'],'Git muestra la vieja y la nueva.','Un cambio es quitar la vieja y poner la nueva.')],te=['git log','git diff','git show','git status','git commit','--oneline'])
lec('Proyecto: tu primer repositorio',[
I('Vas a hacer lo que se hace al empezar cualquier proyecto de datos: carpetas ordenadas, un leeme y todo guardado con Git.',ok_=1) if 0 else I('Vas a hacer lo que se hace al empezar cualquier proyecto de datos: carpetas ordenadas, un leeme y todo guardado con Git.')],[
co('Crea la carpeta analisis y, dentro, las carpetas datos y codigo. Quédate en analisis.',['mkdir analisis','cd analisis','mkdir datos codigo'],'mkdir analisis, cd analisis y mkdir datos codigo.','Datos por un lado y código por otro.',pre=[]),
co('Crea leeme.md con el texto: # Ventas de enero','echo "# Ventas de enero" > leeme.md','echo, el texto entre comillas, > y el archivo.','El # es un título en Markdown.',pre=['mkdir -p analisis/datos analisis/codigo'],cwd='analisis'),
co('Enciende Git y guarda todo con el mensaje: Empiezo el proyecto',['git init','git add .','git commit -m "Empiezo el proyecto"'],'init, add y commit.','Tu proyecto ya tiene historia.',pre=['mkdir -p analisis/codigo','echo "# Ventas de enero" > analisis/leeme.md','echo "print(1)" > analisis/codigo/uno.py'],cwd='analisis'),
co('Agrega la línea Datos de la tienda al final de leeme.md y guarda con el mensaje: Explico los datos',['echo "Datos de la tienda" >> leeme.md','git commit -am "Explico los datos"'],'Usa >> para agregar y luego git commit -am.','Un cambio pequeño, un commit.',pre=['mkdir analisis','cd analisis','git init','echo "# Ventas de enero" > leeme.md','git add .','git commit -m "Empiezo el proyecto"']),
el('Git no muestra tu carpeta datos en git status. ¿Por qué?','Está vacía',['Está vacía','Se borró','Git no acepta carpetas'],'Git guarda archivos.','Cuando tenga un archivo, aparecerá.'),
el('¿Cada cuánto conviene hacer un commit?','Cada vez que terminas algo pequeño que funciona',['Cada vez que terminas algo pequeño que funciona','Una vez al mes','Solo al terminar todo'],'Piensa en los puntos donde te gustaría volver.','Son como los puntos de guardado de un juego.')],te=['mkdir','cd','echo','git init','git add','git commit','.'])
JB=['mkdir archivo','cd archivo','echo "error de red" > registro.txt','echo "todo bien" >> registro.txt','echo "error de disco" >> registro.txt','echo "error de red" >> registro.txt','echo "viejo" > borrar.txt']
L.append(dict(id='git-b-jefe',nombre='La cueva de los comandos',intro=[],ej=[
co('Crea la carpeta respaldo y copia registro.txt dentro.',['mkdir respaldo','cp registro.txt respaldo'],'mkdir y cp.','A salvo.',pre=JB),
co('¿Cuántas líneas de registro.txt dicen error?','grep -c error registro.txt','grep con -c.','Tres.',pre=JB),
co('Cuenta cada línea distinta de registro.txt, de la más repetida a la menos.','sort registro.txt | uniq -c | sort -nr','sort, uniq -c y sort -nr con tuberías.','La joya de la terminal.',pre=JB),
co('Borra borrar.txt y sube una carpeta.',['rm borrar.txt','cd ..'],'rm y cd ..','Con cuidado y bien.',pre=JB),
co('Guarda en errores.txt las líneas que dicen error.','grep error registro.txt > errores.txt','grep, luego > y el archivo.','Filtraste y guardaste.',pre=JB),
co('Enciende Git y guarda todo con el mensaje: Llego a la cueva',['git init','git add .','git commit -m "Llego a la cueva"'],'init, add y commit.','Todo quedó en la historia.',pre=JB),
co('Hay un archivo nuevo y otro cambiado. Guarda los dos con el mensaje: Ordeno los datos',['git add .','git commit -m "Ordeno los datos"'],'El nuevo necesita git add.','Dos cambios, una versión.',pre=JB+['git init','git add .','git commit -m "Inicio"','echo "x" > nuevo.txt','echo "todo bien" >> registro.txt']),
co('Muestra la historia en una línea por versión.','git log --oneline','git log --oneline','¡Ya dominas la terminal!',pre=JB+['git init','git add .','git commit -m "Inicio"','rm borrar.txt','git commit -am "Quito lo viejo"'])]))
for e in L[-1]['ej']: e['te']=['mkdir','cp','rm','cd','grep','sort','uniq','git init','git add','git commit','git log']
fin('git-basico.json')
