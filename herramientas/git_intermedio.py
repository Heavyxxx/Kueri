from git_ayuda import *
PRE[0]='git-i-'
U='https://github.com/ana/tienda.git';U0='https://github.com/ana/tienda'
B=['mkdir tienda','cd tienda','git init','echo "# Tienda" > leeme.md','echo "cafe,45" > precios.csv','echo "te,30" >> precios.csv','git add .','git commit -m "Primera versión"']
lec('Qué no guardar',[
I('Hay cosas que nunca deben ir a Git: contraseñas, datos enormes y archivos temporales. Se anotan en un archivo llamado .gitignore.',pre=B+['echo "CLAVE=1234" > .env','echo "x" > prueba.tmp'],q=q('echo ".env" > .gitignore','echo "*.tmp" >> .gitignore','git status'),vi='c')],[
co('Hay una contraseña en .env. Crea .gitignore para que Git la ignore.','echo ".env" > .gitignore','echo ".env" > .gitignore','Mira la carpeta: .env ya dice ignorado.',pre=B+['echo "CLAVE=1234" > .env']),
co('Agrega a .gitignore una línea para ignorar los archivos .csv nuevos. Se escribe *.csv','echo "*.csv" >> .gitignore','Usa >> para no borrar lo que ya tiene.','El asterisco significa “cualquier nombre”.',pre=B+['echo ".env" > .gitignore','echo "1" > prueba.csv']),
co('Ignora la carpeta datos completa y guarda con el mensaje: Ignoro los datos',['echo "datos/" > .gitignore','git add .','git commit -m "Ignoro los datos"'],'La carpeta lleva / al final: datos/','El .gitignore sí se guarda, para que todos ignoren lo mismo.',pre=B+['mkdir datos','echo "pesado" > datos/todo.csv']),
el('Subiste una contraseña a GitHub por error. ¿Qué es lo primero?','Cambiar esa contraseña',['Cambiar esa contraseña','Borrar el archivo y ya','Esperar'],'El historial la sigue guardando.','Aunque la borres, queda en versiones anteriores. Dala por perdida y cámbiala.'),
co('precios.csv ya estaba guardado. Haz que Git lo suelte, sin borrarlo de tu carpeta, con --cached.','git rm --cached precios.csv','git rm --cached y el archivo.','.gitignore no afecta a lo que Git ya seguía. Primero hay que soltarlo.',pre=B),
el('¿Qué NO pondrías en .gitignore?','Tu código',['Tu código','Archivos .env','Datos de 2 GB'],'¿Qué quieres guardar siempre?','El código es justo lo que Git cuida mejor.')],te=['echo','git add','git commit','git status','git rm','>>','.gitignore'])
S_=B+['echo "ups" >> precios.csv']
lec('Deshacer cambios',[
I('¿Echaste a perder un archivo? git restore lo regresa a como estaba en la última versión.',pre=S_,q=q('git status -s','git restore precios.csv','cat precios.csv')),
I('Si lo preparaste sin querer, git restore --staged lo saca de la fila, pero conserva tus cambios.',pre=S_+['git add .'],q=q('git restore --staged precios.csv'),vi='c')],[
co('precios.csv quedó mal. Regrésalo a como estaba.','git restore precios.csv','git restore y el archivo.','Como si nada hubiera pasado.',pre=S_),
co('Preparaste precios.csv por error. Sácalo de la fila sin perder tus cambios.','git restore --staged precios.csv','Agrega --staged.','Sigue cambiado, pero ya no está listo.',pre=S_+['git add .']),
co('Borraste leeme.md sin querer. Recupéralo.','git restore leeme.md','Sirve igual: git restore y el nombre.','Git te cubre la espalda.',pre=B+['rm leeme.md']),
co('Nada de lo que cambiaste sirve. Regresa todo de una vez.','git restore .','El punto significa todo.','Cuidado: lo que no habías guardado se pierde.',pre=S_+['echo "mal" > leeme.md']),
el('¿Qué archivo NO puede rescatar git restore?','Uno nuevo que nunca guardaste',['Uno nuevo que nunca guardaste','Uno borrado hoy','Uno cambiado ayer'],'¿De dónde lo sacaría?','Git solo recupera lo que alguna vez guardó.'),
co('Recupera precios.csv como estaba una versión antes. Usa --source=HEAD~1','git restore --source=HEAD~1 precios.csv','git restore --source=HEAD~1 y el archivo.','HEAD es donde estás. HEAD~1 es una antes.',pre=B+['echo "todo mal" > precios.csv','git commit -am "Rompo los precios"'])],te=['git restore','git status','--staged','.'])
R1=B+['git switch -c descuentos','echo "promo,10" > promo.csv','git add .','git commit -m "Agrego promociones"']
lec('Ramas',[
I('Una rama es una línea paralela para probar ideas sin tocar lo que ya funciona. git switch -c crea una y te lleva a ella.',pre=B,q=q('git switch -c descuentos'),vi='g'),
I('Lo que guardas en una rama no aparece en main. Al cambiar de rama, tu carpeta cambia sola.',pre=R1,q=q('git switch main','ls'),vi=1)],[
co('Crea la rama colores y cámbiate a ella.','git switch -c colores','git switch -c y el nombre.','La c es de crear.',pre=B),
co('Muestra qué ramas hay.','git branch','git branch','El asterisco marca dónde estás.',pre=R1),
co('Regresa a main.','git switch main','git switch y el nombre, sin -c.','Mira cómo promo.csv desapareció de tu carpeta. Está a salvo en la otra rama.',pre=R1),
co('Crea la rama ideas, agrega un archivo idea.txt vacío y guárdalo con el mensaje: Anoto una idea',['git switch -c ideas','touch idea.txt','git add .','git commit -m "Anoto una idea"'],'switch -c, touch, add y commit.','main no se enteró de nada.',pre=B),
el('En GitHub ves código con git checkout -b nueva. ¿Qué hace?','Lo mismo que git switch -c nueva',['Lo mismo que git switch -c nueva','Borra la rama nueva','Baja la rama nueva'],'checkout es el comando antiguo.','Los dos funcionan. switch es más claro.'),
el('¿Cuándo conviene crear una rama?','Cada vez que empiezas algo que puede salir mal',['Cada vez que empiezas algo que puede salir mal','Nunca','Una por archivo'],'Crear una no cuesta nada.','Una rama por idea, y main siempre funcionando.')],te=['git switch','git branch','git add','git commit','-c','main'])
R2=R1+['git switch main'];R3=R2+['echo "pan,18" >> precios.csv','git commit -am "Agrego el pan"']
lec('Unir ramas',[
I('Tu idea funcionó. Para traerla a main, primero te paras en main y luego usas git merge.',pre=R2,q=q('git merge descuentos'),vi='g'),
I('Si las dos ramas avanzaron, Git crea una versión que las une. Es el punto donde se juntan las líneas.',pre=R3,q=q('git merge descuentos'),vi='g')],[
co('Estás en main. Trae lo de la rama descuentos.','git merge descuentos','git merge y la rama que quieres traer.','main avanzó hasta ahí. Se llama fast-forward.',pre=R2),
co('Estás en descuentos y ya terminaste. Únela a main.',['git switch main','git merge descuentos'],'Primero cámbiate a main.','Siempre te paras en la rama que recibe.',pre=R1),
co('Las dos ramas avanzaron. Únelas en main.','git merge descuentos','Es el mismo comando.','Git juntó los dos trabajos solo.',pre=R3),
co('La rama ya se unió y no la necesitas. Bórrala.','git branch -d descuentos','git branch -d y el nombre.','Sus versiones siguen en main. Solo borraste la etiqueta.',pre=R2+['git merge descuentos']),
ok('Ordena el camino de una idea.',['git switch -c idea','git commit','git switch main','git merge idea','git branch -d idea'],'Crear, guardar, regresar, unir y borrar.','El ciclo de vida de una rama.'),
el('Estás en main y haces git merge colores. ¿Qué rama cambia?','main',['main','colores','Las dos'],'¿Dónde estás parado?','colores se queda igual. main recibe.')],te=['git switch','git merge','git branch','-d','main'])
def CH(mio,suyo): return B[:4]+[f'echo "cafe,45" > precios.csv','echo "te,30" >> precios.csv','echo "pan,18" >> precios.csv','git add .','git commit -m "Primera versión"','git switch -c oferta',f'echo "{suyo}" > precios.csv','echo "te,30" >> precios.csv','echo "pan,18" >> precios.csv','git commit -am "Bajo el café"','git switch main',f'echo "{mio}" > precios.csv','echo "te,30" >> precios.csv','echo "pan,18" >> precios.csv','git commit -am "Subo el café"']
XX=CH('cafe,50','cafe,40')
lec('Resolver un choque',[
I('Si dos ramas cambian la misma línea, Git no adivina: te pide decidir. Se llama conflicto, y es normal.',pre=XX,q=q('git merge oferta'),vi='c'),
I('Git marca el lugar. Arriba de ======= está lo tuyo y abajo lo de la otra rama. Borra las tres marcas y deja lo correcto.',pre=XX+['git merge oferta'],q=q('cat precios.csv'))],[
co('Une la rama oferta y mira qué pasa.','git merge oferta','git merge oferta','Tranquilo: nada se perdió. precios.csv dice choque.',pre=XX),
co('Abre precios.csv con nano. Deja cafe,40 y quita las marcas y la otra línea.','nano precios.csv','Deben quedar tres líneas: cafe,40, te,30 y pan,18.','Tú decides. Git solo pregunta.',pre=XX+['git merge oferta'],edita={'precios.csv':'cafe,40\nte,30\npan,18\n'},no='Deben quedar solo tres líneas: cafe,40, te,30 y pan,18.'),
co('Ya lo arreglaste. Avísale a Git y termina con el mensaje: Uno la oferta',['git add precios.csv','git commit -m "Uno la oferta"'],'git add significa “ya quedó”. Luego git commit.','Conflicto resuelto.',pre=XX+['git merge oferta','echo "cafe,40" > precios.csv','echo "te,30" >> precios.csv','echo "pan,18" >> precios.csv']),
co('Mejor lo ves mañana. Cancela la unión.','git merge --abort','git merge --abort','Todo regresó a como estaba antes de unir.',pre=XX+['git merge oferta']),
el('¿Cuál línea NO debe quedar en el archivo?','<<<<<<< HEAD',['<<<<<<< HEAD','cafe,40','te,30'],'Es una marca de Git.','Si se queda, tu CSV o tu código se rompe.'),
el('¿Cómo evitas la mayoría de los conflictos?','Uniendo seguido y con cambios pequeños',['Uniendo seguido y con cambios pequeños','Trabajando solo de noche','Sin usar ramas'],'Mientras más tiempo separadas, más chocan.','Y avisando en qué archivo trabaja cada quien.')],te=['git merge','git add','git commit','nano','--abort'])
G0=['nube '+U0]+B
lec('Subir a GitHub',[
I('GitHub guarda una copia de tu proyecto en internet. Creas ahí un repositorio vacío y lo conectas. A esa dirección se le llama origin.',pre=G0,q=q('git remote add origin '+U,'git remote -v'),nubev=1),
I('git push sube tus versiones. La primera vez se usa -u origin main, para que recuerde a dónde va.',pre=G0+['git remote add origin '+U],q=q('git push -u origin main'),vi=1,nubev=1)],[
co('Conecta tu proyecto con la dirección '+U,'git remote add origin '+U,'git remote add origin y la dirección.','Tu carpeta ya sabe dónde está su copia.',pre=G0,nubev=1),
co('Sube main por primera vez.','git push -u origin main','git push -u origin main','¡Tu proyecto está en internet! La nubecita marca lo que hay en GitHub.',pre=G0+['git remote add origin '+U],nubev=1),
co('Guardaste algo nuevo. Súbelo. Como ya está conectado, basta el comando corto.','git push','Solo git push.','Así de corto de ahora en adelante.',pre=G0+['git remote add origin '+U,'git push -u origin main','echo "pan,18" >> precios.csv','git commit -am "Agrego el pan"'],nubev=1),
co('Haz el ciclo completo: guarda el cambio con el mensaje Agrego el jugo, y súbelo.',['git commit -am "Agrego el jugo"','git push'],'git commit -am y luego git push.','Guardar es en tu compu. Subir es a la nube.',pre=G0+['git remote add origin '+U,'git push -u origin main','echo "jugo,35" >> precios.csv'],nubev=1),
el('Hiciste commit y apagaste la compu. ¿Está en GitHub?','No, falta git push',['No, falta git push','Sí, siempre','Solo si hay internet'],'commit guarda solo en tu computadora.','Haz push antes de cerrar.'),
el('GitHub te pide permiso para subir. ¿Qué usas?','Iniciar sesión en el navegador o una llave SSH',['Iniciar sesión en el navegador o una llave SSH','Escribir tu contraseña en un archivo','Nada'],'Las contraseñas normales ya no sirven en la terminal.','Nunca guardes llaves dentro del proyecto.')],te=['git remote','git push','git commit','-u','origin','main'])
def NL(*l): return ['nube '+U0]+B+['git remote add origin '+U,'git push -u origin main','cd ..','git clone '+U+' leo','cd leo','echo "jugo,35" >> precios.csv','@Leo git commit -am "Agrego el jugo"','git push','cd ..','cd tienda',*l]
lec('Bajar y trabajar en equipo',[
I('git clone baja un proyecto completo, con toda su historia. Se hace una sola vez.',pre=['nube '+U0]+B+['git remote add origin '+U,'git push -u origin main','cd ..','rm -rf tienda'],q=q('git clone '+U,'cd tienda'),vi=1),
I('Tu compañero Leo subió algo. git pull lo trae a tu computadora.',pre=NL(),q=q('git pull'),vi='g')],[
co('Baja el proyecto de '+U,'git clone '+U,'git clone y la dirección.','Con archivos, historia y conexión a GitHub.',pre=['nube '+U0]+B+['git remote add origin '+U,'git push -u origin main','cd ..','rm -rf tienda']),
co('Leo subió un cambio. Tráelo.','git pull','git pull','Haz pull cada vez que te sientes a trabajar.',pre=NL()),
co('Quieres saber si hay algo nuevo, sin mezclarlo todavía.','git fetch','git fetch solo consulta.','La nubecita se adelantó, pero tus archivos no cambiaron. pull es fetch más merge.',pre=NL()),
co('Intentaste subir y GitHub lo rechazó, porque Leo subió antes. Trae lo suyo y sube lo tuyo.',['git pull','git push'],'Primero git pull y después git push.','Rechazado no es grave: solo faltaba lo de Leo.',pre=NL('echo "hola" > nota.txt','git add .','git commit -m "Agrego una nota"')),
el('¿Qué haces primero al empezar el día en un equipo?','git pull',['git pull','git push','git init'],'Empieza con lo más reciente.','Menos sorpresas y menos conflictos.'),
ok('Ordena un día de trabajo en equipo.',['git pull','Trabajar','git add y git commit','git push'],'Primero bajas y al final subes.','Repite.')],te=['git clone','git pull','git push','git fetch'])
lec('Pull requests',[
I('En un equipo nadie cambia main directo. Trabajas en una rama, la subes y pides que la revisen. Esa petición es un pull request.',pre=NL('git pull','git switch -c precios-2027','echo "agua,15" >> precios.csv','git commit -am "Agrego el agua"'),q=q('git push -u origin precios-2027'),vi='g',nubev=1)],[
co('Crea la rama arregla-te, para trabajar aparte.','git switch -c arregla-te','git switch -c y el nombre.','Un nombre que dice para qué es.',pre=NL('git pull')),
co('Sube tu rama arregla-te a GitHub.','git push -u origin arregla-te','git push -u origin y el nombre de tu rama.','Ahora GitHub te ofrece un botón para abrir el pull request.',pre=NL('git pull','git switch -c arregla-te','echo "te verde,32" >> precios.csv','git commit -am "Agrego té verde"'),nubev=1),
ok('Ordena el camino de un pull request.',['Crear una rama','Guardar cambios','Subir la rama','Abrir el pull request','Recibir comentarios','Unir a main'],'Rama, commits, push, petición, revisión y unión.','Así trabajan casi todas las empresas.'),
el('¿Qué escribes en un pull request?','Qué cambiaste y por qué',['Qué cambiaste y por qué','Nada, el código habla solo','Tu contraseña'],'Piensa en quien lo va a revisar.','Dos líneas claras ahorran diez preguntas.'),
co('Leo ya unió tu rama en GitHub. Regresa a main y tráelo.',['git switch main','git pull'],'git switch main y git pull.','Ahora tu main tiene todo.',pre=NL('git pull','git switch -c arregla-te','echo "te verde,32" >> precios.csv','git commit -am "Agrego té verde"','git push -u origin arregla-te','cd ../leo','git pull','git switch main','git merge origin/arregla-te','git push','cd ../tienda')),
el('¿Qué es un fork?','Tu propia copia de un proyecto ajeno en GitHub',['Tu propia copia de un proyecto ajeno en GitHub','Una rama borrada','Un error'],'Sirve para proponer cambios en proyectos de otros.','Así se colabora en pandas o en numpy.')],te=['git switch','git push','git pull','-c','-u','origin','main'])
lec('Un repositorio que da gusto',[
I('Tu GitHub es tu portafolio. Quien te quiera contratar lee primero el README: qué es, qué encontraste y cómo se usa.',tb=dict(cols=['parte','ejemplo'],filas=[['Título','Ventas de una cafetería'],['Pregunta','¿Qué día conviene abrir?'],['Resultado','El sábado vende 40% más'],['Cómo usarlo','python analisis.py']],n='README.md'))],[
co('Crea README.md con el título: # Ventas de una cafetería','echo "# Ventas de una cafetería" > README.md','echo, el texto, > README.md','README en mayúsculas es la costumbre, y GitHub lo muestra solo.',pre=B),
co('Agrega al README la línea: El sábado vende 40% más','echo "El sábado vende 40% más" >> README.md','Usa >> para agregar.','El resultado, arriba y claro.',pre=B+['echo "# Ventas de una cafetería" > README.md']),
co('Guarda en requisitos.txt la palabra pandas, y haz commit de todo con: Explico cómo se usa',['echo "pandas" > requisitos.txt','git add .','git commit -m "Explico cómo se usa"'],'echo con >, luego add y commit.','En Python se acostumbra llamarlo requirements.txt.',pre=B+['echo "# Ventas" > README.md']),
ok('Ordena un README de lo más importante a lo menos.',['Qué pregunta contesta','Qué encontraste','Cómo se ejecuta','Licencia y contacto'],'Primero lo que le importa a quien lee.','La mayoría solo lee las primeras líneas.'),
el('¿Qué se ve mejor en un portafolio?','3 proyectos terminados y explicados',['3 proyectos terminados y explicados','40 a medias','Uno copiado de un curso'],'¿Cuál abrirías tú?','Kueri podría ser uno de los tuyos.'),
el('¿Cuál historia de commits da más confianza?','Agrego filtro por mes · Corrijo fechas vacías',['Agrego filtro por mes · Corrijo fechas vacías','cambios · más cambios','final · final 2'],'Se lee como un diario.','También eso revisan.')],te=['echo','>','>>','git add','git commit'])
lec('Proyecto: publicar tu análisis',[
I('Vas a llevar un análisis desde una carpeta suelta hasta GitHub, con una rama para mejorarlo.')],[
co('Convierte esta carpeta en repositorio, ignorando .env, y guarda con el mensaje: Empiezo el análisis',['git init','echo ".env" > .gitignore','git add .','git commit -m "Empiezo el análisis"'],'init, .gitignore, add y commit. En ese orden.','La contraseña nunca entró a la historia.',pre=['mkdir cafe','cd cafe','echo "CLAVE=1" > .env','echo "print(1)" > analisis.py']),
co('Conéctalo con '+U+' y súbelo.',['git remote add origin '+U,'git push -u origin main'],'git remote add origin y git push -u origin main.','Publicado.',pre=G0,nubev=1),
co('Crea la rama grafica, agrega grafica.py vacío y guárdalo con: Agrego la gráfica',['git switch -c grafica','touch grafica.py','git add .','git commit -m "Agrego la gráfica"'],'switch -c, touch, add y commit.','main sigue intacto.',pre=G0+['git remote add origin '+U,'git push -u origin main']),
co('Une grafica a main y sube.',['git switch main','git merge grafica','git push'],'Cámbiate a main, une y sube.','Mejora publicada.',pre=G0+['git remote add origin '+U,'git push -u origin main','git switch -c grafica','touch grafica.py','git add .','git commit -m "Agrego la gráfica"'],nubev=1),
el('Quieres que se vea como página web, gratis. ¿Qué usas?','GitHub Pages',['GitHub Pages','Git stash','Un correo'],'Es lo mismo que usa Kueri.','Ideal para mostrar tus gráficas.'),
co('Revisa que todo quedó guardado y arriba.','git status','git status','“Up to date” y “clean”: puedes cerrar tranquilo.',pre=G0+['git remote add origin '+U,'git push -u origin main'])],te=['git init','git add','git commit','git remote','git push','git switch','git merge','git status','echo','touch'])
JI=XX
exec(open('git_intermedio2.py').read())
L.append(dict(id='git-i-jefe',nombre='El nudo del bosque',intro=[],ej=[
co('Echaste a perder leeme.md. Recupéralo.','git restore leeme.md','git restore.','Uno menos.',pre=B+['echo "zzz" > leeme.md']),
co('Crea la rama raiz y cámbiate a ella.','git switch -c raiz','git switch -c','Terreno nuevo.',pre=B),
co('Une descuentos a main y borra esa rama.',['git merge descuentos','git branch -d descuentos'],'merge y luego branch -d.','Limpio.',pre=R3),
co('Une la rama oferta. Va a chocar.','git merge oferta','git merge oferta','Ahí está el nudo.',pre=JI),
co('Deshaz el nudo: deja cafe,40, sin marcas, y guarda con el mensaje: Suelto el nudo',['nano precios.csv','git add .','git commit -m "Suelto el nudo"'],'nano, luego git add y git commit. Deben quedar cafe,40, te,30 y pan,18.','Lo que asusta a todos, tú ya lo resuelves.',pre=JI+['git merge oferta'],edita={'precios.csv':'cafe,40\nte,30\npan,18\n'}),
co('Trae lo que subió Leo.','git pull','git pull','Al día.',pre=NL()),
co('Ignora los archivos .tmp y guarda con el mensaje: Ignoro temporales',['echo "*.tmp" > .gitignore','git add .','git commit -m "Ignoro temporales"'],'"*.tmp" dentro de .gitignore.','Limpio para siempre.',pre=B+['touch a.tmp b.tmp']),
co('Sube tu rama raiz por primera vez.','git push -u origin raiz','git push -u origin raiz','¡Git intermedio, terminado!',pre=G0+['git remote add origin '+U,'git push -u origin main','git switch -c raiz','touch r.txt','git add .','git commit -m "Echo raíces"'],nubev=1)]))
for e in L[-1]['ej']: e['te']=['git restore','git switch','git merge','git branch','git add','git commit','git pull','git push','nano','echo']
fin('git-intermedio.json')
