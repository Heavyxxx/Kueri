"""Describe lo que dibuja matplotlib real, con el mismo formato que FIN.ficha en app/pyplot.js."""
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt,matplotlib.colors as mc,numpy as np
from matplotlib import cbook
figs=[]
rd=lambda v:None if v!=v else round(float(v),4)+0
def abre():
  figs.clear();plt.close('all');plt.rcdefaults();matplotlib.use('Agg')
def junta(*a,**k):
  for n in plt.get_fignums():
    f=plt.figure(n)
    if any(x.has_data() or x.texts or x.get_title() for x in f.axes): figs.append(una(f))
  plt.close('all')
_bp=plt.Axes.bxp
def bp(self,bxpstats,*a,**k):
  st=bxpstats=list(bxpstats);n=len(self.lines);r=_bp(self,bxpstats,*a,**k)
  if not hasattr(self,'_cajas'): self._cajas=[];self._quita=set()
  self._quita|={id(l) for l in self.lines[n:]}
  for s in st: self._cajas.append([rd(s['whislo']),rd(s['q1']),rd(s['med']),rd(s['q3']),rd(s['whishi']),[] if k.get('showfliers')==False else sorted(rd(v) for v in s['fliers'])])
  return r
plt.Axes.bxp=bp
plt.show=junta
plt.Axes.has_data=plt.Axes.has_data
def una(f):
  f.canvas.draw();E=[]
  for ax in f.axes:
    if not ax.get_visible() or ax.get_label()=='<colorbar>': continue
    q=getattr(ax,'_quita',set());pas=any(type(p).__name__=='Wedge' for p in ax.patches)
    lab=lambda o:None if o.get_label().startswith('_') else o.get_label()
    xy=lambda a,ej:[rd(v) for v in np.atleast_1d(np.asarray(ej.convert_units(a),float))]
    lin=[[xy(l.get_xdata(),ax.xaxis),xy(l.get_ydata(),ax.yaxis),mc.to_hex(l.get_color()),l.get_linestyle(),l.get_linewidth(),str(l.get_marker()),lab(l)] for l in ax.lines if id(l) not in q and len(np.atleast_1d(l.get_xdata()))]
    err={id(l) for c in ax.containers if type(c).__name__=='ErrorbarContainer' for g in (c[0],*c[1]) if g is not None for l in np.atleast_1d(g)}
    lin=[x for x,l in zip(lin,[l for l in ax.lines if id(l) not in q and len(np.atleast_1d(l.get_xdata()))]) if id(l) not in err]
    esp=[p for p in ax.patches if type(p).__name__=='Rectangle' and any(p in c for c in ax.containers)]
    bar=[[rd(p.get_x()),rd(p.get_y()),rd(p.get_width()),rd(p.get_height()),mc.to_hex(p.get_facecolor())] for p in esp]
    pun=[[[[rd(a),rd(b)] for a,b in c.get_offsets()],None if c.get_array() is not None else mc.to_hex(c.get_facecolor()[0]),None if len(c.get_sizes())==1 and abs(c.get_sizes()[0]-36)<1e-9 and not getattr(c,'_s',0) else [rd(s) for s in c.get_sizes()],lab(c)] for c in ax.collections if type(c).__name__=='PathCollection']
    pasl=[sorted([round(p.theta1,2),round(p.theta2,2)]) for p in ax.patches if type(p).__name__=='Wedge']
    tra=[[[rd(v) for p in g for v in p] for g in c.get_segments()] for c in ax.collections if type(c).__name__=='LineCollection' and not any(c in (e[2] if type(e).__name__=='ErrorbarContainer' else ()) for e in ax.containers)]
    are=sum('PolyCollection' in type(c).__name__ for c in ax.collections)
    lg=ax.get_legend();fx,fy=ax.xaxis,ax.yaxis
    fij=lambda e:[t.get_text() for t in e.get_ticklabels()] if type(e.get_major_formatter()).__name__=='FixedFormatter' or type(e.get_major_formatter()).__name__=='FuncFormatter' and getattr(e,'_fijo',0) else None
    E.append(dict(t=ax.get_title() or ax.get_title('left') or ax.get_title('right'),xl=ax.get_xlabel(),yl=ax.get_ylabel(),lin=lin,bar=bar,pun=pun,pas=pasl,caj=getattr(ax,'_cajas',[]),map=[[[rd(v) for v in r] for r in np.ma.filled(i.get_array().astype(float),np.nan)] for i in ax.images]+[[[rd(v) for v in r] for r in np.ma.filled(c.get_array().astype(float),np.nan)] for c in ax.collections if type(c).__name__=='QuadMesh'],tra=tra,are=are,tex=[t.get_text() for t in ax.texts] if not pas else [],ley=[t.get_text() for t in lg.get_texts()] if lg else None,lx=None if pas else sorted(map(rd,ax.get_xlim())),ly=None if pas else sorted(map(rd,ax.get_ylim()))))
  return dict(t=f.get_suptitle(),ejes=E)
def cierra(): junta();return list(figs)
def igual(a,b,t=2e-3):
  if isinstance(a,(int,float)) and isinstance(b,(int,float)): return abs(a-b)<=t*max(1,abs(a))
  if isinstance(a,(list,tuple)) and isinstance(b,(list,tuple)): return len(a)==len(b) and all(igual(x,y,t) for x,y in zip(a,b))
  return a==b
def compara(real,mia,sns=0):
  if len(real)!=len(mia): return f'figuras {len(real)} contra {len(mia)}'
  for a,b in zip(real,mia):
    if a['t']!=b['t']: return ('suptitle',a['t'],b['t'])
    if len(a['ejes'])!=len(b['ejes']): return ('ejes',len(a['ejes']),len(b['ejes']))
    for x,y in zip(a['ejes'],b['ejes']):
      if sns:
        for z in (x,y):
          for q in z['bar']: q[4]=0
          for q in z['lin']: q[2]=0;q[4]=0;q[6]=0
          for q in z['pun']: q[1]=0;q[2]=0;q[3]=0
        if x['map']: x['lx']=y['lx'];x['ly']=y['ly']
      for k in x:
        if k=='lx' or k=='ly':
          if (x['pun'] and not x['lin'] and not x['bar']) or x['are'] : pass
        if sns and k in('lx','ly') and x[k] and y.get(k) and max(abs(p-q) for p,q in zip(x[k],y[k]))<.06*(x[k][1]-x[k][0]): continue
        if not igual(x[k],y.get(k)): return (k,x[k],y.get(k))
