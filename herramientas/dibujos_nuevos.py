"""Paisajes de los caminos de las galaxias nuevas.  Uso: python3 dibujos_nuevos.py"""
import re,math
s0=open('dibujos_paisajes.py').read();exec(s0[:s0.index('random.seed(7)')])
piso=lambda a,b:P('M0 92Q60 84 120 92V104H0Z',a)+P('M0 98Q60 92 120 98V104H0Z',b)
# fuente de talavera
def azul(x,y,s): return f'<g transform="translate({x} {y}) scale({s})">'+P('M-7 -7H7V7H-7Z','#FDFBF4')+''.join(P('M0 0Q-3.500 -4 0 -6Q3.500 -4 0 0Z','#3E6FB0',transform=f'rotate({a})') for a in(0,90,180,270))+'<circle r="1.400" fill="#F0B23C"/>'+'</g>'
tal=('<circle cx="22" cy="20" r="8" fill="#FBD98A"/>'+nub(92,18,.75)+P('M4 46H32V92H4Z','#F7E3C6')+P('M88 42H116V92H88Z','#F3D2B4')+P('M1 41H35V47H1ZM85 37H119V43H85Z','#C2683F')+P('M12 64q6 -8 12 0v28h-12ZM96 62q6 -8 12 0v30h-12Z','#8FB7C9')+piso('#DCCDB2','#CBB996')
 +P('M30 78H90L84 94H36Z','#E9EEF4')+P('M66 78H90L84 94H64Z','#000',opacity='.06')+''.join(azul(x,86,.78) for x in(42,54,66,78))+el(60,78,31,5,'#F8FAFC')+el(60,78,27,3.6,'#7FC3DC')
 +P('M56 54H64V78H56Z','#F3F6F9')+el(60,54,15,3.4,'#F8FAFC')+el(60,53.4,12,2.2,'#7FC3DC')+P('M57 40H63V54H57Z','#E3EAF1')+'<circle cx="60" cy="37" r="4.500" fill="#3E6FB0"/>'
 +ln('M60 34Q50 26 47 50M60 34Q70 26 73 50M60 33Q56 24 54 44M60 33Q64 24 66 44','#8CD0E6',1.7)+ln('M46 56Q42 66 41 76M74 56Q78 66 79 76','#A9DDED',1.7)
 +''.join(P(f'M{x} 92h9l-1.500 9h-6Z','#C2683F')+f'<circle cx="{x+4.5}" cy="88" r="5.500" fill="#6FA36A"/><circle cx="{x+2.5}" cy="86" r="1.600" fill="#E5688A"/><circle cx="{x+6.5}" cy="89" r="1.600" fill="#E5688A"/>' for x in(8,103)))
# panal y colmenas
hexa=lambda x,y,r,c,b='#D99A2B':'<path d="M'+'L'.join(f'{x+r*math.cos(math.radians(60*k+30)):.1f} {y+r*math.sin(math.radians(60*k+30)):.1f}' for k in range(6))+f'Z" fill="{c}" stroke="{b}" stroke-width="1.800" stroke-linejoin="round"/>'
abeja=lambda x,y,s,a=0:f'<g transform="translate({x} {y}) rotate({a}) scale({s})">'+el(-1,-4.5,3,4,'#DDEDF5',opacity='.95')+el(3,-4.5,3,4,'#EAF5FA',opacity='.95')+el(0,0,6,3.8,'#F2B233')+ln('M-1.500 -3.400V3.400M2 -3.200V3.200','#5B4436',1.7)+'<circle cx="-5.500" cy="-.5" r="2" fill="#5B4436"/></g>'
cel=[(0,0),(1,0),(2,0),(.5,1),(1.5,1),(0,2),(1,2),(2,2),(.5,3),(1.5,3)];HC=['#F7C65A','#FBE3A6','#F0AE3A','#FBD98A']
pan=('<circle cx="100" cy="18" r="8" fill="#FFE3A3"/>'+nub(70,16,.6)+P('M0 78Q34 60 66 76T120 70V104H0Z','#C6DBA2')+P('M8 0Q20 22 16 40Q30 24 52 18Q34 12 26 0Z','#9A7650')+ln('M22 22Q40 18 54 24','#9A7650',4)
 +''.join(hexa(25+a*13.9,33+b*12,7.4,HC[(i*3+1)%4]) for i,(a,b) in enumerate(cel))+ln('M46 74q1 6 0 10','#F0AE3A',2.6)
 +piso('#A6C67F','#8DB267')+P('M80 58H108V92H80Z','#F6EBD2')+P('M97 58H108V92H97Z','#E6D5B2')+P('M77 52H111V59H77Z','#7FA6B8')+ln('M80 70H108M80 81H108','#CDB98F',1.6)+P('M88 86h12v4h-12Z','#5B4436')+P('M82 92h4v6h-4ZM102 92h4v6h-4Z','#A98A5E')
 +abeja(74,40,1,-12)+abeja(92,40,.8,10)+abeja(66,58,.7,20)+''.join(f'<path d="M{x} {y}v-7" stroke="#5E8F4E" stroke-width="1.400"/><circle cx="{x}" cy="{y-9}" r="3" fill="{c}"/><circle cx="{x}" cy="{y-9}" r="1.100" fill="#FFE27A"/>' for x,y,c in[(12,100,'#B490CF'),(30,102,'#E5688A'),(56,101,'#B490CF'),(68,103,'#F6EBD2')]))
# hacienda de arcos
arco=lambda x,c:P(f'M{x} 90V62Q{x+8} 50 {x+16} 62V90Z',c)
hac=('<circle cx="24" cy="22" r="9" fill="#FBD08A"/>'+nub(86,16,.7)+P('M0 70L26 46L46 64L74 40L104 66L120 56V104H0Z','#C9CBE0')
 +P('M10 48H112V92H10Z','#F2B98C')+P('M78 48H112V92H78Z','#E3A274')+P('M7 42H115V49H7Z','#C2683F')+P('M44 30H76V48H44Z','#F6CBA3')+P('M40 27L60 17L80 27V31H40Z','#C2683F')+P('M55 36q5 -7 10 0v12h-10Z','#7C5A48')+'<circle cx="60" cy="40" r="2.600" fill="#F0B23C"/>'
 +''.join(arco(x,'#FFF3E2')+P(f'M{x+2.5} 90V64Q{x+8} 54 {x+13.5} 64V90Z','#8E5B49') for x in(16,37,58,79))+P('M98 66h9v11h-9Z','#7FB2CC')+piso('#E4D3B6','#D3BE9B')
 +''.join(P(f'M{x} {y}Q{x-9} {y-6} {x-10} {y-15}Q{x-4} {y-11} {x} {y-3}Q{x-3} {y-14} {x} {y-20}Q{x+3} {y-14} {x} {y-3}Q{x+4} {y-11} {x+10} {y-15}Q{x+9} {y-6} {x} {y}Z','#6E9E8A') for x,y in[(14,102),(106,102)])+''.join(f'<circle cx="{x}" cy="{y}" r="2.200" fill="{c}"/>' for x,y,c in[(12,52,'#D0508A'),(17,55,'#D0508A'),(10,57,'#E07AA8'),(110,53,'#D0508A'),(106,56,'#E07AA8')]))
# bazar: cada puesto distinto
def puesto(x,y,w,c1,c2,cosas):
  n=5;a=w/n;o=P(f'M{x+3} {y+14}V{y+44}M{x+w-3} {y+14}V{y+44}','#000')+r2(x+2,y+12,2.6,32,'#9A7650')+r2(x+w-4.6,y+12,2.6,32,'#9A7650')
  o+=''.join(P(f'M{x+i*a:.1f} {y}h{a:.1f}v13q{-a/2:.1f} 6 {-a:.1f} 0Z',c1 if i%2==0 else c2) for i in range(n))+r2(x+1,y+30,w-2,14,'#C9A070')+r2(x+1,y+30,w-2,4,'#DDB98C')
  return o+cosas
r2=lambda x,y,w,h,c,q=1:f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{q}" fill="{c}"/>'
fru=lambda x,y,cs:''.join(f'<circle cx="{x+i*5}" cy="{y}" r="3.200" fill="{c}"/>' for i,c in enumerate(cs))
baz=('<circle cx="20" cy="16" r="7" fill="#FBD98A"/>'+nub(98,15,.6)+P('M0 60L22 44L44 58L70 42L98 58L120 48V104H0Z','#D8DDEC')
 +ln('M2 30Q60 44 118 26','#A98A5E',1.3)+''.join(P(f'M{x} {y}h9l-4.500 8Z',c) for x,y,c in[(10,32.5,'#E5688A'),(27,35.5,'#F2B233'),(44,37,'#5DA9A0'),(61,37,'#7F93CF'),(78,35.5,'#E5688A'),(95,32,'#F2B233')])
 +piso('#E6D8C0','#D6C4A6')
 +puesto(3,50,34,'#D9713A','#FFF4E4',fru(9,77,['#E5533A','#F2B233','#E5533A','#7FB65A','#F2B233']))
 +puesto(43,48,34,'#46A38F','#F3FBF6',''.join(P(f'M{x} 70h7l1.500 8h-10Z',c) for x,c in[(47,'#3E6FB0'),(57,'#C2683F'),(67,'#3E6FB0')]))
 +puesto(83,50,34,'#5B6CC4','#F1F3FC',''.join(r2(x,y,8,3,c) for x,y,c in[(87,77,'#E5688A'),(87,74,'#F2B233'),(97,77,'#5DA9A0'),(97,74,'#E5688A'),(97,71,'#7F93CF'),(107,77,'#F2B233')]))
 +''.join(f'<circle cx="{x}" cy="88" r="2.400" fill="#E8B892"/><path d="M{x-3} 99q0 -9 3 -9t3 9Z" fill="{c}"/>' for x,c in[(40,'#D0508A'),(80,'#4F8A72')]))
# trajinera
tra=('<circle cx="98" cy="18" r="8" fill="#FFD98A"/>'+nub(26,16,.7)+P('M0 58Q20 50 44 58T90 56T120 58V74H0Z','#A9CFA0')
 +''.join(P(f'M{x-4} 70Q{x-7} {70-h*.5:.0f} {x} {70-h}Q{x+7} {70-h*.5:.0f} {x+4} 70Z',c) for x,h,c in[(8,42,'#6FA36A'),(18,50,'#5E925B'),(29,40,'#7DB277'),(94,44,'#6FA36A'),(104,52,'#5E925B'),(114,42,'#7DB277')])
 +P('M0 70Q60 64 120 70V104H0Z','#8FCBD6')+P('M0 86Q60 80 120 86V104H0Z','#6FB6C6')
 +P('M12 76H108L98 92H24Z','#D9713A')+P('M12 76H108L106 80H14Z','#F2B233')+P('M24 92H98L100.500 88H21Z','#A94E22')
 +''.join(r2(x,50,2.4,27,'#F6E3C5') for x in(26,46,72,92))+P('M20 50Q59 26 98 50Z','#46A38F')+P('M20 50H98V54H20Z','#F6E3C5')
 +P('M36 42Q59 24 82 42Q59 36 36 42Z','#F9D0DC')+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x,y,r,c in[(40,41,3.4,'#E5688A'),(47,37.5,3.4,'#F2B233'),(54,35.5,3.6,'#D0508A'),(61,35.2,3.6,'#F2B233'),(68,36.3,3.5,'#E5688A'),(75,39,3.4,'#F2B233'),(81,42.5,3.2,'#D0508A')])
 +r2(34,66,16,3,'#5B6CC4')+r2(35.5,69,2,7,'#5B6CC4')+r2(46.5,69,2,7,'#5B6CC4')+r2(68,66,16,3,'#5B6CC4')+r2(69.5,69,2,7,'#5B6CC4')+r2(80.5,69,2,7,'#5B6CC4')
 +ln('M106 40L112 92','#9A7650',2)+'<circle cx="104" cy="60" r="3" fill="#E8B892"/>'+P('M100 77q0 -14 4 -14t4 14Z','#FFFFFF')+el(104,57.6,5,1.4,'#EBCB8B')
 +ln('M8 96q5 -3 10 0t10 0M78 98q5 -3 10 0t10 0','#DFF3F7',1.5))
# archipiélago unido por puentes
def islita(x,y,w,ex=''): return el(x,y+4,w+3,5.5,'#BFE6EC')+el(x,y+2,w,5,'#F3DFB4')+P(f'M{x-w*.8:.1f} {y+1}Q{x} {y-w*.62:.1f} {x+w*.8:.1f} {y+1}Z','#7DB277')+ex
palma=lambda x,y,h:ln(f'M{x} {y}Q{x+3} {y-h/2} {x+1} {y-h}','#9A7650',2)+''.join(ln(f'M{x+1} {y-h}Q{x+1+a*.6} {y-h-5} {x+1+a} {y-h+b}','#4F8A5B',2.2) for a,b in[(-9,2),(-7,-4),(9,2),(7,-4)])
arc=('<circle cx="24" cy="18" r="8" fill="#FFD98A"/>'+nub(94,18,.8)+nub(56,30,.45)+P('M0 40H120V104H0Z','#A6DCE4')+P('M0 40H120V46Q60 50 0 46Z','#C6EBF0')+P('M0 74Q60 68 120 74V104H0Z','#7FC6D3')
 +ln('M32 56Q46 48 62 54','#B97B52',2.4)+ln('M76 60Q90 56 96 70','#B97B52',2.4)+ln('M60 90Q74 92 86 82','#B97B52',2.4)+ln('M26 62Q26 78 36 86','#B97B52',2.4)
 +islita(22,58,15,palma(20,54,16)+P('M26 46h8v8h-8Z','#F6E3C5')+P('M24.500 47l5.500 -5l5.500 5Z','#D9713A'))+islita(70,56,13,P('M66 34h8l1.500 18h-11Z','#FDFBF4')+P('M65.500 40h9l.5 5h-10Z','#D9713A')+P('M66 30h8v4h-8Z','#5B6CC4')+'<circle cx="70" cy="32" r="1.600" fill="#FFE27A"/>')
 +islita(100,78,14,palma(104,74,15)+P('M92 66h7v8h-7Z','#F6E3C5')+P('M90.500 67l5 -4.500l5 4.500Z','#5B6CC4'))+islita(46,90,17,palma(38,86,15)+P('M48 74h9v11h-9Z','#F6E3C5')+P('M46.500 75l6 -5.500l6 5.500Z','#46A38F')+r2(51,79,3,6,'#8A5A3C'))
 +P('M78 96h14l-3 5h-8Z','#D9713A')+P('M85 95V84L93 95Z','#fff')+ln('M4 98q5 -3 10 0t10 0M96 60q4 -2 8 0t8 0','#E3F6F9',1.5))
# torre del reloj
rel=('<circle cx="24" cy="20" r="8" fill="#FBD98A"/>'+nub(96,18,.7)+P('M0 66Q30 52 60 64T120 58V104H0Z','#C9DCCB')
 +P('M6 56H36V92H6Z','#F3CFA8')+P('M22 56H36V92H22Z','#E6BA8C')+P('M3 51H39V58H3Z','#B9603F')+P('M12 64h7v9h-7ZM24 64h7v9h-7Z','#86B4C8')+P('M16 78h10v14h-10Z','#8A5A3C')
 +P('M84 60H114V92H84Z','#F7E3C6')+P('M100 60H114V92H100Z','#EBD0A8')+P('M81 55H117V62H81Z','#5E8FA8')+P('M90 68h7v9h-7ZM102 68h7v9h-7Z','#86B4C8')
 +P('M50 34H70V92H50Z','#F6EBD8')+P('M61 34H70V92H61Z','#E7D5B8')+P('M47 30H73V36H47Z','#C98A5A')+P('M47 30L60 10L73 30Z','#4C5CA8')+P('M60 10L73 30H60Z','#3B4990')+'<circle cx="60" cy="8" r="2.200" fill="#F2B233"/>'
 +'<circle cx="60" cy="46" r="8" fill="#FFFFFF" stroke="#C98A5A" stroke-width="2"/>'+ln('M60 46V40.500M60 46L64 48','#3B4990',1.7)+''.join(f'<circle cx="{60+6*math.sin(math.radians(a)):.1f}" cy="{46-6*math.cos(math.radians(a)):.1f}" r=".7" fill="#8A7A66"/>' for a in range(0,360,90))
 +P('M56 60h8v9h-8Z','#86B4C8')+P('M55 78q5 -5 10 0v14h-10Z','#8A5A3C')+piso('#DDD2BC','#CCBFA3')
 +''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#7FAE74"/>'+r2(x-1,y+4,2,8,'#8A6B4C') for x,y in[(43,84),(77,84)])+''.join(f'<circle cx="{x}" cy="88" r="2.200" fill="#E8B892"/><path d="M{x-2.8} 98q0 -8 2.800 -8t2.800 8Z" fill="{c}"/>' for x,c in[(24,'#D9694A'),(96,'#5B6CC4'),(102,'#46A38F')]))
# invernadero
inv=('<circle cx="98" cy="20" r="9" fill="#FFE0A0"/>'+nub(24,20,.7)+P('M0 70Q34 54 66 68T120 60V104H0Z','#BFDDB4')+piso('#A8CF98','#8FBC80')
 +P('M14 92V52Q14 26 60 22Q106 26 106 52V92Z','#E3F4F2',opacity='.92')+P('M66 92V22.500Q106 27 106 52V92Z','#C9E8E6',opacity='.75')
 +''.join(P(f'M{x} 90q-2 -14 0 -{h}M{x} 90','#4F8A5B')+el(x-4,90-h*.55,4.5,2.4,'#6FA36A',transform=f'rotate(25 {x-4} {90-h*.55:.0f})')+el(x+4,90-h*.75,4.5,2.4,'#7FB65A',transform=f'rotate(-25 {x+4} {90-h*.75:.0f})')+ln(f'M{x} 90V{90-h}','#4F8A5B',1.7)+f'<circle cx="{x}" cy="{90-h-2}" r="4" fill="{c}"/><circle cx="{x}" cy="{90-h-2}" r="1.500" fill="#FFE27A"/>' for x,h,c in[(26,24,'#E5688A'),(38,32,'#F2A33C'),(82,34,'#B490CF'),(95,24,'#E5688A')])
 +P('M52 92V66Q60 58 68 66V92Z','#FFFFFF',opacity='.9')+ln('M52 92V66Q60 58 68 66V92M60 62V92','#5B8F88',1.8)+'<circle cx="57.500" cy="79" r="1.100" fill="#5B8F88"/>'
 +ln('M14 92V52Q14 26 60 22Q106 26 106 52V92M14 54H106M32 92V31M88 92V31M60 22V58','#5B8F88',1.8)+P('M10 90H110V95H10Z','#C98A5A')+'<circle cx="60" cy="19" r="2.600" fill="#F2B233"/>')
# planetario
est=lambda x,y,s,c:P(f'M{x} {y-s}Q{x} {y} {x+s} {y}Q{x} {y} {x} {y+s}Q{x} {y} {x-s} {y}Q{x} {y} {x} {y-s}Z',c)
pla=('<circle cx="100" cy="22" r="10" fill="#FFE9B8"/><circle cx="104" cy="19" r="8.500" fill="#F1ECFA"/>'+''.join(est(x,y,r,c) for x,y,r,c in[(16,18,4,'#F2B233'),(40,10,3,'#8E86E8'),(74,12,3.5,'#E5688A'),(28,34,2.5,'#5DA9A0'),(90,42,2.5,'#F2B233')])
 +P('M0 72Q30 58 62 70T120 64V104H0Z','#C5C7E4')+piso('#B4B7DB','#9EA2CE')
 +P('M22 66Q22 28 60 28Q98 28 98 66Z','#6A71BE')+P('M60 28Q98 28 98 66H66Q80 46 60 28Z','#535AA6')+P('M52 29Q60 27 68 29L66 66H54Z','#2F3570')+el(60,45,4,4,'#FFE27A')+ln('M50 49Q60 41 70 45','#F2B9C8',1.6)
 +ln('M36 40Q42 34 48 32','#B9BEEB',2.4)+P('M18 66H102V72H18Z','#F6EBD8')+P('M24 72H96V93H24Z','#FBF4E6')+P('M70 72H96V93H70Z','#EBDDC4')+P('M53 78q7 -6 14 0v15h-14Z','#5B4A78')+P('M30 77h9v9h-9ZM43 77h6v9h-6ZM72 77h6v9h-6ZM82 77h9v9h-9Z','#FFD98A')
 +''.join(f'<circle cx="{x}" cy="89" r="2.200" fill="#E8B892"/><path d="M{x-2.8} 99q0 -8 2.800 -8t2.800 8Z" fill="{c}"/>' for x,c in[(12,'#E5688A'),(18.5,'#F2B233'),(108,'#46A38F')]))
TS=dict(reloj=rel,invernadero=inv,planetario=pla,bazar=baz,trajinera=tra,archipielago=arc,talavera=tal,panal=pan,hacienda=hac)
C=dict(
reloj=(['#6878C0','#36448F','#D3D9F2'],['#FFFFFF','#CDD4EE','#F7F8FD'],['#E7EAF7','#C5CCE4','#FAFBFE'],['#FEFDF9','#F6F0E4','#E6DBC6'],'#D6C8AA',['#D5DBF2','#FBE4BC','#CFE4D3'],'#36448F','#5463AD','#B9603F'),
invernadero=(['#6BA77A','#2C6A44','#CFE8D3'],['#FFFFFF','#C6E1CC','#F4FBF5'],['#E4F2E7','#C0DAC6','#F9FCF9'],['#FBFEFC','#E9F6F0','#CBE7DD'],'#A9D3C2',['#C5E8DD','#FBE3B8','#F6D2DC'],'#2C6A44','#4A8C62','#C06A2E'),
planetario=(['#7F78C8','#453D92','#DAD6F3'],['#FFFFFF','#D3CFEE','#F8F7FD'],['#EBE9F8','#CAC6E4','#FBFAFE'],['#FBFAFE','#EEECF9','#D8D4EE'],'#BDB7DE',['#D5D1F0','#FBE2B6','#F5D0DC'],'#453D92','#6A61B8','#C0567E'),
bazar=(['#DD8049','#9A4417','#FADBC6'],['#FFFFFF','#F0D3C0','#FFF9F5'],['#F9EADF','#E0C8B8','#FEFAF7'],['#FDFDFE','#F1F3FA','#DCE1F0'],'#C4CBE2',['#D8DEF0','#FBE3BB','#CDE6DC'],'#9A4417','#C4622B','#46A38F'),
trajinera=(['#4BA294','#17685B','#C6E8E1'],['#FFFFFF','#C4E2DC','#F4FBF9'],['#E2F2EE','#BED9D3','#F8FCFB'],['#FDFEFA','#EAF5EE','#C8E4E6'],'#A6D3D3',['#C4E6E8','#FBD8C5','#FBE7B4'],'#17685B','#2E8A7B','#C9572A'),
archipielago=(['#6B7BCB','#38479A','#D5DBF4'],['#FFFFFF','#CFD6EF','#F7F8FD'],['#E8EBF8','#C7CEE6','#FAFBFE'],['#F8FDFE','#DFF4F7','#B5E1E9'],'#8FCFDA',['#BCE6ED','#F9E6B8','#F8D5C2'],'#38479A','#5666BA','#C4622B'),
talavera=(['#5B8DC4','#264F86','#C9DBEF'],['#FFFFFF','#C9D8EA','#F5F9FD'],['#E5EDF6','#C1D0E1','#F9FBFD'],['#FEFDF8','#F6F0E0','#EADFC6'],'#D9CAA8',['#CFE0F2','#FBE6BC','#F6D3C4'],'#264F86','#3E6FB0','#C2683F'),
panal=(['#E0A634','#8A5A0B','#FBE7B8'],['#FFFFFF','#F0DDB4','#FFFBF1'],['#FBF1DA','#E2D0A9','#FEFBF4'],['#FCFEF8','#EFF5E1','#DAE7C2'],'#C3D4A4',['#DDEBC4','#FCE5A9','#D3E4EC'],'#8A5A0B','#B97F1B','#5E8F4E'),
hacienda=(['#D98458','#96431F','#F8D9C6'],['#FFFFFF','#EFD0BD','#FEF8F4'],['#F8E8DE','#DEC5B7','#FDF9F6'],['#FCFBFE','#F1EEF6','#DCD8E8'],'#C6C1D8',['#DAD8EA','#FBDDBB','#CFE0D8'],'#96431F','#C2683F','#6B6294'))
def pone(TS,C):
  a=open(R+'app.js').read();c=open(R+'estilo.css').read();a=re.sub(r"^TEMA\.("+'|'.join(TS)+r")=.*\n",'',a,flags=re.M);c=re.sub(r"^\[data-tema=("+'|'.join(TS)+r")\] .*\n",'',c,flags=re.M);n=s=''
  for t,cosa in TS.items():
    h,ah,pr,ma,ola,ar,bo,g1,g2=C[t];n+=T(t,h,ah,pr,ma,ola,[[ar[0],0,.6,44],[ar[1],50,.55,30],[ar[2],86,.45,38]],cosa);rgb=','.join(str(int(bo[i:i+2],16)) for i in(1,3,5))
    s+=f'[data-tema={t}] #camino,[data-tema={t}] #clase{{--aro:#F2C27C;--boton:{bo};--g1:{g1};--g2:{g2};--a0:{ma[0]};--linea:color-mix(in srgb,{bo} 13%,#fff);--sombra:rgba({rgb},.1)}}\n'
  i=a.index('TEMA.cristal=');open(R+'app.js','w').write(a[:i]+n+a[i:]);i=c.index('[data-tema=represa] #camino');open(R+'estilo.css','w').write(c[:i]+s+c[i:])
if __name__=='__main__': pone(TS,C)
