"""Una torch pequeña hecha con numpy, solo para revisar los ejercicios de Kueri cuando no hay PyTorch instalado.
Se escribió aparte de app/redes.js, con otra organización, para que un error en una no se repita en la otra."""
import numpy as np, math, sys, types, copy, inspect
from collections import OrderedDict
class dtype:
    def __init__(s,n,np_): s.n=n;s.np=np_
    def __repr__(s): return 'torch.'+s.n
float32=float=dtype('float32',np.float32);float64=double=dtype('float64',np.float64);int64=long=int32=dtype('int64',np.int64);bool=dtype('bool',np.bool_)
import builtins as B
DE={np.dtype(np.float32):float32,np.dtype(np.float64):float64,np.dtype(np.int64):int64,np.dtype(np.bool_):bool}
LT={float32:'Float',float64:'Double',int64:'Long',bool:'Bool'}
inf=math.inf;nan=math.nan;pi=math.pi;__version__='2.9.0'
class Size(tuple):
    def __repr__(s): return f'torch.Size([{", ".join(map(str,s))}])'
_G=[True]
class _Ctx:
    def __init__(s,v): s.v=v
    def __enter__(s): s.a=_G[0];_G[0]=s.v
    def __exit__(s,*a): _G[0]=s.a
    def __call__(s,f):
        def g(*a,**k):
            with _Ctx(s.v): return f(*a,**k)
        return g
no_grad=inference_mode=lambda:_Ctx(False);enable_grad=lambda:_Ctx(True)
def _un(g,s):
    g=np.asarray(g)
    while g.ndim>len(s): g=g.sum(0)
    for i,n in enumerate(s):
        if n==1 and g.shape[i]!=1: g=g.sum(i,keepdims=True)
    return g
def _raw(x): return x.v if isinstance(x,Tensor) else x
def _w(x,k=None): return Tensor(np.asarray(x,dtype=k))
def _tipo(a,b):
    f=lambda x:x.v.dtype if isinstance(x,Tensor) else None
    da,db=f(a),f(b);R=[np.dtype(np.bool_),np.dtype(np.int64),np.dtype(np.float32),np.dtype(np.float64)]
    def es(x): return R.index(x)>=2
    if da is None or db is None:
        d=da if db is None else db;o=b if db is None else a
        if isinstance(o,B.float) and not es(d): return R[2]
        if d==R[0] and not isinstance(o,B.bool): return R[1]
        return d
    if da==db: return da
    if a.v.ndim and not b.v.ndim and es(da)>=es(db): return da
    if b.v.ndim and not a.v.ndim and es(db)>=es(da): return db
    return B.max(da,db,key=R.index)
class Nodo:
    def __init__(s,n,ps,f,li): s.n=n;s.ps=ps;s.f=f;s.li=li;s.roto=False
    def __repr__(s): return f'<{s.n} object at 0x7f3a>'
    def name(s): return s.n
def _res(v,n,ps,f,li=False):
    t=Tensor(v)
    if _G[0] and B.any(isinstance(p,Tensor) and p.requires_grad for p in ps): t.nodo=Nodo(n,ps,f,li)
    return t
def _bin(n,f,ga,gb,div=False,li=False):
    def op(a,b,rv=False):
        if not isinstance(b,(Tensor,B.int,B.float,np.number,np.ndarray)): return NotImplemented
        if isinstance(b,np.ndarray): b=tensor(b)
        nb=n
        if rv: a,b=b,a;nb={'SubBackward0':'RsubBackward1','PowBackward0':'PowBackward1'}.get(n,n)
        k=_tipo(a,b)
        if div and k.kind!='f': k=np.dtype(np.float32)
        x,y=_raw(a),_raw(b);X,Y=np.asarray(x,np.float64),np.asarray(y,np.float64)
        try: S=np.broadcast_shapes(X.shape,Y.shape)
        except ValueError:
            A,Z=X.shape,Y.shape;m=B.max(len(A),len(Z))
            for i in range(1,m+1):
                p=A[-i] if i<=len(A) else 1;q=Z[-i] if i<=len(Z) else 1
                if p!=q and 1 not in(p,q): raise RuntimeError(f'The size of tensor a ({p}) must match the size of tensor b ({q}) at non-singleton dimension {m-i}')
        with np.errstate(all='ignore'): r=np.asarray(f(X,Y)).astype(k)
        def at(g):
            with np.errstate(all='ignore'): return [_un(ga(g,X,Y,r),X.shape) if isinstance(a,Tensor) and a.requires_grad else None,_un(gb(g,X,Y,r),Y.shape) if isinstance(b,Tensor) and b.requires_grad else None]
        return _res(r,nb,[a,b],at,li)
    return op
_b=lambda g,X,Y:np.broadcast_to(g,np.broadcast_shapes(X.shape,Y.shape))
_add=_bin('AddBackward0',lambda x,y:x+y,lambda g,x,y,r:g,lambda g,x,y,r:g,li=True)
_sub=_bin('SubBackward0',lambda x,y:x-y,lambda g,x,y,r:g,lambda g,x,y,r:-g,li=True)
_mul=_bin('MulBackward0',lambda x,y:x*y,lambda g,x,y,r:g*y,lambda g,x,y,r:g*x)
_div=_bin('DivBackward0',lambda x,y:x/y,lambda g,x,y,r:g/y,lambda g,x,y,r:-g*x/(y*y),div=True)
_pow=_bin('PowBackward0',lambda x,y:x**y,lambda g,x,y,r:np.where(y==0,0,g*y*x**(y-1)),lambda g,x,y,r:g*r*np.log(x))
_flo=_bin('',lambda x,y:np.floor(x/y),None,None);_mod=_bin('RemainderBackward0',lambda x,y:x-y*np.floor(x/y),lambda g,x,y,r:g,lambda g,x,y,r:-g*np.floor(x/y))
def _uno(n,f,h):
    def op(t):
        k=t.v.dtype if t.v.dtype.kind=='f' else np.float32;x=t.v.astype(np.float64)
        with np.errstate(all='ignore'): r=np.asarray(f(x)).astype(k)
        def at(g):
            with np.errstate(all='ignore'): return [g*h(x,r)]
        return _res(r,n,[t],at)
    return op
def _cmp(f):
    def op(a,b):
        if b is None: return False
        return Tensor(np.asarray(f(a.v,_raw(b))))
    return op
def _dim(d): return None if d is None else tuple(d) if isinstance(d,(tuple,list)) else (d,)
def _okd(d,n):
    if d<-n or d>=n: raise IndexError(f'Dimension out of range (expected to be in range of [{-n}, {n-1}], but got {d})')
    return d%n
def _nom(t,n):
    if t.nodo: t.nodo.n=n
    return t
def _cien(x): return f'{x:.4e}'
class Tensor:
    __hash__=object.__hash__
    __array_priority__=1000;__array_ufunc__=None
    def __init__(s,v): s.v=np.asarray(v);s.rq=False;s.grad=None;s.nodo=None
    shape=property(lambda s:Size(s.v.shape));ndim=property(lambda s:s.v.ndim);dtype=property(lambda s:DE[s.v.dtype]);is_leaf=property(lambda s:s.nodo is None);grad_fn=property(lambda s:s.nodo);device=property(lambda s:device('cpu'))
    requires_grad=property(lambda s:s.rq or s.nodo is not None,lambda s,v:setattr(s,'rq',v))
    data=property(lambda s:Tensor(s.v),lambda s,o:setattr(s,'v',o.v));T=property(lambda s:s if s.v.ndim<2 else _nom(s.transpose(-2,-1),'PermuteBackward0'));mT=T
    def __repr__(s): return ('Parameter containing:\n' if isinstance(s,Parameter) else '')+_texto(s)
    __str__=__repr__
    def __format__(s,e):
        if s.v.ndim: 
            if e: raise TypeError('unsupported format string passed to Tensor.__format__')
            return repr(s)
        return format(s.item(),e)
    def __len__(s):
        if not s.v.ndim: raise TypeError('len() of a 0-d tensor')
        return len(s.v)
    def __bool__(s):
        if s.v.size!=1: raise RuntimeError('Boolean value of Tensor with more than one value is ambiguous')
        return B.bool(s.v.reshape(-1)[0])
    def __float__(s): return B.float(s.v)
    def __int__(s): return B.int(s.v)
    def __index__(s): return B.int(s.v)
    def __iter__(s):
        if not s.v.ndim: raise TypeError('iteration over a 0-d tensor')
        return iter([s[i] for i in range(len(s.v))])
    def __contains__(s,x): return B.bool((s.v==_raw(x)).any())
    def __neg__(s): return neg(s)
    def __invert__(s): return Tensor(~s.v)
    def __abs__(s): return abs(s)
    __eq__=_cmp(lambda a,b:a==b);__ne__=_cmp(lambda a,b:a!=b);__lt__=_cmp(lambda a,b:a<b);__gt__=_cmp(lambda a,b:a>b);__le__=_cmp(lambda a,b:a<=b);__ge__=_cmp(lambda a,b:a>=b)
    def __and__(s,o): return Tensor(s.v&_raw(o))
    def __or__(s,o): return Tensor(s.v|_raw(o))
    def __matmul__(s,o): return matmul(s,o)
    def _ip(s,o,f):
        if _G[0] and s.rq: raise RuntimeError('a leaf Variable that requires grad is being used in an in-place operation.')
        r=f(s,o)
        if r.nodo: return r
        if r.v.dtype.kind=='f' and s.v.dtype.kind!='f': raise RuntimeError(f"result type {LT[r.dtype]} can't be cast to the desired output type {LT[s.dtype]}")
        if r.v.shape!=s.v.shape: raise RuntimeError(f"output with shape {list(s.v.shape)} doesn't match the broadcast shape {list(r.v.shape)}")
        s.v[...]=r.v;return s
    def __getitem__(s,k):
        q=k if isinstance(k,tuple) else (k,);n=s.v.ndim
        if len([x for x in q if x is not None])>n and not B.any(isinstance(x,Tensor) and x.v.dtype==np.bool_ for x in q): raise IndexError(f'too many indices for tensor of dimension {n}')
        i=tuple(x.v if isinstance(x,Tensor) else np.array(x) if isinstance(x,list) else x for x in q);nm='AliasBackward0';d=0
        for x in i:
            if x is None: continue
            if isinstance(x,slice): nm='SliceBackward0' if len(range(*x.indices(s.v.shape[d])))!=s.v.shape[d] else nm
            elif isinstance(x,(B.int,np.integer)) or getattr(x,'ndim',1)==0: nm='SelectBackward0'
            else: nm='IndexBackward0'
            d+=1
        try: r=np.array(s.v[i])
        except IndexError as e: raise IndexError(str(e).replace('axis','dimension'))
        sh=s.v.shape
        def at(g): h=np.zeros(sh);np.add.at(h,i,g);return [h]
        return _res(r,nm,[s],at,True)
    def __setitem__(s,k,v):
        if _G[0] and s.rq: raise RuntimeError('a view of a leaf Variable that requires grad is being used in an in-place operation.')
        q=k if isinstance(k,tuple) else (k,);s.v[tuple(x.v if isinstance(x,Tensor) else x for x in q)]=_raw(v)
    def item(s):
        if s.v.size!=1: raise RuntimeError(f'a Tensor with {s.v.size} elements cannot be converted to Scalar')
        return s.v.reshape(-1)[0].item()
    def tolist(s): return s.v.tolist()
    def size(s,d=None): return s.shape if d is None else s.v.shape[d]
    def dim(s): return s.v.ndim
    def numel(s): return s.v.size
    def _a(s,k):
        r=s.v.astype(k);return _res(r,'ToCopyBackward0',[s],lambda g:[g],True) if r.dtype.kind=='f' else Tensor(r)
    def float(s): return s if s.v.dtype==np.float32 else s._a(np.float32)
    def double(s): return s._a(np.float64)
    def long(s): return s._a(np.int64)
    int=long
    def bool(s): return s._a(np.bool_)
    def to(s,x): return s._a(x.np) if isinstance(x,dtype) else s
    def cpu(s): return s
    def type(s,x=None): return f'torch.{LT[s.dtype]}Tensor' if x is None else s._a(x.np)
    def clone(s): return _res(s.v.copy(),'CloneBackward0',[s],lambda g:[g],True)
    def detach(s): return Tensor(s.v)
    def requires_grad_(s,v=True): s.rq=v;return s
    def numpy(s):
        if s.requires_grad: raise RuntimeError("Can't call numpy() on Tensor that requires grad. Use tensor.detach().numpy() instead.")
        return s.v
    def backward(s,gradient=None,retain_graph=False): _atras(s,gradient,retain_graph)
    def zero_(s): s.v[...]=0;return s
    def fill_(s,x): s.v[...]=x;return s
    def copy_(s,o): s.v[...]=o.v;return s
    def uniform_(s,a=0,b=1): s.v[...]=(np.array([_u24() for _ in range(s.v.size)],np.float32)*np.float32(b-a)+np.float32(a)).reshape(s.v.shape);return s
    def normal_(s,mean=0,std=1): s.v[...]=(_nor(s.v.size)*std+mean).reshape(s.v.shape);return s
    def add_(s,o,alpha=1): s.v[...]=s.v+alpha*_raw(o);return s
    def sub_(s,o): s.v[...]=s.v-_raw(o);return s
    def mul_(s,o): s.v[...]=s.v*_raw(o);return s
    def expand(s,*a): 
        a=_tam(a);return _exp(s,[s.v.shape[i-len(a)+s.v.ndim] if x==-1 else x for i,x in enumerate(a)])
    def repeat(s,*a):
        a=_tam(a);x=s.reshape([1]*(len(a)-s.v.ndim)+list(s.v.shape))
        for i,n in enumerate(a): x=cat([x]*n,i) if n>1 else x
        return x
    def t(s): return _nom(s.transpose(0,1),'TBackward0')
    def view_as(s,o): return s.reshape(o.shape)
def _exp(t,sh): S=t.v.shape;return _res(np.broadcast_to(t.v,sh).copy(),'ExpandBackward0',[t],lambda g:[_un(g,S)],True)
for n,f in dict(add=_add,sub=_sub,mul=_mul,truediv=_div,pow=_pow,floordiv=_flo,mod=_mod).items():
    setattr(Tensor,f'__{n}__',(lambda f:lambda s,o:f(s,o))(f));setattr(Tensor,f'__r{n}__',(lambda f:lambda s,o:f(s,o,True))(f));setattr(Tensor,f'__i{n}__',(lambda f:lambda s,o:s._ip(o,f))(f))
class Parameter(Tensor):
    def __init__(s,t,requires_grad=True): Tensor.__init__(s,t.v);s.rq=requires_grad
def _texto(t):
    v=t.v;fl=[x.item() for x in v.reshape(-1)]
    if v.dtype.kind=='b' or v.dtype.kind=='i': w=B.max([len(str(x)) for x in fl] or [0]);f=lambda x:str(x).rjust(w)
    else:
        z=[x for x in fl if math.isfinite(x) and x!=0]
        ent=B.all(x==math.floor(x) for x in z);w=1;ci=False
        if z:
            M=B.max(map(B.abs,z));m=B.min(map(B.abs,z));ci=M/m>1000 or M>1e8 or (not ent and m<1e-4)
        g=(lambda x:f'{x:.4e}') if ci else (lambda x:f'{x:.0f}.') if ent else (lambda x:f'{x:.4f}')
        w=B.max([len(g(x)) for x in z] or [1]);f=lambda x:(g(x) if math.isfinite(x) else str(x)).rjust(w)
    def re(a,i):
        if a.ndim==0: return f(a.item())
        if a.ndim==1:
            l=[f(x.item()) for x in a]
            if not l: return '[]'
            p=B.max(1,(80-i)//(len(l[0])+2));return '['+(',\n'+' '*(i+1)).join(', '.join(l[j:j+p]) for j in range(0,len(l),p))+']'
        return '['+(','+'\n'*(a.ndim-1)+' '*(i+1)).join(re(x,i+1) for x in a)+']'
    r='tensor('+(re(v,7) if v.size else '[]');su=[]
    if not v.size and v.ndim!=1: su.append(f'size=({", ".join(map(str,v.shape))})')
    if v.dtype==np.float64 or (not v.size and v.dtype!=np.float32): su.append(f'dtype={t.dtype}')
    if t.nodo: su.append(f'grad_fn=<{t.nodo.n}>')
    elif t.rq: su.append('requires_grad=True')
    u=len(r)-r.rfind('\n')
    for x in su:
        if u+len(x)+2>80: r+=',\n       '+x;u=7+len(x)
        else: r+=', '+x;u+=len(x)+2
    return r+')'
def _atras(t,gr,ret):
    if not t.requires_grad: raise RuntimeError('element 0 of tensors does not require grad and does not have a grad_fn')
    if gr is None and t.v.size!=1: raise RuntimeError('grad can be implicitly created only for scalar outputs')
    orden=[];vi=set();pi=[(t,False)]
    while pi:
        x,l=pi.pop()
        if l: orden.append(x);continue
        if id(x) in vi: continue
        vi.add(id(x));pi.append((x,True))
        if x.nodo:
            if x.nodo.roto: raise RuntimeError('Trying to backward through the graph a second time')
            pi+=[(p,False) for p in x.nodo.ps if isinstance(p,Tensor) and p.requires_grad]
    G={id(t):np.ones(t.v.shape) if gr is None else gr.v.astype(np.float64)}
    for x in reversed(orden):
        g=G.get(id(x))
        if g is None: continue
        if x.nodo:
            for p,h in zip(x.nodo.ps,x.nodo.f(g)):
                if h is None or not isinstance(p,Tensor) or not p.requires_grad: continue
                h=np.asarray(h,np.float64).reshape(p.v.shape);G[id(p)]=G[id(p)]+h if id(p) in G else h
            if not ret and not x.nodo.li: x.nodo.roto=True
        elif x.rq: x.grad=Tensor(g.astype(x.v.dtype)) if x.grad is None else Tensor((x.grad.v+g).astype(x.v.dtype))
def tensor(v,dtype=None,requires_grad=False):
    def sin(x): return x.item() if isinstance(x,Tensor) and not x.v.ndim else [sin(y) for y in x] if isinstance(x,(list,tuple,Tensor)) else x
    if isinstance(v,Tensor): a=v.v.copy()
    elif isinstance(v,np.ndarray): a=v.copy()
    else:
        v=sin(v)
        def pl(x):
            for y in x: 
                if isinstance(y,(list,tuple)): yield from pl(y)
                else: yield y
        l=list(pl([v]))
        if B.any(isinstance(x,str) for x in l): raise ValueError("too many dimensions 'str'")
        if B.any(x is None for x in l): raise RuntimeError('Could not infer dtype of NoneType')
        k=np.float32 if B.any(isinstance(x,(B.float,np.floating)) for x in l) or not l else np.bool_ if B.all(isinstance(x,B.bool) for x in l) else np.int64
        try: a=np.array(v,dtype=k)
        except ValueError: raise ValueError('expected sequence of length '+str(len(v[0]))+' at dim 1 (got '+str(len([x for x in v if len(x)!=len(v[0])][0]))+')')
    if a.dtype==object: raise TypeError("can't convert np.ndarray of type numpy.object_.")
    if dtype: a=a.astype(dtype.np)
    return _rq(Tensor(a),requires_grad)
def _rq(t,r):
    if r and t.v.dtype.kind!='f': raise RuntimeError('Only Tensors of floating point and complex dtype can require gradients')
    t.rq=r;return t
def as_tensor(v,dtype=None): return v if isinstance(v,Tensor) and not dtype else tensor(v,dtype)
from_numpy=lambda a:Tensor(a)
def _tam(a): return [B.int(x) for x in (a[0] if len(a)==1 and isinstance(a[0],(list,tuple)) else a)]
def _cr(f):
    def g(*a,dtype=float32,requires_grad=False): return _rq(Tensor(f(_tam(a)).astype(dtype.np)),requires_grad)
    return g
zeros=empty=_cr(np.zeros);ones=_cr(np.ones);rand=_cr(lambda s:np.array([_u24() for _ in range(math.prod(s))],np.float32).reshape(s));randn=_cr(lambda s:_nor(math.prod(s)).reshape(s))
def full(s,v,dtype=None): return Tensor(np.full(s,v,dtype=dtype.np if dtype else np.float32 if isinstance(v,B.float) else np.int64))
zeros_like=lambda t,**k:Tensor(np.zeros_like(t.v));ones_like=lambda t,**k:Tensor(np.ones_like(t.v));randn_like=lambda t:randn(*t.shape);rand_like=lambda t:rand(*t.shape)
eye=lambda n:Tensor(np.eye(n,dtype=np.float32))
def arange(*a,dtype=None):
    i,f,p=(0,a[0],1) if len(a)==1 else (a[0],a[1],a[2] if len(a)>2 else 1);k=np.float32 if B.any(isinstance(x,B.float) for x in(i,f,p)) else np.int64;n=B.max(0,math.ceil((f-i)/p));return Tensor(np.array([i+j*p for j in range(n)],dtype=dtype.np if dtype else k))
linspace=lambda a,b,steps:Tensor(np.linspace(a,b,steps,dtype=np.float32))
class _Az:
    def __init__(s): s.r=np.random.RandomState(20260101);s.sig=None
_A=_Az()
def manual_seed(n): _A.r=np.random.RandomState(n);_A.sig=None
def _r32(): return B.int(_A.r.randint(0,2**32,dtype=np.uint32))
def _u24(): return (_r32()&0xffffff)/2**24
def _r64(): a=_r32();return a<<32|_r32()
def _u53(): return (_r64()&(2**53-1))/2**53
def _nor(n):
    if n<16:
        o=[]
        for _ in range(n):
            if _A.sig is not None: o.append(_A.sig);_A.sig=None;continue
            a=_u53();b=_u53();r=math.sqrt(-2*math.log1p(-b));t=2*math.pi*a;_A.sig=r*math.sin(t);o.append(r*math.cos(t))
        return np.array(o,np.float32)
    d=np.array([_u24() for _ in range(n)],np.float32)
    def f(o): a=1-d[o:o+8].astype(np.float64);b=d[o+8:o+16].astype(np.float64);r=np.sqrt(-2*np.log(a));d[o:o+16]=np.concatenate([r*np.cos(2*math.pi*b),r*np.sin(2*math.pi*b)])
    for i in range(0,n-15,16): f(i)
    if n%16: d[n-16:]=np.array([_u24() for _ in range(16)],np.float32);f(n-16)
    return d
def randint(*a,size=None):
    if size is not None: l,h=(0,a[0]) if len(a)==1 else a
    elif len(a)==2: l,h,size=0,*a
    else: l,h,size=a
    size=tuple(size);return Tensor(np.array([_r32()%(h-l)+l for _ in range(math.prod(size))],np.int64).reshape(size))
def _perm(n):
    r=list(range(n))
    for i in range(n-1): z=_r32()%(n-i);r[i],r[i+z]=r[i+z],r[i]
    return r
randperm=lambda n:Tensor(np.array(_perm(n),np.int64))
def normal(m,s,size): return Tensor((_nor(math.prod(size))*s+m).reshape(size).astype(np.float32))
bernoulli=lambda t:Tensor(np.array([_u53()<p for p in t.v.reshape(-1)],np.float32).reshape(t.v.shape))
def multinomial(t,num_samples,replacement=False):
    w=[B.float(x) for x in t.v];o=[]
    for _ in range(num_samples):
        u=_u53()*B.sum(w);j=0
        while j<len(w)-1 and u>=w[j]: u-=w[j];j+=1
        o.append(j)
        if not replacement: w[j]=0
    return Tensor(np.array(o,np.int64))
abs=_uno('AbsBackward0',np.abs,lambda x,r:np.sign(x));exp=_uno('ExpBackward0',np.exp,lambda x,r:r);log=_uno('LogBackward0',np.log,lambda x,r:1/x);log2=_uno('Log2Backward0',np.log2,lambda x,r:1/x/math.log(2));sqrt=_uno('SqrtBackward0',np.sqrt,lambda x,r:.5/r);sin=_uno('SinBackward0',np.sin,lambda x,r:np.cos(x));cos=_uno('CosBackward0',np.cos,lambda x,r:-np.sin(x))
relu=_uno('ReluBackward0',lambda x:np.maximum(x,0),lambda x,r:x>0);sigmoid=_uno('SigmoidBackward0',lambda x:1/(1+np.exp(-x)),lambda x,r:r*(1.-r));tanh=_uno('TanhBackward0',np.tanh,lambda x,r:1-r.astype(np.float64)**2)
def neg(t): return _res(-t.v,'NegBackward0',[t],lambda g:[-g],True)
def square(t): return t**2
def round(t,decimals=0): return Tensor(np.round(t.v,decimals))
floor=lambda t:Tensor(np.floor(t.v));sign=lambda t:Tensor(np.sign(t.v));isnan=lambda t:Tensor(np.isnan(t.v))
def sum(t,dim=None,keepdim=False,axis=None):
    dim=_dim(dim if dim is not None else axis)
    if dim: [_okd(d,t.v.ndim) for d in dim]
    k=np.int64 if t.v.dtype==np.bool_ else t.v.dtype;S=t.v.shape;r=np.asarray(t.v.astype(np.float64).sum(dim,keepdims=keepdim)).astype(k);R=t.v.sum(dim,keepdims=True).shape
    return _res(r,'SumBackward1' if dim else 'SumBackward0',[t],lambda g:[np.broadcast_to(g.reshape(R),S)],True)
def _dec(t,q):
    if t.v.dtype.kind!='f': raise RuntimeError(f'{q}(): could not infer output dtype. Input dtype must be either a floating point or complex dtype. Got: {LT[t.dtype]}')
def mean(t,dim=None,keepdim=False,axis=None):
    _dec(t,'mean');dim=dim if dim is not None else axis;s=sum(t,dim,keepdim);n=t.v.size/s.v.size if t.v.size else 1;return _nom(s/n,'MeanBackward1' if dim is not None else 'MeanBackward0')
def var(t,dim=None,unbiased=True,keepdim=False,correction=None):
    _dec(t,'var');c=correction if correction is not None else 1 if unbiased else 0;e=t-mean(t,dim,True);s=sum(e*e,dim,keepdim);return _nom(s/(t.v.size/s.v.size-c),'VarBackward0')
def std(t,dim=None,unbiased=True,keepdim=False,correction=None): return _nom(sqrt(var(t,dim,unbiased,keepdim,correction)),'StdBackward0')
class _Par(tuple):
    def __new__(c,q,v,i): s=tuple.__new__(c,(v,i));s.q=q;s.values=v;s.indices=i;return s
    def __repr__(s): return f'torch.return_types.{s.q}(\nvalues={s[0]!r},\nindices={s[1]!r})'
def _ext(q,red,arg):
    def f(t,dim=None,keepdim=False,axis=None):
        if isinstance(dim,Tensor):
            a,b=t,dim;X,Y=np.broadcast_arrays(a.v,b.v);r=red.reduce(np.stack([X,Y]),0);return _res(r,'MaximumBackward0',[a,b],lambda g:[_un(np.where(X==Y,g/2,np.where(X==r,g,0)),a.v.shape),_un(np.where(X==Y,g/2,np.where(Y==r,g,0)),b.v.shape)])
        dim=dim if dim is not None else axis
        if dim is None: r=np.asarray(red.reduce(t.v,None));m=t.v==r;return _res(r,'MaxBackward1' if q=='max' else 'MinBackward1',[t],lambda g:[g*m/m.sum()])
        dim=_okd(dim,t.v.ndim);i=np.expand_dims(arg(t.v,dim),dim);r=np.take_along_axis(t.v,i,dim);S=t.v.shape;R=r.shape
        def at(g): h=np.zeros(S);np.put_along_axis(h,i,g.reshape(R),dim);return [h]
        if not keepdim: r=r.squeeze(dim);j=i.squeeze(dim)
        else: j=i
        return _Par(q,_res(r,'MaxBackward0' if q=='max' else 'MinBackward0',[t],at),Tensor(j))
    return f
max=_ext('max',np.maximum,np.argmax);min=_ext('min',np.minimum,np.argmin);maximum=lambda a,b:max(a,b)
def argmax(t,dim=None,keepdim=False): return Tensor(np.asarray(t.v.argmax() if dim is None else t.v.argmax(dim,keepdims=keepdim)))
def argmin(t,dim=None,keepdim=False): return Tensor(np.asarray(t.v.argmin() if dim is None else t.v.argmin(dim,keepdims=keepdim)))
def prod(t): r=t.v.prod();return _res(r,'ProdBackward0',[t],lambda g:[g*r/t.v])
def cumsum(t,dim): return Tensor(t.v.cumsum(dim))
any=lambda t:Tensor(np.asarray(t.v.any()));all=lambda t:Tensor(np.asarray(t.v.all()));numel=lambda t:t.v.size
def norm(t): return _nom(sqrt(sum(t*t)),'NormBackward0')
def log_softmax(t,dim):
    _dec(t,'log_softmax');x=t.v.astype(np.float64);m=x.max(dim,keepdims=True);l=x-m-np.log(np.exp(x-m).sum(dim,keepdims=True));p=np.exp(l);return _res(l.astype(t.v.dtype),'LogSoftmaxBackward0',[t],lambda g:[g-p*g.sum(dim,keepdims=True)])
def softmax(t,dim):
    p=np.exp(log_softmax(t.detach(),dim).v.astype(np.float64));return _res(p.astype(t.v.dtype),'SoftmaxBackward0',[t],lambda g:[p*(g-(g*p).sum(dim,keepdims=True))])
def clamp(t,min=None,max=None):
    a=-inf if min is None else min;b=inf if max is None else max;return _res(np.clip(t.v,a,b).astype(t.v.dtype),'ClampBackward1',[t],lambda g:[g*((t.v>=a)&(t.v<=b))])
clip=clamp
_ln={'float32':'float','float64':'double','int64':'long long','bool':'bool'}
def matmul(a,b):
    if not isinstance(b,Tensor): return NotImplemented
    if a.v.dtype!=b.v.dtype: raise RuntimeError(f'expected m1 and m2 to have the same dtype, but got: {_ln[a.dtype.n]} != {_ln[b.dtype.n]}')
    A,Z=a.v.shape,b.v.shape;x,y=a.v.astype(np.float64),b.v.astype(np.float64);na,nb=len(A),len(Z)
    if na==1 and nb==1:
        if A!=Z: raise RuntimeError(f'inconsistent tensor size, expected tensor [{A[0]}] and src [{Z[0]}] to have the same number of elements, but got {A[0]} and {Z[0]} elements respectively')
        return _res(np.asarray(x@y).astype(a.v.dtype),'DotBackward0',[a,b],lambda g:[g*y,g*x])
    if nb==1 and A[-1]!=Z[0]: raise RuntimeError(f'size mismatch, got input ({A[0]}), mat ({"x".join(map(str,A))}), vec ({Z[0]})')
    X=x[None,:] if na==1 else x;Y=y[:,None] if nb==1 else y
    if X.shape[-1]!=Y.shape[-2]: raise RuntimeError(f'mat1 and mat2 shapes cannot be multiplied ({"x".join(map(str,X.shape))} and {"x".join(map(str,Y.shape))})' if na<3 and nb<3 else 'Expected size for first two dimensions of batch2 tensor to be: ')
    r=X@Y;R=r.shape
    if na==1: r=r.squeeze(-2)
    if nb==1: r=r.squeeze(-1)
    def at(g): g=g.reshape(R);return [_un(g@np.swapaxes(Y,-1,-2),X.shape).reshape(A),_un(np.swapaxes(X,-1,-2)@g,Y.shape).reshape(Z)]
    n='MvBackward0' if na==2 and nb==1 else 'SqueezeBackward1' if nb==1 else 'SqueezeBackward4' if na==1 else 'MmBackward0' if na==nb==2 else 'BmmBackward0' if na==nb==3 else 'UnsafeViewBackward0'
    return _res(r.astype(a.v.dtype),n,[a,b],at)
mm=dot=bmm=matmul;outer=lambda a,b:matmul(a.reshape(-1,1),b.reshape(1,-1));mul=lambda a,b:a*b;add=lambda a,b:a+b;sub=lambda a,b:a-b;div=lambda a,b:a/b;pow=lambda a,b:a**b;eq=lambda a,b:a==b
def reshape(t,*s):
    s=_tam(s);S=t.v.shape
    try: r=t.v.reshape(s)
    except ValueError: raise RuntimeError(f"shape '{s}' is invalid for input of size {t.v.size}")
    return _res(r,'ViewBackward0',[t],lambda g:[g.reshape(S)],True)
view=reshape
def flatten(t,start_dim=0,end_dim=-1): return reshape(t,*t.v.shape[:start_dim],-1)
def permute(t,*p): p=_tam(p);return _res(t.v.transpose(p),'PermuteBackward0',[t],lambda g:[g.transpose(np.argsort(p))],True)
def transpose(t,a,b): return _res(np.swapaxes(t.v,a,b),'TransposeBackward0',[t],lambda g:[np.swapaxes(g,a,b)],True)
def squeeze(t,dim=None): return _nom(reshape(t,*[n for i,n in enumerate(t.v.shape) if n!=1 or (dim is not None and i!=dim%t.v.ndim)]),'SqueezeBackward0' if dim is None else 'SqueezeBackward1')
def unsqueeze(t,dim): return _nom(reshape(t,*np.expand_dims(t.v,dim).shape),'UnsqueezeBackward0')
def flip(t,*d,dims=None): return Tensor(np.flip(t.v,tuple(dims or _tam(d))).copy())
def topk(t,k): i=np.argsort(-t.v,-1,kind='stable')[...,:k];return _Par('topk',Tensor(np.take_along_axis(t.v,i,-1)),Tensor(i))
def sort(t,descending=False): i=np.argsort(-t.v if descending else t.v,-1,kind='stable');return _Par('sort',Tensor(np.take_along_axis(t.v,i,-1)),Tensor(i))
def argsort(t,descending=False): return sort(t,descending)[1]
def tril(t): return t*Tensor(np.tril(np.ones(t.v.shape[-2:],t.v.dtype)))
def triu(t,diagonal=0): return t*Tensor(np.triu(np.ones(t.v.shape[-2:],t.v.dtype),diagonal))
def masked_fill(t,m,v):
    S=t.v.shape;M=np.broadcast_to(m.v,np.broadcast_shapes(S,m.v.shape));return _res(np.where(M,np.asarray(_raw(v),t.v.dtype),t.v),'MaskedFillBackward0',[t],lambda g:[_un(np.where(M,0,g),S)])
def bincount(t,minlength=0): return Tensor(np.bincount(t.v,minlength=minlength))
unique=lambda t:Tensor(np.unique(t.v));repeat_interleave=lambda t,n:Tensor(np.repeat(t.v,n))
def cat(l,dim=0):
    for i,t in enumerate(l):
        if [n for j,n in enumerate(t.v.shape) if j!=dim%t.v.ndim]!=[n for j,n in enumerate(l[0].v.shape) if j!=dim%t.v.ndim]: raise RuntimeError(f'Sizes of tensors must match except in dimension {dim}.')
    c=np.cumsum([t.v.shape[dim] for t in l])[:-1];return _res(np.concatenate([t.v for t in l],dim),'CatBackward0',list(l),lambda g:np.split(g,c,dim),True)
concat=cat
def stack(l,dim=0):
    l=list(l)
    for i,t in enumerate(l):
        if t.v.shape!=l[0].v.shape: raise RuntimeError(f'stack expects each tensor to be equal size, but got {list(l[0].v.shape)} at entry 0 and {list(t.v.shape)} at entry {i}')
    return _res(np.stack([t.v for t in l],dim),'StackBackward0',l,lambda g:[x for x in np.moveaxis(g,dim,0)],True)
def where(c,a,b):
    k=np.dtype(np.float32) if not isinstance(a,Tensor) and not isinstance(b,Tensor) and B.float in(type(a),type(b)) else np.dtype(np.int64) if not isinstance(a,Tensor) and not isinstance(b,Tensor) else _tipo(a,b);r=np.where(c.v,_raw(a),_raw(b)).astype(k);return _res(r,'WhereBackward0',[a,b],lambda g:[_un(np.where(c.v,g,0),np.shape(_raw(a))),_un(np.where(c.v,0,g),np.shape(_raw(b)))])
allclose=lambda a,b,atol=1e-8:B.bool(np.allclose(a.v,b.v,atol=atol));equal=lambda a,b:a.v.shape==b.v.shape and B.bool((a.v==b.v).all());is_tensor=lambda x:isinstance(x,Tensor)
def einsum(e,*l):
    l=l[0] if isinstance(l[0],list) else l;return Tensor(np.einsum(e,*[t.v for t in l]))
_GU={}
def save(o,f): _GU[f]=copy.deepcopy(o)
def load(f):
    if f not in _GU: raise FileNotFoundError(f)
    return _GU[f]
class device:
    def __init__(s,n): s.type=n
    def __repr__(s): return f"device(type='{s.type}')"
    def __str__(s): return s.type
set_num_threads=lambda n:None
for n in 'abs exp log log2 sqrt sin cos relu sigmoid tanh neg square round floor sign isnan sum mean var std max min argmax argmin prod cumsum any all norm log_softmax softmax clamp clip matmul mm dot bmm outer mul add sub div pow eq reshape view flatten permute transpose squeeze unsqueeze flip topk sort argsort tril triu masked_fill bincount unique repeat_interleave maximum multinomial'.split(): setattr(Tensor,n,(lambda f:lambda s,*a,**k:f(s,*a,**k))(globals()[n]))
from . import nn,optim,utils
cuda=types.SimpleNamespace(is_available=lambda:False)
