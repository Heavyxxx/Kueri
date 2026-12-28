import json,random,math
from est_ayuda import *
PRE[0]='est-a-'
def iv(v,a,b,t='',**k): return dict(t='interv',v=v,min=a,max=b,n0=t,**k)
def lo(p,x,t='',**k): return dict(t='curva',f='logis',p=p,x=x,n0=t,**k)
def be(p,t='',**k): return dict(t='curva',f='beta',p=p,x=[0,1],n0=t,**k)
S=lambda l:[str(x) for x in l]
# ---------- 1 Bayes
B1=ci(['Enfermos con positivo','Sanos con positivo','Los demás'],[9,99,892],'1,000 personas',gris=2,col=40)
lec('El teorema de Bayes',[
I('Una prueba detecta 90 por ciento de los enfermos, y da falsa alarma en 10 por ciento de los sanos. Solo 1 de cada 100 está enfermo. Sales positivo: ¿qué tan preocupado debes estar?',txt='Haz tu apuesta antes de seguir.'),
I('Imagina 1,000 personas. Hay 10 enfermos y 9 salen positivo. De los 990 sanos, 99 también. Entre 108 positivos, solo 9 están enfermos.',graf=B1,fo='9 ÷ 108 = 8.3%')],[
nu('De 1,000 personas, 20 están enfermas y la prueba detecta a 90 por ciento. ¿Cuántos enfermos salen positivo?',18,'20*.9','20 por 0.9.','Se escapan 2.'),
nu('Quedan 980 sanos y la prueba falla en 5 por ciento. ¿Cuántos sanos salen positivo?',49,'980*.05','980 por 0.05.','Más que los enfermos, porque los sanos son muchísimos.'),
nu('Entonces hay 18 enfermos y 49 sanos con positivo. Si sales positivo, ¿qué probabilidad tienes de estar enfermo? En porcentaje, con un decimal.',26.9,'18/(18+49)*100','18 entre todos los positivos: 67.','Subió de 2 a casi 27. La prueba sí informa, pero no asegura.',u='%',tol=.15,si=[[90,'Eso es al revés: salir positivo si estás enfermo.']]),
mo('Mueve qué tan común es la enfermedad hasta que un positivo valga 50 por ciento.','previa',[1,60,1,2],[['previa','Enfermos','%',0],['post','Positivo','%']],['post',47.5,52.6],'Se ponía en 10',dict(t='barras',c=['Antes','Con positivo'],v=[2,15.5],hasta=104,u='%',se=.9,fa=.1),'Sube poco a poco: el resultado crece muy rápido.','Con 10 por ciento de enfermos, un positivo es un volado.',ctl='Qué tan común es'),
el('¿Qué error comete quien dice “la prueba acierta 90 por ciento, así que tengo 90 por ciento”?','Olvida qué tan rara es la enfermedad',['Olvida qué tan rara es la enfermedad','Suma mal','Confía poco en la prueba'],'¿Qué dato no usó?','Se llama olvidar la tasa base.'),
el('Repites la prueba y sale positivo otra vez. ¿Qué pasa con la probabilidad?','Sube mucho',['Sube mucho','Se queda igual','Baja'],'Ahora partes de 27 por ciento, no de 2.','Cada dato actualiza lo que creías. Eso es pensar como Bayes.')])
lec('Actualizar creencias',[
I('Bayes tiene tres piezas. La previa es lo que creías antes. Los datos dicen qué tan bien los explica cada idea. La posterior es lo que crees después.',fo='posterior = previa × datos, y se ajusta a 100%'),
I('Tienes dos monedas iguales por fuera: una normal y una con dos águilas. Tomas una y sale águila. La normal lo explica a medias y la trucada por completo.',tb=tb(['moneda','previa','da águila','producto','posterior'],[['normal','50%','50%','25%','33%'],['trucada','50%','100%','50%','67%']]))],[
ok('Ordena el camino de Bayes.',['Previa','Datos','Posterior'],'Lo que creías, lo que viste, lo que crees ahora.','La posterior de hoy es la previa de mañana.'),
nu('Los productos fueron 0.2 y 0.6. ¿Cuál es la posterior del segundo, en porcentaje?',75,'.6/(.2+.6)*100','Divide entre la suma de los dos.','Ajustar significa que todo sume 100.',u='%'),
nu('Partes de 67 por ciento de que sea trucada y sale otra águila. Los productos son 0.67 por 1 y 0.33 por 0.5. ¿Cuál es la nueva posterior de trucada? En porcentaje, sin decimales.',80,'.67/(.67+.165)*100','0.67 entre la suma de 0.67 y 0.165.','Cada águila la hace más sospechosa.',u='%',tol=.6),
el('En el tercer tiro sale sol. ¿Qué probabilidad queda para la trucada?','Cero',['Cero','La mitad','80 por ciento'],'¿Puede una moneda con dos águilas dar sol?','Un solo dato imposible tira toda la idea.'),
el('Dos personas tienen previas distintas y ven muchísimos datos. ¿Qué pasa?','Terminan creyendo casi lo mismo',['Terminan creyendo casi lo mismo','Nunca se ponen de acuerdo','La primera gana'],'Los datos van pesando más.','Con pocos datos, la previa importa mucho.'),
el('¿Qué pasa si tu previa es exactamente 0?','Ningún dato te hará cambiar',['Ningún dato te hará cambiar','Los datos la corrigen','Se vuelve 50 por ciento'],'Cero por lo que sea…','No digas nunca “imposible” si solo es muy raro.')])
lec('Estimar un porcentaje',[
I('Tu página nueva vendió a 7 de 10 visitas. ¿Convierte 70 por ciento? Con tan pocos datos, la curva de lo que puedes creer es muy ancha.',graf=be([8,4],'7 ventas en 10 visitas',eje='conversión real')),
I('Con 70 de 100 el centro casi no cambia, pero la curva se vuelve angosta. Esa curva se llama beta, y sus números son ventas más 1 y no ventas más 1.',graf=be([71,31],'Misma proporción, más datos',otra=[8,4],eje='conversión real',ley=['70 de 100','7 de 10']))],[
el('¿Cuál curva viene de más datos?','La segunda',['La primera','La segunda'],'Más datos, más angosta.','20 visitas contra 400.',graf=[be([7,15],'Primera',alto=100),be([121,281],'Segunda',alto=100)]),
nu('Empiezas sin saber nada, con una beta de 1 y 1. Ves 3 ventas y 5 que no. ¿Cuál es el primer número de la nueva beta?',4,'1+3','Suma las ventas al primero.','Beta de 4 y 6. Actualizar es solo sumar.'),
nu('El promedio de una beta es el primero entre la suma de los dos. ¿Cuál es el de una beta de 4 y 6? En porcentaje.',40,'4/(4+6)*100','4 entre 10.','Un poco arriba de 3 de 8, que es 37.5. La previa jala tantito hacia el centro.',u='%'),
mo('De 20 visitas, mueve las ventas hasta que la creencia promedio sea 50 por ciento.','exitos',[0,20,1,3],[['pmed','Creencia promedio','%']],['pmed',49,51],'Se ponía en 10',be([4,18],'20 visitas',p0=[1,1],de0=20,tope=8,eje='conversión real'),'La mitad.','Mira cómo la curva viaja con los datos.',ctl='Ventas'),
el('Una tienda tiene 1 reseña de 5 estrellas y otra 480 buenas de 500. ¿Cuál es más seguro que sea buena?','La de 500 reseñas',['La de 500 reseñas','La de 1 reseña'],'¿Cuál curva es más angosta?','100 por ciento con un dato casi no dice nada.'),
el('Tu previa equivale a 10 visitas y llegan 10,000. ¿Cuánto pesa la previa?','Casi nada',['Casi nada','La mitad','Todo'],'10 contra 10,000.','Por eso una previa razonable no hace daño.')])
lec('Intervalo creíble',[
I('Con la curva de creencia puedes decir algo muy directo: “hay 95 por ciento de probabilidad de que la conversión esté entre 60 y 78”. Eso es un intervalo creíble.',graf=be([71,31],'95% de la creencia',de=.60,a=.78,eje='conversión real')),
I('El de confianza dice otra cosa: el método atina 95 de cada 100 veces. Los números suelen parecerse, pero la frase no es la misma.',tb=tb(['intervalo','qué dice'],[['creíble','qué tan probable es el valor'],['de confianza','qué tan seguido atina el método']]))],[
el('“Hay 95 por ciento de probabilidad de que el valor esté aquí.” ¿De cuál intervalo es la frase?','Creíble',['Creíble','De confianza'],'Habla de la probabilidad del valor.','Es lo que casi todos creen que dice el otro.'),
el('¿Qué necesita el creíble que el de confianza no usa?','Una previa',['Una previa','Una muestra','Un porcentaje'],'Lo que creías antes de ver los datos.','Hay que decir cuál usaste.'),
nu('Simulas 10,000 valores de tu creencia y 9,200 dicen que B es mejor que A. ¿Qué probabilidad tiene B de ganar? En porcentaje.',92,'9200/10000*100','Cuenta y divide.','Así se leen muchas pruebas A/B modernas.',u='%'),
el('B tiene 92 por ciento de probabilidad de ser mejor y cambiar no cuesta nada. ¿Qué haces?','Cambiar a B',['Cambiar a B','Quedarte con A','Tirar los datos'],'¿Qué pierdes si te equivocas?','Si cambiar fuera caro, pedirías más seguridad.'),
to('Toca el intervalo que deja claro que B gana.',2,'El tercero',iv([[-2,6],[-5,1],[1,7]],-8,10,'B menos A, en puntos',real=0,rn='iguales',igual=1,c=['Caso 1','Caso 2','Caso 3']),'El que queda completo a la derecha de cero.','Todos los valores creíbles favorecen a B.'),
el('¿Cuál camino es el correcto, el de Bayes o el de valores p?','Los dos, si se leen bien',['Los dos, si se leen bien','Solo Bayes','Solo valores p'],'Contestan preguntas distintas.','Con muchos datos suelen llegar a lo mismo.')])
VE=[round(1000*math.comb(10,7)*(p/10)**7*(1-p/10)**3)/10 for p in range(1,10)]
lec('Lo más verosímil',[
I('Sacaste 7 águilas de 10. ¿Qué moneda explica mejor esos datos? Prueba varias probabilidades y mira cuál hace más probable lo que viste.',graf=ba(['.1','.2','.3','.4','.5','.6','.7','.8','.9'],VE,'Probabilidad de 7 de 10, según la moneda',mudo=1,res=6)),
I('Ese valor se llama estimador de máxima verosimilitud. Así aprenden muchísimos modelos: buscan los números que hacen más probables los datos.',fo='7 ÷ 10 = 0.7')],[
to('Toca la moneda que mejor explica 4 águilas de 10.',3,'0.4',ba(['.1','.2','.3','.4','.5','.6','.7','.8','.9'],[round(1000*math.comb(10,4)*(p/10)**4*(1-p/10)**6)/10 for p in range(1,10)],'Probabilidad de 4 de 10, según la moneda',mudo=1),'La más alta.','La más verosímil es la misma proporción que viste.'),
nu('De 50 visitas compraron 12. ¿Cuál es la conversión más verosímil? En porcentaje.',24,'12/50*100','La proporción que viste.','Para una proporción, la respuesta es la de siempre.',u='%'),
nu('Con p de 0.5, ¿qué tan probable es sacar águila, águila y sol, en ese orden?',0.125,'.5**3','0.5 tres veces.','Eso es la verosimilitud de p = 0.5 con esos datos.',tol=.001),
nu('¿Y con p de 0.7? Es 0.7 por 0.7 por 0.3.',0.147,'.7*.7*.3','Multiplica los tres.','Más que 0.125: 0.7 explica mejor los datos.',tol=.001),
el('Verosimilitud y probabilidad, ¿en qué se distinguen?','En la verosimilitud los datos ya pasaron y cambia el modelo',['En la verosimilitud los datos ya pasaron y cambia el modelo','Son lo mismo','La verosimilitud es la probabilidad de H0'],'¿Qué dejas fijo y qué mueves?','Fijas los datos y pruebas modelos.'),
el('Sale águila en tu único tiro. ¿Qué dice la máxima verosimilitud?','Que p es 1, y es exagerado',['Que p es 1, y es exagerado','Que p es 0.5','Que faltan datos'],'¿Qué moneda hace más probable una sola águila?','Con pocos datos exagera. Ahí ayuda una previa.')])
# ---------- 2 Sin fórmulas
random.seed(3)
DB=[4,5,5,6,7,8,9,12,15,30]
BM=[]
for _ in range(5000):
  q=sorted(random.choices(DB,k=10));BM.append((q[4]+q[5])/2)
BM.sort();LI,LS=BM[125],BM[4874]
HB=[0]*11
for v in BM:
  HB[min(10,max(0,int(v-4)))]+=1
lec('Bootstrap',[
I('¿Qué error tiene una mediana? No hay fórmula fácil. El truco: saca muestras de tu propia muestra, con repetición, miles de veces.',tb=tb(['','datos'],[['Tu muestra','4, 7, 9, 12'],['Copia 1','7, 7, 9, 12'],['Copia 2','4, 4, 9, 9'],['Copia 3','4, 12, 12, 7']])),
I('En cada copia calculas la mediana. Lo que varían esas medianas es tu error, y los percentiles 2.5 y 97.5 dan el intervalo.',graf=hi(list(range(4,16)),HB,'5,000 medianas de copias',eje='mediana en minutos'))],[
el('¿Qué quiere decir “con repetición”?','Un dato puede salir varias veces',['Un dato puede salir varias veces','Repites el estudio','Los datos se duplican'],'Sacas uno, lo anotas y lo regresas.','Sin regresarlos, todas las copias serían iguales.'),
el('Tu muestra es 3, 8 y 10. ¿Cuál no puede ser una copia?','3, 8, 9',['3, 3, 10','8, 8, 8','3, 8, 9'],'Solo puedes usar tus datos.','El 9 no está en la muestra.'),
nu('Tu muestra tiene 40 datos. ¿Cuántos lleva cada copia?',40,'40','Del mismo tamaño.','Así imita el error de una muestra como la tuya.'),
nu('Tienes 1,000 medianas ordenadas. ¿En qué lugar está el percentil 2.5?',25,'1000*.025','2.5 por ciento de 1,000.','Y el otro extremo está en el lugar 975.'),
el('¿Para qué sirve más el bootstrap?','Para números sin fórmula fácil de error',['Para números sin fórmula fácil de error','Para conseguir más datos','Para quitar datos raros'],'Medianas, percentiles, cocientes…','Cambia matemáticas por cómputo.'),
el('Tu muestra está sesgada. ¿El bootstrap lo arregla?','No, copia el mismo sesgo',['No, copia el mismo sesgo','Sí, con muchas copias'],'¿De dónde salen las copias?','Ningún truco arregla una mala muestra.')])
lec('Revolver las etiquetas',[
I('¿El grupo B tardó menos de verdad? Si no hubiera diferencia, daría igual quién es A y quién es B. Entonces revuelve las etiquetas y mide otra vez.',tb=tb(['','A','B','diferencia'],[['Real',12,8,4],['Revuelta 1',10.5,9.5,1],['Revuelta 2',9,11,-2],['Revuelta 3',10,10,0]])),
I('Hazlo miles de veces. El valor p es qué parte de las revueltas dio una diferencia tan grande como la tuya. Se llama prueba de permutación.',graf=cu(0,1.5,'Diferencias al revolver',punto=4,pn='la tuya: 4',colas=2.667,min=-5.5,max=5.5,marcas=[-4,-2,0,2,4]))],[
nu('De 1,000 revueltas, 30 dieron una diferencia igual o mayor que la tuya. ¿Cuál es el valor p?',0.03,'30/1000','30 entre 1,000.','El valor p, contado con los dedos.',tol=.001,si=[[30,'Esa es la cuenta. Divide entre 1,000.']]),
el('¿Qué se supone al revolver?','Que no hay diferencia entre los grupos',['Que no hay diferencia entre los grupos','Que A es mejor','Que los datos son normales'],'Es la hipótesis nula.','Si las etiquetas no importan, revolverlas no cambia nada.'),
el('¿Qué ventaja tiene?','No pide que los datos sean una campana',['No pide que los datos sean una campana','No necesita datos','Siempre da significativo'],'Solo cuentas revueltas.','Sirve para medianas, porcentajes o lo que quieras medir.'),
ok('Ordena los pasos.',['Medir la diferencia real','Revolver las etiquetas','Medir otra vez','Repetir miles de veces','Contar cuántas igualan la real'],'Primero la real.','Cinco renglones de Python.'),
el('Tu diferencia es 4 y ninguna de 10,000 revueltas pasó de 3. ¿Qué concluyes?','p es menor que 0.0001: hay diferencia',['p es menor que 0.0001: hay diferencia','p es 0, es imposible','No hay diferencia'],'Ninguna de 10,000.','No se escribe p = 0, sino “menor que”.'),
el('Bootstrap o permutación: quieres un intervalo para el promedio de un solo grupo.','Bootstrap',['Bootstrap','Permutación'],'¿Hay etiquetas que revolver?','Permutación compara grupos. Bootstrap mide el error.')])
lec('Usar los lugares',[
I('Si hay datos rarísimos, cambia cada número por su lugar en la fila. El 900 deja de pesar 900 y solo es “el último”.',tb=tb(['dato',' lugar'],[[3,1],[5,2],[8,3],[900,4]])),
I('La correlación de Spearman hace eso. Ve cualquier relación que siempre suba, aunque sea curva. Para comparar dos grupos existe la prueba de Mann-Whitney.',graf=di([[x,round(1.75**x,1)] for x in range(1,9)],'Sube siempre: Spearman es 1'))],[
nu('Los datos son 12, 4, 70 y 9. ¿Qué lugar ocupa el 12, de menor a mayor?',3,'3','Ordena: 4, 9, 12, 70.','El tercero.'),
el('Una relación siempre sube, pero en curva. ¿Cuál correlación da 1?','Spearman',['Spearman','La normal, de Pearson'],'Una usa lugares y la otra líneas rectas.','Pearson saldría alta, pero menor que 1.',graf=di([[x,round(1.75**x,1)] for x in range(1,9)],sin=1)),
el('Comparas propinas de dos turnos y hay algunas enormes. ¿Qué conviene?','Una prueba con lugares',['Una prueba con lugares','Comparar los máximos'],'¿Qué aguanta mejor los datos raros?','Mann-Whitney.'),
el('¿Cuándo es natural usar lugares?','Con encuestas de poco, regular y mucho',['Con encuestas de poco, regular y mucho','Con temperaturas','Con nombres'],'Hay orden, pero no distancias exactas.','¿Cuánto es “mucho” menos “regular”? No se sabe.'),
el('¿Qué pierdes al usar lugares?','Saber por cuánto se ganó',['Saber por cuánto se ganó','El orden de los datos','La mitad de los datos'],'El primero y el segundo pueden estar muy cerca o muy lejos.','Por eso se usa cuando los números exactos estorban.'),
to('Toca el punto que más jala a Pearson y casi no afecta a Spearman.',7,'El de hasta arriba',di([[1,2],[2,1.5],[3,3],[4,2.6],[5,4],[6,3.7],[7,5],[8,30]],x=[0,9],y=[0,33]),'El más alejado.','Para Spearman solo es “el último lugar”.')])
lec('Comparar muchos grupos',[
I('Con 5 sucursales hay 10 parejas por comparar, y 10 oportunidades de falsa alarma. La ANOVA hace una sola pregunta: ¿alguna es distinta?',graf=ca([dict(n='Norte',v=[10,14,17,20,25]),dict(n='Sur',v=[11,15,18,21,26]),dict(n='Este',v=[22,27,30,33,39])],5,45,'Minutos por sucursal')),
I('Compara dos cosas: qué tan separados están los grupos y qué tan regados están por dentro. Su cociente es la F. Grande significa que los grupos sí difieren.',fo='F = variación entre grupos ÷ variación dentro')],[
nu('¿Cuántas parejas se pueden formar con 4 grupos?',6,'4*3/2','4 por 3, entre 2.','Con 10 grupos ya son 45.'),
nu('La variación entre grupos es 60 y dentro es 12. ¿Cuánto vale F?',5,'60/12','Divide.','Los grupos se separan 5 veces más que el ruido.'),
el('F sale cerca de 1. ¿Qué significa?','Los grupos se ven iguales',['Los grupos se ven iguales','Todos son distintos','Hay un error'],'La separación es del tamaño del ruido.','Nada especial entre los grupos.'),
el('La ANOVA salió significativa. ¿Qué sabes?','Al menos un grupo es distinto',['Al menos un grupo es distinto','Todos son distintos','El primero es mejor'],'No dice cuál.','Para saber cuál, sigue una prueba de Tukey.'),
el('¿En cuál caso la F es más grande?','El primero',['El primero','El segundo'],'Misma separación. ¿Dónde hay menos ruido por dentro?','Cajas angostas y separadas: F grande.',graf=[ca([dict(n='A',v=[8,9,10,11,12]),dict(n='B',v=[18,19,20,21,22])],0,32,'Primero'),ca([dict(n='A',v=[0,5,10,15,21]),dict(n='B',v=[9,15,20,25,31])],0,32,'Segundo')]),
el('¿Por qué no hacer 10 pruebas t, una por pareja?','Suben las falsas alarmas',['Suben las falsas alarmas','Es ilegal','La t no compara parejas'],'Cada una arriesga 5 por ciento.','De eso trata la siguiente lección.')])
FW=[round(100*(1-.95**k)) for k in (1,5,10,20,50)]
lec('Demasiadas pruebas',[
I('Si haces 20 pruebas y no hay nada que encontrar, la probabilidad de al menos una falsa alarma es de 64 por ciento.',graf=ba(['1','5','10','20','50'],FW,'Al menos una falsa alarma',u='%'),fo='1 − 0.95²⁰ = 0.64'),
I('Bonferroni es la solución más simple: divide tu límite entre el número de pruebas. Es muy estricta. Benjamini-Hochberg es más flexible: cuida qué parte de tus hallazgos es falsa.',fo='0.05 ÷ 20 = 0.0025')],[
nu('Haces 10 pruebas con Bonferroni. ¿Cuál es el nuevo límite, si el original es 0.05?',0.005,'.05/10','Divide entre 10.','Cada una debe convencer mucho más.',tol=.0002),
nu('Con 2 pruebas y sin efectos reales, ¿qué probabilidad hay de al menos una falsa alarma? En porcentaje, con dos decimales.',9.75,'(1-.95**2)*100','1 menos 0.95 por 0.95.','Casi el doble que con una.',u='%',tol=.06),
el('Un estudio probó 100 alimentos y halló que uno “previene la gripe” con p de 0.03. ¿Qué piensas?','Es justo lo que daría el azar',['Es justo lo que daría el azar','Hay que comerlo diario','El estudio es inventado'],'De 100 pruebas esperas 5 falsas alarmas.','Pregunta siempre cuántas cosas probaron.'),
el('¿Cuál es el costo de Bonferroni?','Se te escapan efectos reales',['Se te escapan efectos reales','Sube las falsas alarmas','Necesita computadora'],'Si exiges demasiado…','Baja el error tipo I y sube el tipo II.'),
el('Vas a explorar 20,000 genes. ¿Qué conviene?','Controlar la proporción de hallazgos falsos',['Controlar la proporción de hallazgos falsos','Bonferroni muy estricto','No corregir nada'],'Aceptas algunos falsos a cambio de encontrar.','Benjamini-Hochberg. Luego confirmas los mejores.'),
el('¿Cuál es la mejor protección contra engañarte?','Escribir tu hipótesis antes de ver los datos',['Escribir tu hipótesis antes de ver los datos','Probar hasta que salga','Reportar solo lo que salió'],'Piensa en un plan firmado.','Se llama prerregistro.')])
# ---------- 3 Regresión
lec('Con lo demás igual',[
I('Las casas con alberca cuestan más, pero también son más grandes. ¿Cuánto vale la alberca sola? La regresión múltiple separa los efectos.',tb=tb(['modelo','efecto de la alberca'],[['Solo alberca','$900,000'],['Alberca y metros','$250,000']])),
I('Al agregar los metros, comparas casas del mismo tamaño. Lo que quitaste era confusión: los metros se hacían pasar por alberca.',fo='precio = 300 + 12 × metros + 250 × alberca',txt='En miles de pesos. Alberca vale 1 si tiene y 0 si no.')],[
nu('precio = 300 + 12 × metros + 250 × alberca. ¿Cuánto cuesta una de 100 metros con alberca? En miles.',1750,'300+12*100+250','1,200 más 300 más 250.','Alberca vale 1 cuando sí tiene.'),
nu('Dos casas miden lo mismo y solo una tiene alberca. ¿Cuál es la diferencia, en miles?',250,'250','El número que acompaña a alberca.','Eso quiere decir “con lo demás igual”.',fo='precio = 300 + 12 × metros + 250 × alberca'),
el('El efecto bajó de 900 a 250 al agregar metros. ¿Por qué?','El tamaño explicaba casi todo',['El tamaño explicaba casi todo','La alberca se devaluó','El modelo se descompuso'],'¿Qué casas suelen tener alberca?','Las grandes.'),
el('Quieres saber si estudiar sube las calificaciones. ¿Qué agregas al modelo?','Horas de sueño y calificación anterior',['Horas de sueño y calificación anterior','El color de la mochila','La calificación final al cuadrado'],'Cosas que afecten a las dos.','Las que pueden confundir la relación.'),
el('Si agregas todas las variables que confunden, ¿ya probaste una causa?','No, puede haber otras que no mediste',['No, puede haber otras que no mediste','Sí'],'¿Mediste todo lo que existe?','Por eso un experimento al azar sigue siendo mejor.'),
el('La R² siempre sube al agregar variables, aunque sean inútiles. ¿Qué miras entonces?','La R² ajustada o datos nuevos',['La R² ajustada o datos nuevos','La R² normal','El número de variables'],'Una versión cobra por cada variable.','Más variables no es mejor modelo.')])
lec('Categorías y combinaciones',[
I('Un modelo solo entiende números. Una categoría se convierte en columnas de 0 y 1, y una queda como referencia para comparar.',tb=tb(['ciudad','es Puebla','es Toluca'],[['CDMX',0,0],['Puebla',1,0],['Toluca',0,1]])),
I('Una interacción es cuando el efecto de una cosa depende de otra. El descuento funciona mucho con clientes nuevos y casi nada con los de siempre: las líneas no van paralelas.',graf=li(['Sin descuento','Con descuento'],[dict(n='Nuevos',v=[10,24]),dict(n='De siempre',v=[30,32])],'Ventas'))],[
nu('Una variable tiene 4 ciudades. ¿Cuántas columnas de 0 y 1 necesitas?',3,'4-1','Una queda como referencia.','Si pones las cuatro, una sobra: se deduce de las otras.',si=[[4,'Una se queda como referencia y no lleva columna.']]),
nu('ventas = 50 + 8 × Puebla − 5 × Toluca, con CDMX de referencia. ¿Cuánto vende Toluca?',45,'50-5','Toluca vale 1 y Puebla 0.','50 es lo que vende CDMX.'),
el('En ese modelo, ¿qué significa el 8?','Puebla vende 8 más que CDMX',['Puebla vende 8 más que CDMX','Puebla vende 8','Puebla vende 8 más que Toluca'],'Siempre se compara con la referencia.','Contra Toluca serían 13.',fo='ventas = 50 + 8 × Puebla − 5 × Toluca'),
el('¿Hay interacción en esta gráfica?','No, van paralelas',['No, van paralelas','Sí, mucha'],'¿El cambio es parecido en los dos grupos?','El anuncio ayuda igual a los dos.',graf=li(['Sin anuncio','Con anuncio'],[dict(n='Jóvenes',v=[20,30]),dict(n='Adultos',v=[35,45])],'Ventas')),
el('¿Y en esta?','Sí, se cruzan',['No, van paralelas','Sí, se cruzan'],'¿Qué le pasa a cada grupo?','A unos les gusta y a otros no. El promedio lo escondería.',graf=li(['Diseño viejo','Diseño nuevo'],[dict(n='Celular',v=[20,38]),dict(n='Computadora',v=[36,24])],'Compras')),
el('Conviertes bajo, medio y alto en 1, 2 y 3. ¿Qué estás suponiendo?','Que los saltos son iguales',['Que los saltos son iguales','Nada','Que alto es mejor'],'¿Es la misma distancia de 1 a 2 que de 2 a 3?','A veces está bien. Dilo y revísalo.')])
random.seed(10)
def dl(b0,b1,a,b,n):
  o=[]
  for i in range(n):
    x=a+(b-a)*(i+.5)/n;o.append([round(x,1),int(random.random()<1/(1+math.exp(-(b0+b1*x))))])
  return o
LG=lo([-4,1],[0,8],'¿Aprueba?',d=dl(-4,1,0,8,22),eje='horas de estudio')
lec('Predecir sí o no',[
I('¿Aprueba o no? Una recta daría cosas como 130 por ciento. La regresión logística usa una curva en forma de S que nunca se sale de 0 a 100.',graf=LG),
I('La curva da una probabilidad. Para decidir pones un corte: casi siempre 50 por ciento, pero puede ser otro según lo que cueste equivocarse.',graf=lo([-4,1],[0,8],'Con 4 horas, 50%',punto=4,eje='horas de estudio'))],[
mo('Mueve las horas de estudio hasta que la probabilidad de aprobar sea cerca de 88 por ciento.','punto',[0,8,.5,2],[['prob','Probabilidad','%',0]],['prob',86,90],'Se ponía en 6',lo([-4,1],[0,8],punto=2,eje='horas de estudio'),'Pasa de la mitad de la curva.','Con 6 horas. Observa que al final cada hora ayuda menos.',ctl='Horas de estudio'),
el('¿Para cuál pregunta usas regresión logística?','¿El cliente va a cancelar?',['¿El cliente va a cancelar?','¿Cuánto va a gastar?','¿Cuántos hijos tiene?'],'La respuesta debe ser sí o no.','Cancelar, comprar, enfermar, pagar.'),
el('¿Dónde cambia más rápido la probabilidad?','En medio de la S',['En medio de la S','Al principio','Al final'],'¿Dónde es más empinada?','Ahí una hora más hace la diferencia.',graf=lo([-4,1],[0,8],eje='horas de estudio')),
el('Para detectar fraude, dejar pasar uno sale carísimo. ¿Qué haces con el corte?','Bajarlo, por ejemplo a 10 por ciento',['Bajarlo, por ejemplo a 10 por ciento','Subirlo a 90','Dejarlo en 50'],'Quieres avisar aunque haya poca sospecha.','Habrá más falsas alarmas, pero son más baratas.'),
nu('El modelo da 0.3 de probabilidad de cancelar a 200 clientes parecidos. ¿Cuántos esperas que cancelen?',60,'.3*200','200 por 0.3.','Un buen modelo está calibrado: 30 por ciento significa 30 de cada 100.'),
el('El modelo acierta 99 por ciento, pero solo 1 por ciento de los pagos es fraude. ¿Es bueno?','No se sabe: decir siempre “no” ya acierta 99',['No se sabe: decir siempre “no” ya acierta 99','Sí, es casi perfecto'],'¿Qué tan bien le va a quien nunca avisa?','Mira cuántos fraudes atrapa, no solo los aciertos.')])
lec('Momios',[
I('Los momios comparan lo que pasa con lo que no pasa. Si la probabilidad es 0.8, los momios son 4 a 1: cuatro veces sí por cada no.',fo='0.8 ÷ 0.2 = 4'),
I('La logística trabaja con momios. Una razón de momios de 2 quiere decir que se duplican. Ojo: no es que se duplique la probabilidad.',tb=tb(['antes','momios','momios × 2','después'],[['10%','0.11','0.22','18%'],['50%','1','2','67%'],['90%','9','18','95%']]))],[
nu('La probabilidad es 0.75. ¿Cuánto valen los momios?',3,'.75/.25','0.75 entre lo que falta para 1.','Tres a uno.'),
nu('Los momios son 4. ¿Cuál es la probabilidad?',0.8,'4/5','Momios entre momios más 1.','4 de cada 5.',si=[[4,'Esos son los momios. Divide entre 5.']]),
nu('La probabilidad es 0.5 y la razón de momios es 3. ¿Cuál es la nueva probabilidad?',0.75,'3/4','Los momios eran 1 y ahora son 3.','3 entre 4.'),
el('Una razón de momios de 1 significa…','Que no hay efecto',['Que no hay efecto','Que es seguro','Que se duplica'],'Multiplicar por 1.','El equivalente al cero en una resta.'),
to('Toca el factor que claramente sube el riesgo.',2,'Fumar',iv([[.6,1.5],[.4,.8],[1.7,3.1]],0,3.6,'Razón de momios',real=1,rn='sin efecto',igual=1,c=['Café','Ejercicio','Fumar']),'Todo su intervalo debe quedar a la derecha de 1.','El ejercicio lo baja y el café no se sabe.'),
el('Noticia: “duplica el riesgo”. El riesgo era 1 en 10,000. ¿Qué tan grave es?','Pasa a 2 en 10,000: sigue siendo muy raro',['Pasa a 2 en 10,000: sigue siendo muy raro','Gravísimo'],'Pregunta el riesgo de partida.','Pide siempre el riesgo absoluto, no solo el relativo.')])
lec('Elegir un modelo',[
I('Más variables ajustan mejor tus datos, pero no los nuevos. El error en datos nuevos baja, llega a un mínimo y vuelve a subir. Ahí está tu modelo.',graf=li(S(range(1,9)),[dict(n='Tus datos',v=[50,36,27,22,18,15,12,9]),dict(n='Datos nuevos',v=[53,41,33,30,31,36,43,52])],'Error según variables')),
I('La validación cruzada parte los datos en 5. Entrenas con 4 y pruebas con el que falta, y vas rotando. El AIC hace algo parecido con una fórmula: gana el menor.',tb=tb(['ronda','prueba con','error'],[[1,'parte 1',31],[2,'parte 2',28],[3,'parte 3',33],[4,'parte 4',29],[5,'parte 5',29]]))],[
to('Toca el número de variables que elegirías. Mira la línea de datos nuevos.',3,'4 variables',li(S(range(1,9)),[dict(n='Tus datos',v=[50,36,27,22,18,15,12,9]),dict(n='Datos nuevos',v=[53,41,33,30,31,36,43,52])],'Error según variables'),'El punto más bajo de los datos nuevos.','Después de ahí, el modelo memoriza.'),
nu('Los errores de las 5 rondas son 31, 28, 33, 29 y 29. ¿Cuál es el error de la validación cruzada?',30,'(31+28+33+29+29)/5','El promedio.','Un número más confiable que una sola prueba.'),
nu('Con 200 datos y 5 partes, ¿con cuántos entrenas en cada ronda?',160,'200*4/5','Cuatro de las cinco partes.','Todos los datos prueban una vez.'),
el('Dos variables dicen casi lo mismo: metros y pies. ¿Qué pasa si metes las dos?','Los coeficientes se vuelven locos',['Los coeficientes se vuelven locos','El modelo mejora el doble','Nada'],'El modelo no sabe a cuál darle el crédito.','Se llama colinealidad. Quita una.'),
el('Dos modelos predicen igual. Uno usa 3 variables y el otro 25. ¿Cuál escoges?','El de 3',['El de 3','El de 25'],'¿Cuál puedes explicar?','A igual resultado, el más simple.'),
el('Tu error es 5 con tus datos y 40 con los nuevos. ¿Qué tienes?','Sobreajuste',['Sobreajuste','Un gran modelo','Un modelo muy simple'],'Memorizó.','Si los dos errores fueran altos, le faltaría complejidad.')])
# ---------- 4 Causas y tiempo
SP=tb(['tratamiento','caso leve','caso grave','total'],[['A','81 de 87','192 de 263','273 de 350'],['','93%','73%','78%'],['B','234 de 270','55 de 80','289 de 350'],['','87%','69%','83%']],'Curados')
lec('La paradoja de Simpson',[
I('El tratamiento B cura más en total. Pero A gana con los casos leves y también con los graves. ¿Cómo es posible?',tb=SP),
I('A los casos graves casi siempre les daban A. El total mezcla qué tan bueno es el tratamiento con qué tan difícil era el caso.',graf=ba(['Leves','Graves'],[[93,87],[73,69]],'Porcentaje de curados',s=['A','B'],u='%'),txt='Son datos reales de un estudio de cálculos renales de 1986.')],[
el('Tienes un caso leve. ¿Qué tratamiento conviene?','A',['A','B'],'Compara solo a los leves.','93 contra 87 por ciento.',graf=ba(['Leves','Graves'],[[93,87],[73,69]],'Porcentaje de curados',s=['A','B'],u='%')),
el('¿Por qué el total favorece a B?','A recibió los casos más difíciles',['A recibió los casos más difíciles','B es más nuevo','Los números están mal'],'Mira cuántos graves atendió cada uno.','263 contra 80.'),
nu('A curó 192 de 263 casos graves. ¿Qué porcentaje es? Sin decimales.',73,'192/263*100','192 entre 263.','El total decía 78 porque mezclaba.',u='%',tol=.6),
el('Una universidad acepta menos mujeres en total, pero en casi todas las carreras las acepta igual o más. ¿Qué pasa?','Solicitan carreras más difíciles de entrar',['Solicitan carreras más difíciles de entrar','Hay un error de cuenta','Es imposible'],'¿Qué variable se escondió?','Pasó en Berkeley en 1973. Es un caso famoso.'),
el('¿Qué haces para no caer en la paradoja?','Mirar los grupos por separado',['Mirar los grupos por separado','Confiar en el total','Usar más decimales'],'La respuesta estaba en las filas.','Y pregunta qué variable reparte los casos.'),
el('Tus ventas promedio por cliente bajaron, pero subieron en clientes nuevos y en los de siempre. ¿Cómo?','Ahora tienes muchos más clientes nuevos',['Ahora tienes muchos más clientes nuevos','Es imposible','Los de siempre se fueron todos'],'Los nuevos gastan menos.','Cambió la mezcla, no el gasto. Es buena noticia.')])
DD=li(['Antes','Después'],[dict(n='Con cambio',v=[100,130]),dict(n='Sin cambio',v=[80,95])],'Ventas por tienda')
lec('Causas sin experimento',[
I('No siempre puedes hacer un experimento. Si solo una ciudad cambió el precio, compara cuánto cambió ella contra cuánto cambió otra parecida.',graf=DD),
I('Se llama diferencias en diferencias. Una subió 30 y la otra 15 sin hacer nada. El efecto del cambio es lo que sobra: 15.',fo='(130 − 100) − (95 − 80) = 15',txt='Supone que, sin el cambio, las dos habrían crecido igual.')],[
nu('Tu tienda pasó de 50 a 80. Otra parecida, sin cambio, de 40 a 55. ¿Cuál fue el efecto?',15,'(80-50)-(55-40)','30 menos 15.','La mitad del crecimiento iba a pasar de todos modos.',si=[[30,'Ese es el cambio de tu tienda. Réstale el de la otra.']]),
el('¿Qué supone este método?','Que las dos iban en la misma tendencia',['Que las dos iban en la misma tendencia','Que vendían lo mismo','Que están en la misma calle'],'Mira varios meses antes del cambio.','Si antes no iban paralelas, no sirve.'),
el('Dan una beca a quien saca más de 8. ¿A quiénes comparas para medir su efecto?','A los de 7.9 y los de 8.1',['A los de 7.9 y los de 8.1','A los de 5 y los de 10'],'¿Quiénes son casi iguales?','Se llama regresión discontinua. El corte hace de sorteo.'),
el('¿Cuál evidencia de causa es más fuerte?','Un experimento al azar',['Un experimento al azar','Una correlación fuerte','Una anécdota'],'En uno, el azar reparte todo lo demás.','Los otros métodos intentan parecerse a él.'),
el('Los alumnos con peor nota mejoran en el siguiente examen, sin hacer nada. ¿Por qué?','Tuvieron mala suerte la primera vez',['Tuvieron mala suerte la primera vez','El regaño funcionó','El examen fue más fácil'],'Los extremos suelen acercarse al promedio.','Se llama regresión a la media, y engaña a muchos jefes.'),
ok('Ordena de menor a mayor fuerza para probar una causa.',['Una anécdota','Una correlación','Diferencias en diferencias','Un experimento al azar'],'Entre más control, más fuerza.','Usa el más fuerte que puedas pagar.')])
MES=['E','F','M','A','M','J','J','A','S','O','N','D']
random.seed(6)
SE=[round(100+t*1.6+18*math.sin((t%12-6)/12*2*math.pi)+random.gauss(0,3)) for t in range(36)]
CM=[MES[t%12] if t%12 else str(2024+t//12) for t in range(36)]
def pm(l,k): return [round(sum(l[i-k+1:i+1])/k,1) for i in range(k-1,len(l))]
lec('Series de tiempo',[
I('Los datos en el tiempo se separan en tres partes. La tendencia es hacia dónde va. La estacionalidad es lo que se repite cada año. Lo demás es ruido.',graf=li([str(2024+t//12) if t%12==0 else '' for t in range(36)],SE,'Ventas de tres años',fino=1)),
I('Para ver la tendencia, usa un promedio móvil que abarque un ciclo completo: 12 meses. Así la temporada se cancela.',graf=li([str(2024+t//12) if t%12==0 else '' for t in range(11,36)],pm(SE,12),'Promedio móvil de 12 meses',fino=1,desde=0,hasta=max(SE)))],[
nu('Las ventas de tres meses son 10, 14 y 18. ¿Cuál es el promedio móvil de 3?',14,'(10+14+18)/3','Suma y divide entre 3.','Al mes siguiente sale el 10 y entra el nuevo.'),
el('Vendes más helado cada verano. ¿Cómo se llama eso?','Estacionalidad',['Estacionalidad','Tendencia','Ruido'],'Se repite cada año.','Saberlo evita festejar o asustarse de más.'),
el('Diciembre vendió 20 por ciento más que noviembre. ¿Vas mejor?','Compáralo con diciembre pasado',['Compáralo con diciembre pasado','Sí, 20 por ciento'],'Diciembre siempre vende más.','Comparar contra el mismo mes quita la temporada.'),
nu('Enero vendió 80 este año y 64 el pasado. ¿Cuánto creció, en porcentaje?',25,'(80-64)/64*100','16 entre 64.','Crecimiento anual, sin efecto de temporada.',u='%',si=[[20,'Divide entre lo que había antes: 64.']]),
el('Las ventas de hoy se parecen a las de ayer. ¿Cómo se llama?','Autocorrelación',['Autocorrelación','Estacionalidad','Sesgo'],'La serie se correlaciona consigo misma.','Por eso no puedes tratar los días como datos independientes.'),
to('Este es un promedio de varios años. Toca el mes de la temporada alta.',8,'Septiembre',ba(MES,[82,82,87,91,96,101,109,116,118,115,109,91],'Índice por mes',desde=0,mudo=1),'La barra más alta.','Un índice de 118 es 18 por ciento arriba de un mes normal.')])
lec('Pronosticar',[
I('Empieza siempre por el pronóstico tonto: “el próximo mes será como el mismo mes del año pasado”. Si tu modelo no le gana, no sirve.',tb=tb(['pronóstico','error promedio'],[['Mismo mes del año pasado',12],['Tu modelo',9]])),
I('La incertidumbre crece con la distancia. Un buen pronóstico da un rango, y se abre conforme miras más lejos.',graf=iv([[118,126],[115,133],[110,140],[104,150]],95,160,'Ventas esperadas',c=['1 mes','3 meses','6 meses','1 año']))],[
nu('Pronosticaste 100, 120 y 90. Pasó 110, 115 y 90. ¿Cuál es el error absoluto promedio?',5,'(10+5+0)/3','10, 5 y 0, sin importar el signo.','Se conoce como MAE.'),
nu('Tendencia de 5 más por mes. Este mes vendiste 200. ¿Qué esperas dentro de 3 meses, sin temporada?',215,'200+5*3','5 por 3.','El modelo más simple, y muchas veces el más útil.'),
nu('Sin temporada esperas 200. El índice de diciembre es 1.3. ¿Cuál es tu pronóstico?',260,'200*1.3','Multiplica por el índice.','Primero la tendencia y luego la temporada.'),
el('¿Cómo pruebas un pronóstico?','Con los meses más recientes, apartados',['Con los meses más recientes, apartados','Con meses al azar','Con los mismos datos'],'No puedes usar el futuro para predecir el pasado.','En series de tiempo no se revuelve.'),
el('Tu modelo tiene error de 9 y el tonto de 8. ¿Cuál usas?','El tonto',['El tonto','El tuyo, es más avanzado'],'Gana el que se equivoca menos.','Pasa más seguido de lo que crees.'),
el('¿Qué pronóstico es más honesto?','Entre 110 y 140, probablemente 125',['Entre 110 y 140, probablemente 125','125 exactas','Va a subir mucho'],'¿Qué necesita quien compra inventario?','Un rango deja planear para bien y para mal.')])
lec('Proyecto: decidir con datos',[
I('Lucía quiere saber si las tarjetas de puntos hacen volver a la gente. Repartió tarjetas al azar a la mitad de 2,000 clientes y esperó un mes.',tb=tb(['grupo','clientes','volvieron','porcentaje'],[['Con tarjeta',1000,340,'34%'],['Sin tarjeta',1000,300,'30%']])),
I('Ya tienes todo para responder: el efecto, su error, su intervalo y si vale la pena.',fo=['error = √(0.34×0.66÷1000 + 0.3×0.7÷1000)','error = 0.021'])],[
nu('¿De cuántos puntos es el efecto?',4,'34-30','Resta los porcentajes.','4 puntos más de clientes que vuelven.'),
nu('El error es de 2.1 puntos. ¿Cuánto vale z? Con un decimal.',1.9,'4/2.1','4 entre 2.1.','Se queda apenas abajo de 1.96.',tol=.06),
el('¿Qué dices del resultado?','Prometedor, pero no concluyente',['Prometedor, pero no concluyente','No funciona','Está demostrado'],'z de 1.9 está muy cerca del límite.','El intervalo va de casi 0 a 8 puntos.',graf=iv([[-.1,8.1]],-3,11,'Efecto en puntos',real=0,rn='sin efecto',igual=1)),
nu('Cada cliente que vuelve deja 60 pesos. Con 4 puntos más, ¿cuánto ganas por cada 1,000 tarjetas?',2400,'1000*.04*60','4 por ciento de 1,000 son 40 clientes.','40 por 60.',pre='$'),
el('Las 1,000 tarjetas cuestan 500 pesos. ¿Qué recomiendas?','Seguir probando con más clientes',['Seguir probando con más clientes','Cancelar todo','Comprar un millón'],'Es barato, y lo esperado es ganar 2,400.','El riesgo es pequeño y la ganancia posible es grande.'),
el('¿Cómo se lo cuentas a Lucía?','“Parece traer 4 de cada 100 clientes más. Sigamos un mes para confirmarlo.”',['“Parece traer 4 de cada 100 clientes más. Sigamos un mes para confirmarlo.”','“z = 1.9, p = 0.055, no rechazamos H0.”','“Sí funciona, confía en mí.”'],'Ella vende café, no estadísticas.','Traducir es la mitad del trabajo de un analista.')])
L.append(dict(id='est-a-jefe',nombre='El jardín en las nubes',intro=[],ej=[
nu('10 de cada 1,000 correos son peligrosos. El filtro atrapa a todos, y además marca 40 buenos. Si marca uno, ¿qué probabilidad tiene de ser peligroso? En porcentaje.',20,'10/50*100','10 entre los 50 marcados.','Bayes, contando con los dedos.',u='%'),
el('¿Cuál curva muestra más seguridad?','La segunda',['La primera','La segunda'],'La más angosta.','Más datos, menos duda.',graf=[be([5,7],'Primera',alto=95),be([60,84],'Segunda',alto=95)]),
nu('De 2,000 revueltas, 10 igualaron tu diferencia. ¿Cuál es el valor p?',0.005,'10/2000','10 entre 2,000.','Muy convincente.',tol=.0004),
nu('Haces 25 pruebas con Bonferroni y límite de 0.05. ¿Cuál es el nuevo límite?',0.002,'.05/25','Divide entre 25.','Más pruebas, más exigencia.',tol=.0002),
mo('Mueve la edad hasta que la probabilidad de comprar sea 50 por ciento.','punto',[20,70,1,28],[['prob','Probabilidad','%',0]],['prob',48,52],'Se ponía en 45',lo([-9,.2],[20,70],punto=28,eje='edad'),'La mitad de la S.','Donde la curva es más empinada.',ctl='Edad'),
el('El total dice que B gana, pero A gana en cada grupo. ¿Qué es?','La paradoja de Simpson',['La paradoja de Simpson','Regresión a la media','Sobreajuste'],'Los grupos estaban mal repartidos.','Mira siempre los grupos por separado.'),
nu('Con cambio pasó de 20 a 35. Sin cambio, de 18 a 24. ¿Cuál fue el efecto?',9,'(35-20)-(24-18)','15 menos 6.','Diferencias en diferencias.'),
el('Tu modelo tiene error de 2 con tus datos y 30 con los nuevos. ¿Qué haces?','Simplificarlo y validar otra vez',['Simplificarlo y validar otra vez','Publicarlo','Agregar más variables'],'Memorizó.','¡Completaste Estadística! Ya puedes pensar con datos y también dudar de ellos.')]))
for l in L:
  for i,y in enumerate(l['ej']): y['id']=f"{l['id']}-{i+1}"
json.dump(dict(motor='est',lecciones=L),open('../contenido/estadistica-avanzado.json','w'),ensure_ascii=False,separators=(',',':'))
z=lambda s,n:1.96*(s*(1-s)/n)**.5
print(len(L),'boot',LI,LS,HB,'fw',FW,SE[:12],'err',(.34*.66/1000+.3*.7/1000)**.5)
