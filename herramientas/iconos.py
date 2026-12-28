"""Dibuja los iconos de Kueri: silueta recortada (planeta y anillo) con un contorno que la separa de cualquier fondo."""
from playwright.sync_api import sync_playwright
from PIL import Image
import io
G=lambda i,a,b,c:f'<linearGradient id="{i}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{a}"/><stop offset=".35" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>'
DEF='<defs><clipPath id="c"><circle cx="256" cy="250" r="190"/></clipPath><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9E6FF"/><stop offset="1" stop-color="#B9DCFF"/></linearGradient><radialGradient id="r" cx=".5" cy=".5" r=".5"><stop offset=".8" stop-color="#7C6BFF" stop-opacity="0"/><stop offset=".93" stop-color="#7C6BFF" stop-opacity=".45"/><stop offset="1" stop-color="#4B2FE6"/></radialGradient>'+G('k','#D9502F','#FF9C78','#A83826')+G('a','#E08A14','#FFD27A','#C06412')+G('t','#0F8F86','#5FF0DD','#0B7A7C')+'</defs>'
def cil():
  x,rx,ry,h=248,82,25,62;o=''
  for i,(g,top) in enumerate((('k','#FFC9B5'),('a','#FFE9BC'),('t','#B4FFF4'))):
    y=316-i*(h+13)
    o+=f'<path d="M{x-rx} {y-h}V{y}A{rx} {ry} 0 0 0 {x+rx} {y}V{y-h}Z" fill="url(#{g})"/>'
    if i<2:o+=f'<path d="M{x-rx} {y-h-13}V{y-h}A{rx} {ry} 0 0 0 {x+rx} {y-h}V{y-h-13}Z" fill="#26277D"/>'
    else:o+=f'<ellipse cx="{x}" cy="{y-h}" rx="{rx}" ry="{ry}" fill="{top}"/>'
    o+=f'<circle cx="{x+48}" cy="{y-h/2+12}" r="8" fill="#fff"/>'
  return o
ATR='<path d="M256 254A240 54 0 0 1 496 308M16 308A240 54 0 0 1 256 254"/>';DEL='<path d="M496 308A240 54 0 0 1 16 308"/>'
def planeta(contorno):
  a=lambda d,c,w:f'<g transform="rotate(-14 256 308)" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round">{d}</g>'
  o=''
  if contorno:o+=a('<ellipse cx="256" cy="308" rx="240" ry="54" style="fill:#fff"/>','#fff',24+2*contorno)+f'<circle cx="256" cy="250" r="{206+contorno}" fill="#fff"/>'
  o+=a(ATR,'#B7A8FF',20)+'<g transform="translate(256 250) scale(1.084) translate(-256 -250)"><circle cx="256" cy="250" r="190" fill="url(#s)"/><g clip-path="url(#c)"><circle cx="372" cy="146" r="27" fill="#FFC23D"/><path d="M40 372C116 372 104 196 150 196S196 372 270 372Z" fill="#5CC48D"/><path d="M300 400L362 214H402L470 400Z" fill="#54233A"/><path d="M402 214L470 400H410L388 214Z" fill="#3B1629"/><path d="M362 214H402Q398 244 388 262Q386 296 374 292Q366 262 360 250Z" fill="#FF9A2E"/><path d="M50 338Q150 306 256 338T470 334V480H50Z" fill="#2FB07A"/>'+cil()+'<path d="M50 388Q120 370 180 386T310 386T470 382V480H50Z" fill="#3B9BF0"/></g><circle cx="256" cy="250" r="190" fill="url(#r)"/><path d="M106 190A162 162 0 0 1 190 102" fill="none" stroke="#fff" stroke-width="19" stroke-linecap="round"/></g>'+a(DEL,'#FFB020',24)
  return o
def svg(lado,cont,esc,fondo=''):
  return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="{lado}" height="{lado}">{DEF}{fondo}<g transform="translate(256 256) scale({esc}) translate(-256 -256)">{planeta(cont)}</g></svg>'
CIELO='<defs><linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3F1FF"/><stop offset="1" stop-color="#CFE6FF"/></linearGradient></defs><rect width="512" height="512" fill="url(#f)"/>'
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
  def saca(n,s,lado,trans):
    g=b.new_page(viewport=dict(width=lado,height=lado));g.set_content('<style>*{margin:0}svg{display:block}</style>'+s);im=Image.open(io.BytesIO(g.screenshot(omit_background=trans)));g.close()
    (im if trans else im.convert('RGB')).save('../iconos/'+n,optimize=True)
  saca('icono-512.png',svg(512,12,.965),512,True);saca('icono-192.png',svg(192,13,.965),192,True)
  saca('icono-180.png',svg(180,0,.9,CIELO),180,False);saca('icono-adaptable-512.png',svg(512,0,.76,CIELO),512,False)
  b.close()
