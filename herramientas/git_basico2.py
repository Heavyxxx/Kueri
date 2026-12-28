DE=['touch enero.csv febrero.csv marzo.csv foto1.png foto2.png notas.txt tarea.txt']
lec('Ordenar una carpeta',[
I('Una carpeta de descargas llena se arregla con pocas órdenes: creas las carpetas y mueves todo lo que se parece. El asterisco vale por cualquier nombre.',pre=DE,q=q('mkdir datos','mv *.csv datos','ls'),vi=1)],[
co('Crea tres carpetas de una vez: datos, fotos y textos.','mkdir datos fotos textos','mkdir y los tres nombres.','Primero los cajones.',pre=DE),
co('Mueve todos los .png a fotos.','mv *.png fotos','mv *.png fotos','*.png son todos los que terminan así.',pre=DE+['mkdir datos fotos textos']),
co('Mueve notas.txt y tarea.txt a textos, en una sola orden.','mv notas.txt tarea.txt textos','mv con los dos nombres y al final la carpeta.','La última palabra es siempre el destino.',pre=DE+['mkdir datos fotos textos']),
co('Cambia el nombre de la carpeta datos a datos-2026.','mv datos datos-2026','mv también renombra carpetas.','Todo lo de adentro se queda igual.',pre=['mkdir datos','touch datos/enero.csv']),
co('Saca enero.csv de la carpeta datos y déjalo aquí. El punto significa “aquí”.','mv datos/enero.csv .','mv datos/enero.csv .','El punto es la carpeta donde estás.',pre=['mkdir datos','touch datos/enero.csv datos/febrero.csv']),
el('Antes de mv *.txt textos, ¿qué conviene hacer?','ls *.txt, para ver qué se va a mover',['ls *.txt, para ver qué se va a mover','rm *.txt','Cerrar la terminal'],'El mismo asterisco, con una orden que no cambia nada.','Mirar antes de mover: una costumbre que salva archivos.')],te=['mkdir','mv','ls','.','*.png'])
EX=['echo "fecha,ciudad,producto,venta" > ventas.csv']+[f'echo "{x}" >> ventas.csv' for x in ['01-05,CDMX,cafe,120','01-06,Puebla,te,80','01-07,CDMX,pan,45','01-08,Toluca,cafe,150','01-09,CDMX,te,95','01-10,Puebla,cafe,60']]
lec('Conocer un archivo de datos',[
I('Llega un CSV y no sabes qué trae. En menos de un minuto puedes saber sus columnas, cuántas filas tiene y qué valores hay.',pre=EX,q=q('head -n 2 ventas.csv','wc -l ventas.csv')),
I('cut separa una columna. Con sort -u quedan los valores sin repetir.',pre=EX,q=q('cut -d "," -f 2 ventas.csv | sort -u'))],[
co('Muestra solo los títulos de las columnas.','head -n 1 ventas.csv','La primera línea: head -n 1.','Cuatro columnas.',pre=EX),
co('Muestra los datos sin la línea de títulos. tail -n +2 empieza en la segunda línea.','tail -n +2 ventas.csv','tail -n +2 y el archivo.','El + dice “desde aquí hasta el final”.',pre=EX),
co('¿Qué productos distintos hay? Es la columna 3. Los títulos pueden salir.','cut -d "," -f 3 ventas.csv | sort -u','cut con -f 3 y luego sort -u.','Un SELECT DISTINCT.',pre=EX),
co('Muestra dos columnas: ciudad y venta, la 2 y la 4.','cut -d "," -f 2,4 ventas.csv','Con -f 2,4 pides varias.','Las que quieras, separadas por coma.',pre=EX),
co('¿Cuántas ventas hubo de cafe?','grep -c cafe ventas.csv','grep -c cafe y el archivo.','Tres.',pre=EX),
el('head muestra símbolos raros en lugar de acentos. ¿Qué pasa?','El archivo usa otra codificación',['El archivo usa otra codificación','El archivo está vacío','Tiene un virus'],'Suele venir de Excel antiguo.','En pandas se arregla con encoding="latin-1".')],te=['head','tail','cut','sort','grep','wc','|','-u','-n'])
lec('Tuberías más largas',[
I('Una tubería larga se arma por partes: escribes la primera, miras, agregas la siguiente. Nunca todo de golpe.',pre=EX,q=q('grep CDMX ventas.csv','grep CDMX ventas.csv | cut -d "," -f 4','grep CDMX ventas.csv | cut -d "," -f 4 | sort -n'))],[
co('Muestra solo las ventas (columna 4) de Puebla.','grep Puebla ventas.csv | cut -d "," -f 4','Primero grep y luego cut -f 4.','WHERE y SELECT, en la terminal.',pre=EX),
co('Muestra las 2 líneas con la venta más alta. sort -t "," -k4 -nr ordena por la columna 4.','sort -t "," -k4 -nr ventas.csv | head -n 2','sort … | head -n 2','-t es el separador y -k la columna.',pre=EX),
co('¿Cuántas ventas tuvo cada ciudad? Quita antes los títulos con tail -n +2.','tail -n +2 ventas.csv | cut -d "," -f 2 | sort | uniq -c','tail, cut -f 2, sort y uniq -c.','Cuatro herramientas pequeñas y un resumen completo.',pre=EX),
co('¿Cuántas ciudades distintas hay? Sin contar el título.','tail -n +2 ventas.csv | cut -d "," -f 2 | sort -u | wc -l','Termina con sort -u y wc -l.','Tres.',pre=EX),
ok('Ordena la tubería que muestra el producto más vendido.',['tail -n +2 ventas.csv','| cut -d "," -f 3','| sort','| uniq -c','| sort -nr','| head -n 1'],'Quitar título, columna, ordenar, contar, ordenar por número y tomar el primero.','Esto mismo sirve con 10 filas o con 10 millones.'),
el('uniq -c te da cafe dos veces en la lista. ¿Qué olvidaste?','sort antes de uniq',['sort antes de uniq','head al final','El nombre del archivo'],'uniq solo junta los que están pegados.','Siempre: sort | uniq -c.')],te=['grep','cut','sort','uniq','head','tail','wc','|','-c','-u','-nr'])
lec('Guardar lo que sale',[
I('Cualquier resultado puede terminar en un archivo. Solo agrega > y un nombre al final.',pre=EX,q=q('grep cafe ventas.csv > cafe.csv','cat cafe.csv'),vi=1)],[
co('Guarda en cdmx.csv las líneas de CDMX.','grep CDMX ventas.csv > cdmx.csv','grep … > cdmx.csv','No sale nada en pantalla: todo fue al archivo.',pre=EX),
co('Haz lo mismo, pero con los títulos arriba: primero la línea 1 con >, y luego las de CDMX con >>.',['head -n 1 ventas.csv > cdmx.csv','grep CDMX ventas.csv >> cdmx.csv'],'head -n 1 con > y grep con >>.','Un CSV completo, listo para pandas.',pre=EX),
co('Guarda en orden.csv las ventas ordenadas por la columna 4, sin títulos.','tail -n +2 ventas.csv | sort -t "," -k4 -n > orden.csv','tail -n +2, luego sort -t "," -k4 -n y > orden.csv','El original quedó intacto.',pre=EX),
co('Junta enero.csv y febrero.csv en un solo archivo llamado todo.csv.','cat enero.csv febrero.csv > todo.csv','cat acepta varios archivos.','De ahí viene su nombre: concatenar.',pre=['echo "a,1" > enero.csv','echo "b,2" > febrero.csv']),
el('Escribes sort datos.csv > datos.csv. ¿Qué queda?','Un archivo vacío',['Un archivo vacío','El archivo ordenado','Dos copias'],'El > vacía el archivo antes de que sort lo lea.','Guarda siempre en un nombre distinto.'),
co('Agrega la fecha de hoy a un registro: añade la línea revisado al final de diario.txt.','echo "revisado" >> diario.txt','echo con >>','Un diario crece, no se reescribe.',pre=['echo "inicio" > diario.txt'])],te=['grep','head','tail','sort','cat','echo','>','>>','|'])
lec('Leer los errores',[
I('Un error dice tres cosas: quién se quejó, de qué archivo y por qué. Léelo de derecha a izquierda.',pre=['mkdir datos','touch lista.txt'],q=q('cat listas.txt','cd lista.txt','rm datos')),],[
el('cat: venta.csv: No such file or directory. ¿Qué haces?','Usar ls para ver el nombre correcto',['Usar ls para ver el nombre correcto','Reiniciar','Instalar cat'],'No existe un archivo con ese nombre aquí.','Casi siempre es una letra, o estás en otra carpeta.'),
co('Intentaron entrar a informe y falló, porque está dentro de trabajo. Entra bien, en un paso.','cd trabajo/informe','La ruta completa: trabajo/informe.','Error de ruta, resuelto.',pre=['mkdir -p trabajo/informe']),
co('rm datos falló porque es una carpeta. Bórrala con todo lo que tiene.','rm -r datos','Las carpetas necesitan -r.','Ahora sí. Y con cuidado.',pre=['mkdir datos','touch datos/x.csv','touch lista.txt']),
co('Quieren leer mis notas.txt, pero tiene un espacio. Muéstralo.','cat "mis notas.txt"','Ponlo entre comillas.','Sin comillas, busca dos archivos: mis y notas.txt.',pre=['echo "comprar cafe" > "mis notas.txt"']),
el('git: command not found. ¿Qué significa?','Git no está instalado, o la terminal no lo encuentra',['Git no está instalado, o la terminal no lo encuentra','No hay internet','Falta git init'],'La terminal no conoce esa palabra.','Se descarga de git-scm.com. En Windows trae su propia terminal, Git Bash.'),
el('Un comando se quedó pensando y no termina. ¿Qué presionas?','Ctrl + C',['Ctrl + C','Alt + F4','Enter muchas veces'],'Es la señal de “detente”.','Cancela lo que está corriendo. Para copiar en la terminal se usa Ctrl+Shift+C.')],te=['cd','rm','cat','ls','-r'])
P3=P2+['echo "pan,18" >> precios.csv','git commit -am "Agrego el pan"']
lec('Comparar versiones',[
I('HEAD es la versión donde estás. HEAD~1 es una antes y HEAD~2, dos antes. Con eso comparas cualquier par.',pre=P3,q=q('git diff HEAD~2 HEAD'),vi='g')],[
co('¿Qué cambió entre la versión anterior y la de ahora?','git diff HEAD~1 HEAD','git diff HEAD~1 HEAD','Solo la línea del pan.',pre=P3),
co('Muestra un resumen de lo que cambió en las dos últimas versiones, con --stat.','git diff HEAD~2 HEAD --stat','git diff HEAD~2 HEAD --stat','Cuántas líneas y en qué archivo.',pre=P3),
co('Muestra cómo era precios.csv dos versiones atrás. Se escribe HEAD~2:precios.csv','git show HEAD~2:precios.csv','git show HEAD~2:precios.csv','Viste el pasado sin cambiar nada.',pre=P3),
co('Muestra solo las 2 versiones más recientes, una por línea.','git log --oneline -2','git log --oneline -2','El número limita cuántas salen.',pre=P3),
nu('Estás en la quinta versión. ¿A cuál apunta HEAD~3? Escribe su número.',2,'5-3','Cuenta tres hacia atrás desde la quinta.','5, 4, 3, 2.'),
co('Ya preparaste el cambio con git add y git diff no muestra nada. Velo con --staged.','git diff --staged','git diff --staged','Sin --staged solo ves lo que falta preparar.',pre=P3+['echo "jugo,35" >> precios.csv','git add .'])],te=['git diff','git show','git log','HEAD','HEAD~1','HEAD~2','--stat','--oneline','--staged'])
P4=P2+['echo "pan,18" >> precios.csv','echo "Abrimos a las 8" >> leeme.md','echo "revisar" > pendientes.txt']
lec('Commits con orden',[
I('Cambiaste tres cosas distintas. En lugar de una versión revuelta, guarda cada una por separado: git add archivo por archivo.',pre=P4,q=q('git add precios.csv','git status -s'),vi='c')],[
co('Guarda solo precios.csv, con el mensaje: Agrego el pan',['git add precios.csv','git commit -m "Agrego el pan"'],'git add precios.csv y luego git commit -m. Sin -a.','leeme.md sigue esperando su turno.',pre=P4),
co('Ahora guarda solo leeme.md, con el mensaje: Escribo el horario',['git add leeme.md','git commit -m "Escribo el horario"'],'Lo mismo, con leeme.md.','Dos cambios, dos historias.',pre=P4+['git add precios.csv','git commit -m "Agrego el pan"']),
co('Preparaste todo sin querer. Saca pendientes.txt de la fila y deja lo demás.','git restore --staged pendientes.txt','git restore --staged y el archivo.','Está en tu carpeta, pero no irá en la versión.',pre=P4+['git add .']),
el('¿Cuál commit es más útil para el futuro?','Corrijo el total del carrito',['Corrijo el total del carrito','Varios cambios del lunes','Avance'],'¿Cuál podrías deshacer sin afectar lo demás?','Una sola idea por versión.'),
el('¿Conviene guardar una versión que no funciona?','No en main; en tu rama puede ser',['No en main; en tu rama puede ser','Siempre','Nunca se guarda nada'],'main es lo que usan los demás.','Las ramas vienen en el siguiente nivel.'),
co('Revisa en corto qué falta por guardar. Usa status con -s.','git status -s','git status -s','?? es nuevo, M es modificado y A es agregado.',pre=P4)],te=['git add','git commit','git restore','git status','-m','-s','--staged'])
DI=['mkdir diario','cd diario','git init','echo "fecha,horas" > estudio.csv','echo "2026-01-05,2" >> estudio.csv','git add .','git commit -m "Empiezo mi registro"']
lec('Proyecto: tu diario de estudio',[
I('Vas a llevar un registro de tus horas de estudio, con su historia completa. Todo desde la terminal.',pre=DI,q=q('cat estudio.csv','git log --oneline'))],[
co('Agrega la línea 2026-01-06,3 al final de estudio.csv y guárdala con el mensaje: Estudio del martes',['echo "2026-01-06,3" >> estudio.csv','git commit -am "Estudio del martes"'],'echo con >> y git commit -am.','Así se ve un día normal de trabajo.',pre=DI),
co('¿Cuántos días llevas? Cuenta las líneas sin el título.','tail -n +2 estudio.csv | wc -l','tail -n +2 y wc -l.','Tres días.',pre=DI+['echo "2026-01-06,3" >> estudio.csv','echo "2026-01-07,1" >> estudio.csv']),
co('¿Qué día estudiaste más? Ordena por la columna 2, de mayor a menor, y toma una línea.','sort -t "," -k2 -nr estudio.csv | head -n 1','sort -t "," -k2 -nr y head -n 1.','El récord por ahora.',pre=DI+['echo "2026-01-06,3" >> estudio.csv','echo "2026-01-07,1" >> estudio.csv']),
co('Borraste el archivo por accidente. Recupéralo.','git restore estudio.csv','git restore','Ni un día perdido.',pre=DI+['rm estudio.csv']),
co('Guarda el resumen: la lista de versiones en historia.txt.','git log --oneline > historia.txt','git log --oneline con > historia.txt','También lo que sale de Git se puede guardar.',pre=DI) if 0 else
co('Crea respaldo, copia ahí estudio.csv y guarda todo con el mensaje: Agrego un respaldo',['mkdir respaldo','cp estudio.csv respaldo','git add .','git commit -m "Agrego un respaldo"'],'mkdir, cp, git add . y git commit.','Aunque con Git, el mejor respaldo es la historia misma.',pre=DI),
el('¿Qué ganas con Git que no te da copiar la carpeta cada semana?','Saber qué cambió, cuándo y por qué',['Saber qué cambió, cuándo y por qué','Más espacio ocupado','Nada'],'Piensa en los mensajes.','Y volver a cualquier punto con una orden.')],te=['echo','tail','sort','head','wc','git add','git commit','git restore','git log','mkdir','cp','>>','|'])
