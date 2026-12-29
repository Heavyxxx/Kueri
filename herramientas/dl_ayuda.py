"""Atajos para Deep learning."""
import json
import lim_ayuda as LA
from lim_ayuda import *
from mat_ayuda import fu
from ml_ayuda import zo
NP='import numpy as np\n';TO='import torch\n';TN='import torch\nfrom torch import nn\n';TF=TN+'import torch.nn.functional as F\n'
def rd(c_,t='',**k): return dict(t='red',c=c_,n0=t,**k)          # dibujo de una red
def px(v,t='',**k): return dict(t='pix',v=v,n0=t,**k)           # cuadrícula de números
def S(a,b=None,ini=''): return dict(antes=(ini+a).rstrip('\n'),**(dict(otro=(ini+b).rstrip('\n')) if b else {}))
def A(a,b=None): return S(a,b,NP)
def H1(a,b=None): return S(a,b,TO)
def N1(a,b=None): return S(a,b,TN)
def F1(a,b=None): return S(a,b,TF)
TEC=['torch.','nn.','(',')','[',']',',','=','.','print(','@','*','+','-','torch.tensor(','nn.Linear(','nn.ReLU()','nn.Sequential(','.backward()','.step()','.zero_grad()','.shape','.grad','.item()','.view(','dim=','for','in','range(',':','0','1','2']
def fin(archivo,teclas=TEC):
  for l in L:
    for i,y in enumerate(l['ej']): y['id']=f"{l['id']}-{i+1}"
  json.dump(dict(motor='mix',red=1,teclas=teclas,lecciones=L),open('../contenido/'+archivo,'w'),ensure_ascii=False,separators=(',',':'))
