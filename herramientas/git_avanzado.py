from git_ayuda import *
PRE[0]='git-a-'
B=['mkdir tienda','cd tienda','git init','echo "# Tienda" > leeme.md','echo "cafe,45" > precios.csv','echo "te,30" >> precios.csv','git add .','git commit -m "Primera versión"']
B2=B+['echo "pan,18" >> precios.csv','git commit -am "Agrego el pan"'];B3=B2+['echo "borrar todo" > leeme.md','git commit -am "Rompo el leeme"']
lec('Corregir la historia',[
I('¿Un error en el último mensaje? git commit --amend lo cambia.',pre=B2,q=q('git commit --amend -m "Agrego el pan dulce"'),vi='g'),
I('git reset mueve tu rama hacia atrás. Con --soft conserva tus cambios listos. Con --hard los borra.',pre=B3,q=q('git reset --soft HEAD~1'),vi=1)],[
co('Cambia el último mensaje por: Agrego el pan dulce','git commit --amend -m "Agrego el pan dulce"','git commit --amend -m y el mensaje nuevo.','Reemplaza la última versión por una corregida.',pre=B2),
co('Olvidaste nota.txt en la última versión. Agrégalo ahí, sin cambiar el mensaje, con --no-edit.',['git add nota.txt','git commit --amend --no-edit'],'Primero git add y luego --amend --no-edit.','Como si nunca se te hubiera olvidado.',pre=B2+['echo "nota" > nota.txt']),
co('Deshaz la última versión, pero conserva sus cambios listos para guardar.','git reset --soft HEAD~1','git reset --soft HEAD~1','Suave: solo se movió la historia.',pre=B3),
co('La última versión no sirve de nada. Bórrala con todo y cambios.','git reset --hard HEAD~1','git reset --hard HEAD~1','Fuerte: úsalo solo si estás seguro.',pre=B3),
el('¿Cuándo NO debes usar --amend ni reset?','Cuando ya hiciste push y otros lo bajaron',['Cuando ya hiciste push y otros lo bajaron','Los lunes','Con archivos CSV'],'Les cambiarías la historia a los demás.','Si ya es público, usa git revert.'),
el('Hiciste reset --hard y te arrepentiste. ¿Hay esperanza?','Sí, git reflog recuerda dónde estabas',['Sí, git reflog recuerda dónde estabas','No, nunca','Solo si reinicias'],'Git guarda un diario de tus movimientos por unas semanas.','Buscas el código ahí y regresas con git reset --hard.')],te=['git add','git commit','git reset','--amend','--soft','--hard','HEAD~1'])
lec('Deshacer sin borrar',[
I('git revert crea una versión nueva que hace lo contrario de otra. No borra la historia, por eso es segura en equipo.',pre=B3,q=q('git revert HEAD --no-edit','cat leeme.md'),vi='g')],[
co('La última versión rompió el leeme y ya está publicada. Deshazla de forma segura.','git revert HEAD --no-edit','git revert HEAD --no-edit','El error y su arreglo quedan en la historia. Eso es honesto y útil.',pre=B3),
co('Deshaz la penúltima versión, la del pan.','git revert HEAD~1 --no-edit','HEAD~1 es la anterior a la última.','Quitaste una sola cosa del pasado.',pre=B2+['echo "nota" > nota.txt','git add .','git commit -m "Agrego una nota"']),
el('Un cambio publicado rompió todo. ¿Qué usas?','git revert',['git revert','git reset --hard','git init'],'Es público.','revert suma, reset resta.'),
co('¿Qué cambió entre la versión anterior y la actual? Usa git diff con HEAD~1.','git diff HEAD~1','git diff HEAD~1','Comparas con cualquier punto del pasado.',pre=B2),
co('Muestra las versiones que tocaron precios.csv.','git log --oneline precios.csv','Agrega el archivo al final de git log --oneline.','La biografía de un solo archivo.',pre=B3),
el('¿Para qué sirve git blame archivo?','Para ver quién cambió cada línea y cuándo',['Para ver quién cambió cada línea y cuándo','Para regañar a Leo','Para borrar líneas'],'Va línea por línea.','No es para culpar: es para saber a quién preguntarle.')],te=['git revert','git diff','git log','git show','HEAD','HEAD~1','--no-edit'])
ST=B+['git switch -c otra','git switch main','echo "a medias" >> precios.csv']
lec('Guardar a medias',[
I('Estás a la mitad de algo y te piden una urgencia. git stash aparta tus cambios y deja la carpeta limpia. git stash pop los regresa.',pre=ST,q=q('git stash','git status'),vi='c')],[
co('Aparta tus cambios sin hacer commit.','git stash','git stash','Tu carpeta quedó limpia y tu trabajo, a salvo.',pre=ST),
co('Ya atendiste la urgencia. Recupera lo que apartaste.','git stash pop','git stash pop','Justo donde te quedaste.',pre=ST+['git stash']),
co('Muestra la lista de lo que tienes apartado.','git stash list','git stash list','Puede haber varios, como una pila de platos.',pre=ST+['git stash -m "descuentos a medias"']),
co('Aparta tus cambios con el nombre: precios a medias','git stash -m "precios a medias"','git stash -m y el nombre.','Con nombre sabrás qué es cuando lo veas.',pre=ST),
co('Aparta lo tuyo, ve a la rama otra, regresa a main y recupéralo.',['git stash','git switch otra','git switch main','git stash pop'],'stash, dos veces switch, y stash pop.','El baile completo de la urgencia.',pre=ST,usa='switch otra',mu='Falta pasar por la rama otra.'),
el('¿Cuándo es mejor un commit en una rama que un stash?','Cuando tardarás días en volver',['Cuando tardarás días en volver','Para 5 minutos','Nunca'],'Lo apartado se olvida fácil.','stash es una pausa corta, no un cajón.')],te=['git stash','git switch','git status','pop','list'])
RB=B+['git switch -c idea','echo "uno" > uno.txt','git add .','git commit -m "Idea uno"','echo "dos" > dos.txt','git add .','git commit -m "Idea dos"','git switch main','echo "pan,18" >> precios.csv','git commit -am "Agrego el pan"']
lec('Historia en línea recta',[
I('git rebase toma tus versiones y las vuelve a poner encima de lo más nuevo de main. La historia queda recta, sin cruces.',pre=RB+['git switch idea'],q=q('git rebase main'),vi='g'),
I('git cherry-pick copia una sola versión de otra rama a la tuya.',pre=RB,q=q('git cherry-pick idea'),vi='g')],[
co('Estás en idea. Ponla encima de lo nuevo de main.','git rebase main','git rebase main','Compara el dibujo: ya no hay bifurcación.',pre=RB+['git switch idea']),
co('Ahora únela a main. Será una línea recta.',['git switch main','git merge idea'],'switch main y merge idea.','Fast-forward, sin versión extra.',pre=RB+['git switch idea','git rebase main']),
co('Solo quieres en main la última versión de idea, no las dos.','git cherry-pick idea','git cherry-pick idea copia la última de esa rama.','Como escoger una cereza.',pre=RB),
el('¿Cuál es la regla de oro del rebase?','No hacerlo en ramas que otros ya usan',['No hacerlo en ramas que otros ya usan','Hacerlo cada hora','Solo en main'],'El rebase crea versiones nuevas.','En tu rama, sin problema. En la de todos, no.'),
el('¿merge o rebase?','merge conserva la historia real y rebase la deja recta',['merge conserva la historia real y rebase la deja recta','Son idénticos','rebase borra archivos'],'Los archivos terminan iguales.','Cada equipo elige. Pregunta la costumbre del tuyo.'),
co('Trae lo nuevo de main a tu rama idea, conservando la bifurcación.','git merge main','Con merge también se puede.','La alternativa a rebase.',pre=RB+['git switch idea'])],te=['git rebase','git merge','git switch','git cherry-pick','main'])
lec('Marcar versiones',[
I('Una etiqueta marca un punto importante: la entrega de un proyecto o el modelo que se publicó. git tag la pone.',pre=B2,q=q('git tag v1.0'),vi='g'),
I('Los números dicen qué tan grande fue el cambio.',tb=dict(cols=['cambio','de 1.4.2 a'],filas=[['arreglo pequeño','1.4.3'],['algo nuevo','1.5.0'],['algo que rompe lo anterior','2.0.0']],n='Versión mayor . menor . arreglo'))],[
co('Marca este punto como v1.0','git tag v1.0','git tag y el nombre.','Ahora puedes hablar de “la v1.0”.',pre=B2),
co('Marca v2.0 con el mensaje: Entrega final. Usa -a y -m.','git tag -a v2.0 -m "Entrega final"','git tag -a v2.0 -m y el mensaje.','Guarda también quién y cuándo.',pre=B2+['git tag v1.0 HEAD~1']),
co('Compara la v1.0 con lo actual.','git diff v1.0','git diff y la etiqueta.','¿Qué cambió desde la entrega?',pre=B+['git tag v1.0','echo "pan,18" >> precios.csv','git commit -am "Agrego el pan"']),
co('Sube tu etiqueta v1.0 a GitHub.','git push origin v1.0','git push origin y la etiqueta.','Las etiquetas no suben solas.',pre=['nube https://github.com/ana/tienda']+B+['git remote add origin https://github.com/ana/tienda.git','git push -u origin main','git tag v1.0']),
el('Tu paquete va en la 1.4.2 y corriges un error pequeño. ¿Cuál sigue?','1.4.3',['1.4.3','1.5.0','2.0.0'],'Solo cambia el último número.','Se llama versionado semántico.'),
el('¿Por qué etiquetar el código de un modelo publicado?','Para poder repetir exactamente ese resultado',['Para poder repetir exactamente ese resultado','Para que corra más rápido','Es obligatorio'],'Alguien preguntará cómo se obtuvo.','Reproducible: la palabra favorita de la ciencia.')],te=['git tag','git diff','git push','git log','origin','-a','-m'])
CM=['mkdir -p datos/2025 datos/2026','touch datos/2025/enero.csv datos/2025/notas.txt datos/2026/enero.csv datos/2026/febrero.csv','touch a.csv b.csv leeme.md','echo "fecha,venta" > ene.txt','echo "1,20" >> ene.txt']
lec('Comodines y find',[
I('El asterisco significa “cualquier cosa”. *.csv son todos los que terminan en .csv.',pre=CM,q=q('ls *.csv','ls datos/2026/*.csv')),
I('find busca en una carpeta y en todas las de adentro.',pre=CM,q=q('find . -name "enero.csv"'))],[
co('Muestra solo los .csv de esta carpeta.','ls *.csv','ls *.csv','Dos de cuatro archivos.',pre=CM,vi=0),
co('Mueve todos los .csv de aquí a la carpeta datos.','mv *.csv datos','mv *.csv datos','Podrían ser mil y sería igual de rápido.',pre=CM),
co('Encuentra todos los .csv, estén donde estén.','find . -name "*.csv"','find . -name "*.csv" El punto significa “desde aquí”.','Las comillas evitan que la terminal cambie el asterisco antes.',pre=CM),
co('¿Cuántos .csv hay en total? Une find con wc -l.','find . -name "*.csv" | wc -l','find, tubería y wc -l.','Cinco.',pre=CM),
co('Borra todos los .csv de esta carpeta, no los de datos.','rm *.csv','rm *.csv','Antes de un rm con asterisco, prueba el mismo patrón con ls.',pre=CM),
el('¿Qué hace ls datos/*/enero.csv?','Busca enero.csv en cada subcarpeta de datos',['Busca enero.csv en cada subcarpeta de datos','Borra enero.csv','Marca error'],'El * ocupa el lugar de 2025 y 2026.','Un asterisco puede ir en medio del camino.')],te=['ls','mv','rm','find','wc','-name','-l','|','"*.csv"','*.csv'])
GU=['echo "ana,CDMX" > ventas.csv','echo "leo,Puebla" >> ventas.csv','echo "eva,CDMX" >> ventas.csv']
lec('Guiones que trabajan solos',[
I('Un guion es un archivo con comandos. bash lo ejecuta de arriba a abajo. $1 es lo primero que le pases.',pre=['echo \'echo "Hola $1"\' > saluda.sh'],q=q('cat saluda.sh','bash saluda.sh Ana')),
I('Con for repites algo por cada archivo. Es el ciclo que ya conoces de Python.',pre=['touch ene.csv feb.csv'],q=q('for f in *.csv; do echo "Leyendo $f"; done'))],[
co('Ejecuta el guion resumen.sh.','bash resumen.sh','bash y el nombre.','Dos comandos con uno solo.',pre=GU+['echo "wc -l ventas.csv" > resumen.sh','echo "head -n 1 ventas.csv" >> resumen.sh']),
co('Crea un guion cuenta.sh que contenga: wc -l ventas.csv. Luego ejecútalo.',['echo "wc -l ventas.csv" > cuenta.sh','bash cuenta.sh'],'echo "…" > cuenta.sh y luego bash cuenta.sh.','Lo escribes una vez y lo usas siempre.',pre=GU,ver=1),
co('Pásale Puebla al guion busca.sh.','bash busca.sh Puebla','El dato va después del nombre: bash busca.sh Puebla','Dentro del guion, $1 vale Puebla.',pre=GU+["echo 'grep $1 ventas.csv' > busca.sh"]),
co('Dale permiso de ejecutarse a resumen.sh y ejecútalo con ./',['chmod +x resumen.sh','./resumen.sh'],'chmod +x resumen.sh y luego ./resumen.sh','./ significa “el que está aquí”.',pre=GU+['echo "wc -l ventas.csv" > resumen.sh'],ver=1,usa=r'^\./',mu='Ahora ejecútalo con ./resumen.sh'),
co('Con un for, escribe el nombre de cada .csv de la carpeta.','for f in *.csv; do echo $f; done','for f in *.csv; do echo $f; done','El molde para procesar cien archivos.',pre=GU+['touch ene.csv feb.csv']),
el('¿Cuándo es mejor Python que un guion de terminal?','Cuando hay cálculos o lógica más larga',['Cuando hay cálculos o lógica más larga','Siempre','Para mover archivos'],'La terminal brilla juntando programas.','Y desde un guion puedes llamar a Python.')],te=['bash','echo','chmod','for','cat','+x','>','*.csv'])
AU=['mkdir -p analisis/datos','cd analisis','git init','echo "producto,venta" > datos/ene.csv','echo "cafe,120" >> datos/ene.csv','echo "producto,venta" > datos/feb.csv','echo "te,80" >> datos/feb.csv','git add .','git commit -m "Datos crudos"']
lec('Proyecto: que corra solo',[
I('cron ejecuta un guion a cierta hora, y GitHub Actions lo hace en la nube cada vez que subes algo. Así se automatiza un reporte.',tb=dict(cols=['cron','cuándo'],filas=[['0 8 * * *','diario a las 8:00'],['0 8 * * 1','los lunes a las 8:00'],['0 0 1 * *','el día 1 de cada mes']],n='minuto hora día mes semana'))],[
co('Junta los datos de los dos meses en todo.csv, sin los títulos. Usa grep -hv venta datos/*.csv','grep -hv venta datos/*.csv > todo.csv','Escribe el comando y guárdalo con > todo.csv','-v quita los títulos y -h quita el nombre del archivo.',pre=AU),
co('Guarda ese paso como guion: crea junta.sh con el texto wc -l datos/ene.csv, y dale permiso de ejecutarse.',['echo "wc -l datos/ene.csv" > junta.sh','chmod +x junta.sh'],'echo "…" > junta.sh y chmod +x junta.sh','Listo para programarse.',pre=AU),
el('¿Qué significa 0 7 * * 1 en cron?','Los lunes a las 7:00',['Los lunes a las 7:00','Cada 7 minutos','El 7 de enero'],'minuto 0, hora 7, cualquier día y mes, lunes.','Tu reporte estará listo antes del café.'),
el('¿Qué hace GitHub Actions?','Ejecuta tareas en la nube cuando pasa algo en tu repositorio',['Ejecuta tareas en la nube cuando pasa algo en tu repositorio','Dibuja gráficas','Guarda contraseñas en público'],'Por ejemplo, al hacer push.','Puede probar tu código o publicar tu página sola.'),
co('Entrega: guarda todo con el mensaje Automatizo el reporte, y marca v1.0.',['git add .','git commit -m "Automatizo el reporte"','git tag v1.0'],'add, commit y tag.','Código, datos y versión: un proyecto profesional.',pre=AU+['echo "wc -l datos/ene.csv" > junta.sh']),
ok('Ordena un reporte automático.',['cron lo despierta','El guion junta los datos','Python hace la gráfica','Se publica el resultado'],'Primero algo lo despierta.','Terminal, Git y Python trabajando juntos.')],te=['grep','echo','chmod','git add','git commit','git tag','>','+x'])
exec(open('git_avanzado2.py').read())
L.append(dict(id='git-a-jefe',nombre='La biblioteca del tiempo',intro=[],ej=[
co('Corrige el último mensaje. Debe decir: Agrego el pan dulce','git commit --amend -m "Agrego el pan dulce"','--amend -m','Arreglado.',pre=B2),
co('La última versión está publicada y rompió algo. Deshazla sin borrar la historia.','git revert HEAD --no-edit','git revert HEAD --no-edit','Como profesional.',pre=B3),
co('Aparta lo que tienes a medias.','git stash','git stash','Limpio.',pre=ST),
co('Pon tu rama idea encima de main.','git rebase main','git rebase main','Recta.',pre=RB+['git switch idea']),
co('Trae a main solo la última versión de idea.','git cherry-pick idea','git cherry-pick','Una cereza.',pre=RB),
co('¿Cuántos .csv hay en todas las carpetas?','find . -name "*.csv" | wc -l','find con wc -l.','Cinco.',pre=CM),
co('Quita del todo la última versión, que nunca se publicó.','git reset --hard HEAD~1','git reset --hard HEAD~1','Sin rastro.',pre=B3),
co('Marca este momento como v3.0','git tag v3.0','git tag','¡Completaste Git y terminal, y con esto la primera galaxia!',pre=B2)]))
for e in L[-1]['ej']: e['te']=['git commit','git revert','git reset','git stash','git rebase','git cherry-pick','git tag','find','wc','HEAD','HEAD~1']
fin('git-avanzado.json')
