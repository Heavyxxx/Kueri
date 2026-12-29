import numpy as np, math
from torch import Tensor
class Optimizer:
    def __init__(s,ps,**d):
        ps=list(ps)
        if not ps: raise ValueError('optimizer got an empty parameter list')
        if not isinstance(ps[0],dict): ps=[{'params':ps}]
        s.param_groups=[{**d,**g,'params':list(g['params'])} for g in ps];s.e={}
        for g in s.param_groups:
            for p in g['params']:
                if not isinstance(p,Tensor): raise TypeError('optimizer can only optimize Tensors')
                if p.nodo: raise ValueError("can't optimize a non-leaf Tensor")
    def zero_grad(s):
        for g in s.param_groups:
            for p in g['params']: p.grad=None
    def step(s):
        for g in s.param_groups:
            for p in g['params']:
                if p.grad is not None: e=s.e.setdefault(id(p),{'t':0});e['t']+=1;s.uno(p,p.grad.v.astype(np.float64),e,g)
class SGD(Optimizer):
    def __init__(s,ps,lr=1e-3,momentum=0,weight_decay=0): super().__init__(ps,lr=lr,momentum=momentum,weight_decay=weight_decay)
    def uno(s,p,g,e,d):
        g=g+d['weight_decay']*p.v
        if d['momentum']: e['b']=g=(d['momentum']*e['b']+g if 'b' in e else g).astype(np.float32)
        p.v[...]=p.v-d['lr']*g
class Adam(Optimizer):
    w=False
    def __init__(s,ps,lr=1e-3,betas=(.9,.999),eps=1e-8,weight_decay=0): super().__init__(ps,lr=lr,betas=betas,eps=eps,weight_decay=weight_decay)
    def uno(s,p,g,e,d):
        a,b=d['betas'];wd=d['weight_decay']
        if wd and s.w: p.v[...]=p.v*(1-d['lr']*wd)
        elif wd: g=g+wd*p.v
        e['m']=(a*e.get('m',0)+(1-a)*g).astype(np.float32);e['v']=(b*e.get('v',0)+(1-b)*g*g).astype(np.float32)
        p.v[...]=p.v-d['lr']/(1-a**e['t'])*e['m'].astype(np.float64)/(np.sqrt(e['v'].astype(np.float64))/math.sqrt(1-b**e['t'])+d['eps'])
class AdamW(Adam):
    w=True
    def __init__(s,ps,lr=1e-3,betas=(.9,.999),eps=1e-8,weight_decay=.01): super().__init__(ps,lr,betas,eps,weight_decay)
from . import lr_scheduler
