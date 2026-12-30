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
# muelle con red y barca
mue=('<circle cx="22" cy="20" r="9" fill="#FFD98A"/>'+nub(92,18,.75)+P('M0 50L30 36L58 50L88 34L120 52V60H0Z','#A9C9C0')+P('M0 56H120V104H0Z','#A7DCE6')+P('M0 72Q60 67 120 72V104H0Z','#83C7D6')+P('M0 90Q60 85 120 90V104H0Z','#66B3C6')
 +P('M0 78H58V84H0Z','#C79A6B')+''.join(r2(x,84,4,16,'#9A7650') for x in(6,28,48))+ln('M10 78V74M22 78V74M34 78V74M46 78V74','#A67F52',2)
 +P('M6 78V60H26V78Z','#F6E3C5')+P('M3 61L16 50L29 61Z','#D9713A')+P('M12 67h7v11h-7Z','#5B8FA8')+'<circle cx="40" cy="67" r="3" fill="#E8B892"/>'+P('M35.500 78q0 -9 4.500 -9t4.500 9Z','#3F8E88')+ln('M43 70L74 46M74 46V64','#8A6B4C',1.4)
 +P('M68 64h12l-3 10h-6Z','none',stroke='#5B7F9A',stroke_width=1.2)+ln('M70 67H78M71 70.500H77M72 64V74M76 64V74','#5B7F9A',.8)+el(74,72,2.6,1.3,'#F2B233')
 +P('M80 84H116L108 95H88Z','#D9713A')+P('M80 84H116L114.500 87H82Z','#F6E3C5')+ln('M98 84V56','#8A6B4C',2)+P('M100 58L114 80H100Z','#FFFFFF')+P('M96 60L86 80H96Z','#F3DDC0')
 +ln('M60 98q5 -3 10 0t10 0M4 100q4 -2 8 0t8 0','#DFF4F8',1.5))
# oficina de correos
cor=('<circle cx="100" cy="18" r="8" fill="#FBD98A"/>'+nub(24,18,.75)+P('M0 68Q30 54 62 66T120 60V104H0Z','#CBDDC6')
 +P('M22 40H98V92H22Z','#F3D3B0')+P('M70 40H98V92H70Z','#E7C096')+P('M18 34H102V42H18Z','#B9503F')+P('M46 22H74V36H46Z','#F9E3C8')+P('M42 23L60 10L78 23Z','#B9503F')+'<circle cx="60" cy="28" r="4.500" fill="#fff" stroke="#B9503F" stroke-width="1.500"/>'+ln('M60 28V25.500M60 28L62 29','#5B4436',1.2)
 +''.join(P(f'M{x} 50h11v14h-11Z','#86B4C8')+ln(f'M{x+5.5} 50v14M{x} 57h11','#fff',1.2) for x in(28,81))+P('M50 92V60Q60 50 70 60V92Z','#7C4A3A')+P('M60 55V92H70V60Q65.500 55 60 55Z','#69392B')
 +P('M44 44H76V50H44Z','#FFF6E6')+ln('M48 47H72','#B9503F',1.6)+piso('#DCCFB6','#C9B898')
 +P('M8 74Q8 68 14 68Q20 68 20 74V90H8Z','#C8433A')+r2(10,74,8,2,'#7E211C')+r2(12.5,90,3,8,'#8A5A3C')
 +''.join(f'<g transform="translate({x} {y}) rotate({a})">'+r2(-6,-4,12,8,'#FFFFFF',1)+ln('M-6 -4L0 1L6 -4','#C9A27A',1)+'</g>' for x,y,a in[(30,20,-12),(92,30,14),(12,52,8)])
 +f'<circle cx="106" cy="86" r="2.600" fill="#E8B892"/>'+P('M102.500 98q0 -9.500 3.500 -9.500t3.500 9.500Z','#3E6FB0')+r2(109,90,5,5,'#C79A6B'))
# mina con carrito
min_=('<circle cx="98" cy="20" r="8" fill="#FFD98A"/>'+nub(26,16,.7)+P('M0 104V60L18 40L34 52L56 18L80 46L94 36L120 64V104Z','#B79A86')+P('M56 18L80 46L94 36L120 64V104H66L50 60Z','#A08271')+P('M56 18L64 28L57 32L50 27Z','#FFFFFF')
 +P('M34 94V66Q34 50 52 50Q70 50 70 66V94Z','#4A3A44')+ln('M33 95V66Q33 49 52 49Q71 49 71 66V95','#9A6B42',4.5)+ln('M34 62H70','#9A6B42',3)+'<circle cx="52" cy="58" r="2.400" fill="#FFE27A"/>'
 +''.join(P(f'M{x} {y}l4 -7l4 7l-4 4Z',c)+P(f'M{x+4} {y-7}l4 7l-4 4Z','#000',opacity='.12') for x,y,c in[(8,72,'#5DB6C9'),(16,80,'#8E86E8'),(94,66,'#5DB6C9'),(102,74,'#F0A93C'),(84,54,'#8E86E8')])
 +piso('#C9B79F','#B5A187')+ln('M40 98H120M48 103H120','#7A6A5E',2)+''.join(ln(f'M{x} 96L{x+4} 104','#8A6B4C',2) for x in range(48,118,10))
 +P('M74 78H104L99 93H79Z','#5E7F9C')+P('M90 78H104L99 93H90Z','#4C6A85')+'<circle cx="83" cy="96" r="3.600" fill="#3B4458"/><circle cx="96" cy="96" r="3.600" fill="#3B4458"/>'+''.join(P(f'M{x} 78l3.500 -6l3.500 6Z',c) for x,c in[(77,'#5DB6C9'),(83,'#F0A93C'),(89,'#8E86E8'),(95,'#5DB6C9')]))
# laberinto de setos
lab=('<circle cx="100" cy="18" r="8" fill="#FBD98A"/>'+nub(26,18,.7)+P('M0 58Q30 44 60 56T120 50V104H0Z','#CFE2C2')+P('M6 96L22 48H98L114 96Z','#EBDDBB')
 +''.join(ln(d,'#5E9A62',w)+ln(d,'#7DB57C',w*.45) for d,w in[('M22 50H54M66 50H98',4.5),('M21 52L8 94M99 52L112 94',5),('M8 95H52M68 95H112',6),('M32 60H60V70M72 60H90',4.8),('M28 72H48M60 71H78V82M90 60L94 80',5.2),('M24 84H40M52 82H66M78 83H96',5.6)])
 +P('M55 40H65V52H55Z','#F6E3C5')+P('M52 41L60 32L68 41Z','#C8506E')+ln('M60 32V22','#8A6B4C',1.6)+P('M60 22h11l-3 3.500l3 3.500h-11Z','#F2B233')
 +ln('M60 93V88Q60 86 56 86H46V78H54V65H66V54','#C8506E',1.700).replace('/>',' stroke-dasharray=".1 4"/>')+'<circle cx="60" cy="89" r="2.600" fill="#E8B892"/>'+P('M56.500 101q0 -10 3.500 -10t3.500 10Z','#5B6CC4')
 +''.join(f'<circle cx="{x}" cy="{y}" r="1.700" fill="{c}"/>' for x,y,c in[(14,86,'#E5688A'),(104,84,'#F2B233'),(36,59,'#F6EBD2'),(86,82,'#E5688A')]))
# plaza de ajedrez
pie=lambda x,y,s,c,c2,k:f'<g transform="translate({x} {y}) scale({s})">'+el(0,0,6,2,c2)+P('M-5 -1L-2.500 -10H2.500L5 -1Z',c)+P('M0 -10H2.500L5 -1H0Z',c2)+(f'<circle cx="0" cy="-13" r="3.600" fill="{c}"/>' if k==0 else P('M-4 -10V-17H-2V-15H-.8V-17H.8V-15H2V-17H4V-10Z',c) if k==1 else P('M-3.500 -10L-5 -17L-2 -14L0 -19L2 -14L5 -17L3.500 -10Z',c)+f'<circle cx="0" cy="-20" r="1.300" fill="#F2B233"/>')+'</g>'
aje=('<circle cx="22" cy="20" r="8" fill="#FBD98A"/>'+nub(94,18,.75)+P('M0 60L26 46L48 58L76 42L120 60V104H0Z','#C9D4E6')
 +''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x,y,r,c in[(8,58,9,'#7FAE74'),(18,56,8,'#93BF89'),(104,56,9,'#7FAE74'),(114,58,8,'#93BF89')])
 +P('M22 60H98L118 100H2Z','#F4E7CF')
 +''.join(P(f'M{60+(c-2.5)*(12.7+r*1.65):.1f} {60+r*8}L{60+(c-1.5)*(12.7+r*1.65):.1f} {60+r*8}L{60+(c-1.5)*(12.7+(r+1)*1.65):.1f} {68+r*8}L{60+(c-2.5)*(12.7+(r+1)*1.65):.1f} {68+r*8}Z','#C78F6B') for r in range(5) for c in range(-0,6) if (r+c)%2==0 and c<6 and -3<=c-2.5<=2.6)
 +pie(36,71,.95,'#5B4A6E','#46385A',1)+pie(63,70,1.05,'#5B4A6E','#46385A',2)+pie(86,73,.9,'#5B4A6E','#46385A',0)+pie(26,94,1.15,'#FFFFFF','#DCD3C6',0)+pie(52,95,1.25,'#FFFFFF','#DCD3C6',2)+pie(80,93,1.15,'#FFFFFF','#DCD3C6',1)+pie(103,96,1.1,'#FFFFFF','#DCD3C6',0))
# telar: hilos que siguen un patrón
tel=('<circle cx="100" cy="16" r="7" fill="#FBD98A"/>'+nub(22,16,.65)+P('M0 70Q34 58 64 70T120 64V104H0Z','#E3D6EA')+piso('#E8DAC2','#D6C5A6')
 +r2(16,24,6,72,'#A6764C')+r2(98,24,6,72,'#A6764C')+r2(12,20,96,7,'#B98557',3)+r2(14,82,92,6,'#B98557',3)
 +''.join(ln(f'M{26+i*4.25:.1f} 27V82','#F3E9D8',1.2) for i in range(17))
 +''.join(r2(25,79-i*4,70,4,c,0) for i,c in enumerate(['#A3435C','#F2B233','#A3435C','#3F8E88','#F6EBD2','#3F8E88','#A3435C']))
 +''.join(P(f'M{x} 64l4 -4l4 4l-4 4Z','#F2B233')+P(f'M{x+8} 72l3 -3l3 3l-3 3Z','#F6EBD2') for x in range(28,88,14))
 +P('M40 46Q50 42 62 46Q50 50 40 46Z','#C79A6B')+ln('M62 46Q80 44 95 50','#A3435C',1.6)+r2(22,53,76,3,'#8A5A3C',1.5)
 +''.join(f'<circle cx="{x}" cy="98" r="4.600" fill="{c}"/>'+ln(f'M{x-3} 96.500q3 -2 6 0M{x-3.5} 99q3.500 -2 7 0','#fff',.8) for x,c in[(30,'#A3435C'),(42,'#3F8E88'),(54,'#F2B233')])
 +'<circle cx="84" cy="90" r="2.800" fill="#E8B892"/>'+P('M84 87.200q-4 0 -3.500 5q-2 -6 3.500 -7q5.500 1 3.500 7q.5 -5 -3.500 -5Z','#4A3328')+P('M79 103q0 -10 5 -10t5 10Z','#5B6CC4'))
# balanza en la plaza
bal=('<circle cx="98" cy="20" r="8" fill="#FBD98A"/>'+nub(26,18,.75)+P('M0 62Q32 48 62 60T120 54V104H0Z','#D9CFE8')+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x,y,r,c in[(8,68,9,'#8FB98A'),(19,72,7,'#7FAE74'),(112,66,9,'#8FB98A'),(101,71,7,'#7FAE74')])+piso('#E6DCCB','#D3C6B0')
 +P('M44 92H76V96H44Z','#8C7AA6')+P('M50 86H70V92H50Z','#A594BF')+P('M57.500 30H62.500V86H57.500Z','#B98557')+P('M60 30H62.500V86H60Z','#9E6E45')+'<circle cx="60" cy="27" r="4.200" fill="#F2B233"/>'
 +'<g transform="rotate(-6 60 34)">'+ln('M26 34H94','#8A5A3C',3.4)+'<circle cx="26" cy="34" r="2.200" fill="#F2B233"/><circle cx="94" cy="34" r="2.200" fill="#F2B233"/></g>'
 +ln('M26 37.500L15 62M26 37.500L37 62M94 30.500L83 55M94 30.500L105 55','#8C7AA6',1.3)
 +P('M12 62H40Q37 71 26 71Q15 71 12 62Z','#7A5AA0')+P('M26 62H40Q37 71 26 71Z','#664A8A')+P('M80 55H108Q105 64 94 64Q83 64 80 55Z','#D9794A')+P('M94 55H108Q105 64 94 64Z','#C0653A')
 +'<circle cx="21" cy="57.500" r="4.500" fill="#5DA9A0"/><circle cx="30.500" cy="57.500" r="4.500" fill="#5DA9A0"/><circle cx="26" cy="50" r="4.500" fill="#4A918A"/><circle cx="90" cy="50.500" r="4.500" fill="#F2B233"/><circle cx="98.500" cy="50.500" r="4.500" fill="#E09A1E"/>'
 +''.join(f'<circle cx="{x}" cy="90" r="2.200" fill="#E8B892"/><path d="M{x-2.8} 100q0 -8 2.800 -8t2.800 8Z" fill="{c}"/>' for x,c in[(30,'#D9694A'),(37,'#5B6CC4'),(90,'#46A38F')]))
# jardines gemelos: iguales, menos el riego
def jar(x,h,c): return P(f'M{x} 78H{x+42}V90H{x}Z','#A6764C')+P(f'M{x} 78H{x+42}V81H{x}Z','#6B4A33')+''.join(ln(f'M{x+6+i*7.5:.1f} 78V{78-h[i]}','#4F8A5B',1.7)+el(x+3.5+i*7.5,78-h[i]*.45,3,1.7,'#6FA36A',transform=f'rotate(25 {x+3.5+i*7.5:.1f} {78-h[i]*.45:.1f})')+f'<circle cx="{x+6+i*7.5:.1f}" cy="{78-h[i]-1.5}" r="{2.2+h[i]*.07:.1f}" fill="{c}"/><circle cx="{x+6+i*7.5:.1f}" cy="{78-h[i]-1.5}" r="1.100" fill="#FFE27A"/>' for i in range(5))
gem=('<circle cx="60" cy="20" r="9" fill="#FFE0A0"/>'+nub(22,24,.7)+nub(100,20,.6)+P('M0 66Q30 52 60 62T120 56V104H0Z','#CFE3C4')+P('M50 58L60 48L70 58V78H50Z','#F7E3C6')+P('M60 48L70 58V78H60Z','#EBD0A8')+P('M47 59L60 45L73 59L70 61L60 50.500L50 61Z','#B9603F')+P('M56.500 66h7v12h-7Z','#8A5A3C')+piso('#B9D6A8','#A3C592')
 +jar(6,[12,15,11,14,12],'#E5688A')+jar(72,[24,28,22,27,24],'#E5688A')
 +P('M97 27q-1 -5 5 -6h9v9h-9q-5 1 -5 -3Z','#5B8FD0')+ln('M97 26L90 32','#5B8FD0',2)+ln('M111 23q5 2 0 6','#4A7AB8',1.6)+ln('M88 34v4M84 37v4M92 38v4M80 41v3','#8CC4E6',1.600)
 +ln('M60 80V100','#F4E7CF',3).replace('/>',' stroke-dasharray=".1 5"/>')
 +''.join(f'<circle cx="{x}" cy="90" r="2.200" fill="#E8B892"/><path d="M{x-2.8} 100q0 -8 2.800 -8t2.800 8Z" fill="{c}"/>' for x,c in[(53,'#F2B233'),(67,'#7A5AA0')]))
# cauces: varios ríos que se juntan
cau=('<circle cx="24" cy="18" r="8" fill="#FBD98A"/>'+nub(88,16,.7)+P('M0 46L22 22L40 42L60 16L82 42L100 26L120 46V60H0Z','#B9B2D6')+P('M60 16L70 28L64 31L60 27L55 31L50 28ZM22 22L29 30L22 33L15 30ZM100 26L107 33L100 36L94 32Z','#FFFFFF')+P('M60 16L82 42L88 60H60Z','#000',opacity='.05')
 +P('M0 52Q30 44 60 50T120 48V104H0Z','#C6DDB4')+P('M0 78Q30 72 60 76T120 74V104H0Z','#AECD9C')
 +ln('M20 48Q30 60 50 68Q60 74 60 104','#7FC3DC',7)+ln('M60 46Q56 56 60 68V104','#7FC3DC',6)+ln('M102 48Q90 62 70 70Q60 76 60 104','#7FC3DC',7)+P('M52 104Q55 84 54 74H66Q65 84 72 104Z','#7FC3DC')+ln('M24 53Q34 62 50 69M97 54Q88 62 72 69M60 78V88M57 92V99M64 90V100','#C9E9F3',1.500)
 +''.join(P(f'M{x} {y}l5.500 -14l5.500 14Z',c)+P(f'M{x+1} {y-6}l4.500 -12l4.500 12Z',c) for x,y,c in[(6,74,'#5E8F6A'),(16,82,'#4F7F5C'),(98,72,'#5E8F6A'),(106,82,'#4F7F5C'),(34,58,'#6FA077'),(78,57,'#6FA077')])
 +ln('M40 90Q60 80 80 90','#A6764C',3.400)+ln('M40 86Q60 76 80 86M46 88V83M53 85V80M67 85V80M74 88V83','#B98557',1.500)+f'<circle cx="60" cy="75.500" r="2.200" fill="#E8B892"/><path d="M57.200 85.500q0 -8 2.800 -8t2.800 8Z" fill="#D9694A"/>')
# carrusel: siempre vuelve al mismo lugar
cab=lambda x,y,c,s=1:ln(f'M{x} 44V82','#E9C46A',1.500)+f'<g transform="translate({x} {y}) scale({s} 1)">'+P('M-8 0Q-8 -5 -2 -5H3L6 -11L10 -9L9 -6L7 -5Q7 1 4 2H-5Z',c)+ln('M-5 2L-7 8M-2 2L-1 8M3 2L6 7','%s'%c,1.900)+P('M-3 -5.500H3V-2H-3Z','#F2B233')+ln('M-8 -1Q-11 1 -10 5','#F6EBD2',1.600)+'</g>'
car=('<circle cx="20" cy="20" r="8" fill="#FBD98A"/>'+nub(98,18,.7)+P('M0 66Q30 54 60 64T120 58V104H0Z','#CFE0EE')+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x,y,r,c in[(6,74,8,'#8FB98A'),(114,72,9,'#8FB98A'),(105,77,6,'#7FAE74')])+piso('#E4DCC9','#D2C7AF')
 +P('M55 42H65V84H55Z','#F6EBD8')+P('M60 42H65V84H60Z','#E7D5B8')+cab(28,66,'#FFFFFF')+cab(46,72,'#C98A5A')+cab(76,66,'#8FA6D8')+cab(94,72,'#FFFFFF')
 +P('M14 40Q60 52 106 40L106 46Q60 58 14 46Z','#F2B233')+P('M14 40L60 14L106 40Q60 52 14 40Z','#D8E6F4')+''.join(P(d,'#2F6FA3') for d in('M60 14L29 42.800Q22 41.800 14 40Z','M60 14L60 46Q51 46 44 45Z','M60 14L91 42.800Q84 44 76 45Z'))+'<circle cx="60" cy="12" r="2.600" fill="#F2B233"/>'
 +''.join(f'<circle cx="{14+i*11.5:.1f}" cy="{45.5+5.2*(1-((i-4)/4)**2):.1f}" r="1.300" fill="#FFFFFF"/>' for i in range(9))+P('M14 83Q60 92 106 83V89Q60 99 14 89Z','#2F6FA3')+P('M14 83Q60 76 106 83Q60 92 14 83Z','#F6EBD8',opacity='.55')
 +f'<circle cx="112" cy="90" r="2.200" fill="#E8B892"/><path d="M109.200 100q0 -8 2.800 -8t2.800 8Z" fill="#D9694A"/>')
# estaciones: el mismo árbol cuatro veces
def arb(x,k):
  cs=[('#F2A9BE','#F7C6D3'),('#6FA36A','#8DBB7E'),('#E08A3C','#EDA95A'),('#DCE6EE','#F4F8FB')][k];return el(x,88,12,2.4,'#000',opacity='.08')+P(f'M{x-2.2} 88L{x-1.4} 60H{x+1.4}L{x+2.2} 88Z','#8A6B4C')+ln(f'M{x} 70L{x-6} 60M{x} 66L{x+6} 56','#8A6B4C',1.500)+''.join(f'<circle cx="{x+a}" cy="{y}" r="{r}" fill="{cs[b]}"/>' for a,y,r,b in[(-6,56,7.5,0),(6,54,8,0),(0,47,8.5,1),(-2,57,6,1)])
esc=('<circle cx="42" cy="18" r="8" fill="#FBD98A"/>'+nub(18,24,.6)+nub(98,16,.75)+P('M0 66Q30 54 60 64T120 58V104H0Z','#D5E3EC')
 +P('M0 84Q15 80 30 83V104H0Z','#D3E6B9')+P('M30 83Q45 80 60 82V104H30Z','#A9CF98')+P('M60 82Q75 80 90 83V104H60Z','#EBCF9A')+P('M90 83Q105 80 120 84V104H90Z','#F1F6FA')
 +arb(16,0)+arb(45,1)+arb(75,2)+arb(105,3)
 +''.join(f'<circle cx="{x}" cy="{y}" r="1.300" fill="{c}"/>' for x,y,c in[(7,76,'#F2A9BE'),(24,81,'#F2A9BE'),(66,78,'#E08A3C'),(84,84,'#D9694A'),(70,90,'#E08A3C'),(94,74,'#FFFFFF'),(114,78,'#FFFFFF'),(100,38,'#FFFFFF'),(112,44,'#FFFFFF')])
 +ln('M4 97H116','#2F6FA3',2.200).replace('/>',' stroke-dasharray=".1 6"/>')+f'<circle cx="54" cy="88" r="2.200" fill="#E8B892"/><path d="M51.200 98q0 -8 2.800 -8t2.800 8Z" fill="#5B6CC4"/>')
# mareas: la luna sube y baja el agua, y una regla la mide
mar_=('<circle cx="92" cy="22" r="11" fill="#FFF1C9"/><circle cx="88" cy="19" r="2" fill="#F3DD9F"/><circle cx="96" cy="25" r="2.600" fill="#F3DD9F"/>'+nub(26,18,.7)+P('M0 58L20 44L40 56L58 46L76 58V66H0Z','#A9BCD8')
 +P('M0 62H120V104H0Z','#A5D3E4')+P('M0 72Q15 66 30 72T60 72T90 72T120 72V104H0Z','#7DBBD6')+P('M0 84Q15 78 30 84T60 84T90 84T120 84V104H0Z','#5BA3C6')+P('M0 96Q15 91 30 96T60 96T90 96T120 96V104H0Z','#4590B6')
 +P('M76 62L96 54L120 58V104H92Q82 84 76 62Z','#C9B79C')+P('M96 54L120 58V104H104Q94 80 96 54Z','#B3A083')+P('M90 38H106V57H90Z','#FFFFFF')+P('M98 38H106V57H98Z','#E3EAF1')+P('M87 39L98 29L109 39Z','#C9572A')+P('M95 46h6v11h-6Z','#2F6FA3')
 +P('M30 34H37V92H30Z','#FFFFFF')+P('M34 34H37V92H34Z','#DCE4EC')+''.join(r2(30,38+i*8,7,4,'#D9694A',0) for i in range(6))+P('M29 31H38V35H29Z','#2F6FA3')
 +ln('M42 74q4 -3 8 0M20 86q4 -3 8 0M60 90q4 -3 8 0','#D6EEF6',1.500)+P('M50 80H70L66 87H54Z','#B9603F')+P('M59 60V79H60.500V60Z','#8A5A3C')+P('M61.500 61L71 77H61.500Z','#FFFFFF')+P('M58 64L51 77H58Z','#F2B233'))
# molino con sus costales
gen=lambda x,y,c:f'<circle cx="{x}" cy="{y}" r="2.200" fill="#E8B892"/><path d="M{x-2.8} {y+10}q0 -8 2.800 -8t2.800 8Z" fill="{c}"/>'
mol=('<circle cx="22" cy="20" r="8" fill="#FBD98A"/>'+nub(98,16,.7)+P('M0 64Q32 50 62 62T120 56V104H0Z','#E3DDB0')+''.join(ln(f'M{x} {70+(x%3)}q3 -6 0 -11M{x} {70+(x%3)}q-3 -5 -1 -9','#D9A93C',1.500) for x in range(6,40,5))+piso('#D9CBA0','#C7B687')
 +P('M52 92L57 44H79L84 92Z','#FBF4E6')+P('M70 44H79L84 92H72Z','#E9DDC6')+P('M54 45Q68 26 82 45Z','#A65A2C')+P('M68 32Q78 35 82 45H68Z','#8C4820')+P('M62 76q6 -8 12 0v16h-12Z','#8A5A3C')+P('M64 56h8v8h-8Z','#86B4C8')
 +'<g transform="translate(68 42) rotate(20)">'+''.join(f'<g transform="rotate({a})">'+P('M-1 0H1V-32H-1Z','#8A5A3C')+P('M1 -8H9V-31H1Z','#FFFFFF')+ln('M1 -14H9M1 -20H9M1 -26H9M5 -8V-31','#D8C7A8',.8)+'</g>' for a in(0,90,180,270))+'<circle r="3" fill="#F2B233"/></g>'
 +''.join(P(f'M{x} {y}q-3 -12 3 -13h7q6 1 3 13Z',c)+ln(f'M{x+3} {y-13}h7','#A6764C',1.600) for x,y,c in[(90,94,'#E6D3AC'),(103,94,'#D9C294'),(97,82,'#EEDFBE')])+gen(38,88,'#D9694A')+gen(30,90,'#5B6CC4'))
# tianguis: puestos con toldos
def pues(x,y,s,c,fr): return f'<g transform="translate({x} {y}) scale({s})">'+P('M-15 0H15V13H-15Z','#C79A6B')+P('M-15 0H15V3H-15Z','#A6764C')+r2(-15,-20,1.800,20,'#8A6B4C')+r2(13.2,-20,1.800,20,'#8A6B4C')+''.join(P(f'M{-18+i*6} -30L{-18+i*6} -20Q{-15+i*6} -16.500 {-12+i*6} -20V-30Z',c if i%2==0 else '#FFFFFF') for i in range(6))+P('M-18 -30H18V-28H-18Z','#000',opacity='.08')+''.join(f'<circle cx="{-11+i*4.4:.1f}" cy="-2.200" r="2.500" fill="{fr[i%len(fr)]}"/>' for i in range(6))+''.join(f'<circle cx="{-8.8+i*4.4:.1f}" cy="-5.800" r="2.300" fill="{fr[(i+1)%len(fr)]}"/>' for i in range(4))+'</g>'
tia=('<circle cx="98" cy="18" r="8" fill="#FBD98A"/>'+nub(24,16,.75)+P('M0 60Q30 48 60 58T120 52V104H0Z','#F3D9C0')+P('M4 44H24V62H4Z','#F7E3C6')+P('M96 40H116V60H96Z','#EBD0A8')+P('M50 34H70V60H50Z','#FBF0DC')+P('M47 34L60 22L73 34Z','#B9603F')+P('M56 46q4 -5 8 0v14h-8Z','#8A5A3C')+P('M9 50h4v5h-4ZM16 50h4v5h-4ZM101 46h4v5h-4ZM108 46h4v5h-4Z','#86B4C8')+piso('#E8D8BC','#D6C4A2')
 +pues(24,76,.95,'#D9694A',['#F2B233','#E08A3C'])+pues(60,74,1,'#3F8E88',['#7FB65A','#C8506E'])+pues(97,76,.95,'#5B6CC4',['#C8506E','#F2B233','#7FB65A'])+gen(42,90,'#5B6CC4')+gen(78,91,'#D9694A')+gen(84,92,'#F2B233'))
# patio de carga
cam=lambda x,y,c,c2:P(f'M{x} {y-17}H{x+22}V{y}H{x}Z','#FFFFFF')+P(f'M{x} {y-17}H{x+22}V{y-14}H{x}Z',c)+P(f'M{x+23} {y-12}H{x+30}L{x+34} {y-6}V{y}H{x+23}Z',c)+P(f'M{x+25.5} {y-10}H{x+29.300}L{x+31.8} {y-6}H{x+25.5}Z','#CFE6F2')+''.join(f'<circle cx="{x+q}" cy="{y+1}" r="3.200" fill="#3C4358"/><circle cx="{x+q}" cy="{y+1}" r="1.300" fill="#C9D0DE"/>' for q in(6,16,28))+P(f'M{x+5} {y-11}h12v4h-12Z',c2)
pat=('<circle cx="24" cy="18" r="8" fill="#FBD98A"/>'+nub(90,16,.75)+P('M0 58Q32 46 62 56T120 50V104H0Z','#CADDC2')+P('M8 40H112V74H8Z','#EDE3D2')+P('M4 34H116V42H4Z','#5F7F6B')+P('M8 40H112V44H8Z','#000',opacity='.05')+''.join(P(f'M{x} 50H{x+22}V74H{x}Z','#8FA79A')+''.join(r2(x,53+i*4,22,1.200,'#7C9588',0) for i in range(5)) for x in(14,49,84))
 +P('M49 50H71V74H49Z','#4A5A52')+''.join(r2(x,y,8,7,c,1) for x,y,c in[(51,67,'#D9A05B'),(60,67,'#C98A45'),(55,60,'#E3B276')])+P('M0 74H120V104H0Z','#CFC9BE')+P('M0 90H120V104H0Z','#BDB6A9')+ln('M4 90H116','#FFFFFF',1.200).replace('/>',' stroke-dasharray="7 6"/>')
 +cam(6,86,'#D9793A','#F2C27C')+cam(78,86,'#3F8571','#A9D8C5')+P('M48 82H66V84H48Z','#F2B233')+r2(50,73,9,9,'#D9A05B',1)+r2(60,75,6,7,'#C98A45',1)+gen(70,78,'#5B6CC4'))
# torre de control
tor=('<circle cx="96" cy="18" r="8" fill="#FBD98A"/>'+nub(24,20,.75)+nub(76,34,.5)+P('M0 66Q30 54 60 64T120 58V104H0Z','#CFE0D6')+P('M0 82H120V104H0Z','#B9C4CC')+P('M0 80Q60 76 120 80V86H0Z','#A8CDB2')+''.join(r2(x,93,10,2.200,'#FFFFFF',1) for x in range(6,116,18))
 +P('M46 50H60L63 84H43Z','#F2EEE6')+P('M54 50H60L63 84H55Z','#DDD6C9')+P('M36 34H70L64 50H42Z','#3F8571')+P('M39 37H67L62.500 48H43.500Z','#BFE6EE')+ln('M48 37L49 48M58 37L57 48','#3F8571',1.500)+P('M34 30H72V35H34Z','#2C6A56')+P('M42 26H64V30H42Z','#F2EEE6')+ln('M53 26V14','#8A97A6',1.600)+'<circle cx="53" cy="13" r="2.200" fill="#E5533D"/>'+P('M49 72q4 -5 8 0v12h-8Z','#2C6A56')
 +'<g transform="translate(94 62) rotate(-14)">'+P('M-16 0Q-16 -4 -10 -4H10Q17 -3 19 0Q17 3 10 3H-10Q-16 3 -16 0Z','#FFFFFF')+P('M-16 -1L-20 -10H-15L-9 -3Z','#E0793A')+P('M-2 0L-9 10H-4L7 0Z','#E9EEF2')+''.join(f'<circle cx="{x}" cy="-1" r=".9" fill="#5B8FD0"/>' for x in range(-6,13,3))+'</g>'+ln('M66 74Q74 70 78 67','#DCE6EC',1.500)
 +P('M8 74H30V84H8Z','#E6B98A')+P('M6 70H32V75H6Z','#C2683F')+gen(84,88,'#F2B233'))
# lanzadera
lan=('<circle cx="22" cy="20" r="8" fill="#FBD98A"/>'+nub(96,22,.7)+nub(30,38,.45)+P('M0 68Q30 58 60 66T120 60V104H0Z','#D5D9EC')+piso('#C3C9E2','#AEB6D6')
 +''.join(ln(d,'#C2683F',w) for d,w in[('M78 88V26M90 88V26',2.200),('M78 88L90 78L78 68L90 58L78 48L90 38L78 28',1.300),('M78 34H68M78 56H69',2)])+P('M75 22H93V27H75Z','#A6532F')
 +P('M52 34H68V78H52Z','#FFFFFF')+P('M60 34H68V78H60Z','#E3E8F2')+P('M52 34Q53 24 60 16Q67 24 68 34Z','#E0793A')+P('M60 16Q67 24 68 34H60Z','#C5622A')+'<circle cx="60" cy="46" r="4.500" fill="#5B8FD0"/><circle cx="60" cy="46" r="2.700" fill="#CFE6F2"/>'+P('M52 62L43 78H52ZM68 62L77 78H68Z','#5B6CC4')+P('M55 78H65L67 83H53Z','#6B7488')
 +P('M42 84H78V90H42Z','#8A93AC')+P('M38 90H82V95H38Z','#6F7894')+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" opacity=".9"/>' for x,y,r in[(44,86,4),(37,89,5),(30,92,3.6)])
 +P('M6 72H28V92H6Z','#F2EEE6')+P('M4 68H30V73H4Z','#5B6CC4')+P('M10 78h6v6h-6ZM19 78h6v6h-6Z','#BFE6EE')+gen(100,88,'#46A38F')+gen(107,89,'#D9694A'))
# astillero
ast=('<circle cx="98" cy="18" r="8" fill="#FBD98A"/>'+nub(26,16,.7)+P('M0 58L24 44L46 56L70 42L94 56L120 46V66H0Z','#A9C4C8')+P('M0 62H60V104H0Z','#D9CDB8')+P('M0 88H60V104H0Z','#C7B99F')+P('M60 66Q80 62 120 66V104H60Z','#8CCAD8')+P('M60 80Q75 76 90 80T120 80V104H60Z','#6BB3C6')+P('M60 93Q75 89 90 93T120 93V104H60Z','#4F9CB2')
 +ln('M14 88V18M22 88V18','#D98A2E',2.200)+ln('M14 28L22 38L14 48L22 58L14 68L22 78L14 88','#D98A2E',1.200)+ln('M8 20H66','#D98A2E',3)+ln('M18 20V10L56 20','#B9701E',1.200)+P('M12 12h12v8h-12Z','#B9701E')+ln('M52 21V44','#6B7488',1.200)+r2(46,44,12,8,'#5B6CC4',1)
 +P('M34 66H104L96 86H42Z','#C2503A')+P('M34 66H104L102 71H36Z','#FFFFFF')+P('M72 71H102L96 86H74Z','#000',opacity='.08')+P('M70 50H94V66H70Z','#F6EBD8')+P('M84 50H94V66H84Z','#E3D2B4')+P('M74 54h5v5h-5ZM82 54h5v5h-5Z','#86B4C8')+P('M78 38H87V50H78Z','#3F8571')+P('M78 41H87V44H78Z','#F2B233')
 +ln('M40 88L36 96M52 88L48 96','#8A6B4C',2.400)+gen(30,86,'#F2B233')+gen(10,90,'#5B6CC4'))
# rosa de los vientos en la plaza
bru=('<circle cx="20" cy="18" r="8" fill="#FBD98A"/>'+nub(96,16,.7)+P('M0 54Q30 42 60 52T120 46V104H0Z','#D6E3CB')+P('M4 40H26V60H4Z','#F7E3C6')+P('M92 38H116V58H92Z','#EBD0A8')+P('M2 36H28V41H2ZM90 34H118V39H90Z','#A8465A')+P('M8 46h5v6h-5ZM17 46h5v6h-5ZM97 44h5v6h-5ZM106 44h5v6h-5Z','#86B4C8')+P('M0 60Q60 52 120 60V104H0Z','#EADCC3')
 +el(60,80,46,19,'#D8C5A3')+el(60,79,44,17.500,'#F8F0E0')+el(60,79,37,14.500,'none').replace('/>',' stroke="#C9A66B" stroke-width="1.200"/>')
 +P('M60 79L52.500 75.500L60 63Z','#A8465A')+P('M60 79L67.500 75.500L60 63Z','#7E2F42')+P('M60 79L52.500 82.500L60 95Z','#E3B7BF')+P('M60 79L67.500 82.500L60 95Z','#C98F9B')+P('M60 79L52.500 75.500L22 79Z','#E9C46A')+P('M60 79L52.500 82.500L22 79Z','#D0A23F')+P('M60 79L67.500 75.500L98 79Z','#E9C46A')+P('M60 79L67.500 82.500L98 79Z','#D0A23F')+'<circle cx="60" cy="79" r="3" fill="#FFFFFF"/>'
 +''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#7FAE74"/>'+r2(x-1,y+4,2,7,'#8A6B4C') for x,y in[(38,54),(82,53)])+P('M57 32H63V54H57Z','#F6EBD8')+P('M54 28L60 18L66 28V33H54Z','#5E8FA8')+gen(28,64,'#5B6CC4')+gen(94,64,'#46A38F'))
# mirador con catalejo
mir=('<circle cx="92" cy="20" r="9" fill="#FFE0A0"/>'+nub(24,18,.7)+P('M0 52L22 34L42 50L66 28L90 50L108 38L120 48V70H0Z','#B7C6D9')+P('M66 28L74 36L68 39L60 36Z','#FFFFFF')+P('M0 62Q30 54 60 60T120 58V104H0Z','#C6DDB4')+P('M54 66Q74 62 78 70T104 78T120 74V82Q104 88 88 82T68 74T54 72Z','#8CCAD8')
 +''.join(P(f'M{x} {y}h{a}v{a*.8:.1f}h-{a}Z','#FBF0DC')+P(f'M{x-1.5} {y}L{x+a/2} {y-a*.6:.1f}L{x+a+1.5} {y}Z',c) for x,y,a,c in[(84,64,6,'#C2683F'),(94,66,5,'#A8465A'),(102,63,6,'#C2683F'),(72,60,5,'#5E8FA8')])
 +P('M0 74Q20 68 44 74Q56 78 58 90V104H0Z','#A8886A')+P('M0 74Q20 68 44 74Q56 78 58 84Q34 78 0 82Z','#7FAE74')+P('M30 80Q50 80 58 90V104H40Z','#000',opacity='.06')
 +ln('M6 78V66M20 75V63M34 75V63M46 78V67M4 68Q26 60 48 69','#8A5A3C',2)
 +ln('M28 74L22 88M28 74L34 88M28 74V88','#5B4A6E',1.800)+'<g transform="translate(28 71) rotate(-16)">'+P('M-9 -3H6V3H-9Z','#A8465A')+P('M6 -4H15V4H6Z','#C98F9B')+P('M-12 -2H-9V2H-12Z','#5B4A6E')+'</g>'+gen(14,77,'#F2B233')+gen(90,88,'#5B6CC4')+''.join(P(f'M{x} {y}l5 -13l5 13Z','#5E8F6A') for x,y in[(66,100),(76,97),(104,100)]))
# caminos vistos desde arriba, con sus marcas
mar2=lambda x,y,c:el(x,y+.5,3.4,1.300,'#000',opacity='.15')+P(f'M{x} {y}C{x-7} {y-9} {x-6.5} {y-17} {x} {y-17}S{x+7} {y-9} {x} {y}Z',c)+f'<circle cx="{x}" cy="{y-10.5}" r="2.600" fill="#FFFFFF"/>'
cmn=('<circle cx="22" cy="16" r="7" fill="#FBD98A"/>'+nub(94,14,.65)+P('M0 40Q30 30 60 38T120 34V104H0Z','#D8E8C8')+P('M0 40Q30 30 60 38L48 66L0 72Z','#C6DDB4')+P('M60 38T120 34V62L72 60Z','#EFE0B8')+P('M0 72L48 66L56 104H0Z','#E8D2A6')+P('M72 60L120 62V104H84Z','#B9D6A8')
 +''.join(ln(f'M{x} {76+i*7}q18 -2 {40} -4','#D9BE88',1.300) for i,x in enumerate((2,3,4,6)))+''.join(f'<circle cx="{x}" cy="{y}" r="3.200" fill="#7FAE74"/>' for x,y in[(92,70),(101,72),(110,70),(96,79),(106,81),(115,80),(100,89),(112,90)])
 +ln('M60 104Q58 80 64 62Q68 48 54 36','#FFFFFF',9)+ln('M0 62Q34 58 64 60T120 50','#FFFFFF',7)+ln('M60 104Q58 80 64 62Q68 48 54 36','#B9B2A6',6.500)+ln('M0 62Q34 58 64 60T120 50','#B9B2A6',5)+ln('M60 102Q58 80 64 62Q68 48 55 38M2 62Q34 58 60 60M68 60Q96 58 118 50','#FFFFFF',1).replace('/>',' stroke-dasharray="3 3.500"/>')
 +P('M16 48h10v8h-10Z','#FBF0DC')+P('M14 48L21 42L28 48Z','#C2683F')+P('M84 42h12v9h-12Z','#FBF0DC')+P('M82 42L90 35L98 42Z','#5E8FA8')
 +mar2(38,58,'#A8465A')+mar2(75,92,'#5B6CC4')+mar2(104,54,'#E0793A')+P('M57 84h6v9h-6Z','#D9694A')+P('M58 86h4v2.500h-4Z','#CFE6F2'))
TS=dict(molino=mol,tianguis=tia,patio=pat,torre=tor,lanzadera=lan,astillero=ast,brujula=bru,mirador=mir,caminos=cmn,balanza=bal,gemelos=gem,cauces=cau,carrusel=car,estaciones=esc,mareas=mar_,muelle=mue,correo=cor,mina=min_,laberinto=lab,ajedrez=aje,telar=tel,reloj=rel,invernadero=inv,planetario=pla,bazar=baz,trajinera=tra,archipielago=arc,talavera=tal,panal=pan,hacienda=hac)
C=dict(
molino=(['#C98A3C','#7E4C12','#F5DDB8'],['#FFFFFF','#EDD5B2','#FEF9F2'],['#F8ECDA','#DCC7A6','#FDFAF5'],['#FEFDF8','#F7F2E1','#E9DFBC'],'#D4C592',['#EFE3B4','#F7D3BC','#CFE2D3'],'#7E4C12','#A3681F','#A65A2C'),
tianguis=(['#D9775A','#8F3418','#F8D6C8'],['#FFFFFF','#EFCDC0','#FEF8F5'],['#F9E7E0','#DFC3B9','#FEFAF8'],['#FEFCF8','#F8F0E2','#EDDCC2'],'#DCC6A2',['#F8D6C2','#C9E4E0','#D8DBF2'],'#8F3418','#B4502F','#3F8E88'),
patio=(['#5F9C84','#235C46','#CBE5DA'],['#FFFFFF','#C3DDD2','#F5FBF8'],['#E4F1EB','#C0D5CB','#F9FCFB'],['#FDFDFB','#F1F1EA','#DDDACF'],'#C6C1B2',['#D2E6DA','#F9DDBE','#D5DCEA'],'#235C46','#3B7A60','#D9793A'),
torre=(['#4F9A80','#1C5E47','#C6E6DA'],['#FFFFFF','#BFDDD1','#F4FBF8'],['#E1F1EA','#BAD5C9','#F8FCFA'],['#FBFDFC','#EDF4F2','#D3E0DD'],'#B3CCC5',['#CBE4DA','#FBE1B8','#D3E3F0'],'#1C5E47','#337D63','#E0793A'),
lanzadera=(['#7A86C4','#374689','#D7DCF3'],['#FFFFFF','#CFD5EC','#F8F9FD'],['#E9ECF8','#C7CDE3','#FAFBFE'],['#FBFCFE','#EFF1F9','#D9DEEF'],'#BEC6E0',['#D6DBF1','#FBDCC2','#D0E8E0'],'#374689','#5665AC','#E0793A'),
astillero=(['#C96A55','#84291A','#F5D2CA'],['#FFFFFF','#ECC9C1','#FEF7F5'],['#F8E5E1','#DCBFB8','#FDF9F8'],['#FCFDFD','#ECF4F5','#CEE2E6'],'#ABCDD5',['#C6E2E8','#F9DDB6','#F3D2CB'],'#84291A','#AB4634','#3F8571'),
brujula=(['#C4667C','#80283C','#F3D2DA'],['#FFFFFF','#EBC8D0','#FEF7F8'],['#F8E4E8','#DBBEC5','#FDF9FA'],['#FEFCF8','#F6F0E3','#E9DCC3'],'#D8C6A2',['#F3D2D8','#DCE8CE','#FBE5B2'],'#80283C','#A6465C','#B98A2C'),
mirador=(['#B65C74','#742440','#EFD0DA'],['#FFFFFF','#E6C6D0','#FDF7F9'],['#F5E2E8','#D7BCC6','#FCF9FA'],['#FBFCFE','#EFF3F8','#D8E1EB'],'#BDCBDB',['#D3DDEA','#CFE4C6','#FCE4B6'],'#742440','#9A415C','#5E8FA8'),
caminos=(['#B95A66','#7A2433','#F0CFD3'],['#FFFFFF','#E7C5CA','#FDF7F8'],['#F6E2E4','#D8BBC0','#FCF9F9'],['#FCFEF9','#F1F6E8','#DBE7CB'],'#BFD3AC',['#D6E6C6','#F6E6BC','#F1D0D4'],'#7A2433','#A0414F','#5B6CC4'),
balanza=(['#9A78BE','#5A3782','#E5D8F0'],['#FFFFFF','#DDCFEA','#FBF8FD'],['#F0E9F6','#D3C6DF','#FCFAFD'],['#FEFCF8','#F7F0E6','#E9DDCB'],'#D6C6AC',['#E3D8F0','#FBE1B6','#F6D3C2'],'#5A3782','#7A54A6','#C0653A'),
gemelos=(['#D0708C','#92304E','#F7D6DF'],['#FFFFFF','#EFCCD6','#FEF7F9'],['#F9E6EB','#DFC2CA','#FEFAFB'],['#FCFEF9','#EFF6E8','#D6E7CA'],'#BDD6AE',['#D5E8C8','#F8D5DE','#FCE5B0'],'#92304E','#B44D6B','#4F8A5B'),
cauces=(['#5C9CC0','#1F5878','#CDE3EF'],['#FFFFFF','#C6DCE8','#F5FAFC'],['#E3EFF5','#BFD3DF','#F9FCFD'],['#FCFEF9','#EEF5E8','#D3E4C6'],'#B7D2A6',['#CFE4F0','#DAD5EC','#FBE4B6'],'#1F5878','#35799E','#7A5AA0'),
carrusel=(['#5B94C6','#1F5585','#CEE0F0'],['#FFFFFF','#C8DAEA','#F5F9FD'],['#E5EEF6','#C1D1E0','#F9FBFD'],['#FEFDF9','#F7F1E4','#E8DCC4'],'#D8C9A8',['#D0E2F2','#FBE4B2','#F7D3C6'],'#1F5585','#3576AC','#C9572A'),
estaciones=(['#6FA36A','#35682F','#D2E6CF'],['#FFFFFF','#CADFC7','#F6FBF5'],['#E8F3E6','#C5D9C2','#FAFCFA'],['#FEFDFA','#F6F2E6','#E6DCC2'],'#D3C6A2',['#F8D5DE','#D3E8C8','#FBE0B4'],'#35682F','#54904C','#D9793A'),
mareas=(['#4F92B8','#174F70','#CAE1ED'],['#FFFFFF','#C3DAE7','#F4F9FC'],['#E2EEF5','#BCD1DE','#F8FBFD'],['#FBFDFE','#E8F3F8','#C4E0EB'],'#9FCCDE',['#C5E2EE','#FFF0C4','#F6D5C4'],'#174F70','#2F789E','#C9572A'),
muelle=(['#3F9A92','#14635C','#C3E6E2'],['#FFFFFF','#C0E0DC','#F3FBFA'],['#DFF1EF','#B9D8D4','#F7FCFB'],['#FEFCF6','#F0F4E8','#CDE6E8'],'#A3D0D6',['#BFE4EA','#FBE0B8','#F6D0BA'],'#14635C','#2C837B','#C9672F'),
correo=(['#CC6A5C','#8C2F25','#F6D3CD'],['#FFFFFF','#EFCBC5','#FEF7F6'],['#F9E6E3','#DFC1BC','#FEF9F8'],['#FEFDF9','#F6EFE0','#E8DBC0'],'#DAC8A2',['#F6D0C4','#D3E4CC','#FBE5B4'],'#8C2F25','#B04A3E','#3E6FB0'),
mina=(['#5C82A6','#2B4C6B','#CDDCEA'],['#FFFFFF','#C8D7E5','#F5F9FC'],['#E4ECF4','#C0CFDD','#F9FBFD'],['#FDFCFA','#F2ECE4','#DFD3C5'],'#CDBEAC',['#CADBEA','#F9DFB4','#DAD5F0'],'#2B4C6B','#44698C','#B5742A'),
laberinto=(['#C8637F','#8A2F4B','#F6D0DA'],['#FFFFFF','#EEC9D3','#FEF7F9'],['#F9E5EA','#DEC0C9','#FEF9FA'],['#FCFEF8','#EFF6E6','#D5E6C8'],'#BFD6AE',['#D3E8C6','#F7D3DC','#FBE6B2'],'#8A2F4B','#AE4C69','#5E9A62'),
ajedrez=(['#84709E','#4E3C6A','#DDD5E9'],['#FFFFFF','#D6CDE3','#F9F7FC'],['#ECE8F3','#CCC4DA','#FBFAFD'],['#FEFCF8','#F6EEE0','#E9D9C3'],'#DBC5A8',['#F3DCC6','#D2DCEC','#DAD0E8'],'#4E3C6A','#6D5890','#B3703F'),
telar=(['#C27A4E','#843F18','#F3D6C3'],['#FFFFFF','#EBCDB9','#FEF8F5'],['#F7E8DE','#DAC3B4','#FDF9F7'],['#FDFBFE','#F3ECF7','#E3D6EA'],'#CDBBD8',['#E1D2EC','#FBE3B2','#C6E3DE'],'#843F18','#A85B2E','#A3435C'),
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
