"""Deep learning, básico: 25 lecciones."""
from dl_ayuda import *
PRE[0]='dl-b-'
UNO=[[0,0,1,0,0],[0,1,1,0,0],[0,0,1,0,0],[0,0,1,0,0],[0,1,1,1,0]]
XOR=[[1,1,0],[1.5,1.6,0],[.8,1.7,0],[8,8,0],[8.5,7.4,0],[7.6,8.6,0],[1,8,1],[1.6,7.5,1],[.9,8.6,1],[8,1,1],[8.6,1.5,1],[7.5,.9,1]]

lec('Aprender a ver',[
T('Para la computadora, una foto es una tabla de números. ¿Cómo escribirías reglas para reconocer un 1 escrito a mano? Todos lo hacen distinto.',graf=px(UNO,'Un “1” de 5 por 5',num=1)),
T('En vez de reglas, le damos miles de ejemplos y una red que se ajusta sola. Muchas capas de cuentas sencillas: por eso se llama aprendizaje profundo.',graf=rd([4,6,6,3],'Capas y más capas',et=['entrada','','','respuesta']))],[
el('¿Qué recibe la red cuando le das una foto?','Números',['Números','Colores que entiende','Palabras'],'Todo se convierte en...','Cada punto es un número: qué tan claro es.'),
nu('Una foto en blanco y negro de 28 por 28. ¿Cuántos números son?',784,'28*28','Filas por columnas.','Y a color son tres veces más: rojo, verde y azul.'),
el('¿Quién decide las reglas en deep learning?','La red, a partir de ejemplos',['La red, a partir de ejemplos','El programador','El usuario'],'¿Qué le damos?','Tú eliges la forma de la red y los ejemplos.'),
el('¿Cuándo NO conviene?','Tengo 80 filas en Excel',['Tengo 80 filas en Excel','Tengo un millón de fotos','Quiero entender audio'],'¿Cuántos ejemplos necesita?','Con tablas pequeñas ganan los modelos que ya conoces.'),
to('Toca la neurona de salida.',7,'la de la derecha',rd([3,4,1],et=['entrada','oculta','salida']),'La última, a la derecha.','Ahí sale la respuesta. Las de en medio se llaman ocultas.'),
el('¿Qué quiere decir “profundo”?','Que tiene varias capas',['Que tiene varias capas','Que es difícil','Que piensa mucho'],'Cuenta de izquierda a derecha.','Cada capa trabaja con lo que encontró la anterior.')])

lec('Una neurona',[
T('Una neurona multiplica cada dato por un peso y suma todo. El peso dice cuánto importa ese dato. Peso negativo: le resta.',graf=rd([2,1],'3 × 0.8 + 2 × −0.5 = 1.4',n=[['horas','fiestas'],['puntos']],w=[[[.8,-.5]]],nw=1,v=[[3,2],[1.4]])),
Y('Es el producto punto que viste en Matemáticas.','import numpy as np\nx = np.array([3, 2])\nw = np.array([0.8, -0.5])\nprint((x * w).sum())\nprint(x @ w)')],[
nu('Datos 4 y 1, pesos 0.5 y 2. ¿Qué suma la neurona?',4,'4*.5+1*2','2 más 2.','Multiplica en parejas y suma.'),
py(w,'x y w ya existen. Muestra la suma pesada con @.','print(x @ w)','x arroba w.','El corazón de una neurona, en una línea.',**A('x = np.array([4, 1])\nw = np.array([0.5, 2.0])','x = np.array([1, 0])\nw = np.array([3.0, 9.0])')),
el('El peso de “fiestas” es −0.5. ¿Qué dice?','Más fiestas bajan los puntos',['Más fiestas bajan los puntos','No importan las fiestas','Más fiestas suben los puntos'],'Fíjate en el signo.','El signo dice hacia dónde y el tamaño cuánto.'),
el('Un dato tiene peso 0. ¿Qué pasa si lo cambias?','Nada',['Nada','Cambia mucho'],'Cualquier cosa por cero...','La red aprende a ignorar lo que no sirve.'),
py(p,'¿Qué muestra?','print(x * w)','Multiplica en parejas, todavía sin sumar.','Aún falta el .sum().',antes=NP+'x = np.array([2, 5])\nw = np.array([3, 1])',op=['[6 5]','11','[5 6]']),
mo('Mueve el peso de “horas” hasta que la neurona dé 5.','k',[0,3,.5,.5],[['=k','peso','',1],['=2*k+1','resultado','',1]],['=2*k+1',4.9,5.1],'2',rd([2,1],n=[['horas','sueño'],['puntos']],w=[[['k',.5]]],nw=1,v=[[2,2],['2*k+1']]),'2 × peso + 1.','Entrenar es esto: mover pesos hasta que salga lo correcto.',ctl='Peso')])

lec('El punto de partida',[
T('A la suma se le agrega un número fijo: el sesgo, o bias. Es con lo que empiezas aunque todos los datos sean cero, como el banderazo del taxi.',graf=fu('2*x+3',[0,6],[0,16],'Taxi: 2 por km, más 3 de banderazo',pts=[[0,None,'inicio']])),
Y('Con datos en cero queda solo el sesgo.','import numpy as np\ndef neurona(x, w, b):\n    return x @ w + b\n\nw, b = np.array([2.0, 1.0]), 3\nprint(neurona(np.array([0, 0]), w, b))\nprint(neurona(np.array([4, 1]), w, b))')],[
nu('w = 2, b = 3, x = 5. ¿Cuánto da?',13,'2*5+3','10 más 3.','Una recta de toda la vida.'),
py(w,'Escribe neurona(x, w, b) que regrese x @ w + b. Muestra neurona(x, w, 1).','def neurona(x, w, b):\n    return x @ w + b\nprint(neurona(x, w, 1))','return x @ w + b','La pieza con la que se arma todo lo demás.',**A('x = np.array([1.0, 2.0])\nw = np.array([3.0, 0.5])','x = np.array([0.0, 0.0])\nw = np.array([3.0, 0.5])')),
el('Todos los datos son 0. ¿Qué responde la neurona?','El sesgo',['El sesgo','0','Un error'],'0 por lo que sea, más b.','Sin sesgo, siempre tendría que pasar por cero.'),
nu('Una neurona con 10 datos de entrada. ¿Cuántos números aprende?',11,'10+1','Un peso por dato y...','10 pesos y 1 sesgo.'),
el('¿Qué hace el sesgo con la recta?','La sube o la baja',['La sube o la baja','La inclina','La dobla'],'¿Cambia la pendiente?','El peso inclina y el sesgo mueve.'),
py(b,'Calcula varias neuronas con distinto sesgo.','for b in [0, 1, 2]:\n    print(x @ w + b)','Un for con la cuenta adentro.','Misma forma, tres alturas.',**A('x = np.array([1, 1])\nw = np.array([2, 3])','x = np.array([0, 1])\nw = np.array([2, 3])'),bl=['    print(x @ w + b)','for b in [0, 1, 2]:','    print(x + w)'],lin=True)])

lec('Encender o no',[
T('Después de sumar, la neurona pasa por una activación. La más usada es ReLU: si es negativo, 0; si no, lo deja igual.',graf=fu('max(0,x)',[-4,4],[-1,4.2],'ReLU')),
T('La sigmoide aplasta cualquier número entre 0 y 1. Sirve para probabilidades.',graf=fu('1/(1+exp(-x))',[-6,6],[-.1,1.1],'Sigmoide'))],[
nu('relu(−7) = ',0,'0','¿Es negativo?','Apagada.'),
nu('relu(3.5) = ',3.5,'3.5','¿Es positivo?','Pasa tal cual.'),
py(w,'Escribe relu(x) con np.maximum(0, x) y muestra relu(z).','def relu(x):\n    return np.maximum(0, x)\nprint(relu(z))','np.maximum(0, x)','Una función clave para el deep learning, y cabe en un renglón.',**A('z = np.array([-2.0, 0.5, 3.0])','z = np.array([-1.0, -9.0])')),
el('sigmoide(0) = ','0.5',['0.5','0','1'],'A la mitad de la curva.','Cero quiere decir “ni idea”.'),
el('Sin activación, 50 capas juntas equivalen a...','Una sola capa',['Una sola capa','50 veces más poder'],'Una recta dentro de otra recta es...','Otra recta. La activación es lo que permite curvas.'),
py(c,'¿Cuál deja el resultado entre 0 y 1?','def f(x):\n    return 1 / (1 + np.exp(-x))\nprint(f(z).round(2))','Es la fórmula de la sigmoide.','Con −4 casi 0 y con 4 casi 1.',q='def f(x):\n    return 1 / (1 + np.___(-x))\nprint(f(z).round(2))',op=['exp','abs','sum'],**A('z = np.array([-4.0, 0.0, 4.0])','z = np.array([1.0, 2.0])'))])

lec('Una neurona decide',[
T('Con dos datos, una neurona dibuja una recta. De un lado dice sí y del otro no. Aprender es acomodar esa recta.',graf=zo([[2,3,0],[1,5,0],[3,2,0],[2,6,0],[7,6,1],[8,4,1],[6,8,1],[9,7,1]],[0,10],[0,10],['reprueba','pasa'],'Estudio y sueño',f='x+y>10',ex='horas de estudio',ey='horas de sueño')),
Y('Suma, activa y decide.','import numpy as np\ndef sig(z):\n    return 1 / (1 + np.exp(-z))\n\nw, b = np.array([1.0, 1.0]), -10\nfor x in [[2, 3], [7, 6]]:\n    p = sig(np.array(x) @ w + b)\n    print(x, round(p, 3), "pasa" if p > 0.5 else "reprueba")')],[
el('La neurona da 0.93. Con corte en 0.5, ¿qué dice?','Pasa',['Pasa','Reprueba'],'¿Es mayor que 0.5?','Y está bastante segura.'),
nu('w = [1, 1], b = −10, x = [6, 5]. ¿Cuánto da antes de la sigmoide?',1,'6+5-10','11 menos 10.','Positivo: del lado de “pasa”.'),
el('Justo sobre la recta, la sigmoide da...','0.5',['0.5','1','0'],'La suma vale cero ahí.','La frontera es donde no sabe.'),
py(w,'Muestra True donde p es mayor que 0.5.','print(p > 0.5)','Compara el arreglo completo.','Tres decisiones de un golpe.',**A('p = np.array([0.93, 0.2, 0.51])','p = np.array([0.5, 0.6])')),
mo('Mueve el sesgo hasta separar bien los dos grupos.','k',[-16,-2,1,-3],[['=k','sesgo','',0],['aciertos','aciertos','%',0]],['aciertos',99.9,100.1],'-10',zo([[2,3,0],[1,5,0],[3,2,0],[2,6,0],[4,4,0],[7,6,1],[8,4,1],[6,8,1],[9,7,1],[5,7,1]],[0,10],[0,10],['no','sí'],f='x+y+k>0',k=-3),'La recta se recorre al cambiar b.','Ya entrenaste una neurona a mano.',ctl='Sesgo'),
el('¿Cómo se llama en Machine learning una neurona con sigmoide?','Regresión logística',['Regresión logística','Árbol','K-means'],'La usaste en básico.','Exacto: ya conocías las redes de una neurona.')])

lec('Lo que una sola no puede',[
T('Paga menos si llevas pan o café, pero no los dos. Los grupos quedan en esquinas opuestas: ninguna recta los separa.',graf=zo(XOR,[0,10],[0,10],['sin descuento','con descuento'],'Esquinas contrarias')),
T('Con dos neuronas hay dos rectas, y otra neurona las combina. Así aparecen formas nuevas.',graf=zo(XOR,[0,10],[0,10],['sin descuento','con descuento'],'Dos rectas juntas',f='(x+y>6)&&(x+y<13)'))],[
el('¿Cuántas rectas necesitas para separar esas esquinas?','Dos',['Dos','Una','Ninguna'],'Intenta con una regla.','En 1969 este problema casi mata a las redes neuronales.'),
mo('Intenta con una recta. ¿Hasta cuántos aciertos llegas? Busca el mejor.','k',[0,18,1,1],[['=k','posición','',0],['aciertos','aciertos','%',0]],['aciertos',74,76],'6, por ejemplo',zo(XOR,[0,10],[0,10],['no','sí'],f='x+y>k',k=1),'Entre las esquinas de abajo y las del centro.','75% es el techo con una sola recta.',ctl='Recta'),
el('¿Cuál es la solución?','Agregar una capa en medio',['Agregar una capa en medio','Más datos','Más épocas'],'¿Le falta esfuerzo o le falta forma?','Más datos no arreglan un modelo demasiado simple.'),
py(w,'Con a y b (0 o 1), muestra 1 si son distintos y 0 si son iguales, para todo el arreglo. Usa (a != b).astype(int).','print((a != b).astype(int))','a != b, y a enteros.','Se llama XOR: uno u otro, no los dos.',**A('a = np.array([0, 0, 1, 1])\nb = np.array([0, 1, 0, 1])','a = np.array([1, 1])\nb = np.array([1, 0])')),
to('Toca la neurona oculta.',2,'la de en medio',rd([2,1,1],n=[['pan','café'],None,['descuento']]),'Ni la entrada ni la salida.','Con una sola oculta hay una recta. Con dos, ya hay dos.'),
nu('Esta red: 2 entradas, 2 ocultas, 1 salida. ¿Cuántos números aprende, con sesgos?',9,'2*2+2+2*1+1','Primera capa: 4 + 2. Segunda: 2 + 1.','Seis más tres.',graf=rd([2,2,1]))])

lec('Una capa es una matriz',[
T('Varias neuronas con los mismos datos forman una capa. Sus pesos caben en una matriz: un renglón por neurona.',graf=rd([2,3],'2 datos, 3 neuronas',n=[['x₁','x₂'],['a','b','c']],et=['datos','capa'])),
Y('Una sola multiplicación calcula toda la capa.','import numpy as np\nW = np.array([[1, 0], [0, 1], [1, 1]])\nb = np.array([0, 0, -1])\nx = np.array([2, 5])\nprint(W @ x + b)')],[
nu('Una capa recibe 4 datos y tiene 8 neuronas. ¿Cuántos pesos tiene, sin sesgos?',32,'4*8','Cada neurona mira los 4.','Y 8 sesgos más: 40 en total.'),
py(w,'Muestra la salida de la capa: W @ x + b.','print(W @ x + b)','Matriz por vector, más sesgos.','Tres neuronas en una cuenta.',**A('W = np.array([[1, 2], [0, 3], [-1, 1]])\nx = np.array([2, 1])\nb = np.array([0, 1, 0])','W = np.array([[1, 1]])\nx = np.array([4, 5])\nb = np.array([1])')),
el('W mide (8, 4). ¿Cuántos datos debe tener x?','4',['4','8','32'],'Las columnas de W.','Columnas: lo que entra. Renglones: lo que sale.'),
el('¿Por qué se usan tarjetas gráficas?','Multiplican matrices enormes muy rápido',['Multiplican matrices enormes muy rápido','Para ver la red','Guardan más datos'],'¿Qué cuenta se repite?','Los videojuegos y las redes hacen la misma cuenta.'),
py(b,'Una capa completa: suma pesada y luego ReLU.','z = W @ x + b\nh = np.maximum(0, z)\nprint(h)','Primero suma, después activa.','Suma, activa, repite. Eso es una red.',**A('W = np.array([[1, -1], [2, 0]])\nx = np.array([1, 3])\nb = np.array([0, 1])','W = np.array([[1, 1]])\nx = np.array([1, 3])\nb = np.array([-9])'),bl=['print(h)','h = np.maximum(0, z)','z = W @ x + b','z = W + x'],lin=True),
py(x,'Las medidas no embonan. Corrige el orden de la multiplicación.','print(W @ x)','Matriz primero.','(3, 2) por (2,) da (3,).',q='print(x @ W)',**A('W = np.array([[1, 2], [3, 4], [5, 6]])\nx = np.array([1, 1])','W = np.array([[1, 0], [0, 2], [5, 6]])\nx = np.array([1, 1])'))])

lec('Capas sobre capas',[
T('La salida de una capa es la entrada de la siguiente. En una red que ve caras, la primera encuentra bordes; la segunda, ojos y bocas; la tercera, caras.',tb=tb(['capa','encuentra'],[['1','líneas y manchas'],['2','ojos, narices, orejas'],['3','caras completas']],'De lo simple a lo complejo')),
Y('Recorrerla de entrada a salida se llama paso hacia adelante, o forward.','import numpy as np\nW1 = np.array([[1, 1], [1, 1]]); b1 = np.array([0, -1])\nW2 = np.array([1, -2])\nfor x in [[0, 0], [0, 1], [1, 0], [1, 1]]:\n    h = np.maximum(0, W1 @ np.array(x) + b1)\n    print(x, "→", W2 @ h)')],[
el('¿Qué resolvió esa red de 3 neuronas?','El “uno u otro, no los dos”',['El “uno u otro, no los dos”','Una suma','Nada'],'Mira qué salió con [1, 1].','Lo que una sola neurona no podía.'),
ok('Ordena el camino de un dato.',['Entrada','Suma pesada','Activación','Siguiente capa','Salida'],'De izquierda a derecha.','Forward: siempre en ese orden.'),
py(w,'h es la salida de la capa 1. Muestra la salida final: W2 @ h + b2.','print(W2 @ h + b2)','La segunda capa recibe h.','h de hidden: oculta.',**A('h = np.array([2.0, 0.0, 1.0])\nW2 = np.array([1.0, 5.0, -1.0])\nb2 = 0.5','h = np.array([1.0, 1.0, 1.0])\nW2 = np.array([1.0, 5.0, -1.0])\nb2 = 0.0')),
nu('Red de 3 → 5 → 2. ¿Cuántos números aprende, con sesgos?',32,'3*5+5+5*2+2','20 y 12.','Se cuentan capa por capa.',graf=rd([3,5,2])),
el('Tu red tiene 3 neuronas y no alcanza. ¿Qué pruebas?','Más neuronas o una capa más',['Más neuronas o una capa más','Quitar la activación'],'¿Qué le da más formas?','Empieza chico y crece solo si hace falta.'),
el('¿Quién le dijo a la capa 2 que buscara ojos?','Nadie: lo descubrió porque ayudaba',['Nadie: lo descubrió porque ayudaba','El programador','El usuario'],'¿Qué le diste? Fotos y respuestas.','Lo más bonito de las redes: inventan sus propias columnas.')])

lec('¿Qué tan mal voy?',[
T('La pérdida, o loss, es un solo número que dice qué tan mal responde la red. Para números se usa el promedio de los errores al cuadrado.',tb=tb(['real','dijo','error²'],[['10','8','4'],['5','5','0'],['7','10','9'],['','promedio','4.33']],'Error cuadrático medio')),
Y('Aprender es bajar ese número.','import numpy as np\nreal = np.array([10, 5, 7])\ndijo = np.array([8, 5, 10])\nprint(((dijo - real) ** 2).mean().round(2))')],[
nu('Errores de 1, −1 y 2. ¿Cuál es el error cuadrático medio?',2,'(1+1+4)/3','1 + 1 + 4 = 6.','Al cuadrado ya no importa el signo.'),
el('¿Qué castiga más el cuadrado?','Un error grande',['Un error grande','Muchos chiquitos'],'10² contra 1².','Uno de 10 duele como cien de 1.'),
py(w,'Muestra el error cuadrático medio entre dijo y real.','print(((dijo - real) ** 2).mean())','Resta, cuadrado, promedio.','MSE: lo verás en todos lados.',**A('real = np.array([3.0, 5.0])\ndijo = np.array([4.0, 2.0])','real = np.array([1.0, 1.0])\ndijo = np.array([1.0, 1.0])')),
el('La pérdida pasó de 0.9 a 0.2. ¿Qué pasó?','La red mejoró',['La red mejoró','Empeoró'],'¿Queremos mucha pérdida?','Menos es mejor. Siempre.'),
to('Toca el momento en que la red deja de mejorar.',3,'época 40',li(['1','10','20','40','60','80'],[2.4,1.2,.6,.3,.3,.3],'Pérdida por época'),'¿Dónde se aplana?','Entrenar más ya no cambia nada.'),
el('Dos redes: pérdida 0.30 con aciertos 88% y pérdida 0.45 con aciertos 88%. ¿Cuál prefieres?','La de 0.30: está más segura cuando acierta',['La de 0.30: está más segura cuando acierta','Da igual'],'La pérdida ve más que los aciertos.','Mide también qué tan convencida estaba.')])

lec('Bajar la montaña',[
T('Estás en un cerro con neblina y quieres llegar al fondo. Sientes hacia dónde baja el piso y das un paso. Esa inclinación es el gradiente.',graf=fu('(x-3)**2+1',[-1,7],[0,17],'Pérdida según el peso',pts=[[6,None,'aquí']],ex='peso')),
Y('Restar el gradiente por un paso chiquito, muchas veces.','w = 6.0\nfor i in range(5):\n    grad = 2 * (w - 3)\n    w = w - 0.2 * grad\n    print(i, round(w, 3))')],[
el('El gradiente es positivo. ¿Hacia dónde mueves el peso?','Hacia abajo: lo restas',['Hacia abajo: lo restas','Hacia arriba'],'Positivo: el error sube si el peso sube.','Siempre en contra del gradiente.'),
nu('w = 5, gradiente = 4, tasa = 0.1. ¿Cuál es el nuevo w?',4.6,'5-.1*4','5 menos 0.4.','Esta cuenta se repite millones de veces.'),
mo('Mueve la tasa de aprendizaje hasta llegar al fondo, x = 3, en un paso desde x = 6.','k',[.1,.9,.1,.1],[['=k','tasa','',1],['=6-k*2*(6-3)','llegas a','',1]],['=6-k*2*(6-3)',2.95,3.05],'0.5',fu('(x-3)**2+1',[-1,7],[0,17],k=.1,pts=[[6,None,'antes'],['6-k*6',None,'después']],ex='peso'),'Prueba con pasos más largos.','Con más de 0.5 te pasas del otro lado.',ctl='Tasa'),
el('La tasa es muy grande. ¿Qué pasa?','Brinca de lado a lado y puede explotar',['Brinca de lado a lado y puede explotar','Aprende mejor','Nada'],'Pasos de gigante en un valle angosto.','La pérdida sube en vez de bajar: baja la tasa.'),
py(b,'Baja 50 pasos con tasa 0.1.','for i in range(50):\n    grad = 2 * (w - 3)\n    w = w - 0.1 * grad\nprint(round(w, 2))','Calcula la inclinación y da el paso.','Llegó solo a 3.',**S('w = 10.0','w = -4.0'),bl=['print(round(w, 2))','    w = w - 0.1 * grad','    grad = 2 * (w - 3)','for i in range(50):','    w = w + 0.1 * grad'],lin=True),
to('¿Cuál curva tiene la tasa demasiado grande? Toca su último punto.',5,'sube al final',li(['1','2','3','4','5','6'],[1,.8,1.1,.9,1.6,2.8],'Pérdida'),'El punto más alto, a la derecha.','Cuando la veas subir así, divide la tasa entre 10.')])

lec('De atrás hacia adelante',[
T('¿Cuánta culpa tiene cada peso? Se empieza por el error final y se reparte hacia atrás, capa por capa. Se llama backpropagation.',graf=rd([2,3,1],'La culpa viaja hacia la izquierda',et=['','','error'],on=2)),
Y('Cada paso multiplica la culpa que llega por su propia inclinación: la regla de la cadena.','x, w, real = 2.0, 3.0, 10.0\ndijo = x * w\nerror = (dijo - real) ** 2\nd_dijo = 2 * (dijo - real)\nd_w = d_dijo * x\nprint("error", error, "| gradiente de w", d_w)\nw = w - 0.1 * d_w\nprint("nuevo error", round((x * w - real) ** 2, 3))')],[
nu('dijo = 6, real = 10. ¿Cuánto vale 2 × (dijo − real)?',-8,'2*(6-10)','Negativo: se quedó corto.','El error baja si dijo sube.',neg=1),
nu('Llega una culpa de −8 y x = 2. ¿Cuál es el gradiente de w?',-16,'-8*2','Multiplica.','Regla de la cadena, en una línea.',neg=1),
el('Gradiente de w = −16. ¿Qué debe hacer w?','Subir',['Subir','Bajar'],'Restar un negativo es...','Dijo 6 y eran 10: hacía falta más peso.'),
py(w,'Calcula y muestra el gradiente de w: 2 * (x * w - real) * x.','print(2 * (x * w - real) * x)','Culpa por x.','Lo que PyTorch hará por ti con millones de pesos.',**S('x, w, real = 3.0, 2.0, 5.0','x, w, real = 1.0, 1.0, 4.0')),
el('Una entrada vale 0. ¿Cuánto cambia su peso en este ejemplo?','Nada',['Nada','Mucho'],'culpa × 0.','No tuvo culpa de nada.'),
ok('Ordena un paso de entrenamiento.',['Predecir','Medir la pérdida','Repartir la culpa hacia atrás','Mover los pesos'],'Adelante, medir, atrás, mover.','Grábatelo. Todo lo demás son detalles.')])

lec('Entrenar desde cero',[
T('Junta todo: una neurona que descubre cuánto cobra un taxi viendo viajes. Nadie le dice la tarifa.',tb=tb(['km','cobró'],[['1','13'],['3','19'],['5','25'],['10','40']],'Viajes')),
Y('Empieza en cero y se corrige 2,000 veces.','import numpy as np\nx = np.array([1, 3, 5, 10.0])\ny = np.array([13, 19, 25, 40.0])\nw = b = 0.0\nfor i in range(2000):\n    e = w * x + b - y\n    w -= 0.02 * 2 * (e * x).mean()\n    b -= 0.02 * 2 * e.mean()\nprint(round(w, 2), round(b, 2))')],[
el('Encontró 3 y 10. ¿Qué significan?','3 pesos por km y 10 de banderazo',['3 pesos por km y 10 de banderazo','10 por km y 3 de banderazo'],'w multiplica a los km.','La descubrió solo con ejemplos.'),
nu('Con w = 3 y b = 10, ¿cuánto costarán 7 km?',31,'3*7+10','21 más 10.','Ya puede predecir viajes que nunca vio.',u='$'),
py(b,'Arma el ciclo.','for i in range(500):\n    e = w * x - y\n    w -= 0.05 * 2 * (e * x).mean()\nprint(round(w, 2))','Error, corrección, y al final mostrar.','Aprendió a multiplicar por 4.',**S('import numpy as np\nx = np.array([1.0, 2, 3])\ny = np.array([4.0, 8, 12])\nw = 0.0','import numpy as np\nx = np.array([1.0, 2, 3])\ny = np.array([1.0, 2, 3])\nw = 0.0'),bl=['print(round(w, 2))','    w -= 0.05 * 2 * (e * x).mean()','    e = w * x - y','for i in range(500):'],lin=True),
py(x,'Se aleja en vez de acercarse. Corrige el signo.','for i in range(100):\n    e = w * x - y\n    w -= 0.1 * (e * x).mean()\nprint(round(w, 2))','En contra del gradiente.','Un signo y la red va al revés.',q='for i in range(100):\n    e = w * x - y\n    w += 0.1 * (e * x).mean()\nprint(round(w, 2))',**S('import numpy as np\nx = np.array([1.0, 2])\ny = np.array([2.0, 4])\nw = 0.0','import numpy as np\nx = np.array([1.0, 2])\ny = np.array([5.0, 10])\nw = 0.0')),
el('Una vuelta completa por todos los datos se llama...','Época',['Época','Lote','Capa'],'Como un ciclo escolar.','2,000 épocas en el ejemplo.'),
el('Los km van de 1 a 10 y otra columna, el año, de 2000 a 2026. ¿Qué haces antes de entrenar?','Escalar las columnas',['Escalar las columnas','Nada','Borrar el año'],'¿Qué columna mandaría en el gradiente?','Con escalas parejas aprende mucho más rápido.')])

XR='import numpy as np\nX = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])\ny = np.array([[0], [1], [1], [0]])\nrng = np.random.default_rng(1)\nW1, b1 = rng.normal(size=(2, 4)), np.zeros(4)\nW2, b2 = rng.normal(size=(4, 1)), np.zeros(1)\n'
lec('Una red completa a mano',[
Y('Red de 2 → 4 → 1, solo con numpy, para el problema imposible. Léela con calma: es todo lo que hay detrás.',XR+'for i in range(800):\n    h = np.tanh(X @ W1 + b1)\n    e = h @ W2 + b2 - y\n    dh = (e @ W2.T) * (1 - h ** 2)\n    W2 -= 0.2 * h.T @ e; b2 -= 0.2 * e.sum(0)\n    W1 -= 0.2 * X.T @ dh; b1 -= 0.2 * dh.sum(0)\nprint((np.tanh(X @ W1 + b1) @ W2 + b2).round(2).ravel())'),
T('Los pesos empiezan al azar, chiquitos. Si todos empezaran iguales, todas las neuronas aprenderían lo mismo y tendrías una sola repetida.')],[
el('Los cuatro pesos de la capa empiezan en 0. ¿Qué pasa?','Todas las neuronas hacen lo mismo',['Todas las neuronas hacen lo mismo','Aprende más rápido'],'Reciben la misma culpa.','El azar rompe el empate.'),
el('X mide (4, 2) y W1 (2, 4). ¿Qué mide h?','(4, 4)',['(4, 4)','(2, 2)','(4, 2)'],'Filas de la primera, columnas de la segunda.','4 casos y 4 neuronas ocultas.'),
el('¿Dónde está la regla de la cadena en ese código?','dh = (e @ W2.T) * (1 - h ** 2)',['dh = (e @ W2.T) * (1 - h ** 2)','h = np.tanh(X @ W1 + b1)','rng.normal(size=(2, 4))'],'¿Qué renglón reparte la culpa?','La culpa cruza W2 y la activación.'),
py(w,'Muestra las medidas de h: el resultado de X @ W1.','print((X @ W1).shape)','.shape del producto.','Revisar medidas ahorra horas.',**A('X = np.ones((4, 2))\nW1 = np.ones((2, 8))','X = np.ones((10, 3))\nW1 = np.ones((3, 5))')),
ok('Ordena ese ciclo.',['h: capa oculta','e: error de la salida','dh: culpa de la oculta','Corregir W2 y W1'],'Primero adelante.','Seis renglones. Nada de magia.'),
el('¿Escribirás esto en el trabajo?','No: PyTorch lo hace por mí',['No: PyTorch lo hace por mí','Sí, siempre'],'¿Quién calcula las derivadas?','Pero ya sabes qué pasa por dentro. Eso se nota.')])

lec('Hola, PyTorch',[
T('PyTorch es la librería con la que se hace casi todo el deep learning. Su pieza básica es el tensor: un arreglo como los de numpy, que además sabe calcular derivadas y correr en tarjetas gráficas.',tb=tb(['numpy','PyTorch'],[['np.array([1.0, 2.0])','torch.tensor([1.0, 2.0])'],['a.shape','a.shape'],['np.zeros(3)','torch.zeros(3)']],'Casi iguales')),
Y('Con decimales crea float32, lo que esperan las redes. Con enteros crea int64.','import torch\na = torch.tensor([1.0, 2.0, 3.0])\nprint(a)\nprint(a.dtype)\nprint(torch.tensor([1, 2, 3]).dtype)\nprint(a * 10)')],[
py(w,'Crea un tensor con 2.0, 4.0 y 6.0 y muéstralo.','print(torch.tensor([2.0, 4.0, 6.0]))','torch.tensor([...])','Tu primer tensor.',**H1('')),
el('torch.tensor([1, 2]).dtype','torch.int64',['torch.int64','torch.float32'],'¿Tiene decimales?','Escribe 1.0 para que sea decimal.'),
py(c,'Conviértelo a decimales.','print(a.float())','Se llama igual que en Python.','.long() hace lo contrario.',q='print(a.___())',op=['float','int','text'],**H1('a = torch.tensor([1, 2, 3])')),
py(p,'¿Qué muestra?','print(a + 1)','Suma a todos.','El 1 se estira solo, como en numpy.',antes='import torch\na = torch.tensor([1.0, 2.0])',op=['tensor([2., 3.])','tensor([1., 2., 1.])','[2.0, 3.0]']),
py(w,'Muestra el promedio de a como número de Python, con .item().','print(a.mean().item())','.mean().item()','item() saca el número del tensor.',**H1('a = torch.tensor([2.0, 4.0, 9.0])','a = torch.tensor([1.0, 2.0])')),
py(x,'mean() no acepta enteros. Corrige sin cambiar los datos.','print(a.float().mean())','Conviértelo antes.','El error más común del primer día.',q='print(a.mean())',**H1('a = torch.tensor([1, 2, 6])','a = torch.tensor([3, 4])'))])

lec('La forma lo es todo',[
T('Nueve de cada diez errores son de forma. Léela siempre: (32, 1, 28, 28) son 32 fotos, 1 canal, 28 de alto y 28 de ancho.',tb=tb(['forma','qué es'],[['(5,)','5 números'],['(32, 10)','32 casos, 10 columnas'],['(32, 3, 64, 64)','32 fotos a color']],'Formas comunes')),
Y('view y reshape acomodan los mismos números de otra manera. −1 quiere decir “calcúlalo tú”.','import torch\na = torch.arange(6)\nprint(a)\nprint(a.view(2, 3))\nprint(a.view(-1, 2).shape)\nprint(a.unsqueeze(0).shape)')],[
nu('¿Cuántos números hay en un tensor de forma (32, 3, 10, 10)?',9600,'32*3*10*10','Multiplica todo.','32 fotos chiquitas a color.'),
py(w,'Acomoda a en 3 filas y muestra el resultado. Usa view(3, -1).','print(a.view(3, -1))','a.view(3, -1)','−1 resuelve la cuenta por ti.',**H1('a = torch.arange(12)','a = torch.arange(6)')),
el('a tiene 10 números. a.view(3, -1)...','Da error',['Da error','Da (3, 3)','Da (3, 4)'],'¿10 se divide entre 3?','Ningún número se pierde ni se inventa.'),
py(p,'¿Qué muestra?','print(a.flatten().shape)','Todo en una fila.','Así entra una foto a una capa normal.',antes='import torch\na = torch.zeros(2, 3, 4)',op=['torch.Size([24])','torch.Size([2, 12])','24']),
py(c,'Tienes una foto (28, 28) y la red espera un lote. Agrega la dimensión del principio.','print(foto.unsqueeze(0).shape)','La posición 0.','Un lote de una sola foto.',q='print(foto.___(0).shape)',op=['unsqueeze','squeeze','flatten'],**H1('foto = torch.zeros(28, 28)')),
py(w,'Muestra la forma de X y luego solo cuántas filas tiene.','print(X.shape)\nprint(X.shape[0])','shape y shape[0].','La primera medida casi siempre es “cuántos casos”.',**H1('X = torch.zeros(50, 4)','X = torch.zeros(7, 2)'))])

lec('Sumar hacia dónde',[
T('Muchas operaciones piden dim: la dirección que desaparece. dim=0 junta las filas; dim=1 junta las columnas.',graf=px([[1,2,3],[4,5,6]],'dim=0 baja ↓   dim=1 va →',num=1)),
Y('La forma del resultado te dice si elegiste bien.','import torch\na = torch.tensor([[1.0, 2, 3], [4, 5, 6]])\nprint(a.sum(dim=0))\nprint(a.sum(dim=1))\nprint(a.argmax(dim=1))')],[
el('a mide (2, 3). ¿Qué mide a.sum(dim=1)?','(2,)',['(2,)','(3,)','(2, 3)'],'Desaparece la dimensión 1.','Un total por fila.'),
py(w,'p tiene probabilidades: una fila por foto. Muestra la clase con más probabilidad de cada foto.','print(p.argmax(dim=1))','argmax(dim=1)','Así se convierte la salida en respuesta.',**H1('p = torch.tensor([[0.1, 0.7, 0.2], [0.8, 0.1, 0.1]])','p = torch.tensor([[0.1, 0.2, 0.7]])')),
py(w,'Calcula los aciertos: promedio de (dijo == real), como decimal.','print((dijo == real).float().mean())','Convierte los True a float.','La línea que verás en todos los tutoriales.',**H1('dijo = torch.tensor([1, 0, 2, 2])\nreal = torch.tensor([1, 0, 1, 2])','dijo = torch.tensor([1, 0])\nreal = torch.tensor([0, 1])')),
py(p,'¿Qué muestra?','print(a.max(dim=1).values)','El mayor de cada fila.','max con dim da valores y posiciones.',antes='import torch\na = torch.tensor([[3, 9], [7, 2]])',op=['tensor([9, 7])','tensor([7, 9])','tensor(9)']),
py(c,'Resta a cada columna su promedio.','print(a - a.mean(dim=0))','Un promedio por columna: desaparecen las filas.','Centrar columnas en un renglón.',q='print(a - a.mean(dim=___))',op=['0','1','2'],**H1('a = torch.tensor([[1.0, 10], [3, 30]])','a = torch.tensor([[2.0, 4], [2, 8]])')),
el('Un lote (32, 5) menos un vector (5,). ¿Qué pasa?','Se resta a cada fila',['Se resta a cada fila','Da error'],'Se compara desde la derecha.','(32, 5) menos (32,) sí fallaría.')])

lec('Derivadas gratis',[
T('Marca un tensor con requires_grad=True y PyTorch anota cada cuenta que haces con él. Al llamar backward(), recorre las notas al revés y deja el gradiente en .grad.',graf=fu('x**2+3*x',[-4,3],[-3,16],'y = x² + 3x',pts=[[2,None,'x = 2']])),
Y('A mano: la derivada es 2x + 3, y en x = 2 vale 7.','import torch\nx = torch.tensor(2.0, requires_grad=True)\ny = x ** 2 + 3 * x\ny.backward()\nprint(x.grad)')],[
nu('y = x². En x = 5, ¿cuánto vale el gradiente?',10,'2*5','La derivada es 2x.','PyTorch diría tensor(10.).'),
py(w,'Calcula y = x ** 3, haz backward y muestra x.grad.','y = x ** 3\ny.backward()\nprint(x.grad)','Tres renglones.','3x²: con 2 da 12.',**H1('x = torch.tensor(2.0, requires_grad=True)','x = torch.tensor(1.0, requires_grad=True)')),
py(x,'backward necesita partir de un solo número. Corrige.','(x ** 2).sum().backward()\nprint(x.grad)','Suma antes.','Por eso la pérdida siempre es un número.',q='(x ** 2).backward()\nprint(x.grad)',**H1('x = torch.tensor([1.0, 2.0, 3.0], requires_grad=True)','x = torch.tensor([4.0, 0.0], requires_grad=True)')),
py(p,'Dos backward seguidos, sin limpiar. ¿Qué muestra?','(3 * x).backward()\n(3 * x).backward()\nprint(x.grad)','Se van sumando.','Los gradientes se acumulan: hay que ponerlos en cero.',antes='import torch\nx = torch.tensor(1.0, requires_grad=True)',op=['tensor(6.)','tensor(3.)','tensor(9.)']),
el('Vas a mover un peso: w -= 0.1 * w.grad. ¿Qué lo envuelve?','with torch.no_grad():',['with torch.no_grad():','try:','for:'],'¿Quieres que anote esa cuenta?','Corregir no es parte de la predicción.'),
py(b,'Entrena w para que 2w sea 10.','for i in range(30):\n    e = (2 * w - 10) ** 2\n    e.backward()\n    with torch.no_grad():\n        w -= 0.1 * w.grad\n    w.grad.zero_()\nprint(round(w.item(), 2))','Pérdida, atrás, mover sin anotar, limpiar.','PyTorch hizo la derivada y tú el resto.',**H1('w = torch.tensor(0.0, requires_grad=True)','w = torch.tensor(9.0, requires_grad=True)'),bl=['print(round(w.item(), 2))','    w.grad.zero_()','        w -= 0.1 * w.grad','    with torch.no_grad():','    e.backward()','    e = (2 * w - 10) ** 2','for i in range(30):'],lin=True)])

lec('Una capa en una línea',[
T('nn.Linear(entradas, salidas) crea la matriz de pesos y los sesgos, ya con valores al azar bien elegidos.',graf=rd([2,3],'nn.Linear(2, 3)',et=['2 entradas','3 salidas'])),
Y('manual_seed fija el azar para que siempre salga igual.','import torch\nfrom torch import nn\ntorch.manual_seed(0)\ncapa = nn.Linear(2, 3)\nx = torch.tensor([[1.0, 2.0]])\nprint(capa(x).shape)\nprint(capa.weight.shape, capa.bias.shape)')],[
nu('nn.Linear(10, 4). ¿Cuántos números aprende?',44,'10*4+4','40 pesos y 4 sesgos.','capa.weight y capa.bias.'),
py(w,'Crea una capa de 3 entradas y 1 salida, y muéstrala.','print(nn.Linear(3, 1))','nn.Linear(3, 1)','Se presenta sola con sus medidas.',**N1('')),
py(p,'Pasan 5 casos de 3 columnas. ¿Qué muestra?','print(capa(x).shape)','5 casos, y cada uno sale con...','La capa solo cambia la última medida.',antes=TN+'capa = nn.Linear(3, 8)\nx = torch.zeros(5, 3)',op=['torch.Size([5, 8])','torch.Size([8, 5])','torch.Size([5, 3])']),
py(x,'mat1 and mat2 shapes cannot be multiplied (4x3 and 2x1). Corrige la capa.','capa = nn.Linear(3, 1)\nprint(capa(x).shape)','Los datos tienen 3 columnas.','Lee el error: 3 contra 2.',q='capa = nn.Linear(2, 1)\nprint(capa(x).shape)',**N1('x = torch.zeros(4, 3)')),
py(w,'Pon a mano los pesos de la capa: muestra capa(x) después de llenar weight con 2 y bias con 1, dentro de no_grad.','with torch.no_grad():\n    capa.weight.fill_(2)\n    capa.bias.fill_(1)\n    print(capa(x))','capa.weight.fill_(2)','2 por 3, más 1: la cuenta de siempre.',**N1('capa = nn.Linear(1, 1)\nx = torch.tensor([[3.0]])','capa = nn.Linear(1, 1)\nx = torch.tensor([[0.0], [5.0]])')),
el('¿Para qué sirve torch.manual_seed(0)?','Para que el azar salga igual cada vez',['Para que el azar salga igual cada vez','Para que aprenda más','Para borrar pesos'],'Semilla.','Sin ella, tu compañero no puede repetir tu resultado.')])

lec('Armar la red',[
Y('nn.Sequential encadena piezas: lo que sale de una entra en la siguiente.','import torch\nfrom torch import nn\nred = nn.Sequential(\n    nn.Linear(2, 8),\n    nn.ReLU(),\n    nn.Linear(8, 1))\nprint(red)\nprint(sum(p.numel() for p in red.parameters()))'),
T('Regla de dominó: la salida de una capa debe ser la entrada de la siguiente.',graf=rd([2,8,1],'2 → 8 → 1'))],[
el('nn.Linear(10, 32), nn.ReLU(), nn.Linear(__, 5). ¿Qué va?','32',['32','10','5'],'Dominó.','ReLU no cambia la forma.'),
py(b,'Arma una red de 4 → 16 → 3.','red = nn.Sequential(\n    nn.Linear(4, 16),\n    nn.ReLU(),\n    nn.Linear(16, 3))\nprint(red(torch.zeros(1, 4)).shape)','Capa, activación, capa.','Tu primera red de verdad.',**N1(''),bl=['print(red(torch.zeros(1, 4)).shape)','    nn.Linear(16, 3))','    nn.ReLU(),','    nn.Linear(4, 16),','red = nn.Sequential(','    nn.Linear(4, 3),'],lin=True),
nu('nn.Linear(4, 16) y nn.Linear(16, 3). ¿Cuántos parámetros en total?',131,'4*16+16+16*3+3','80 y 51.','GPT-3 tenía 175,000 millones.'),
py(x,'Las capas no embonan. Corrige la segunda.','red = nn.Sequential(nn.Linear(2, 5), nn.ReLU(), nn.Linear(5, 1))\nprint(red(torch.zeros(3, 2)).shape)','Salen 5: deben entrar 5.','Dominó.',q='red = nn.Sequential(nn.Linear(2, 5), nn.ReLU(), nn.Linear(4, 1))\nprint(red(torch.zeros(3, 2)).shape)',**N1('')),
py(w,'Muestra cuántos parámetros tiene red.','print(sum(p.numel() for p in red.parameters()))','p.numel() de cada uno.','Lo primero que se pregunta de una red.',**N1('red = nn.Sequential(nn.Linear(3, 4), nn.Tanh(), nn.Linear(4, 2))','red = nn.Linear(3, 1)')),
el('Olvidas las ReLU entre tres capas Linear. ¿Qué tienes?','Una sola capa disfrazada',['Una sola capa disfrazada','Una red más rápida','Un error'],'Recta de recta de recta...','No avisa. Solo aprende poco.')])

TA=TN+'torch.manual_seed(0)\nX = torch.tensor([[1.0], [2], [3], [4]])\ny = 3 * X + 1\nred = nn.Linear(1, 1)\nopt = torch.optim.SGD(red.parameters(), lr=0.05)\nperdida = nn.MSELoss()\n'
lec('Los cinco pasos',[
T('Todo entrenamiento en PyTorch repite cinco renglones. Apréndelos como una canción.',tb=tb(['paso','código'],[['1. predecir','p = red(X)'],['2. medir','e = perdida(p, y)'],['3. limpiar','opt.zero_grad()'],['4. repartir culpa','e.backward()'],['5. corregir','opt.step()']],'El ciclo')),
Y('El optimizador guarda los pesos y sabe cómo moverlos.',TA+'for i in range(400):\n    p = red(X)\n    e = perdida(p, y)\n    opt.zero_grad()\n    e.backward()\n    opt.step()\nprint(f"{e.item():.4f}")\nprint(f"{red.weight.item():.1f} {red.bias.item():.1f}")')],[
ok('Ordena el ciclo.',['p = red(X)','e = perdida(p, y)','opt.zero_grad()','e.backward()','opt.step()'],'Predecir, medir, limpiar, atrás, corregir.','Cinco renglones que sirven para todo.'),
py(b,'Ármalo tú.','for i in range(300):\n    e = perdida(red(X), y)\n    opt.zero_grad()\n    e.backward()\n    opt.step()\nprint(f"{red.weight.item():.0f}")','El for, y los pasos adentro.','Descubrió que se multiplica por 3.',antes=TA.rstrip(),bl=['print(f"{red.weight.item():.0f}")','    opt.step()','    e.backward()','    opt.zero_grad()','    e = perdida(red(X), y)','for i in range(300):'],lin=True),
el('Olvidas opt.zero_grad(). ¿Qué pasa?','Los gradientes se amontonan',['Los gradientes se amontonan','Va más rápido','Marca error'],'.grad suma, no reemplaza.','No marca error: solo aprende raro. Por eso cuesta encontrarlo.'),
el('Olvidas opt.step(). ¿Qué ves?','La pérdida no cambia nunca',['La pérdida no cambia nunca','La pérdida sube'],'¿Quién mueve los pesos?','Pérdida perfectamente plana: falta step().'),
py(c,'¿Qué se le da al optimizador?','opt = torch.optim.SGD(red.parameters(), lr=0.1)\nprint(len(opt.param_groups[0]["params"]))','Los pesos de la red.','Dos: weight y bias.',q='opt = torch.optim.SGD(red.___(), lr=0.1)\nprint(len(opt.param_groups[0]["params"]))',op=['parameters','weights','fit'],**N1('red = nn.Linear(4, 1)')),
py(x,'Hay un parámetro que no existe. Corrígelo.','opt = torch.optim.SGD(red.parameters(), lr=0.01)\nprint(opt.param_groups[0]["lr"])','Se abrevia.','lr de learning rate.',q='opt = torch.optim.SGD(red.parameters(), learning_rate=0.01)\nprint(opt.param_groups[0]["lr"])',**N1('red = nn.Linear(4, 1)'))])

lec('La pérdida correcta',[
T('Cada pregunta tiene su pérdida. Equivocarse aquí es la razón más común de que una red no aprenda.',tb=tb(['pregunta','salidas','pérdida'],[['¿cuánto?','1','MSELoss'],['¿sí o no?','1','BCEWithLogitsLoss'],['¿cuál de varias?','una por clase','CrossEntropyLoss']],'¿Qué pregunto?')),
Y('BCEWithLogits recibe el número crudo: la sigmoide la pone ella.','import torch\nfrom torch import nn\ncrudo = torch.tensor([3.0, -2.0, 0.0])\nreal = torch.tensor([1.0, 0.0, 1.0])\nprint(torch.sigmoid(crudo))\nprint(nn.BCEWithLogitsLoss()(crudo, real))')],[
el('Predecir el precio de una casa.','MSELoss',['MSELoss','CrossEntropyLoss','BCEWithLogitsLoss'],'Es una cantidad.','L1Loss también sirve y aguanta mejor los datos raros.'),
el('¿Este correo es spam?','BCEWithLogitsLoss',['BCEWithLogitsLoss','MSELoss'],'Sí o no.','Una salida, sin sigmoide en la red.'),
el('¿Es perro, gato o loro?','CrossEntropyLoss',['CrossEntropyLoss','MSELoss','BCEWithLogitsLoss'],'Una entre varias.','Tres salidas, una por animal.'),
py(w,'Muestra la MSELoss entre p y y.','print(nn.MSELoss()(p, y))','nn.MSELoss()(p, y)','Dos paréntesis: uno crea, otro usa.',**N1('p = torch.tensor([2.0, 5.0])\ny = torch.tensor([3.0, 3.0])','p = torch.tensor([1.0])\ny = torch.tensor([1.0])')),
py(x,'La respuesta debe tener la misma forma que la predicción. Corrige con view(-1, 1).','print(nn.BCEWithLogitsLoss()(p, y.view(-1, 1)))','y es (3,) y p es (3, 1).','Este error lo tendrás mil veces.',q='print(nn.BCEWithLogitsLoss()(p, y))',**N1('p = torch.tensor([[0.0], [2.0], [-1.0]])\ny = torch.tensor([1.0, 1.0, 0.0])')),
el('Pones Sigmoid al final y además BCEWithLogitsLoss. ¿Qué pasa?','Se aplica dos veces y aprende mal',['Se aplica dos veces y aprende mal','Nada','Aprende mejor'],'WithLogits ya la trae.','Sin error y sin aviso. Ojo.')])

lec('Una entre muchas',[
T('Una salida por clase. Softmax convierte los números crudos, o logits, en probabilidades que suman 1.',tb=tb(['clase','logit','softmax'],[['perro','2.0','66%'],['gato','1.0','24%'],['loro','0.1','10%']],'De puntajes a probabilidades')),
Y('CrossEntropyLoss recibe logits y el número de la clase correcta. Más seguro y correcto, menos pérdida.','import torch\nfrom torch import nn\nlogits = torch.tensor([[2.0, 1.0, 0.1]])\nprint(torch.softmax(logits, dim=1))\nfor real in [0, 1, 2]:\n    print(real, nn.CrossEntropyLoss()(logits, torch.tensor([real])))')],[
el('10 clases de ropa. ¿Cuántas neuronas en la última capa?','10',['10','1','2'],'Una por clase.','nn.Linear(algo, 10).'),
py(w,'Muestra las probabilidades de cada fila de z con torch.softmax y dim=1.','print(torch.softmax(z, dim=1))','torch.softmax(z, dim=1)','Cada fila suma 1.',**H1('z = torch.tensor([[1.0, 1.0], [3.0, 0.0]])','z = torch.tensor([[0.0, 0.0, 0.0]])')),
py(x,'Las clases deben ser enteros. Corrige con .long().','print(nn.CrossEntropyLoss()(z, y.long()))','y.long()','Clase 2, no clase 2.0.',q='print(nn.CrossEntropyLoss()(z, y))',**N1('z = torch.tensor([[2.0, 0.5], [0.1, 1.0]])\ny = torch.tensor([0.0, 1.0])')),
el('3 clases y una etiqueta con valor 3. ¿Qué pasa?','Error: van del 0 al 2',['Error: van del 0 al 2','Funciona'],'Se cuenta desde cero.','“Target 3 is out of bounds.”'),
py(w,'Muestra la clase que predice cada fila de z.','print(z.argmax(dim=1))','argmax por fila.','No hace falta softmax para saber cuál gana.',**H1('z = torch.tensor([[2.0, 0.5, 1.0], [0.1, 0.2, 3.0]])','z = torch.tensor([[0.0, 9.0]])')),
el('El modelo dice 99% gato y era perro. ¿Cómo es la pérdida?','Enorme',['Enorme','Chica','Cero'],'Seguro y equivocado.','La entropía cruzada odia la soberbia.')])

lec('De poquito en poquito',[
T('Con un millón de fotos no caben todas en memoria. Se entrena por lotes, o batches: 32 fotos, corrige; otras 32, corrige.',tb=tb(['palabra','qué es'],[['lote','32 casos'],['paso','una corrección'],['época','todos los lotes, una vez']],'Vocabulario')),
Y('DataLoader parte y revuelve por ti.','import torch\nfrom torch.utils.data import TensorDataset, DataLoader\nX = torch.arange(10.0).view(5, 2)\ny = torch.arange(5)\nfor xb, yb in DataLoader(TensorDataset(X, y), batch_size=2):\n    print(xb.shape, yb)')],[
nu('1,000 casos en lotes de 50. ¿Cuántas correcciones hay por época?',20,'1000/50','Divide.','En 10 épocas, 200 correcciones.'),
nu('105 casos en lotes de 10. ¿Cuántos lotes?',11,'11','El último va incompleto.','10 llenos y uno de 5.'),
el('¿Por qué revolver en cada época?','Para que no aprenda el orden',['Para que no aprenda el orden','Para que sea más difícil'],'Primero puros gatos, luego puros perros...','shuffle=True para entrenar; para examinar no hace falta.'),
py(w,'ds ya existe. Crea un DataLoader con lotes de 4 y muestra cuántos lotes tiene, con len.','print(len(DataLoader(ds, batch_size=4)))','len(DataLoader(ds, batch_size=4))','Diez entre cuatro: tres.',antes='import torch\nfrom torch.utils.data import TensorDataset, DataLoader\nds = TensorDataset(torch.zeros(10, 2), torch.zeros(10))',otro='import torch\nfrom torch.utils.data import TensorDataset, DataLoader\nds = TensorDataset(torch.zeros(16, 2), torch.zeros(16))'),
py(b,'El doble ciclo de todos los entrenamientos.','for epoca in range(2):\n    for xb, yb in dl:\n        print(epoca, len(xb))','Afuera épocas, adentro lotes.','Los cinco pasos van en el de adentro.',antes='import torch\nfrom torch.utils.data import TensorDataset, DataLoader\ndl = DataLoader(TensorDataset(torch.zeros(5, 1), torch.zeros(5)), batch_size=3)',bl=['        print(epoca, len(xb))','    for xb, yb in dl:','for epoca in range(2):'],lin=True),
el('“CUDA out of memory.” ¿Qué bajas primero?','El tamaño del lote',['El tamaño del lote','La tasa','Las épocas'],'¿Cuántas fotos cargas a la vez?','De 64 a 32 y sigues trabajando.')])

lec('Estudiar o memorizar',[
T('Una red grande puede aprenderse los ejemplos de memoria. Se nota cuando la pérdida de entrenar sigue bajando y la de examen empieza a subir.',graf=li(['1','5','10','15','20','25','30'],[dict(n='entrenar',v=[2.2,1.3,.8,.5,.3,.2,.1]),dict(n='examen',v=[2.3,1.4,1,.8,.85,1,1.2])],'Pérdida por época')),
Y('Al examinar: red.eval() y sin anotar gradientes.','import torch\nfrom torch import nn\ntorch.manual_seed(0)\nred = nn.Sequential(nn.Linear(2, 4), nn.Dropout(0.5), nn.Linear(4, 1))\nred.eval()\nwith torch.no_grad():\n    p = red(torch.ones(1, 2))\nprint(p.requires_grad, red.training)')],[
to('Toca la época en que debías parar.',3,'época 15',li(['1','5','10','15','20','25'],[dict(n='examen',v=[2.3,1.4,1,.8,.85,1])],'Pérdida en el examen'),'El punto más bajo del examen.','Se llama detención temprana.'),
el('Entrenar 99%, examen 71%.','Memorizó',['Memorizó','Le falta entrenar','Está perfecta'],'Mucha distancia entre los dos.','Más datos, menos neuronas o un poco de dropout.'),
el('Entrenar 62%, examen 61%.','Se quedó corta: más neuronas o más épocas',['Se quedó corta: más neuronas o más épocas','Memorizó'],'Mal en los dos.','Primero logra que aprenda; después, que no memorice.'),
el('¿Qué hace red.eval()?','Pone las capas en modo examen',['Pone las capas en modo examen','Calcula los aciertos','Borra gradientes'],'Dropout se apaga.','Y red.train() lo regresa. Olvidarlo da resultados raros.'),
py(w,'Parte X en 80% y 20% sin revolver: muestra las formas de X[:n] y X[n:], con n = int(len(X) * 0.8).','n = int(len(X) * 0.8)\nprint(X[:n].shape, X[n:].shape)','n = int(len(X) * 0.8)','Aquí ya venían revueltos. Si no, revuelve antes.',**H1('X = torch.zeros(50, 3)','X = torch.zeros(10, 1)')),
ok('Tu red no aprende nada. Ordena qué revisas.',['¿Logra memorizar 5 ejemplos?','¿La pérdida es la correcta?','¿La tasa de aprendizaje?','¿Más capas?'],'De lo más barato a lo más caro.','Si no puede con 5 ejemplos, hay un error en el código.')])

MG=TN+'torch.manual_seed(1)\nX = torch.tensor([[2.0, 3], [3, 2], [1, 4], [3, 4], [7, 6], [8, 8], [6, 9], [9, 7]]) / 10\ny = torch.tensor([0, 0, 0, 0, 1, 1, 1, 1])\n'
lec('El detector de mangos',[],[
nu('La empacadora mide 6 cosas de cada mango. La red es 6 → 12 → 2. ¿Cuántos parámetros tiene?',110,'6*12+12+12*2+2','84 y 26.','Chiquita: entrena en segundos.',graf=rd([6,12,2])),
el('¿Qué pérdida usas para verde o maduro con dos salidas?','CrossEntropyLoss',['CrossEntropyLoss','MSELoss'],'Una entre varias clases.','Con una sola salida sería BCEWithLogitsLoss.'),
py(b,'Arma la red 2 → 8 → 2.','red = nn.Sequential(\n    nn.Linear(2, 8),\n    nn.ReLU(),\n    nn.Linear(8, 2))\nprint(red(X).shape)','Dominó.','8 mangos, 2 puntajes cada uno.',antes=MG.rstrip(),bl=['print(red(X).shape)','    nn.Linear(8, 2))','    nn.ReLU(),','    nn.Linear(2, 8),','red = nn.Sequential(','    nn.Linear(4, 2))'],lin=True),
py(w,'Completa el entrenamiento: 100 vueltas con los cinco pasos usando red, opt y perdida. Al final muestra los aciertos: (red(X).argmax(1) == y).float().mean().','for i in range(100):\n    e = perdida(red(X), y)\n    opt.zero_grad()\n    e.backward()\n    opt.step()\nprint((red(X).argmax(1) == y).float().mean())','e, zero_grad, backward, step.','100% en los que vio. Ahora falta el examen.',antes=MG+'red = nn.Sequential(nn.Linear(2, 8), nn.ReLU(), nn.Linear(8, 2))\nopt = torch.optim.Adam(red.parameters(), lr=0.05)\nperdida = nn.CrossEntropyLoss()'),
el('En el examen, con mangos de otro huerto, acierta 64%.','Le faltan ejemplos de otros huertos',['Le faltan ejemplos de otros huertos','Está bien así','Hay que entrenar 10 veces más'],'¿Qué nunca vio?','Los datos importan más que la red.'),
to('Toca la época donde se guarda el modelo final.',2,'época 20',li(['1','10','20','30','40'],[1.1,.6,.35,.42,.6],'Pérdida en el examen'),'La más baja.','Se guarda el mejor, no el último.'),
py(x,'Un mango nuevo da error de forma. Mándalo como lote de uno.','print(red(mango.unsqueeze(0)).shape)','unsqueeze(0)','(2,) se volvió (1, 2).',q='print(red(mango.unsqueeze(1)).shape)',**N1('red = nn.Linear(2, 2)\nmango = torch.tensor([0.7, 0.8])')),
ok('Ordena el proyecto completo.',['Juntar y etiquetar mangos','Separar el examen','Entrenar una red chica','Mirar los errores uno por uno','Probarla en la banda'],'¿Qué se aparta desde el principio?','¡Terminaste! Ya sabes qué hay dentro de una red.')])
L[-1]['id']='dl-b-jefe'
assert len(L)==25,len(L)
fin('dl-basico.json')
