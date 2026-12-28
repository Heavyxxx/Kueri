"""Revisa los ejercicios de Excel: resuelve cada fórmula con hoja.js y la compara con LibreOffice, también con datos cambiados."""
import json,sys,subprocess,os,tempfile,math,re,datetime
C=json.load(open(sys.argv[1]));AQ=os.path.dirname(os.path.abspath(__file__));mal=0;tip={}
def ko(*a):
  global mal;mal+=1;print(*a)
J=r"""const H=require(process.cwd()+'/../app/hoja.js'),C=JSON.parse(require('fs').readFileSync(0)),T=[],P=[];
const plano=v=>v instanceof H.Er?{e:v.e}:v,sal=v=>H.esM(v)?{m:v.map(f=>f.map(plano))}:plano(v);
const EN={};for(const k in H.EN)EN[H.EN[k]]=k;const en=(s,h)=>s.replace(/"[^"]*"|([A-ZÁÉÍÓÚÑ][A-ZÁÉÍÓÚÑ.0-9]*)(?=\()|VERDADERO|FALSO/g,(m,f)=>m[0]=='"'?m:m=='VERDADERO'?'TRUE':m=='FALSO'?'FALSE':EN[H.real(f)]||f);
const corre=(id,h,s,e,co,camb)=>{const cs=co?H.celdas(co):[e],p=H.ref(e),R=H.llena(h,camb,s,e,co);cs.forEach((c,i)=>{const q=H.ref(c),t=H.copia(s,q.f-p.f,q.c-p.c);T.push({id,h,en:e,c,camb,f:t,x:en(t),v:sal(R[i]),cop:co?cs:null,base:s})})};
for(const l of C.lecciones){l.intro.forEach((x,i)=>{if(x.fx)corre(l.id+' intro '+i,x.h,x.fx,x.en,x.copia,{})});for(const x of l.ej){if(x.tipo=='formula'){corre(x.id,x.h,x.sol,x.en,x.copia,{});corre(x.id+'*',x.h,x.sol,x.en,x.copia,x.otros||H.mueve(x.h));const j=H.juzga(x,x.sol);if(!j.ok)P.push(['LA SOLUCIÓN NO PASA',x.id,j.m]);if(x.q&&H.juzga(x,x.q).ok)P.push(['LA INICIAL YA ESTÁ BIEN',x.id]);if((x.usa)&&!new RegExp(x.usa,'i').test(x.sol))P.push(['usa',x.id]);const v=H.calc(H.libro(x.h,{[x.en]:null}),x.sol,x.en);const fijo=typeof v=='number'?'='+v:typeof v=='string'?'="'+v+'"':null;if(fijo&&!x.libre&&H.juzga(x,fijo).ok)P.push(['SE PUEDE ESCRIBIR A MANO',x.id,fijo])}
if(x.tipo=='celda')[].concat(x.sol).forEach(s=>{const t=s.split('!').pop();if(!/^[A-Z]+\d+(:[A-Z]+\d+)?$/.test(t))P.push(['celda',x.id,s])});
if(x.tipo=='tabla'){const a=H.orden(x.h,x.meta.o,x.meta.f);if(!a.length||a.join()==H.orden(x.h,null,{}).join())P.push(['TABLA IGUAL O VACÍA',x.id])}
if(x.tipo=='dinamica'){const d=H.dinamica(x.h,{co:null,op:'suma',...x.meta});if(!d.filas.length)P.push(['dinámica',x.id])}
if(x.h){const L=H.libro(x.h);x.h.f.forEach((r,i)=>r.forEach((v,k)=>{const c=H.nom(i,k);if(typeof v=='string'&&v[0]=='='){corre(x.id+' dato',x.h,v,c,null,{})}}))}}}
console.log(JSON.stringify({T,P}))"""
o=subprocess.run(['node','-e',J],input=json.dumps(C),capture_output=True,text=True,cwd=AQ)
if o.returncode: print(o.stderr[:1500]);sys.exit(1)
D=json.loads(o.stdout)
for p in D['P']: ko(*p)
for l in C['lecciones']:
  v=set()
  for e in l['ej']:
    tip[e['tipo']]=tip.get(e['tipo'],0)+1
    if e['pide'] in v: ko('pregunta repetida',e['id'])
    v.add(e['pide'])
    if e['tipo']=='elegir' and (e['op'].count(e['sol'])!=1 or len(set(e['op']))!=len(e['op'])): ko('OPCIONES',e['id'])
    if e['tipo']=='numero':
      r=eval(e['c'],{'__builtins__':{'round':round},'math':math})
      if abs(r-e['sol'])>max(e.get('tol',.011),1e-9): ko('CUENTA',e['id'],e['sol'],r)
    if e['tipo']=='ordenar' and (any(s not in e['bl'] for s in e['sol']) or e['bl']==e['sol']): ko('ORDEN',e['id'])
    for k in('pide','di','pista'):
      if '—' in e[k] or not e[k].strip(): ko('TEXTO',e['id'],k)
# LibreOffice: un libro con una hoja por prueba. Las funciones nuevas de Excel 365 no existen ahí y se comparan con el valor esperado (esp)
import openpyxl
from openpyxl.worksheet.formula import ArrayFormula
NUEVAS=re.compile(r'\b(XLOOKUP|FILTER|SORT|SORTBY|UNIQUE|SEQUENCE|LET|TEXTBEFORE|TEXTAFTER|TEXTSPLIT|TAKE|DROP|VSTACK)\(')
wb=openpyxl.Workbook();wb.remove(wb.active);Q=[];nn=0
def dato(v):
  if isinstance(v,str) and re.fullmatch(r'\d{4}-\d\d-\d\d',v): return datetime.datetime.strptime(v,'%Y-%m-%d')
  return v
EN=json.loads(subprocess.run(['node','-e',"const H=require(process.cwd()+'/../app/hoja.js');console.log(JSON.stringify(H.EN))"],capture_output=True,text=True,cwd=AQ).stdout);ES={v:k for k,v in EN.items()}
def ing(s): return re.sub(r'"[^"]*"|([A-ZÁÉÍÓÚÑ][A-ZÁÉÍÓÚÑ.0-9]*)(?=\()|VERDADERO|FALSO',lambda m:m[0] if m[0][0]=='"' else {'VERDADERO':'TRUE','FALSO':'FALSE'}.get(m[0]) or ES.get(m[1],m[1]),s)
def xls(s): return re.sub(r'\b(STDEV\.S|STDEV\.P|RANK\.EQ|MODE\.SNGL|PERCENTILE\.INC|QUARTILE\.INC|MAXIFS|MINIFS|IFS|SWITCH|TEXTJOIN|CONCAT|FORECAST\.LINEAR)\(',r'_xlfn.\1(',s).replace('aaaa','yyyy')
def vacia():
  global wb,Q,hechas
  if Q:
    d=tempfile.mkdtemp();wb.save(d+'/p.xlsx');subprocess.run(['soffice','--headless','--convert-to','ods','--outdir',d,d+'/p.xlsx'],capture_output=True,timeout=240);subprocess.run(['soffice','--headless','--convert-to','xlsx:Calc MS Excel 2007 XML','--outdir',d+'/o',d+'/p.ods'],capture_output=True,timeout=240)
    w=openpyxl.load_workbook(d+'/o/p.xlsx',data_only=True)
    ER={'#DIV/0!':'#¡DIV/0!','#NAME?':'#¿NOMBRE?','#N/A':'#N/D','#VALUE!':'#¡VALOR!','#REF!':'#¡REF!','#NUM!':'#¡NUM!'}
    for t,c,k in Q:
      r=w[f's{k}'][c].value;v=t['v']
      if isinstance(r,datetime.datetime): r=(r-datetime.datetime(1899,12,30)).days
      if isinstance(r,datetime.timedelta): r=r.total_seconds()/86400
      if isinstance(r,datetime.time): r=(r.hour*3600+r.minute*60+r.second)/86400
      if isinstance(r,str): r=dict(Mon='lun',Tue='mar',Wed='mié',Thu='jue',Fri='vie',Sat='sáb',Sun='dom').get(r,r)
      if isinstance(r,str):
        for p,q in zip('January February March April May June July August September October November December Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split(),'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre lunes martes miércoles jueves viernes sábado domingo'.split()): r=r.replace(p,q)
      if isinstance(v,dict) and 'e' in v: v=v['e'];r=ER.get(r,r)
      if v=='' and r is None: r=''
      ig=abs(r-v)<=1e-6*max(1,abs(v)) if isinstance(r,(int,float)) and isinstance(v,(int,float)) else r==v
      if not ig: ko('DISTINTO',t['id'],t['c'],t['f'],'| Kueri',v,'| LibreOffice',r)
  hechas+=len(Q);wb=openpyxl.Workbook();wb.remove(wb.active);Q=[]
hechas=0
for t in D['T']:
  h=t['h'];tx=t['x']
  if NUEVAS.search(tx) or '[' in tx or isinstance(t['v'],dict) and 'm' in t['v'] and 'SUMPRODUCT' not in tx: nn+=1;continue
  k=len(Q);sh=wb.create_sheet(f's{k}');otras={}
  def llena(sh,f,pre):
    for i,r in enumerate(f):
      for j,v in enumerate(r):
        n=openpyxl.utils.get_column_letter(j+1)+str(i+1);v=t['camb'].get(pre+n,v)
        if v is not None and v!='': sh[n]=xls(ing(v)) if isinstance(v,str) and v[0]=='=' else dato(v)
  llena(sh,h['f'],'')
  for n,q in (h.get('otras') or {}).items(): otras[n]=f'{n}{k}'.replace(' ','_');llena(wb.create_sheet(otras[n]),q['f'],n+'!')
  g=tx
  for n,m in otras.items(): g=g.replace(f"'{n}'!",m+'!').replace(n+'!',m+'!')
  for n,r in (h.get('nombres') or {}).items():
    r=ing(r)
    g=re.sub(rf'(?<![\w"]){n}(?![\w"(])',r,g)
  if t['cop'] and t['c']!=t['en']:  # las copias pueden depender de las anteriores
    for u in D['T']:
      if u['id']==t['id'] and u['c'] in t['cop'] and u['c']!=t['c']: sh[u['c']]=xls(u['x'])
  sh[t['c']]=xls(g);Q.append((t,t['c'],k))
  if len(Q)>=130: vacia()
vacia()
# funciones nuevas: el resultado esperado se escribe a mano en la lección
for l in C['lecciones']:
  for e in l['ej']:
    if e['tipo']=='formula' and NUEVAS.search(ing(e['sol'])):
      v=next(t['v'] for t in D['T'] if t['id']==e['id']);v=v.get('m',v.get('e')) if isinstance(v,dict) else v
      if 'esp' not in e: ko('falta esp',e['id'],v)
      elif json.dumps(e['esp'])!=json.dumps(v) and not(isinstance(v,(int,float)) and abs(v-e['esp'])<1e-6): ko('ESPERADO',e['id'],e['esp'],v)
print('ejercicios',sum(tip.values()),tip,'| fórmulas contra LibreOffice',hechas,'| solo con valor esperado',nn,'| problemas',mal);sys.exit(mal>0)
