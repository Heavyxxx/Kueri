import re
R='/home/claude/kueri/app/'
a=open(R+'app.js').read()
def nub(x,y,s,c='#fff'):
    return f'<g fill="{c}"><ellipse cx="{x}" cy="{y}" rx="{13*s:.1f}" ry="{4.2*s:.1f}"/><circle cx="{x-4*s:.1f}" cy="{y-3*s:.1f}" r="{5*s:.1f}"/><circle cx="{x+3.5*s:.1f}" cy="{y-4*s:.1f}" r="{6*s:.1f}"/></g>'
def pino(x,y,s=1):
    return f'<path d="M{x} {y}l{-6.4*s:.1f} {13.6*s:.1f}h{12.8*s:.1f}Z" fill="#5E8E60"/><path d="M{x} {y}l{6.4*s:.1f} {13.6*s:.1f}h{-6.4*s:.1f}Z" fill="#4C7850"/><rect x="{x-1}" y="{y+13.4*s:.1f}" width="2" height="{3.4*s:.1f}" fill="#8A6B4C"/>'
def papa(x,y,s,c1,c2,cola):
    p=f'<g transform="translate({x} {y}) rotate(18) scale({s})"><path d="M0 -15L10 0L0 18L-10 0Z" fill="{c1}"/><path d="M0 -15L10 0H0Z" fill="{c2}"/><path d="M0 18V0H-10Z" fill="{c2}"/><path d="M0 -15V18M-10 0H10" stroke="#fff" stroke-width="1" opacity=".7"/><path d="M0 18q6 6 0 12t0 12" fill="none" stroke="{c1}" stroke-width="1.5" stroke-linecap="round"/>'
    for yy in (25,34): p+=f'<path d="M-1 {yy}l-4 -2.500v5ZM1 {yy}l4 -2.500v5Z" fill="{cola}"/>'
    return p+'</g>'
papalotes=('<circle cx="98" cy="20" r="9" fill="#FBD98A"/>'+nub(22,26,.9)+nub(84,42,.8,'#F3F9FD')
 +'<path d="M0 82Q30 62 62 78T120 72V104H0Z" fill="#A9CC97"/><path d="M0 92Q36 78 70 90T120 86V104H0Z" fill="#8DB97F"/>'
 +'<path d="M49 81Q34 60 32 30M58 82Q72 60 70 27M58 82Q84 78 98 56" fill="none" stroke="#8A9BA8" stroke-width=".8"/>'
 +papa(32,30,.95,'#E0785A','#EFA184','#F2C27C')+papa(70,27,1.05,'#4F8FC0','#83B7DC','#E0785A')+papa(98,56,.62,'#E5AE4C','#F3CF8B','#4F8FC0')
 +'<g><circle cx="46" cy="74" r="3.200" fill="#E8B892"/><path d="M42.800 73.500q3 -5 6.500 0Z" fill="#6B4A36"/><path d="M42 88q0 -10 4 -10t4 10Z" fill="#D9694A"/><path d="M44 88v5M48 88v5" stroke="#4B5C6B" stroke-width="2" stroke-linecap="round"/><path d="M48 80l3 -3" stroke="#D9694A" stroke-width="2" stroke-linecap="round"/><circle cx="55" cy="77" r="2.600" fill="#E8B892"/><path d="M52.300 76.600q2.500 -4.500 5.400 0Z" fill="#8A5A3C"/><path d="M51.500 88q0 -8 3.500 -8t3.500 8Z" fill="#4F8FC0"/><path d="M53.300 88v4.500M56.700 88v4.500" stroke="#4B5C6B" stroke-width="1.800" stroke-linecap="round"/></g>'
 +''.join(f'<circle cx="{x}" cy="{y}" r="1.500" fill="{c}"/>' for x,y,c in[(14,94,'#fff'),(24,90,'#F6D27A'),(76,95,'#fff'),(90,92,'#F2A98F'),(106,95,'#F6D27A'),(66,98,'#F2A98F')]))
def cab(x,y,c,o):
    return f'<path d="M{x} {y}v9" stroke="#5B6B78" stroke-width="1.600"/><circle cx="{x}" cy="{y}" r="2" fill="#5B6B78"/><rect x="{x-11}" y="{y+8}" width="22" height="17" rx="5" fill="{c}"/><path d="M{x} {y+8}h6a5 5 0 0 1 5 5v7a5 5 0 0 1 -5 5h-6Z" fill="{o}"/><rect x="{x-8}" y="{y+11.5}" width="7" height="6.500" rx="1.500" fill="#DDF0F9"/><rect x="{x+1}" y="{y+11.5}" width="7" height="6.500" rx="1.500" fill="#C6E2F0"/><path d="M{x-11} {y+20.500}h22" stroke="#fff" stroke-width="1.400"/>'
tele=('<circle cx="24" cy="18" r="8" fill="#FBE0A0"/><path d="M0 74L26 40L44 62L70 26L98 60L120 42V104H0Z" fill="#B7CBDD"/><path d="M70 26L98 60L104 104H74Z" fill="#A3BACF"/><path d="M70 26L59.500 40.500L66 38L70.500 43L76 38L82 41Z" fill="#fff"/><path d="M26 40L19 49L25 48L30 51L33.500 49Z" fill="#fff"/>'
 +'<path d="M0 88Q24 72 50 84T120 74V104H0Z" fill="#9CC18E"/><path d="M0 96Q40 86 76 96T120 92V104H0Z" fill="#83AF77"/>'
 +'<path d="M0 58Q30 58 60 46T120 22" fill="none" stroke="#5B6B78" stroke-width="1.400"/>'
 +'<path d="M88 34h12M94 34L89 88M94 34L99 88M91.500 60h5M90.500 72h7" stroke="#7C8B97" stroke-width="2" stroke-linecap="round" fill="none"/>'
 +cab(26,56.5,'#D9694A','#C2583B')+cab(66,43.8,'#E7B04F','#D49B3A')+nub(108,64,.8,'#FFFFFF')+nub(12,44,.7)+nub(48,34,.65,'#F6FAFD')
 +pino(10,78,.8)+pino(48,80,.9)+pino(60,84,.7)+pino(112,76,.9)+pino(74,82,.85))
def eol(x,y,s,ang,alto):
    p=f'<path d="M{x-2.2*s:.1f} {y+alto}L{x-1*s:.1f} {y}h{2*s:.1f}L{x+2.2*s:.1f} {y+alto}Z" fill="#F4F6F7"/><path d="M{x} {y}h{1*s:.1f}L{x+2.2*s:.1f} {y+alto}H{x}Z" fill="#D5DDE3"/>'
    for k in range(3): p+=f'<path d="M0 0Q3 -8 .6 -25Q-1.800 -14 -1.600 0Z" transform="translate({x} {y}) rotate({ang+120*k}) scale({s})" fill="#FFFFFF" stroke="#CFD9E0" stroke-width=".5"/>'
    return p+f'<circle cx="{x}" cy="{y}" r="{2.4*s:.1f}" fill="#E0785A"/>'
eolico=('<circle cx="60" cy="58" r="20" fill="#FBD9A0"/><circle cx="60" cy="58" r="13" fill="#F8C878"/><path d="M0 72Q20 62 40 70T84 66T120 70V104H0Z" fill="#A9BFD6"/><path d="M0 84Q26 70 56 82T120 78V104H0Z" fill="#8FB59A"/><path d="M0 95Q34 82 66 93T120 90V104H0Z" fill="#76A283"/>'
 +eol(26,42,1.05,12,44)+eol(94,34,1.2,40,50)+eol(62,52,.72,75,30)
 +nub(14,28,.7)+nub(66,24,.9)+nub(108,72,.75)+nub(42,74,.6,'#F7FAFC')
 +'<path d="M70 14q3 -3 5 0q3 -3 5 0M80 20q2 -2 3.500 0q2 -2 3.500 0" fill="none" stroke="#6E7F8E" stroke-width="1.200" stroke-linecap="round"/>'
 +''.join(f'<path d="M{x} {y}q3 -3.500 6 0v3h-6Z" fill="#fff"/><circle cx="{x+6.3}" cy="{y+.6}" r="1.300" fill="#5B5048"/><path d="M{x+1.3} {y+3}v1.600M{x+4.7} {y+3}v1.600" stroke="#5B5048" stroke-width=".9"/>' for x,y in[(40,93),(52,96),(78,95)]))
def T(n,hec,aho,pro,mar,ola,arr,cosa):
    import json
    j=lambda v:json.dumps(v,ensure_ascii=False).replace('"',"'")
    return f"TEMA.{n}={{hec:{j(hec)},aho:{j(aho)},pro:{j(pro)},mar:{j(mar)},ola:'{ola}',arr:{j(arr)},cosa:'{cosa}'}};\n"
n=T('papalotes',['#E58E6F','#A94A2C','#FBE0D4'],['#FFFFFF','#F2D9CC','#FFF9F5'],['#FBECE4','#E3CBBF','#FEFAF8'],['#FAFDFF','#E5F3FB','#CBE4F3'],'#AFD3E8',[['#C5E2F2',0,.6,44],['#D3E8C6',50,.55,30],['#FBDCCB',86,.45,38]],papalotes)
n+=T('teleferico',['#7FA6C6','#3A5E80','#D3E3F0'],['#FFFFFF','#CAD9E6','#F5F9FC'],['#E4EDF4','#C2D0DD','#F9FBFD'],['#FAFCFE','#E9F0F7','#D0DFEC'],'#B6CCDF',[['#CADBEA',0,.6,44],['#D2E5C8',50,.55,30],['#FADFB6',86,.45,38]],tele)
n+=T('eolico',['#86AE93','#3F6B50','#D6E8DB'],['#FFFFFF','#CFE0D4','#F6FAF7'],['#E6F0E9','#C5D5CA','#F9FCFA'],['#FFFCF6','#F8EFDF','#EEDDC0'],'#DCC9A8',[['#FBE3BB',0,.6,44],['#CFE4D4',50,.55,30],['#F9D3BD',86,.45,38]],eolico)
a=re.sub(r"^TEMA\.(papalotes|teleferico|eolico)=.*\n",'',a,flags=re.M)
i=a.index('TEMA.cristal=');a=a[:i]+n+a[i:] if a[i-1]=='\n' else a[:i]+'\n'+n+a[i:]
open(R+'app.js','w').write(a)
c=open(R+'estilo.css').read()
if 'data-tema=papalotes' not in c:
    l='[data-tema=represa] #camino'
    s=''
    for t,v in {'papalotes':'--aro:#F2C27C;--boton:#A94A2C;--g1:#C9613F;--g2:#3A7DAE;--a0:#FAFDFF;--linea:#DCE9F1;--sombra:rgba(120,70,45,.1)','teleferico':'--aro:#F2C27C;--boton:#3A5E80;--g1:#4C7BA3;--g2:#C2583B;--a0:#FAFCFE;--linea:#D8E3ED;--sombra:rgba(45,75,105,.1)','eolico':'--aro:#F2C27C;--boton:#3F6B50;--g1:#4E8465;--g2:#C2643F;--a0:#FFFCF6;--linea:#EBE1CF;--sombra:rgba(80,75,45,.1)'}.items():
        s+=f'[data-tema={t}] #camino,[data-tema={t}] #clase{{{v}}}\n'
    i=c.index(l);c=c[:i]+s+c[i:]
    open(R+'estilo.css','w').write(c)
d=open('/home/claude/kueri/contenido/indice.json').read()
if 'nube-basico' not in d:
    f=lambda k,p,n,no,t,q:f' {{"id": "nube-{k}", "pre": "nub-{p}-", "mundo": 11, "nivel": {n}, "nombre": "{no}", "tema": "{t}", "archivo": "nube-{k}.json", "pide": "{q}"}}'
    x=',\n'.join([f('basico','b',0,'Nube básica','papalotes','python-basico'),f('intermedio','i',1,'Nube intermedia','teleferico','nube-basico'),f('avanzado','a',2,'Nube avanzada','eolico','nube-intermedio')])
    d=d.rstrip();assert d.endswith('}\n]}');d=d[:-3]+',\n'+x+'\n]}\n'
    import json;json.loads(d)
    open('/home/claude/kueri/contenido/indice.json','w').write(d)
