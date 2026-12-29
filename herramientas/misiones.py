"""Misiones de Práctica: casos con datos inventados que se resuelven con SQL y criterio. Se comparan contra SQLite y contra el motor de Kueri."""
import json,sqlite3,subprocess,copy
T=lambda c,*f:dict(cols=c.split(),filas=[list(x) for x in f])
E=lambda tb,pide,sol,pista,di,**k:dict(tipo='escribir',tabla=tb,pide=pide,sol=sol,pista=pista,di=di,**k)
O=lambda pide,op,pista,di,**k:dict(tipo='elegir',mo='est',pide=pide,sol=op[0],op=op,pista=pista,di=di,**k)
N=lambda pide,sol,pista,di,c,**k:dict(tipo='numero',mo='est',pide=pide,sol=sol,pista=pista,di=di,_c=c,**k)
M=[]
def mision(id,n,cl,a,t,datos,ej,fin,dudas=()): M.append(dict(id='mis-'+id,n=n,cl=cl,a=a,t=t,datos=datos,ej=ej,fin=fin,_v=dudas))

mision('pan','El pan que faltaba','Cafetería La Esquina',9,'Doña Lupe gana menos que antes y cree que el café está caro. Revisa sus ventas antes de que baje los precios.',
 dict(ventas=T('id hora producto piezas total',(1,8,'café',20,700),(2,8,'pan',18,450),(3,9,'café',24,840),(4,9,'pan',20,500),(5,10,'café',22,770),(6,10,'pan',12,300),(7,11,'café',23,805),(8,11,'pan',0,0),(9,12,'café',21,735),(10,12,'pan',0,0)),
      horneado=T('producto piezas_hechas',('café',200),('pan',50))),
 [E('ventas','Empieza por lo básico: ¿cuánto se vendió en total de cada producto?','SELECT producto, SUM(total) FROM ventas GROUP BY producto','Agrupa por producto y suma el total.','El café se vende mucho más que el pan.'),
  E('ventas','Doña Lupe dice que el café ya no se vende. Muestra la hora y las piezas de café, en orden de hora.',"SELECT hora, piezas FROM ventas WHERE producto = 'café' ORDER BY hora",'Filtra por producto y ordena por hora.','Entre 20 y 24 cafés cada hora: parejo toda la mañana.',orden=1),
  E('ventas','Ahora haz lo mismo con el pan.',"SELECT hora, piezas FROM ventas WHERE producto = 'pan' ORDER BY hora",'La misma consulta, con otro producto.','A partir de las 11 no se vende ni uno. Ahí hay algo.',orden=1),
  N('¿Cuántos panes se vendieron en toda la mañana?',50,'Suma 18, 20 y 12.','Son exactamente los 50 que hornearon.',"SELECT SUM(piezas) FROM ventas WHERE producto='pan'"),
  O('¿Qué está pasando?',['El pan se acaba antes de las 11','La gente dejó de querer pan','El café está muy caro'],'Compara lo vendido con lo horneado.','Nadie compra lo que ya no hay. El café no tuvo la culpa.'),
  O('¿Qué le recomiendas a doña Lupe?',['Hornear más pan una semana y medir qué pasa','Bajar el precio del café','Quitar el pan del menú'],'Elige algo barato que puedas comprobar.','Una prueba corta con medición le gana a una corazonada.')],
 'El café se vende igual a toda hora. El pan se agota antes de las 11 y desde ahí se pierden ventas. Recomendación: hornear más durante una semana y comparar.')

mision('clientes','¿Por qué se van los clientes?','Tienda en línea Nopal',0,'Este trimestre varios clientes dejaron de comprar. La directora sospecha del precio. Busca la razón en los datos.',
 dict(clientes=T('id nombre estado',(1,'Ana','activo'),(2,'Beto','baja'),(3,'Carla','activo'),(4,'Diego','baja'),(5,'Elena','activo'),(6,'Fer','baja')),
      pedidos=T('id cliente_id total dias_entrega',(1,1,300,2),(2,1,250,3),(3,2,320,9),(4,2,280,8),(5,3,310,2),(6,4,290,10),(7,4,300,7),(8,5,270,3),(9,5,330,2),(10,6,310,9))),
 [E('clientes','¿Cuántos clientes hay de cada estado?','SELECT estado, COUNT(*) FROM clientes GROUP BY estado','Agrupa por estado y cuenta.','La mitad se fue. Es un problema serio.'),
  E('pedidos clientes','Junta cada pedido con su cliente: muestra nombre, total y dias_entrega.','SELECT c.nombre, p.total, p.dias_entrega FROM pedidos p JOIN clientes c ON p.cliente_id = c.id','Une pedidos con clientes usando cliente_id.','Ya tienes todo en una sola tabla.'),
  E('pedidos clientes','Prueba la idea de la directora: compara el total promedio por estado.','SELECT c.estado, AVG(p.total) FROM pedidos p JOIN clientes c ON p.cliente_id = c.id GROUP BY c.estado','Une las tablas, agrupa por estado y usa AVG.','292 contra 300: casi lo mismo. El precio no parece ser.'),
  E('pedidos clientes','Ahora compara el promedio de dias_entrega por estado.','SELECT c.estado, AVG(p.dias_entrega) FROM pedidos p JOIN clientes c ON p.cliente_id = c.id GROUP BY c.estado','La misma consulta, con otra columna.','2.4 días contra 8.6. Esa diferencia sí es enorme.'),
  O('¿Qué puedes afirmar con estos datos?',['Quienes se fueron esperaron mucho más sus pedidos','La espera causó todas las bajas, está comprobado','El precio alejó a los clientes'],'Hay una relación fuerte, pero son pocos clientes y no fue un experimento.','Dices lo que viste y dejas claro lo que falta comprobar.'),
  O('¿Cuál es el siguiente paso?',['Acelerar las entregas de una zona y comparar sus bajas','Dar descuentos a todos','Esperar otro trimestre'],'¿Qué comprobaría tu explicación?','Si las bajas caen solo donde mejoró la entrega, tenías razón.')],
 'Los clientes que se fueron gastaban casi lo mismo, pero esperaban 8.6 días contra 2.4 de los que siguen. Recomendación: acelerar entregas en una zona y comparar.')

mision('urgencias','La sala de espera','Hospital Santa Rosa',2,'Los pacientes se quejan de la espera. El director quiere contratar más médicos toda la semana. Revisa si hace falta.',
 dict(visitas=T('id dia turno espera_min',(1,'lunes','mañana',95),(2,'lunes','mañana',110),(3,'lunes','tarde',40),(4,'martes','mañana',35),(5,'martes','tarde',30),(6,'miércoles','mañana',38),(7,'miércoles','tarde',28),(8,'lunes','mañana',101),(9,'martes','mañana',33),(10,'miércoles','tarde',240)),
      personal=T('dia turno medicos',('lunes','mañana',2),('lunes','tarde',2),('martes','mañana',2),('martes','tarde',2),('miércoles','mañana',2),('miércoles','tarde',2))),
 [E('visitas','¿Cuál es la espera promedio de cada día?','SELECT dia, AVG(espera_min) FROM visitas GROUP BY dia','Agrupa por día y usa AVG.','El miércoles sale altísimo. ¿De verdad?'),
  E('visitas','Muestra las visitas con más de 120 minutos de espera.','SELECT * FROM visitas WHERE espera_min > 120','Un filtro con WHERE.','Una sola persona esperó 4 horas y jaló todo el promedio.'),
  O('¿Qué medida conviene para que un caso raro no engañe?',['La mediana','El máximo','La suma'],'Busca la que mira el valor de en medio.','La mediana del miércoles es 38 minutos. Muy distinto de 102.'),
  E('visitas','Quita las esperas de más de 120 minutos y calcula el promedio por día y turno.','SELECT dia, turno, AVG(espera_min) FROM visitas WHERE espera_min <= 120 GROUP BY dia, turno','Filtra primero y agrupa por dos columnas.','El problema tiene nombre: lunes por la mañana.'),
  O('Revisa la tabla de personal. ¿Qué notas?',['Hay 2 médicos en todos los turnos, haya mucha gente o poca','Falta personal en las tardes','El lunes hay más médicos'],'Mira la columna medicos.','El personal no cambia aunque la demanda sí.',tb=dict(cols=['dia','turno','medicos'],filas=[['lunes','mañana',2],['lunes','tarde',2],['martes','mañana',2],['miércoles','tarde',2]],n='personal')),
  O('¿Qué le dices al director?',['Reforzar el lunes por la mañana y revisar el caso de 4 horas','Contratar médicos para toda la semana','No hay ningún problema'],'Atiende donde está el problema, y no olvides el caso raro.','Un caso extremo no se borra y ya: también se investiga.')],
 'La espera larga se concentra el lunes por la mañana, con el mismo personal de siempre. El promedio del miércoles lo infló un solo caso de 240 minutos, que merece su propia revisión.')

mision('fraude','La tarjeta que viajó demasiado','Banco del Valle',8,'Hay cargos que los clientes no reconocen. Encuentra qué tienen en común y propón una regla.',
 dict(cargos=T('id tarjeta hora ciudad monto',(1,'A',10,'León',250),(2,'A',11,'León',180),(3,'A',11,'Cancún',4900),(4,'B',9,'Puebla',320),(5,'B',18,'Puebla',150),(6,'C',14,'Mérida',90),(7,'C',14,'Tijuana',5200),(8,'C',15,'Tijuana',4800),(9,'D',12,'León',5100),(10,'D',20,'León',240))),
 [E('cargos','Empieza con los cargos de más de 4000 pesos.','SELECT * FROM cargos WHERE monto > 4000','Un WHERE con el monto.','Cuatro cargos altos. ¿Todos serán fraude?'),
  E('cargos','¿En cuántas ciudades distintas se usó cada tarjeta?','SELECT tarjeta, COUNT(DISTINCT ciudad) FROM cargos GROUP BY tarjeta','COUNT con DISTINCT, por tarjeta.','A y C se usaron en dos ciudades el mismo día.'),
  E('cargos','Deja solo las tarjetas usadas en más de una ciudad.','SELECT tarjeta FROM cargos GROUP BY tarjeta HAVING COUNT(DISTINCT ciudad) > 1','Para filtrar grupos se usa HAVING.','Ya tienes una regla que encuentra sospechosas.'),
  O('La tarjeta D tuvo un cargo de 5100 en su ciudad de siempre. ¿Es fraude?',['No se puede saber solo por el monto','Sí, todo monto alto lo es','No, nunca en su propia ciudad'],'Un monto alto puede ser un refrigerador.','Si bloqueas por monto, molestas a clientes honestos.'),
  O('Tu regla señala dos ciudades en la misma hora. ¿Qué es una falsa alarma aquí?',['Bloquear a un cliente que sí hizo la compra','Dejar pasar un fraude','Un cargo de monto bajo'],'La alarma sonó y no había peligro.','Pasa con compras en línea: la ciudad puede ser la de la tienda.'),
  O('¿Qué conviene hacer cuando la regla se activa?',['Preguntar al cliente por mensaje antes de bloquear','Cancelar la tarjeta sin avisar','No hacer nada'],'Piensa en el costo de equivocarte en cada caso.','Confirmar es rápido y evita los dos errores.')],
 'Las tarjetas A y C aparecen en dos ciudades a la misma hora, con montos altos. El monto solo no basta. Propuesta: cuando coincidan ambas señales, confirmar con el cliente antes de bloquear.')

mision('boton','El botón verde','App de recetas Molcajete',6,'El equipo quiere cambiar el botón de suscribirse a verde. Hicieron una prueba A/B y te piden el veredicto.',
 dict(prueba=T('grupo dispositivo visitas altas',('azul','celular',800,40),('azul','computadora',200,20),('verde','celular',200,12),('verde','computadora',800,72))),
 [E('prueba','Suma las visitas y las altas de cada grupo.','SELECT grupo, SUM(visitas), SUM(altas) FROM prueba GROUP BY grupo','Agrupa por grupo y suma las dos columnas.','1000 visitas en cada uno: 60 altas contra 84.'),
  N('¿Qué porcentaje de las visitas del grupo verde se suscribió?',8.4,'84 entre 1000, por 100.','8.4 % contra 6 % del azul. Parece una gran victoria.',"SELECT SUM(altas)*100.0/SUM(visitas) FROM prueba WHERE grupo='verde'",u=' %'),
  E('prueba','Antes de celebrar, calcula altas * 100.0 / visitas por grupo y dispositivo.','SELECT grupo, dispositivo, altas * 100.0 / visitas FROM prueba','No hace falta agrupar: cada fila ya es un grupo con su dispositivo.','En celular: 5 contra 6. En computadora: 10 contra 9. Ya no se ve tan claro.'),
  O('¿Por qué el total favorece tanto al verde?',['Al verde le tocaron más visitas de computadora, que se suscriben más','El verde gana en los dos dispositivos','Porque tuvo más visitas en total'],'Compara cuántas visitas de computadora tuvo cada grupo.','La mezcla era distinta. Es la trampa detrás de la paradoja de Simpson.'),
  O('¿Qué falló en el diseño de la prueba?',['El reparto no quedó parejo entre dispositivos','El color no se puede probar','Había demasiadas visitas'],'Un reparto al azar habría dado proporciones parecidas.','Siempre revisa que los grupos se parezcan antes de comparar.'),
  O('¿Cuál es tu veredicto?',['Repetir la prueba con un reparto al azar bien hecho','Cambiar a verde de inmediato','Dejar el azul para siempre'],'Con estos datos no se puede decidir.','Decir «no lo sabemos todavía» también es un buen análisis.')],
 'El 8.4 % contra 6 % engaña: al verde le tocó más tráfico de computadora. Por dispositivo casi no hay diferencia. Recomendación: repetir la prueba con reparto al azar.')

mision('doble','La venta que contaron dos veces','Papelería El Lápiz',5,'Finanzas dice que vendieron 1,900 pesos y el tablero dice 2,900. Alguien se equivoca. Encuéntralo.',
 dict(ventas=T('id cliente_id total',(1,1,500),(2,2,400),(3,3,600),(4,2,400)),
      clientes=T('id nombre telefono',(1,'Ana','555-01'),(2,'Beto','555-02'),(2,'Beto','555-99'),(3,'Caro','555-03'),(4,'Dana','555-04'))),
 [E('ventas','Primero, el total sin unir nada.','SELECT SUM(total) FROM ventas','SUM sobre ventas.','1900. Finanzas tiene razón.'),
  E('ventas clientes','Repite lo que hace el tablero: une ventas con clientes y suma el total.','SELECT SUM(v.total) FROM ventas v JOIN clientes c ON v.cliente_id = c.id','Une con cliente_id y suma.','2700. La unión hizo crecer la venta.',),
  E('clientes','Busca los id de cliente que aparecen más de una vez.','SELECT id, COUNT(*) FROM clientes GROUP BY id HAVING COUNT(*) > 1','Agrupa por id y filtra con HAVING.','Beto está dos veces: cambió de teléfono y nadie borró el anterior.'),
  O('¿Por qué crece la suma?',['Cada venta de Beto se une con sus dos registros','Beto compró de más','SUM funciona mal con JOIN'],'¿Cuántas parejas encuentra cada venta de Beto?','Dos ventas de 400 se vuelven cuatro. Son 800 pesos inventados.'),
  E('ventas','¿Cuántas ventas hay en realidad?','SELECT COUNT(*) FROM ventas','COUNT(*) sin unir.','4 ventas. Contar filas antes y después de unir revela el error.'),
  O('¿Cómo evitas que vuelva a pasar?',['Que el id de clientes no se pueda repetir','Restar 800 pesos cada mes','Usar siempre DISTINCT y seguir'],'Arregla la causa, no el síntoma.','Una clave primaria habría rechazado el segundo registro.')],
 'La tabla de clientes tenía dos veces a Beto y cada venta suya se contaba doble. El total correcto es 1,900. Solución: hacer del id una clave primaria y revisar filas después de cada unión.')
M[-1]['t']='Finanzas dice que vendieron 1,900 pesos y el tablero dice 2,700. Alguien se equivoca. Encuéntralo.'

mision('escuela','Las faltas de los viernes','Preparatoria Horizonte',7,'Varios estudiantes van a reprobar. La directora quiere saber a quién ayudar primero.',
 dict(alumnos=T('id nombre transporte_min',(1,'Iris',20),(2,'Hugo',95),(3,'Lía',30),(4,'Omar',110),(5,'Sofi',25),(6,'Teo',90)),
      semanas=T('alumno_id semana faltas calificacion',(1,1,0,9),(1,2,0,9),(2,1,1,7),(2,2,3,5),(3,1,0,8),(3,2,1,8),(4,1,2,6),(4,2,4,4),(5,1,1,9),(5,2,0,10),(6,1,1,8),(6,2,2,6))),
 [E('semanas','¿Cuántas faltas acumula cada alumno_id?','SELECT alumno_id, SUM(faltas) FROM semanas GROUP BY alumno_id','Agrupa por alumno y suma.','Hay tres que destacan: 2, 4 y 6.'),
  E('semanas alumnos','Pon nombre a quienes suman 3 faltas o más.','SELECT a.nombre, SUM(s.faltas) FROM semanas s JOIN alumnos a ON s.alumno_id = a.id GROUP BY a.nombre HAVING SUM(s.faltas) >= 3','Une, agrupa por nombre y filtra con HAVING.','Hugo, Omar y Teo.'),
  E('alumnos','Muestra a quienes tardan más de 60 minutos en llegar.','SELECT nombre, transporte_min FROM alumnos WHERE transporte_min > 60','Un filtro sencillo.','Son los mismos tres. Interesante.'),
  O('¿Qué puedes decir de la distancia y las faltas?',['Van juntas en este grupo; vale la pena preguntarles','Vivir lejos hace flojo a la gente','Con seis alumnos queda demostrado'],'Con pocos casos se plantea una idea, no una ley.','Los datos te dicen a quién escuchar primero.'),
  O('Alguien propone publicar la lista en el pasillo. ¿Qué respondes?',['No: es información personal y los expondría','Sí, para motivarlos','Sí, pero solo con apellidos'],'Son menores de edad y sus calificaciones.','Cuidar los datos de las personas es parte del trabajo.'),
  O('¿Qué recomiendas?',['Hablar en privado con los tres y ver opciones de transporte','Reprobarlos cuanto antes','Llamar a todos los alumnos por igual'],'Ayuda dirigida, con respeto.','Pocos recursos, en el lugar donde más sirven.')],
 'Hugo, Omar y Teo concentran las faltas y son quienes viven a más de una hora. No prueba una causa, pero dice por dónde empezar: hablar con ellos en privado y buscar opciones de transporte.')

mision('farmacia','La medicina que siempre se acaba','Farmacias San Marcos',10,'Cada semana falta algún producto y nadie sabe cuál pedir primero. Arma una lista que sirva.',
 dict(productos=T('id nombre existencias dias_en_llegar',(1,'alcohol',30,2),(2,'jarabe',12,5),(3,'vendas',80,3),(4,'suero',10,4),(5,'gasas',45,2)),
      ventas=T('producto_id dia piezas',(1,1,5),(1,2,7),(2,1,4),(2,2,4),(3,1,2),(3,2,4),(4,1,1),(4,2,1),(5,1,9),(5,2,11))),
 [E('productos','¿Qué productos tienen menos de 20 piezas?','SELECT nombre, existencias FROM productos WHERE existencias < 20','Un filtro con existencias.','Jarabe y suero. Pero, ¿los dos son urgentes?'),
  E('ventas productos','Calcula cuántas piezas se venden al día, en promedio, de cada producto. Muestra nombre y promedio.','SELECT p.nombre, AVG(v.piezas) FROM ventas v JOIN productos p ON v.producto_id = p.id GROUP BY p.nombre','Une, agrupa por nombre y usa AVG.','Del suero casi no se vende: 1 al día.'),
  E('ventas productos','Ahora los días que dura cada producto: existencias entre el promedio de venta. Muestra nombre y días.','SELECT p.nombre, p.existencias / AVG(v.piezas) FROM ventas v JOIN productos p ON v.producto_id = p.id GROUP BY p.nombre, p.existencias','p.existencias / AVG(v.piezas), agrupando por nombre y existencias.','El jarabe dura 3 días; el suero, 10.'),
  O('El jarabe dura 3 días y tarda 5 en llegar. ¿Qué significa?',['Aunque lo pidas hoy, habrá 2 días sin jarabe','Todavía hay tiempo de sobra','Hay que dejar de venderlo'],'Compara cuánto dura con cuánto tarda.','Por eso el número de piezas, solo, no alcanza.'),
  O('¿Cuál es la mejor regla para pedir?',['Pedir cuando lo que dura se acerque a lo que tarda en llegar','Pedir cuando queden menos de 20 piezas','Pedir de todo cada lunes'],'La regla debe servir igual para gasas que para suero.','Se llama punto de reorden y lo usa cualquier almacén.'),
  O('La dueña quiere guardar el triple de todo, por si acaso. ¿Qué le dices?',['Cuesta dinero y espacio, y lo que caduca se pierde','Es la mejor idea','No cambia nada'],'Piensa en qué pasa con lo que no se vende.','Tener de más también es un problema.')],
 'Contar piezas no basta: hay que comparar cuánto dura cada producto con cuánto tarda en llegar. El jarabe es urgente, porque dura 3 días y tarda 5. El suero puede esperar.')

def db(d):
  c=sqlite3.connect(':memory:')
  for t,x in d.items(): c.execute(f"CREATE TABLE {t} ({','.join(x['cols'])})");c.executemany(f"INSERT INTO {t} VALUES ({','.join('?'*len(x['cols']))})",x['filas'])
  return c
def otro(d):
  d=copy.deepcopy(d)
  for x in d.values():
    F=x['filas']
    if len(F)>4 and x['cols'][0]=='id' and len(x['cols'])>3: del F[1]
    for i,f in enumerate(F):
      for j,c in enumerate(x['cols']):
        if isinstance(f[j],int) and 'id' not in c and c not in('hora','dia','semana'): f[j]=f[j]+(i%3)*(1 if f[j]<20 else 7)
  return d
job=[];ref=[]
for m in M:
  m['otros']=otro(m['datos']);v=m.pop('_v')
  for i,e in enumerate(m['ej'],1):
    e['id']=f"{m['id']}-{i}";assert '—' not in json.dumps(e,ensure_ascii=False)
    if e['tipo']=='escribir':
      for d in(m['datos'],m['otros']):
        f=[list(x) for x in db(d).execute(e['sol'])];assert f,(e['id'],'vacío');job.append([d,e['sol']]);ref.append(f)
    if e['tipo']=='numero': k=db(m['datos']).execute(e.pop('_c')).fetchone()[0];assert abs(k-e['sol'])<.011,(e['id'],k)
    if e['tipo']=='elegir': assert len(set(e['op']))==3
  assert len(m['ej'])==6
js="const K=require('../app/motor.js');const j=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(j.map(([d,q])=>K.exec(q,d).filas)))"
R=json.loads(subprocess.run(['node','-e',js],input=json.dumps(job),capture_output=True,text=True,check=True).stdout)
r=lambda F:sorted(repr([round(float(v),6) if isinstance(v,(int,float)) else v for v in f]) for f in F)
for (d,q),a,b in zip(job,R,ref): assert r(a)==r(b),(q,a,b)
if __name__=='__main__':
  json.dump(M,open('../contenido/misiones.json','w'),ensure_ascii=False,separators=(',',':'));print('misiones',len(M),'pasos',sum(len(m['ej']) for m in M),'| consultas comprobadas',len(job))
  if __import__('sys').argv[1:]:
    for m in M:
      for e in m['ej']:
        if e['tipo']=='escribir': print(e['id'],db(m['datos']).execute(e['sol']).fetchall(),'|',e['di'])
