from mat_ayuda import *
PRE[0]='mat-b-'
lec('Letras que guardan números',[
T('Una letra es un lugar vacío para un número. Si cada café cuesta 40, el precio de n cafés es 40n. Pegar número y letra significa multiplicar.',tb=tb(['n','40n'],[['1','40'],['2','80'],['5','200']],'Precio de n cafés')),
T('En ciencia de datos, x suele ser lo que sabes y y lo que quieres predecir. Un modelo es una expresión que convierte x en y.',fo=['y = 40x + 15'])],[
nu('Con 40n, ¿cuánto cuestan 7 cafés?',280,'40*7','Pon 7 en lugar de n.','Sustituir es cambiar la letra por su número.',pre='$'),
nu('La entrega cuesta 15 más. Con y = 40x + 15, ¿cuánto pagas por 3 cafés?',135,'40*3+15','Primero 40 por 3, luego suma 15.','Multiplicar va antes que sumar.',pre='$',si=[[720,'Sumaste antes de multiplicar.']]),
nu('¿Cuánto vale 2(x + 3) si x = 4?',14,'2*(4+3)','Lo del paréntesis va primero.','El 2 multiplica a todo el paréntesis.',si=[[11,'El 2 también multiplica al 3.']]),
el('¿Cuál es lo mismo que 2(x + 3)?','2x + 6',['2x + 6','2x + 3','5x'],'Reparte el 2 a los dos.','Se llama distribuir. Lo usarás en todas las derivadas.'),
el('¿Cuánto es 3x + 2x?','5x',['5x','6x','5x²'],'Tres cafés y dos cafés.','Solo se juntan las que llevan la misma letra.'),
py(w,'En Python el signo de multiplicar sí se escribe. Calcula 40x + 15 y muéstralo.','print(40 * x + 15)','40 * x + 15','40x en Python marca error: le falta el *.',**S('x = 3','x = 10'))])
lec('Encontrar el valor escondido',[
T('Una ecuación es una balanza: los dos lados pesan lo mismo. Si haces lo mismo en ambos, sigue equilibrada.',tb=tb(['paso','queda'],[['inicio','40x + 15 = 175'],['resta 15 a los dos','40x = 160'],['divide entre 40','x = 4']],'Paso a paso')),
T('Para dejar sola a la x se deshace en orden contrario: primero lo que suma o resta, después lo que multiplica.')],[
nu('x + 8 = 20. ¿Cuánto vale x?',12,'20-8','Resta 8 a los dos lados.','12 + 8 = 20. Siempre puedes comprobar.'),
nu('5x = 45. ¿Cuánto vale x?',9,'45/5','Divide entre 5.','Lo que multiplica se deshace dividiendo.'),
nu('Pagaste 255 con envío de 15 y cafés de 40. Resuelve 40x + 15 = 255.',6,'(255-15)/40','Quita los 15 y divide entre 40.','Seis cafés.'),
ok('Ordena los pasos para resolver 3x − 4 = 11.',['3x − 4 = 11','3x = 15','x = 5'],'Primero suma 4 a los dos lados.','Compruébalo: 3 por 5 menos 4 es 11.',mas=['3x = 7']),
nu('x / 4 = 6. ¿Cuánto vale x?',24,'6*4','Multiplica por 4.','Dividir se deshace multiplicando.'),
el('Un modelo dice que renta = 0.16 × metros. Tu renta es 16. ¿Cómo sacas los metros?','16 entre 0.16',['16 entre 0.16','16 por 0.16','16 menos 0.16'],'Deshaz la multiplicación.','100 metros. Usar un modelo al revés es despejar.')])
lec('Proporciones',[
T('Dos cosas son proporcionales cuando crecen al mismo ritmo: el doble de una, el doble de la otra. Su división siempre da igual.',tb=tb(['litros','pesos','pesos / litros'],[['1','24','24'],['5','120','24'],['10','240','24']],'Gasolina')),
T('Un porcentaje es una proporción de cada 100. Subir 20% es multiplicar por 1.20. Bajar 20% es multiplicar por 0.80.',graf=ba(['precio','sube 20%','baja 20%'],[100,120,80]))],[
nu('3 kilos cuestan 75. ¿Cuánto cuestan 8 kilos?',200,'75/3*8','Encuentra el precio de uno.','25 por kilo, por 8.',pre='$'),
nu('Un producto de 250 sube 20%. ¿En cuánto queda?',300,'250*1.2','Multiplica por 1.20.','Un solo paso, sin sumar aparte.',pre='$'),
nu('Un precio de 100 sube 20% y después baja 20%. ¿En cuánto queda?',96,'100*1.2*.8','120 y luego 80% de 120.','No regresa a 100, porque el segundo 20% es de una cantidad mayor.',si=[[100,'El 20% que baja se calcula sobre 120.']]),
el('¿Por cuánto multiplicas para bajar 35%?','0.65',['0.65','0.35','1.35'],'Te quedas con lo que no se descontó.','1 − 0.35.'),
nu('De 200 correos, 30 son spam. ¿Qué proporción es, de 0 a 1?',.15,'30/200','30 entre 200.','En datos las proporciones se escriben entre 0 y 1.'),
py(w,'La lista v tiene ventas. Muestra la proporción que cada una representa del total, con 2 decimales.','print([round(x / sum(v), 2) for x in v])','Cada una entre sum(v).','Siempre suman 1. A esto se le llama normalizar.',**S('v = [30, 50, 20]','v = [1, 3]'))])
lec('Potencias',[
T('Una potencia es multiplicar un número por sí mismo varias veces: 2³ es 2 × 2 × 2. Crece rapidísimo.',graf=ba(['2¹','2²','2³','2⁴','2⁵','2⁶'],[2,4,8,16,32,64],'Potencias de 2')),
T('Si multiplicas potencias del mismo número, los exponentes se suman. Y un exponente negativo es dividir: 10⁻³ es 1 entre 1,000.',fo=['2³ × 2² = 2⁵','10⁻³ = 0.001'])],[
nu('¿Cuánto es 3⁴?',81,'3**4','3 × 3 × 3 × 3.','No es 3 por 4.',si=[[12,'Eso es 3 × 4. Aquí es 3 por sí mismo, 4 veces.']]),
nu('2³ × 2⁴ es 2 elevado a...',7,'3+4','Suma los exponentes.','Tres doses y cuatro doses: siete doses.'),
nu('¿Cuánto es 10⁻²?',.01,'10**-2','1 entre 10².','Una centésima.'),
nu('¿Cuánto es 5⁰?',1,'5**0','Baja: 5² es 25, 5¹ es 5. Cada paso divides entre 5.','Todo número distinto de cero elevado a cero da 1.',si=[[0,'Sigue el patrón: 25, 5, ...']]),
py(w,'En Python se escribe con dos asteriscos. Muestra b elevado a n.','print(b ** n)','b ** n','^ en Python es otra cosa.',**S('b = 2\nn = 10','b = 3\nn = 3')),
el('Una computadora guarda datos en bits. Con 8 bits, ¿cuántos valores distintos hay?','256, que es 2⁸',['256, que es 2⁸','16, que es 2 × 8','64, que es 8²'],'Cada bit tiene 2 opciones y son 8.','Por eso los colores van de 0 a 255.')])
lec('Raíces',[
T('La raíz cuadrada pregunta: ¿qué número por sí mismo da esto? La raíz de 25 es 5. Es el lado de un cuadrado de área 25.',graf=pl('Un cuadrado de área 25',r=[0,8,0,6],poli=[[[1,0.5],[6,0.5],[6,5.5],[1,5.5]]],seg=[[1,.5,6,.5,'5'],[6,.5,6,5.5,'5']],sinn=1)),
T('Elevar al cuadrado y sacar raíz se deshacen. También puedes escribir la raíz como potencia de un medio: 25^0.5.',fo=['√25 = 5','25^0.5 = 5'])],[
nu('¿Cuál es la raíz cuadrada de 81?',9,'raiz(81)','¿Qué número por sí mismo da 81?','9 × 9.'),
el('La raíz de 50 está entre...','7 y 8',['7 y 8','5 y 6','24 y 26'],'7 × 7 es 49.','Es 7.07. Saber entre qué números cae evita errores.'),
nu('Un terreno cuadrado mide 144 metros cuadrados. ¿Cuánto mide cada lado?',12,'raiz(144)','La raíz del área.','12 por 12.',u=' m'),
py(w,'Con numpy, muestra la raíz de cada número de a.','print(np.sqrt(a))','np.sqrt(a)','sqrt viene de square root. Trabaja con toda la lista.',**N('a = np.array([4, 9, 16])','a = np.array([1, 100])')),
el('¿Dónde aparece la raíz en estadística?','En la desviación estándar',['En la desviación estándar','En el promedio','En la moda'],'Se elevan distancias al cuadrado, y luego...','La raíz regresa a las unidades originales.'),
mo('Mueve el lado hasta que el área del cuadrado sea 9.','k',[1,5,.25,1.5],[['=k','lado','',2],['=k*k','área','',2]],['=k*k',8.9,9.1],'3',pl(r=[0,8,0,5.5],k=1.5,poli=[[[1,.2],['1+k',.2],['1+k','.2+k'],[1,'.2+k']]],sinn=1),'Lado por lado.','La raíz de 9 es 3.',ctl='Lado')])
lec('Logaritmos sin miedo',[
T('Un logaritmo pregunta por el exponente. log₁₀ de 1,000 es 3, porque 10³ es 1,000. Más o menos, cuenta los ceros.',tb=tb(['número','log₁₀'],[['1','0'],['10','1'],['100','2'],['1,000','3'],['1,000,000','6']],'Logaritmo base 10')),
T('Los logaritmos convierten multiplicaciones en sumas y aplastan números enormes. Por eso se usan con sueldos, población o visitas.',graf=fu('log(x)/log(10)',[0.1,100],[-1,2.5],'log₁₀ de x',pts=[[10,None,'10 → 1'],[100,None,'100 → 2']]))],[
nu('¿Cuánto es log₁₀ de 100,000?',5,'math.log10(100000)','Cuenta los ceros.','10⁵ es 100,000.'),
nu('¿Cuánto es log₂ de 8?',3,'math.log2(8)','2 elevado a qué da 8.','2 × 2 × 2.'),
nu('¿Cuánto es el logaritmo de 1, en cualquier base?',0,'math.log(1)','¿A qué exponente cualquier número da 1?','Todo elevado a 0 da 1.'),
el('log(a × b) es lo mismo que...','log(a) + log(b)',['log(a) + log(b)','log(a) × log(b)','log(a + b)'],'log₁₀ de 10 × 100 es 3. ¿Y 1 y 2?','Por esto los modelos suman logaritmos en lugar de multiplicar probabilidades diminutas.'),
py(w,'Muestra el logaritmo base 10 de cada sueldo de s.','print(np.log10(s))','np.log10(s)','De 1,000 a 1,000,000 pasa a ir de 3 a 6.',**N('s = np.array([1000, 10000, 1000000])','s = np.array([10, 100])')),
el('¿Qué pasa con el logaritmo de 0?','No existe',['No existe','Es 0','Es 1'],'¿Con qué exponente llegas a cero?','Por eso se usa log(x + 1) cuando hay ceros en los datos.')])
lec('La suma con Σ',[
T('La letra griega Σ quiere decir “suma todo esto”. Abajo dice dónde empiezas, arriba dónde terminas.',fo=['Σ xᵢ = x₁ + x₂ + x₃ + ...']),
Y('Es un for que va sumando. El promedio se escribe como la suma entre cuántos son.','x = [4, 8, 6]\ntotal = 0\nfor xi in x:\n    total = total + xi\nprint(total)\nprint(sum(x) / len(x))')],[
nu('x = 3, 5, 10. ¿Cuánto es Σ xᵢ?',18,'3+5+10','Súmalos todos.','Un símbolo elegante para algo sencillo.'),
nu('x = 1, 2, 3. ¿Cuánto es Σ xᵢ²?',14,'1+4+9','Eleva cada uno y luego suma.','Primero el cuadrado de cada uno: 1 + 4 + 9.',si=[[36,'Sumaste antes de elevar. El cuadrado va en cada uno.']]),
nu('La suma Σ 2i, con i de 1 a 4, ¿cuánto da?',20,'2+4+6+8','2×1 + 2×2 + 2×3 + 2×4.','La i va tomando los valores 1, 2, 3 y 4.'),
py(b,'Traduce Σ xᵢ² a Python.','s = 0\nfor xi in x:\n    s = s + xi ** 2\nprint(s)','Empieza en cero, recorre, suma el cuadrado.','Detrás de cada Σ hay un for.',**S('x = [1, 2, 3]','x = [5, 1]'),bl=['print(s)','    s = s + xi ** 2','for xi in x:','s = 0','    s = xi ** 2'],lin=True),
py(w,'Con numpy no hace falta el ciclo. Muestra la suma de los cuadrados de x.','print((x ** 2).sum())','(x ** 2).sum()','La misma Σ, en una línea.',**N('x = np.array([1, 2, 3])','x = np.array([4, 0, 1])')),
el('¿Qué calcula (1/n) Σ xᵢ?','El promedio',['El promedio','La mediana','El máximo'],'Sumar todo y dividir entre cuántos son.','Ya puedes leer fórmulas de libros.')])
lec('Funciones: máquinas de números',[
T('Una función recibe un número y entrega otro, siempre con la misma regla. f(x) = 2x + 1 duplica y suma uno. f(3) es 7.',tb=tb(['entra x','sale f(x)'],[['0','1'],['1','3'],['2','5'],['3','7']],'f(x) = 2x + 1')),
T('Su dibujo junta todas las respuestas: abajo lo que entra, a la izquierda lo que sale.',graf=fu('2*x+1',[0,4],[0,9],'f(x) = 2x + 1',pts=[[3,None,'f(3) = 7']],guia=1))],[
nu('f(x) = x² − 1. ¿Cuánto es f(4)?',15,'4**2-1','Pon 4 donde dice x.','16 menos 1.'),
nu('Lee la gráfica. ¿Cuánto vale f(2)?',4,'2**2','Sube desde el 2 hasta la curva.','Leer una función es ir de abajo hacia la curva y de ahí a la izquierda.',graf=fu('x*x',[0,3],[0,9],'f(x)',pts=[[2,None]],guia=1)),
py(w,'Escribe la función f que regresa 3x + 2, y muestra f(5).','def f(x):\n    return 3 * x + 2\nprint(f(5))','def f(x): y adentro return 3 * x + 2.','Matemáticas y Python usan la misma idea.',prueba='print(f(0), f(-2))'),
nu('f(x) = x + 3 y g(x) = 2x. ¿Cuánto es g(f(1))?',8,'2*(1+3)','Primero f(1). Su resultado entra en g.','Una máquina detrás de otra. Así son las redes neuronales.',si=[[5,'Eso es f(g(1)). Primero va la de adentro.']]),
el('¿Cuál no es una función de x?','Una regla que a x = 2 le da 5 y también 7',['Una regla que a x = 2 le da 5 y también 7','x al cuadrado','Siempre da 4'],'Una entrada, ¿cuántas salidas?','La misma entrada debe dar siempre lo mismo.'),
el('¿Qué es un modelo de predicción?','Una función que recibe datos y da una respuesta',['Una función que recibe datos y da una respuesta','Una tabla grande','Una gráfica bonita'],'Entra algo, sale algo.','Aprender es encontrar una buena función.')])
lec('La recta',[
T('y = mx + b dibuja una recta. b es dónde empieza, cuando x es 0. m es cuánto sube por cada paso a la derecha.',graf=fu('2*x+1',[0,4],[0,10],'y = 2x + 1',pts=[[0,None,'b = 1']])),
T('Con m positiva sube, con m negativa baja y con m cero queda plana.',graf=fu([dict(e='x+1',n='m = 1'),dict(e='4-x',n='m = −1'),dict(e='2.5',n='m = 0')],[0,4],[0,5]))],[
nu('En y = 3x + 2, ¿cuánto vale y cuando x = 0?',2,'3*0+2','Pon 0 en la x.','Ahí cruza el eje: es b.'),
nu('En y = 3x + 2, si x aumenta 1, ¿cuánto aumenta y?',3,'3','Compara x = 0 con x = 1.','De 2 a 5. Eso es m.'),
mo('Mueve m hasta que la recta pase por el punto (4, 9).','k',[0,3,.25,.5],[['=k','m','',2],['=k*4+1','y en x = 4','',2]],['=k*4+1',8.9,9.1],'2',fu('k*x+1',[0,5],[0,12],'y = mx + 1',k=.5,pts=[[4,9,'(4, 9)']]),'Más parada.','2 × 4 + 1 = 9.',ctl='Valor de m'),
el('Un taxi cobra 10 de banderazo y 6 por kilómetro. ¿Cuál es su recta?','y = 6x + 10',['y = 6x + 10','y = 10x + 6','y = 16x'],'¿Qué pagas con 0 kilómetros?','b es lo fijo y m lo que depende de x.'),
to('Toca el punto donde la recta cruza el eje de la izquierda.',0,'(0, 2)',fu('x+2',[-1,4],[0,7],'y = x + 2',pts=[[0,None],[1,None],[2,None],[3,None]]),'Donde x vale 0.','En x = 0 siempre está b.'),
py(w,'Calcula m * x + b para todo el arreglo x y muéstralo.','print(m * x + b)','m * x + b','Predicciones de cinco casos a la vez.',**N('x = np.array([0, 1, 2, 3, 4])\nm = 2\nb = 1','x = np.array([10, 20])\nm = 3\nb = -1'))])
lec('La pendiente entre dos puntos',[
T('Para saber qué tan inclinada está una recta: cuánto subió entre cuánto avanzó.',graf=pl('Sube 4, avanza 2',r=[0,8,0,6],pts=[[2,1,'A'],[4,5,'B']],seg=[[2,1,4,1,'2'],[4,1,4,5,'4'],[2,1,4,5]]),fo=['m = (y₂ − y₁) / (x₂ − x₁)']),
T('La pendiente es una velocidad de cambio: pesos por kilómetro, clientes por mes, grados por hora.')],[
nu('De A (1, 2) a B (3, 8), ¿cuál es la pendiente?',3,'(8-2)/(3-1)','Subió 6 y avanzó 2.','Sube 3 por cada paso.'),
nu('De (0, 10) a (5, 0), ¿cuál es la pendiente?',-2,'(0-10)/(5-0)','Bajó 10 al avanzar 5.','Negativa: va de bajada.',neg=1),
nu('En enero había 200 clientes y en mayo 320. ¿Cuántos se ganaron por mes?',30,'(320-200)/(5-1)','De enero a mayo pasan 4 meses.','La pendiente tiene unidades: clientes por mes.',si=[[24,'De enero a mayo hay 4 meses, no 5.']]),
mo('Mueve el punto B hasta que la pendiente sea 1.','k',[0,6,.5,1],[['=k','altura de B','',1],['=(k-1)/4','pendiente','',2]],['=(k-1)/4',.99,1.01],'5',pl(r=[0,8,0,6],k=1,pts=[[2,1,'A'],[6,'k','B',1]],seg=[[2,1,6,1,'4'],[6,1,6,'k'],[2,1,6,'k']]),'Debe subir lo mismo que avanza.','Sube 4, avanza 4.',ctl='Altura de B'),
el('Una recta completamente vertical, ¿qué pendiente tiene?','No tiene, porque dividirías entre cero',['No tiene, porque dividirías entre cero','0','1'],'¿Cuánto avanza?','Subió sin avanzar.'),
py(w,'Calcula la pendiente entre (x1, y1) y (x2, y2) y muéstrala.','print((y2 - y1) / (x2 - x1))','Los paréntesis importan.','Sin paréntesis Python dividiría solo una parte.',**S('x1, y1 = 1, 2\nx2, y2 = 3, 8','x1, y1 = 0, 5\nx2, y2 = 2, 4'))])
lec('La parábola',[
T('y = x² dibuja una U. Tiene un punto más bajo, el vértice, y los dos lados son iguales.',graf=fu('x*x',[-3,3],[0,9],'y = x²',pts=[[0,None,'vértice']])),
T('Los errores de un modelo suelen formar una parábola: hay un valor perfecto y, mientras más te alejas, peor. Entrenar es buscar el fondo.',graf=fu('(x-3)**2+1',[0,6],[0,10],'Error según el valor elegido',pts=[[3,None,'el mejor']],ex='valor'))],[
nu('En y = x², ¿cuánto vale y cuando x = −3?',9,'(-3)**2','Menos por menos da más.','Por eso los dos lados de la U son iguales.',si=[[-9,'−3 × −3 es positivo.']]),
mo('Mueve x hasta encontrar el error más bajo.','k',[0,6,.25,.5],[['=k','x','',2],['=(k-4)**2+2','error','',2]],['=(k-4)**2+2',1.99,2.01],'4',fu('(x-4)**2+2',[0,6],[0,18],k=.5,pts=[['k',None]]),'Baja hasta el fondo de la U.','Acabas de hacer a mano lo que hace una computadora al entrenar.',ctl='Valor de x'),
el('¿Por qué se elevan al cuadrado los errores?','Para que los negativos no cancelen a los positivos',['Para que los negativos no cancelen a los positivos','Para que sean más pequeños','Por tradición'],'Un error de −5 y otro de 5 suman cero.','Además castiga más a los errores grandes.'),
el('y = −x². ¿Cómo se ve?','Una U de cabeza',['Una U de cabeza','La misma U','Una recta'],'Todos los valores cambian de signo.','Tiene un máximo en lugar de un mínimo.'),
nu('El vértice de y = (x − 5)² + 2 está en x igual a...',5,'5','¿Qué x hace cero al paréntesis?','Un cuadrado nunca es menor que 0.'),
py(w,'e tiene errores. Muestra el promedio de sus cuadrados.','print((e ** 2).mean())','(e ** 2).mean()','Es el famoso error cuadrático medio, MSE.',**N('e = np.array([1, -2, 3])','e = np.array([4, -4])'))])
lec('Crecer multiplicándose',[
T('Si algo se duplica cada paso, crece como 2ˣ. Al principio parece lento y luego explota.',graf=fu([dict(e='2**x',n='2ˣ se duplica'),dict(e='4*x+1',n='suma 4 cada vez')],[0,6],[0,64])),
T('El número e, 2.718..., aparece cuando algo crece de forma continua. eˣ es la exponencial favorita de los modelos.',graf=fu('exp(x)',[-2,3],[0,20],'eˣ',pts=[[0,None,'1'],[1,None,'2.72']]))],[
nu('Un video tiene 100 vistas y se duplica cada día. ¿Cuántas tiene después de 5 días?',3200,'100*2**5','100 por 2 a la quinta.','De 100 a 3,200 en menos de una semana.'),
el('¿Cuál gana al final, 2ˣ o x²?','2ˣ',['2ˣ','x²','Empatan siempre'],'Prueba con x = 10.','1,024 contra 100. Lo exponencial siempre alcanza a las potencias.'),
nu('1,000 pesos crecen 10% cada año. ¿Cuánto hay después de 2 años?',1210,'1000*1.1**2','1,000 × 1.1 × 1.1.','El segundo año también gana interés el interés.',pre='$',si=[[1200,'El segundo 10% se calcula sobre 1,100.']]),
nu('¿Cuánto vale e⁰?',1,'math.exp(0)','Todo a la cero...','La curva siempre pasa por 1.'),
py(w,'Muestra las vistas de cada día: 100 por 2 elevado a d.','print(100 * 2 ** d)','100 * 2 ** d','numpy eleva a cada día del arreglo.',**N('d = np.arange(6)','d = np.arange(3)')),
el('En una gráfica con escala logarítmica, ¿cómo se ve 2ˣ?','Como una recta',['Como una recta','Como una U','Igual'],'El logaritmo deshace a la exponencial.','Truco para reconocer un crecimiento exponencial.')])
SI=fu('1/(1+exp(-x))',[-6,6],[0,1],'Sigmoide',pts=[[0,None,'0.5']])
lec('La curva en S',[
T('La sigmoide recibe cualquier número y entrega uno entre 0 y 1. Perfecta para convertir un puntaje en probabilidad.',graf=SI,fo=['σ(x) = 1 / (1 + e⁻ˣ)']),
T('Números muy negativos dan casi 0, muy positivos casi 1 y el cero da justo 0.5.',tb=tb(['x','σ(x)'],[['−5','0.007'],['−1','0.27'],['0','0.5'],['1','0.73'],['5','0.993']],'Valores'))],[
nu('¿Cuánto vale la sigmoide en 0?',.5,'1/(1+math.exp(0))','e⁰ es 1.','1 entre 2: ni sí ni no.'),
el('Un modelo de spam da puntaje 5 a un correo. ¿Qué dice la sigmoide?','Casi seguro es spam',['Casi seguro es spam','No es spam','5% de probabilidad'],'σ(5) es 0.993.','99.3% de probabilidad.'),
mo('Mueve el puntaje hasta que la probabilidad sea 90%.','k',[-4,4,.1,0],[['=k','puntaje','',1],['=100/(1+exp(-k))','probabilidad','%',0]],['=100/(1+exp(-k))',89.4,90.6],'2.2',fu('1/(1+exp(-x))',[-6,6],[0,1],k=0,pts=[['k',None]],guia=1),'Hacia la derecha.','Con 2.2 ya se llega a 90%.',ctl='Puntaje'),
el('Pasar de puntaje 5 a 6 cambia poco la probabilidad. ¿Dónde cambia más rápido?','Cerca del 0',['Cerca del 0','En los extremos','Igual en todos lados'],'¿Dónde está más inclinada la curva?','En los extremos el modelo ya está seguro.'),
py(b,'Escribe la sigmoide.','def sigmoide(x):\n    return 1 / (1 + np.exp(-x))\nprint(sigmoide(0))','def, return y luego probarla.','Tres líneas que están en miles de modelos.',antes=NPY.strip(),bl=['print(sigmoide(0))','    return 1 / (1 + np.exp(-x))','def sigmoide(x):','    return 1 + np.exp(x)'],lin=True),
nu('Si σ(2) es 0.88, ¿cuánto es σ(−2)?',.12,'round(1-.88,2)','La curva es simétrica: suman 1.','Lo que gana de un lado lo pierde del otro.')])
lec('El plano y sus puntos',[
T('Un punto se escribe (x, y): primero cuánto a la derecha y después cuánto hacia arriba.',graf=pl('Tres puntos',pts=[[3,2,'(3, 2)'],[-4,1,'(−4, 1)',1],[2,-3,'(2, −3)',2]])),
T('Un renglón de datos es un punto. Una persona de 30 años que gasta 200 es el punto (30, 200).')],[
to('Toca el punto (−2, 3).',2,'(−2, 3)',pl(pts=[[2,3],[-2,-3],[-2,3],[3,-2]]),'2 a la izquierda y 3 hacia arriba.','x negativa: izquierda.'),
to('Toca el punto (3, −1).',1,'(3, −1)',pl(pts=[[-1,3],[3,-1],[3,1],[-3,-1]]),'3 a la derecha, 1 hacia abajo.','El orden importa: (3, −1) no es (−1, 3).'),
nu('¿Cuál es la x del punto A?',-4,'-4','Baja o sube hasta el eje acostado.','Está 4 a la izquierda.',graf=pl(pts=[[-4,2,'A']]),neg=1),
el('Todos los puntos con y = 0 están...','sobre el eje acostado',['sobre el eje acostado','sobre el eje de pie','en el centro'],'No suben ni bajan.','Y los que tienen x = 0, sobre el eje de pie.'),
el('Si cada cliente tiene edad, gasto y visitas, ¿dónde vive su punto?','En un espacio de 3 dimensiones',['En un espacio de 3 dimensiones','En el plano','No se puede'],'Un número por dimensión.','Con 100 columnas son 100 dimensiones. No se dibuja, pero las cuentas son iguales.'),
py(w,'p es un punto. Muestra su x y su y en una línea.','print(p[0], p[1])','p[0] es la x.','En código, un punto es una lista de números.',**N('p = np.array([3, 2])','p = np.array([-1, 7])'))])
lec('Distancia entre puntos',[
T('Para ir de A a B caminas 4 a la derecha y 3 hacia arriba. En línea recta son 5. Pitágoras: la raíz de la suma de los cuadrados.',graf=pl('De A a B',r=[0,8,0,6],pts=[[1,1,'A'],[5,4,'B']],seg=[[1,1,5,1,'4'],[5,1,5,4,'3'],[1,1,5,4]]),fo=['d = √(4² + 3²) = 5']),
T('Así un sistema encuentra clientes parecidos: los que están más cerca en el plano de sus datos.')],[
nu('De (0, 0) a (6, 8), ¿cuál es la distancia?',10,'raiz(6**2+8**2)','36 + 64 = 100.','La raíz de 100.'),
nu('De (1, 2) a (4, 6), ¿cuál es la distancia?',5,'raiz(3**2+4**2)','Primero las diferencias: 3 y 4.','Otra vez 3, 4 y 5.'),
to('¿Qué cliente es más parecido a A? Tócalo.',2,'el de (2, 2)',pl(r=[0,8,0,6],pts=[[1,1,'A',1],[7,2],[2,2],[2,5]]),'El que está más cerca.','Se llama vecino más cercano, y es un modelo de verdad.'),
py(w,'Calcula la distancia entre a y b con np.linalg.norm.','print(np.linalg.norm(a - b))','La diferencia y luego su norma.','Sirve igual con 2 o con 200 dimensiones.',**N('a = np.array([1, 2])\nb = np.array([4, 6])','a = np.array([0, 0, 0])\nb = np.array([2, 3, 6])')),
el('Comparas edad (20 a 60) y sueldo (5,000 a 80,000). ¿Qué problema hay?','El sueldo decide toda la distancia',['El sueldo decide toda la distancia','Ninguno','La edad pesa más'],'¿Qué diferencia es más grande en número?','Por eso se normalizan las columnas antes de medir.'),
nu('Otra distancia suma los pasos sin diagonal, como en una ciudad. ¿Cuánto hay de (1, 1) a (5, 4)?',7,'4+3','4 cuadras a la derecha y 3 hacia arriba.','Se llama distancia Manhattan.')])
lec('Vectores: flechas con números',[
T('Un vector es una flecha: dice hacia dónde y cuánto. (3, 2) es “3 a la derecha y 2 hacia arriba”.',graf=pl('El vector (3, 2)',vec=[v(3,2,'(3, 2)')])),
T('No importa dónde empieza la flecha. Todas estas son el mismo vector.',graf=pl('Tres veces (2, 1)',vec=[v(2,1),v(2,1,'',0,o=[-5,1]),v(2,1,'',0,o=[1,-3])]))],[
el('¿Qué vector es la flecha?','(2, −3)',['(2, −3)','(−3, 2)','(2, 3)'],'Primero lo que avanza a la derecha.','2 a la derecha, 3 hacia abajo.',graf=pl(vec=[v(2,-3)])),
nu('Una flecha va del punto (1, 1) al (5, 3). ¿Cuál es su primer número?',4,'5-1','Donde termina menos donde empieza.','El vector es (4, 2).'),
el('¿Cuál es el vector que no se mueve?','(0, 0)',['(0, 0)','(1, 1)','No existe'],'Cero pasos en cada dirección.','Se llama vector cero.'),
mo('Mueve la altura hasta que la flecha llegue al punto.','k',[-3,3,.5,-1],[['=k','altura','',1]],['=k',1.9,2.1],'2',pl(k=-1,vec=[v(4,'k')],pts=[[4,2,'',2]]),'Súbela.','El vector (4, 2).',ctl='Segundo número'),
el('Una canción se describe con ritmo 0.8, energía 0.6 y tristeza 0.1. ¿Qué es?','Un vector de 3 números',['Un vector de 3 números','Tres canciones','Una función'],'Una lista ordenada de números.','Las recomendaciones de música funcionan con vectores así.'),
py(w,'Crea con numpy el vector v = (3, 2) y muéstralo.','v = np.array([3, 2])\nprint(v)','np.array([3, 2])','Un arreglo de numpy es un vector.',antes=NPY.strip())])
lec('Sumar vectores',[
T('Para sumar, pon una flecha donde termina la otra. El resultado va del inicio al final. En números: se suma cada parte con la suya.',graf=pl('(3, 1) + (1, 2) = (4, 3)',r=[-1,7,-1,5],vec=[v(3,1,'a'),v(1,2,'b',1,o=[3,1]),v(4,3,'a + b',2)])),
T('Restar es sumar la flecha volteada. b − a es la flecha que va de la punta de a a la punta de b.',graf=pl('b − a',r=[-1,7,-1,5],vec=[v(4,1,'a'),v(2,4,'b',1),v(-2,3,'b − a',2,o=[4,1])]))],[
nu('(2, 5) + (4, −1). ¿Cuál es el segundo número?',4,'5-1','Suma los segundos: 5 y −1.','El resultado es (6, 4).'),
el('(1, 2) + (3, 0) = ','(4, 2)',['(4, 2)','(3, 2)','(1, 5)'],'Primero con primero, segundo con segundo.','Nunca se mezclan los lugares.'),
el('Norte vendió (10, 5) de café y té. Sur vendió (7, 8). ¿Qué es la suma?','El total de cada producto',['El total de cada producto','El total de cada tienda','El producto más vendido'],'(17, 13).','Sumar vectores es sumar tablas columna por columna.'),
mo('Mueve b hasta que a + b termine en el punto.','k',[-2,3,.5,-1],[['=k','altura de b','',1],['=1+k','altura de a + b','',1]],['=1+k',2.9,3.1],'2',pl(r=[-1,7,-2,5],k=-1,vec=[v(3,1,'a'),v(2,'k','b',1,o=[3,1]),v(5,'1+k','',2)],pts=[[5,3,'',2]]),'a ya sube 1.','1 + 2 = 3.',ctl='Altura de b'),
py(w,'Suma los vectores a y b y muestra el resultado.','print(a + b)','a + b','Con listas normales, + las pega. Con numpy, las suma.',**N('a = np.array([10, 5])\nb = np.array([7, 8])','a = np.array([1, 2, 3])\nb = np.array([0, 0, 1])')),
py(p,'¿Qué muestra este código, sin numpy?','print([1, 2] + [3, 4])','Son listas, no arreglos.','La pega. Por eso se usa numpy para vectores.',op=['[1, 2, 3, 4]','[4, 6]','Error'])])
lec('Estirar y encoger',[
T('Multiplicar un vector por un número lo estira. Por 2, mide el doble. Por 0.5, la mitad. Con negativo se voltea.',graf=pl('2v y −v',vec=[v(4,2,'2v',1),v(2,1,'v'),v(-2,-1,'−v',2)])),
T('Sumando y estirando vectores llegas a cualquier punto. Se llama combinación lineal, y es lo que hace un modelo lineal.',graf=pl('1a + 2b',r=[-1,8,-1,5],vec=[v(3,0,'a'),v(1,2,'b',1),v(2,4,'2b',1,o=[3,0]),v(5,4,'a + 2b',2)]))],[
nu('3 × (2, −1). ¿Cuál es el segundo número?',-3,'3*-1','El 3 multiplica a los dos.','(6, −3).',neg=1),
mo('Mueve k hasta que k·v llegue al punto.','k',[-2,3,.5,1],[['=k','k','',1]],['=k',-1.6,-1.4],'-1.5',pl(k=1,vec=[v('2*k','k','k·v'),v(2,1,'',1)],pts=[[-3,-1.5,'',2]]),'El punto está del otro lado.','Un número negativo voltea la flecha.',ctl='Valor de k'),
el('Un vector (3, 6). ¿Cuál tiene la misma dirección?','(1, 2)',['(1, 2)','(6, 3)','(3, −6)'],'¿Cuál es (3, 6) encogido?','Un tercio de (3, 6).'),
nu('2 × (1, 3) + (4, 0). ¿Cuál es el primer número?',6,'2*1+4','Primero estira, luego suma.','(6, 6).'),
py(w,'Muestra 2a + 3b.','print(2 * a + 3 * b)','2 * a + 3 * b','Una combinación lineal.',**N('a = np.array([1, 0])\nb = np.array([0, 1])','a = np.array([1, 2])\nb = np.array([5, -1])')),
el('Una receta usa 2 tazas de mezcla A y 1 de mezcla B. ¿Qué es en vectores?','2A + B',['2A + B','A × B','A + B'],'Cada mezcla es un vector de ingredientes.','Cada mezcla estirada según cuánto usas, y sumadas.')])
lec('El largo de un vector',[
T('El largo se llama norma y se escribe con dobles barras: ‖v‖. Es Pitágoras otra vez.',graf=pl('‖(4, 3)‖ = 5',r=[-1,7,-1,5],vec=[v(4,3,'v')],seg=[[0,0,4,0,'4'],[4,0,4,3,'3']],sinn=1),fo=['‖v‖ = √(4² + 3²) = 5']),
T('Si divides un vector entre su largo, queda midiendo 1 y conserva la dirección. Se llama normalizar.',graf=pl('v y v / ‖v‖',r=[-1,7,-1,5],vec=[v(4,3,'v'),v(.8,.6,'',1)]))],[
nu('¿Cuál es la norma de (6, 8)?',10,'raiz(36+64)','La raíz de 6² + 8².','El doble de (3, 4), el doble de largo.'),
nu('¿Cuál es la norma de (1, 2, 2)?',3,'raiz(1+4+4)','También funciona con tres números.','√9.'),
nu('v = (3, 4) mide 5. ¿Cuál es el primer número de v normalizado?',.6,'3/5','Divide 3 entre 5.','(0.6, 0.8), que mide exactamente 1.'),
py(w,'Normaliza v: divídelo entre su norma y muéstralo.','print(v / np.linalg.norm(v))','v / np.linalg.norm(v)','Para comparar direcciones sin que importe el tamaño.',**N('v = np.array([3, 4])','v = np.array([0, 5])')),
el('¿La norma puede ser negativa?','No, es un largo',['No, es un largo','Sí, si apunta a la izquierda','Sí, con números negativos'],'Los cuadrados quitan los signos.','La más pequeña es 0, la del vector cero.'),
el('Un documento largo y uno corto hablan de lo mismo. ¿Por qué se normalizan?','Para comparar el tema y no el tamaño',['Para comparar el tema y no el tamaño','Para ahorrar memoria','Para traducirlos'],'¿Qué cambia: la dirección o el largo?','La dirección es el tema. El largo, cuántas palabras.')])
lec('El producto punto',[
T('Multiplica cada número con su pareja y suma todo. Dos vectores entran, sale un solo número.',fo=['(2, 3) · (4, 1) = 2×4 + 3×1 = 11']),
T('Es la cuenta más usada de la inteligencia artificial: datos por pesos. Tres cafés de 40 y dos panes de 25 es (3, 2) · (40, 25).',tb=tb(['','cantidad','precio','producto'],[['café','3','40','120'],['pan','2','25','50'],['','','suma','170']],'Una cuenta de la cafetería'))],[
nu('(1, 2) · (3, 4) =',11,'1*3+2*4','1×3 más 2×4.','3 + 8.',si=[[21,'Multiplica cada pareja y después suma.']]),
nu('(5, 0, 2) · (1, 9, 3) =',11,'5*1+0*9+2*3','5 + 0 + 6.','El 9 no cuenta, porque lo multiplica un cero.'),
nu('Llevas 2 tés de 30 y 4 panes de 25. ¿Cuál es el producto punto?',160,'2*30+4*25','(2, 4) · (30, 25).','El ticket es un producto punto.',pre='$'),
py(w,'En numpy el producto punto se escribe con @. Muestra a @ b.','print(a @ b)','a @ b','Una arroba, un modelo entero.',**N('a = np.array([3, 2])\nb = np.array([40, 25])','a = np.array([1, 2, 3])\nb = np.array([1, 0, 2])')),
py(b,'Escríbelo a mano, para ver qué hay detrás.','s = 0\nfor x, y in zip(a, b):\n    s = s + x * y\nprint(s)','Empieza en cero y suma cada producto.','zip junta las parejas.',**S('a = [3, 2]\nb = [40, 25]','a = [1, 2]\nb = [5, 5]'),bl=['print(s)','    s = s + x * y','for x, y in zip(a, b):','s = 0','    s = x + y'],lin=True),
el('Un modelo da peso 2 a la edad y −3 a las faltas. ¿Qué puntaje da a (10, 4)?','8',['8','20','32'],'2×10 + (−3)×4.','Datos punto pesos: así decide un modelo lineal.')])
lec('Qué tan alineados están',[
T('El producto punto también mide dirección. Positivo: apuntan parecido. Cero: forman una esquina recta. Negativo: van a lados contrarios.',graf=pl('a · b = 0',vec=[v(3,1,'a'),v(-1,3,'b',1)])),
T('Si divides entre los dos largos obtienes el coseno, de −1 a 1. Es la similitud que usan los buscadores y ChatGPT para encontrar textos parecidos.',fo=['cos = (a · b) / (‖a‖ ‖b‖)'])],[
nu('(2, 1) · (−1, 2) =',0,'2*-1+1*2','−2 + 2.','Cero: son perpendiculares.'),
mo('Mueve b hasta que forme una esquina recta con a.','k',[-3,3,.5,-2],[['=k','altura de b','',1],['=-2*3+2*k','a · b','',1]],['=-6+2*k',-.1,.1],'3',pl(k=-2,r=[-4,5,-3,4],vec=[v(3,2,'a'),v(-2,'k','b',1)]),'El producto punto debe ser 0.','Perpendicular en matemáticas: nada en común.',ctl='Altura de b'),
el('El coseno entre dos canciones es 0.98. ¿Qué son?','Muy parecidas',['Muy parecidas','Opuestas','Sin relación'],'1 es la misma dirección.','Se recomiendan una a la otra.'),
py(w,'Calcula el coseno entre a y b, redondeado a 2 decimales.','print(round(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)), 2))','a @ b entre el producto de las normas.','La fórmula detrás de miles de recomendaciones.',**N('a = np.array([1, 2, 0])\nb = np.array([2, 4, 1])','a = np.array([1, 0])\nb = np.array([-1, 0])')),
el('¿Qué coseno tienen (1, 2) y (10, 20)?','1',['1','10','0'],'Uno es el otro estirado.','El largo no importa, solo la dirección.'),
el('Dos textos no comparten ninguna palabra. ¿Cuál es su producto punto, contando palabras?','0',['0','1','−1'],'Donde uno tiene un número, el otro tiene cero.','Nada en común: esquina recta.')])
lec('Matrices: tablas de números',[
V('Una matriz es una tabla de números. Su tamaño se dice renglones × columnas. Esta es de 3 × 2: tres clientes, dos datos.',H([['edad','gasto'],[25,120],[31,80],[47,210]],'Clientes')),
Y('En numpy es una lista de listas. shape dice el tamaño. X[renglón, columna] saca un número, contando desde 0.','import numpy as np\nX = np.array([[25, 120], [31, 80], [47, 210]])\nprint(X.shape)\nprint(X[2, 1])')],[
el('Una matriz tiene 5 renglones y 3 columnas. ¿Cómo se dice su tamaño?','5 × 3',['5 × 3','3 × 5','15'],'Primero los renglones.','Siempre renglones por columnas.'),
nu('¿Cuántos números tiene una matriz de 100 × 8?',800,'100*8','Renglones por columnas.','100 clientes con 8 datos cada uno.'),
py(p,'¿Qué muestra?','A = np.array([[1, 2], [3, 4]])\nprint(A[0, 1])','Renglón 0, columna 1.','El primer renglón es [1, 2], y en el lugar 1 está el 2.',antes=NPY.strip(),op=['2','3','1']),
py(w,'Muestra la segunda columna de X completa.','print(X[:, 1])','Los dos puntos quieren decir “todos los renglones”.','Una columna es un vector con todos los gastos.',**N('X = np.array([[25, 120], [31, 80], [47, 210]])','X = np.array([[1, 2, 3], [4, 5, 6]])')),
el('En la tabla de clientes, ¿qué es un renglón?','Un cliente, como vector',['Un cliente, como vector','Un dato suelto','Una operación'],'(25, 120).','Renglones: casos. Columnas: características.'),
py(w,'Una foto en grises es una matriz: 0 es negro y 255 blanco. Muestra el promedio de brillo de f.','print(f.mean())','f.mean()','Las imágenes son matrices. Así las ve una computadora.',**N('f = np.array([[0, 255], [255, 255]])','f = np.array([[10, 20], [30, 40]])'))])
lec('Matriz por vector',[
T('Es hacer un producto punto por cada renglón. Tres clientes por un vector de pesos da tres puntajes.',tb=tb(['renglón','por (5, 1)','sale'],[['1  2','1×5 + 2×1','7'],['3  4','3×5 + 4×1','19']],'Matriz por vector')),
Y('Así un modelo predice para miles de casos en una sola línea.','import numpy as np\nX = np.array([[3, 2], [1, 0], [4, 5]])\nprecios = np.array([40, 25])\nprint(X @ precios)')],[
nu('El renglón (2, 3) por el vector (10, 1). ¿Qué número sale?',23,'2*10+3*1','Un producto punto.','20 + 3.'),
el('[[1, 0], [0, 2]] por (3, 4) da...','(3, 8)',['(3, 8)','(3, 4)','(4, 6)'],'Renglón 1: 1×3 + 0×4.','El primer número igual, el segundo al doble.'),
el('¿Cuál multiplicación sí se puede?','3 × 2 por un vector de 2',['3 × 2 por un vector de 2','3 × 2 por un vector de 3','2 × 2 por un vector de 5'],'Cada renglón necesita pareja.','Las columnas de la matriz deben ser iguales al largo del vector.'),
py(w,'Calcula el total de cada cliente: X por p.','print(X @ p)','X @ p','Tres tickets de un golpe.',**N('X = np.array([[3, 2], [1, 0], [4, 5]])\np = np.array([40, 25])','X = np.array([[1, 1], [2, 0]])\np = np.array([5, 7])')),
py(w,'Un modelo lineal completo: X @ w + b. Muéstralo.','print(X @ w + b)','X @ w + b','Regresión lineal, ya escrita.',**N('X = np.array([[1, 2], [3, 4]])\nw = np.array([10, 1])\nb = 5','X = np.array([[0, 1], [1, 1]])\nw = np.array([2, 3])\nb = -1')),
nu('X es de 1,000 × 20 y w tiene 20 números. ¿Cuántos números tiene X @ w?',1000,'1000','Un resultado por renglón.','Una predicción para cada caso.')])
lec('Dos incógnitas a la vez',[
T('Dos cafés y un pan cuestan 105. Un café y un pan, 65. Cada ecuación es una recta, y la solución es donde se cruzan.',graf=pl('Donde se cruzan',r=[0,6,0,6],rec=[[-2,7,0],[-1,5,1]],pts=[[2,3,'(2, 3)',2]])),
Y('Para resolver a mano se resta una de otra y desaparece una letra: 105 − 65 = 40, el café. numpy lo hace con solve.','import numpy as np\nA = np.array([[2, 1], [1, 1]])\nb = np.array([105, 65])\nprint(np.linalg.solve(A, b))')],[
nu('2c + p = 105 y c + p = 65. ¿Cuánto cuesta el café, c?',40,'105-65','Resta la segunda a la primera.','La p desaparece.',pre='$'),
nu('Si el café cuesta 40 y c + p = 65, ¿cuánto cuesta el pan?',25,'65-40','Sustituye el 40.','Encontrada una, la otra es fácil.',pre='$'),
nu('x + y = 10 y x − y = 4. ¿Cuánto vale x?',7,'(10+4)/2','Súmalas: la y desaparece.','2x = 14.'),
el('Dos rectas paralelas nunca se cruzan. ¿Cuántas soluciones hay?','Ninguna',['Ninguna','Una','Infinitas'],'La solución es el cruce.','Las ecuaciones se contradicen, como x + y = 5 y x + y = 8.'),
py(w,'Resuelve el sistema con np.linalg.solve(A, b) y muéstralo.','print(np.linalg.solve(A, b))','np.linalg.solve(A, b)','Con 2 o con 200 incógnitas.',**N('A = np.array([[1, 1], [1, -1]])\nb = np.array([10, 4])','A = np.array([[2, 0], [0, 4]])\nb = np.array([6, 8])')),
mo('Mueve la segunda recta hasta que se crucen en x = 2.','k',[3,9,.5,8],[['=k','altura inicial','',1],['=7-k','x del cruce','',1]],['=7-k',1.9,2.1],'5',pl(r=[0,8,0,8],k=8,rec=[[-2,7,0],[-1,'k',1]],pts=[['7-k','2*k-7','',2]]),'Bájala.','El cruce cumple las dos ecuaciones a la vez.',ctl='Segunda recta')])
lec('Valor absoluto y errores',[
T('El valor absoluto quita el signo: |−5| es 5. Es la distancia al cero.',graf=fu([dict(e='abs(x)',n='|x|'),dict(e='x*x/3',n='x² / 3',p=1)],[-4,4],[0,5])),
T('Para medir un modelo se restan lo real y lo predicho. Con valor absoluto todos los errores pesan igual. Al cuadrado, los grandes pesan mucho más.',tb=tb(['error','|error|','error²'],[['2','2','4'],['−3','3','9'],['10','10','100']],'Dos formas de castigar'))],[
nu('¿Cuánto es |3 − 8|?',5,'abs(3-8)','Primero la resta.','La distancia entre 3 y 8.'),
nu('Errores: 2, −4 y 6. ¿Cuál es el promedio de sus valores absolutos?',4,'(2+4+6)/3','Quita signos, suma y divide.','Se llama MAE: en promedio te equivocas por 4.'),
nu('Errores: 1, −1 y 4. ¿Cuál es el promedio de sus cuadrados?',6,'(1+1+16)/3','1, 1 y 16.','El 4 hizo casi todo el daño.'),
el('Un error enorme en tu negocio sería gravísimo. ¿Qué medida usas?','La de cuadrados',['La de cuadrados','La de valor absoluto','La suma normal'],'¿Cuál castiga más a los grandes?','El modelo se esforzará en evitar errores enormes.'),
py(w,'Muestra el promedio del valor absoluto de los errores real − pred.','print(np.abs(real - pred).mean())','np.abs(real - pred).mean()','Tu primera métrica escrita desde cero.',**N('real = np.array([10, 20, 30])\npred = np.array([12, 16, 36])','real = np.array([1, 2])\npred = np.array([1, 5])')),
el('¿Por qué no basta sumar los errores tal cual?','Los positivos cancelan a los negativos',['Los positivos cancelan a los negativos','Saldría muy grande','Python no puede'],'−100 y 100 suman...','Cero, y parecería un modelo perfecto.')])
lec('Desigualdades',[
T('x > 3 no tiene una respuesta, sino muchas: todo lo que está a la derecha del 3. En datos es un filtro.',graf=pl('x > 3',r=[0,10,0,4],poli=[[[3,0],[10,0],[10,4],[3,4]]],sinr=1)),
T('Se resuelven como las ecuaciones, con una regla extra: si multiplicas o divides por un número negativo, el signo se voltea.',fo=['−2x < 6','x > −3'])],[
el('2x + 1 > 9. ¿Qué cumple x?','x > 4',['x > 4','x < 4','x > 5'],'Resta 1 y divide entre 2.','Igual que una ecuación.'),
el('−x > 5. ¿Qué cumple x?','x < −5',['x < −5','x > −5','x > 5'],'Prueba con x = −6.','−(−6) es 6, y 6 > 5. Al cambiar de signo se voltea.'),
el('¿Qué números cumplen 0 ≤ p ≤ 1?','Todas las probabilidades',['Todas las probabilidades','Solo 0 y 1','Los negativos'],'De cero a uno, incluidos.','El signo ≤ incluye las orillas.'),
py(w,'Muestra los valores de x mayores que 10.','print(x[x > 10])','x[x > 10]','La desigualdad crea una lista de True y False.',**N('x = np.array([4, 15, 9, 22])','x = np.array([11, 10])')),
nu('Cobras 40 por café y gastas 600 al día. ¿Cuántos cafés mínimo para no perder?',15,'600/40','40x ≥ 600.','Con 15 quedas justo en cero. Se llama punto de equilibrio.'),
el('Un modelo dice “spam si el puntaje es mayor que 0”. ¿Qué dibuja esa regla en el plano?','Una recta que separa dos lados',['Una recta que separa dos lados','Un círculo','Un punto'],'De un lado sí, del otro no.','Se llama frontera de decisión.')])
lec('Contar posibilidades',[
T('Si eliges entre 3 cafés y luego entre 4 panes, hay 3 × 4 = 12 desayunos. Las opciones se multiplican.',tb=tb(['','opciones'],[['café','3'],['pan','4'],['desayunos','12']],'Multiplicar opciones')),
T('Si importa el orden y no se repite, cada elección deja una opción menos: con 5 personas, el podio tiene 5 × 4 × 3 = 60 formas.',fo=['5! = 5 × 4 × 3 × 2 × 1 = 120'])],[
nu('Tienes 5 camisas y 3 pantalones. ¿Cuántas combinaciones?',15,'5*3','Multiplica.','Cada camisa va con 3 pantalones.'),
nu('Un NIP de 4 números, del 0 al 9. ¿Cuántos hay?',10000,'10**4','10 opciones, 4 veces.','10 × 10 × 10 × 10.'),
nu('¿Cuánto es 4! (factorial)?',24,'4*3*2*1','4 × 3 × 2 × 1.','Las formas de ordenar 4 cosas.'),
nu('De 5 personas eliges 2 para un equipo. No importa el orden. ¿Cuántos equipos?',10,'comb(5,2)','5 × 4, y divide entre 2 porque Ana y Leo es lo mismo que Leo y Ana.','Eso son combinaciones.',si=[[20,'Contaste cada pareja dos veces.']]),
py(w,'Con math.comb(n, k), muestra cuántas formas hay de elegir k de n.','print(math.comb(n, k))','math.comb(n, k)','Así se cuentan las manos de póker.',**S('import math\nn = 5\nk = 2','import math\nn = 10\nk = 3')),
el('Un modelo tiene 3 ajustes, con 10 valores cada uno. ¿Cuántas pruebas para verlos todos?','1,000',['1,000','30','100'],'10 × 10 × 10.','Por eso no se prueban todos. Se llama explosión combinatoria.')])
lec('Probabilidad: las tres reglas',[
T('Una probabilidad va de 0 a 1. Si todo es igual de posible, es lo que buscas entre todo lo que puede pasar.',graf=bo(['dorados','morados'],[3,7],'10 planetas en una bolsa')),
T('“O” suma, si no pueden pasar a la vez. “Y” multiplica, si uno no afecta al otro. “No” es 1 menos la probabilidad.',tb=tb(['palabra','cuenta'],[['no A','1 − P(A)'],['A o B','P(A) + P(B)'],['A y B','P(A) × P(B)']],'Las tres reglas'))],[
nu('De 10 planetas, 3 son dorados. ¿Cuál es la probabilidad de sacar uno dorado?',.3,'3/10','3 entre 10.','30%.'),
nu('La probabilidad de lluvia es 0.35. ¿Cuál es la de que no llueva?',.65,'1-.35','1 menos 0.35.','Las dos suman 1.'),
nu('Lanzas un dado. ¿Cuál es la probabilidad de sacar 1 o 2? Con 2 decimales.',.33,'round(2/6,2)','1/6 más 1/6.','“O” suma.'),
nu('Lanzas dos monedas. ¿Cuál es la probabilidad de dos águilas?',.25,'.5*.5','0.5 y 0.5.','“Y” multiplica.'),
nu('Un servidor falla 1 de cada 10 días. ¿Cuál es la probabilidad de que no falle en 2 días seguidos?',.81,'.9**2','0.9 y otra vez 0.9.','Con 30 días baja a 4%. Por eso hay respaldos.'),
py(w,'Muestra la probabilidad de no fallar en n días seguidos, con 3 decimales.','print(round(0.9 ** n, 3))','0.9 ** n','Potencias y probabilidad van de la mano.',**S('n = 30','n = 2'))])
lec('Leer una fórmula completa',[
T('Ya conoces todas las piezas. Esta fórmula asusta, pero se lee de adentro hacia afuera: resta, eleva, suma, divide y saca raíz.',fo=['RMSE = √( (1/n) Σ (yᵢ − ŷᵢ)² )'],tb=tb(['símbolo','se lee'],[['yᵢ','el valor real'],['ŷᵢ','lo que predijo el modelo'],['Σ','suma todos'],['1/n','promedia']],'Traducción')),
Y('En código, cada símbolo es una operación.','import numpy as np\ny = np.array([10, 20, 30])\np = np.array([13, 20, 26])\ne = y - p\nprint(e)\nprint(e ** 2)\nprint((e ** 2).mean())\nprint(np.sqrt((e ** 2).mean()).round(2))')],[
ok('Ordena los pasos del RMSE.',['Restar real menos predicho','Elevar al cuadrado','Sacar el promedio','Sacar la raíz'],'De adentro hacia afuera.','El nombre lo dice al revés: raíz, media, cuadrado, error.'),
nu('Los errores son 3, 0, −4 y 0. ¿Cuál es el promedio de los cuadrados?',6.25,'(9+0+16+0)/4','25 entre 4.','El MSE.'),
nu('El MSE es 6.25. ¿Cuál es el RMSE?',2.5,'raiz(6.25)','Su raíz.','En las mismas unidades que tus datos: te equivocas como por 2.5.'),
el('¿Qué quiere decir el gorrito en ŷ?','Que es una estimación',['Que es una estimación','Que es un vector','Que está elevado'],'y es lo real.','Se lee “y gorro”: lo que cree el modelo.'),
py(w,'Calcula el RMSE entre y y p, con 2 decimales.','print(np.sqrt(((y - p) ** 2).mean()).round(2))','Resta, ** 2, .mean(), np.sqrt y .round(2).','De la fórmula al código, tú solo.',**N('y = np.array([10, 20, 30])\np = np.array([13, 20, 26])','y = np.array([1, 2])\np = np.array([4, 6])')),
el('En w · x + b, ¿qué es w?','Los pesos que aprende el modelo',['Los pesos que aprende el modelo','El ancho de la gráfica','El error'],'w de weights.','x son tus datos, w y b lo que se aprende.')])
lec('El mapa completo',[],[
nu('Un modelo de rentas dice y = 0.15x + 2, en miles. ¿Qué renta predice para 80 metros?',14,'.15*80+2','0.15 × 80 y suma 2.','Funciones y rectas.'),
nu('La renta real era 17 y predijo 14. ¿Cuánto es el error al cuadrado?',9,'(17-14)**2','La diferencia, al cuadrado.','Potencias y errores.'),
nu('Datos (80, 2) con pesos (0.15, 1). ¿Cuánto es el producto punto?',14,'80*.15+2*1','12 + 2.','El modelo con dos datos por departamento.'),
to('Toca el departamento más parecido a A.',3,'el más cercano',pl(r=[0,8,0,6],pts=[[2,2,'A',1],[6,5],[7,1],[3,3],[1,5]]),'La menor distancia.','Distancia es parecido.'),
nu('¿Qué distancia hay entre (2, 2) y (5, 6)?',5,'raiz(9+16)','Diferencias de 3 y 4.','Pitágoras nunca falla.'),
mo('Mueve m para que el error sea el más bajo posible.','k',[0,3,.1,.4],[['=k','m','',1],['=(k-1.8)**2*10+3','error','',2]],['=(k-1.8)**2*10+3',2.99,3.01],'1.8',fu('(x-1.8)**2*10+3',[0,3],[0,36],'Error según m',k=.4,pts=[['k',None]],ex='m'),'Baja al fondo de la U.','En el siguiente nivel aprenderás a encontrarlo sin buscar: con derivadas.',ctl='Valor de m'),
py(w,'Predice para todos: muestra X @ w + b.','print(X @ w + b)','X @ w + b','Tres predicciones en una línea.',**N('X = np.array([[80, 2], [50, 1], [120, 3]])\nw = np.array([0.1, 1])\nb = 2','X = np.array([[1, 1], [2, 2]])\nw = np.array([1, 2])\nb = 0')),
ok('Ordena cómo aprende un modelo.',['Predecir con unos pesos','Medir el error','Cambiar un poco los pesos','Repetir hasta que el error ya no baje'],'Primero intenta, luego mide.','Ya entiendes la idea central del machine learning.')])
L[-1]['id']='mat-b-jefe'
fin('matematicas-basico.json',TEC)
