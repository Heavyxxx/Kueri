import math,random,re,json
s0=open('dibujos_nube.py').read();exec(s0[s0.index("def nub("):s0.index("def papa(")]);exec(s0[s0.index("def T(n,"):s0.index("n=T('papalotes'")])
R='/home/claude/kueri/app/'
def el(x,y,a,b,c,**k): return f'<ellipse cx="{x:.4g}" cy="{y:.4g}" rx="{a}" ry="{b}" fill="{c}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
def P(d,c,**k): return f'<path d="{d}" fill="{c}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
def ln(d,c,w): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
random.seed(7)
# cenote
cen=(P('M0 14H120V104H0Z','#D9CDB4')+P('M0 14H120V27Q110 33 99 27Q87 32 75 26Q62 30 50 26Q38 32 26 27Q13 33 0 28Z','#8DB97F')
 +P('M14 30Q60 16 106 30Q112 52 104 78Q60 92 16 78Q8 52 14 30Z','#BFAF92')+P('M24 34Q60 24 96 34Q100 52 95 70Q60 80 25 70Q20 52 24 34Z','#A89A80')
 +P('M52 22L68 22L82 82H38Z','#FFF6D6',opacity='.55')
 +el(60,82,48,16,'#4FA3B8')+el(60,81,42,12.5,'#6CBFCF')+el(60,80,26,7,'#A5DDE4')
 +''.join(ln(f'M{x} 24Q{x+d} {24+l/2:.0f} {x} {24+l}','#6F9C66',1.6)+''.join(el(x+(1.8 if k%2 else -1.8),24+l*k/4,2,1.2,'#7FAE74') for k in range(1,5)) for x,l,d in[(20,34,2),(29,24,-2),(90,30,2),(99,40,-2),(82,18,1)])
 +''.join(P(f'M{x} {y}l{-3} {-h}h6Z','#9A8C72') if 0 else P(f'M{x-3} {y}h6l-3 {h}Z','#8F8168') for x,y,h in[(38,30,11),(46,28,7),(74,28,9),(66,27,5)])
 +el(50,83,3.4,1.6,'#E8B892')+el(50,79.6,2.4,2.4,'#6B4A36')+ln('M44 85q3 -2 6 0t6 0','#D8F2F5',1.2)+ln('M66 88q4 -2 8 0t8 0M30 80q4 -2 8 0','#D8F2F5',1.2)
 +P('M0 104V88Q10 82 16 90T34 98T60 100T88 98T106 90T120 86V104Z','#8DB97F')+P('M0 104V96Q14 92 24 99T60 103T98 99T120 94V104Z','#76A56B'))
# jacaranda
def copa(x,y,s,cs):
    o=''
    for (a,b,r,c) in[(-13,3,9,0),(13,4,9,0),(-7,-6,10,1),(8,-7,10,1),(0,-1,12,1),(-4,-10,7,2),(6,-3,6,2),(-14,0,5,2),(15,0,4.5,2)]: o+=f'<circle cx="{x+a*s:.1f}" cy="{y+b*s:.1f}" r="{r*s:.1f}" fill="{cs[c]}"/>'
    return o
J=['#9A7FC4','#AF95D6','#C8B3E6']
jac=('<circle cx="98" cy="18" r="8" fill="#FBD98A"/>'+nub(28,20,.8)
 +P('M4 52H40V92H4Z','#F3D3B0')+P('M22 52H40V92H22Z','#E9C39B')+P('M1 47H43V54H1Z','#C2683F')+P('M9 60h9v11h-9ZM27 60h9v11h-9Z','#7FB2CC')+P('M16 78q6 -6 12 0v14h-12Z','#8A5A3C')+ln('M8 72h11M26 72h11','#fff',1.6)
 +P('M78 56H116V92H78Z','#F6E3C5')+P('M97 56H116V92H97Z','#EDD4AE')+P('M75 51H119V58H75Z','#5E8FA8')+P('M83 63h8v10h-8ZM103 63h8v10h-8Z','#8CBBD0')+P('M92 79q5 -5 10 0v13h-10Z','#7A5038')
 +P('M0 90Q60 84 120 90V104H0Z','#D8CBB6')+P('M0 97Q60 91 120 97V104H0Z','#C9BAA2')
 +P('M57 92Q58 70 52 56L55 55Q59 62 60 68Q62 60 67 53L70 54.500Q63 68 64 92Z','#8A6B4C')+copa(60,42,1.5,J)
 +''.join(el(random.uniform(26,96),random.uniform(91,101),1.7,1,random.choice(J)) for _ in range(34))+''.join(f'<circle cx="{x}" cy="{y}" r="1.300" fill="{random.choice(J)}"/>' for x,y in[(36,62),(47,74),(82,66),(74,78),(41,84),(88,50)])
 +ln('M70 90h18M72 90v5M86 90v5M70 85h18','#6B7C5E',2))
# monarca
def mar(x,y,s,a,c1='#EE9A45',c2='#5B4436'):
    al=f'<path d="M0 0C-4 -14 -18 -15 -17 -6C-16 1 -7 3 0 1Z" fill="{c1}" stroke="{c2}" stroke-width="2"/><path d="M0 1C-8 2 -13 8 -9 13C-5 16 -1 8 0 3Z" fill="#F3B468" stroke="{c2}" stroke-width="1.800"/><path d="M-1 0L-12 -8M-1 1L-14 -3M-1 3L-8 10" stroke="{c2}" stroke-width="1.100"/><circle cx="-15" cy="-9" r=".9" fill="#fff"/><circle cx="-16" cy="-4.500" r=".8" fill="#fff"/>'
    return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">{al}<g transform="scale(-1 1)">{al}</g><ellipse cx="0" cy="2" rx="1.500" ry="7" fill="{c2}"/><path d="M0 -4q-2 -4 -4 -5M0 -4q2 -4 4 -5" fill="none" stroke="{c2}" stroke-width=".9"/></g>'
def oya(x,y,s,c1,c2): return ''.join(f'<path d="M{x} {y+i*11*s:.1f}l{-(9+i*4)*s:.1f} {15*s:.1f}h{2*(9+i*4)*s:.1f}Z" fill="{c1}"/><path d="M{x} {y+i*11*s:.1f}l{(9+i*4)*s:.1f} {15*s:.1f}h{-(9+i*4)*s:.1f}Z" fill="{c2}"/>' for i in range(3))+f'<rect x="{x-1.8*s:.1f}" y="{y+37*s:.1f}" width="{3.6*s:.1f}" height="{9*s:.1f}" fill="#8A6B4C"/>'
mon=('<circle cx="62" cy="26" r="11" fill="#FCE3AE"/>'+P('M0 66L22 44L42 62L66 40L92 64L120 48V104H0Z','#C3D5CC')+P('M0 80Q30 66 60 78T120 74V104H0Z','#A6C6A4')
 +oya(16,34,1.05,'#6E9E78','#5B8867')+oya(104,30,1.15,'#6E9E78','#5B8867')+oya(38,50,.75,'#83B08A','#6F9C78')+oya(84,52,.72,'#83B08A','#6F9C78')
 +P('M0 94Q34 84 64 93T120 90V104H0Z','#86B081')
 +''.join(mar(x,y,s,a) for x,y,s,a in[(60,58,1.15,-12),(34,28,.62,22),(88,22,.6,-25),(26,76,.55,-15),(98,80,.6,18),(52,86,.45,30),(78,44,.42,10),(70,14,.36,-8)])
 +''.join(f'<path d="M{x} {y}v-5" stroke="#6F9C66" stroke-width="1"/><circle cx="{x}" cy="{y-6}" r="1.900" fill="{c}"/>' for x,y,c in[(12,100,'#E58FA6'),(44,101,'#F3CF6B'),(74,100,'#E58FA6'),(108,99,'#F3CF6B')]))
# feria
rad=27;cx,cy=62,46
rue=''.join(ln(f'M{cx} {cy}L{cx+rad*math.cos(a):.1f} {cy+rad*math.sin(a):.1f}','#C9D6DF',1.3) for a in[math.pi*k/5 for k in range(10)])
col=['#D9694A','#E7B04F','#5E9FC0','#7FAE74','#B490CF']
cab_=''.join(f'<path d="M{(x:=cx+rad*math.cos(a))-5.500:.1f} {(y:=cy+rad*math.sin(a))+2:.1f}h11v3a5.500 5 0 0 1 -11 0Z" fill="{col[k%5]}"/><path d="M{x-6.500:.1f} {y-2:.1f}q6.500 -6 13 0Z" fill="{col[k%5]}" opacity=".75"/><path d="M{x-4:.1f} {y-2:.1f}v5M{x+4:.1f} {y-2:.1f}v5" stroke="#fff" stroke-width="1"/>' for k,a in enumerate([math.pi*k/5+.15 for k in range(10)]))
def carpa(x,y,s,c): return ''.join(P(f'M{x} {y}L{x-16*s+i*8*s:.1f} {y+14*s:.1f}h{8*s:.1f}Z',c if i%2==0 else '#FFF8EE') for i in range(4))+P(f'M{x-14*s:.1f} {y+14*s:.1f}h{28*s:.1f}v{12*s:.1f}h{-28*s:.1f}Z','#F7EAD6')+P(f'M{x-4*s:.1f} {y+26*s:.1f}q0 {-9*s:.1f} {4*s:.1f} {-9*s:.1f}t{4*s:.1f} {9*s:.1f}Z',c)+ln(f'M{x} {y}v{-5*s:.1f}','#8A6B4C',1.2)+P(f'M{x} {y-5*s:.1f}l{5*s:.1f} {1.6*s:.1f}l{-5*s:.1f} {1.6*s:.1f}Z',c)
fer=(nub(20,20,.7)+nub(108,30,.65)+P('M0 90Q60 82 120 90V104H0Z','#B9D6A6')+ln('M62 46L46 92M62 46L78 92','#8FA3B1',3)+f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="none" stroke="#9FB2BF" stroke-width="2.600"/><circle cx="{cx}" cy="{cy}" r="{rad-7}" fill="none" stroke="#C9D6DF" stroke-width="1.300"/>'+rue+cab_+f'<circle cx="{cx}" cy="{cy}" r="5" fill="#E7B04F"/><circle cx="{cx}" cy="{cy}" r="2" fill="#fff"/>'
 +carpa(18,66,1,'#D9694A')+carpa(105,68,.95,'#5E9FC0')+P('M0 97Q60 90 120 97V104H0Z','#A3C78E')
 +ln('M4 58Q22 66 40 57M82 57Q100 66 118 56','#B8A48A',.9)+''.join(f'<circle cx="{x}" cy="{y}" r="1.700" fill="{c}"/>' for x,y,c in[(10,60.5,'#F3CF6B'),(17,62,'#E58F6F'),(25,62,'#7FB2CC'),(32,60.4,'#F3CF6B'),(88,59.6,'#E58F6F'),(96,61.6,'#F3CF6B'),(104,61.4,'#7FB2CC'),(111,59.4,'#E58F6F')]))
# kiosco
kio=('<circle cx="22" cy="20" r="8" fill="#FBD98A"/>'+nub(92,20,.85)+copa(16,58,.95,['#7DAA74','#93BD87','#ABCF9E'])+P('M14 70h4v24h-4Z','#8A6B4C')+copa(105,56,1.05,['#7DAA74','#93BD87','#ABCF9E'])+P('M103 68h4v26h-4Z','#8A6B4C')
 +P('M0 90Q60 84 120 90V104H0Z','#DCCFB9')+P('M30 88h60l5 6H25Z','#CDBDA3')+P('M33 80h54v9H33Z','#E9DDC9')+P('M60 80h27v9H60Z','#DCCDB5')
 +''.join(P(f'M{x} 48h2.600v32h-2.600Z','#F9F5EE') for x in(35,47,58.7,70.4,82.4))+ln('M34 72h52M34 77h52','#8C5A5A',1.4)+''.join(ln(f'M{x} 72v7','#8C5A5A',.9) for x in range(38,86,4))
 +P('M27 49Q44 42 60 24Q76 42 93 49Z','#A8505A')+P('M60 24Q76 42 93 49H60Z','#93434D')+P('M27 49h66l-2 4H29Z','#C46C73')+P('M55 26q5 -9 10 0Z','#C46C73')+ln('M60 20v-6','#8C5A5A',1.6)+'<circle cx="60" cy="13" r="2" fill="#E7B04F"/>'
 +''.join(P(f'M{29+i*6.2:.1f} 53q3.100 4 6.200 0Z','#F3D9A8') for i in range(10))
 +''.join(f'<circle cx="{x}" cy="66" r="2.500" fill="#E8B892"/><path d="M{x-2.600} 65.500q2.600 -4.500 5.200 0Z" fill="#5B4436"/><path d="M{x-3} 79q0 -10 3 -10t3 10Z" fill="{c}"/>' for x,c in[(52,'#5E9FC0'),(64,'#7FAE74')])+ln('M66 72l6 -5','#C98A3E',2)+ln('M50 74l-5 2','#C98A3E',2.4)
 +P('M0 98Q60 92 120 98V104H0Z','#CDBDA3')+P('M12 92h14v3h-14ZM14 95h2v4h-2ZM22 95h2v4h-2Z','#7A5E46')+''.join(el(x,97,2.6,1.7,'#F4F1EC')+f'<circle cx="{x+2.500}" cy="95.500" r="1.200" fill="#F4F1EC"/>' for x in(42,50,79)))
# volcan
vol=('<circle cx="94" cy="22" r="9" fill="#FBD98A"/>'+P('M0 84L26 60L40 70L60 30L64 30L92 74L104 66L120 78V104H0Z','#9FB3C9') if 0 else '<circle cx="96" cy="22" r="9" fill="#FBD98A"/>'
 +el(50,19,7,5,'#E9EEF2')+el(43,14,8,5.5,'#F3F6F8')+el(33,10,9,5.5,'#F8FAFB')+el(55,24,4.5,3.4,'#DFE6EB')
 +P('M4 88Q36 66 53 29Q58 26 65 29Q84 68 116 88Z','#93A9BF')+P('M65 29Q84 68 116 88H62L60 28Z','#8298B0')
 +P('M53 29Q58 26 65 29Q70 40 76 51L70 48L66 55L60 47L54 56L50 49L43 53Q49 41 53 29Z','#FFFFFF')+P('M53.500 29Q59 32.500 64.500 29Q59 26 53.500 29Z','#7F8FA0')
 +P('M0 84Q28 72 56 82T120 78V104H0Z','#B9CE96')+P('M0 93Q36 82 68 92T120 88V104H0Z','#9DBB7C')
 +''.join(ln(f'M{x} {y}Q{x+30} {y-5} {x+62} {y+1}','#E9C46A',2.2) for x,y in[(4,98),(8,102),(48,99)])
 +P('M84 84h16v11h-16Z','#F3E1C4')+P('M92 84h8v11h-8Z','#E6CFAA')+P('M81 85l11 -8l11 8Z','#C2683F')+P('M89 89h4v6h-4Z','#8A5A3C')+pino(74,80,.8)+pino(110,78,.9)+pino(20,82,.75)+pino(30,85,.65))
# fogata
fog=('<circle cx="98" cy="18" r="7" fill="#FCEBC4"/>'+P('M0 62L24 40L48 60L76 34L120 66V104H0Z','#C4BFD8')+P('M0 76Q30 62 64 74T120 70V104H0Z','#A8B8B0')
 +oya(12,44,.95,'#7C9F8B','#698D79')+oya(108,42,1,'#7C9F8B','#698D79')+P('M0 88Q60 78 120 88V104H0Z','#C9BE9C')+el(60,93,34,7,'#F7DFA8',opacity='.75')
 +P('M22 90L36 62L50 90Z','#E0A050')+P('M36 62L50 90H38Z','#C98A3E')+P('M33 90L36 74L40 90Z','#7A5038')+ln('M36 62l-2 -4M36 62l2 -4','#8A6B4C',1.4)
 +ln('M52 95L70 90M70 95L52 90','#8A5F40',4)+P('M61 66Q52 76 53 84Q54 92 61 92Q69 92 69.500 84Q70 78 65 73Q65 79 62 79Q63 72 61 66Z','#EE8A45')+P('M61 77Q56 83 57 87.500Q58 91.500 61.500 91.500Q65.500 91.500 65.500 87Q65.500 83.500 63 82Q62.500 85 61 84.500Q62 81 61 77Z','#FBD06A')
 +''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F2A65A"/>' for x,y,r in[(56,60,1.2),(66,55,1),(60,48,.9),(70,63,.9)])
 +''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#E8B892"/><path d="M{x-3} {y-.500}q3 -5 6 0Z" fill="#5B4436"/><path d="M{x-4.500} {y+13}q0 -10.500 4.500 -10.500t4.500 10.500Z" fill="{c}"/>' for x,y,c in[(82,78,'#6C93B8'),(94,80,'#B4687A')])+ln('M78 86l-7 -2','#6C93B8',2)
 +''.join(f'<path d="M{x} {y}l.8 1.900l1.900 .8l-1.900 .8l-.8 1.900l-.8 -1.900l-1.900 -.8l1.900 -.8Z" fill="#EBC777"/>' for x,y in[(20,16),(44,10),(62,22),(80,28),(34,28)]))
# puente colgante
pue=('<circle cx="60" cy="20" r="8" fill="#FBD98A"/>'+nub(24,18,.75)+nub(96,28,.7)+P('M0 56Q20 44 38 58T70 60T120 50V104H0Z','#B9D3C6')
 +P('M0 62Q14 58 26 62L34 104H0Z','#93B88A')+P('M120 60Q106 56 94 62L86 104H120Z','#86AC7D')+P('M26 62L34 104H28L18 62Z','#B79F7E')+P('M94 62L86 104H92L102 62Z','#A78E6E')
 +P('M32 94Q60 86 88 94L86 104H34Z','#6CB4C8')+ln('M40 98q5 -2.500 10 0t10 0t10 0t10 0','#C5E6EE',1.6)
 +''.join(P(f'M{x} 40h4v26h-4Z','#8A6B4C') for x in(18,26,90,98))+ln('M20 42Q60 74 100 42','#7A5E46',1.8)+ln('M28 40Q60 70 92 40','#94765A',1.5)+ln('M20 62Q60 82 100 62','#7A5E46',2.4)
 +''.join(ln(f'M{x} {42+(1-((x-60)/40)**2)*16:.1f}V{62+(1-((x-60)/40)**2)*10:.1f}','#94765A',.9) for x in range(26,98,6))
 +''.join(P(f'M{x-2.2} {61.2+(1-((x-60)/40)**2)*10:.1f}h4.400v2.600h-4.400Z','#C49A6C') for x in range(24,100,6))
 +f'<circle cx="52" cy="57.500" r="2.600" fill="#E8B892"/><path d="M49.300 57q2.700 -4.500 5.400 0Z" fill="#5B4436"/><path d="M48.500 70q0 -9.500 3.500 -9.500t3.500 9.500Z" fill="#D9694A"/><circle cx="64" cy="58.500" r="2.300" fill="#E8B892"/><path d="M61.600 58q2.400 -4 4.800 0Z" fill="#8A5A3C"/><path d="M61 70q0 -8 3 -8t3 8Z" fill="#5E9FC0"/>'
 +pino(8,44,.95)+pino(112,42,1)+pino(106,52,.6))
# árbol del Tule
tul=('<circle cx="98" cy="18" r="8" fill="#FBD98A"/>'+nub(20,18,.7)+P('M0 84Q30 74 60 82T120 78V104H0Z','#BBD5A4')
 +P('M84 66h28v24h-28Z','#F7EBD6')+P('M98 66h14v24h-14Z','#EBD9BA')+P('M81 67l17 -9l17 9Z','#C2683F')+P('M94 48h8v14h-8Z','#F7EBD6')+P('M92.500 49q5.500 -8 11 0Z','#C2683F')+P('M95 78q3 -5 6 0v12h-6Z','#8A5A3C')+'<circle cx="98" cy="55" r="1.800" fill="#8CBBD0"/>'
 +P('M34 94Q42 80 39 60L62 60Q58 80 68 94Q60 91 56 95Q51 90 46 95Q42 91 34 94Z','#96785A')+P('M52 60h10Q58 80 68 94Q60 91 56 95Q54 78 52 60Z','#80654A')+ln('M44 64Q46 78 42 90M50 64Q50 78 50 90','#7A5E46',1.1)
 +''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x,y,r,c in[(22,52,14,'#6E9E68'),(80,50,14,'#6E9E68'),(36,58,13,'#6E9E68'),(66,58,13,'#6E9E68'),(30,36,16,'#80AF78'),(70,34,16,'#80AF78'),(50,44,19,'#80AF78'),(50,24,16,'#93BF89'),(36,28,10,'#A3CB98'),(62,24,9,'#A3CB98'),(24,44,7,'#93BF89'),(76,42,7,'#93BF89'),(50,40,8,'#93BF89')])
 +P('M0 95Q60 87 120 95V104H0Z','#A3C78E')
 +''.join(f'<circle cx="{x}" cy="87" r="2.200" fill="#E8B892"/><path d="M{x-2.300} 86.500q2.300 -4 4.600 0Z" fill="#5B4436"/><path d="M{x-2.800} 98q0 -8.500 2.800 -8.500t2.800 8.500Z" fill="{c}"/>' for x,c in[(26,'#D9694A'),(32.5,'#5E9FC0'),(74,'#B490CF')])+ln('M28.500 93h2','#E8B892',1.2))
TS=dict(cenote=cen,jacaranda=jac,monarca=mon,feria=fer,kiosco=kio,volcan=vol,fogata=fog,puente=pue,ahuehuete=tul)
# color: (aro/hecho 3), (ahora), (pro), (mar), ola, arr, css boton,g1,g2
C=dict(
cenote=(['#4FA3B8','#1D6474','#C5E6EC'],['#FFFFFF','#C4E0E6','#F3FAFB'],['#E3F0F2','#BFD6DB','#F8FCFD'],['#FDFBF6','#F1EDE0','#DFD6BF'],'#CDC1A4',['#C4E4EA','#CFE3C2','#F6E3B8'],'#1D6474','#2F8296','#C2683F'),
jacaranda=(['#9A7FC4','#5F4690','#E0D5F0'],['#FFFFFF','#DBD0EB','#F9F7FC'],['#EFEAF6','#D2C8E0','#FCFAFD'],['#FEFCFF','#F2ECF9','#DED2EE'],'#CBBBE2',['#DDD0F0','#F9DDBB','#CDE3D2'],'#5F4690','#7F63B2','#C2683F'),
monarca=(['#EE9A45','#A65A17','#FBE0BF'],['#FFFFFF','#F3DBBC','#FFFAF3'],['#FAEEDD','#E2CFB4','#FEFBF6'],['#FCFEFB','#ECF4EA','#D3E5D0'],'#B9D3B6',['#CDE3CA','#FBE0B4','#C9DEE6'],'#9A5212','#C9772B','#4E8465'),
feria=(['#5E9FC0','#26607F','#CDE4EF'],['#FFFFFF','#C9DEE9','#F4FAFC'],['#E4EFF4','#C1D3DC','#F9FCFD'],['#FFFBF7','#FBEDE1','#F3D7C2'],'#E9C5AC',['#FAD6C2','#CBE2EE','#F9E5B3'],'#26607F','#3F84A6','#C8583A'),
kiosco=(['#C46C73','#8A3A44','#F3D6D8'],['#FFFFFF','#EBCDCF','#FDF7F7'],['#F7E8E8','#DCC6C6','#FDF9F9'],['#FEFDF9','#F6F0E2','#E7DCC2'],'#D9CBAC',['#F3D3CF','#D3E5C9','#F9E3B4'],'#8A3A44','#AE555E','#4F8A72'),
volcan=(['#6F8FB5','#35557C','#D0DDEC'],['#FFFFFF','#CBD8E6','#F6F9FC'],['#E6EDF5','#C4D0DE','#FAFCFD'],['#FEFDF7','#F6F1DB','#E8DFB6'],'#D8CB98',['#F6E7B0','#CEDFEE','#D7E6C2'],'#35557C','#4E76A5','#BF6A34'),
fogata=(['#D98A4A','#8E4C19','#F8DEC5'],['#FFFFFF','#EFD6BE','#FEF9F4'],['#F8ECE0','#DECBB7','#FDFAF7'],['#FCFBFE','#EFEDF6','#D9D5E8'],'#C3BEDA',['#DAD6EC','#FBE1BE','#CBDDD2'],'#8E4C19','#B96B2C','#6B62A0'),
puente=(['#6FA98B','#2F6B4F','#CFE7DA'],['#FFFFFF','#C7E0D3','#F4FAF7'],['#E4F1EA','#C0D7CB','#F9FCFB'],['#FAFDFE','#E6F3F6','#C9E3EA'],'#A9D0DB',['#C7E3EA','#D2E7CC','#F6DFC0'],'#2F6B4F','#458A69','#C1623C'),
ahuehuete=(['#80AF78','#3D6B38','#D5E8D0'],['#FFFFFF','#CCE0C7','#F6FAF5'],['#E7F1E4','#C5D7C0','#FAFCF9'],['#FEFCF6','#F6EFDC','#E9DCBB'],'#D9C89C',['#D2E6C8','#F8E2B6','#F5D3C0'],'#3D6B38','#568A4F','#C2683F'))
if __name__=='__main__':
    a=open(R+'app.js').read();c=open(R+'estilo.css').read()
    a=re.sub(r"^TEMA\.("+'|'.join(TS)+r")=.*\n",'',a,flags=re.M);c=re.sub(r"^\[data-tema=("+'|'.join(TS)+r")\] .*\n",'',c,flags=re.M)
    n='';s=''
    for t,cosa in TS.items():
        h,ah,pr,ma,ola,ar,bo,g1,g2=C[t]
        n+=T(t,h,ah,pr,ma,ola,[[ar[0],0,.6,44],[ar[1],50,.55,30],[ar[2],86,.45,38]],cosa)
        rgb=','.join(str(int(bo[i:i+2],16)) for i in(1,3,5));ln_='color-mix(in srgb,'+bo+' 13%,#fff)'
        s+=f'[data-tema={t}] #camino,[data-tema={t}] #clase{{--aro:#F2C27C;--boton:{bo};--g1:{g1};--g2:{g2};--a0:{ma[0]};--linea:{ln_};--sombra:rgba({rgb},.1)}}\n'
    i=a.index('TEMA.cristal=');a=a[:i]+n+a[i:];open(R+'app.js','w').write(a)
    i=c.index('[data-tema=represa] #camino');c=c[:i]+s+c[i:];open(R+'estilo.css','w').write(c)
