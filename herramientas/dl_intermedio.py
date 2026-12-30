"""Deep learning, intermedio: 30 lecciones."""
from dl_ayuda import *
PRE[0]='dl-i-'
UNO=[[0,0,1,0,0],[0,1,1,0,0],[0,0,1,0,0],[0,0,1,0,0],[0,1,1,1,0]]
BOR=[[1,1,0,0],[1,1,0,0],[1,1,0,0],[1,1,0,0]]

lec('Tu propia red',[
Y('Sequential sirve para filas de capas. Para todo lo demás escribes una clase: en __init__ creas las piezas y en forward dices cómo se conectan.','import torch\nfrom torch import nn\nclass Red(nn.Module):\n    def __init__(self):\n        super().__init__()\n        self.a = nn.Linear(2, 8)\n        self.b = nn.Linear(8, 1)\n    def forward(self, x):\n        return self.b(torch.relu(self.a(x)))\n\nred = Red()\nprint(red)\nprint(red(torch.zeros(3, 2)).shape)'),
T('Se llama red(x), nunca red.forward(x). Y sin super().__init__() PyTorch no encuentra tus capas.')],[
py(b,'Arma la clase.','class Red(nn.Module):\n    def __init__(self):\n        super().__init__()\n        self.capa = nn.Linear(3, 1)\n    def forward(self, x):\n        return self.capa(x)\nprint(Red()(torch.zeros(2, 3)).shape)','Crear en __init__, usar en forward.','El molde de todas las redes que leerás.',**N1(''),bl=['print(Red()(torch.zeros(2, 3)).shape)','        return self.capa(x)','    def forward(self, x):','        self.capa = nn.Linear(3, 1)','        super().__init__()','    def __init__(self):','class Red(nn.Module):'],lin=True),
el('¿Dónde se crean las capas?','En __init__',['En __init__','En forward'],'¿Cuántas veces quieres crearlas?','En forward nacerían nuevas cada vez y nunca aprenderían.'),
py(c,'¿Cómo se llama la función que conecta las piezas?','class R(nn.Module):\n    def forward(self, x):\n        return x * 2\nprint(R()(torch.ones(2)))','Hacia adelante.','red(x) la llama por ti.',q='class R(nn.Module):\n    def ___(self, x):\n        return x * 2\nprint(R()(torch.ones(2)))',op=['forward','predict','fit'],**N1('')),
py(w,'Agrega una segunda entrada: escribe la clase Suma con forward(self, a, b) que regrese a + b, y muestra Suma()(a, b).','class Suma(nn.Module):\n    def forward(self, a, b):\n        return a + b\nprint(Suma()(a, b))','forward puede recibir lo que quieras.','Sequential no puede hacer esto.',**N1('a = torch.tensor([1.0, 2.0])\nb = torch.tensor([10.0, 20.0])','a = torch.tensor([1.0])\nb = torch.tensor([0.0])')),
el('Guardas capas en una lista normal: self.capas = [nn.Linear(2, 2)]. ¿Qué pasa?','PyTorch no las ve y no aprenden',['PyTorch no las ve y no aprenden','Funciona igual'],'¿Quién revisa dentro de una lista?','Usa nn.ModuleList.'),
nu('Red con Linear(2, 8) y Linear(8, 1). ¿Cuántos parámetros?',33,'2*8+8+8+1','24 y 9.','No importa si es clase o Sequential.')])

lec('¿Qué hay adentro?',[
Y('named_parameters te presenta cada tensor que aprende, con nombre y forma.','import torch\nfrom torch import nn\nred = nn.Sequential(nn.Linear(4, 6), nn.ReLU(), nn.Linear(6, 3))\nfor nombre, p in red.named_parameters():\n    print(nombre, tuple(p.shape), p.numel())'),
T('Es lo primero que se mira cuando algo sale mal: ¿están todas las capas?, ¿miden lo que creo?')],[
py(w,'Muestra los nombres de los parámetros de red en una lista.','print([n for n, p in red.named_parameters()])','for n, p in red.named_parameters()','El número es el lugar en la fila.',**N1('red = nn.Sequential(nn.Linear(2, 3), nn.Tanh(), nn.Linear(3, 1))','red = nn.Linear(2, 2)')),
el('0.weight mide (6, 4). ¿Cuántos datos recibe esa capa?','4',['4','6','24'],'Columnas: lo que entra.','6 neuronas, 4 pesos cada una.'),
py(w,'Congela todos los pesos: pon requires_grad en False con un for, y muestra cuántos parámetros quedan aprendiendo.','for p in red.parameters():\n    p.requires_grad = False\nprint(sum(p.numel() for p in red.parameters() if p.requires_grad))','p.requires_grad = False','Así se congela una red prestada.',**N1('red = nn.Linear(5, 5)')),
nu('10 millones de parámetros a 4 bytes. ¿Cuántos MB ocupa la red?',40,'10e6*4/1e6','40 millones de bytes.','Una red mediana cabe en tu teléfono.'),
py(p,'¿Qué muestra?','print(red[0].weight.shape)','red[0] es la primera capa.','Salidas primero, entradas después.',antes=TN+'red = nn.Sequential(nn.Linear(7, 5), nn.ReLU())',op=['torch.Size([5, 7])','torch.Size([7, 5])','torch.Size([5])']),
el('Esperabas 3 capas en la lista y salen 2. ¿Qué sospechas?','Una la guardé en una lista normal',['Una la guardé en una lista normal','Es un error de PyTorch'],'¿Recuerdas ModuleList?','Y por eso “no aprendía”.')])

lec('Con impulso',[
T('SGD da pasos en la dirección de hoy. Con impulso, o momentum, acumula velocidad como una pelota. Adam, además, ajusta el paso de cada peso por separado.',graf=li(['0','10','20','30','40','50'],[dict(n='SGD',v=[10,7,5.4,4.3,3.6,3.1]),dict(n='Adam',v=[10,4.1,1.9,1,.6,.5])],'Pérdida')),
Y('Mismo problema, mismos pasos.','import torch\nfor O in [torch.optim.SGD, torch.optim.Adam]:\n    w = torch.tensor([4.0, 4.0], requires_grad=True)\n    o = O([w], lr=0.1)\n    for i in range(60):\n        e = w[0] ** 2 + 0.01 * w[1] ** 2\n        o.zero_grad(); e.backward(); o.step()\n    print(O.__name__, w.detach())')],[
el('¿Con cuál empiezas casi siempre?','Adam con lr = 0.001',['Adam con lr = 0.001','SGD con lr = 10'],'El que perdona más.','AdamW es el favorito para modelos grandes.'),
el('En el ejemplo, SGD casi no movió el segundo peso. ¿Por qué?','Su gradiente era muy chiquito',['Su gradiente era muy chiquito','Se congeló'],'0.01 por w².','Adam mira cada peso por separado y le sube el paso.'),
py(c,'Crea el optimizador con el paso por separado.','o = torch.optim.Adam(red.parameters(), lr=0.001)\nprint(type(o).__name__)','Cuatro letras. Es el optimizador más usado.','Adaptive moment estimation.',q='o = torch.optim.___(red.parameters(), lr=0.001)\nprint(type(o).__name__)',op=['Adam','Eva','GD'],**N1('red = nn.Linear(2, 1)')),
py(w,'Crea un SGD para red con lr 0.1 y momentum 0.9, y muestra o.param_groups[0]["momentum"].','o = torch.optim.SGD(red.parameters(), lr=0.1, momentum=0.9)\nprint(o.param_groups[0]["momentum"])','momentum=0.9','0.9 es el valor clásico.',**N1('red = nn.Linear(2, 1)')),
nu('Impulso: v = 0.9·v + g. Empieza en 0 y g siempre vale 1. ¿Cuánto vale v tras 2 pasos?',1.9,'.9*1+1','Primero 1; luego 0.9 + 1.','Se acerca a 10: diez veces más rápido.'),
el('Una capa nueva y una prestada en la misma red. ¿Mismo lr?','Más chico para la prestada',['Más chico para la prestada','El mismo','Más grande para la prestada'],'¿Cuál ya sabe?','Se pasan grupos: [{"params": ..., "lr": ...}, ...].')])

lec('El tamaño del paso',[
T('La tasa de aprendizaje es la perilla más importante. Muy chica: nunca llegas. Muy grande: explotas. Busca de 10 en 10: 0.1, 0.01, 0.001.',graf=li(['1','5','10','15','20'],[dict(n='0.001',v=[2.3,1.8,1.4,1.1,.9]),dict(n='0.00001',v=[2.3,2.28,2.26,2.24,2.22]),dict(n='0.1',v=[2.3,2.9,2.4,3.1,2.8])],'Pérdida según lr')),
Y('Muchas veces conviene empezar rápido y terminar despacio. Un scheduler lo hace solo.','import torch\nw = torch.zeros(1, requires_grad=True)\no = torch.optim.SGD([w], lr=0.1)\ns = torch.optim.lr_scheduler.StepLR(o, step_size=2, gamma=0.5)\nfor epoca in range(6):\n    print(epoca, o.param_groups[0]["lr"])\n    o.step()\n    s.step()')],[
el('La pérdida baja lentísimo y en línea recta.','Subir el lr',['Subir el lr','Bajar el lr'],'Pasitos de hormiga.','Prueba 10 veces más.'),
el('La pérdida dice nan.','Bajar el lr',['Bajar el lr','Subir el lr','Más épocas'],'Explotó.','nan: no es un número. Se salió del mapa.'),
nu('lr = 0.1 y se divide entre 10 cada 30 épocas. ¿Cuál es en la época 65?',.001,'.1/10/10','Ya bajó dos veces.','0.1, 0.01, 0.001.'),
py(b,'¿Dónde va el paso del scheduler?','for epoca in range(3):\n    o.step()\n    s.step()\nprint(s.get_last_lr())','Primero el optimizador, luego el scheduler.','Una vez por época.',**H1('w = torch.zeros(1, requires_grad=True)\no = torch.optim.SGD([w], lr=1.0)\ns = torch.optim.lr_scheduler.StepLR(o, step_size=1, gamma=0.5)'),bl=['print(s.get_last_lr())','    s.step()','    o.step()','for epoca in range(3):'],lin=True),
to('Toca la curva con el lr correcto, en su último punto.',4,'la más baja',li(['1','5','10','15','20'],[2.3,1.6,1.1,.8,.6],'Pérdida'),'Hasta abajo a la derecha.','Baja rápido al principio y luego se acomoda.'),
el('Duplicas el tamaño del lote. ¿Qué suele hacerse con el lr?','Subirlo también',['Subirlo también','Nada','Ponerlo en cero'],'El gradiente es más confiable.','Una regla práctica: doble lote, doble lr.')])

lec('¿Con qué empiezo?',[
T('Los pesos iniciales importan. Demasiado grandes y los números explotan capa tras capa; demasiado chicos y se apagan. El truco: dividir entre la raíz del número de entradas.',graf=li(['1','2','3','4','5','6'],[dict(n='grandes',v=[1,3.2,10,32,60,60]),dict(n='bien',v=[1,1,1,1,1,1])],'Tamaño de los números por capa',hasta=60)),
Y('Mira cómo crecen o se apagan en 10 capas.','import torch\ntorch.manual_seed(0)\nfor escala in [1.0, 0.01, 1 / 100 ** 0.5]:\n    x = torch.randn(1, 100)\n    for i in range(10):\n        x = torch.tanh(x @ (torch.randn(100, 100) * escala))\n    print(f"{escala:.2f} → {x.std().item():.5f}")')],[
el('Con escala 0.01 la salida quedó en 0. ¿Qué aprende la red?','Nada: no llega señal',['Nada: no llega señal','Más rápido'],'¿Qué ve la última capa?','Todo se apagó en el camino.'),
el('¿PyTorch inicia bien nn.Linear?','Sí, ya trae la escala correcta',['Sí, ya trae la escala correcta','No, pone ceros'],'¿Qué viste en básico?','Solo te preocupas si creas pesos a mano.'),
nu('Capa con 64 entradas. ¿Cuánto es 1 entre la raíz de 64?',.125,'1/64**.5','La raíz es 8.','Más entradas, pesos más chicos.'),
py(w,'Pon en cero los sesgos de capa con nn.init.zeros_ y muéstralos.','nn.init.zeros_(capa.bias)\nprint(capa.bias.detach())','nn.init.zeros_(capa.bias)','El guion bajo final quiere decir: cambia el tensor mismo.',**N1('capa = nn.Linear(3, 2)','capa = nn.Linear(1, 4)')),
el('¿Los sesgos pueden empezar en cero?','Sí, los pesos ya rompen el empate',['Sí, los pesos ya rompen el empate','No, nunca'],'¿Qué necesitaba ser distinto?','Es lo normal.'),
py(p,'¿Qué hace el guion bajo?','x.fill_(7)\nprint(x)','Cambia x en su lugar.','Sin guion bajo, regresa uno nuevo.',antes=TO+'x = torch.zeros(2)',op=['tensor([7., 7.])','tensor([0., 0.])','7'])])

lec('Señales que se apagan',[
T('Al ir hacia atrás, cada sigmoide multiplica la culpa por 0.25 o menos. Con 10 capas casi no llega nada a la primera: gradiente que se desvanece.',graf=li(['10','9','8','7','6','5'],[dict(n='sigmoide',v=[1,.25,.06,.016,.004,.001]),dict(n='ReLU',v=[1,1,1,1,1,1])],'Culpa que llega a cada capa')),
Y('Lo contrario también pasa: gradientes gigantes. Se recortan con clip_grad_norm_.','import torch\nfrom torch import nn\nw = torch.tensor([3.0, 4.0], requires_grad=True)\n(100 * w).sum().backward()\nprint(w.grad)\nprint(nn.utils.clip_grad_norm_([w], max_norm=1.0))\nprint(w.grad)')],[
nu('0.25 multiplicado por sí mismo 5 veces. ¿Cuánto llega? Con 4 decimales.',.001,'round(.25**5,4)','0.25⁵.','Una milésima de la culpa original.'),
el('¿Por qué ReLU ayudó tanto?','Su pendiente es 1 cuando está encendida',['Su pendiente es 1 cuando está encendida','Es más bonita','Nunca se apaga'],'1 × 1 × 1...','La señal pasa completa.'),
el('Una neurona ReLU siempre da 0. ¿Qué le pasó?','Se murió: ya no recibe culpa',['Se murió: ya no recibe culpa','Ya aprendió'],'Pendiente 0 del lado apagado.','LeakyReLU deja pasar un poquito para que reviva.'),
py(w,'Muestra leaky_relu de x con pendiente 0.1 usando F.leaky_relu(x, 0.1).','print(F.leaky_relu(x, 0.1))','F.leaky_relu(x, 0.1)','−10 no se vuelve 0: se vuelve −1.',**F1('x = torch.tensor([-10.0, 5.0])','x = torch.tensor([-2.0, 0.0])')),
el('¿Entre cuáles pasos va el recorte?','Después de backward y antes de step',['Después de backward y antes de step','Antes de backward','Después de step'],'¿Cuándo existe el gradiente y todavía no se usa?','e.backward(), recorta, opt.step().'),
py(b,'Un paso con recorte.','opt.zero_grad()\n(50 * w ** 2).sum().backward()\nnn.utils.clip_grad_norm_([w], 1.0)\nopt.step()\nprint(w.detach())','Limpiar, atrás, recortar, corregir.','Sin recorte habría brincado a −990.',**N1('w = torch.tensor([10.0], requires_grad=True)\nopt = torch.optim.SGD([w], lr=1.0)','w = torch.tensor([-3.0], requires_grad=True)\nopt = torch.optim.SGD([w], lr=1.0)'),bl=['print(w.detach())','opt.step()','nn.utils.clip_grad_norm_([w], 1.0)','(50 * w ** 2).sum().backward()','opt.zero_grad()'],lin=True)])

lec('Escalar por dentro',[
T('Escalas los datos de entrada, pero a la capa 5 le llegan números que cambian con cada corrección. BatchNorm los vuelve a centrar en cada capa, usando el lote.',graf=[hi([-6,-4,-2,0,2,4,6,8,10,12],[0,0,1,3,8,14,9,4,1],'Antes'),hi([-3,-2,-1,0,1,2,3],[1,6,14,14,6,1],'Después de normalizar')]),
Y('Cada columna queda con promedio 0.','import torch\nfrom torch import nn\nx = torch.tensor([[1.0, 100], [2, 200], [3, 300]])\nbn = nn.BatchNorm1d(2)\ny = bn(x)\nprint(y.detach())\nprint(y.mean(0).detach().abs().round(decimals=3))')],[
el('¿Dónde se pone normalmente?','Entre la capa y su activación',['Entre la capa y su activación','Al final de todo'],'Linear, BatchNorm, ReLU.','También se ve después de la ReLU. Las dos funcionan.'),
el('Al examinar una sola foto no hay lote. ¿Qué usa?','El promedio que guardó al entrenar',['El promedio que guardó al entrenar','Marca error','Ceros'],'Por eso existe red.eval().','Olvidar eval() con BatchNorm da resultados locos.'),
py(w,'Normaliza a mano: resta la media de cada columna y divide entre su desviación con unbiased=False. Muestra el resultado.','print((x - x.mean(0)) / x.std(0, unbiased=False))','x.mean(0) y x.std(0, unbiased=False)','Lo mismo que BatchNorm antes de sus dos perillas.',**H1('x = torch.tensor([[1.0, 10], [3, 30]])','x = torch.tensor([[2.0, 4], [6, 5]])')),
el('BatchNorm mira columnas. LayerNorm mira...','Cada caso por separado',['Cada caso por separado','Todas las redes'],'No depende del lote.','Es la que usan los modelos de lenguaje.'),
py(p,'¿Cuántos números aprende BatchNorm1d(4)?','print(sum(p.numel() for p in nn.BatchNorm1d(4).parameters()))','Una escala y un desplazamiento por columna.','4 y 4.',antes=TN.rstrip(),op=['8','4','16']),
el('Lotes de 2 casos con BatchNorm. ¿Qué tal?','Mal: el promedio de 2 brinca mucho',['Mal: el promedio de 2 brinca mucho','Perfecto'],'¿Qué tan confiable es un promedio de 2?','Con lotes chicos, LayerNorm o GroupNorm.')])

lec('Apagar al azar',[
T('Dropout apaga neuronas al azar en cada paso. Así ninguna se vuelve indispensable: como un equipo donde cada día falta alguien y todos aprenden a cubrir.',graf=rd([4,6,6,2],'Un paso con dropout',ap=['1,1','1,4','2,0','2,3','2,5'])),
Y('Las que quedan se agrandan para compensar. En eval no apaga nada.','import torch\nfrom torch import nn\nd = nn.Dropout(0.5)\nx = torch.ones(8)\ny = d(x)\nprint(sorted(set(y.tolist())))\nd.eval()\nprint(d(x))')],[
el('¿Cuándo se apagan neuronas?','Solo al entrenar',['Solo al entrenar','Siempre','Solo al examinar'],'¿Examinarías a un equipo incompleto?','red.train() y red.eval().'),
nu('Dropout(0.2): apaga 20% y divide el resto entre 0.8. ¿Cuánto vale un 1 que sobrevive?',1.25,'1/.8','1 entre 0.8.','Así el promedio se mantiene en 1.'),
el('Tu red se queda corta: 60% en los dos exámenes. ¿Le agregas dropout?','No: le falta fuerza, no disciplina',['No: le falta fuerza, no disciplina','Sí'],'Dropout frena.','Es remedio para la que memoriza.'),
py(b,'Una capa con dropout.','red = nn.Sequential(\n    nn.Linear(4, 32),\n    nn.ReLU(),\n    nn.Dropout(0.3),\n    nn.Linear(32, 1))\nprint(len(red))','Después de la activación.','0.2 a 0.5 son los valores comunes.',**N1(''),bl=['print(len(red))','    nn.Linear(32, 1))','    nn.Dropout(0.3),','    nn.ReLU(),','    nn.Linear(4, 32),','red = nn.Sequential('],lin=True),
py(x,'Predice dos veces lo mismo y sale distinto. Falta una línea antes de predecir.','red.eval()\nprint(torch.equal(red(x), red(x)))','Modo examen.','Ahora sí es estable.',q='red.train()\nprint(torch.equal(red(x), red(x)))',**N1('torch.manual_seed(0)\nred = nn.Sequential(nn.Linear(2, 50), nn.Dropout(0.5), nn.Linear(50, 1))\nx = torch.ones(1, 2)')),
el('¿Lo pondrías en la última capa, la de la respuesta?','No: apagarías respuestas',['No: apagarías respuestas','Sí'],'¿Qué pasa si apagas “gato”?','Solo entre capas ocultas.')])

lec('Pesos con cobro',[
T('Un peso gigante es señal de memoria: la red apuesta todo a un detalle. Weight decay cobra por pesos grandes y los encoge un poquito en cada paso.',graf=ba(['sin cobro','con cobro'],[14.2,2.1],'Peso más grande de la red')),
Y('Sin datos que lo defiendan, el peso se va a cero.','import torch\nw = torch.tensor([10.0], requires_grad=True)\no = torch.optim.SGD([w], lr=0.1, weight_decay=0.5)\nfor i in range(3):\n    o.zero_grad()\n    (0 * w).sum().backward()\n    o.step()\n    print(w.detach())')],[
nu('w = 10, lr = 0.1, weight_decay = 0.5, gradiente 0. ¿Cuánto vale w después de un paso?',9.5,'10-.1*.5*10','Se resta 0.1 × 0.5 × 10.','5% menos en cada paso.'),
el('¿Cómo se llamaba esto en Machine learning?','Ridge, o L2',['Ridge, o L2','Boosting','PCA'],'Cobrar por pesos al cuadrado.','La misma idea con otro nombre.'),
py(c,'Agrega el cobro.','o = torch.optim.AdamW(red.parameters(), lr=0.001, weight_decay=0.01)\nprint(o.param_groups[0]["weight_decay"])','Decaimiento del peso.','AdamW lo hace bien; el Adam original, no tanto.',q='o = torch.optim.AdamW(red.parameters(), lr=0.001, ___=0.01)\nprint(o.param_groups[0]["weight_decay"])',op=['weight_decay','dropout','momentum'],**N1('red = nn.Linear(2, 1)')),
el('Subes weight_decay a 10. ¿Qué pasa?','Los pesos casi en cero: no aprende',['Los pesos casi en cero: no aprende','Aprende mejor'],'¿Cuánto puede apostar?','Empieza con 0.01.'),
py(w,'Muestra la suma de cuadrados de todos los pesos de red, con f"{...:.2f}".','print(f"{sum((p ** 2).sum() for p in red.parameters()).item():.2f}")','sum((p ** 2).sum() for p in red.parameters())','Vigílalo: si crece sin parar, está memorizando.',**N1('torch.manual_seed(0)\nred = nn.Linear(4, 4)','torch.manual_seed(1)\nred = nn.Linear(2, 2)')),
ok('Tu red memoriza. Ordena los remedios.',['Conseguir más datos','Aumentar los datos que tienes','Dropout y weight decay','Una red más chica'],'Los datos primero.','El mejor remedio casi siempre son más ejemplos.')])

lec('Guardar a la mejor',[
Y('state_dict es un diccionario con todos los pesos. Se guarda a un archivo y se carga en una red con la misma forma.','import torch\nfrom torch import nn\ntorch.manual_seed(0)\nred = nn.Linear(2, 1)\ntorch.save(red.state_dict(), "red.pt")\notra = nn.Linear(2, 1)\nprint(torch.equal(red.weight, otra.weight))\notra.load_state_dict(torch.load("red.pt"))\nprint(torch.equal(red.weight, otra.weight))'),
T('Detención temprana: guarda cada vez que el examen mejore, y para cuando lleve varias épocas sin mejorar. A esa espera se le dice paciencia.',graf=li(['1','2','3','4','5','6','7'],[1.2,.9,.7,.6,.65,.7,.72],'Examen: el mejor es la época 4'))],[
nu('Pérdidas: 0.9, 0.6, 0.7, 0.65, 0.8. Paciencia de 3. ¿En qué época paras?',5,'2+3','El mejor fue la 2.','Tres épocas sin mejorar: 3, 4 y 5.'),
py(b,'Guarda solo si mejora.','mejor = 99\nfor e in examen:\n    if e < mejor:\n        mejor = e\n        print("guardo", e)','Compara con el récord.','Al final cargas la última guardada.',**S('examen = [0.9, 0.6, 0.7, 0.5]','examen = [1.0, 2.0]'),bl=['        print("guardo", e)','        mejor = e','    if e < mejor:','for e in examen:','mejor = 99'],lin=True),
py(w,'Carga "red.pt" en otra y muestra torch.equal(red.weight, otra.weight).','otra.load_state_dict(torch.load("red.pt"))\nprint(torch.equal(red.weight, otra.weight))','load_state_dict(torch.load(...))','Gemelas.',**N1('red = nn.Linear(3, 2)\ntorch.save(red.state_dict(), "red.pt")\notra = nn.Linear(3, 2)')),
el('Cargas pesos de Linear(2, 1) en Linear(3, 1).','Error: las formas no coinciden',['Error: las formas no coinciden','Se ajusta sola'],'¿Dónde pone los que faltan?','“size mismatch for weight.”'),
el('¿Qué más guardas junto con los pesos?','La escala de los datos y los nombres de las clases',['La escala de los datos y los nombres de las clases','Nada más','La fecha'],'¿Qué necesitas para predecir mañana?','Una red sin su escalador contesta tonterías.'),
el('Descargas de un sitio desconocido un archivo de pesos .pt. ¿Riesgo?','Puede traer código escondido',['Puede traer código escondido','Ninguno'],'Es un pickle por dentro.','Prefiere el formato safetensors.')])

lec('Doctor de redes',[
T('Una red con un error rara vez truena: solo aprende mal, callada. Sigue siempre el mismo orden para encontrar el problema.',tb=tb(['síntoma','sospecha'],[['pérdida plana','lr chico, falta step()'],['nan','lr grande, log de 0'],['baja y sube','lr grande'],['perfecta en un día','la respuesta se coló en X'],['examen salvaje','falta eval()']],'Síntomas')),
Y('La prueba de oro: que memorice 4 casos. Si no puede, el error está en el código.','import torch\nfrom torch import nn\ntorch.manual_seed(0)\nX, y = torch.randn(4, 5), torch.tensor([0, 1, 1, 0])\nred = nn.Sequential(nn.Linear(5, 16), nn.ReLU(), nn.Linear(16, 2))\no = torch.optim.Adam(red.parameters(), lr=0.02)\nfor i in range(80):\n    e = nn.CrossEntropyLoss()(red(X), y)\n    o.zero_grad(); e.backward(); o.step()\nprint(f"{e.item():.3f}", (red(X).argmax(1) == y).all())')],[
el('10 clases y la red no sabe nada. ¿Cerca de cuánto empieza la pérdida?','2.3, el logaritmo de 10',['2.3, el logaritmo de 10','0','30'],'−log(1/10).','Si empieza en 30, algo está mal desde el inicio.'),
py(x,'La pérdida no baja. Falta el paso que mueve los pesos.','for i in range(200):\n    e = ((red(X) - 5) ** 2).mean()\n    o.zero_grad()\n    e.backward()\n    o.step()\nprint(f"{e.item():.2f}")','¿Quién corrige?','Predecir, medir, limpiar, atrás... corregir.',q='for i in range(200):\n    e = ((red(X) - 5) ** 2).mean()\n    o.zero_grad()\n    e.backward()\nprint(f"{e.item():.2f}")',**N1('torch.manual_seed(0)\nX = torch.ones(2, 1)\nred = nn.Linear(1, 1)\no = torch.optim.SGD(red.parameters(), lr=0.1)')),
el('99.9% en la primera época de un problema difícil.','La respuesta se coló en los datos',['La respuesta se coló en los datos','Soy un genio'],'Demasiado bueno...','Fuga de datos. Desconfía siempre.'),
py(w,'¿Hay nan en e? Muestra torch.isnan(e).any().','print(torch.isnan(e).any())','torch.isnan(e)','Ponlo en tu ciclo y para de inmediato.',**H1('e = torch.tensor([0.5, float("nan")])','e = torch.tensor([0.5, 1.0])')),
el('p sale (32, 1) y y es (32,). MSELoss no truena. ¿Qué pasó?','Las estiró a (32, 32) y mide mal',['Las estiró a (32, 32) y mide mal','Todo bien'],'¿Qué hace el broadcasting?','El error callado más famoso. Iguala las formas.'),
ok('Ordena la revisión.',['Mirar 5 ejemplos con sus etiquetas','Revisar formas','Memorizar un lote','Entrenar con todo'],'De lo más barato a lo más caro.','20 minutos aquí ahorran dos días.')])

lec('Una foto es un tensor',[
T('PyTorch guarda las fotos como (canales, alto, ancho). Un lote agrega una medida al principio: (lote, canales, alto, ancho).',graf=px(UNO,'Un canal, 5 por 5',num=1)),
Y('Los puntos van de 0 a 255. Se dividen entre 255 para que queden de 0 a 1.','import torch\nfoto = torch.tensor([[0, 128, 255], [255, 128, 0]])\nx = foto.float() / 255\nprint(x)\nprint(x.unsqueeze(0).unsqueeze(0).shape)')],[
el('Un lote de 16 fotos a color de 64 × 64.','(16, 3, 64, 64)',['(16, 3, 64, 64)','(64, 64, 3, 16)','(16, 64, 64)'],'Lote, canales, alto, ancho.','Memorízalo: L, C, A, A.'),
py(w,'La foto viene (alto, ancho, canales). Pásala a (canales, alto, ancho) con permute y muestra su forma.','print(foto.permute(2, 0, 1).shape)','permute(2, 0, 1)','Los archivos vienen en un orden y PyTorch quiere otro.',**H1('foto = torch.zeros(32, 48, 3)','foto = torch.zeros(5, 6, 1)')),
nu('Foto de 200 × 200 a color con una capa Linear de 100 neuronas. ¿Cuántos millones de pesos son?',12,'200*200*3*100/1e6','120,000 datos por 100.','Demasiados. Por eso existen las convoluciones.'),
el('Mueves al gato 10 puntos a la derecha. Para una red Linear...','Es una foto totalmente distinta',['Es una foto totalmente distinta','Es lo mismo'],'Cada peso mira un lugar fijo.','No entiende que un gato es un gato en cualquier lugar.'),
py(w,'Divide foto entre 255 y muestra el máximo.','print((foto / 255).max())','(foto / 255).max()','De 0 a 1, la escala que les gusta a las redes.',**H1('foto = torch.tensor([[0.0, 51.0], [255.0, 102.0]])','foto = torch.tensor([[51.0]])')),
to('Toca el punto encendido de la primera fila.',2,'fila 1, columna 3',px(UNO,num=1),'El 1 de arriba.','La punta del número uno.')])

lec('La lupa que camina',[
T('Una convolución es una lupa chiquita que recorre la foto. En cada parada multiplica lo que ve por sus pesos y suma. Los mismos pesos en todos lados.',graf=px(UNO,'La lupa de 3 por 3 en su primera parada',num=1,mar=[0,0,3,3])),
Y('A mano: 3 filas por 3 columnas de paradas.','import torch\nfoto = torch.tensor([[0.0, 0, 1, 0, 0], [0, 1, 1, 0, 0], [0, 0, 1, 0, 0], [0, 0, 1, 0, 0], [0, 1, 1, 1, 0]])\nf = torch.tensor([[0.0, 1, 0], [0, 1, 0], [0, 1, 0]])\nsale = torch.zeros(3, 3)\nfor i in range(3):\n    for j in range(3):\n        sale[i, j] = (foto[i:i+3, j:j+3] * f).sum()\nprint(sale)')],[
el('El filtro del ejemplo es una rayita vertical. ¿Dónde dio más alto?','Donde hay una raya vertical',['Donde hay una raya vertical','En las esquinas','En todos lados igual'],'Mira la columna de en medio.','Un filtro es un detector: responde fuerte cuando ve lo suyo.'),
nu('Un filtro de 3 × 3 con un canal. ¿Cuántos pesos aprende, con su sesgo?',10,'9+1','9 y uno.','Diez números para toda la foto, sin importar su tamaño.'),
mo('Lleva la lupa a la parada donde la raya vertical queda justo al centro.','k',[0,2,1,0],[['=k','columna','',0],['=[1,3,0][k]','suma','',0]],['=[1,3,0][k]',2.9,3.1],'1',px(UNO,num=1,mar=[1,'k',3,3],k=0),'La columna 3 debe quedar en medio.','Suma 3: ¡la encontró!',ctl='Mover la lupa'),
py(w,'Calcula una sola parada: multiplica pedazo por f, suma y muestra.','print((pedazo * f).sum())','(pedazo * f).sum()','Es una neurona que solo mira un pedacito.',**H1('pedazo = torch.tensor([[1.0, 0], [1, 0]])\nf = torch.tensor([[1.0, -1], [1, -1]])','pedazo = torch.tensor([[1.0, 1], [1, 1]])\nf = torch.tensor([[1.0, -1], [1, -1]])')),
nu('Foto de 28 × 28 y filtro de 3 × 3. ¿De qué lado sale el resultado?',26,'28-3+1','28 − 3 + 1.','Se pierde un marquito.'),
el('Mueves al gato 10 puntos. La salida de la convolución...','También se mueve 10 puntos',['También se mueve 10 puntos','Cambia por completo'],'La lupa recorre todo.','Un detector de orejas sirve en cualquier esquina.')])

lec('Bordes',[
T('Este filtro resta lo de la derecha a lo de la izquierda. Donde todo es parejo da 0. Donde cambia, brinca.',graf=[px(BOR,'Foto: claro y oscuro',num=1),px([[1,0,-1]]*3,'Filtro de borde',num=1)]),
Y('Con PyTorch, sin escribir ciclos.','import torch\nimport torch.nn.functional as F\nfoto = torch.tensor([[1.0, 1, 0, 0]] * 4).view(1, 1, 4, 4)\nf = torch.tensor([[1.0, 0, -1]] * 3).view(1, 1, 3, 3)\nprint(F.conv2d(foto, f))')],[
nu('Pedazo de puros unos con el filtro [1, 0, −1] en cada fila. ¿Cuánto da?',0,'3-3','3 menos 3.','Zona lisa: no hay borde.'),
el('¿Quién diseña los filtros en una red moderna?','Los aprende sola',['Los aprende sola','Un fotógrafo','Tú, a mano'],'Son pesos.','Y siempre redescubre los bordes. Tu ojo también empieza por ahí.'),
el('Giras ese filtro 90 grados. ¿Qué detecta?','Bordes horizontales',['Bordes horizontales','Colores','Nada'],'Ahora resta abajo de arriba.','Con varios ángulos arma cualquier contorno.'),
py(w,'Aplica el filtro f a foto con F.conv2d y muestra el resultado.','print(F.conv2d(foto, f))','F.conv2d(foto, f)','3 donde brinca.',**F1('foto = torch.tensor([[0.0, 0, 1]] * 3).view(1, 1, 3, 3)\nf = torch.tensor([[-1.0, 0, 1]] * 3).view(1, 1, 3, 3)','foto = torch.ones(1, 1, 3, 3)\nf = torch.tensor([[-1.0, 0, 1]] * 3).view(1, 1, 3, 3)')),
el('Un filtro con puros 1/9. ¿Qué hace?','Desenfoca: promedia vecinos',['Desenfoca: promedia vecinos','Detecta caras','Oscurece todo'],'Suma nueve y divide entre nueve.','El efecto borroso de tu cámara.'),
to('Toca la celda de la foto donde empieza lo oscuro, en la primera fila.',2,'columna 3',px(BOR,num=1),'El primer 0.','Ahí responde el filtro.')])

lec('nn.Conv2d',[
Y('Conv2d(canales que entran, filtros, tamaño). Cada filtro produce un mapa: “aquí vi lo mío”.','import torch\nfrom torch import nn\nc = nn.Conv2d(3, 16, kernel_size=3)\nx = torch.zeros(8, 3, 32, 32)\nprint(c)\nprint(c(x).shape)\nprint(c.weight.shape)'),
T('Canales que entran: 3 si es color, 1 si es gris, o los filtros de la capa anterior. Cada filtro ve todos los canales a la vez.')],[
el('Fotos en gris y quieres 8 filtros de 5 × 5.','nn.Conv2d(1, 8, 5)',['nn.Conv2d(1, 8, 5)','nn.Conv2d(8, 1, 5)','nn.Conv2d(5, 8, 1)'],'Entran, salen, tamaño.','Un canal entra; ocho mapas salen.'),
nu('nn.Conv2d(3, 16, 3). ¿Cuántos parámetros?',448,'3*3*3*16+16','(27 + 1) por 16.','Contra los 12 millones de la capa Linear.'),
py(w,'Crea una Conv2d de 1 canal a 4 filtros de 3 × 3 y muestra la forma de aplicarla a x.','print(nn.Conv2d(1, 4, 3)(x).shape)','nn.Conv2d(1, 4, 3)(x)','4 mapas de 26 × 26.',**N1('x = torch.zeros(1, 1, 28, 28)','x = torch.zeros(2, 1, 10, 10)')),
py(x,'“expected input to have 3 channels, but got 1”. Corrige la capa.','c = nn.Conv2d(1, 6, 3)\nprint(c(x).shape)','La foto tiene un canal.','El primer número es lo que entra.',q='c = nn.Conv2d(3, 6, 3)\nprint(c(x).shape)',**N1('x = torch.zeros(1, 1, 8, 8)')),
el('La segunda capa va después de Conv2d(3, 16, 3).','nn.Conv2d(16, 32, 3)',['nn.Conv2d(16, 32, 3)','nn.Conv2d(3, 32, 3)'],'Dominó otra vez.','16 mapas salen, 16 entran.'),
el('Los filtros de la segunda capa miran...','Combinaciones de lo que vio la primera',['Combinaciones de lo que vio la primera','La foto original'],'¿Qué reciben?','Bordes → esquinas → ojos → caras.')])

lec('Cuentas de medidas',[
T('Relleno (padding) agrega un marco de ceros para no encoger. Zancada (stride) avanza de más de uno para reducir.',tb=tb(['28 × 28 con filtro 3','sale'],[['normal','26'],['padding=1','28'],['stride=2, padding=1','14'],['stride=2','13']],'¿Cuánto mide?')),
T('La fórmula: (lado + 2 · relleno − filtro) ÷ zancada, hacia abajo, más 1.')],[
nu('Lado 32, filtro 5, sin relleno, zancada 1.',28,'32-5+1','32 − 5 + 1.','Se pierden dos por lado.'),
nu('Lado 32, filtro 3, relleno 1, zancada 2.',16,'(32+2-3)//2+1','31 entre 2, hacia abajo, más 1.','Justo la mitad.'),
el('Filtro de 5 × 5. ¿Qué relleno mantiene la medida?','2',['2','1','5'],'Dos de cada lado.','Regla: (filtro − 1) ÷ 2.'),
py(w,'Conv de 1 a 1 con filtro 3, stride=2 y padding=1. Muestra la forma de aplicarla a x.','print(nn.Conv2d(1, 1, 3, stride=2, padding=1)(x).shape)','stride=2, padding=1','Mitad de ancho y mitad de alto.',**N1('x = torch.zeros(1, 1, 64, 64)','x = torch.zeros(1, 1, 7, 9)')),
el('Encoges a la mitad la foto. ¿Qué se hace con los filtros?','Se duplican',['Se duplican','Se quitan'],'Menos espacio, más ideas.','32×32×16 → 16×16×32: el patrón clásico.'),
py(w,'Escribe lado(n, f, p, s) con la fórmula: (n + 2 * p - f) // s + 1. Muestra lado(28, 3, 0, 1) y lado(28, 3, 1, 2).','def lado(n, f, p, s):\n    return (n + 2 * p - f) // s + 1\nprint(lado(28, 3, 0, 1), lado(28, 3, 1, 2))','// divide hacia abajo.','Tu calculadora de capas.')])

lec('Quedarse con lo fuerte',[
T('MaxPool divide el mapa en cuadritos y se queda con el mayor de cada uno. Reduce a la mitad y perdona que las cosas se muevan un poquito.',graf=[px([[1,3,2,0],[4,2,1,1],[0,1,5,2],[2,0,3,1]],'Antes',num=1),px([[4,2],[2,5]],'Después de MaxPool 2 × 2',num=1)]),
Y('No aprende nada: solo escoge.','import torch\nfrom torch import nn\nx = torch.tensor([[1.0, 3, 2, 0], [4, 2, 1, 1], [0, 1, 5, 2], [2, 0, 3, 1]]).view(1, 1, 4, 4)\nprint(nn.MaxPool2d(2)(x))\nprint(sum(p.numel() for p in nn.MaxPool2d(2).parameters()))')],[
nu('Un cuadrito tiene 7, 2, 9 y 4. ¿Qué deja MaxPool?',9,'9','El mayor.','“Sí, por aquí vi una oreja.”'),
nu('Mapas de 24 × 24 pasan por MaxPool2d(2) dos veces. ¿De qué lado quedan?',6,'24/2/2','24, 12...','Cada uno parte a la mitad.'),
py(w,'Aplica nn.MaxPool2d(2) a x y muestra el resultado.','print(nn.MaxPool2d(2)(x))','nn.MaxPool2d(2)(x)','De 4 números, uno.',**N1('x = torch.tensor([[[[1.0, 8], [3, 2]]]])','x = torch.arange(16.0).view(1, 1, 4, 4)')),
el('¿En qué se parece a resumir una junta?','Se queda con lo importante de cada parte',['Se queda con lo importante de cada parte','Repite todo'],'Uno por cuadrito.','Y olvida dónde estaba exactamente. A veces importa.'),
el('nn.AdaptiveAvgPool2d(1) deja cada mapa en un solo número. ¿Para qué?','Aceptar fotos de cualquier tamaño',['Aceptar fotos de cualquier tamaño','Aprender más'],'32 mapas → 32 números, siempre.','Así terminan casi todas las redes modernas.'),
py(p,'¿Qué muestra?','print(nn.MaxPool2d(2)(x).shape)','Solo cambian alto y ancho.','El lote y los canales, intactos.',antes=TN+'x = torch.zeros(4, 16, 20, 20)',op=['torch.Size([4, 16, 10, 10])','torch.Size([4, 8, 10, 10])','torch.Size([2, 16, 20, 20])'])])

lec('Una red que ve',[
T('El patrón de siempre: convolución, ReLU, pool; otra vez; y al final aplanar y decidir.',tb=tb(['pieza','sale'],[['foto','1 × 28 × 28'],['Conv + ReLU + Pool','8 × 14 × 14'],['Conv + ReLU + Pool','16 × 7 × 7'],['aplanar','784'],['Linear','10']],'Camino de una foto')),
Y('Se lee de arriba a abajo.','import torch\nfrom torch import nn\nred = nn.Sequential(\n    nn.Conv2d(1, 8, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),\n    nn.Conv2d(8, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),\n    nn.Flatten(),\n    nn.Linear(16 * 7 * 7, 10))\nprint(red(torch.zeros(2, 1, 28, 28)).shape)\nprint(sum(p.numel() for p in red.parameters()))')],[
ok('Ordena.',['Conv2d','ReLU','MaxPool2d','Flatten','Linear'],'Ver, activar, encoger, aplanar, decidir.','Una CNN: red convolucional.'),
nu('Quedan 32 mapas de 4 × 4. ¿Cuántos datos recibe la capa Linear?',512,'32*4*4','32 × 16.','El número que todos calculan mal la primera vez.'),
py(x,'La capa final no embona. Corrígela.','red = nn.Sequential(nn.Conv2d(1, 4, 3), nn.Flatten(), nn.Linear(4 * 6 * 6, 2))\nprint(red(torch.zeros(1, 1, 8, 8)).shape)','8 − 3 + 1 = 6.','Un truco: imprime la forma después de Flatten.',q='red = nn.Sequential(nn.Conv2d(1, 4, 3), nn.Flatten(), nn.Linear(4 * 8 * 8, 2))\nprint(red(torch.zeros(1, 1, 8, 8)).shape)',**N1('')),
py(b,'Arma la parte que ve.','ojo = nn.Sequential(\n    nn.Conv2d(3, 8, 3, padding=1),\n    nn.ReLU(),\n    nn.MaxPool2d(2),\n    nn.Flatten())\nprint(ojo(torch.zeros(1, 3, 8, 8)).shape)','Conv, ReLU, pool, aplanar.','8 × 4 × 4 = 128.',**N1(''),bl=['print(ojo(torch.zeros(1, 3, 8, 8)).shape)','    nn.Flatten())','    nn.MaxPool2d(2),','    nn.ReLU(),','    nn.Conv2d(3, 8, 3, padding=1),','ojo = nn.Sequential('],lin=True),
el('¿Dónde está la mayoría de los parámetros de esa red?','En la capa Linear del final',['En la capa Linear del final','En las convoluciones'],'784 × 10 contra 80.','Por eso las modernas usan AdaptiveAvgPool.'),
el('¿Por qué Flatten no aplana el lote?','Empieza en la dimensión 1',['Empieza en la dimensión 1','Sí lo aplana'],'(2, 16, 7, 7) → (2, 784).','Cada foto conserva su fila.')])

RA=TN+'torch.manual_seed(0)\nX = torch.zeros(12, 1, 5, 5)\nfor i in range(5):\n    X[i, 0, :, i] = 1\n    X[i + 5, 0, i, :] = 1\nX[10, 0, :, 2] = 0.8\nX[11, 0, 2, :] = 0.8\ny = torch.tensor([0] * 5 + [1] * 5 + [0, 1])\n'
lec('Entrenarla',[
Y('Doce fotos de 5 × 5 con una raya: ¿parada o acostada? El ciclo es idéntico al de siempre.',RA+'red = nn.Sequential(nn.Conv2d(1, 4, 3), nn.ReLU(), nn.AdaptiveAvgPool2d(1), nn.Flatten(), nn.Linear(4, 2))\no = torch.optim.Adam(red.parameters(), lr=0.05)\nfor i in range(120):\n    e = nn.CrossEntropyLoss()(red(X), y)\n    o.zero_grad(); e.backward(); o.step()\nprint(f"{e.item():.2f}", (red(X).argmax(1) == y).float().mean())'),
T('Lo que cambia es la red, no el ciclo. Predecir, medir, limpiar, atrás, corregir.',graf=[px([[0,1,0,0,0]]*5,'Parada: clase 0'),px([[0]*5,[0]*5,[0]*5,[1]*5,[0]*5],'Acostada: clase 1')])],[
el('¿Qué renglón del ciclo cambió por ser fotos?','Ninguno',['Ninguno','backward','step'],'Compara con el de básico.','Por eso valía la pena aprendérselo.'),
el('¿Cuántos filtros necesitaría como mínimo una persona para resolverlo?','Dos: uno parado y uno acostado',['Dos: uno parado y uno acostado','Cien'],'¿Qué hay que distinguir?','Le dimos 4 para que tuviera de dónde escoger.'),
py(w,'Muestra cuántas fotos hay de cada clase con y.bincount().','print(y.bincount())','y.bincount()','Parejitas: 6 y 6.',antes=RA.rstrip()),
py(w,'Mira qué predice sin entrenar: muestra la forma de red(X).','print(red(X).shape)','red(X).shape','12 fotos, 2 puntajes.',antes=RA+'red = nn.Sequential(nn.Conv2d(1, 4, 3), nn.ReLU(), nn.Flatten(), nn.Linear(36, 2))'),
el('Le das una raya diagonal. ¿Qué contesta?','Una de las dos, aunque no tenga sentido',['Una de las dos, aunque no tenga sentido','“No sé”'],'¿Cuántas salidas tiene?','Una red nunca dice “no sé”, a menos que se lo enseñes.'),
nu('12 fotos, y falla 3. ¿Qué porcentaje acierta?',75,'9/12*100','9 de 12.','Con tan pocas, cada foto pesa 8 puntos.',u='%')])

lec('Más fotos gratis',[
T('Un gato volteado sigue siendo gato. Girar, recortar, cambiar la luz: con cada truco la red ve ejemplos nuevos sin que tomes más fotos. Se llama aumento de datos.',graf=[px(UNO,'Original'),px([r[::-1] for r in UNO],'Volteada')]),
Y('flip voltea una dimensión. En la práctica lo hace torchvision.transforms, al azar, en cada época.','import torch\nfoto = torch.tensor([[1, 2, 3], [4, 5, 6]])\nprint(foto.flip(1))\nprint(foto.flip(0))')],[
el('Clasificas radiografías. ¿Volteas de lado?','No: el corazón cambiaría de lado',['No: el corazón cambiaría de lado','Sí, siempre'],'¿Sigue siendo verdad la etiqueta?','La regla: ¿una persona le pondría la misma etiqueta?'),
el('Lees números escritos a mano. ¿Giras 180 grados?','No: el 6 se vuelve 9',['No: el 6 se vuelve 9','Sí'],'Piensa en el 6.','Unos 10 grados, sí.'),
py(w,'Voltea la foto de izquierda a derecha y muéstrala. Las columnas son la última dimensión.','print(foto.flip(-1))','flip(-1)','Un espejo.',**H1('foto = torch.tensor([[1, 0, 0], [1, 1, 0]])','foto = torch.tensor([[7, 8]])')),
el('¿Aumentas también las fotos del examen?','No: el examen debe ser como la vida real',['No: el examen debe ser como la vida real','Sí'],'¿Qué quieres medir?','Solo se escalan igual.'),
py(w,'Sube la luz: suma 0.2 y recorta entre 0 y 1 con clamp(0, 1). Muestra el resultado.','print((foto + 0.2).clamp(0, 1))','.clamp(0, 1)','Más clara, sin salirse de la escala.',**H1('foto = torch.tensor([0.0, 0.5, 0.9])','foto = torch.tensor([1.0, 0.1])')),
el('500 fotos y cada época las tuerce distinto. En 20 épocas la red vio...','10,000 versiones',['10,000 versiones','500'],'500 × 20.','No es lo mismo que 10,000 fotos reales, pero ayuda mucho.')])

lec('Pedir prestado',[
T('Alguien ya entrenó una red con millones de fotos y la regala. Sus primeras capas ya saben ver bordes, texturas y formas. Solo cambias la última capa y la entrenas con tus 300 fotos.',graf=rd([4,5,5,2],'Lo prestado y lo nuevo',et=['foto','prestado','prestado','nuevo'],on=3)),
Y('Congela el cuerpo y cambia la cabeza.','import torch\nfrom torch import nn\ncuerpo = nn.Sequential(nn.Linear(10, 64), nn.ReLU(), nn.Linear(64, 32), nn.ReLU())\nfor p in cuerpo.parameters():\n    p.requires_grad = False\nred = nn.Sequential(cuerpo, nn.Linear(32, 3))\nprint("total", sum(p.numel() for p in red.parameters()))\nprint("aprende", sum(p.numel() for p in red.parameters() if p.requires_grad))')],[
el('Tienes 300 fotos de chiles. ¿Qué haces?','Tomar una red ya entrenada y cambiar el final',['Tomar una red ya entrenada y cambiar el final','Entrenar una desde cero'],'¿Cuántas fotos vio la prestada?','Transferencia: así trabaja casi todo el mundo.'),
nu('El cuerpo da 512 números y tienes 5 clases. ¿Cuántos parámetros tiene la cabeza nueva?',2565,'512*5+5','512 × 5 + 5.','En vez de 11 millones.'),
py(b,'Congela y agrega la cabeza.','for p in cuerpo.parameters():\n    p.requires_grad = False\nred = nn.Sequential(cuerpo, nn.Linear(8, 2))\nprint(sum(p.numel() for p in red.parameters() if p.requires_grad))','Primero congela.','Solo aprenden 18 números.',**N1('cuerpo = nn.Linear(4, 8)'),bl=['print(sum(p.numel() for p in red.parameters() if p.requires_grad))','red = nn.Sequential(cuerpo, nn.Linear(8, 2))','    p.requires_grad = False','for p in cuerpo.parameters():'],lin=True),
el('Ya entrenó la cabeza. ¿Siguiente paso para mejorar?','Descongelar el final del cuerpo con lr muy chico',['Descongelar el final del cuerpo con lr muy chico','Borrar todo'],'Afinar sin romper.','Se llama fine-tuning.'),
el('La prestada vio fotos de internet y las tuyas son de microscopio.','Ayuda, pero menos',['Ayuda, pero menos','No sirve de nada','Igual de bien'],'¿Los bordes son bordes?','Las primeras capas sirven casi siempre; las últimas, no.'),
el('¿Qué revisas antes de usar un modelo ajeno en un negocio?','Su licencia y con qué datos se entrenó',['Su licencia y con qué datos se entrenó','El nombre'],'¿Puedes venderlo?','Gratis no siempre quiere decir “para todo”.')])

lec('Un atajo para la señal',[
T('En 2015 las redes de más de 20 capas aprendían peor. La solución fue sumar la entrada a la salida: y = f(x) + x. Si la capa no ayuda, basta con que dé cero.',tb=tb(['capas','sin atajo','con atajo'],[['20','8.8%','8.7%'],['56','13.6%','7.0%'],['110','no aprende','6.4%']],'Error aproximado: ResNet')),
Y('Un bloque residual en cinco líneas.','import torch\nfrom torch import nn\nclass Bloque(nn.Module):\n    def __init__(self, n):\n        super().__init__()\n        self.f = nn.Sequential(nn.Linear(n, n), nn.ReLU(), nn.Linear(n, n))\n    def forward(self, x):\n        return x + self.f(x)\n\nx = torch.ones(1, 4)\nb = Bloque(4)\nfor p in b.parameters():\n    nn.init.zeros_(p)\nprint(b(x))')],[
el('Con todos los pesos en cero, ¿qué hace el bloque?','Deja pasar x sin cambios',['Deja pasar x sin cambios','Da cero'],'x + 0.','No estorba. Por eso puedes apilar cien.'),
nu('La culpa pasa por f, que la multiplica por 0.1, y además por el atajo. ¿Por cuánto se multiplica en total?',1.1,'.1+1','0.1 más 1.','Sin atajo se habría encogido 10 veces.'),
py(c,'Completa el atajo.','class B(nn.Module):\n    def __init__(self):\n        super().__init__()\n        self.f = nn.ReLU()\n    def forward(self, x):\n        return x + self.f(x)\nprint(B()(torch.tensor([3.0, -1.0])))','La entrada, tal cual.','x + f(x): la idea detrás de ResNet y de ChatGPT.',q='class B(nn.Module):\n    def __init__(self):\n        super().__init__()\n        self.f = nn.ReLU()\n    def forward(self, x):\n        return ___ + self.f(x)\nprint(B()(torch.tensor([3.0, -1.0])))',op=['x','0','self'],**N1('')),
el('x mide (8, 64) y f(x) mide (8, 128). ¿Se pueden sumar?','No: hay que ajustar x primero',['No: hay que ajustar x primero','Sí'],'Misma forma.','Una capa Linear(64, 128) en el atajo lo arregla.'),
py(w,'Muestra x + f(x).','print(x + f(x))','x + f(x)','Sumar en vez de reemplazar.',**N1('f = nn.ReLU()\nx = torch.tensor([-1.0, 2.0])','f = nn.ReLU()\nx = torch.tensor([3.0])')),
el('¿Dónde más verás este truco?','En los transformers',['En los transformers','En regresión lineal','En SQL'],'El siguiente nivel.','Cada bloque de GPT tiene dos atajos.')])

lec('¿Qué está mirando?',[
T('En un experimento famoso, una red distinguía lobos de perros con 90%. Al ver qué miraba, resultó que veía la nieve del fondo. Nunca te quedes solo con los aciertos.',graf=px([[0,.1,.1,0,.1],[.1,.2,.1,.1,0],[0,.1,0,.1,.1],[.6,.8,.9,.8,.7],[.9,1,1,.9,.8]],'Lo que más pesó: el piso')),
Y('El gradiente respecto a la foto dice qué puntos cambian más la respuesta.','import torch\nw = torch.tensor([0.0, 5.0, 0.1])\nfoto = torch.tensor([0.3, 0.2, 0.9], requires_grad=True)\n(foto * w).sum().backward()\nprint(foto.grad.abs())\nprint("lo que más importa:", foto.grad.abs().argmax().item())')],[
el('El detector de cáncer mira la regla que ponen junto a la mancha.','Aprendió un atajo falso',['Aprendió un atajo falso','Es muy listo'],'¿Los médicos miden solo lo sospechoso?','Pasó de verdad.'),
el('¿Qué haces?','Recortar la regla y volver a entrenar',['Recortar la regla y volver a entrenar','Dejarlo: acierta mucho'],'¿Y cuando no haya regla?','Los aciertos en un examen con el mismo defecto no prueban nada.'),
py(w,'Calcula qué entradas importan: haz backward de (x * w).sum() y muestra x.grad.abs().','(x * w).sum().backward()\nprint(x.grad.abs())','Primero backward.','Un mapa de importancia: saliency.',**H1('w = torch.tensor([1.0, -4.0])\nx = torch.tensor([0.5, 0.5], requires_grad=True)','w = torch.tensor([0.0, 2.0])\nx = torch.tensor([1.0, 1.0], requires_grad=True)')),
el('¿Cómo pruebas si depende del fondo?','Tapando partes de la foto y viendo si cambia',['Tapando partes de la foto y viendo si cambia','Preguntándole'],'Tapa la nieve.','Oclusión: simple y muy clara.'),
el('Vas a mostrar el modelo a un cliente. ¿Qué enseñas además de 94%?','Diez aciertos y diez errores, con lo que miró',['Diez aciertos y diez errores, con lo que miró','Solo el 94%'],'¿Qué da confianza?','Los errores cuentan la verdad.'),
ok('Ordena la revisión de tus errores.',['Juntar los que falló con más seguridad','Mirarlos uno por uno','Buscar qué tienen en común','Conseguir más ejemplos así'],'Empieza por los peores.','Una hora viendo errores vale más que un día moviendo perillas.')])

lec('Palabras a números',[
T('Una red no lee: recibe números. Se hace una lista de palabras conocidas y cada una recibe su número. A cada pedacito se le dice token.',tb=tb(['palabra','número'],[['<nada>','0'],['<raro>','1'],['el','2'],['gato','3'],['duerme','4']],'Vocabulario')),
Y('Las frases se rellenan para medir lo mismo.','frases = ["el gato duerme", "el perro"]\nvoc = {"<nada>": 0, "<raro>": 1}\nfor p in "el gato duerme".split():\n    voc.setdefault(p, len(voc))\nfor f in frases:\n    n = [voc.get(p, 1) for p in f.split()]\n    print(n + [0] * (4 - len(n)))')],[
el('Llega “perro” y no está en la lista.','Se usa el número de <raro>',['Se usa el número de <raro>','Truena','Se inventa uno'],'voc.get(p, 1)','Los modelos grandes parten las palabras raras en pedazos.'),
py(w,'Convierte frase en números con voc; lo desconocido es 1. Muestra la lista.','print([voc.get(p, 1) for p in frase.split()])','voc.get(p, 1)','Ya la puede leer una red.',**S('voc = {"<nada>": 0, "<raro>": 1, "me": 2, "gusta": 3}\nfrase = "me gusta el pan"','voc = {"<nada>": 0, "<raro>": 1, "me": 2}\nfrase = "me"')),
el('¿Por qué rellenar con ceros?','Un tensor necesita filas del mismo largo',['Un tensor necesita filas del mismo largo','Para que pese más'],'¿Una tabla con filas disparejas?','Se llama padding.'),
el('gato = 3 y duerme = 4. ¿Duerme es más que gato?','No, solo son etiquetas',['No, solo son etiquetas','Sí, por uno'],'¿El orden significa algo?','Por eso no se meten directo: falta el siguiente paso.'),
py(b,'Construye el vocabulario.','voc = {"<nada>": 0, "<raro>": 1}\nfor p in texto.split():\n    voc.setdefault(p, len(voc))\nprint(voc)','setdefault solo agrega si no está.','Repetir una palabra no gasta números.',**S('texto = "sí no sí"','texto = "a b c a"'),bl=['print(voc)','    voc.setdefault(p, len(voc))','for p in texto.split():','voc = {"<nada>": 0, "<raro>": 1}'],lin=True),
el('“Kuerísima” no existe en ningún vocabulario. ¿Qué hace ChatGPT?','La parte: Ku + erí + sima',['La parte: Ku + erí + sima','La ignora'],'Pedazos comunes.','Se llama tokenización por subpalabras.')])

lec('Palabras con dirección',[
T('Embedding es una tabla: a cada palabra le toca un renglón de números que la red aprende. Palabras que se usan parecido acaban cerca.',graf=di([[1,8],[1.6,7.4],[2,8.3],[7,2],[7.8,2.6],[8.2,1.8]],'Frutas arriba, ciudades abajo',x=[0,10],y=[0,10])),
Y('Buscar en la tabla es solo elegir renglones.','import torch\nfrom torch import nn\ntorch.manual_seed(0)\ntabla = nn.Embedding(5, 3)\nfrase = torch.tensor([2, 3, 4])\nprint(tabla(frase))\nprint(tabla(frase).shape)')],[
nu('Vocabulario de 10,000 palabras con 64 números cada una. ¿Cuántos parámetros?',640000,'10000*64','Multiplica.','Casi siempre es la capa más pesada de una red de texto.'),
el('Un lote de 8 frases de 20 palabras pasa por Embedding(…, 64). ¿Qué forma sale?','(8, 20, 64)',['(8, 20, 64)','(8, 64)','(20, 64)'],'Cada número se vuelve 64.','Frases, palabras, dimensiones.'),
py(x,'Embedding recibe enteros. Corrige.','print(tabla(frase.long()).shape)','.long()','Son lugares en una tabla: no hay renglón 2.5.',q='print(tabla(frase).shape)',**N1('tabla = nn.Embedding(5, 3)\nfrase = torch.tensor([2.0, 3.0])')),
py(w,'Muestra el parecido coseno entre los vectores a y b con F.cosine_similarity(a, b, dim=0).','print(F.cosine_similarity(a, b, dim=0))','dim=0: son vectores.','Cerca de 1: significan algo parecido.',**F1('a = torch.tensor([1.0, 2.0])\nb = torch.tensor([2.0, 4.0])','a = torch.tensor([1.0, 0.0])\nb = torch.tensor([0.0, 1.0])')),
el('Los vectores empiezan al azar. ¿Quién acerca “limón” y “naranja”?','El entrenamiento, porque se usan parecido',['El entrenamiento, porque se usan parecido','Un diccionario'],'“Compré un kilo de ___”.','Dime con quién andas y te diré quién eres.'),
el('En una tienda, ¿a qué más le harías un embedding?','A cada producto y a cada cliente',['A cada producto y a cada cliente','Al total de la venta'],'¿Qué tiene muchos valores sin orden?','Así recomiendan Netflix y Spotify.')])

TX=TN+'torch.manual_seed(0)\n# 2 rico, 3 bueno, 4 frío, 5 malo, 6 muy\nX = torch.tensor([[2, 0, 0], [6, 3, 0], [3, 2, 0], [6, 2, 0], [4, 0, 0], [6, 5, 0], [5, 4, 0], [6, 4, 0]])\ny = torch.tensor([1, 1, 1, 1, 0, 0, 0, 0])\n'
lec('¿Le gustó o no?',[
T('El clasificador de texto más sencillo: convierte las palabras en vectores, promédialos y decide. Sorprende lo bien que funciona.',graf=rd([4,1,2],'palabras → promedio → respuesta',n=[['muy','rico','el','pan'],None,['no','sí']])),
Y('Ocho opiniones de una fonda.',TX+'class Red(nn.Module):\n    def __init__(self):\n        super().__init__()\n        self.e = nn.Embedding(7, 4)\n        self.f = nn.Linear(4, 2)\n    def forward(self, x):\n        return self.f(self.e(x).mean(dim=1))\n\nred = Red()\no = torch.optim.Adam(red.parameters(), lr=0.05)\nfor i in range(80):\n    e = nn.CrossEntropyLoss()(red(X), y)\n    o.zero_grad(); e.backward(); o.step()\nprint((red(X).argmax(1) == y).float().mean())\nprint(red(torch.tensor([[6, 6, 2]])).argmax(1))')],[
el('self.e(x) mide (8, 3, 4). Tras mean(dim=1), ¿cuánto?','(8, 4)',['(8, 4)','(3, 4)','(8, 3)'],'Desaparece la dimensión 1: las palabras.','Una opinión, un vector.'),
el('“No está bueno” y “Está bueno, ¿no?”. ¿Las distingue?','No: promediar pierde el orden',['No: promediar pierde el orden','Sí'],'Mismas palabras...','Aquí empiezan las redes con memoria.'),
py(w,'v tiene 2 frases de 3 palabras. Muestra el promedio de cada frase.','print(v.mean(dim=1))','dim=1: las palabras.','Resumen de la frase en un vector.',**H1('v = torch.tensor([[[1.0, 2], [3, 4], [5, 6]], [[0, 0], [0, 0], [3, 3]]])','v = torch.tensor([[[1.0, 1], [3, 3]]])')),
el('Los ceros del relleno también se promedian. ¿Problema?','Sí: ensucian las frases cortas',['Sí: ensucian las frases cortas','No'],'Una palabra buena y 19 rellenos.','Se usa una máscara para no contarlos.'),
py(w,'Promedia sin contar relleno: multiplica v por m, suma en dim 0 y divide entre m.sum(). Muestra el resultado.','print((v * m).sum(0) / m.sum())','(v * m).sum(0) / m.sum()','La máscara vale 1 en palabras y 0 en relleno.',**H1('v = torch.tensor([[2.0, 4], [4, 6], [9, 9]])\nm = torch.tensor([[1.0], [1.0], [0.0]])','v = torch.tensor([[2.0, 4], [9, 9]])\nm = torch.tensor([[1.0], [0.0]])')),
el('¿Contra qué comparas esta red?','TF-IDF con regresión logística',['TF-IDF con regresión logística','Nada'],'La que ya sabes hacer.','Muchas veces empatan, y la sencilla se entrena en un segundo.')])

lec('Leer con memoria',[
T('Una red recurrente lee palabra por palabra y guarda un resumen de lo que lleva. En cada paso mezcla la palabra nueva con su memoria.',tb=tb(['lee','memoria'],[['no','algo se niega'],['está','algo se niega'],['bueno','¡no es bueno!']],'“No está bueno”')),
Y('El corazón de una RNN es una línea que se repite.','import torch\nh = torch.zeros(2)\nW = torch.tensor([[0.5, 0.0], [0.0, 0.5]])\nU = torch.tensor([[1.0], [-1.0]])\nfor x in [1.0, 0.0, 2.0]:\n    h = torch.tanh(U @ torch.tensor([x]) + W @ h)\n    print(x, h)')],[
el('¿Qué es h?','La memoria de lo leído',['La memoria de lo leído','La respuesta final','El error'],'Se actualiza en cada palabra.','Estado oculto: hidden state.'),
el('¿Los pesos cambian de una palabra a otra?','No: son los mismos en cada paso',['No: son los mismos en cada paso','Sí'],'W y U están afuera del for.','Por eso lee frases de cualquier largo.'),
py(b,'Recorre la frase actualizando la memoria.','h = 0.0\nfor x in frase:\n    h = 0.5 * h + x\nprint(h)','Mitad de lo viejo, más lo nuevo.','Lo primero que leyó ya solo pesa la cuarta parte.',**S('frase = [8.0, 0.0, 0.0]','frase = [1.0, 1.0]'),bl=['print(h)','    h = 0.5 * h + x','for x in frase:','h = 0.0'],lin=True),
nu('Con esa regla, un 8 leído al principio, tras 3 pasos más con ceros. ¿Cuánto queda?',1,'8*.5**3','8, 4, 2...','A eso se le llama olvidar.'),
el('Además de texto, ¿qué lee bien una RNN?','Series: temperatura, ventas, sonido',['Series: temperatura, ventas, sonido','Fotos sueltas'],'Cosas con orden.','Todo lo que llega uno tras otro.'),
el('¿Por qué son lentas?','La palabra 50 espera a las 49 anteriores',['La palabra 50 espera a las 49 anteriores','Tienen muchos pesos'],'¿Se pueden calcular a la vez?','Ese problema lo resolvió la atención.')])

lec('No se te olvide el principio',[
T('“La maestra que vivía junto al mercado de flores... estaba ___”. Para decir “cansada” hay que recordar “maestra”. La LSTM agrega compuertas: qué olvidar, qué guardar y qué contar.',graf=li(['1','5','10','15','20'],[dict(n='RNN',v=[100,60,22,6,1]),dict(n='LSTM',v=[100,96,90,82,75])],'Recuerdo de la primera palabra (%)')),
Y('Una compuerta es un número entre 0 y 1 que multiplica: 0 borra, 1 conserva.','memoria = 10.0\nfor olvida, nuevo in [(1.0, 0.0), (1.0, 0.0), (0.0, 3.0), (1.0, 1.0)]:\n    memoria = olvida * memoria + nuevo\n    print(memoria)')],[
nu('Memoria 6, compuerta de olvido 0.5, dato nuevo 2. ¿Cuánto queda?',5,'6*.5+2','3 más 2.','Conserva la mitad y suma lo nuevo.'),
el('Compuerta de olvido en 1 durante 100 palabras.','La memoria llega intacta',['La memoria llega intacta','Se borra'],'× 1 × 1 × 1...','Y la culpa viaja hacia atrás sin apagarse.'),
el('Empieza un tema nuevo en el texto. ¿Qué aprende a hacer la compuerta?','Bajar a 0: borrón y cuenta nueva',['Bajar a 0: borrón y cuenta nueva','Subir a 1'],'¿Sirve lo anterior?','Nadie se lo programó.'),
py(w,'Actualiza la memoria: olvida * memoria + entra * nuevo. Muéstrala.','print(olvida * memoria + entra * nuevo)','Dos compuertas, dos multiplicaciones.','El corazón de la LSTM.',**S('memoria, nuevo, olvida, entra = 10.0, 4.0, 0.9, 0.5','memoria, nuevo, olvida, entra = 1.0, 1.0, 0.0, 1.0')),
el('¿Se siguen usando en 2026?','Sí, en series y aparatos chicos; en texto ganó la atención',['Sí, en series y aparatos chicos; en texto ganó la atención','No, en ninguna parte'],'¿Todo necesita un transformer?','Conocerlas te hace entender por qué llegó lo siguiente.'),
el('Una frase de 500 palabras debe caber en un h de 128 números.','Se pierde información',['Se pierde información','Cabe perfecto'],'Resumir un libro en un tuit.','¿Y si pudiera voltear a ver cada palabra? Eso es la atención.')])

lec('Tus propios datos',[
Y('Un Dataset contesta dos preguntas: cuántos hay y dame el número i. Con eso, DataLoader hace lo demás.','import torch\nfrom torch.utils.data import Dataset, DataLoader\nclass Tickets(Dataset):\n    def __init__(self, filas):\n        self.filas = filas\n    def __len__(self):\n        return len(self.filas)\n    def __getitem__(self, i):\n        t, y = self.filas[i]\n        return torch.tensor([float(len(t)), float(t.count("!"))]), y\n\nds = Tickets([("oferta!!", 1), ("hola", 0), ("gana!!!", 1)])\nprint(ds[0])\nfor X, y in DataLoader(ds, batch_size=3):\n    print(X, y)'),
T('La ventaja: las fotos se abren una por una, cuando tocan. Un millón de fotos nunca están todas en memoria.')],[
py(b,'Arma el Dataset.','class D(Dataset):\n    def __len__(self):\n        return 3\n    def __getitem__(self, i):\n        return torch.tensor(i * 10)\nprint(len(D()), D()[2])','Cuántos y cuál.','Dos funciones y ya.',antes='import torch\nfrom torch.utils.data import Dataset',bl=['print(len(D()), D()[2])','        return torch.tensor(i * 10)','    def __getitem__(self, i):','        return 3','    def __len__(self):','class D(Dataset):'],lin=True),
el('¿Dónde abres la foto?','En __getitem__',['En __getitem__','En __init__, todas'],'¿Cuándo la necesitas?','En __init__ solo guardas la lista de rutas.'),
el('¿Dónde va el aumento de datos al azar?','En __getitem__',['En __getitem__','En forward','En el optimizador'],'Cada vez que se pide la foto...','Sale torcida distinta en cada época.'),
py(w,'Parte ds en 8 y 2 con random_split y muestra los dos tamaños.','a, b = random_split(ds, [8, 2])\nprint(len(a), len(b))','random_split(ds, [8, 2])','Revuelve y parte.',antes='import torch\nfrom torch.utils.data import TensorDataset, random_split\nds = TensorDataset(torch.zeros(10, 1))'),
el('Tus fotos vienen por paciente, 20 de cada uno. ¿Partes al azar?','No: parto por paciente',['No: parto por paciente','Sí'],'¿El mismo paciente en los dos lados?','Si no, el examen es trampa.'),
nu('8,000 fotos, lote de 64, drop_last=True. ¿Cuántos lotes por época?',125,'8000//64','Divide.','Salen exactos.')])

lec('La fábrica de galletas',[],[
el('Hay 400 fotos de galletas: 380 buenas y 20 rotas. Primera decisión.','Usar una red prestada',['Usar una red prestada','Una red enorme desde cero'],'Son pocas fotos.','Y voltearlas: una galleta rota sigue rota de cabeza.'),
el('Una red que siempre dice “buena” acierta 95%. ¿Qué miras?','Cuántas rotas encuentra: recall',['Cuántas rotas encuentra: recall','Los aciertos'],'¿Para qué la quieren?','Lo de siempre: aciertos engaña con clases raras.'),
nu('Foto de 64 × 64. Conv de 3 con padding 1, MaxPool 2, y otra vez lo mismo. ¿De qué lado queda?',16,'64/2/2','El relleno conserva; el pool parte.','64, 32, 16.'),
py(w,'Dale más peso a las rotas: crea CrossEntropyLoss con weight=torch.tensor([1.0, 10.0]) y muestra la pérdida de z con y, con 3 decimales (f"{...:.3f}").','per = nn.CrossEntropyLoss(weight=torch.tensor([1.0, 10.0]))\nprint(f"{per(z, y).item():.3f}")','weight=torch.tensor([...])','Fallar en una rota ahora duele 10 veces más.',**N1('z = torch.tensor([[2.0, 0.0], [1.0, 0.0]])\ny = torch.tensor([0, 1])','z = torch.tensor([[0.0, 0.0]])\ny = torch.tensor([1])')),
py(b,'Arma la red.','red = nn.Sequential(\n    nn.Conv2d(3, 8, 3, padding=1),\n    nn.ReLU(),\n    nn.AdaptiveAvgPool2d(1),\n    nn.Flatten(),\n    nn.Linear(8, 2))\nprint(red(torch.zeros(4, 3, 16, 16)).shape)','Ver, activar, promediar, aplanar, decidir.','Acepta fotos de cualquier tamaño.',**N1(''),bl=['print(red(torch.zeros(4, 3, 16, 16)).shape)','    nn.Linear(8, 2))','    nn.Flatten(),','    nn.AdaptiveAvgPool2d(1),','    nn.ReLU(),','    nn.Conv2d(3, 8, 3, padding=1),','red = nn.Sequential('],lin=True),
el('En la fábrica acierta menos que en tu examen. Allá la luz es amarilla.','Aumentar con cambios de luz y pedir fotos de ahí',['Aumentar con cambios de luz y pedir fotos de ahí','Más épocas'],'¿Qué no había visto?','Entrena con lo que verá de verdad.'),
py(x,'Al usarla en la banda da distinto cada vez. Falta una línea.','red.eval()\nprint(torch.equal(red(x), red(x)))','Tiene dropout.','eval() antes de salir a trabajar.',q='red.train()\nprint(torch.equal(red(x), red(x)))',**N1('torch.manual_seed(0)\nred = nn.Sequential(nn.Linear(4, 40), nn.Dropout(0.5), nn.Linear(40, 2))\nx = torch.ones(1, 4)')),
ok('Ordena el proyecto.',['Fotos de la banda, con su luz','Separar el examen por día','Red prestada y cabeza nueva','Ver los errores','Probar una semana junto a una persona'],'¿Qué va antes de entrenar?','Una galleta rota menos en cada caja. ¡Buen trabajo!')])
L[-1]['id']='dl-i-jefe'
assert len(L)==30,len(L)
fin('dl-intermedio.json')
