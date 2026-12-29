import numpy as np, math
from collections import OrderedDict
import torch as t
from torch import Tensor,Parameter
class Module:
    def __init__(s): s.training=True
    def __call__(s,*a,**k): return s.forward(*a,**k)
    def forward(s,*a): raise NotImplementedError(f'Module [{type(s).__name__}] is missing the required "forward" function')
    def _h(s): return [(k,v) for k,v in s.__dict__.items() if isinstance(v,Module)]
    def named_children(s): return iter(s._h())
    def children(s): return iter([v for _,v in s._h()])
    def modules(s):
        yield s
        for _,v in s._h(): yield from v.modules()
    def named_parameters(s,p=''):
        for k,v in s.__dict__.items():
            if isinstance(v,Parameter): yield p+k,v
        for k,v in s._h(): yield from v.named_parameters(p+k+'.')
    def parameters(s): return (v for _,v in s.named_parameters())
    def _est(s,p=''):
        for k,v in s.__dict__.items():
            if isinstance(v,Parameter): yield p+k,v
        for k in getattr(s,'_bu',[]): yield p+k,getattr(s,k)
        for k,v in s._h(): yield from v._est(p+k+'.')
    def state_dict(s): return OrderedDict((k,v.detach()) for k,v in s._est())
    def load_state_dict(s,d):
        for k,v in s._est():
            if k not in d: raise RuntimeError(f'Error(s) in loading state_dict for {type(s).__name__}:\n\tMissing key(s) in state_dict: "{k}". ')
            if d[k].v.shape!=v.v.shape: raise RuntimeError(f'Error(s) in loading state_dict for {type(s).__name__}:\n\tsize mismatch for {k}')
            v.v[...]=d[k].v
        return type('_IncompatibleKeys',(),{'__repr__':lambda s:'<All keys matched successfully>'})()
    def train(s,v=True):
        for m in s.modules(): m.training=v
        return s
    def eval(s): return s.train(False)
    def zero_grad(s):
        for p in s.parameters(): p.grad=None
    def to(s,x): return s
    def apply(s,f):
        for m in reversed(list(s.modules())): f(m)
        return s
    def requires_grad_(s,v=True):
        for p in s.parameters(): p.rq=v
        return s
    def register_buffer(s,n,v): s._bu=getattr(s,'_bu',[])+[n];setattr(s,n,v)
    def extra_repr(s): return ''
    def __repr__(s):
        h=s._h();n=type(s).__name__
        if not h: return f'{n}({s.extra_repr()})'
        return f'{n}(\n'+'\n'.join(f'  ({k}): '+repr(v).replace('\n','\n  ') for k,v in h)+'\n)'
def _kai(s,f): b=1/math.sqrt(f);return Parameter(Tensor(np.zeros(s,np.float32)).uniform_(-b,b))
class Linear(Module):
    def __init__(s,in_features,out_features,bias=True):
        super().__init__();s.i,s.o=in_features,out_features;s.weight=_kai((out_features,in_features),in_features);s.bias=_kai((out_features,),in_features) if bias else None
    def forward(s,x):
        if not isinstance(x,Tensor): raise TypeError("linear(): argument 'input' must be Tensor")
        w=s.weight
        if x.v.dtype!=w.v.dtype: raise RuntimeError(f'mat1 and mat2 must have the same dtype, but got {t.LT[x.dtype]} and {t.LT[w.dtype]}')
        S=x.v.shape
        if S[-1]!=w.v.shape[1]: raise RuntimeError(f'mat1 and mat2 shapes cannot be multiplied ({math.prod(S[:-1])}x{S[-1]} and {w.v.shape[1]}x{w.v.shape[0]})')
        X=x.v.astype(np.float64);W=w.v.astype(np.float64);r=X@W.T
        if s.bias is None: return t._res(r.astype(np.float32),'MmBackward0' if x.ndim==2 else 'UnsafeViewBackward0',[x,w],lambda g:[g@W,g.reshape(-1,g.shape[-1]).T@X.reshape(-1,S[-1])])
        return t._res((r.astype(np.float32)+s.bias.v),'AddmmBackward0' if x.ndim==2 else 'AddBackward0',[x,w,s.bias],lambda g:[g@W,g.reshape(-1,g.shape[-1]).T@X.reshape(-1,S[-1]),g.reshape(-1,g.shape[-1]).sum(0)])
    def extra_repr(s): return f'in_features={s.i}, out_features={s.o}, bias={s.bias is not None}'
def _act(n,f,ex=''):
    return type(n,(Module,),{'forward':lambda s,x:f(x),'extra_repr':lambda s:ex})
_phi=np.vectorize(lambda x:.5*(1+math.erf(x/math.sqrt(2))),otypes=[float])
_gelu=t._uno('GeluBackward0',lambda x:x*_phi(x),lambda x,r:_phi(x)+x*np.exp(-x*x/2)/math.sqrt(2*math.pi))
ReLU=_act('ReLU',t.relu);Sigmoid=_act('Sigmoid',t.sigmoid);Tanh=_act('Tanh',t.tanh);GELU=_act('GELU',_gelu,"approximate='none'");Identity=_act('Identity',lambda x:x)
_leaky=lambda x,s=.01:t._uno('LeakyReluBackward0',lambda v:np.where(v>0,v,v*s),lambda v,r:np.where(v>0,1,s))(x)
class LeakyReLU(Module):
    def __init__(s,negative_slope=.01): super().__init__();s.n=negative_slope
    def forward(s,x): return _leaky(x,s.n)
    def extra_repr(s): return f'negative_slope={s.n}'
class Softmax(Module):
    def __init__(s,dim=None): super().__init__();s.dim=dim
    def forward(s,x): return t.softmax(x,s.dim)
    def extra_repr(s): return f'dim={s.dim}'
class Flatten(Module):
    def __init__(s,start_dim=1,end_dim=-1): super().__init__();s.a=start_dim
    def forward(s,x): return t.flatten(x,s.a)
    def extra_repr(s): return f'start_dim={s.a}, end_dim=-1'
def _drop(x,p,tr):
    if not tr or not p: return x
    m=np.array([1/(1-p) if t._u53()<1-p else 0 for _ in range(x.v.size)],np.float32).reshape(x.v.shape);return x*Tensor(m)
class Dropout(Module):
    def __init__(s,p=.5,inplace=False): super().__init__();s.p=p
    def forward(s,x): return _drop(x,s.p,s.training)
    def extra_repr(s): return f'p={s.p}, inplace=False'
class Sequential(Module):
    def __init__(s,*a):
        super().__init__()
        for i,m in enumerate(a[0].items() if len(a)==1 and isinstance(a[0],dict) else enumerate(a)):
            if not isinstance(m[1],Module): raise TypeError(f'{getattr(m[1],"__name__",type(m[1]).__name__)} is not a Module subclass')
            setattr(s,str(m[0]),m[1])
    def forward(s,x):
        for m in s.children(): x=m(x)
        return x
    def __len__(s): return len(s._h())
    def __iter__(s): return s.children()
    def __getitem__(s,i): l=[v for _,v in s._h()];return type(s)(*l[i]) if isinstance(i,slice) else l[i]
    def append(s,m): setattr(s,str(len(s)),m);return s
class ModuleList(Sequential):
    def __init__(s,l=()): super().__init__(*l)
_dos=lambda v:tuple(v) if isinstance(v,(tuple,list)) else (v,v)
def _conv(x,w,b,st,pa):
    if x.ndim==3: return t._nom(_conv(x.unsqueeze(0),w,b,st,pa).squeeze(0),'SqueezeBackward1')
    if x.ndim!=4: raise RuntimeError(f'Expected 3D (unbatched) or 4D (batched) input to conv2d, but got input of size: {list(x.shape)}')
    if x.v.shape[1]!=w.v.shape[1]: raise RuntimeError(f'Given groups=1, weight of size {list(w.v.shape)}, expected input{list(x.v.shape)} to have {w.v.shape[1]} channels, but got {x.v.shape[1]} channels instead')
    X=np.pad(x.v.astype(np.float64),((0,0),(0,0),(pa[0],)*2,(pa[1],)*2));W=w.v.astype(np.float64);kh,ka=W.shape[2:];sh,sa=st
    if X.shape[2]<kh or X.shape[3]<ka: raise RuntimeError(f"Calculated padded input size per channel: ({X.shape[2]} x {X.shape[3]}). Kernel size: ({kh} x {ka}). Kernel size can't be greater than actual input size")
    V=np.lib.stride_tricks.sliding_window_view(X,(kh,ka),axis=(2,3))[:,:,::sh,::sa];r=np.einsum('nchwuv,fcuv->nfhw',V,W)
    if b is not None: r=r+b.v[None,:,None,None]
    def at(g):
        gw=np.einsum('nchwuv,nfhw->fcuv',V,g);gx=np.zeros(X.shape)
        for i in range(g.shape[2]):
            for j in range(g.shape[3]): gx[:,:,i*sh:i*sh+kh,j*sa:j*sa+ka]+=np.einsum('nf,fcuv->ncuv',g[:,:,i,j],W)
        gx=gx[:,:,pa[0]:X.shape[2]-pa[0],pa[1]:X.shape[3]-pa[1]];return [gx,gw]+([g.sum((0,2,3))] if b is not None else [])
    return t._res(r.astype(np.float32),'ConvolutionBackward0',[x,w]+([b] if b is not None else []),at)
class Conv2d(Module):
    def __init__(s,in_channels,out_channels,kernel_size,stride=1,padding=0,bias=True):
        super().__init__();k=_dos(kernel_size);s.a=(in_channels,out_channels,k);s.st=_dos(stride);s.pad=padding;s.pa=tuple((x-1)//2 for x in k) if padding=='same' else _dos(padding);f=in_channels*k[0]*k[1];s.weight=_kai((out_channels,in_channels)+k,f);s.bias=_kai((out_channels,),f) if bias else None
    def forward(s,x): return _conv(x,s.weight,s.bias,s.st,s.pa)
    def extra_repr(s): return f'{s.a[0]}, {s.a[1]}, kernel_size={s.a[2]}, stride={s.st}'+(', padding=same' if s.pad=='same' else f', padding={s.pa}' if any(s.pa) else '')+('' if s.bias is not None else ', bias=False')
def _pozo(x,k,st,pr):
    kh,ka=k;sh,sa=st;V=np.lib.stride_tricks.sliding_window_view(x.v,(kh,ka),axis=(-2,-1))[...,::sh,::sa,:,:];F=V.reshape(V.shape[:-2]+(kh*ka,));i=F.argmax(-1);r=F.astype(np.float64).mean(-1).astype(np.float32) if pr else F.max(-1)
    def at(g):
        h=np.zeros(x.v.shape)
        for y in range(r.shape[-2]):
            for z in range(r.shape[-1]):
                b=h[...,y*sh:y*sh+kh,z*sa:z*sa+ka]
                if pr: b+=g[...,y,z,None,None]/(kh*ka)
                else: b+=(np.arange(kh*ka)==i[...,y,z,None]).reshape(b.shape)*g[...,y,z,None,None]
        return [h]
    return t._res(r,'AvgPool2DBackward0' if pr else 'MaxPool2DWithIndicesBackward0',[x],at)
class MaxPool2d(Module):
    pr=False
    def __init__(s,kernel_size,stride=None,padding=0): super().__init__();s.k=kernel_size;s.s=stride if stride is not None else kernel_size
    def forward(s,x): return _pozo(x,_dos(s.k),_dos(s.s),s.pr)
    def extra_repr(s): return f'kernel_size={s.k}, stride={s.s}, padding=0'+('' if s.pr else ', dilation=1, ceil_mode=False')
class AvgPool2d(MaxPool2d): pr=True
class AdaptiveAvgPool2d(Module):
    def __init__(s,n): super().__init__();s.n=n
    def forward(s,x): return t.mean(x,(-2,-1),True)
    def extra_repr(s): return f'output_size={s.n}'
class Embedding(Module):
    def __init__(s,n,d): super().__init__();s.a=(n,d);s.weight=Parameter(t.randn(n,d))
    def forward(s,x):
        if x.v.dtype!=np.int64: raise RuntimeError("Expected tensor for argument #1 'indices' to have one of the following scalar types: Long, Int")
        if (x.v<0).any() or (x.v>=s.a[0]).any(): raise IndexError('index out of range in self')
        return t._nom(s.weight[x],'EmbeddingBackward0')
    def extra_repr(s): return f'{s.a[0]}, {s.a[1]}'
class LayerNorm(Module):
    def __init__(s,f,eps=1e-5): super().__init__();s.f=tuple(f) if isinstance(f,(tuple,list)) else (f,);s.eps=eps;s.weight=Parameter(t.ones(*s.f));s.bias=Parameter(t.zeros(*s.f))
    def forward(s,x): d=tuple(range(-len(s.f),0));m=t.mean(x,d,True);v=t.var(x,d,False,True);return t._nom((x-m)/t.sqrt(v+s.eps)*s.weight+s.bias,'NativeLayerNormBackward0')
    def extra_repr(s): return f'{s.f}, eps={s.eps}, elementwise_affine=True'
class BatchNorm1d(Module):
    def __init__(s,n,eps=1e-5,momentum=.1): super().__init__();s.n=n;s.eps=eps;s.m=momentum;s.weight=Parameter(t.ones(n));s.bias=Parameter(t.zeros(n));s.running_mean=t.zeros(n);s.running_var=t.ones(n);s.num_batches_tracked=Tensor(np.array(0));s._bu=['running_mean','running_var','num_batches_tracked']
    def forward(s,x):
        f=(1,-1,1,1) if x.ndim==4 else (1,-1);d=(0,2,3) if x.ndim==4 else (0,)
        if s.training:
            m=t.mean(x,d,True);v=t.var(x,d,False,True);n=x.v.size/x.v.shape[1];s.running_mean.v[...]=(1-s.m)*s.running_mean.v+s.m*m.v.reshape(-1);s.running_var.v[...]=(1-s.m)*s.running_var.v+s.m*v.v.reshape(-1)*n/(n-1);s.num_batches_tracked.v+=1
        else: m=s.running_mean.reshape(*f);v=s.running_var.reshape(*f)
        return t._nom((x-m)/t.sqrt(v+s.eps)*s.weight.reshape(*f)+s.bias.reshape(*f),'NativeBatchNormBackward0')
    def extra_repr(s): return f'{s.n}, eps={s.eps}, momentum={s.m}, affine=True, track_running_stats=True'
class BatchNorm2d(BatchNorm1d): pass
from . import functional,init
import types
def _clip(p,max_norm):
    l=[p] if isinstance(p,Tensor) else list(p);n=math.sqrt(sum(float((q.grad.v.astype(np.float64)**2).sum()) for q in l if q.grad is not None));c=min(1,max_norm/(n+1e-6))
    for q in l:
        if q.grad is not None: q.grad.v[...]*=c
    return Tensor(np.array(n,np.float32))
utils=types.SimpleNamespace(clip_grad_norm_=_clip)
def _perd(n,f):
    class P(Module):
        def __init__(s,reduction='mean',weight=None): super().__init__();s.r=reduction;s.w=weight
        def forward(s,a,b): return f(a,b,reduction=s.r,**({'weight':s.w} if s.w is not None else {}))
    P.__name__=n;return P
MSELoss=_perd('MSELoss',functional.mse_loss);L1Loss=_perd('L1Loss',functional.l1_loss);BCELoss=_perd('BCELoss',functional.binary_cross_entropy);BCEWithLogitsLoss=_perd('BCEWithLogitsLoss',functional.binary_cross_entropy_with_logits)
class CrossEntropyLoss(Module):
    def __init__(s,weight=None,reduction='mean'): super().__init__();s.w=weight;s.r=reduction
    def forward(s,a,b): return functional.cross_entropy(a,b,weight=s.w,reduction=s.r)
