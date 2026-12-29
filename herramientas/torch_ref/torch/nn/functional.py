import numpy as np, math
import torch as t
from torch import Tensor,relu,sigmoid,tanh,softmax,log_softmax
import torch.nn as nn
gelu=nn._gelu
def leaky_relu(x,negative_slope=.01): return nn._leaky(x,negative_slope)
def _c(x,r): return x if r=='none' else t.sum(x) if r=='sum' else t.mean(x)
def mse_loss(a,b,reduction='mean'): return t._nom(_c((a-b)**2,reduction),'MseLossBackward0')
def l1_loss(a,b,reduction='mean'): return t._nom(_c(t.abs(a-b),reduction),'L1LossBackward0')
def cross_entropy(x,y,weight=None,reduction='mean'):
    if y.v.dtype.kind=='f' and y.ndim==x.ndim: return t._nom(_c(-t.sum(y*log_softmax(x,-1),-1),reduction),'DivBackward1')
    if y.v.dtype!=np.int64: raise RuntimeError(f'expected scalar type Long but found {t.LT[y.dtype]}')
    if x.ndim==1: x=x.reshape(1,-1);y=y.reshape(1)
    if y.ndim!=1: raise RuntimeError('0D or 1D target tensor expected, multi-target not supported')
    if len(y)!=len(x): raise ValueError(f'Expected input batch_size ({len(x)}) to match target batch_size ({len(y)}).')
    m=[v for v in y.v if v<0 or v>=x.v.shape[1]]
    if m: raise IndexError(f'Target {m[0]} is out of bounds.')
    p=-log_softmax(x,1)[Tensor(np.arange(len(y))),y]
    if weight is not None:
        w=weight[y];p=p*w
        if reduction=='mean': return t._nom(t.sum(p)/t.sum(w),'NllLossBackward0')
    return t._nom(_c(p,reduction),'NllLossBackward0')
def _ig(x,y):
    if x.v.shape!=y.v.shape: raise ValueError(f'Target size ({y.shape}) must be the same as input size ({x.shape})')
    if y.v.dtype.kind!='f': raise RuntimeError("result type Float can't be cast to the desired output type Long")
def binary_cross_entropy_with_logits(x,y,reduction='mean'):
    _ig(x,y);v=x.v.astype(np.float64);Y=y.v;r=np.maximum(v,0)-v*Y+np.log1p(np.exp(-np.abs(v)));s=1/(1+np.exp(-v));return t._nom(_c(t._res(r.astype(np.float32),'',[x],lambda g:[g*(s-Y)]),reduction),'BinaryCrossEntropyWithLogitsBackward0')
def binary_cross_entropy(p,y,reduction='mean'):
    _ig(p,y);v=p.v.astype(np.float64);Y=y.v
    with np.errstate(all='ignore'): r=-(Y*np.maximum(np.log(v),-100)+(1-Y)*np.maximum(np.log1p(-v),-100))
    return t._nom(_c(t._res(r.astype(np.float32),'',[p],lambda g:[g*(v-Y)/np.maximum(v*(1-v),1e-12)]),reduction),'BinaryCrossEntropyBackward0')
def one_hot(x,num_classes=-1): return Tensor(np.eye(num_classes if num_classes>0 else int(x.v.max())+1,dtype=np.int64)[x.v])
def conv2d(x,w,bias=None,stride=1,padding=0): return nn._conv(x,w,bias,nn._dos(stride),nn._dos(padding))
def max_pool2d(x,kernel_size,stride=None): return nn._pozo(x,nn._dos(kernel_size),nn._dos(stride or kernel_size),False)
def avg_pool2d(x,kernel_size,stride=None): return nn._pozo(x,nn._dos(kernel_size),nn._dos(stride or kernel_size),True)
def cosine_similarity(a,b,dim=1): n=lambda x:t.sqrt(t.sum(x*x,dim));return t.sum(a*b,dim)/t.clamp(n(a)*n(b),1e-8)
def normalize(x,dim=1): return x/t.clamp(t.sqrt(t.sum(x*x,dim,True)),1e-12)
def dropout(x,p=.5,training=True): return nn._drop(x,p,training)
def scaled_dot_product_attention(q,k,v,attn_mask=None,is_causal=False):
    s=q@k.transpose(-2,-1)/math.sqrt(q.v.shape[-1])
    if is_causal: attn_mask=Tensor(np.tril(np.ones(s.v.shape[-2:],np.bool_)))
    if attn_mask is not None: s=s.masked_fill(~attn_mask,-math.inf)
    return softmax(s,-1)@v
def pad(x,p,value=0):
    q=[(0,0)]*x.ndim
    for i in range(len(p)//2): q[-1-i]=(p[2*i],p[2*i+1])
    return Tensor(np.pad(x.v,q,constant_values=value))
