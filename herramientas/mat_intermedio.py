from mat_ayuda import *
PRE[0]='mat-i-'
I2=[[1,0],[0,1]]
lec('Multiplicar matrices',[
T('Multiplicar dos matrices es hacer muchos productos punto: cada renglón de la primera con cada columna de la segunda.',tb=tb(['','columna (5, 7)','columna (6, 8)'],[['renglón (1, 2)','1×5 + 2×7 = 19','1×6 + 2×8 = 22'],['renglón (3, 4)','3×5 + 4×7 = 43','3×6 + 4×8 = 50']],'A por B')),
Y('En numpy se usa la misma @. Ojo: el asterisco multiplica casilla por casilla, y es otra cosa.','import numpy as np\nA = np.array([[1, 2], [3, 4]])\nB = np.array([[5, 6], [7, 8]])\nprint(A @ B)\nprint(A * B)')],[
nu('Renglón (2, 1) con columna (3, 4). ¿Qué número va en esa casilla?',10,'2*3+1*4','6 más 4.','Una casilla, un producto punto.'),
nu('A = [[1, 2], [3, 4]] y B = [[1, 0], [0, 2]]. ¿Qué va en el renglón 2, columna 2 de AB?',8,'3*0+4*2','Renglón (3, 4) con columna (0, 2).','0 más 8.'),
py(w,'Multiplica A por B como matrices.','print(A @ B)','La arroba.','Cuatro productos punto de un golpe.',**N('A = np.array([[1, 2], [3, 4]])\nB = np.array([[5, 6], [7, 8]])','A = np.array([[2, 0], [1, 1]])\nB = np.array([[1, 3], [4, 0]])')),
py(x,'Se pidió el producto de matrices, no casilla por casilla.','print(A @ B)','* no es @.','Un error silencioso: no marca nada, solo da otro resultado.',q='print(A * B)',**N('A = np.array([[1, 2], [3, 4]])\nB = np.array([[1, 1], [0, 1]])','A = np.array([[2, 0], [1, 1]])\nB = np.array([[1, 3], [4, 0]])')),
nu('Multiplicar dos matrices de 2 × 2, ¿cuántos productos punto necesita?',4,'2*2','Uno por casilla del resultado.','Por eso las tarjetas de video ayudan: hacen miles a la vez.'),
el('¿Para qué se multiplican matrices en una red neuronal?','Para pasar muchos datos por muchas neuronas a la vez',['Para pasar muchos datos por muchas neuronas a la vez','Para guardar imágenes','Para ordenar tablas'],'Renglones: casos. Columnas: neuronas.','Cada capa es una multiplicación de matrices.')])
lec('Los tamaños deben encajar',[
T('Para multiplicar, los números de en medio deben ser iguales. (3 × 2) por (2 × 4) sí se puede, y el resultado es de 3 × 4.',fo=['(3 × 2) (2 × 4) → 3 × 4']),
T('El orden importa: AB casi nunca es igual a BA. Primero girar y luego estirar no es lo mismo que al revés.')],[
el('(5 × 3) por (3 × 2). ¿De qué tamaño queda?','5 × 2',['5 × 2','3 × 3','No se puede'],'Quita los de en medio.','Quedan los de afuera.'),
el('(4 × 2) por (3 × 4). ¿Se puede?','No, 2 y 3 son distintos',['No, 2 y 3 son distintos','Sí, queda 4 × 4','Sí, queda 2 × 3'],'Mira los de en medio.','Al revés sí: (3 × 4) por (4 × 2).'),
nu('X es de 1,000 × 20 y quieres que X @ W tenga 5 columnas. ¿Cuántos renglones debe tener W?',20,'20','El de en medio debe ser igual.','W es de 20 × 5: una capa con 5 neuronas.'),
py(w,'Muestra el tamaño de A @ B.','print((A @ B).shape)','(A @ B).shape','Revisar shapes resuelve muchísimos errores en deep learning.',**N('A = np.ones((3, 2))\nB = np.ones((2, 4))','A = np.ones((1, 5))\nB = np.ones((5, 7))')),
py(p,'¿Qué pasa?','A = np.ones((2, 3))\nB = np.ones((2, 3))\ntry:\n    print((A @ B).shape)\nexcept ValueError:\n    print("no encajan")','Los de en medio: 3 y 2.','Dos tablas iguales no se pueden multiplicar así.',antes=NPY.strip(),op=['no encajan','(2, 3)','(3, 3)']),
el('Tres matrices: (2 × 5)(5 × 3)(3 × 1). ¿Qué queda?','2 × 1',['2 × 1','5 × 3','2 × 3'],'Todo lo de en medio desaparece.','Así un dato cruza varias capas hasta volverse una predicción.')])
lec('Voltear la tabla',[
V('La transpuesta convierte renglones en columnas. El primer renglón pasa a ser la primera columna.',H([['','ene','feb'],['Norte',12,18],['Sur',20,17],['Este',9,11]],'Antes: 3 × 2')),
Y('En numpy es .T, sin paréntesis.','import numpy as np\nA = np.array([[12, 18], [20, 17], [9, 11]])\nprint(A.T)\nprint(A.T.shape)')],[
el('A es de 100 × 8. ¿De qué tamaño es su transpuesta?','8 × 100',['8 × 100','100 × 8','800 × 1'],'Se intercambian.','Clientes por datos pasa a datos por clientes.'),
nu('A = [[1, 2, 3], [4, 5, 6]]. En la transpuesta, ¿qué número está en el renglón 3, columna 1?',3,'3','Renglón 3 columna 1 viene de renglón 1 columna 3.','Se cambia el lugar, no el valor.'),
py(w,'Muestra la transpuesta de A.','print(A.T)','A.T','Dos letras.',**N('A = np.array([[1, 2, 3], [4, 5, 6]])','A = np.array([[7, 8]])')),
py(w,'X.T @ X compara cada columna con cada columna. Muéstralo.','print(X.T @ X)','X.T @ X','Es la base de las correlaciones y de la regresión.',**N('X = np.array([[1, 2], [3, 4], [5, 6]])','X = np.array([[1, 0], [0, 2]])')),
el('X es de 1,000 × 3. ¿De qué tamaño es X.T @ X?','3 × 3',['3 × 3','1,000 × 1,000','3 × 1,000'],'(3 × 1,000)(1,000 × 3).','Mil clientes resumidos en 9 números.'),
el('Una matriz igual a su transpuesta se llama simétrica. ¿Cuál lo es siempre?','La de correlaciones',['La de correlaciones','La de ventas','La de clientes'],'¿edad con gasto es igual que gasto con edad?','Por eso en el mapa la mitad de arriba repite la de abajo.')])
lec('Identidad e inversa',[
T('La identidad es el 1 de las matrices: unos en la diagonal, ceros en lo demás. Multiplicar por ella no cambia nada.',tb=tb(['','',''],[['1','0','0'],['0','1','0'],['0','0','1']],'Identidad de 3 × 3')),
T('La inversa deshace lo que hizo A. Si A estira al doble, A⁻¹ encoge a la mitad.',fo=['A⁻¹ A = I','Ax = b  →  x = A⁻¹ b'])],[
el('¿Qué da la identidad por (7, 3)?','(7, 3)',['(7, 3)','(1, 1)','(0, 0)'],'Es como multiplicar por 1.','Entra y sale igual.'),
nu('A = [[2, 0], [0, 4]]. En su inversa, ¿qué número va en la segunda diagonal?',.25,'1/4','¿Qué deshace multiplicar por 4?','[[0.5, 0], [0, 0.25]].'),
py(w,'Muestra la inversa de A.','print(np.linalg.inv(A))','np.linalg.inv(A)','inv de inverse.',**N('A = np.array([[2, 0], [0, 4]])','A = np.array([[1, 1], [0, 1]])')),
py(b,'Comprueba que A por su inversa da la identidad.','B = np.linalg.inv(A)\nprint((A @ B).round(2))','Calcula la inversa, multiplica y redondea.','Se redondea porque la computadora deja errores diminutos.',**N('A = np.array([[2, 1], [1, 1]])','A = np.array([[2, 0], [0, 4]])'),bl=['print((A @ B).round(2))','B = np.linalg.inv(A)','B = A ** -1'],lin=True),
el('¿Cuál matriz no tiene inversa?','[[1, 2], [2, 4]]',['[[1, 2], [2, 4]]','[[1, 0], [0, 1]]','[[2, 0], [0, 3]]'],'¿En cuál un renglón es el doble del otro?','Aplasta el plano en una línea. Lo aplastado ya no se recupera.'),
el('Para resolver Ax = b, ¿qué es mejor en la práctica?','np.linalg.solve(A, b)',['np.linalg.solve(A, b)','Calcular la inversa y multiplicar','Probar valores'],'Una es más rápida y exacta.','La inversa sirve para entender. solve, para calcular.')])
lec('Una matriz mueve el plano',[
T('Una matriz transforma todo el plano a la vez. Sus columnas dicen a dónde van las dos flechas básicas, i y j.',graf=pl('[[2, 1], [0, 1]]',m=[[2,1],[0,1]],vec=[v(2,0,'i'),v(1,1,'j',1)])),
T('Con eso sabes a dónde va cualquier punto: (3, 2) es 3 veces la nueva i más 2 veces la nueva j.',fo=['A (x, y) = x · columna 1 + y · columna 2'])],[
el('La matriz es [[0, −1], [1, 0]]. ¿A dónde va i = (1, 0)?','(0, 1)',['(0, 1)','(−1, 0)','(1, 0)'],'Es la primera columna.','La columna 1 siempre es el destino de i.'),
nu('Con [[2, 1], [0, 1]], el punto (3, 2) llega a (x, 2). ¿Cuánto vale x?',8,'2*3+1*2','2×3 + 1×2.','3 veces (2, 0) más 2 veces (1, 1).'),
mo('Mueve k hasta que j llegue al punto (2, 1).','k',[-1,3,.25,0],[['=k','k','',2]],['=k',1.95,2.05],'2',pl('[[1, k], [0, 1]]',k=0,m=[[1,'k'],[0,1]],vec=[v(1,0,'i'),v('k',1,'j',1)],pts=[[2,1,'',2]]),'Inclina el plano hacia la derecha.','Se llama cizalla: como empujar una baraja.',ctl='Valor de k'),
el('¿Qué hace [[3, 0], [0, 3]]?','Agranda todo al triple',['Agranda todo al triple','Gira','Aplasta'],'i va a (3, 0) y j a (0, 3).','Un zoom.'),
el('¿Qué punto nunca se mueve con una matriz?','(0, 0)',['(0, 0)','(1, 1)','Todos se mueven'],'Multiplica por ceros.','Por eso los modelos suman b aparte: para poder moverse del origen.'),
py(w,'Transforma los puntos de P (uno por columna) con A.','print(A @ P)','A @ P','Así se transforman los objetos en un videojuego.',**N('A = np.array([[2, 1], [0, 1]])\nP = np.array([[1, 3], [0, 2]])','A = np.array([[0, -1], [1, 0]])\nP = np.array([[1, 0], [0, 1]])'))])
G='cos(k*PI/180)';SE='sin(k*PI/180)'
lec('Girar y estirar',[
T('Girar un ángulo usa cosenos y senos. A 90 grados, lo que apuntaba a la derecha apunta hacia arriba.',graf=pl('Giro de 30 grados',m=[[.866,-.5],[.5,.866]],vec=[v(.866*2,.5*2,'i'),v(-1,1.732,'j',1)],r=[-5,5,-3.5,3.5]),fo=['[[cos θ, −sen θ], [sen θ, cos θ]]']),
T('Aplicar dos transformaciones seguidas es multiplicar sus matrices. La que se aplica primero va a la derecha.',fo=['girar y luego estirar = E · G'])],[
mo('Gira la flecha hasta que apunte derecho hacia arriba.','k',[0,180,10,20],[['=k','ángulo','°',0]],['=k',89,91],'90',pl(k=20,r=[-4,4,-2,4],m=[[G,'-'+SE],[SE,G]],vec=[v('3*'+G,'3*'+SE,'')]),'La esquina recta mide 90.','(3, 0) llegó a (0, 3).',ctl='Ángulo'),
el('Giras 180 grados el vector (2, 1). ¿A dónde llega?','(−2, −1)',['(−2, −1)','(1, 2)','(2, −1)'],'Media vuelta: apunta al lado contrario.','Igual que multiplicar por −1.'),
el('¿Qué no cambia al girar?','El largo de los vectores',['El largo de los vectores','La dirección','Nada'],'La flecha gira sin estirarse.','Tampoco cambian las distancias entre puntos.'),
el('Primero G y luego E, sobre x. ¿Cómo se escribe?','E · G · x',['E · G · x','G · E · x','x · E · G'],'La más cercana a x actúa primero.','Se lee de derecha a izquierda.'),
py(w,'Construye la matriz de giro con c y s, y muéstrala.','print(np.array([[c, -s], [s, c]]))','Coseno, menos seno, seno, coseno.','Con 90 grados: [[0, −1], [1, 0]].',**N('c, s = 0, 1','c, s = 1, 0')),
nu('Giras 30 grados y luego 45. ¿Cuántos grados son en total?',75,'30+45','Los ángulos se suman.','Multiplicar las dos matrices da la de 75 grados.')])
lec('El determinante',[
T('El determinante dice cuánto cambia el área. Aquí el cuadrado de área 1 se vuelve un paralelogramo de área 3.',graf=pl('[[2, 1], [1, 2]]  →  det = 3',r=[-1,6,-1,4],m=[[2,1],[1,2]],poli=[[[0,0],[2,1],[3,3],[1,2]]]),fo=['det [[a, b], [c, d]] = ad − bc']),
T('Si es 0, la matriz aplasta el plano en una línea y no tiene inversa. Si es negativo, además lo voltea como un espejo.')],[
nu('¿Cuál es el determinante de [[3, 1], [2, 4]]?',10,'3*4-1*2','3×4 menos 1×2.','Las áreas quedan 10 veces más grandes.'),
nu('¿Y el de [[1, 2], [2, 4]]?',0,'1*4-2*2','4 menos 4.','Aplasta todo: no hay inversa.'),
mo('Mueve k hasta que el área quede en cero.','k',[-1,4,.5,-1],[['=k','k','',1],['=4-k*2','determinante','',1]],['=4-k*2',-.1,.1],'2',pl('[[2, k], [2, 2]]',k=-1,r=[-2,7,-1,5],m=[[2,'k'],[2,2]],poli=[[[0,0],[2,2],['2+k',4],['k',2]]]),'Las dos flechas deben quedar en la misma línea.','(2, 2) y (2, 2): una sola dirección.',ctl='Valor de k'),
py(w,'Calcula el determinante de A con np.linalg.det, redondeado a 2 decimales.','print(round(np.linalg.det(A), 2))','np.linalg.det(A)','Redondeado, porque la computadora deja colitas como 2.9999.',**N('A = np.array([[2, 1], [1, 2]])','A = np.array([[1, 5], [0, 3]])')),
el('Una matriz tiene determinante −1. ¿Qué hace?','Voltea como espejo sin cambiar el área',['Voltea como espejo sin cambiar el área','Aplasta','Encoge'],'El tamaño es 1, el signo negativo.','Como [[−1, 0], [0, 1]].'),
nu('A duplica las áreas y B las triplica. ¿Cuál es el determinante de AB?',6,'2*3','Una después de otra.','Los determinantes se multiplican.')])
lec('¿Columnas que sobran?',[
T('Dos vectores son dependientes si uno es el otro estirado: no aportan nada nuevo. Son independientes si abren todo el plano.',graf=pl('b = 2a, no aporta',vec=[v(4,2,'b',1),v(2,1,'a')],rec=[[.5,0,3,1]])),
T('El rango cuenta cuántas columnas aportan algo nuevo. Si tienes el precio en pesos y en dólares, son 2 columnas pero rango 1.')],[
el('(1, 2) y (3, 6). ¿Son independientes?','No, el segundo es 3 veces el primero',['No, el segundo es 3 veces el primero','Sí','Falta información'],'¿Uno es el otro estirado?','Están en la misma línea.'),
el('Tres vectores en el plano. ¿Pueden ser independientes los tres?','No, con dos ya llegas a todos lados',['No, con dos ya llegas a todos lados','Sí, siempre','Solo si son largos'],'¿Cuántas direcciones tiene el plano?','El tercero siempre se arma con los otros dos.'),
nu('Una tabla tiene: precio, precio con IVA (precio × 1.16) y peso. ¿Cuál es su rango?',2,'2','¿Cuáles columnas repiten información?','El precio con IVA ya estaba en el precio.'),
py(w,'Muestra el rango de A.','print(np.linalg.matrix_rank(A))','np.linalg.matrix_rank(A)','Si es menor que el número de columnas, algo se repite.',**N('A = np.array([[1, 2], [2, 4], [3, 6]])','A = np.array([[1, 0], [0, 1], [1, 1]])')),
el('En una regresión, dos columnas casi iguales. ¿Qué pasa?','Los pesos se vuelven inestables',['Los pesos se vuelven inestables','El modelo mejora','Nada'],'¿A cuál de las dos le das el crédito?','Se llama colinealidad. Normalmente se quita una.'),
el('Columnas “hombre” y “mujer” con 0 y 1, donde siempre una es 1. ¿Sobra una?','Sí, una es 1 menos la otra',['Sí, una es 1 menos la otra','No, son distintas','Sobran las dos'],'Si sabes una, sabes la otra.','Por eso se quita una categoría al crear columnas de ceros y unos.')])
lec('La sombra de un vector',[
T('Proyectar a sobre b es buscar su sombra: el punto de la línea de b que queda más cerca de a.',graf=pl('La sombra de a',r=[-1,7,-1,5],vec=[v(6,2,'b',1),v(3,4,'a')],seg=[[3,4,3.9,1.3]],pts=[[3.9,1.3,'',2]]),fo=['sombra = (a·b / b·b) b']),
T('Lo que falta entre a y su sombra forma una esquina recta con b. Es la parte de a que b no puede explicar: el error.')],[
nu('a = (3, 4) y b = (1, 0). ¿Cuál es el primer número de la sombra?',3,'(3*1+4*0)/(1)*1','La sombra sobre el piso.','(3, 0): solo queda lo que avanza a la derecha.'),
nu('a·b = 10 y b·b = 5. ¿Por cuánto se multiplica b?',2,'10/5','a·b entre b·b.','La sombra mide dos veces b.'),
mo('Mueve el punto sobre b hasta que quede lo más cerca posible de a.','k',[0,1.5,.1,.1],[['=k','cuánto de b','',1],['=sqrt((6*k-3)**2+(2*k-4)**2)','distancia','',2]],['=(6*k-3)**2+(2*k-4)**2',8,8.2],'0.6 o 0.7',pl(k=.1,r=[-1,8,-1,5],vec=[v(6,2,'b',1),v(3,4,'a')],seg=[[3,4,'6*k','2*k']],pts=[['6*k','2*k','',2]]),'La línea punteada debe caer derecha sobre b.','La distancia más corta siempre forma una esquina recta.',ctl='Cuánto de b'),
py(w,'Calcula la proyección de a sobre b.','print((a @ b) / (b @ b) * b)','(a @ b) / (b @ b) * b','Un número por el vector b.',**N('a = np.array([3, 4])\nb = np.array([1, 0])','a = np.array([2, 2])\nb = np.array([0, 4])')),
el('La sombra de a sobre b mide cero. ¿Qué son?','Perpendiculares',['Perpendiculares','Iguales','Opuestos'],'Luz justo desde arriba de una vara de pie.','b no explica nada de a.'),
el('En una regresión, ¿qué es la sombra?','La predicción',['La predicción','El error','El promedio'],'Es lo más cerca que se puede llegar con tus columnas.','Y lo que falta es el error.')])
lec('La mejor recta, sin adivinar',[
T('Con 100 puntos ninguna recta pasa por todos. Mínimos cuadrados busca la que deja la menor suma de errores al cuadrado.',graf=di([[1,2],[2,3.1],[3,3.9],[4,5.2],[5,5.8]],'La recta más cercana',recta=[.97,1.09],x=[0,6],y=[0,8])),
Y('Hay una fórmula directa: (XᵀX) w = Xᵀy. X lleva una columna de unos, que es la que permite el término b.','import numpy as np\nX = np.array([[1, 1], [2, 1], [3, 1], [4, 1]])\ny = np.array([3, 5, 7, 9])\nw = np.linalg.solve(X.T @ X, X.T @ y)\nprint(w.round(2))')],[
el('En el ejemplo salió w = (2, 1). ¿Cuál es la recta?','y = 2x + 1',['y = 2x + 1','y = x + 2','y = 2x − 1'],'Primero la pendiente, luego los unos.','Con x = 4: 9. Exacto.'),
el('¿Para qué es la columna de unos?','Para que la recta no tenga que pasar por el origen',['Para que la recta no tenga que pasar por el origen','Para contar renglones','Es un relleno'],'Un número por 1 es él mismo.','Ese peso es b.'),
py(b,'Encuentra los pesos con la fórmula.','A = X.T @ X\nb = X.T @ y\nprint(np.linalg.solve(A, b).round(2))','Arma los dos lados y resuelve.','Es lo que hace LinearRegression por dentro, con más cuidados.',**N('X = np.array([[1, 1], [2, 1], [3, 1]])\ny = np.array([2, 4, 5])','X = np.array([[0, 1], [1, 1], [2, 1]])\ny = np.array([1, 1, 4])'),bl=['print(np.linalg.solve(A, b).round(2))','b = X.T @ y','A = X.T @ X','A = X @ y'],lin=True),
nu('Predicciones 3, 5 y 7. Reales 3, 6 y 5. ¿Cuánto suman los errores al cuadrado?',5,'0+1+4','0, 1 y −2.','0 + 1 + 4.'),
mo('Mueve la pendiente hasta tener la menor suma de errores al cuadrado.','pendiente',[0,2,.1,.2],[['pend','pendiente','',1],['error','suma de errores²','',2]],['error',0,.16],'1',di([[1,2],[2,3.1],[3,3.9],[4,5.2],[5,5.8]],x=[0,6],y=[0,8]),'Sigue bajando hasta que vuelva a subir.','La fórmula llega aquí en un solo paso.',ctl='Pendiente'),
el('Un solo punto está lejísimos de los demás. ¿Qué le hace a la recta?','La jala, porque su error se eleva al cuadrado',['La jala, porque su error se eleva al cuadrado','Nada','La borra'],'Un error de 10 pesa 100.','Por eso se revisan los atípicos antes.')])
lec('Acercarse sin llegar',[
T('Un límite pregunta a qué valor te acercas. (x² − 1)/(x − 1) no existe en x = 1, pero muy cerca vale casi 2.',tb=tb(['x','resultado'],[['0.9','1.9'],['0.99','1.99'],['1','no existe'],['1.01','2.01'],['1.1','2.1']],'Cerca de 1')),
T('Esta idea permite dividir entre cantidades casi cero sin romper nada. Con ella se construye la derivada.',fo=['lím (x → 1) = 2'])],[
nu('1/x, cuando x crece sin parar. ¿A qué número se acerca?',0,'0','1/10, 1/100, 1/1000...','Nunca llega, pero se acerca todo lo que quieras.'),
nu('¿A qué se acerca (x² − 4)/(x − 2) cuando x se acerca a 2?',4,'2+2','Prueba con x = 2.01.','4.01. Porque es igual a x + 2, salvo en x = 2.'),
py(w,'Muestra (x**2 - 1) / (x - 1) para cada x de la lista, con 3 decimales.','print([round((x ** 2 - 1) / (x - 1), 3) for x in xs])','Una lista por comprensión.','Se ve cómo se acerca a 2.',**S('xs = [1.1, 1.01, 1.001]','xs = [0.9, 0.99]')),
el('La sigmoide, cuando x crece sin parar, se acerca a...','1',['1','0.5','infinito'],'Recuerda su forma de S.','Muy seguro, pero nunca 100%.'),
el('Una función da un salto en x = 3: por la izquierda llega a 1 y por la derecha a 5. ¿Tiene límite en 3?','No, los dos lados no coinciden',['No, los dos lados no coinciden','Sí, es 3','Sí, es 1'],'Los dos caminos deben llegar al mismo lugar.','Como los precios que cambian de golpe a medianoche.'),
nu('Inviertes 1 peso al 100% anual, y te pagan el interés en n partes: (1 + 1/n)ⁿ. Con n enorme, ¿a qué se acerca? Con 2 decimales.',2.72,'round(math.e,2)','Es un número famoso.','De aquí sale el número e.')])
lec('La derivada: pendiente en un punto',[
T('En una curva la pendiente cambia en cada lugar. La derivada es la pendiente de la recta que apenas la toca en un punto.',graf=fu('x*x',[-1,3],[-1,9],'y = x²',tan=1.5)),
T('Se calcula con dos puntos que se acercan. Cuando la distancia h es casi cero, la recta que los une se vuelve la tangente.',graf=fu('x*x',[-1,3],[-1,9],'De dos puntos a uno',sec=[1,2.2]),fo=["f'(x) = lím  (f(x + h) − f(x)) / h"])],[
mo('Acerca el segundo punto y mira la pendiente. Llega a h = 0.1.','k',[.1,2,.1,1.8],[['=k','h','',1],['=((1+k)**2-1)/k','pendiente','',2]],['=k',.05,.15],'0.1',fu('x*x',[-1,3.2],[-1,9],k=1.8,sec=[1,'1+k']),'Todo hacia la izquierda.','2.1. Con h más chica se acerca a 2: esa es la derivada en x = 1.',ctl='Distancia h'),
mo('Mueve el punto hasta que la tangente quede plana.','k',[-2,3,.25,2.5],[['=k','x','',2],['=2*k-1','pendiente','',2]],['=2*k-1',-.05,.05],'0.5',fu('x*x-x+1',[-2,3],[-1,7],k=2.5,tan='k'),'Baja al fondo.','Donde la derivada es cero hay un fondo o una cima.',ctl='Lugar'),
el('La derivada es positiva en un punto. ¿Qué hace la función ahí?','Va subiendo',['Va subiendo','Va bajando','Está en cero'],'Pendiente positiva.','Negativa: baja. Cero: plana.'),
py(w,'Aproxima la derivada de f en x = 3 con h. Redondea a 2 decimales.','print(round((f(3 + h) - f(3)) / h, 2))','(f(3 + h) - f(3)) / h','Derivar por la fuerza: siempre sirve para comprobar.',**S('def f(x):\n    return x ** 2\nh = 0.0001','def f(x):\n    return 5 * x + 1\nh = 0.0001')),
el('Un coche avanza. Si f es su posición, ¿qué es la derivada?','Su velocidad',['Su velocidad','Su distancia total','Su gasolina'],'¿Qué tan rápido cambia la posición?','El velocímetro mide una derivada.'),
el('La derivada de una recta y = 4x + 7 es...','4 en todos lados',['4 en todos lados','7','4x'],'Una recta no cambia de inclinación.','Su pendiente es m, siempre.')])
lec('La regla de las potencias',[
T('No hay que calcular límites cada vez. Para xⁿ: baja el exponente y réstale uno.',tb=tb(['función','derivada'],[['x²','2x'],['x³','3x²'],['x¹⁰','10x⁹'],['x','1'],['7','0']],'La regla')),
T('Un número solo no cambia, así que su derivada es 0. Y un número que multiplica se queda: la de 5x² es 5 × 2x = 10x.',graf=fu([dict(e='x*x',n='x²'),dict(e='2*x',n='2x, su derivada',p=1)],[-2,3],[-4,9]))],[
el('¿Cuál es la derivada de x⁴?','4x³',['4x³','x³','4x⁴'],'Baja el 4 y resta uno.','Así de mecánico.'),
nu('La derivada de x² es 2x. ¿Cuánto vale en x = 5?',10,'2*5','Pon 5 en 2x.','Ahí la curva sube 10 por cada paso.'),
el('¿Cuál es la derivada de 3x²?','6x',['6x','3x','6x²'],'3 por 2x.','El 3 espera afuera.'),
nu('f(x) = x³. ¿Cuánto vale su derivada en x = 2?',12,'3*2**2','3x², con x = 2.','3 por 4.',si=[[8,'Ese es f(2). Falta derivar.']]),
el('¿Cuál es la derivada de 100?','0',['0','1','100'],'¿Cambia un número fijo?','Los costos fijos no afectan la decisión de producir uno más.'),
py(w,'Muestra la derivada de x elevado a n: n * x ** (n - 1).','print(n * x ** (n - 1))','n * x ** (n - 1)','La regla, escrita en una línea.',**S('x = 2\nn = 3','x = 5\nn = 2'))])
lec('Derivar una suma',[
T('Cada parte se deriva por su lado y se suman. La derivada de x² + 3x + 5 es 2x + 3.',tb=tb(['parte','derivada'],[['x²','2x'],['3x','3'],['5','0']],'x² + 3x + 5')),
T('En un producto o una división hay más reglas. Con sumas, potencias y la regla de la cadena alcanza para casi todo el machine learning.')],[
el('¿Cuál es la derivada de x² − 6x + 9?','2x − 6',['2x − 6','2x + 9','x − 6'],'Parte por parte.','El 9 desaparece.'),
nu('f(x) = x² − 6x + 9. ¿En qué x la derivada vale 0?',3,'6/2','2x − 6 = 0.','Ahí está el fondo de la U.'),
nu('El error es E(w) = 2w² − 8w + 10. ¿Qué pendiente tiene en w = 0?',-8,'4*0-8','La derivada es 4w − 8.','Negativa: hay que aumentar w para bajar.',neg=1),
el('¿Cuál es la derivada de 4x³ + 2x?','12x² + 2',['12x² + 2','12x³ + 2','4x² + 2'],'4 por 3x² y luego 2.','Pieza por pieza.'),
el('La ganancia es G(x) = −x² + 40x − 100. ¿Qué dice G′(x) = 0?','Dónde está la ganancia máxima',['Dónde está la ganancia máxima','Dónde pierdes todo','Cuánto cuesta producir'],'La cima es plana.','−2x + 40 = 0, x = 20.'),
py(w,'Escribe la derivada de x² − 6x + 9 como la función d, y muestra d(5).','def d(x):\n    return 2 * x - 6\nprint(d(5))','return 2 * x - 6','A la derecha del fondo, la pendiente es positiva.',prueba='print(d(3), d(0))')])
lec('Las derivadas de e y del logaritmo',[
T('eˣ es especial: su derivada es ella misma. Mientras más alta, más rápido crece.',graf=fu('exp(x)',[-2,2.5],[-1,9],'eˣ',tan=1)),
T('La del logaritmo natural es 1/x: crece rápido al inicio y luego casi nada. La de la sigmoide es σ(1 − σ).',tb=tb(['función','derivada'],[['eˣ','eˣ'],['ln x','1/x'],['σ(x)','σ(x) (1 − σ(x))']],'Las tres más usadas'))],[
nu('¿Cuánto vale la derivada de eˣ en x = 0?',1,'math.exp(0)','Es la misma función: e⁰.','Altura 1, pendiente 1.'),
nu('¿Cuánto vale la derivada de ln x en x = 4?',.25,'1/4','1/x.','A más x, más plana.'),
nu('La sigmoide vale 0.5 en el centro. ¿Cuánto vale ahí su derivada?',.25,'.5*(1-.5)','0.5 por (1 − 0.5).','Es lo más que llega a valer.'),
el('Lejos del centro la derivada de la sigmoide es casi 0. ¿Qué problema da al entrenar redes?','El aprendizaje casi se detiene',['El aprendizaje casi se detiene','El modelo explota','Ninguno'],'Sin pendiente no hay hacia dónde moverse.','Se llama gradiente que se desvanece. Por eso hoy se usa más ReLU.'),
mo('Busca dónde la pendiente de ln x vale 0.5.','k',[.5,5,.25,.5],[['=k','x','',2],['=1/k','pendiente','',2]],['=1/k',.49,.51],'2',fu('log(x)',[.1,5],[-2,2],k=.5,tan='k'),'La pendiente es 1/x.','1/2.',ctl='Lugar'),
py(w,'Escribe la derivada de la sigmoide: con s = sig(x), muestra s * (1 - s), redondeado a 3 decimales.','s = sig(x)\nprint(round(s * (1 - s), 3))','Primero s, luego s * (1 - s).','No hace falta otra exponencial: se reusa s.',**N('def sig(x):\n    return 1 / (1 + np.exp(-x))\nx = 2','def sig(x):\n    return 1 / (1 + np.exp(-x))\nx = 0'))])
lec('La regla de la cadena',[
T('Si una función está dentro de otra, los cambios se multiplican. Si el engrane A gira 3 veces por cada vuelta de B, y B 2 por cada vuelta de C, A gira 6 por cada vuelta de C.',fo=['(f(g(x)))′ = f′(g(x)) · g′(x)']),
T('Para (3x + 1)²: la de afuera da 2(3x + 1) y la de adentro da 3. Juntas, 6(3x + 1).',tb=tb(['capa','derivada'],[['afuera: ( )²','2( )'],['adentro: 3x + 1','3'],['juntas','2(3x + 1) × 3']],'(3x + 1)²'))],[
nu('A cambia 4 por cada cambio de B, y B cambia 5 por cada cambio de C. ¿Cuánto cambia A por cada C?',20,'4*5','Se multiplican.','Eslabón por eslabón.'),
el('¿Cuál es la derivada de (2x + 5)²?','4(2x + 5)',['4(2x + 5)','2(2x + 5)','(2x + 5)'],'Afuera: 2( ). Adentro: 2.','El error más común es olvidar la de adentro.'),
nu('f(x) = (x − 4)². ¿Cuánto vale su derivada en x = 7?',6,'2*(7-4)','2(x − 4) por 1.','2 por 3.'),
nu('El error es (wx − y)², con x = 2, y = 6 y w = 1. La derivada respecto a w es 2(wx − y)x. ¿Cuánto vale?',-16,'2*(1*2-6)*2','2 × (2 − 6) × 2.','Negativa: conviene subir w. Así aprende un modelo.',neg=1),
el('¿Cuál es la derivada de e^(3x)?','3e^(3x)',['3e^(3x)','e^(3x)','3x e^(3x)'],'Afuera se queda igual, por la de adentro.','La de 3x es 3.'),
el('Una red neuronal es función dentro de función dentro de función. ¿Cómo se deriva?','Con la cadena, de la última capa a la primera',['Con la cadena, de la última capa a la primera','No se puede','Probando valores'],'Muchos eslabones.','Eso es backpropagation: la regla de la cadena, con mucha paciencia.')])
lec('Fondos y cimas',[
T('Donde la derivada es 0 la curva está plana: puede ser un fondo, una cima o un descanso.',graf=fu('x**3/3-x**2-3*x+6',[-3,5],[-5,10],'Una cima y un fondo',pts=[[-1,None,'cima'],[3,None,'fondo']])),
T('Receta: deriva, iguala a cero, resuelve y revisa. Si antes bajaba y después sube, es un fondo.',tb=tb(['antes','después','es'],[['baja (−)','sube (+)','un fondo'],['sube (+)','baja (−)','una cima'],['sube (+)','sube (+)','un descanso']],'Cómo saber'))],[
nu('f(x) = x² − 10x + 30. ¿En qué x está el fondo?',5,'10/2','2x − 10 = 0.','La derivada encuentra lo que antes buscabas a mano.'),
nu('En ese fondo, ¿cuánto vale f?',5,'25-50+30','Pon x = 5 en la función original.','El lugar es 5 y el valor también, por casualidad.',txt='f(x) = x² − 10x + 30'),
nu('Vendes x pasteles y ganas −x² + 24x. ¿Cuántos te dan la mayor ganancia?',12,'24/2','−2x + 24 = 0.','Hacer más de 12 ya te hace perder.'),
el('La derivada pasa de negativa a positiva. ¿Qué hay ahí?','Un fondo',['Un fondo','Una cima','Nada'],'Bajaba y ahora sube.','Justo lo que busca el entrenamiento.'),
to('Toca el fondo más bajo de todos.',2,'el de la derecha',fu('0.08*x**4-0.05*x**3-1.1*x**2+0*x+5',[-4,4.5],[-1,8],pts=[[-2.39,None],[0,None],[2.86,None]]),'Hay dos fondos. ¿Cuál está más abajo?','El otro es un mínimo local. Un modelo puede quedarse atorado ahí.'),
el('Un excursionista con niebla baja siempre hacia donde siente bajada. ¿Llega al valle más profundo?','No siempre, puede quedar en un hoyo menor',['No siempre, puede quedar en un hoyo menor','Sí, siempre','Nunca'],'Solo ve lo que tiene a sus pies.','Así trabaja el descenso de gradiente.')])
lec('Hacia dónde se dobla',[
T('La segunda derivada es la derivada de la derivada. Dice cómo cambia la pendiente: positiva, la curva sonríe; negativa, está triste.',graf=fu([dict(e='x*x-2',n="f'' = 2, sonríe"),dict(e='4-x*x',n="f'' = −2, triste")],[-3,3],[-3,5])),
T('Una función que siempre sonríe se llama convexa: tiene un solo fondo. Entrenar ahí es fácil, porque cualquier bajada llega al mejor lugar.')],[
nu('f(x) = x³. ¿Cuánto vale su segunda derivada en x = 2?',12,'6*2','Primera: 3x². Segunda: 6x.','Derivar dos veces.'),
el('En un punto plano la segunda derivada es positiva. ¿Qué es?','Un fondo',['Un fondo','Una cima','No se sabe'],'La curva sonríe.','Una forma rápida de saberlo sin mirar los lados.'),
el('¿Cuál función es convexa?','x²',['x²','−x²','x³'],'¿Cuál sonríe siempre?','El error de una regresión lineal también.'),
el('Las ventas suben, pero cada mes suben menos. ¿Qué signo tiene la segunda derivada?','Negativo',['Negativo','Positivo','Cero'],'La pendiente se va haciendo más chica.','Un aviso temprano: siguen subiendo, pero se frenan.'),
el('Si la función es la posición de un coche, ¿qué es la segunda derivada?','La aceleración',['La aceleración','La velocidad','El kilometraje'],'¿Cómo cambia la velocidad?','Posición, velocidad, aceleración.'),
el('¿Por qué alegra que el error de tu modelo sea convexo?','Porque hay un solo fondo',['Porque hay un solo fondo','Porque es más rápido de dibujar','Porque no tiene derivada'],'¿Puedes quedar atorado?','Sin mínimos falsos. Las redes neuronales no tienen esa suerte.')])
lec('Una derivada por cada variable',[
T('Si f depende de dos cosas, se deriva respecto a una y la otra se trata como un número fijo. Se llama derivada parcial y se escribe con ∂.',tb=tb(['f = x² + 3xy',''],[['∂f/∂x','2x + 3y'],['∂f/∂y','3x']],'Dos parciales')),
T('Cada parcial contesta: si muevo solo esta perilla, ¿cuánto cambia el resultado?')],[
el('f = x² + y². ¿Cuál es ∂f/∂x?','2x',['2x','2x + 2y','2y'],'y² es un número fijo: su derivada es 0.','Solo se mueve x.'),
nu('f = 3xy. ¿Cuánto vale ∂f/∂x cuando y = 4?',12,'3*4','3y, con y = 4.','x por algo fijo: queda lo fijo.'),
el('f = 5x + y³. ¿Cuál es ∂f/∂y?','3y²',['3y²','5 + 3y²','5'],'5x está quieto.','Desaparece lo que no tiene y.'),
nu('Ventas = 2 × anuncios + 0.5 × descuento. Si aumentas 1 el descuento, ¿cuánto cambian?',.5,'.5','Solo se mueve el descuento.','La parcial es el peso de esa variable.'),
el('Un modelo tiene un millón de pesos. ¿Cuántas parciales tiene su error?','Un millón',['Un millón','Una','Dos'],'Una por perilla.','Y se calculan todas en cada paso del entrenamiento.'),
py(w,'Aproxima ∂f/∂x en (x, y): mueve solo x un poquito, h. Redondea a 2.','print(round((f(x + h, y) - f(x, y)) / h, 2))','(f(x + h, y) - f(x, y)) / h','y se queda quieta.',**S('def f(x, y):\n    return x ** 2 + 3 * x * y\nx, y, h = 2, 1, 0.00001','def f(x, y):\n    return x * y\nx, y, h = 5, 7, 0.00001'))])
lec('El gradiente apunta cuesta arriba',[
T('Junta todas las parciales en un vector: ese es el gradiente, ∇f. Apunta hacia donde la función sube más rápido.',graf=pl('f = x² + y²: el gradiente apunta hacia afuera',vec=[v(1,.5,'',0,o=[2,1]),v(-1,.5,'',0,o=[-2,1]),v(1,-.75,'',0,o=[2,-1.5]),v(-1,-1,'',0,o=[-2,-2]),v(0,1,'',0,o=[0,2])],pts=[[0,0,'fondo',2]])),
T('Para bajar, camina al lado contrario: −∇f. Su largo dice qué tan inclinado está. En el fondo mide cero.',fo=['∇f = (∂f/∂x, ∂f/∂y)'])],[
nu('f = x² + y². En (3, 4), ¿cuál es el primer número del gradiente?',6,'2*3','2x.','El gradiente es (6, 8).'),
nu('¿Y cuánto mide ese gradiente (6, 8)?',10,'raiz(36+64)','La norma.','Bastante inclinado.'),
el('El gradiente del error es (4, −2). ¿Hacia dónde mueves los pesos para bajar?','(−4, 2)',['(−4, 2)','(4, −2)','(2, 4)'],'El lado contrario.','Signo cambiado en cada peso.'),
el('El gradiente mide 0. ¿Dónde estás?','En un lugar plano',['En un lugar plano','En lo más alto siempre','Perdido'],'Fondo, cima o silla de montar.','Ahí el entrenamiento se detiene.'),
to('Con f = x² + y², toca el punto donde el gradiente es más grande.',1,'(4, 3)',pl(pts=[[1,1],[4,3],[-2,1],[0,-2]]),'El más lejos del centro.','Mientras más lejos, más inclinado.'),
py(w,'Escribe el gradiente de x² + y² en p: es 2 * p. Muestra también su norma.','g = 2 * p\nprint(g)\nprint(np.linalg.norm(g))','g = 2 * p y luego np.linalg.norm(g).','Un vector: la dirección y qué tan empinado.',**N('p = np.array([3, 4])','p = np.array([0, -1])'))])
lec('Bajar paso a paso',[
T('Descenso de gradiente: calcula la pendiente, da un paso al lado contrario y repite. Es como bajar una montaña con los ojos cerrados.',graf=fu('(x-3)**2+1',[-1,6],[0,18],pts=[[-.5,None,'1'],[.9,None,'2'],[1.74,None,'3'],[2.24,None,'4']]),fo=['w = w − η · pendiente']),
Y('η, la tasa de aprendizaje, dice qué tan largo es el paso. Mira cómo w se acerca solo al 3.','w = 0\nfor i in range(6):\n    pendiente = 2 * (w - 3)\n    w = w - 0.2 * pendiente\n    print(round(w, 2))')],[
nu('w = 5, la pendiente es 4 y η = 0.1. ¿Cuál es el nuevo w?',4.6,'5-.1*4','5 menos 0.1 por 4.','Un pasito a la izquierda.'),
nu('w = 1, la pendiente es −6 y η = 0.5. ¿Cuál es el nuevo w?',4,'1+3','1 menos 0.5 por −6.','Menos por menos: avanzó a la derecha.',si=[[-2,'Restar un negativo es sumar.']]),
py(b,'Arma el entrenamiento completo.','for i in range(100):\n    g = 2 * (w - 3)\n    w = w - 0.1 * g\nprint(round(w, 2))','Pendiente, paso, repetir. Al final se muestra.','En cuatro renglones está el corazón del machine learning.',**S('w = 0','w = 10'),bl=['print(round(w, 2))','    w = w - 0.1 * g','    g = 2 * (w - 3)','for i in range(100):','    w = w + 0.1 * g'],lin=True),
el('¿Cuándo conviene parar?','Cuando el error casi ya no baja',['Cuando el error casi ya no baja','Al primer paso','Cuando w es 0'],'¿Vale la pena otro paso?','O cuando empieza a empeorar con datos nuevos.'),
ok('Ordena una vuelta del entrenamiento.',['Predecir','Medir el error','Calcular el gradiente','Mover los pesos'],'Sin predicción no hay error.','Esta vuelta se repite millones de veces.'),
el('¿Por qué los pasos se hacen más cortos solos cerca del fondo?','Porque la pendiente se hace pequeña',['Porque la pendiente se hace pequeña','Porque η cambia','Por suerte'],'El paso es η por la pendiente.','Freno automático.')])
lec('El tamaño del paso',[
T('Pasos muy chicos: tardas una eternidad. Muy grandes: te pasas de un lado a otro y hasta te alejas.',graf=li(['0','1','2','3','4','5'],[dict(n='η chica',v=[9,8.3,7.6,7,6.5,6]),dict(n='η buena',v=[9,3.2,1.2,.4,.15,.05]),dict(n='η grande',v=[9,10.9,13.2,16,19.3,23.4])],'Error en cada paso')),
Y('Con η = 1.1 el valor rebota cada vez más lejos.','w = 0\nfor i in range(5):\n    w = w - 1.1 * 2 * (w - 3)\n    print(round(w, 2))')],[
el('El error sube en cada paso. ¿Qué haces?','Bajo la tasa de aprendizaje',['Bajo la tasa de aprendizaje','La subo','Doy más pasos'],'Te estás pasando del fondo.','Prueba con una décima parte.'),
el('El error baja, pero lentísimo. ¿Qué pruebas?','Subir un poco la tasa',['Subir un poco la tasa','Bajarla más','Borrar los datos'],'Pasos de hormiga.','Se suele probar 0.1, 0.01, 0.001.'),
mo('Encuentra una tasa que llegue al fondo en un solo paso desde w = 0. El fondo está en 3.','k',[.1,1,.1,.1],[['=k','η','',1],['=k*6','nuevo w','',1]],['=k*6',2.9,3.1],'0.5',fu('(x-3)**2+1',[-1,7],[0,18],k=.1,pts=[[0,None,'inicio'],['k*6',None]]),'La pendiente en 0 es −6.','En una parábola existe el paso perfecto. En la vida real hay que tantear.',ctl='Tasa η'),
py(w,'Da n pasos con la tasa eta y muestra w redondeado a 2 decimales. La pendiente es 2 * (w - 3).','for i in range(n):\n    w = w - eta * 2 * (w - 3)\nprint(round(w, 2))','for i in range(n): y adentro el paso.','Cambia eta y verás todo un mundo.',**S('w, n, eta = 0, 20, 0.1','w, n, eta = 0, 4, 1.0')),
el('¿Qué gráfica revisas siempre al entrenar?','El error en cada paso',['El error en cada paso','Un pastel de los pesos','El histograma de η'],'¿Va bajando?','La curva de aprendizaje: el pulso del entrenamiento.'),
el('Muchos empiezan con pasos grandes y los van haciendo chicos. ¿Por qué?','Avanzar rápido lejos y afinar cerca',['Avanzar rápido lejos y afinar cerca','Para gastar menos luz','Es una moda'],'¿Cómo te estacionas?','Rápido en la carretera, despacio al final.')])
lec('La integral: sumar el área',[
T('La integral mide el área bajo una curva. Se parte en barras delgadas y se suman. Mientras más delgadas, más exacta.',graf=fu('4-(x-2)**2',[0,4],[0,5],'Con 8 barras',area=[0,4],rie=8,med=1)),
T('Si la curva es velocidad, el área es la distancia. Si es ventas por día, el área es la venta total.',graf=fu('4-(x-2)**2',[0,4],[0,5],'El área exacta',area=[0,4]),fo=['∫ f(x) dx'])],[
nu('Vas a 60 km/h durante 3 horas. ¿Qué área hay bajo la recta?',180,'60*3','Un rectángulo de 60 por 3.','180 kilómetros.',u=' km'),
nu('Un triángulo va de (0, 0) a (4, 8). ¿Cuánta área hay bajo la recta de 0 a 4?',16,'4*8/2','Base por altura entre 2.','Integrar una recta es medir un triángulo.',graf=fu('2*x',[0,5],[0,10],area=[0,4])),
mo('Agrega barras hasta que la suma se acerque a 10.67, el área real.','k',[1,12,1,1],[['=k','barras','',0],['=32/3+16/(3*k*k)','suma','',2]],['=k',7.5,12.5],'8',fu('4-(x-2)**2',[0,4],[0,5],k=1,area=[0,4],rie='k',med=1),'Más barras, menos hueco.','Con barras infinitas sería exacta.',ctl='Número de barras'),
py(w,'Suma las áreas: cada altura de y por el ancho dx.','print((y * dx).sum())','(y * dx).sum()','Una integral en una línea.',**N('dx = 0.5\nx = np.arange(0, 2, dx)\ny = 2 * x','dx = 1\nx = np.arange(0, 3, dx)\ny = x ** 2')),
el('Una parte de la curva está debajo del cero. ¿Qué pasa con esa área?','Cuenta como negativa',['Cuenta como negativa','No cuenta','Vale doble'],'Si es ganancia por día, ¿qué son los días bajo cero?','Pérdidas que se restan.'),
el('¿Qué se integra en una curva de campana para saber cuánta gente mide entre 1.60 y 1.70?','El área entre 1.60 y 1.70',['El área entre 1.60 y 1.70','La altura en 1.65','El pico'],'Probabilidad es área.','Toda el área de la campana vale 1.')])
lec('Derivar y acumular se deshacen',[
T('Si acumulas los cambios, recuperas el total. Si derivas el total, recuperas los cambios. Son contrarias, como sumar y restar.',tb=tb(['día','venta','acumulado'],[['1','5','5'],['2','8','13'],['3','4','17']],'cumsum y diff')),
T('Por eso para integrar xⁿ se hace lo contrario de derivar: sube el exponente y divide entre él.',fo=['∫ x² dx = x³ / 3','∫₀³ x² dx = 27/3 − 0 = 9'])],[
el('¿Cuál función tiene como derivada 2x?','x²',['x²','2','x³'],'Piensa al revés.','Y también x² + 7: el número fijo se pierde al derivar.'),
nu('La integral de 2x es x². ¿Cuánta área hay entre 1 y 4?',15,'16-1','4² menos 1².','El valor al final menos el valor al inicio.'),
nu('∫ x² dx de 0 a 3, usando x³/3, ¿cuánto da?',9,'27/3','3³/3 menos 0.','Sin barras ni aproximaciones.'),
py(w,'Muestra el acumulado de v con cumsum.','print(v.cumsum())','v.cumsum()','Una integral para datos de verdad.',**N('v = np.array([5, 8, 4])','v = np.array([1, 1, 1, 1])')),
py(w,'Te dan el total acumulado. Recupera los cambios con np.diff.','print(np.diff(t))','np.diff(t)','Una derivada para datos de verdad.',**N('t = np.array([5, 13, 17])','t = np.array([1, 2, 4, 8])')),
el('Tienes la velocidad de una bici cada segundo. ¿Cómo sacas la distancia?','La acumulo, es decir, la integro',['La acumulo, es decir, la integro','La derivo','Saco el promedio'],'Velocidad es el cambio de la posición.','Suma los cambios y tienes el total.')])
lec('Cuando ya sabes algo',[
T('P(A | B) se lee “la probabilidad de A, si ya pasó B”. Solo miras los casos donde pasó B, y cuentas cuántos tienen A.',tb=tb(['','compró','no compró','total'],[['vio anuncio','30','70','100'],['no lo vio','20','180','200'],['total','50','250','300']],'300 personas'),fo=['P(A | B) = P(A y B) / P(B)']),
T('P(A | B) no es P(B | A). Casi todos los doctores tienen bata, pero no todos los que tienen bata son doctores.')],[
nu('De los 100 que vieron el anuncio, 30 compraron. ¿Cuánto es P(compró | vio)?',.3,'30/100','Solo cuentan los que lo vieron.','30%.',tb=tb(['','compró','no compró'],[['vio','30','70'],['no vio','20','180']])),
nu('De los 50 que compraron, 30 lo vieron. ¿Cuánto es P(vio | compró)?',.6,'30/50','Ahora solo cuentan los que compraron.','Mismos 30, otra pregunta.'),
nu('P(lluvia y tráfico) = 0.24 y P(lluvia) = 0.3. ¿Cuánto es P(tráfico | lluvia)?',.8,'.24/.3','0.24 entre 0.3.','Si llueve, casi seguro hay tráfico.'),
el('P(compró | vio) = 0.3 y P(compró | no vio) = 0.1. ¿Qué dices?','Verlo va junto con comprar más',['Verlo va junto con comprar más','El anuncio no sirve','No se relacionan'],'El triple.','¿Lo causa? Eso solo lo dice un experimento.'),
el('A y B son independientes. ¿Cuánto es P(A | B)?','Igual a P(A)',['Igual a P(A)','0','1'],'Saber B no cambia nada.','Como dos monedas distintas.'),
py(w,'Con pandas: de los que vieron el anuncio (vio igual a 1), muestra la proporción que compró.','print(df[df["vio"] == 1]["compro"].mean())','Filtra vio == 1 y saca el promedio de compro.','Condicionar es filtrar.',antes=IP+'df = pd.read_csv("datos.csv")',archivos={'datos.csv':'vio,compro\n1,1\n1,0\n0,0\n1,0\n0,1\n1,0\n'},otros={'datos.csv':'vio,compro\n1,1\n0,0\n1,1\n1,0\n1,0\n'})])
lec('Bayes: cambiar de opinión',[
T('Bayes voltea la pregunta. Sabes qué tan seguido una persona enferma da positivo. Quieres saber si alguien con positivo está enfermo.',fo=['P(E | +) = P(+ | E) P(E) / P(+)']),
T('Con números enteros es más fácil. De 1,000 correos, 200 son spam. “Gratis” sale en 120 de los spam y en 40 de los demás.',tb=tb(['','dice gratis','no dice'],[['spam','120','80'],['normal','40','760']],'1,000 correos'))],[
nu('De los 160 correos que dicen “gratis”, 120 son spam. ¿Cuánto es P(spam | gratis)?',.75,'120/160','120 entre 160.','Antes de leerlo era 20%. La palabra lo subió a 75%.'),
nu('Una enfermedad la tiene 1 de cada 100. La prueba acierta con 90% de los enfermos. De 1,000 personas, ¿cuántos enfermos dan positivo?',9,'1000*.01*.9','10 enfermos, y detecta al 90%.','9 de 10.'),
nu('De los 990 sanos, 10% da positivo por error. ¿Cuántos son?',99,'990*.1','El 10% de 990.','Muchos más que los 9 enfermos.'),
nu('Hay 9 positivos enfermos y 99 sanos. Si das positivo, ¿qué porcentaje de probabilidad hay de estar enfermo? Redondea al entero.',8,'round(9/108*100)','9 entre 108.','Solo 8%. Por eso siempre se repite la prueba.',u='%',tol=.6),
el('¿Qué se le olvidó a quien dice “la prueba acierta 90%, entonces tengo 90% de estar enfermo”?','Que la enfermedad es rara',['Que la enfermedad es rara','Que la prueba falla','Nada, está bien'],'¿Cuántos sanos hay por cada enfermo?','El punto de partida importa muchísimo.'),
py(b,'Escribe Bayes en código.','positivo = sens * p + falsa * (1 - p)\nprint(round(sens * p / positivo, 2))','Primero la probabilidad total de dar positivo.','Enfermos que dan positivo entre todos los positivos.',**S('p, sens, falsa = 0.01, 0.9, 0.1','p, sens, falsa = 0.5, 0.8, 0.2'),bl=['print(round(sens * p / positivo, 2))','positivo = sens * p + falsa * (1 - p)','positivo = sens + falsa'],lin=True)])
lec('Lo que esperas ganar',[
T('El valor esperado es el promedio a la larga: cada resultado por su probabilidad, y se suman.',tb=tb(['resultado','probabilidad','producto'],[['ganas 100','0.2','20'],['pierdes 10','0.8','−8'],['esperado','','12']],'Un juego'),fo=['E[X] = Σ x · P(x)']),
T('No es lo que pasará una vez. En un dado el valor esperado es 3.5, que ni siquiera existe en sus caras.')],[
nu('¿Cuál es el valor esperado de un dado?',3.5,'(1+2+3+4+5+6)/6','El promedio de 1 a 6.','Lánzalo mil veces y el promedio será casi ese.'),
nu('Un boleto cuesta 50. Ganas 1,000 con probabilidad 0.02. ¿Cuánto esperas ganar por boleto, ya con el costo?',-30,'1000*.02-50','1,000 × 0.02 menos 50.','Pierdes 30 en promedio. Así ganan las loterías.',neg=1),
nu('Un seguro paga 100,000 con probabilidad 0.003. ¿Cuánto debe cobrar mínimo para no perder?',300,'100000*.003','El pago esperado.','Más sus gastos y su ganancia.',pre='$'),
py(w,'Calcula el valor esperado: la suma de x por p.','print((x * p).sum())','(x * p).sum()','¡Es un producto punto!',**N('x = np.array([100, -10])\np = np.array([0.2, 0.8])','x = np.array([1, 2, 3])\np = np.array([0.5, 0.25, 0.25])')),
el('Opción A: 100 seguros. Opción B: 50% de ganar 220. ¿Cuál tiene mayor valor esperado?','B, con 110',['B, con 110','A, con 100','Son iguales'],'0.5 por 220.','Pero B también puede dar cero. El promedio no lo dice todo.'),
el('E[X] = 5. ¿Cuánto es E[2X + 3]?','13',['13','5','10'],'2 por 5, más 3.','El valor esperado respeta sumas y multiplicaciones.')])
lec('Qué tanto varía',[
T('La varianza es el promedio de las distancias al centro, al cuadrado. Su raíz es la desviación estándar.',graf=fu([dict(e='exp(-x*x/2)/2.507',n='σ = 1'),dict(e='exp(-x*x/8)/5.013',n='σ = 2')],[-6,6],[0,.45]),fo=['Var(X) = E[(X − μ)²]']),
T('Si multiplicas los datos por 3, la varianza se multiplica por 9. Si sumas un número, no cambia. Y con variables independientes, las varianzas se suman.',tb=tb(['haces','la varianza'],[['X + 10','queda igual'],['3X','por 9'],['X + Y (independientes)','se suman']],'Reglas'))],[
nu('Datos: 2, 4 y 6. El promedio es 4. ¿Cuál es la varianza, dividiendo entre 3? Con 2 decimales.',2.67,'round((4+0+4)/3,2)','4 + 0 + 4, entre 3.','Su raíz es 1.63.'),
nu('Var(X) = 5. ¿Cuánto es Var(2X)?',20,'4*5','El 2 sale al cuadrado.','2² por 5.',si=[[10,'El factor sale al cuadrado.']]),
nu('Var(X) = 5. ¿Cuánto es Var(X + 100)?',5,'5','¿Se separan más los datos?','Todos se mueven juntos.'),
nu('Dos tiendas independientes tienen varianzas 9 y 16. ¿Cuál es la desviación de la venta total?',5,'raiz(9+16)','Suma las varianzas y luego saca raíz.','No es 3 + 4. ¡Pitágoras otra vez!',si=[[7,'Se suman las varianzas, no las desviaciones.']]),
py(w,'Calcula la varianza a mano: el promedio de (x - promedio) al cuadrado.','print(((x - x.mean()) ** 2).mean())','((x - x.mean()) ** 2).mean()','Igual a x.var().',**N('x = np.array([2, 4, 6])','x = np.array([1, 1, 5, 5])')),
el('¿Por qué invertir en 20 empresas es menos riesgoso que en una?','Al promediar, las variaciones se compensan',['Al promediar, las variaciones se compensan','Ganas 20 veces más','Es ilegal invertir en una'],'La varianza del promedio se divide entre n.','La misma razón por la que muestras grandes son más confiables.')])
lec('Probabilidad que es área',[
T('Contar éxitos en n intentos sigue la binomial. Lanza 10 monedas: lo más común es sacar 5 águilas, pero 4 y 6 también pasan mucho.',graf=ba(['0','1','2','3','4','5','6','7','8','9','10'],[.001,.01,.044,.117,.205,.246,.205,.117,.044,.01,.001],'Águilas en 10 monedas',mudo=1),fo=['P(k) = C(n, k) pᵏ (1 − p)ⁿ⁻ᵏ']),
T('Con medidas continuas, como la estatura, la probabilidad de un valor exacto es 0. Lo que tiene probabilidad es un rango: el área bajo la densidad.',graf=cu(170,8,'Estatura',de=170,a=178,area=1))],[
nu('3 monedas. ¿Cuál es la probabilidad de exactamente 2 águilas?',.375,'comb(3,2)/8','Hay 3 formas de 8.','C(3, 2) por 0.5³.'),
nu('Un anuncio convierte 10%. De 3 personas, ¿cuál es la probabilidad de que ninguna compre?',.729,'.9**3','0.9 tres veces.','p⁰ por 0.9³.'),
nu('100 intentos con probabilidad 0.3. ¿Cuántos éxitos esperas?',30,'100*.3','n por p.','Puede salir 27 o 34, y es normal.'),
el('Una densidad vale 2.5 en un punto. ¿Está mal?','No, la densidad puede pasar de 1; el área no',['No, la densidad puede pasar de 1; el área no','Sí, nada pasa de 1','Sí, debe ser negativa'],'¿Qué debe valer 1?','Si la curva es angosta, tiene que ser alta.'),
py(w,'Simula: con el generador r, haz 1000 rondas de 10 monedas con r.binomial(10, 0.5, 1000), y muestra el tamaño del resultado.','x = r.binomial(10, 0.5, 1000)\nprint(x.shape)','r.binomial(n, p, cuántas)','Cuando la fórmula es difícil, se simula.',antes=NPY+'r = np.random.default_rng(1)'),
el('¿Cuánta área total tiene cualquier densidad?','1',['1','100','Depende'],'Algo tiene que pasar.','El 100% repartido bajo la curva.')])
lec('Entrena tu primer modelo',[],[
nu('Datos: x = 2, y = 10. El modelo es y = wx y empieza con w = 1. ¿Qué predice?',2,'1*2','w por x.','Muy lejos de 10.'),
nu('¿Cuál es el error al cuadrado?',64,'(2-10)**2','Predicción 2, real 10.','Ocho al cuadrado.'),
nu('La derivada del error respecto a w es 2(wx − y)x. ¿Cuánto vale?',-32,'2*(2-10)*2','2 × (−8) × 2.','Regla de la cadena.',neg=1),
nu('Con η = 0.1, ¿cuál es el nuevo w?',4.2,'1+3.2','1 − 0.1 × (−32).','Un paso y ya predice 8.4.'),
mo('Termina tú: mueve w hasta el fondo del error.','k',[0,8,.25,1],[['=k','w','',2],['=(2*k-10)**2','error','',1]],['=(2*k-10)**2',-.1,.1],'5',fu('(2*x-10)**2',[0,8],[0,100],'Error según w',k=1,pts=[['k',None]],ex='w'),'Donde la pendiente es cero.','5 × 2 = 10. Perfecto.',ctl='Valor de w'),
py(b,'Ahora con todos los datos a la vez.','for i in range(200):\n    e = X @ w - y\n    g = 2 * X.T @ e / len(y)\n    w = w - 0.05 * g\nprint(w.round(2))','Error, gradiente, paso. Al final, los pesos.','Matrices, derivadas y descenso en cinco renglones.',**N('X = np.array([[1.0, 1], [2, 1], [3, 1]])\ny = np.array([3.0, 5, 7])\nw = np.zeros(2)','X = np.array([[1.0, 0], [0, 1]])\ny = np.array([4.0, 6])\nw = np.zeros(2)'),bl=['print(w.round(2))','    w = w - 0.05 * g','    g = 2 * X.T @ e / len(y)','    e = X @ w - y','for i in range(200):','    w = w + 0.05 * g'],lin=True),
el('Con la fórmula (XᵀX) w = Xᵀy sale directo. ¿Para qué el descenso de gradiente?','Funciona con modelos que no tienen fórmula',['Funciona con modelos que no tienen fórmula','Es más exacto','Es más corto'],'¿Hay fórmula para una red neuronal?','Con millones de pesos, bajar paso a paso es el único camino.'),
ok('Ordena lo que hace entrenar.',['Empezar con pesos cualquiera','Predecir con una matriz','Medir el error con cuadrados','Sacar el gradiente con la cadena','Dar un paso cuesta abajo y repetir'],'Todo lo de este nivel, en orden.','Lo entiendes por dentro. Muy poca gente puede decir eso.')])
L[-1]['id']='mat-i-jefe'
fin('matematicas-intermedio.json',TEC)
