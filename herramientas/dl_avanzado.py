"""Deep learning, avanzado: 25 lecciones."""
from dl_ayuda import *
PRE[0]='dl-a-'

lec('¿A quién le hago caso?',[
T('“El gato no cruzó la calle porque estaba cansado”. ¿Quién estaba cansado? Para entender “cansado” volteas a ver “gato”. Eso es atención: cada palabra decide a cuáles mirar y cuánto.',graf=px([[.05,.7,.05,.05,.15]],'Desde “cansado”',num=1,co=['El','gato','no','cruzó','calle'])),
Y('El resultado es un promedio donde unas palabras pesan más.','import torch\npalabras = torch.tensor([[1.0, 0.0], [0.0, 1.0], [0.5, 0.5]])\npesos = torch.tensor([0.1, 0.8, 0.1])\nprint(pesos.sum())\nprint(pesos @ palabras)')],[
el('¿Qué suman los pesos de atención de una palabra?','1',['1','0','Lo que sea'],'Son porcentajes.','Reparte su atención completa.'),
nu('Valores 10, 20 y 30 con pesos 0.5, 0.5 y 0. ¿Cuál es el resultado?',15,'.5*10+.5*20','5 más 10.','Al 30 no le hizo caso.'),
py(w,'Muestra el promedio pesado: pesos @ valores.','print(pesos @ valores)','pesos @ valores','Toda la atención termina en esta cuenta.',**H1('pesos = torch.tensor([0.0, 1.0])\nvalores = torch.tensor([[1.0, 2], [5, 6]])','pesos = torch.tensor([0.5, 0.5])\nvalores = torch.tensor([[1.0, 2], [5, 6]])')),
el('¿Qué gana contra una red recurrente?','Mira cualquier palabra directo, sin importar la distancia',['Mira cualquier palabra directo, sin importar la distancia','Usa menos memoria'],'La palabra 1 y la 500.','Y todas a la vez, no una por una.'),
to('Toca la palabra a la que “cansado” le hace más caso.',1,'gato',px([[.05,.7,.05,.05,.15]],num=1,co=['El','gato','no','cruzó','calle']),'El número mayor.','Nadie le explicó gramática.'),
el('Cambias “cansado” por “ancha”. ¿A quién mirará ahora?','A “calle”',['A “calle”','A “gato”','A “no”'],'¿Quién puede ser ancha?','La atención depende del contexto.')])

lec('Pregunta, etiqueta y contenido',[
T('Cada palabra fabrica tres vectores. Pregunta (query): qué busco. Etiqueta (key): qué ofrezco. Contenido (value): qué entrego. Como en una biblioteca: comparas tu pregunta con los lomos y te llevas el libro.',tb=tb(['vector','pregunta que responde'],[['Q, query','¿qué estoy buscando?'],['K, key','¿qué anuncio?'],['V, value','¿qué doy si me eligen?']],'Q, K y V')),
Y('Parecido entre pregunta y etiqueta = producto punto. Luego softmax, y promediar contenidos.','import torch\nQ = torch.tensor([[1.0, 0.0]])\nK = torch.tensor([[4.0, 0.0], [0.0, 4.0], [1.0, 1.0]])\nV = torch.tensor([[10.0], [20.0], [30.0]])\npuntos = Q @ K.T\nprint(puntos)\npesos = torch.softmax(puntos, dim=-1)\nprint(pesos)\nprint(pesos @ V)')],[
ok('Ordena la atención.',['Comparar Q con cada K','Softmax','Promediar los V con esos pesos'],'Comparar, repartir, mezclar.','Tres pasos: el invento que cambió todo en 2017.'),
el('Q y K apuntan al mismo lado. ¿Cómo es su producto punto?','Grande',['Grande','Cero','Negativo'],'Recuerda Matemáticas.','Encontró lo que buscaba.'),
py(w,'Calcula y muestra los pesos: softmax de Q @ K.T en la última dimensión.','print(torch.softmax(Q @ K.T, dim=-1))','dim=-1','Cada fila suma 1.',**H1('Q = torch.tensor([[2.0, 0.0], [0.0, 2.0]])\nK = torch.tensor([[1.0, 0.0], [0.0, 1.0]])','Q = torch.tensor([[0.0, 0.0]])\nK = torch.tensor([[1.0, 0.0], [0.0, 1.0]])')),
nu('Frase de 6 palabras. ¿Cuántos números tiene la tabla de pesos?',36,'6*6','Cada una mira a todas.','Y con 1,000 palabras, un millón.'),
el('¿De dónde salen Q, K y V?','De la misma palabra, con tres matrices que se aprenden',['De la misma palabra, con tres matrices que se aprenden','Las escribes tú'],'Tres capas Linear.','Cuando vienen de la misma frase se llama autoatención.'),
py(b,'Las tres capas y el cálculo.','q, k, v = wq(x), wk(x), wv(x)\np = torch.softmax(q @ k.T, dim=-1)\nprint((p @ v).shape)','Primero fabrica q, k y v.','Entran 5 palabras, salen 5 palabras con contexto.',**N1('x = torch.zeros(5, 8)\nwq, wk, wv = nn.Linear(8, 4), nn.Linear(8, 4), nn.Linear(8, 4)'),bl=['print((p @ v).shape)','p = torch.softmax(q @ k.T, dim=-1)','q, k, v = wq(x), wk(x), wv(x)','p = torch.relu(q + k.T)'],lin=True)])

lec('La fórmula completa',[
T('Con vectores largos los productos salen enormes y softmax se va todo a una palabra. Se divide entre la raíz del tamaño: softmax(Q·Kᵀ / √d) · V.',graf=ba(['÷ √d','sin dividir'],[52,99],'Peso de la palabra favorita (%)')),
Y('PyTorch la trae lista.','import torch\nimport torch.nn.functional as F\ntorch.manual_seed(0)\nq, k, v = torch.randn(3, 1, 4, 16)\na = torch.softmax(q @ k.transpose(-2, -1) / 16 ** 0.5, dim=-1) @ v\nb = F.scaled_dot_product_attention(q, k, v)\nprint(a.shape, torch.allclose(a, b, atol=1e-6))')],[
nu('Vectores de 64. ¿Entre cuánto divides?',8,'64**.5','Raíz de 64.','GPT usa 64 por cabeza.'),
py(w,'Escribe atención(q, k, v) con la división y muestra atención(x, x, x).','def atención(q, k, v):\n    p = q @ k.transpose(-2, -1) / k.shape[-1] ** 0.5\n    return torch.softmax(p, dim=-1) @ v\nprint(atención(x, x, x))','q @ k.transpose(-2, -1) / k.shape[-1] ** 0.5','La función más importante de la década, en tres renglones.',**H1('x = torch.tensor([[2.0, 0.0], [0.0, 2.0]])','x = torch.tensor([[1.0, 1.0]])')),
el('¿Qué pasa con el gradiente si softmax da 0.999 a una palabra?','Casi cero: deja de aprender',['Casi cero: deja de aprender','Crece'],'Curva plana en los extremos.','Por eso la raíz: mantiene los números en la zona buena.'),
py(c,'Voltea las dos últimas dimensiones de k para un lote.','print(k.transpose(-2, -1).shape)','Palabras por dimensión.','.T no sirve con lotes.',q='print(k.transpose(___).shape)',op=['-2, -1','0, 1','0, 0'],**H1('k = torch.zeros(8, 10, 64)')),
el('Duplicas el largo del texto. ¿Cuánto crece el trabajo?','4 veces',['4 veces','2 veces','Nada'],'Todas contra todas.','Por eso cuesta tanto leer documentos larguísimos.'),
nu('Texto de 2,000 tokens. ¿Cuántos millones de parejas se comparan?',4,'2000**2/1e6','2,000 por 2,000.','Por cabeza y por capa.')])

lec('Varios lectores a la vez',[
T('Una cabeza puede fijarse en quién hace la acción; otra, en qué adjetivo va con quién; otra, en la palabra anterior. Se parten los vectores y cada cabeza trabaja su pedazo.',graf=[px([[1,0,0],[.9,.1,0],[0,.9,.1]],'Cabeza 1: la anterior',fi=['el','pan','dulce'],co=['el','pan','dulce']),px([[.6,.4,0],[0,.4,.6],[0,.9,.1]],'Cabeza 2: con quién va',fi=['el','pan','dulce'],co=['el','pan','dulce'])]),
Y('Partir en cabezas es solo cambiar la forma.','import torch\nx = torch.zeros(1, 10, 64)\nc = x.view(1, 10, 8, 8).transpose(1, 2)\nprint(c.shape)\nprint(c.transpose(1, 2).reshape(1, 10, 64).shape)')],[
nu('Vectores de 512 y 8 cabezas. ¿De cuánto es cada pedazo?',64,'512/8','Divide.','El trabajo total es casi el mismo que con una.'),
el('(1, 8, 10, 8) quiere decir...','1 frase, 8 cabezas, 10 palabras, 8 números',['1 frase, 8 cabezas, 10 palabras, 8 números','8 frases, 10 cabezas'],'Lote, cabezas, palabras, tamaño.','Cada cabeza hace su propia atención.'),
el('¿512 con 7 cabezas?','No se puede: no es exacto',['No se puede: no es exacto','Sí'],'512 ÷ 7.','Las cabezas deben dividir al tamaño.'),
py(w,'Parte x de (2, 5, 12) en 3 cabezas: view(2, 5, 3, 4) y transpose(1, 2). Muestra la forma.','print(x.view(2, 5, 3, 4).transpose(1, 2).shape)','view y luego transpose(1, 2)','Las cabezas quedan antes que las palabras.',**H1('x = torch.zeros(2, 5, 12)')),
el('¿Quién decide qué mira cada cabeza?','El entrenamiento',['El entrenamiento','El programador'],'Nadie se lo dice.','Al analizarlas aparecen patrones que sí entendemos, y muchos que no.'),
ok('Ordena la atención con varias cabezas.',['Partir en cabezas','Atención en cada una','Volver a juntar','Una capa Linear que mezcla'],'Partir, trabajar, juntar, mezclar.','Multi-head attention.')])

lec('¿En qué orden van?',[
T('La atención no sabe el orden: “perro muerde hombre” y “hombre muerde perro” le parecen lo mismo. Se le suma a cada palabra un vector que dice su lugar.',graf=li([str(i) for i in range(0,21,2)],[dict(n='lento',v=[0,.2,.39,.56,.72,.84,.93,.99,1,.97,.91]),dict(n='rápido',v=[0,.91,-.76,-.28,.99,-.54,-.54,.99,-.29,-.75,.91])],'Ondas que marcan el lugar',desde=-1)),
Y('La forma más sencilla: otra tabla, una fila por lugar.','import torch\nfrom torch import nn\ntorch.manual_seed(0)\npal, lug = nn.Embedding(10, 4), nn.Embedding(6, 4)\nfrase = torch.tensor([3, 7, 3])\nx = pal(frase) + lug(torch.arange(3))\nprint(x.shape)\nprint(torch.equal(pal(frase)[0], pal(frase)[2]), torch.equal(x[0], x[2]))')],[
el('La palabra 3 aparece dos veces. ¿Por qué x[0] y x[2] son distintos?','Están en lugares distintos',['Están en lugares distintos','El azar'],'Se sumó otra cosa a cada una.','Misma palabra, distinto lugar.'),
el('Entrenaste con 512 lugares y llega un texto de 600.','No hay fila para el 513',['No hay fila para el 513','Funciona igual'],'La tabla tiene 512 filas.','Los modelos nuevos usan rotaciones (RoPE), que aguantan más.'),
py(w,'Suma a x los vectores de lugar: lug(torch.arange(len(x))). Muestra la forma.','print((x + lug(torch.arange(len(x)))).shape)','torch.arange(len(x))','0, 1, 2... uno por palabra.',**N1('lug = nn.Embedding(50, 8)\nx = torch.zeros(7, 8)','lug = nn.Embedding(50, 8)\nx = torch.zeros(2, 8)')),
el('¿Una red recurrente necesita esto?','No: lee en orden',['No: lee en orden','Sí'],'Una palabra tras otra.','El orden venía gratis, a cambio de lentitud.'),
nu('Ventana de 1,024 lugares con vectores de 768. ¿Cuántos parámetros tiene la tabla de lugares?',786432,'1024*768','Multiplica.','Así era en GPT-2.'),
el('¿Se suma o se pega el vector de lugar?','Se suma',['Se suma','Se pega al lado'],'¿Cambió la forma en el ejemplo?','Hay espacio de sobra para las dos cosas.')])

lec('Prohibido ver el futuro',[
T('Para aprender a escribir, el modelo adivina la siguiente palabra. Si pudiera ver las que siguen, haría trampa. Una máscara tapa el futuro.',graf=px([[1,0,0,0],[.5,.5,0,0],[.2,.3,.5,0],[.1,.2,.3,.4]],'Cada fila mira solo hacia atrás',num=1,fi=['me','gusta','el','pan'],co=['me','gusta','el','pan'])),
Y('Se pone menos infinito antes del softmax, y queda en 0.','import torch\np = torch.zeros(3, 3)\nm = torch.tril(torch.ones(3, 3))\nprint(m)\np = p.masked_fill(m == 0, float("-inf"))\nprint(torch.softmax(p, dim=-1))')],[
el('¿Por qué −∞ y no 0?','Porque softmax de 0 no es 0',['Porque softmax de 0 no es 0','Por costumbre'],'e⁰ = 1.','e elevado a −∞ sí es 0.'),
el('La primera palabra solo puede mirar...','A sí misma',['A sí misma','A todas','A nadie'],'Primera fila.','Su atención es 1.'),
py(w,'Haz la máscara triangular de 4 × 4 con torch.tril y muéstrala.','print(torch.tril(torch.ones(4, 4)))','torch.tril(torch.ones(4, 4))','tri de triángulo, l de lower: abajo.',**H1('')),
el('Para clasificar opiniones, ¿tapas el futuro?','No: ya tienes el texto completo',['No: ya tienes el texto completo','Sí'],'¿Estás adivinando la siguiente?','BERT mira a los dos lados. GPT solo hacia atrás.'),
nu('Una frase de 10 tokens. ¿Cuántos ejercicios de “adivina la siguiente” salen de ahí?',9,'10-1','Con 1 adivina la 2, con 2 la 3...','Por eso internet alcanza para entrenar tanto.'),
py(b,'Atención con máscara.','p = q @ q.T\nm = torch.tril(torch.ones(3, 3))\np = p.masked_fill(m == 0, float("-inf"))\nprint(torch.softmax(p, dim=-1)[0])','Puntos, máscara, tapar, softmax.','La primera solo se ve a sí misma.',**H1('q = torch.ones(3, 2)'),bl=['print(torch.softmax(p, dim=-1)[0])','p = p.masked_fill(m == 0, float("-inf"))','m = torch.tril(torch.ones(3, 3))','p = q @ q.T'],lin=True)])

lec('El bloque',[
T('Un transformer es un mismo bloque repetido muchas veces. Atención para platicar entre palabras; una red chica para pensar cada una; atajos y normalización para que todo aguante.',tb=tb(['pieza','para qué'],[['normalizar + atención','juntar contexto'],['atajo','no perder lo anterior'],['normalizar + red','pensar cada palabra'],['atajo','igual']],'Un bloque')),
Y('Completo, en PyTorch.','import torch\nfrom torch import nn\nimport torch.nn.functional as F\nclass Bloque(nn.Module):\n    def __init__(self, d):\n        super().__init__()\n        self.n1, self.n2 = nn.LayerNorm(d), nn.LayerNorm(d)\n        self.qkv = nn.Linear(d, 3 * d)\n        self.red = nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d))\n    def forward(self, x):\n        h = self.qkv(self.n1(x))\n        d = x.shape[-1]\n        q, k, v = h[:, :, :d], h[:, :, d:2 * d], h[:, :, 2 * d:]\n        x = x + F.scaled_dot_product_attention(q, k, v, is_causal=True)\n        return x + self.red(self.n2(x))\n\nb = Bloque(16)\nprint(b(torch.zeros(2, 5, 16)).shape)\nprint(sum(p.numel() for p in b.parameters()))')],[
el('Entra (2, 5, 16). ¿Qué sale del bloque?','(2, 5, 16)',['(2, 5, 16)','(2, 16)','(2, 5, 64)'],'¿Qué exige el atajo para sumar?','Por eso se pueden apilar los que quieras.'),
el('¿En qué parte se hablan las palabras entre sí?','Solo en la atención',['Solo en la atención','En la red chica','En LayerNorm'],'La red trabaja cada palabra por separado.','Platicar y pensar, por turnos.'),
nu('La red chica crece 4 veces por dentro. Con d = 768, ¿de cuánto es la capa de en medio?',3072,'768*4','Por 4.','Ahí vive la mayoría de los parámetros.'),
el('GPT-2 chico apila 12 bloques. GPT-3, 96. ¿Cambió la receta?','No: es la misma, más grande',['No: es la misma, más grande','Por completo'],'¿Qué escala?','La receta de 2017 sigue viva.'),
ok('Ordena un transformer que escribe.',['Tokens a vectores','Sumar el lugar','Bloques, uno tras otro','Puntaje para cada palabra del vocabulario','Softmax'],'De texto a probabilidades.','Una respuesta por cada palabra posible.'),
py(c,'¿Qué activa la máscara del futuro?','print(F.scaled_dot_product_attention(x, x, x, is_causal=True)[0])','Causal: solo el pasado causa.','La primera fila no vio la segunda.',q='print(F.scaled_dot_product_attention(x, x, x, is_causal=___)[0])',op=['True','False','None'],**F1('x = torch.tensor([[1.0, 0.0], [0.0, 5.0]])'))])

G0=TN+'import torch.nn.functional as F\ntorch.manual_seed(0)\ntexto = "la casa blanca la casa roja "\nletras = sorted(set(texto))\nd = torch.tensor([letras.index(c) for c in texto])\n'
lec('Un GPT de bolsillo',[
Y('Un modelo que aprende a escribir letra por letra. Mira las 4 anteriores y adivina la que sigue.',G0+'X = torch.stack([d[i:i + 4] for i in range(len(d) - 4)])\ny = d[4:]\nred = nn.Sequential(nn.Embedding(len(letras), 6), nn.Flatten(), nn.Linear(24, 24), nn.ReLU(), nn.Linear(24, len(letras)))\no = torch.optim.Adam(red.parameters(), lr=0.02)\nfor i in range(80):\n    e = F.cross_entropy(red(X), y)\n    o.zero_grad(); e.backward(); o.step()\nt = "la c"\nfor i in range(18):\n    v = torch.tensor([[letras.index(c) for c in t[-4:]]])\n    t += letras[red(v).argmax()]\nprint(f"{e.item():.2f}", t)'),
T('ChatGPT hace exactamente esto: adivina el siguiente pedacito, lo agrega y vuelve a empezar. Lo que cambia es el tamaño: muchísimo más texto y miles de millones de parámetros.')],[
el('¿Qué hace el modelo para escribir una frase?','Adivina una pieza, la agrega y repite',['Adivina una pieza, la agrega y repite','Escribe todo de un golpe','Busca en internet'],'Mira el segundo for.','Se llama generación autorregresiva.'),
el('¿Por qué aprendió “la casa”?','Lo vio en el texto con que se entrenó',['Lo vio en el texto con que se entrenó','Sabe español'],'Solo leyó 28 letras.','Escribe parecido a lo que leyó. Nada más.'),
py(b,'Escribe letra por letra.','t = "a"\nfor i in range(5):\n    t += sigue[t[-1]]\nprint(t)','Mira la última, agrega la que sigue.','El modelo más chiquito del mundo.',**S('sigue = {"a": "b", "b": "c", "c": "a"}','sigue = {"a": "a"}'),bl=['print(t)','    t += sigue[t[-1]]','for i in range(5):','t = "a"'],lin=True),
nu('Vocabulario de 50,000 tokens. ¿Cuántas salidas tiene la última capa?',50000,'50000','Un puntaje por token posible.','Clasifica entre 50,000 clases, una vez por palabra.'),
el('El texto tiene “la casa blanca” y “la casa roja”. Tras “la casa ”, ¿qué debe decir?','Mitad “b” y mitad “r”',['Mitad “b” y mitad “r”','Siempre “b”'],'¿Qué vio?','Por eso el modelo da probabilidades, no una respuesta.'),
py(w,'Haz las ventanas: muestra torch.stack de d[i:i + 3] para i en range(len(d) - 3).','print(torch.stack([d[i:i + 3] for i in range(len(d) - 3)]))','d[i:i + 3]','Cada fila es una pregunta: ¿qué sigue?',**H1('d = torch.tensor([5, 6, 7, 8, 9])','d = torch.tensor([1, 2, 3, 4])'))])

lec('Atrevido o prudente',[
T('El modelo da probabilidades y se tira un dado. La temperatura cambia el dado: baja, casi siempre gana la favorita; alta, se atreve.',graf=ba(['pan','café','taco','nube'],[[88,45],[11,27],[1,18],[0,10]],'Temperatura 0.5 y 1.5',s=['0.5','1.5'],alto=190)),
Y('Se dividen los puntajes entre la temperatura antes del softmax.','import torch\nz = torch.tensor([3.0, 2.0, 1.0])\nfor t in [0.5, 1.0, 2.0]:\n    print(t, torch.softmax(z / t, dim=0))')],[
el('Un asistente que contesta sobre leyes. ¿Qué temperatura?','Baja',['Baja','Alta'],'¿Quieres sorpresas?','Aun así puede equivocarse: baja no quiere decir cierto.'),
el('Pides 20 nombres para una heladería.','Alta',['Alta','Baja'],'¿Quieres 20 veces el mismo?','Aquí sí queremos que se atreva.'),
py(w,'Muestra softmax de z / t.','print(torch.softmax(z / t, dim=0))','Divide antes.','Con t chica, la primera se lleva casi todo.',**H1('z = torch.tensor([2.0, 1.0, 0.0])\nt = 0.5','z = torch.tensor([2.0, 1.0, 0.0])\nt = 5.0')),
el('Temperatura casi 0.','Siempre elige la más probable',['Siempre elige la más probable','Elige al azar'],'z ÷ 0.0001...','Es lo mismo que argmax.'),
py(b,'top-k: quédate solo con las 2 mejores.','v, i = z.topk(2)\np = torch.softmax(v, dim=0)\nprint(i, p)','topk da valores y lugares.','Así nunca sale una palabra absurda.',**H1('z = torch.tensor([1.0, 3.0, 0.5, 3.0])','z = torch.tensor([9.0, 1.0, 0.0])'),bl=['print(i, p)','p = torch.softmax(v, dim=0)','v, i = z.topk(2)'],lin=True),
el('top-p = 0.9 quiere decir...','Usar las que juntas suman 90%',['Usar las que juntas suman 90%','Usar 9 palabras'],'A veces son 2, a veces 200.','Se adapta: si está seguro, pocas opciones.')])

lec('Resumir y reconstruir',[
T('Un autoencoder tiene cintura: aprieta el dato en poquitos números y trata de reconstruirlo. Para lograrlo debe encontrar lo esencial. Y no necesita etiquetas.',graf=rd([5,3,1,3,5],'La cintura',et=['dato','','resumen','','copia'])),
Y('Cuatro columnas que en el fondo son una sola idea.','import torch\nfrom torch import nn\ntorch.manual_seed(1)\nt = torch.linspace(-1, 1, 20).view(-1, 1)\nX = t @ torch.tensor([[1.0, -2.0, 0.5, 1.0]])\nred = nn.Sequential(nn.Linear(4, 1), nn.Linear(1, 4))\no = torch.optim.Adam(red.parameters(), lr=0.05)\nfor i in range(150):\n    e = ((red(X) - X) ** 2).mean()\n    o.zero_grad(); e.backward(); o.step()\nprint(f"{e.item():.4f}")')],[
el('¿Cuál es la respuesta correcta que debe dar?','El mismo dato que entró',['El mismo dato que entró','Una clase','Un número'],'¿Con qué se compara red(X)?','Se entrena solo con datos, sin etiquetas.'),
el('¿Qué método de Matemáticas hace algo parecido con rectas?','PCA',['PCA','K-means','ANOVA'],'Resumir columnas.','Sin activaciones, encuentra casi lo mismo.'),
el('Lo entrenas solo con transacciones normales. Llega un fraude. ¿Qué pasa?','Lo reconstruye mal',['Lo reconstruye mal','Lo reconstruye perfecto'],'Nunca vio algo así.','Error alto = sospechoso. Muy usado para detectar anomalías.'),
nu('Fotos de 784 números y cintura de 32. ¿Cuántas veces más chico?',24.5,'784/32','Divide.','Una firma de la foto.'),
py(w,'Marca los raros: muestra los errores por fila, ((copia - X) ** 2).mean(dim=1), y luego cuáles pasan de 1.','e = ((copia - X) ** 2).mean(dim=1)\nprint(e)\nprint(e > 1)','mean(dim=1)','El tercero huele mal.',**H1('X = torch.tensor([[1.0, 1], [2, 2], [9, 0]])\ncopia = torch.tensor([[1.0, 1], [2, 2.2], [3, 1]])','X = torch.tensor([[1.0, 1]])\ncopia = torch.tensor([[1.0, 1]])')),
el('Cintura de 784 para fotos de 784. ¿Aprende algo útil?','No: solo copia',['No: solo copia','Sí, mucho más'],'¿Qué lo obliga a resumir?','La escasez enseña.')])

lec('Un mapa para inventar',[
T('Si la cintura se ordena como un mapa sin huecos, puedes escoger un punto cualquiera y pedir la foto que va ahí. Eso es un autoencoder variacional, o VAE.',graf=di([[2,2],[2.6,2.4],[1.8,2.8],[5,5],[5.5,4.6],[4.8,5.6],[8,2.4],[7.6,2],[8.3,2.9]],'Cada zona, un tipo de cara',x=[0,10],y=[0,8])),
Y('Moverse en línea recta entre dos puntos transforma poco a poco una cosa en otra.','import torch\nseria = torch.tensor([0.0, 2.0])\nsonriente = torch.tensor([4.0, 0.0])\nfor a in torch.linspace(0, 1, 5):\n    print(seria * (1 - a) + sonriente * a)')],[
nu('Punto A = 2 y B = 10. ¿Qué valor queda a un cuarto del camino?',4,'2+.25*8','2 × 0.75 + 10 × 0.25.','Interpolar.'),
el('Un autoencoder normal deja huecos en el mapa. ¿Qué sale de un hueco?','Ruido sin sentido',['Ruido sin sentido','Una cara perfecta'],'Nadie le enseñó esa zona.','El VAE obliga a llenar el mapa parejo.'),
py(w,'Muestra el punto medio entre a y b.','print((a + b) / 2)','(a + b) / 2','La cara a medio camino.',**H1('a = torch.tensor([0.0, 4.0])\nb = torch.tensor([2.0, 0.0])','a = torch.tensor([1.0, 1.0])\nb = torch.tensor([1.0, 3.0])')),
el('“Con lentes” menos “sin lentes” da una flecha. ¿Para qué sirve?','Sumarla a otra cara le pone lentes',['Sumarla a otra cara le pone lentes','Para nada'],'Vectores con significado.','Como rey − hombre + mujer.'),
el('Las fotos de un VAE suelen salir...','Un poco borrosas',['Un poco borrosas','Más nítidas que las reales'],'Promedia posibilidades.','Por eso hoy se combina con difusión.'),
el('¿Dónde está el VAE en los generadores de imágenes actuales?','Comprime la foto para trabajar en chiquito',['Comprime la foto para trabajar en chiquito','Escribe el texto'],'Es más barato trabajar en el resumen.','Latent diffusion: el resumen se llama espacio latente.')])

lec('El falsificador y el policía',[
T('Una GAN son dos redes que compiten. El generador inventa billetes; el discriminador trata de atraparlos. Los dos mejoran hasta que nadie distingue.',tb=tb(['red','quiere'],[['generador','engañar'],['discriminador','no dejarse']],'Un juego de dos')),
Y('Cada quien con su propia pérdida, por turnos.','import torch\nfrom torch import nn\nper = nn.BCEWithLogitsLoss()\ndijo_real = torch.tensor([2.0])\ndijo_falso = torch.tensor([-1.0])\npolicía = per(dijo_real, torch.ones(1)) + per(dijo_falso, torch.zeros(1))\nfalsificador = per(dijo_falso, torch.ones(1))\nprint(f"{policía.item():.3f} {falsificador.item():.3f}")')],[
el('Para entrenar al falsificador, ¿qué etiqueta se le pone a su billete?','Real: es lo que quiere lograr',['Real: es lo que quiere lograr','Falso'],'¿Qué quiere que crea el policía?','torch.ones en el ejemplo.'),
el('El policía es perfecto desde el primer día. ¿Aprende el falsificador?','No: nunca recibe una pista',['No: nunca recibe una pista','Sí, más rápido'],'Siempre 0%.','Los dos deben ir parejos: por eso son difíciles de entrenar.'),
el('El generador descubre una cara que siempre engaña y repite esa misma.','Colapso de modos',['Colapso de modos','Éxito total'],'¿Hay variedad?','El problema famoso de las GAN.'),
el('Al final, el policía dice 50% a todo. ¿Qué significa?','Ya no distingue',['Ya no distingue','Se descompuso'],'Como echar un volado.','Ese es el empate que se busca.'),
ok('Ordena un turno.',['Inventar billetes nuevos','El policía revisa reales y falsos','Corregir al policía','Corregir al falsificador'],'Primero hay que tener algo que revisar.','Y otra vez, miles de turnos.'),
el('Un video falso de una persona real diciendo algo que no dijo.','No lo hago: engaña y daña a alguien',['No lo hago: engaña y daña a alguien','Es solo una broma'],'¿Quién lo creerá?','La técnica no trae permiso incluido.')])

lec('De la nieve a la foto',[
T('La difusión aprende a quitar ruido. Ensucias una foto poco a poco hasta que es pura nieve de televisión, y entrenas una red para dar un paso de regreso. Luego empiezas con nieve pura y das 30 pasos.',graf=[px([[0,0,1,0,0],[0,1,1,0,0],[0,0,1,0,0],[0,0,1,0,0],[0,1,1,1,0]],'Limpia'),px([[.3,.1,.8,.4,.2],[.2,.7,.6,.1,.5],[.5,.2,.9,.3,.1],[.1,.4,.7,.5,.3],[.3,.8,.6,.9,.2]],'Con ruido')]),
Y('Ensuciar es mezclar: un poco de foto y un poco de ruido.','import torch\ntorch.manual_seed(0)\nfoto = torch.tensor([1.0, 0.0, 1.0, 0.0])\nruido = torch.randn(4)\nfor a in [1.0, 0.5, 0.0]:\n    print(a, a ** 0.5 * foto + (1 - a) ** 0.5 * ruido)')],[
el('¿Qué adivina la red?','El ruido que se agregó',['El ruido que se agregó','La siguiente palabra','Si es falsa'],'¿Qué hay que quitar?','Restas el ruido que adivinó y queda un poco más limpia.'),
ok('Ordena cómo nace una imagen.',['Empezar con puro ruido','Adivinar qué parte es ruido','Quitar un poco','Repetir unas 30 veces'],'Paso a paso.','Midjourney, Stable Diffusion y otros trabajan así.'),
el('¿Cómo influye tu frase, “un ajolote astronauta”?','Guía cada paso de limpieza',['Guía cada paso de limpieza','Busca fotos en internet'],'La red ve el ruido y el texto.','Con atención cruzada: la imagen le pregunta a las palabras.'),
py(w,'Ensucia: muestra a ** 0.5 * foto + (1 - a) ** 0.5 * ruido.','print(a ** 0.5 * foto + (1 - a) ** 0.5 * ruido)','Copia la mezcla.','Con a = 0.25 la foto pesa 0.5 y el ruido 0.87: ya manda el ruido.',**H1('foto = torch.tensor([2.0, -2.0])\nruido = torch.tensor([1.0, 1.0])\na = 0.25','foto = torch.tensor([2.0, -2.0])\nruido = torch.tensor([1.0, 1.0])\na = 1.0')),
el('La misma frase da imágenes distintas. ¿Por qué?','Empieza con otro ruido',['Empieza con otro ruido','Se equivoca'],'El punto de partida.','Fija la semilla y saldrá la misma.'),
el('¿Por qué ganó a las GAN?','Es más estable y más variada',['Es más estable y más variada','Es más rápida'],'Una sola red, sin pelea.','Lo que perdió es velocidad: 30 pasos en vez de uno.')])

lec('Fotos y palabras juntas',[
T('CLIP vio 400 millones de fotos con su texto y aprendió a ponerlos en el mismo mapa. La foto de un perro cae junto a la frase “un perro”.',graf=px([[.9,.1,.0],[.1,.8,.2],[.0,.2,.9]],'Parecido entre fotos y frases',num=1,fi=['foto perro','foto taco','foto mar'],co=['perro','taco','mar'])),
Y('Cada pareja debe parecerse entre sí más que a las demás.','import torch\nimport torch.nn.functional as F\nfotos = F.normalize(torch.tensor([[2.0, 0.1], [0.2, 3.0]]), dim=1)\ntextos = F.normalize(torch.tensor([[1.0, 0.0], [0.0, 1.0]]), dim=1)\ns = fotos @ textos.T\nprint(s)\nprint(F.cross_entropy(s * 3, torch.arange(2)))')],[
el('¿Cuáles celdas de la tabla deben ser altas?','La diagonal',['La diagonal','Las esquinas','Todas'],'Foto 1 con texto 1...','Lo demás debe ser bajo: aprendizaje contrastivo.'),
el('Clasificar flores sin entrenar nada. ¿Cómo?','Comparar la foto con “una rosa”, “un cempasúchil”...',['Comparar la foto con “una rosa”, “un cempasúchil”...','No se puede'],'¿Qué texto queda más cerca?','Zero-shot: cero ejemplos.'),
py(w,'Muestra para cada foto cuál texto se parece más: argmax de fotos @ textos.T en dim 1.','print((fotos @ textos.T).argmax(dim=1))','(fotos @ textos.T).argmax(dim=1)','Un clasificador sin entrenar.',**H1('fotos = torch.tensor([[0.1, 0.9], [0.8, 0.2]])\ntextos = torch.tensor([[1.0, 0.0], [0.0, 1.0]])','fotos = torch.tensor([[0.5, 0.1]])\ntextos = torch.tensor([[1.0, 0.0], [0.0, 1.0]])')),
el('Buscar en tu galería “playa con abuelos”. ¿Cómo lo hace tu teléfono?','Compara el vector de la frase con el de cada foto',['Compara el vector de la frase con el de cada foto','Lee el nombre del archivo'],'Mismo mapa.','Todo dentro del teléfono.'),
nu('Un lote de 256 parejas. ¿Contra cuántos textos equivocados se compara cada foto?',255,'256-1','Todos menos el suyo.','Lotes grandes, mejor aprendizaje.'),
el('Aprendió de internet. ¿Qué más aprendió?','Los prejuicios de internet',['Los prejuicios de internet','Nada malo'],'¿Qué fotos salen al buscar “doctor”?','Lo verás a fondo en Ética.')])

lec('Redes para tablas',[
T('En tablas, XGBoost sigue siendo difícil de vencer. Las redes ganan cuando hay millones de filas, categorías con miles de valores, o texto y fotos mezclados con columnas.',tb=tb(['caso','empieza con'],[['5,000 filas','XGBoost'],['10 millones de filas y 50,000 productos','red con embeddings'],['tabla + foto + reseña','red']],'¿Qué uso?')),
Y('Las categorías entran por Embedding, los números directo, y se pegan con cat.','import torch\nfrom torch import nn\nclass Red(nn.Module):\n    def __init__(self):\n        super().__init__()\n        self.ciudad = nn.Embedding(32, 4)\n        self.f = nn.Sequential(nn.Linear(4 + 2, 16), nn.ReLU(), nn.Linear(16, 1))\n    def forward(self, ciudad, nums):\n        return self.f(torch.cat([self.ciudad(ciudad), nums], dim=1))\n\nprint(Red()(torch.tensor([3, 9]), torch.zeros(2, 2)).shape)')],[
el('Tabla de 3,000 clientes y 12 columnas.','XGBoost',['XGBoost','Una red de 8 capas'],'¿Cuántas filas?','No uses un camión para llevar una bolsa.'),
nu('Embedding de 8 para ciudad, de 4 para giro, y 5 columnas numéricas. ¿Cuántas entradas tiene la primera Linear?',17,'8+4+5','Suma los pedazos.','Se pegan uno al lado del otro.'),
py(w,'Pega a y b por columnas con torch.cat y muestra la forma.','print(torch.cat([a, b], dim=1).shape)','dim=1','Mismas filas, más columnas.',**H1('a = torch.zeros(10, 4)\nb = torch.zeros(10, 3)','a = torch.zeros(1, 1)\nb = torch.zeros(1, 1)')),
el('No escalaste “ingreso anual”. ¿Le importa a XGBoost? ¿Y a la red?','A XGBoost no; a la red, mucho',['A XGBoost no; a la red, mucho','A los dos','A ninguno'],'¿Quién usa gradientes sobre los datos?','Los árboles solo preguntan “¿mayor que?”.'),
el('Los embeddings de colonia que aprendió la red...','Puedes usarlos en otro modelo',['Puedes usarlos en otro modelo','Solo sirven ahí'],'Son columnas nuevas.','Dáselos a XGBoost y a veces gana todo.'),
ok('Ordena un proyecto con tabla.',['Un promedio como piso','Regresión simple','XGBoost','Una red, si hace falta'],'De barato a caro.','Se para en cuanto resuelve el problema.')])

lec('Adivinar lo que sigue',[
T('Para series, se arman ventanas: los últimos 7 días predicen el 8. Luego sirve cualquier red: Linear, convolución de una dimensión, LSTM o atención.',graf=li(['1','2','3','4','5','6','7','8'],[20,24,30,26,22,40,48,21],'Panes por día: ¿y el 9?')),
Y('Ventanas en una línea.','import torch\nv = torch.tensor([10.0, 12, 14, 16, 18, 20])\nX = torch.stack([v[i:i + 3] for i in range(len(v) - 3)])\ny = v[3:]\nprint(X)\nprint(y)')],[
nu('30 días y ventanas de 7. ¿Cuántos ejemplos salen?',23,'30-7','30 menos 7.','Pocos. Con 30 días no entrenes una red.'),
el('¿Cómo separas el examen?','Los últimos días',['Los últimos días','Al azar'],'¿Puedes estudiar con el futuro?','En orden, siempre.'),
py(w,'Arma las ventanas de 2 con torch.stack y muéstralas.','print(torch.stack([v[i:i + 2] for i in range(len(v) - 2)]))','v[i:i + 2]','La última no tiene respuesta: por eso − 2.',**H1('v = torch.tensor([1.0, 2, 3, 4, 5])','v = torch.tensor([9.0, 8, 7])')),
el('¿Contra qué comparas tu red?','“Lo mismo que hace una semana”',['“Lo mismo que hace una semana”','Contra nada'],'El piso de los pronósticos.','Muchas redes elegantes pierden contra eso.'),
el('Tienes 2,000 tiendas con 3 años cada una. ¿Una red por tienda?','Una sola para todas, con embedding de tienda',['Una sola para todas, con embedding de tienda','2,000 redes'],'¿Pueden aprender unas de otras?','Aquí es donde las redes ganan.'),
el('Vas a predecir 14 días. ¿Qué haces con la última capa?','14 salidas',['14 salidas','1 salida y ya'],'Una por día.','Y mejor aún: también un rango para cada uno.')])

lec('¿Dónde está?',[
T('Clasificar dice “hay un perro”. Detectar dice “hay un perro aquí”: cuatro números para la caja. Para saber si la caja es buena se mide cuánto se encima con la correcta: IoU.',graf=px([[0,0,0,0,0,0],[0,1,1,1,0,0],[0,1,2,2,1,0],[0,1,2,2,1,0],[0,0,1,1,1,0]],'Lo oscuro es lo encimado')),
Y('Lo que comparten entre lo que cubren juntas.','def iou(a, b):\n    x = max(0, min(a[2], b[2]) - max(a[0], b[0]))\n    y = max(0, min(a[3], b[3]) - max(a[1], b[1]))\n    junto = x * y\n    área = lambda c: (c[2] - c[0]) * (c[3] - c[1])\n    return junto / (área(a) + área(b) - junto)\n\nprint(round(iou([0, 0, 10, 10], [5, 0, 15, 10]), 2))')],[
nu('Comparten 30 y entre las dos cubren 60. ¿Cuál es el IoU?',.5,'30/60','Junto entre total.','0.5 suele ser el mínimo para contar como acierto.'),
el('Dos cajas idénticas.','IoU = 1',['IoU = 1','IoU = 0','IoU = 0.5'],'Todo se comparte.','Y si no se tocan, 0.'),
el('La red marca el mismo perro con 5 cajas casi iguales. ¿Qué haces?','Quedarme con la más segura y borrar las encimadas',['Quedarme con la más segura y borrar las encimadas','Contar 5 perros'],'IoU alto entre ellas.','Se llama supresión de no máximos, NMS.'),
py(w,'iou ya existe. Muestra cuáles cajas de l tienen iou mayor que 0.5 con r, en una lista de True y False.','print([iou(c, r) > 0.5 for c in l])','iou(c, r) > 0.5','La segunda está muy corrida.',**S('def iou(a, b):\n    x = max(0, min(a[2], b[2]) - max(a[0], b[0]))\n    y = max(0, min(a[3], b[3]) - max(a[1], b[1]))\n    j = x * y\n    return j / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - j)\nr = [0, 0, 10, 10]\nl = [[0, 0, 10, 9], [8, 8, 18, 18]]','def iou(a, b):\n    return 1.0 if a == b else 0.0\nr = [0, 0, 1, 1]\nl = [[0, 0, 1, 1]]')),
el('Contar coches en una avenida, en vivo.','YOLO, que mira la foto una sola vez',['YOLO, que mira la foto una sola vez','Clasificar cada punto'],'You Only Look Once.','Corre en un teléfono.'),
el('Etiquetar cajas a mano es lento. ¿Cuántas fotos pides al principio?','200, entreno y veo qué falla',['200, entreno y veo qué falla','50,000 de una vez'],'¿Sabes ya cuáles necesitas?','Luego etiquetas solo lo que confunde a la red.')])

lec('Pintar cada punto',[
T('Segmentar es clasificar cada punto de la foto: tumor o no, calle o banqueta. La red encoge para entender y luego agranda para pintar. Se llama U-Net por su forma.',graf=[px([[.2,.2,.3,.2],[.2,.9,.8,.2],[.3,.9,.9,.3],[.2,.2,.3,.2]],'Foto'),px([[0,0,0,0],[0,1,1,0],[0,1,1,0],[0,0,0,0]],'Máscara',num=1)]),
Y('Dice mide qué tanto se enciman dos máscaras.','import torch\ndijo = torch.tensor([[0, 1, 1], [0, 1, 0]])\nreal = torch.tensor([[0, 1, 1], [0, 0, 0]])\njunto = (dijo * real).sum()\nprint(round((2 * junto / (dijo.sum() + real.sum())).item(), 2))')],[
nu('dijo marcó 4 puntos, real tiene 6 y comparten 4. ¿Cuánto vale Dice?',.8,'2*4/(4+6)','2 × 4 entre 10.','1 sería perfecto.'),
nu('Foto de 256 × 256 con 3 clases. ¿Cuántos puntajes salen?',196608,'256*256*3','Tres por punto.','Una foto entera de respuestas.'),
el('El tumor ocupa 1% de la foto. Una red que pinta todo de “sano” acierta 99%.','Hay que medir con Dice',['Hay que medir con Dice','Es excelente'],'¿Cuánto comparte con el tumor?','Dice = 0. Otra vez la trampa de los aciertos.'),
py(w,'p tiene puntajes (clases, alto, ancho). Muestra la clase de cada punto: argmax en dim 0.','print(p.argmax(dim=0))','Desaparecen las clases.','Tu máscara.',**H1('p = torch.tensor([[[2.0, 0], [0, 0]], [[1.0, 3], [1, 5]]])','p = torch.tensor([[[1.0]], [[0.0]]])')),
el('¿Para qué son los puentes de la U-Net?','Pasar los detalles finos al otro lado',['Pasar los detalles finos al otro lado','Decoración'],'Al encoger se pierden bordes.','Atajos otra vez. Están en todas partes.'),
el('¿Quién valida la máscara de un tumor?','Una radióloga, siempre',['Una radióloga, siempre','El modelo solo'],'¿Quién responde por la persona?','La red propone; la doctora decide.')])

lec('Ver el sonido',[
T('El sonido es una lista de números: 16,000 por segundo. Se convierte en una foto: el tiempo hacia la derecha y los tonos hacia arriba. Y entonces sirve todo lo que ya sabes de fotos.',graf=px([[.1,.1,.2,.8,.9,.2],[.1,.2,.9,.7,.1,.1],[.8,.9,.3,.1,.1,.1],[.9,.4,.1,.1,.1,.6]],'Espectrograma: tonos contra tiempo',fi=['agudo','','','grave'])),
Y('La transformada de Fourier dice qué tonos hay en un pedacito.','import numpy as np\nt = np.arange(80) / 80\nonda = np.sin(2 * np.pi * 5 * t) + 0.5 * np.sin(2 * np.pi * 12 * t)\ndef fuerza(f):\n    return np.hypot((onda * np.cos(2 * np.pi * f * t)).mean(), (onda * np.sin(2 * np.pi * f * t)).mean())\nfor f in [3, 5, 8, 12]:\n    print(f, round(float(fuerza(f)), 2))')],[
nu('Audio de 3 segundos a 16,000 muestras por segundo. ¿Cuántos números son?',48000,'3*16000','Multiplica.','Por eso se resume en espectrograma.'),
el('En el ejemplo, ¿qué tonos tenía la onda?','5 y 12',['5 y 12','3 y 8','Todos'],'Donde la fuerza no es cero.','Encontró los dos ingredientes de la mezcla.'),
el('¿Qué red usas sobre un espectrograma?','Una convolucional o un transformer',['Una convolucional o un transformer','K-means'],'Es una imagen.','Whisper lo parte en pedacitos y usa atención.'),
el('Entrenaste con voces de estudio y la gente habla en la calle.','Mezclar ruido de calle al entrenar',['Mezclar ruido de calle al entrenar','Pedirles silencio'],'Aumento de datos, versión sonido.','También cambiar velocidad y tono.'),
nu('Dijo “quiero pan dulce hoy” y el modelo escribió “quiero pan duro hoy”. ¿Qué porcentaje de palabras falló?',25,'1/4*100','1 de 4.','WER: tasa de error por palabra.',u='%'),
el('Reconoce peor a personas de Yucatán.','Faltan voces de ahí en los datos',['Faltan voces de ahí en los datos','Hablan mal'],'¿Con quién aprendió?','El error es de los datos, no de la gente.')])

lec('Redes a dieta',[
T('Una red entrenada guarda cada número con 32 bits. Con 8 pesa la cuarta parte y casi no pierde. A eso se le llama cuantizar.',graf=ba(['32 bits','16 bits','8 bits','4 bits'],[28,14,7,3.5],'GB de un modelo de 7 mil millones')),
Y('Se reparten los valores en 256 escalones.','import torch\nw = torch.tensor([-1.0, -0.33, 0.1, 0.87])\npaso = w.abs().max() / 127\nchico = (w / paso).round().long()\nprint(chico)\nprint(chico * paso)')],[
nu('Un modelo pesa 12 GB en 32 bits. ¿Cuánto pesa en 8 bits?',3,'12/4','La cuarta parte.','Ya cabe en una laptop.'),
py(w,'Convierte w a escalones: (w / paso).round().long(). Muéstralos.','print((w / paso).round().long())','Divide, redondea, enteros.','Números chiquitos, cuentas rápidas.',**H1('w = torch.tensor([0.5, -0.26, 1.0])\npaso = 0.01','w = torch.tensor([0.0, 0.04])\npaso = 0.01')),
el('Destilar es...','Una red chica que aprende a imitar a una grande',['Una red chica que aprende a imitar a una grande','Borrar capas'],'Maestra y alumna.','La alumna aprende también las dudas de la maestra.'),
el('La maestra dice: perro 70%, lobo 28%, silla 2%. ¿Qué aprende de más la alumna?','Que perro y lobo se parecen',['Que perro y lobo se parecen','Nada más que “perro”'],'La etiqueta dura solo dice perro.','Las dudas también enseñan.'),
el('Podar es quitar pesos casi cero. ¿Qué haces después?','Entrenar un poco más y volver a medir',['Entrenar un poco más y volver a medir','Publicar'],'¿Se lastimó?','Muchas redes aguantan perder la mitad.'),
el('Tu app debe funcionar sin internet en un teléfono sencillo.','Modelo chico, cuantizado y dentro del teléfono',['Modelo chico, cuantizado y dentro del teléfono','El más grande en la nube'],'Sin internet.','Y de paso los datos no salen del teléfono.')])

lec('Entrenar en grande',[
T('Cuando no cabe, hay trucos: acumular gradientes de varios lotes chicos, usar números de 16 bits, o repartir el trabajo entre varias tarjetas.',tb=tb(['truco','qué ganas'],[['acumular gradientes','lotes grandes con poca memoria'],['16 bits','mitad de memoria, más rápido'],['varias tarjetas','menos tiempo']],'Cuando no cabe')),
Y('Como el gradiente se suma solo, basta con llamar step() cada 4 lotes.','import torch\nw = torch.tensor(1.0, requires_grad=True)\no = torch.optim.SGD([w], lr=0.1)\nfor i, x in enumerate([1.0, 2.0, 3.0, 4.0]):\n    (w * x / 2).backward()\n    if (i + 1) % 2 == 0:\n        o.step()\n        o.zero_grad()\n        print(i, round(w.item(), 2))')],[
nu('Cabe un lote de 8 y quieres el efecto de 64. ¿Cada cuántos lotes llamas a step()?',8,'64/8','Divide.','Y divides cada pérdida entre 8.'),
el('El código dice .to("cuda"). ¿Qué hace?','Manda los datos a la tarjeta gráfica',['Manda los datos a la tarjeta gráfica','Los borra'],'La red y los datos, en el mismo lugar.','“Expected all tensors to be on the same device”: olvidaste uno.'),
py(w,'La línea que todos ponen al inicio: muestra "cuda" si torch.cuda.is_available() y si no "cpu".','print("cuda" if torch.cuda.is_available() else "cpu")','x if condición else y','Aquí no hay tarjeta: cpu.',**H1('')),
el('Tu tarjeta está al 20% mientras entrena.','Los datos llegan muy lento',['Los datos llegan muy lento','Está perfecta'],'¿Quién la hace esperar?','DataLoader(num_workers=4) abre varios lectores.'),
el('Sin tarjeta propia, ¿dónde practicas gratis?','Google Colab o Kaggle',['Google Colab o Kaggle','En ningún lado'],'En el navegador.','Te prestan una por unas horas.'),
nu('Una tarjeta tarda 40 horas. Con 4 tarjetas al 90% de eficiencia, ¿cuántas horas? Con 1 decimal.',11.1,'round(40/(4*.9),1)','40 entre 3.6.','Nunca es exactamente 4 veces: también platican entre ellas.')])

lec('Engañar a una red',[
T('Cambias un poquito los puntos de una foto, tanto que ni lo notas, y la red dice “tostador” donde hay un gato. Son ejemplos adversarios.',graf=[px([[.5,.5,.2],[.5,.9,.2],[.2,.2,.2]],'Gato: 92%'),px([[.55,.45,.25],[.55,.85,.25],[.15,.25,.15]],'Tostador: 88%')]),
Y('Se usa el gradiente al revés: no para mejorar la red, sino para mover la foto hacia el error.','import torch\nw = torch.tensor([2.0, -1.0, 3.0])\nx = torch.tensor([0.2, 0.5, 0.1], requires_grad=True)\ny = torch.sigmoid(x @ w)\ny.backward()\nmalo = x - 0.15 * x.grad.sign()\nprint(f"{y.item():.2f} → {torch.sigmoid(malo @ w).item():.2f}")')],[
el('¿Qué se mueve en el ataque?','La foto',['La foto','Los pesos'],'La red ya está fija.','Mismo gradiente, otro objetivo.'),
el('Una calcomanía en una señal de alto y el coche la lee como “velocidad 80”.','Un riesgo real de seguridad',['Un riesgo real de seguridad','Imposible'],'Se ha demostrado.','Por eso no se confía en un solo sensor.'),
el('¿Cómo la haces más resistente?','Entrenando también con ejemplos engañosos',['Entrenando también con ejemplos engañosos','Con más capas'],'Vacuna.','Pierde un poco de aciertos y gana mucha firmeza.'),
el('Contesta 99% segura con una foto de pura estática. ¿Qué aprendes?','Su seguridad no es de fiar fuera de lo conocido',['Su seguridad no es de fiar fuera de lo conocido','Que hay algo en la estática'],'Nunca vio eso.','Hace falta un aviso de “esto no se parece a nada”.'),
py(w,'Muestra el signo de cada gradiente en g.','print(g.sign())','.sign()','Hacia dónde empujar cada punto.',**H1('g = torch.tensor([0.3, -2.0, 0.0])','g = torch.tensor([-0.1])')),
el('Encuentras cómo engañar al sistema de un banco.','Avisarles en privado',['Avisarles en privado','Publicarlo','Usarlo'],'¿Quién sale lastimado?','Divulgación responsable.')])

lec('Una red en la calle',[
T('El modelo es una parte pequeña del sistema. Falta recibir la foto, prepararla igual que en el entrenamiento, contestar rápido, guardar lo que pasó y saber cuándo ya no sirve.',tb=tb(['pieza','pregunta'],[['preparar','¿igual que al entrenar?'],['predecir','¿cuántos milisegundos?'],['dudar','¿qué hago si no está segura?'],['vigilar','¿cambiaron los datos?']],'Alrededor del modelo')),
Y('Con duda, que decida una persona.','import torch\nz = torch.tensor([[4.0, 0.5], [1.1, 1.0]])\np = torch.softmax(z, dim=1)\nfor f in p:\n    v, c = f.max(dim=0)\n    print(["buena", "rota"][c] if v > 0.8 else "que la vea una persona", f"{v:.2f}")')],[
el('En producción acierta mucho menos. Al entrenar dividías entre 255 y en la app no.','Preparan los datos distinto',['Preparan los datos distinto','La red envejeció'],'¿Le llega la misma escala?','El error número uno. Usa el mismo código en los dos lados.'),
py(w,'Muestra cuántas filas de p tienen su máximo abajo de 0.8.','print((p.max(dim=1).values < 0.8).sum())','p.max(dim=1).values','Esas van a revisión humana.',**H1('p = torch.tensor([[0.9, 0.1], [0.6, 0.4], [0.55, 0.45]])','p = torch.tensor([[1.0, 0.0]])')),
nu('Llegan 2,000 fotos al día y 6% van a revisión. ¿Cuántas revisa una persona?',120,'2000*.06','El 6%.','¿Alcanza el equipo? Ajusta el corte.'),
el('Se corrigen a mano 120 fotos al día. ¿Qué haces con ellas?','Entrenar de nuevo con esas',['Entrenar de nuevo con esas','Tirarlas'],'Son justo las difíciles.','Aprendizaje activo: el mejor dato es el que confunde.'),
el('torch.no_grad() al predecir en producción.','Ahorra memoria y tiempo',['Ahorra memoria y tiempo','No cambia nada'],'¿Vas a derivar?','Y eval(), siempre los dos.'),
ok('Ordena el lanzamiento.',['Probar con fotos reales','Predecir en silencio junto a la persona','Atender 5%','Atender todo','Vigilar cada semana'],'Poco a poco.','Lo aprendiste en Nube: modo sombra y canario.')])

lec('Leer un artículo',[
T('Cada semana sale algo que “lo cambia todo”. Un artículo se lee en tres vueltas: título, figuras y conclusión; luego el método; y solo si vale la pena, las fórmulas.',tb=tb(['pregunta','dónde'],[['¿qué problema?','resumen'],['¿contra qué comparan?','tablas'],['¿con qué datos?','experimentos'],['¿hay código?','primera página']],'Lectura rápida')),
T('Busca la tabla de ablación: quitan una pieza a la vez y miden. Ahí se ve qué pieza sirvió de verdad.',graf=ba(['completo','sin atención','sin atajos','sin dropout'],[84,71,66,83],'Aciertos (%)'))],[
to('En esa ablación, toca la pieza que menos importa.',3,'sin dropout',ba(['completo','sin atención','sin atajos','sin dropout'],[84,71,66,83],'Aciertos (%)'),'¿Al quitar cuál casi no baja?','Y la que más importa: los atajos.'),
el('“Superamos al mejor modelo por 0.1%”, con una sola corrida.','Puede ser puro azar',['Puede ser puro azar','Impresionante'],'¿Cuánto brinca con otra semilla?','Pide promedio y desviación.'),
el('Comparan su red de 2026 contra una de 2015.','Comparación tramposa',['Comparación tramposa','Correcta'],'¿Dónde están las de 2025?','Fíjate siempre contra quién compiten.'),
el('El examen del modelo salió de internet, y el modelo se entrenó con internet.','Pudo haber visto las respuestas',['Pudo haber visto las respuestas','No hay problema'],'Fuga, tamaño mundial.','Contaminación del benchmark.'),
el('¿Cuándo adoptas una idea nueva en tu trabajo?','Cuando le gana a lo mío en mis datos',['Cuando le gana a lo mío en mis datos','Cuando es tendencia'],'¿Quién paga el cambio?','Lo aburrido y probado gana casi siempre.'),
ok('Ordena cómo leer.',['Título, figuras y conclusión','Tablas de resultados','El método','Las fórmulas','Correr el código'],'De lo barato a lo caro.','Ocho de cada diez se quedan en la primera vuelta. Y está bien.')])

lec('El lector de recetas',[],[
el('Una farmacia quiere leer recetas escritas a mano. ¿Qué preguntas primero?','¿Qué pasa si se equivoca?',['¿Qué pasa si se equivoca?','¿Qué red usamos?'],'Una dosis mal leída.','El costo del error decide todo el diseño.'),
el('Hay 900 recetas etiquetadas. ¿Desde dónde empiezas?','Un modelo ya entrenado para leer texto',['Un modelo ya entrenado para leer texto','Una red desde cero'],'Transferencia.','Y consigue permiso: son datos de salud.'),
nu('El vocabulario tiene 80 caracteres y salen 30 lugares. ¿Cuántos puntajes da por receta?',2400,'80*30','Uno por carácter y lugar.','Una clasificación por cada letra.'),
py(w,'Muestra la atención de q sobre k: softmax de q @ k.T / d ** 0.5 en la última dimensión, con d = q.shape[-1].','d = q.shape[-1]\nprint(torch.softmax(q @ k.T / d ** 0.5, dim=-1))','/ d ** 0.5','La letra mira el pedazo de imagen que le toca.',**H1('q = torch.tensor([[4.0, 0, 0, 0]])\nk = torch.tensor([[2.0, 0, 0, 0], [0, 2, 0, 0]])','q = torch.tensor([[1.0]])\nk = torch.tensor([[1.0], [1.0]])')),
py(b,'Si la seguridad es menor a 0.95, que la vea una persona.','for v in seguridad.tolist():\n    if v < 0.95:\n        print("persona")\n    else:\n        print("ok")','Primero la duda.','En salud, el corte va muy alto.',**H1('seguridad = torch.tensor([0.99, 0.7])','seguridad = torch.tensor([0.5])'),bl=['        print("ok")','    else:','        print("persona")','    if v < 0.95:','for v in seguridad.tolist():'],lin=True),
el('Lee mal la letra de un solo doctor. ¿Qué haces?','Juntar más recetas suyas y volver a afinar',['Juntar más recetas suyas y volver a afinar','Ignorarlo'],'¿Quién sale perjudicado? Sus pacientes.','Mide siempre por grupo, no solo el total.'),
nu('El modelo ocupa 1.6 GB en 32 bits. ¿Cuántos GB en 8 bits?',.4,'1.6/4','La cuarta parte.','Ya corre en la computadora del mostrador.'),
ok('Ordena el lanzamiento.',['Permisos y privacidad','Afinar un modelo que ya lee','Medir por doctor y por medicina','Un mes con doble revisión','Vigilar y volver a entrenar'],'Primero las personas.','¡Completaste Deep learning! De una neurona a la atención.')])
L[-1]['id']='dl-a-jefe'
assert len(L)==25,len(L)
fin('dl-avanzado.json')
