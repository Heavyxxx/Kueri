import json
L=[]
def e(tipo,pide,sol,pista,di,**k): return dict(tipo=tipo,pide=pide,sol=sol,pista=pista,di=di,**k)
def lec(nombre,intro,ej): L.append(dict(id=f'py-b-{len(L)+1:02d}',nombre=nombre,intro=[dict(t=i[0],q=i[1],**({'entra':i[2]} if len(i)>2 else {})) for i in intro],ej=ej))
c,b,p,x,w='completar','bloques','predecir','corregir','escribir'
N=dict(lin=True)
# ---------- 1 a 5
lec('Tu primer programa',[
('Un programa es una lista de instrucciones. print() muestra algo en la pantalla.','print("Hola, volcán")'),
('Python las sigue en orden, de arriba hacia abajo. Los textos van entre comillas.','print("Uno")\nprint("Dos")\nprint("Tres")')],[
e(c,'Muestra el texto Hola.','print("Hola")','En inglés, imprimir es print.','Tu primera línea de Python.',q='___("Hola")',op=['print','show','echo']),
e(p,'¿Qué muestra este programa?','print("Sol")\nprint("Luna")','Va línea por línea, en orden.','Cada print empieza en su propio renglón.',op=['Luna\nSol','Sol\nLuna','Sol Luna']),
e(b,'Muestra primero Taco y luego Salsa.','print("Taco")\nprint("Salsa")','El orden de las líneas es el orden en que pasan las cosas.','Arriba pasa primero.',bl=['print("Salsa")','print("Taco")','print(Taco)'],**N),
e(x,'Este programa falla. Corrígelo para que muestre Buenos días.','print("Buenos días")','A un texto le falta algo alrededor.','Sin comillas, Python cree que son nombres de cosas que no existen.',q='print(Buenos días)'),
e(x,'También falla. Corrígelo para que muestre Listo.','print("Listo")','Lo que abres, lo cierras.','Cada paréntesis y cada comilla tiene su pareja.',q='print("Listo"'),
e(w,'Muestra dos renglones: Hola y Kueri.','print("Hola")\nprint("Kueri")','Usa un print para cada renglón.','¡Tu primer programa completo!')])
lec('Números y cuentas',[
('Python también es una calculadora. Los números van sin comillas.','print(12 + 5)\nprint(12 - 5)\nprint(12 * 5)'),
('La diagonal divide y siempre da decimales. Los paréntesis dicen qué va primero.','print(10 / 4)\nprint(2 + 3 * 4)\nprint((2 + 3) * 4)')],[
e(p,'¿Qué muestra?','print(2 + 3 * 2)','Primero se multiplica y luego se suma.','3 * 2 son 6, más 2 da 8.',op=['10','8','7']),
e(c,'Multiplica 8 por 7.','print(8 * 7)','No es una equis.','El asterisco multiplica.',q='print(8 ___ 7)',op=['x','*','+']),
e(p,'¿Y la división?','print(8 / 2)','La división siempre da un número con punto.','Aunque sea exacta, sale 4.0.',op=['4','4.0','2']),
e(b,'Suma 4 y 6, y multiplica el resultado por 2.','print( (4 + 6) * 2 )','La suma va entre paréntesis para que pase primero.','Sin los paréntesis daría 16.',bl=['print(','(4 + 6)',')','* 2','4 + 6']),
e(x,'Quiere sumar, pero pega los textos y muestra 57. Corrígelo para que muestre 12.','print(5 + 7)','Las comillas convierten a los números en texto.','Con comillas, "5" es una letra más.',q='print("5" + "7")'),
e(w,'Un taco cuesta 18 pesos. Muestra cuánto cuestan 6, haciendo la multiplicación.','print(18 * 6)','18 por 6, sin comillas.','Deja que Python haga la cuenta.',usa=r'\*',mu='El número es correcto, pero haz la cuenta con * en lugar de escribir el resultado.')])
lec('Guardar datos',[
('Una variable guarda un valor con un nombre. El = significa “guarda esto aquí”.','precio = 18\nprint(precio)'),
('Después usas el nombre en lugar del valor. Si el precio cambia, lo cambias en un solo lugar.','precio = 18\ncantidad = 5\nprint(precio * cantidad)')],[
e(c,'Guarda el número 25 en edad y muéstralo.','edad = 25\nprint(edad)','Un solo signo guarda.','El nombre va a la izquierda y el valor a la derecha.',q='edad ___ 25\nprint(edad)',op=['=','==',':']),
e(p,'¿Qué muestra?','tacos = 3\ntacos = 5\nprint(tacos)','Una variable guarda un solo valor.','El segundo valor reemplaza al primero.',op=['3','5','8']),
e(p,'¿Y este?','precio = 20\nprint("precio")','Fíjate en las comillas.','Con comillas es un texto, no la variable.',op=['20','precio','"precio"']),
e(b,'Guarda el precio, guarda la cantidad y muestra el total.','precio = 15\ncantidad = 4\nprint(precio * cantidad)','No puedes usar una variable antes de crearla.','Primero se crean y luego se usan.',bl=['print(precio * cantidad)','cantidad = 4','precio = 15','15 = precio'],**N),
e(x,'Falla porque el nombre no coincide. Corrígelo.','total = 90\nprint(total)','Python distingue mayúsculas de minúsculas.','Total y total son dos nombres distintos.',q='total = 90\nprint(Total)'),
e(w,'Ya tienes el precio y la cantidad. Muestra cuánto se paga.','print(precio * cantidad)','Multiplica las dos variables.','Funciona con cualquier precio y cantidad.',antes='precio = 22\ncantidad = 3',otro='precio = 14\ncantidad = 10')])
lec('Textos',[
('Un texto se puede guardar en una variable. Con + se pegan dos textos.','nombre = "Ana"\nprint("Hola, " + nombre)'),
('len() cuenta sus letras, y con * se repite.','print(len("volcán"))\nprint("ja" * 3)')],[
e(p,'¿Qué muestra?','print("sol" + "azul")','El + pega sin agregar nada.','Si quieres un espacio, tienes que escribirlo.',op=['sol azul','solazul','sol+azul']),
e(c,'Muestra cuántas letras tiene la palabra lava.','print(len("lava"))','Viene de length, que es largo en inglés.','len también cuenta los espacios.',q='print(___("lava"))',op=['count','len','size']),
e(b,'Muestra Hola, y el nombre, con un espacio en medio.','print( "Hola, " + nombre )','El espacio va dentro de las comillas.','La coma y el espacio son parte del texto.',antes='nombre = "Luis"',otro='nombre = "Eva"',bl=['nombre','"Hola, "','print(','+',')','"nombre"']),
e(p,'¿Qué número muestra?','print(len("a b"))','El espacio también cuenta.','Dos letras y un espacio.',op=['2','3','4']),
e(x,'Muestra HolaAna todo junto. Corrígelo para que diga Hola Ana.','print("Hola " + nombre)','Agrega un espacio dentro de las comillas.','Python pega exactamente lo que le das.',antes='nombre = "Ana"',otro='nombre = "Leo"',q='print("Hola" + nombre)'),
e(w,'Muestra el nombre y el apellido juntos, con un espacio en medio.','print(nombre + " " + apellido)','Pega tres cosas: nombre, un espacio y apellido.','Un texto con solo un espacio también es un texto.',antes='nombre = "Rosa"\napellido = "Luna"',otro='nombre = "Iván"\napellido = "Cruz"')])
lec('Mezclar texto y datos',[
('Pon una f antes de las comillas y mete variables entre llaves. Se llaman textos con formato.','nombre = "Ana"\nedad = 20\nprint(f"{nombre} tiene {edad} años")'),
('Dentro de las llaves caben cuentas. Con :.2f dejas dos decimales.','precio = 18.5\nprint(f"Total: {precio * 3}")\nprint(f"Total: ${precio * 3:.2f}")')],[
e(c,'Haz que se vea el valor de tacos dentro del texto.','print(f"Quiero {tacos} tacos")','Una letra antes de las comillas.','La f viene de formato.',antes='tacos = 4',q='print(___"Quiero {tacos} tacos")',op=['f','t','x']),
e(p,'¿Qué muestra?','n = 3\nprint(f"Van {n + 1}")','Lo que está entre llaves se calcula.','n + 1 vale 4.',op=['Van {n + 1}','Van 4','Van 31']),
e(p,'¿Y sin la f?','n = 3\nprint("Van {n}")','Sin la f, las llaves son letras comunes.','Es un olvido muy frecuente.',op=['Van 3','Van n','Van {n}']),
e(x,'Muestra las llaves en lugar del nombre. Corrígelo.','print(f"Hola, {nombre}")','Falta una letra.','La f va pegada a las comillas, afuera.',antes='nombre = "Sol"',otro='nombre = "Mar"',q='print("Hola, {nombre}")'),
e(b,'Muestra el precio con dos decimales.','print( f"${precio:.2f}" )','Elige el que tiene la f, los dos puntos y .2f.','.2f significa dos números después del punto.',antes='precio = 9.5',otro='precio = 12.25',bl=['f"${precio:2}"',')','f"${precio:.2f}"','print(','"${precio:.2f}"']),
e(w,'Muestra: Ana debe 54 pesos. Usa las variables y la multiplicación dentro del texto.','print(f"{nombre} debe {tacos * precio} pesos")','Las llaves aceptan cuentas: {tacos * precio}.','Texto, variable y cuenta en una sola línea.',antes='nombre = "Ana"\ntacos = 3\nprecio = 18',otro='nombre = "Raúl"\ntacos = 5\nprecio = 20')])
# ---------- 6 a 10
lec('Tipos de datos',[
('Cada valor tiene un tipo: int es entero, float tiene decimales, str es texto y bool es verdadero o falso.','print(type(5))\nprint(type(5.0))\nprint(type("5"))\nprint(type(True))'),
('Puedes convertir de uno a otro con int(), float() y str().','texto = "12"\nprint(int(texto) + 3)\nprint(str(12) + "3")')],[
e(p,'¿Qué muestra?','print("4" + "4")','Son textos.','Los textos se pegan. Los números se suman.',op=['8','44','4 4']),
e(c,'Convierte el texto en número para poder sumar.','print(int(texto) + 1)','El tipo de los enteros.','Sin convertir, Python no sabe sumar un texto con un número.',antes='texto = "20"',otro='texto = "7"',q='print(___(texto) + 1)',op=['str','int','len']),
e(p,'¿Qué queda?','print(int(3.9))','int() no redondea: corta.','Quita los decimales, sean los que sean.',op=['3','4','3.9']),
e(x,'Falla porque junta un texto con un número. Corrígelo para que muestre Edad: 20.','print("Edad: " + str(edad))','Convierte el número en texto.','También salía con un texto con f.',antes='edad = 20',otro='edad = 41',q='print("Edad: " + edad)'),
e(b,'Convierte a decimal y muestra el doble.','print( float( texto ) * 2 )','El tipo de los números con punto.','int("2.5") fallaría, porque tiene decimales.',antes='texto = "2.5"',otro='texto = "1.25"',bl=['texto',') * 2','print(','float(',')','int(']),
e(w,'Los dos precios llegaron como texto. Muestra su suma como número entero.','print(int(a) + int(b))','Convierte cada uno antes de sumar.','Los datos de archivos casi siempre llegan como texto.',antes='a = "35"\nb = "15"',otro='a = "120"\nb = "8"')])
lec('Cambiar una variable',[
('Una variable puede cambiar usando su propio valor.','puntos = 10\npuntos = puntos + 5\nprint(puntos)'),
('Hay una forma corta: += suma y guarda. También existen -=, *= y /=.','puntos = 10\npuntos += 5\npuntos -= 3\nprint(puntos)')],[
e(p,'¿Qué muestra?','x = 4\nx = x + 1\nx = x + 1\nprint(x)','Sigue el valor de x línea por línea.','4, luego 5 y luego 6.',op=['4','5','6']),
e(c,'Suma 10 a la caja con la forma corta.','caja += 10\nprint(caja)','Primero el signo de la cuenta y luego el igual.','Es lo mismo que caja = caja + 10.',antes='caja = 50',q='caja ___ 10\nprint(caja)',op=['=','+=','=+']),
e(p,'¿Cuánto vale al final?','v = 3\nv *= 4\nv -= 2\nprint(v)','Primero se multiplica por 4 y luego se resta 2.','3 por 4 es 12, menos 2 da 10.',op=['10','6','12']),
e(b,'Empieza en 0, suma 5, suma 3 y muestra el resultado.','total = 0\ntotal += 5\ntotal += 3\nprint(total)','La variable debe existir antes de sumarle.','Así se lleva una cuenta.',bl=['total += 5','print(total)','total = 0','total += 3','total = 5'],lin=True,usa=r'5[\s\S]*3',mu='Primero suma 5 y luego 3.'),
e(x,'Debería mostrar 8, pero muestra 3. Corrígelo.','vidas = 5\nvidas += 3\nprint(vidas)','El = solo reemplaza el valor. Falta un signo.','Con = pierdes lo que había antes.',q='vidas = 5\nvidas = 3\nprint(vidas)'),
e(w,'Se vendieron 7 tacos más. Suma 7 a tacos y muestra cuántos van.','tacos += 7\nprint(tacos)','Usa += y después print.','La variable recuerda el nuevo valor.',antes='tacos = 12',otro='tacos = 30')])
lec('Preguntar a la persona',[
('input() hace una pregunta y espera la respuesta, que puedes guardar.','nombre = input("¿Cómo te llamas? ")\nprint(f"Mucho gusto, {nombre}")',['Ana']),
('Lo que da input() siempre es texto. Para hacer cuentas, conviértelo.','edad = int(input("¿Tu edad? "))\nprint(edad + 1)',['19'])],[
e(c,'Pregunta el nombre y salúdalo.','nombre = input("Nombre: ")\nprint("Hola, " + nombre)','Es la entrada de datos.','El programa se detiene hasta que alguien responde.',entra=['Eva'],q='nombre = ___("Nombre: ")\nprint("Hola, " + nombre)',op=['print','input','str']),
e(p,'La persona escribe 5. ¿Qué muestra al final?','n = input()\nprint(n * 2)','input() da un texto.','El texto "5" repetido 2 veces.',entra=['5'],op=['10','55','5 5'],fijo='55'),
e(x,'Falla al sumar, porque la edad llega como texto. Corrígelo.','edad = int(input("Edad: "))\nprint(edad + 10)','Envuelve el input con la función que convierte a entero.','int(input()) es una pareja que verás muchísimo.',entra=['20'],otra=['33'],q='edad = input("Edad: ")\nprint(edad + 10)'),
e(b,'Pregunta un número y muestra el triple.','n = int(input("Número: "))\nprint(n * 3)','Primero pregunta y convierte. Luego muestra.','Cualquier número funciona.',entra=['4'],otra=['11'],bl=['print(n * 3)','n = int(input("Número: "))','n = input("Número: ")'],**N),
e(w,'Pregunta "Ciudad: " y muestra: Vives en, seguido de la ciudad.','ciudad = input("Ciudad: ")\nprint(f"Vives en {ciudad}")','Guarda la respuesta y úsala en un texto con f.','Tu programa ya conversa.',entra=['Toluca'],otra=['Mérida']),
e(w,'Pregunta "Tacos: " y luego muestra cuánto se paga si cada uno cuesta 18.','tacos = int(input("Tacos: "))\nprint(tacos * 18)','Convierte a entero antes de multiplicar.','Ya hiciste una caja registradora.',entra=['3'],otra=['10'])])
lec('Más operaciones',[
('// divide y deja solo la parte entera. % da lo que sobra.','print(17 // 5)\nprint(17 % 5)'),
('** es potencia. Y round() redondea a los decimales que le digas.','print(2 ** 5)\nprint(round(3.14159, 2))')],[
e(p,'¿Cuánto sobra?','print(13 % 5)','13 entre 5 cabe 2 veces y queda algo.','5 por 2 son 10, y sobran 3.',op=['2','3','2.6']),
e(c,'¿Cuántas cajas de 6 se llenan completas con 20 refrescos?','print(20 // 6)','Solo la parte entera.','Se llenan 3 y sobran 2.',q='print(20 ___ 6)',op=['/','//','%']),
e(p,'¿Qué muestra?','print(3 ** 2)','Es una potencia.','3 al cuadrado es 9.',op=['6','9','32']),
e(x,'Quiere saber cuántos refrescos sobran, pero muestra cuántas cajas se llenan. Corrígelo.','print(refrescos % 6)','El signo que da lo que sobra.','% se llama módulo.',antes='refrescos = 20',otro='refrescos = 35',q='print(refrescos // 6)'),
e(b,'Muestra el promedio redondeado a un decimal.','print( round( suma / 3 , 1 ) )','Dentro de round van dos cosas: el número y los decimales.','El segundo dato dice cuántos decimales.',antes='suma = 50',otro='suma = 77',bl=['suma / 3','round(',')',', 1','print(',')',', 3']),
e(w,'Convierte los minutos: muestra las horas completas y, en otro renglón, los minutos que sobran.','print(minutos // 60)\nprint(minutos % 60)','Una hora tiene 60 minutos. Usa // y %.','Esa pareja sirve para repartir cualquier cosa.',antes='minutos = 135',otro='minutos = 200')])
lec('Leer los errores',[
('Los errores no son un castigo: te dicen qué pasó. Este dice que el nombre no existe.','precio = 10\nprint(preco)'),
('Este dice que esa operación no se puede hacer con esos tipos.','print("5" + 5)')],[
e(p,'¿Qué error da este programa?','print(total)','Nadie creó la variable total.','NameError: ese nombre no existe.',op=['NameError','TypeError','ZeroDivisionError'],fijo='NameError'),
e(p,'¿Y este?','print(10 / 0)','Hay una división especial.','ZeroDivisionError: no se puede dividir entre cero.',op=['TypeError','ZeroDivisionError','SyntaxError'],fijo='ZeroDivisionError'),
e(p,'¿Y este otro?','int("hola")','Hola no se puede volver número.','ValueError: el tipo es correcto, pero el valor no sirve.',op=['ValueError','NameError','SyntaxError'],fijo='ValueError'),
e(x,'SyntaxError: está mal escrito. Encuentra qué falta para que muestre 5.','print(2 + 3)','Cuenta los paréntesis.','SyntaxError casi siempre es un signo que falta o sobra.',q='print(2 + 3'),
e(x,'NameError. Corrígelo para que muestre 30.','cuenta = 30\nprint(cuenta)','Compara los dos nombres letra por letra.','Un error de dedo es la causa más común.',q='cuenta = 30\nprint(cunta)'),
e(x,'Tiene dos errores. Corrígelos para que muestre Total: 36.','total = 12 * 3\nprint("Total: " + str(total))','Uno es una comilla y el otro es un tipo.','Se corrigen de uno en uno, volviendo a probar.',q='total = 12 * 3\nprint("Total: + total)')])
# ---------- 11 a 15
lec('Verdadero o falso',[
('Una comparación da True o False. Para saber si dos cosas son iguales se usan dos iguales.','print(5 > 3)\nprint(5 == 3)\nprint(5 != 3)'),
('>= es mayor o igual, y <= menor o igual. También puedes comparar textos.','edad = 18\nprint(edad >= 18)\nprint("ana" == "Ana")')],[
e(p,'¿Qué muestra?','print(7 <= 7)','Menor o igual.','7 es igual a 7, así que se cumple.',op=['True','False','7']),
e(c,'Pregunta si a es igual a b.','print(a == b)','Uno guarda y dos comparan.','= guarda y == pregunta.',antes='a = 4\nb = 4',q='print(a ___ b)',op=['=','==','is equal']),
e(p,'¿Y este?','print("Sol" == "sol")','Una letra es distinta.','Para Python, mayúscula y minúscula son letras diferentes.',op=['True','False','sol']),
e(b,'Muestra si el total es distinto de cero.','print( total != 0 )','El signo de admiración con un igual.','!= se lee “distinto de”.',antes='total = 15',otro='total = 0',bl=['0','total','print(',')','!=','<>']),
e(x,'Quiere saber si alguien de 18 ya es mayor de edad, pero dice que no. Corrígelo.','print(edad >= 18)','El 18 también cuenta.','Piensa siempre qué pasa justo en el límite.',antes='edad = 18',otro='edad = 17',q='print(edad > 18)'),
e(w,'Muestra True si la cantidad es par y False si no.','print(cantidad % 2 == 0)','Un número es par si al dividirlo entre 2 no sobra nada.','% y == juntos responden muchas preguntas.',antes='cantidad = 8',otro='cantidad = 5')])
lec('Tomar decisiones',[
('if hace algo solo si se cumple una condición. Lleva dos puntos, y lo que va dentro lleva 4 espacios.','edad = 20\nif edad >= 18:\n    print("Puedes pasar")\nprint("Adiós")'),
('Si no se cumple, Python se salta lo de adentro y sigue.','edad = 15\nif edad >= 18:\n    print("Puedes pasar")\nprint("Adiós")')],[
e(p,'¿Qué muestra?','n = 3\nif n > 5:\n    print("Grande")\nprint("Fin")','3 no es mayor que 5.','La última línea no tiene espacios, así que siempre pasa.',op=['Grande\nFin','Fin','Grande']),
e(c,'Completa la condición.','if total > 100:\n    print("Hay descuento")','La línea del if termina con un signo.','Los dos puntos avisan que viene algo adentro.',antes='total = 150',q='if total > 100___\n    print("Hay descuento")',op=[';',':','.']),
e(b,'Si hace calor, muestra Agua fría.','if grados > 30:\n    print("Agua fría")','La línea de adentro tiene espacios.','Esos 4 espacios le dicen a Python qué está adentro.',antes='grados = 34',bl=['    print("Agua fría")','if grados > 30:','if grados > 30','print("Agua fría")'],**N),
e(x,'Falla por los espacios. Corrígelo.','if abierto:\n    print("Pásale")','Lo de adentro del if se recorre 4 espacios.','A esos espacios se les llama sangría.',antes='abierto = True',q='if abierto:\nprint("Pásale")'),
e(x,'Falla porque usa un signo que no compara. Corrígelo.','if clave == 1234:\n    print("Correcto")','Un igual guarda. ¿Cuántos comparan?','Dentro de un if casi siempre van dos iguales.',antes='clave = 1234',q='if clave = 1234:\n    print("Correcto")'),
e(w,'Si la cuenta es mayor que 200, muestra Envío gratis.','if cuenta > 200:\n    print("Envío gratis")','if, la condición, dos puntos, y adentro el print.','Tu programa ya decide.',antes='cuenta = 250',otro='cuenta = 90',prueba='print("fin")')])
lec('Una cosa u otra',[
('else dice qué hacer cuando la condición no se cumple.','edad = 15\nif edad >= 18:\n    print("Adulto")\nelse:\n    print("Menor")'),
('Siempre pasa uno de los dos, nunca ambos.','n = 7\nif n % 2 == 0:\n    print("par")\nelse:\n    print("impar")')],[
e(p,'¿Qué muestra?','saldo = 40\nif saldo >= 50:\n    print("Alcanza")\nelse:\n    print("No alcanza")','Compara 40 con 50.','Como no se cumple, pasa el else.',op=['Alcanza','No alcanza','Alcanza\nNo alcanza']),
e(c,'Completa el programa.','if llueve:\n    print("Paraguas")\nelse:\n    print("Lentes de sol")','Significa “si no”.','else no lleva condición.',antes='llueve = False',otro='llueve = True',q='if llueve:\n    print("Paraguas")\n___:\n    print("Lentes de sol")',op=['then','else','if']),
e(b,'Muestra Abierto si es antes de las 22, y Cerrado si no.','if hora < 22:\n    print("Abierto")\nelse:\n    print("Cerrado")','if y else van alineados.','Los dos print van con sangría.',antes='hora = 20',otro='hora = 23',bl=['else:','    print("Cerrado")','if hora < 22:','    print("Abierto")','else hora >= 22:'],**N),
e(x,'El else está mal puesto. Corrígelo.','if n > 0:\n    print("Positivo")\nelse:\n    print("No positivo")','if y else empiezan en la misma columna.','Alineados, Python sabe que son pareja.',antes='n = -2',otro='n = 6',q='if n > 0:\n    print("Positivo")\n    else:\n    print("No positivo")'),
e(w,'Si la calificación es 6 o más, muestra Aprobado. Si no, Reprobado.','if nota >= 6:\n    print("Aprobado")\nelse:\n    print("Reprobado")','El 6 también aprueba: usa >=.','Una decisión con dos caminos.',antes='nota = 6',otro='nota = 5.9'),
e(w,'Muestra par o impar según el número.','if n % 2 == 0:\n    print("par")\nelse:\n    print("impar")','Usa el residuo entre 2.','Un clásico de la programación.',antes='n = 9',otro='n = 14')])
lec('Varias opciones',[
('elif agrega más caminos. Python revisa en orden y se queda con el primero que se cumple.','nota = 8\nif nota >= 9:\n    print("Excelente")\nelif nota >= 7:\n    print("Bien")\nelse:\n    print("A repasar")'),
('Por eso el orden importa: ve de lo más exigente a lo menos.','nota = 10\nif nota >= 7:\n    print("Bien")\nelif nota >= 9:\n    print("Excelente")')],[
e(p,'¿Qué muestra?','g = 25\nif g > 30:\n    print("Calor")\nelif g > 20:\n    print("Agradable")\nelse:\n    print("Frío")','Revisa las condiciones de arriba hacia abajo.','25 no pasa de 30, pero sí de 20.',op=['Calor','Agradable','Frío']),
e(c,'Agrega la segunda condición.','if n > 0:\n    print("Positivo")\nelif n < 0:\n    print("Negativo")\nelse:\n    print("Cero")','Es la mezcla de else e if.','Puedes poner todos los elif que quieras.',antes='n = -3',otro='n = 0',q='if n > 0:\n    print("Positivo")\n___ n < 0:\n    print("Negativo")\nelse:\n    print("Cero")',op=['else if','elif','else']),
e(p,'¿Y aquí?','p = 95\nif p > 50:\n    print("A")\nelif p > 90:\n    print("B")','Solo pasa el primero que se cumple.','El segundo nunca tuvo oportunidad.',op=['A','B','A\nB']),
e(x,'Con 95 debería decir Oro, pero dice Bronce. Corrige el orden.','if p >= 90:\n    print("Oro")\nelif p >= 50:\n    print("Bronce")','Pon primero la condición más exigente.','Cuando todo cae en el primer if, revisa el orden.',antes='p = 95',otro='p = 60',q='if p >= 50:\n    print("Bronce")\nelif p >= 90:\n    print("Oro")'),
e(b,'Descuento de 20 si compra 10 o más, de 10 si compra 5 o más, y 0 si no.','if tacos >= 10:\n    print(20)\nelif tacos >= 5:\n    print(10)\nelse:\n    print(0)','De mayor a menor.','Tres caminos y solo uno pasa.',antes='tacos = 6',otro='tacos = 12',bl=['    print(10)','else:','if tacos >= 10:','    print(0)','elif tacos >= 5:','    print(20)'],**N),
e(w,'Según la edad, muestra Niño si es menor de 12, Joven si es menor de 18 y Adulto si no.','if edad < 12:\n    print("Niño")\nelif edad < 18:\n    print("Joven")\nelse:\n    print("Adulto")','Usa if, elif y else, empezando por el menor.','Ya clasificas datos.',antes='edad = 15',otro='edad = 30')])
lec('Juntar condiciones',[
('and pide que se cumplan las dos. or se conforma con una. not le da la vuelta.','edad = 20\nboleto = False\nprint(edad >= 18 and boleto)\nprint(edad >= 18 or boleto)\nprint(not boleto)'),
('Para saber si un número está entre dos, Python permite escribirlo como en matemáticas.','n = 15\nprint(10 <= n <= 20)')],[
e(p,'¿Qué muestra?','print(True and False)','and necesita las dos.','Con una falsa, todo es falso.',op=['True','False','None']),
e(c,'Hay que ser mayor de edad y traer boleto.','if edad >= 18 and boleto:\n    print("Pasa")\nelse:\n    print("No pasa")','Las dos condiciones deben cumplirse.','and es exigente.',antes='edad = 25\nboleto = False',otro='edad = 25\nboleto = True',q='if edad >= 18 ___ boleto:\n    print("Pasa")\nelse:\n    print("No pasa")',op=['or','and','not']),
e(p,'¿Y este?','d = "sábado"\nprint(d == "sábado" or d == "domingo")','Con una basta.','La primera ya se cumple.',op=['True','False','sábado']),
e(x,'Siempre dice Fin de semana, aunque sea lunes. Corrígelo.','if d == "sábado" or d == "domingo":\n    print("Fin de semana")\nelse:\n    print("A trabajar")','Cada lado del or debe ser una comparación completa.','Un texto solo cuenta como verdadero. Por eso siempre pasaba.',antes='d = "lunes"',otro='d = "domingo"',q='if d == "sábado" or "domingo":\n    print("Fin de semana")\nelse:\n    print("A trabajar")'),
e(b,'Muestra Abrigo si no hace calor.','if not calor:\n    print("Abrigo")','La palabra que le da la vuelta.','not False es True.',antes='calor = False',bl=['if calor not:','    print("Abrigo")','if not calor:'],**N),
e(w,'Muestra Válida si la calificación está entre 0 y 10, contando los dos. Si no, Error.','if 0 <= nota <= 10:\n    print("Válida")\nelse:\n    print("Error")','Escríbelo como 0 <= nota <= 10.','Revisar los datos antes de usarlos evita muchos problemas.',antes='nota = 11',otro='nota = 10')])
# ---------- 16 a 20
lec('Listas',[
('Una lista guarda varios valores en orden, entre corchetes.','sabores = ["pastor", "suadero", "asada"]\nprint(sabores)\nprint(len(sabores))'),
('Cada uno tiene una posición, y se empieza a contar desde 0. Con -1 pides el último.','sabores = ["pastor", "suadero", "asada"]\nprint(sabores[0])\nprint(sabores[-1])')],[
e(p,'¿Qué muestra?','l = [10, 20, 30]\nprint(l[1])','La primera posición es la 0.','El 1 es el segundo.',op=['10','20','30']),
e(c,'Muestra el primer sabor.','print(sabores[0])','Se cuenta desde cero.','Casi todos los lenguajes cuentan así.',antes='sabores = ["pastor", "asada"]',q='print(sabores[___])',op=['1','0','-1']),
e(b,'Crea una lista con tres ventas y muestra la última.','ventas = [120, 80, 95]\nprint(ventas[-1])','El último es el -1.','Así no necesitas saber cuántos hay.',bl=['print(ventas[-1])','ventas = [120, 80, 95]','ventas = 120, 80, 95]','print(ventas[3])'],**N),
e(p,'¿Qué pasa?','l = [1, 2, 3]\nprint(l[3])','¿Cuáles son las posiciones de una lista de 3?','Van de 0 a 2, así que la 3 no existe.',op=['3','IndexError','None'],fijo='IndexError'),
e(x,'Falta algo entre los elementos. Corrígelo para mostrar cuántos hay.','dias = ["lun", "mar", "mié"]\nprint(len(dias))','Los elementos se separan con comas.','Una coma olvidada pega dos textos sin avisar.',q='dias = ["lun" "mar", "mié"]\nprint(len(dias))'),
e(w,'Muestra el primer y el último cliente, cada uno en su renglón.','print(clientes[0])\nprint(clientes[-1])','Posiciones 0 y -1.','Funciona con listas de cualquier tamaño.',antes='clientes = ["Ana", "Luis", "Eva"]',otro='clientes = ["Raúl", "Sofía", "Leo", "Mar"]')])
lec('Tomar un pedazo',[
('Con dos puntos tomas un pedazo: desde una posición hasta antes de otra.','l = [10, 20, 30, 40, 50]\nprint(l[1:3])'),
('Si omites el inicio, empieza desde el principio. Si omites el final, llega hasta el último.','l = [10, 20, 30, 40, 50]\nprint(l[:2])\nprint(l[3:])\nprint(l[-2:])')],[
e(p,'¿Qué muestra?','l = [5, 6, 7, 8]\nprint(l[0:2])','El final no se incluye.','Posiciones 0 y 1.',op=['[5, 6]','[5, 6, 7]','[6, 7]']),
e(c,'Muestra los tres primeros.','print(ventas[:3])','Desde el principio hasta antes de la posición 3.','Como se empieza en 0, el 3 indica cuántos.',antes='ventas = [9, 4, 7, 2, 8]',otro='ventas = [1, 2, 3, 4]',q='print(ventas[___])',op=['3:',':3','3']),
e(p,'¿Y este?','l = ["a", "b", "c", "d"]\nprint(l[-2:])','-2 es el penúltimo.','Desde el penúltimo hasta el final.',op=["['c', 'd']","['a', 'b']","['b', 'c']"]),
e(x,'Quiere los elementos de las posiciones 1, 2 y 3, pero falta uno. Corrígelo.','print(l[1:4])','El segundo número no se incluye.','Para llegar a la 3 hay que pedir hasta la 4.',antes='l = [0, 10, 20, 30, 40]',otro='l = [5, 4, 3, 2, 1, 0]',q='print(l[1:3])'),
e(p,'Los textos también se cortan. ¿Qué muestra?','print("volcán"[:3])','Las primeras tres letras.','Un texto es como una lista de letras.',op=['vol','volc','cán']),
e(w,'Muestra las ventas de los últimos 7 días.','print(ventas[-7:])','Desde el séptimo contando desde el final.','Un corte que usarás en muchos reportes.',antes='ventas = [3, 8, 5, 9, 2, 7, 6, 4, 1, 10]',otro='ventas = [1, 2, 3, 4, 5, 6, 7, 8, 9]')])
lec('Cambiar una lista',[
('append() agrega al final. También puedes cambiar un elemento por su posición.','l = ["pastor", "asada"]\nl.append("suadero")\nl[0] = "campechano"\nprint(l)'),
('remove() quita un valor. pop() saca el último y te lo da.','l = [5, 8, 2]\nl.remove(8)\nultimo = l.pop()\nprint(l, ultimo)')],[
e(c,'Agrega Leo al final de la fila.','fila.append("Leo")\nprint(fila)','Significa “añadir”.','La lista cambia en su lugar.',antes='fila = ["Ana", "Eva"]',q='fila.___("Leo")\nprint(fila)',op=['add','append','push']),
e(p,'¿Qué muestra?','l = [1, 2, 3]\nl[1] = 9\nprint(l)','Cambia el de la posición 1.','La posición 1 es la segunda.',op=['[9, 2, 3]','[1, 9, 3]','[1, 2, 9]']),
e(b,'Empieza con una lista vacía, agrega 5, agrega 8 y muéstrala.','l = []\nl.append(5)\nl.append(8)\nprint(l)','Una lista vacía son dos corchetes.','Así se construye una lista poco a poco.',bl=['l.append(8)','l = []','print(l)','l.append(5)','l = [0]'],**N),
e(x,'Muestra None en lugar de la lista. Corrígelo.','l = [3, 1]\nl.append(2)\nprint(l)','append cambia la lista, pero no devuelve nada.','No hay que guardar el resultado de append.',q='l = [3, 1]\nl = l.append(2)\nprint(l)'),
e(p,'¿Y con pop?','l = [4, 7, 9]\nx = l.pop()\nprint(x, len(l))','pop saca el último.','Sale el 9 y quedan 2.',op=['9 2','4 2','9 3']),
e(w,'Quita "cebolla" de la lista, agrega "piña" al final y muéstrala.','extras.remove("cebolla")\nextras.append("piña")\nprint(extras)','remove para quitar y append para agregar.','Sin cebolla y con piña, listo.',antes='extras = ["cilantro", "cebolla", "salsa"]',otro='extras = ["cebolla", "limón"]')])
lec('Cuentas con listas',[
('sum() suma, max() da el mayor y min() el menor. Con len() sacas el promedio.','v = [120, 80, 100]\nprint(sum(v), max(v), min(v))\nprint(sum(v) / len(v))'),
('sorted() da una copia ordenada. Con reverse=True va de mayor a menor.','v = [120, 80, 100]\nprint(sorted(v))\nprint(sorted(v, reverse=True))')],[
e(c,'Muestra la venta más alta.','print(max(ventas))','Máximo.','Funciona con cualquier lista de números.',antes='ventas = [40, 95, 62]',otro='ventas = [7, 3]',q='print(___(ventas))',op=['top','max','sum']),
e(p,'¿Qué muestra?','print(sum([2, 4, 6]) / 3)','Suma 12 y divide entre 3.','Es el promedio, y la división da decimal.',op=['4','4.0','12']),
e(b,'Muestra el promedio de las notas.','print( sum(notas) / len(notas) )','La suma entre cuántas son.','La fórmula más usada en datos.',antes='notas = [8, 9, 10]',otro='notas = [6, 7]',bl=['len(notas)','/','print(','sum(notas)',')','max(notas)']),
e(x,'Quiere las ventas de mayor a menor, pero salen al revés. Corrígelo.','print(sorted(ventas, reverse=True))','Hay una opción que invierte el orden.','Se escribe con nombre: reverse=True.',antes='ventas = [30, 10, 20]',otro='ventas = [5, 9]',q='print(sorted(ventas))'),
e(p,'¿Cambia la lista original?','l = [3, 1, 2]\nsorted(l)\nprint(l)','sorted() da una copia.','Para cambiarla de verdad está l.sort().',op=['[1, 2, 3]','[3, 1, 2]','None']),
e(w,'Muestra la diferencia entre la venta más alta y la más baja.','print(max(ventas) - min(ventas))','max menos min.','En estadística a eso se le llama rango.',antes='ventas = [120, 45, 98, 60]',otro='ventas = [10, 15]')])
lec('Trabajar con textos',[
('Los textos traen sus propias herramientas, que se usan con un punto.','t = "  Hola Mundo "\nprint(t.strip())\nprint(t.upper())\nprint(t.replace("Mundo", "Ana"))'),
('split() corta un texto y da una lista. join() la vuelve a unir.','linea = "Ana,Toluca,25"\npartes = linea.split(",")\nprint(partes)\nprint(" - ".join(partes))')],[
e(c,'Muestra el nombre en mayúsculas.','print(nombre.upper())','Arriba, en inglés.','lower() hace lo contrario.',antes='nombre = "luna"',otro='nombre = "mar"',q='print(nombre.___())',op=['up','upper','mayus']),
e(p,'¿Qué muestra?','print("a-b-c".split("-"))','Corta en cada guion.','split siempre da una lista.',op=["['a', 'b', 'c']",'a b c',"['a-b-c']"]),
e(p,'¿Y este?','print("cas" in "cascada")','in pregunta si algo está adentro.','También funciona con listas.',op=['True','False','cas']),
e(b,'Muestra la ciudad, que es la segunda parte.','partes = linea.split(",")\nprint(partes[1])','Primero corta y luego toma la posición 1.','Así se lee un archivo CSV a mano.',antes='linea = "Eva,Puebla"',otro='linea = "Leo,Mérida"',bl=['print(partes[1])','partes = linea.split(",")','print(partes[2])','partes = linea.join(",")'],**N),
e(x,'Dice que no son iguales por culpa de los espacios. Corrígelo.','print(texto.strip() == "sí")','Quita los espacios de las orillas.','Limpiar antes de comparar evita muchos dolores de cabeza.',antes='texto = " sí "',otro='texto = "sí  "',q='print(texto == "sí")'),
e(w,'Muestra cuántas palabras tiene la frase.','print(len(frase.split()))','split() sin nada corta por espacios. Luego cuenta.','Tu primer análisis de texto.',antes='frase = "me gustan los tacos"',otro='frase = "hola mundo"')])
# ---------- 21 a 25
lec('Repetir con for',[
('for recorre una lista: en cada vuelta, la variable toma el siguiente valor.','for sabor in ["pastor", "asada", "suadero"]:\n    print(sabor)'),
('Lo que lleva sangría se repite. Lo demás pasa una sola vez, al final.','for n in [1, 2, 3]:\n    print(n * 10)\nprint("Listo")')],[
e(p,'¿Qué muestra?','for x in [2, 4]:\n    print(x + 1)','Una vuelta con 2 y otra con 4.','Dos vueltas, dos renglones.',op=['3\n5','2\n4','6']),
e(c,'Saluda a cada persona.','for n in nombres:\n    print("Hola,", n)','La palabra que va entre la variable y la lista.','Se lee: para cada n en nombres.',antes='nombres = ["Ana", "Leo"]',q='for n ___ nombres:\n    print("Hola,", n)',op=['of','in','=']),
e(b,'Muestra cada precio con el signo de pesos.','for p in precios:\n    print(f"${p}")','El print va adentro, con sangría.','Da igual si son 3 o 3 mil.',antes='precios = [18, 25]',otro='precios = [10, 20, 30]',bl=['    print(f"${p}")','for p in precios:','for precios in p:','print(f"${p}")'],**N),
e(p,'¿Cuántas veces sale Fin?','for i in [1, 2, 3]:\n    print(i)\nprint("Fin")','No tiene sangría.','Está fuera del ciclo.',op=['1','2','3'],fijo='1'),
e(x,'Falla. Corrígelo para que muestre cada letra en su renglón.','for letra in "sol":\n    print(letra)','Revisa el final de la primera línea y los espacios de la segunda.','También se puede recorrer un texto.',q='for letra in "sol"\nprint(letra)'),
e(w,'Muestra el doble de cada número de la lista, uno por renglón.','for n in numeros:\n    print(n * 2)','for n in numeros: y adentro el print.','Ya no tienes que escribir la misma línea muchas veces.',antes='numeros = [3, 5, 8]',otro='numeros = [1, 10]')])
lec('Repetir con números',[
('range(5) cuenta de 0 a 4: son 5 números, pero el 5 no sale.','for i in range(5):\n    print(i)'),
('Puedes decir dónde empieza, dónde termina y de cuánto en cuánto va.','print(list(range(1, 6)))\nprint(list(range(0, 20, 5)))')],[
e(p,'¿Qué muestra?','for i in range(3):\n    print(i)','Empieza en 0 y no llega al 3.','0, 1 y 2.',op=['1\n2\n3','0\n1\n2','0\n1\n2\n3']),
e(c,'Cuenta del 1 al 10.','for i in range(1, 11):\n    print(i)','El final no se incluye.','Para llegar al 10, pide hasta el 11.',q='for i in range(1, ___):\n    print(i)',op=['10','11','9']),
e(b,'Muestra Hola tres veces.','for i in range(3):\n    print("Hola")','Tres vueltas.','Aquí no se usa la i, solo se repite.',bl=['    print("Hola")','for i in range(3):','for i in 3:','for i in range(2):'],**N),
e(p,'¿Y este?','print(list(range(2, 10, 3)))','De 3 en 3, desde el 2.','El siguiente sería 11, que ya se pasa.',op=['[2, 5, 8]','[2, 4, 6, 8]','[3, 6, 9]']),
e(x,'Falla porque un número no se puede recorrer. Corrígelo para que cuente de 0 a 3.','for i in range(4):\n    print(i)','Falta la función que cuenta.','for necesita algo que recorrer.',q='for i in 4:\n    print(i)'),
e(w,'Muestra la tabla del número, del 1 al 5, con este formato: 7 x 1 = 7','for i in range(1, 6):\n    print(f"{n} x {i} = {n * i}")','range(1, 6) y un texto con f.','Una tabla completa en dos líneas.',antes='n = 7',otro='n = 4')])
lec('Ir acumulando',[
('Para sumar en un ciclo, crea una variable en 0 antes de empezar y súmale en cada vuelta.','total = 0\nfor v in [10, 20, 30]:\n    total += v\nprint(total)'),
('Para contar es igual, pero sumas de 1 en 1. También puedes armar una lista.','dobles = []\nfor n in [1, 2, 3]:\n    dobles.append(n * 2)\nprint(dobles)')],[
e(p,'¿Qué muestra?','t = 0\nfor n in [1, 2, 3]:\n    t += n\nprint(t)','1 más 2 más 3.','t va valiendo 1, 3 y 6.',op=['3','6','123']),
e(c,'Prepara la variable antes del ciclo.','total = 0\nfor v in ventas:\n    total += v\nprint(total)','Una suma vacía vale…','Si no la creas antes, no hay a qué sumarle.',antes='ventas = [50, 25]',otro='ventas = [8, 1, 1]',q='total = ___\nfor v in ventas:\n    total += v\nprint(total)',op=['0','1','ventas']),
e(x,'Muestra un total en cada vuelta. Corrígelo para que muestre solo el final.','total = 0\nfor v in ventas:\n    total += v\nprint(total)','Mueve el print fuera del ciclo.','La sangría decide qué se repite.',antes='ventas = [10, 20, 30]',otro='ventas = [5, 5]',q='total = 0\nfor v in ventas:\n    total += v\n    print(total)'),
e(x,'El resultado es solo la última venta. Corrígelo.','total = 0\nfor v in ventas:\n    total += v\nprint(total)','La variable se reinicia en cada vuelta.','El 0 va antes del for, no adentro.',antes='ventas = [4, 6, 9]',otro='ventas = [1, 2]',q='for v in ventas:\n    total = 0\n    total += v\nprint(total)'),
e(b,'Haz una lista con cada precio más 5.','nuevos = []\nfor p in precios:\n    nuevos.append(p + 5)\nprint(nuevos)','Lista vacía, ciclo, agregar y mostrar.','Este patrón transforma cualquier lista.',antes='precios = [10, 20]',otro='precios = [7]',bl=['    nuevos.append(p + 5)','print(nuevos)','nuevos = []','for p in precios:','    nuevos = p + 5'],**N),
e(w,'Sin usar sum(), muestra la multiplicación de todos los números.','r = 1\nfor n in numeros:\n    r *= n\nprint(r)','Empieza en 1, porque multiplicar por 0 da siempre 0.','Para sumar se empieza en 0 y para multiplicar en 1.',antes='numeros = [2, 3, 4]',otro='numeros = [5, 6]')])
lec('Filtrar con un ciclo',[
('Un if dentro de un for elige solo algunos elementos. Fíjate en la doble sangría.','for v in [120, 40, 200]:\n    if v > 100:\n        print(v)'),
('Con un contador sabes cuántos cumplen.','cuantos = 0\nfor v in [120, 40, 200]:\n    if v > 100:\n        cuantos += 1\nprint(cuantos)')],[
e(p,'¿Qué muestra?','for n in [1, 2, 3, 4]:\n    if n % 2 == 0:\n        print(n)','Solo los que no dejan residuo.','Los pares: 2 y 4.',op=['1\n3','2\n4','1\n2\n3\n4']),
e(c,'Cuenta cuántas notas son 6 o más.','c = 0\nfor n in notas:\n    if n >= 6:\n        c += 1\nprint(c)','Contar es sumar de uno en uno.','Si pusieras n, estarías sumando las notas.',antes='notas = [5, 6, 9]',otro='notas = [10, 3]',q='c = 0\nfor n in notas:\n    if n >= 6:\n        c += ___\nprint(c)',op=['n','1','c']),
e(b,'Guarda en una lista solo las ventas mayores de 50.','grandes = []\nfor v in ventas:\n    if v > 50:\n        grandes.append(v)\nprint(grandes)','for, adentro el if, y adentro del if el append.','Es el WHERE de SQL, pero escrito en Python.',antes='ventas = [30, 80, 55]',otro='ventas = [100, 2]',bl=['        grandes.append(v)','print(grandes)','    if v > 50:','grandes = []','for v in ventas:','    grandes.append(v)'],**N),
e(x,'Suma todas las ventas en lugar de solo las mayores de 100. Corrígelo.','t = 0\nfor v in ventas:\n    if v > 100:\n        t += v\nprint(t)','La suma debe quedar dentro del if.','Con 8 espacios está dentro del if. Con 4, solo dentro del for.',antes='ventas = [150, 20, 200]',otro='ventas = [10, 101]',q='t = 0\nfor v in ventas:\n    if v > 100:\n        pass\n    t += v\nprint(t)'),
e(w,'Muestra los nombres que tienen más de 4 letras, uno por renglón.','for n in nombres:\n    if len(n) > 4:\n        print(n)','Usa len(n) en la condición.','Recorrer y filtrar: la base del análisis de datos.',antes='nombres = ["Ana", "Sofía", "Luis", "Carmen"]',otro='nombres = ["Diego", "Eva"]'),
e(w,'Muestra cuántas veces aparece la letra a en la palabra, usando un ciclo.','c = 0\nfor letra in palabra:\n    if letra == "a":\n        c += 1\nprint(c)','Recorre la palabra letra por letra y cuenta.','También existe palabra.count("a"), pero ahora sabes cómo funciona.',antes='palabra = "cascada"',otro='palabra = "volcán"')])
lec('Repetir mientras',[
('while repite mientras la condición se cumpla. Algo adentro tiene que cambiar para que termine.','n = 3\nwhile n > 0:\n    print(n)\n    n -= 1\nprint("¡Despegue!")'),
('break sale del ciclo en ese momento.','n = 0\nwhile True:\n    n += 1\n    if n == 3:\n        break\nprint(n)')],[
e(p,'¿Qué muestra?','n = 1\nwhile n < 4:\n    print(n)\n    n += 1','Cuando n vale 4, ya no entra.','1, 2 y 3.',op=['1\n2\n3','1\n2\n3\n4','0\n1\n2\n3']),
e(c,'Repite mientras queden tacos.','while tacos > 0:\n    print("Quedan", tacos)\n    tacos -= 1','Significa “mientras”.','for es para recorrer y while para esperar una condición.',antes='tacos = 3',otro='tacos = 1',q='___ tacos > 0:\n    print("Quedan", tacos)\n    tacos -= 1',op=['if','while','for']),
e(x,'Se repite sin fin. Corrígelo para que muestre 5, 4, 3, 2 y 1.','n = 5\nwhile n > 0:\n    print(n)\n    n -= 1','n nunca cambia.','Pregúntate siempre: ¿qué hace que este ciclo termine?',q='n = 5\nwhile n > 0:\n    print(n)'),
e(b,'Duplica el ahorro hasta que pase de 100 y muestra el resultado.','ahorro = 10\nwhile ahorro <= 100:\n    ahorro *= 2\nprint(ahorro)','Mientras no pase de 100, sigue duplicando.','10, 20, 40, 80 y 160.',bl=['    ahorro *= 2','print(ahorro)','while ahorro <= 100:','ahorro = 10','while ahorro > 100:'],**N),
e(p,'¿Qué muestra al final?','n = 0\nwhile True:\n    n += 2\n    if n > 5:\n        break\nprint(n)','Va de 2 en 2 y sale cuando pasa de 5.','2, 4 y 6. Con 6 sale.',op=['5','6','8']),
e(w,'¿Cuántos meses se necesitan para juntar la meta ahorrando 150 al mes? Muestra el número.','meses = 0\nahorro = 0\nwhile ahorro < meta:\n    ahorro += 150\n    meses += 1\nprint(meses)','Mientras el ahorro sea menor que la meta, suma 150 y cuenta un mes.','Una simulación completa.',antes='meta = 1000',otro='meta = 450')])
# ---------- 26 a 30
lec('Diccionarios',[
('Un diccionario guarda parejas: una llave y su valor. Va entre llaves.','precios = {"pastor": 18, "asada": 22}\nprint(precios["asada"])'),
('Sirve para describir algo con nombre, en lugar de posiciones.','cliente = {"nombre": "Ana", "edad": 25}\nprint(cliente["nombre"], cliente["edad"])')],[
e(p,'¿Qué muestra?','d = {"a": 1, "b": 2}\nprint(d["b"])','Busca por la llave.','La llave b guarda un 2.',op=['b','2','1']),
e(c,'Muestra el precio del suadero.','print(precios["suadero"])','La llave es un texto.','Sin comillas buscaría una variable.',antes='precios = {"pastor": 18, "suadero": 20}',q='print(precios[___])',op=['suadero','"suadero"','1']),
e(b,'Crea un diccionario con nombre y ciudad, y muestra la ciudad.','p = {"nombre": "Eva", "ciudad": "Toluca"}\nprint(p["ciudad"])','Las parejas se escriben con dos puntos.','Cada pareja se separa con una coma.',bl=['print(p["ciudad"])','p = {"nombre": "Eva", "ciudad": "Toluca"}','p = {"nombre" = "Eva", "ciudad" = "Toluca"}','print(p[1])'],**N),
e(p,'¿Qué pasa?','d = {"a": 1}\nprint(d["z"])','¿Existe esa llave?','KeyError: la llave no existe.',op=['None','KeyError','0'],fijo='KeyError'),
e(x,'Falla por un signo. Corrígelo para que muestre 30.','stock = {"tortilla": 30}\nprint(stock["tortilla"])','Entre la llave y el valor va otro signo.','En un diccionario se usan dos puntos, no igual.',q='stock = {"tortilla" = 30}\nprint(stock["tortilla"])'),
e(w,'Muestra cuánto cuestan 3 de pastor y 2 de asada.','print(precios["pastor"] * 3 + precios["asada"] * 2)','Toma cada precio por su llave, multiplica y suma.','Los precios viven en un solo lugar.',antes='precios = {"pastor": 18, "asada": 22}',otro='precios = {"pastor": 20, "asada": 25}')])
lec('Cambiar un diccionario',[
('Con la misma forma agregas o cambias: si la llave no existe, se crea.','d = {"pastor": 18}\nd["asada"] = 22\nd["pastor"] = 19\nprint(d)'),
('in pregunta si existe una llave. get() la busca y, si no está, da el valor que tú digas.','d = {"pastor": 18}\nprint("asada" in d)\nprint(d.get("asada", 0))')],[
e(p,'¿Qué muestra?','d = {"x": 1}\nd["x"] = 5\nprint(d)','La llave ya existe.','Se reemplaza el valor.',op=["{'x': 1}","{'x': 5}","{'x': 1, 'x': 5}"]),
e(c,'Busca el precio y, si no existe, da 0.','print(precios.get("tripa", 0))','Significa “obtener”.','Con corchetes habría dado un error.',antes='precios = {"pastor": 18}',otro='precios = {"tripa": 25}',q='print(precios.___("tripa", 0))',op=['get','find','in']),
e(b,'Agrega el sabor tripa con precio 25 y muestra cuántos sabores hay.','precios["tripa"] = 25\nprint(len(precios))','Primero agrega y luego cuenta.','len cuenta parejas.',antes='precios = {"pastor": 18, "asada": 22}',otro='precios = {"suadero": 20}',bl=['print(len(precios))','precios["tripa"] = 25','precios.append("tripa", 25)'],**N),
e(p,'¿Y este?','d = {"a": 1, "b": 2}\nprint(1 in d)','in busca en las llaves, no en los valores.','1 es un valor, no una llave.',op=['True','False','a']),
e(x,'Falla si el sabor no está. Corrígelo para que muestre No hay en ese caso.','if s in precios:\n    print(precios[s])\nelse:\n    print("No hay")','Pregunta primero si la llave existe.','Preguntar antes evita el KeyError.',antes='precios = {"pastor": 18}\ns = "lengua"',otro='precios = {"pastor": 18}\ns = "pastor"',q='print(precios[s])'),
e(w,'Llegaron 10 piezas más de limón. Súmalas a lo que había y muestra el diccionario.','stock["limón"] += 10\nprint(stock)','+= también funciona con una llave.','Así se lleva un inventario.',antes='stock = {"limón": 5, "sal": 2}',otro='stock = {"limón": 0}')])
lec('Recorrer un diccionario',[
('Al recorrerlo con for, la variable toma cada llave.','precios = {"pastor": 18, "asada": 22}\nfor s in precios:\n    print(s, precios[s])'),
('Con .items() recibes la llave y el valor juntos. Con .values(), solo los valores.','precios = {"pastor": 18, "asada": 22}\nfor s, p in precios.items():\n    print(f"{s}: ${p}")\nprint(sum(precios.values()))')],[
e(p,'¿Qué muestra?','for k in {"a": 1, "b": 2}:\n    print(k)','Sin nada más, recorre las llaves.','Para los valores está .values().',op=['1\n2','a\nb','a 1\nb 2']),
e(c,'Recorre llaves y valores a la vez.','for s, n in ventas.items():\n    print(s, n)','Pide las parejas.','Los dos nombres reciben la llave y el valor.',antes='ventas = {"Centro": 5, "Norte": 8}',q='for s, n in ventas.___():\n    print(s, n)',op=['keys','items','values']),
e(b,'Muestra el total vendido entre todas las sucursales.','print( sum( ventas.values() ) )','Suma solo los valores.','keys() daría textos, que no se pueden sumar así.',antes='ventas = {"Centro": 50, "Norte": 80}',otro='ventas = {"Sur": 7}',bl=['ventas.values()','print(',')',')','sum(','ventas.keys()']),
e(x,'Falla porque a la derecha falta algo. Corrígelo.','for nombre, edad in edades.items():\n    print(nombre, edad)','Para recibir dos cosas hay que pedir las parejas.','Sin .items() solo llega la llave.',antes='edades = {"Ana": 20, "Leo": 31}',otro='edades = {"Eva": 40}',q='for nombre, edad in edades:\n    print(nombre, edad)'),
e(w,'Muestra los sabores que cuestan más de 20, uno por renglón.','for s, p in precios.items():\n    if p > 20:\n        print(s)','for con .items() y un if adentro.','Recorrer, filtrar y mostrar.',antes='precios = {"pastor": 18, "asada": 22, "lengua": 30}',otro='precios = {"tripa": 25, "suadero": 20}'),
e(w,'Muestra el nombre de la sucursal que más vendió.','print(max(ventas, key=ventas.get))','max(ventas, key=ventas.get) compara por el valor.','También puedes hacerlo con un ciclo que recuerde la mejor.',antes='ventas = {"Centro": 50, "Norte": 80, "Sur": 65}',otro='ventas = {"Centro": 9, "Norte": 3}')])
lec('Contar con diccionarios',[
('Para contar cuántas veces sale cada cosa, usa un diccionario y suma 1 cada vez.','votos = ["sí", "no", "sí"]\nc = {}\nfor v in votos:\n    c[v] = c.get(v, 0) + 1\nprint(c)'),
('Para sumar por grupo es igual, pero sumas la cantidad. Es un GROUP BY hecho a mano.','ventas = [("Centro", 10), ("Norte", 5), ("Centro", 7)]\nt = {}\nfor s, n in ventas:\n    t[s] = t.get(s, 0) + n\nprint(t)')],[
e(c,'Si la letra aún no está, empieza en…','c = {}\nfor l in palabra:\n    c[l] = c.get(l, 0) + 1\nprint(c)','Todavía no se ha contado ninguna.','La primera vez queda en 0 + 1.',antes='palabra = "lava"',otro='palabra = "coco"',q='c = {}\nfor l in palabra:\n    c[l] = c.get(l, ___) + 1\nprint(c)',op=['1','0','l']),
e(p,'¿Qué muestra?','c = {}\nfor x in ["a", "b", "a"]:\n    c[x] = c.get(x, 0) + 1\nprint(c["a"])','¿Cuántas veces sale a?','Sale dos veces.',op=['1','2','3']),
e(b,'Cuenta cuántos pedidos hay de cada sabor.','c = {}\nfor s in pedidos:\n    c[s] = c.get(s, 0) + 1\nprint(c)','Diccionario vacío, ciclo, sumar 1 y mostrar.','Tres líneas que resuelven miles de preguntas.',antes='pedidos = ["pastor", "asada", "pastor"]',otro='pedidos = ["asada"]',bl=['for s in pedidos:','print(c)','    c[s] = c.get(s, 0) + 1','c = {}','    c[s] = 1'],**N),
e(x,'Todos salen con 1. Corrígelo.','c = {}\nfor x in datos:\n    c[x] = c.get(x, 0) + 1\nprint(c)','Falta tomar en cuenta lo que ya llevaba.','Sin get, cada vuelta borra la cuenta anterior.',antes='datos = [5, 5, 7]',otro='datos = [1, 1, 1]',q='c = {}\nfor x in datos:\n    c[x] = 1\nprint(c)'),
e(w,'Suma lo vendido por cada persona y muestra el diccionario.','t = {}\nfor nombre, n in ventas:\n    t[nombre] = t.get(nombre, 0) + n\nprint(t)','Igual que contar, pero sumando n en lugar de 1.','Acabas de hacer un GROUP BY con SUM.',antes='ventas = [("Ana", 10), ("Leo", 4), ("Ana", 6)]',otro='ventas = [("Eva", 1), ("Eva", 2)]'),
e(w,'Muestra cuántas palabras distintas hay en la frase.','c = {}\nfor p in frase.split():\n    c[p] = c.get(p, 0) + 1\nprint(len(c))','Cuenta las palabras en un diccionario y usa len.','Las llaves nunca se repiten.',antes='frase = "taco de pastor y taco de asada"',otro='frase = "uno dos uno"')])
lec('Tuplas y conjuntos',[
('Una tupla es como una lista que no cambia, entre paréntesis. Puedes repartirla en varias variables.','punto = (19.4, -99.1)\nlat, lon = punto\nprint(lat)\nprint(lon)'),
('Un conjunto no guarda repetidos. set() limpia una lista.','v = [3, 1, 3, 2, 1]\nprint(set(v))\nprint(len(set(v)))')],[
e(p,'¿Qué muestra?','a, b = (5, 8)\nprint(b)','Se reparten en orden.','a recibe 5 y b recibe 8.',op=['5','8','(5, 8)']),
e(c,'Muestra cuántos clientes distintos hay.','print(len(set(clientes)))','Lo que quita los repetidos.','Es el COUNT(DISTINCT) de Python.',antes='clientes = ["Ana", "Leo", "Ana"]',otro='clientes = ["Eva", "Eva"]',q='print(len(___(clientes)))',op=['list','set','dict']),
e(p,'¿Qué pasa?','t = (1, 2, 3)\nt[0] = 9','¿Una tupla puede cambiar?','TypeError: las tuplas no se modifican.',op=['La tupla cambia','TypeError','IndexError'],fijo='TypeError'),
e(b,'Intercambia los valores de a y b, y muéstralos.','a, b = b, a\nprint(a, b)','Se puede hacer en una sola línea.','En otros lenguajes necesitas una tercera variable.',antes='a = 1\nb = 2',otro='a = "x"\nb = "y"',bl=['print(a, b)','a, b = b, a','a = b, b = a'],**N),
e(p,'¿Y este?','print({1, 2, 3} & {2, 3, 4})','& deja lo que está en los dos.','Con | se juntan y con - se restan.',op=['{2, 3}','{1, 4}','{1, 2, 3, 4}']),
e(w,'Muestra los clientes sin repetir, en orden alfabético.','print(sorted(set(clientes)))','Primero set() y luego sorted().','Limpio y ordenado en una línea.',antes='clientes = ["Leo", "Ana", "Leo", "Eva"]',otro='clientes = ["Mar", "Sol", "Mar"]')])
# ---------- 31 a 35
lec('Crear funciones',[
('Una función es un pedazo de programa con nombre. def la crea, y para usarla escribes su nombre con paréntesis.','def saluda():\n    print("Hola")\n\nsaluda()\nsaluda()'),
('Puede recibir datos entre los paréntesis.','def saluda(nombre):\n    print(f"Hola, {nombre}")\n\nsaluda("Ana")\nsaluda("Leo")')],[
e(c,'Crea la función.','def avisa():\n    print("Listo")\navisa()','Viene de definir.','Crear una función no la ejecuta. Hay que llamarla.',q='___ avisa():\n    print("Listo")\navisa()',op=['function','def','new']),
e(p,'¿Qué muestra?','def f():\n    print("A")\nprint("B")\nf()','La función espera hasta que la llamen.','Primero sale B, y luego se llama a f.',op=['A\nB','B\nA','B']),
e(b,'Crea una función que muestre el doble de un número y úsala con 7.','def doble(n):\n    print(n * 2)\ndoble(7)','Primero se define y después se usa.','n toma el valor que le des.',bl=['doble(7)','    print(n * 2)','def doble(n):','def doble:'],**N),
e(x,'No muestra nada. Corrígelo.','def hola():\n    print("Hola")\nhola()','La función existe, pero nadie la usa.','Los paréntesis son los que la ponen a trabajar.',q='def hola():\n    print("Hola")\nhola'),
e(p,'¿Qué pasa si no le das el dato?','def f(x):\n    print(x)\nf()','La función pide algo y no lo recibe.','TypeError: le falta un dato.',op=['None','TypeError','x'],fijo='TypeError'),
e(w,'Crea la función precio que reciba n y muestre cuánto cuestan n tacos de 18 pesos.','def precio(n):\n    print(n * 18)','def precio(n): y adentro el print.','Escribes una vez y usas muchas.',prueba='precio(3)\nprecio(10)')])
lec('Devolver un resultado',[
('return devuelve un valor, para que puedas guardarlo o usarlo en otra cuenta.','def area(base, alto):\n    return base * alto\n\na = area(4, 5)\nprint(a + 1)'),
('print solo muestra. Si una función no tiene return, devuelve None.','def suma(a, b):\n    print(a + b)\n\nr = suma(2, 3)\nprint(r)')],[
e(c,'Haz que la función devuelva el total.','def total(a, b):\n    return a + b\nprint(total(4, 6))','Significa “regresar”.','El resultado sale de la función y print lo muestra.',q='def total(a, b):\n    ___ a + b\nprint(total(4, 6))',op=['print','return','give']),
e(p,'¿Qué muestra?','def f(x):\n    return x + 1\nprint(f(f(3)))','Primero f(3), y luego f de ese resultado.','f(3) es 4 y f(4) es 5.',op=['4','5','3']),
e(p,'¿Y este?','def f():\n    return 1\n    print("hola")\nprint(f())','return termina la función.','Lo que está después de return nunca se ejecuta.',op=['1\nhola','1','hola\n1']),
e(x,'Muestra None al final. Corrígelo para que muestre 16.','def cuadrado(n):\n    return n * n\nprint(cuadrado(4))','La función debe devolver, no mostrar.','Casi siempre conviene return en lugar de print.',q='def cuadrado(n):\n    n * n\nprint(cuadrado(4))'),
e(b,'Crea la función es_par, que devuelva True o False.','def es_par(n):\n    return n % 2 == 0','La comparación ya da True o False.','No hace falta un if.',prueba='print(es_par(4), es_par(7))',bl=['    return n % 2 == 0','def es_par(n):','    print(n % 2)','    return n / 2'],**N),
e(w,'Crea la función con_iva que reciba un precio y devuelva el precio más el 16 por ciento.','def con_iva(precio):\n    return precio * 1.16','Multiplica por 1.16 y usa return.','Tu función ya sirve en cualquier programa.',prueba='print(round(con_iva(100), 2), round(con_iva(50), 2))')])
lec('Datos por defecto',[
('Un dato puede traer un valor por si no lo das.','def saluda(nombre, saludo="Hola"):\n    return f"{saludo}, {nombre}"\n\nprint(saluda("Ana"))\nprint(saluda("Ana", "Adiós"))'),
('También puedes decir a cuál le das cada valor, usando su nombre.','def cuenta(tacos, precio=18, propina=0):\n    return tacos * precio + propina\n\nprint(cuenta(3))\nprint(cuenta(3, propina=10))')],[
e(p,'¿Qué muestra?','def f(a, b=10):\n    return a + b\nprint(f(5))','b no se dio, así que usa el suyo.','5 más 10.',op=['5','15','TypeError']),
e(p,'¿Y ahora?','def f(a, b=10):\n    return a + b\nprint(f(5, 1))','Ahora sí se dio b.','El valor que das le gana al que trae.',op=['6','15','16']),
e(c,'Haz que el descuento sea 0 si no se dice.','def paga(total, desc=0):\n    return total - desc\nprint(paga(100), paga(100, 20))','Un solo igual, dentro de los paréntesis.','Los que traen valor van al final.',q='def paga(total, ___):\n    return total - desc\nprint(paga(100), paga(100, 20))',op=['desc','desc=0','desc==0']),
e(x,'Falla por el orden de los datos. Corrígelo.','def rep(texto, veces=2):\n    return texto * veces\nprint(rep("ja"))','Los que traen valor van después.','Primero los obligatorios.',q='def rep(veces=2, texto):\n    return texto * veces\nprint(rep("ja"))'),
e(b,'Crea una función que redondee, con 2 decimales si no se dice otra cosa.','def red(n, d=2):\n    return round(n, d)','El valor por defecto va en la definición.','round recibe el número y los decimales.',prueba='print(red(3.14159), red(3.14159, 1))',bl=['    return round(n, d)','def red(n, d=2):','def red(n, d):','    return round(n)'],**N),
e(w,'Crea la función propina que reciba cuenta y porcentaje, que sea 10 si no se dice. Debe devolver cuánto es la propina.','def propina(cuenta, porcentaje=10):\n    return cuenta * porcentaje / 100','cuenta * porcentaje / 100.','Una función cómoda para quien la usa.',prueba='print(propina(200), propina(200, 15), propina(80, porcentaje=20))')])
lec('Funciones con listas',[
('Una función puede recibir una lista completa y devolver lo que necesites.','def promedio(l):\n    return sum(l) / len(l)\n\nprint(promedio([8, 9, 10]))\nprint(promedio([5, 7]))'),
('Las variables creadas adentro no existen afuera.','def f():\n    secreto = 5\n    return secreto\n\nprint(f())\nprint(secreto)')],[
e(p,'¿Qué muestra?','def g(l):\n    return l[-1]\nprint(g([4, 8, 6]))','El último de la lista.','La función no sabe cuántos hay, y no le importa.',op=['4','6','8']),
e(b,'Crea una función que devuelva solo los números mayores que un límite.','def filtra(l, lim):\n    r = []\n    for n in l:\n        if n > lim:\n            r.append(n)\n    return r','Lista vacía, ciclo, condición, agregar y devolver.','El return va alineado con el for, no adentro.',prueba='print(filtra([1, 5, 9], 4), filtra([2], 3))',bl=['            r.append(n)','    for n in l:','    return r','def filtra(l, lim):','        if n > lim:','    r = []','        return r'],**N),
e(x,'Solo revisa el primer número. Corrígelo.','def suma(l):\n    t = 0\n    for n in l:\n        t += n\n    return t\nprint(suma([1, 2, 3]))','return termina la función. ¿Dónde está?','Dentro del ciclo, sale en la primera vuelta.',q='def suma(l):\n    t = 0\n    for n in l:\n        t += n\n        return t\nprint(suma([1, 2, 3]))'),
e(c,'Usa la variable que recibe la función.','def mayor(datos):\n    return max(datos)\nprint(mayor([3, 9, 4]))','El nombre que está entre los paréntesis.','Así funciona con cualquier lista.',q='def mayor(datos):\n    return max(___)\nprint(mayor([3, 9, 4]))',op=['l','datos','mayor']),
e(w,'Crea la función rango que reciba una lista y devuelva el mayor menos el menor.','def rango(l):\n    return max(l) - min(l)','max(l) - min(l) con return.','Una medida de estadística hecha por ti.',prueba='print(rango([4, 10, 7]), rango([5, 5]))'),
e(w,'Crea la función cuenta que reciba una lista y devuelva un diccionario con cuántas veces sale cada elemento.','def cuenta(l):\n    c = {}\n    for x in l:\n        c[x] = c.get(x, 0) + 1\n    return c','El patrón de contar, dentro de una función.','Guárdala: la vas a usar muchas veces.',prueba='print(cuenta(["a", "b", "a"]), cuenta([1]))')])
lec('El puesto de tacos',[
('Vas a hacer el programa de un puesto de tacos. Los pedidos están en una lista de diccionarios.','pedidos = [\n    {"sabor": "pastor", "n": 3},\n    {"sabor": "asada", "n": 2},\n]\nfor p in pedidos:\n    print(p["sabor"], p["n"])'),
('Así llegan los datos en la vida real: una lista, y cada elemento es un registro. Es como una tabla de SQL.','pedidos = [\n    {"sabor": "pastor", "n": 3},\n    {"sabor": "asada", "n": 2},\n]\nprint(len(pedidos), pedidos[0]["n"])')],[
e(w,'“¿Cuántos tacos se pidieron en total?” Muéstralo.','t = 0\nfor p in pedidos:\n    t += p["n"]\nprint(t)','Recorre los pedidos y suma p["n"].','La suma de una columna.',antes='pedidos = [{"sabor": "pastor", "n": 3}, {"sabor": "asada", "n": 2}, {"sabor": "pastor", "n": 5}]',otro='pedidos = [{"sabor": "tripa", "n": 4}]'),
e(w,'“¿Cuánto dinero es?” Usa los precios.','t = 0\nfor p in pedidos:\n    t += p["n"] * precios[p["sabor"]]\nprint(t)','El precio está en precios[p["sabor"]].','Uniste dos tablas: es un JOIN hecho a mano.',antes='precios = {"pastor": 18, "asada": 22}\npedidos = [{"sabor": "pastor", "n": 3}, {"sabor": "asada", "n": 2}]',otro='precios = {"pastor": 20, "asada": 30}\npedidos = [{"sabor": "asada", "n": 1}]'),
e(x,'“¿Cuántos de cada sabor?” Cuenta pedidos en lugar de tacos. Corrígelo.','c = {}\nfor p in pedidos:\n    c[p["sabor"]] = c.get(p["sabor"], 0) + p["n"]\nprint(c)','En vez de sumar 1, suma la cantidad.','Contar filas y sumar cantidades son preguntas distintas.',antes='pedidos = [{"sabor": "pastor", "n": 3}, {"sabor": "asada", "n": 2}, {"sabor": "pastor", "n": 5}]',otro='pedidos = [{"sabor": "asada", "n": 7}]',q='c = {}\nfor p in pedidos:\n    c[p["sabor"]] = c.get(p["sabor"], 0) + 1\nprint(c)'),
e(p,'“¿Qué hace esta parte?” ¿Qué muestra?','c = {"pastor": 8, "asada": 2}\nprint(max(c, key=c.get))','Compara por el valor, pero da la llave.','El sabor más pedido.',op=['8','pastor','asada']),
e(w,'“Quiero un ticket.” Muestra cada pedido así: 3 x pastor = $54','for p in pedidos:\n    print(f"{p[\'n\']} x {p[\'sabor\']} = ${p[\'n\'] * precios[p[\'sabor\']]}")','Dentro de un texto con comillas dobles, usa comillas simples para las llaves: {p[\'n\']}.','Ya parece de verdad.',antes='precios = {"pastor": 18, "asada": 22}\npedidos = [{"sabor": "pastor", "n": 3}, {"sabor": "asada", "n": 2}]',otro='precios = {"pastor": 20}\npedidos = [{"sabor": "pastor", "n": 1}]'),
e(w,'Crea la función total que reciba pedidos y precios, y devuelva el dinero. Si compran 5 tacos o más en un pedido, ese pedido tiene 10 pesos de descuento.','def total(pedidos, precios):\n    t = 0\n    for p in pedidos:\n        t += p["n"] * precios[p["sabor"]]\n        if p["n"] >= 5:\n            t -= 10\n    return t','Suma cada pedido y, si n es 5 o más, resta 10. El return va al final.','Terminaste Python básico. Este programa ya va en tu portafolio.',prueba='print(total([{"sabor": "pastor", "n": 5}, {"sabor": "asada", "n": 2}], {"pastor": 18, "asada": 22}))\nprint(total([{"sabor": "asada", "n": 1}], {"asada": 25}))')])
L.append(dict(id='py-b-jefe',nombre='La gran erupción',intro=[],ej=[
e(w,'Muestra: Eva pagó 90 pesos, usando las variables y la cuenta dentro del texto.','print(f"{nombre} pagó {n * precio} pesos")','Un texto con f y una multiplicación entre llaves.','Textos con formato, dominados.',antes='nombre = "Eva"\nn = 5\nprecio = 18',otro='nombre = "Leo"\nn = 2\nprecio = 25'),
e(p,'¿Qué muestra?','t = 0\nfor i in range(1, 5):\n    if i % 2 == 0:\n        t += i\nprint(t)','Solo suma los pares del 1 al 4.','2 más 4.',op=['4','6','10']),
e(x,'Debería contar las ventas mayores de 100, pero siempre da 0 o 1. Corrígelo.','c = 0\nfor v in ventas:\n    if v > 100:\n        c += 1\nprint(c)','El contador no debe reiniciarse.','Lo que se acumula se crea antes del ciclo.',antes='ventas = [150, 90, 200]',otro='ventas = [101, 102, 103]',q='for v in ventas:\n    c = 0\n    if v > 100:\n        c += 1\nprint(c)'),
e(w,'Muestra Gratis si la cuenta es de 300 o más, 30 si es de 100 o más, y 50 si no.','if cuenta >= 300:\n    print("Gratis")\nelif cuenta >= 100:\n    print(30)\nelse:\n    print(50)','if, elif y else, de mayor a menor.','Decisiones claras.',antes='cuenta = 100',otro='cuenta = 20'),
e(b,'Haz una lista con los nombres en mayúsculas.','r = []\nfor n in nombres:\n    r.append(n.upper())\nprint(r)','Lista vacía, ciclo, agregar y mostrar.','Transformar una lista ya te sale solo.',antes='nombres = ["ana", "leo"]',otro='nombres = ["eva"]',bl=['    r.append(n.upper())','print(r)','for n in nombres:','r = []','    r = n.upper()'],**N),
e(c,'Cuenta cada palabra.','c = {}\nfor p in texto.split():\n    c[p] = c.get(p, 0) + 1\nprint(c)','Busca lo que lleva o, si no está, 0.','El patrón más útil de los diccionarios.',antes='texto = "sí no sí"',otro='texto = "a a a"',q='c = {}\nfor p in texto.split():\n    c[p] = ___ + 1\nprint(c)',op=['c[p]','c.get(p, 0)','p']),
e(w,'Muestra el nombre del producto más caro.','print(max(precios, key=precios.get))','max con key=precios.get, o un ciclo que recuerde el mejor.','Buscar el mejor es una pregunta de todos los días.',antes='precios = {"agua": 15, "taco": 18, "torta": 45}',otro='precios = {"café": 30, "té": 22}'),
e(w,'Crea la función promedio_alto que reciba una lista y un límite, y devuelva el promedio de los números mayores que el límite. Si no hay ninguno, que devuelva 0.','def promedio_alto(l, lim):\n    r = []\n    for n in l:\n        if n > lim:\n            r.append(n)\n    if len(r) == 0:\n        return 0\n    return sum(r) / len(r)','Filtra en una lista nueva. Antes de dividir, revisa que no esté vacía.','¡Dominas Python básico!',prueba='print(promedio_alto([4, 8, 10], 5), promedio_alto([1], 5))')]))
for l in L:
  for i,y in enumerate(l['ej']): y['id']=f"{l['id']}-{i+1}"
K='print(|(|)|"|=|:|,|+|-|*|/|[|]|.|f"|{|}|>|<|==|for|in|if|elif|else:|return|def|range(|len(|sum(|max(|min(|int(|input(|.append(|.items()|.get(|and|or|not|while|%|0|1'.split('|')
json.dump(dict(motor='py',teclas=K,lecciones=L),open('../contenido/python-basico.json','w'),ensure_ascii=False,separators=(',',':'))
