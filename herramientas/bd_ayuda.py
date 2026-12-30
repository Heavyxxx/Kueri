"""Atajos para el planeta Bases de datos: SQL real sobre una tienda con reglas, llaves y relaciones."""
import lim_ayuda as LA
from lim_ayuda import *
MAS=[]
def lec(nombre,intro,ej,mas=''):
  LA.lec(nombre,intro,ej);L[-1].update(dict(mas=mas) if mas else {})
def Q(t,q): return dict(t=t,q=q,mo='sql')
def s(tipo,pide,sol,pista,di,t='clientes',**k): return dict(tipo=tipo,tabla=t,pide=pide,sol=sol,pista=pista,di=di,mo='sql',**k)
def fj(pide,ver,sol,op,pista,di,t='clientes',no=''):         # qué pasa con esta instrucción
  return dict(tipo='predecir',tabla=t,pide=pide,sol='SELECT * FROM '+t.split()[0],ver=ver,mide='fijo',fijo=sol,op=op,pista=pista,di=di,no=no or 'No es esa. '+pista,mo='sql')
def tab(cols,filas,**k): return dict(cols=cols.split(),filas=filas,**k)
PK={'id':'PRIMARY KEY'}
def tienda(cl,pr,pe,de,cu,su,em):
  return dict(
   clientes=tab('id nombre ciudad',cl,reglas={**PK,'nombre':'NOT NULL'}),
   productos=tab('id nombre precio existencia',pr,reglas={**PK,'nombre':'NOT NULL UNIQUE'},chk=['precio > 0','existencia >= 0'],**{'def':{'existencia':0}}),
   pedidos=tab('id cliente_id fecha estado',pe,reglas=PK,fk=[['cliente_id','clientes','id','']]),
   detalle=tab('pedido_id producto_id cantidad precio',de,fk=[['pedido_id','pedidos','id',''],['producto_id','productos','id','']],chk=['cantidad > 0']),
   cuentas=tab('id nombre saldo',cu,reglas=PK,chk=['saldo >= 0']),
   sucia=tab('pedido cliente telefono producto precio cantidad',su),
   empleados=tab('id nombre jefe_id puesto',em,reglas=PK,fk=[['jefe_id','empleados','id','']]))
DATOS=tienda(
 [[1,'Ana','Mérida'],[2,'Beto','León'],[3,'Carla','Mérida'],[4,'Dana','Puebla']],
 [[1,'Café',60,12],[2,'Taza',150,5],[3,'Termo',320,0],[4,'Filtro',45,30]],
 [[1,1,'2026-03-02','pagado'],[2,2,'2026-03-05','pagado'],[3,1,'2026-03-09','enviado'],[4,3,'2026-04-01','cancelado'],[5,1,'2026-04-03','pagado']],
 [[1,1,2,60],[1,2,1,150],[2,4,3,45],[3,3,1,300],[4,1,1,60],[5,1,4,55]],
 [[1,'Ana',500],[2,'Beto',120],[3,'Carla',80]],
 [[1,'Ana','555-01','Café',60,2],[1,'Ana','555-01','Taza',150,1],[2,'Beto','555-02','Filtro',45,3],[3,'Ana','555-01','Termo',320,1],[4,'Carla','555-03','Café',60,1]],
 [[1,'Rosa',None,'directora'],[2,'Iván',1,'gerente'],[3,'Lupe',1,'gerente'],[4,'Paco',2,'cajero'],[5,'Sara',2,'barista'],[6,'Tere',3,'cajera']])
OTROS=tienda(
 [[1,'Eva','León'],[2,'Fito','Toluca'],[3,'Gema','Mérida'],[4,'Hugo','Mérida']],
 [[1,'Café',72,3],[2,'Taza',130,0],[3,'Termo',410,8],[4,'Filtro',38,14]],
 [[1,2,'2026-03-11','cancelado'],[2,3,'2026-03-20','pagado'],[3,2,'2026-04-02','pagado'],[4,3,'2026-04-15','enviado'],[5,1,'2026-05-01','pagado']],
 [[1,3,1,400],[2,1,3,72],[2,4,1,38],[3,2,2,130],[4,3,1,410],[5,4,5,30]],
 [[1,'Eva',900],[2,'Fito',300],[3,'Gema',150]],
 [[1,'Eva','555-08','Taza',130,2],[2,'Fito','555-09','Café',72,1],[2,'Fito','555-09','Filtro',38,4],[3,'Eva','555-08','Café',72,3]],
 [[1,'Ulises',None,'director'],[2,'Vero',1,'gerente'],[3,'Waldo',2,'cajero'],[4,'Ximena',2,'barista'],[5,'Yair',4,'aprendiz'],[6,'Zoe',1,'gerente']])
TS=['SELECT','*','FROM','WHERE',',','(',')',"'",'=','>','<','INSERT INTO','VALUES','UPDATE','SET','DELETE FROM','CREATE TABLE','INTEGER','REAL','TEXT','PRIMARY KEY','NOT NULL','UNIQUE','DEFAULT','CHECK (','REFERENCES','.','JOIN','ON','GROUP BY','ORDER BY','DESC','SUM(','COUNT(','AS','CREATE VIEW','CREATE INDEX','ALTER TABLE','ADD COLUMN','DROP TABLE',';','BEGIN','COMMIT','DISTINCT']
def fin(archivo,n):
  assert len(L)==n,len(L)
  for l in L:
    for i,y in enumerate(l['ej']): y['id']=f"{l['id']}-{i+1}"
  json.dump(dict(motor='mix',teclas=LA.TECLAS,ts=TS,datos=DATOS,otros=OTROS,lecciones=L),open('../contenido/'+archivo,'w'),ensure_ascii=False,separators=(',',':'))
